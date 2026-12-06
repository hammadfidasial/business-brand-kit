"""Offline brand-kit scaffold. All external renderers are optional and explicit."""
from __future__ import annotations
import argparse,base64,csv,html,json,re,shutil,subprocess,sys,zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
from .specs import DOCS,CERTIFICATES

COLORS=('ink','primary','paper','accent')

def load_config(path):
    path=Path(path).resolve()
    data=json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(data,dict):raise ValueError('Config must be a JSON object')
    for key in ('name','slug'):
        if not isinstance(data.get(key),str) or not data[key].strip():raise ValueError(f'{key} is required')
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',data['slug']):raise ValueError('slug must be lowercase words separated by hyphens')
    if not isinstance(data.get('colors'),dict):raise ValueError('colors must be an object')
    for key in COLORS:
        if not re.fullmatch(r'#[0-9a-fA-F]{6}',str(data['colors'].get(key,''))):raise ValueError(f'colors.{key} must be #RRGGBB')
    for key in ('founder','tagline','font','certificate_notice'):
        if key in data and not isinstance(data[key],str):raise ValueError(f'{key} must be a string')
    if not isinstance(data.get('contacts',{}),dict):raise ValueError('contacts must be an object')
    if any(not isinstance(v,str) for v in data.get('contacts',{}).values()):raise ValueError('contact values must be strings')
    if data.get('logo'):
        logo=(path.parent/data['logo']).resolve()
        if logo.suffix.lower() not in ('.svg','.png') or not logo.is_file():raise ValueError('logo must be a local SVG/PNG file relative to config')
        if logo.stat().st_size>10_000_000:raise ValueError('Logo exceeds 10 MB')
        if logo.suffix.lower()=='.svg':
            raw=logo.read_text(encoding='utf-8')
            if '<!DOCTYPE' in raw.upper() or '<!ENTITY' in raw.upper():raise ValueError('SVG entities are not accepted')
            root=ET.fromstring(raw)
            if root.tag.split('}')[-1]!='svg':raise ValueError('Expected an SVG root')
            for node in root.iter():
                if node.tag.split('}')[-1].lower() in ('script','foreignobject','image','use','iframe','style','animate','set'):raise ValueError('Active or externally linked SVG element rejected')
                for k,v in node.attrib.items():
                    if k.split('}')[-1].lower().startswith('on') or 'href' in k.lower() or 'url(' in v.lower() or 'javascript:' in v.lower():raise ValueError('Active or externally linked SVG attribute rejected')
        data['_logo_path']=str(logo)
    return data

def esc(s):return html.escape(str(s),quote=True)
def write(path,content):
    path.parent.mkdir(parents=True,exist_ok=True);path.write_text(content,encoding='utf-8')
def text(s,x,y,size,fg):return f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{size}" font-weight="700" fill="{fg}">{esc(s)}</text>'
def logo(c,x,y,size,fg):
    if c.get('_logo_path'):
        p=Path(c['_logo_path']);mime='image/svg+xml' if p.suffix.lower()=='.svg' else 'image/png'
        uri='data:'+mime+';base64,'+base64.b64encode(p.read_bytes()).decode('ascii')
        return f'<image x="{x}" y="{y}" width="{size}" height="{size}" href="{uri}" preserveAspectRatio="xMidYMid meet"/>'
    initials=''.join(p[0] for p in c['name'].split()[:2]).upper()
    return f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{size*.15}" fill="{fg}"/>'+text(initials,x+size*.14,y+size*.66,size*.45,c['colors']['paper'])
def svg(w,h,body,bg=None):return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'+(f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else '')+body+'</svg>'
def document_html(c,title,lines,certificate=False):
    colors=c['colors'];contact=' / '.join(c.get('contacts',{}).values())
    body=''.join('<p>'+esc(s.replace('[Business name]',c['name']))+'</p>' for s in lines)
    return '<!doctype html><html lang="en"><meta charset="utf-8"><title>'+esc(title)+'</title><style>'+f'@page{{size:A4 {"landscape" if certificate else "portrait"};margin:22mm}}body{{font:12pt Arial,sans-serif;color:{colors["ink"]};max-width:950px;margin:30px auto}}header{{border-bottom:4px solid {colors["primary"]};padding-bottom:20px}}h1{{color:{colors["primary"]}}}footer{{margin-top:35px;border-top:1px solid #aaa;font-size:9pt;padding-top:12px}}'+('</style><body><header><strong>'+esc(c['name'])+'</strong><br>'+esc(c.get('tagline',''))+'</header><h1>'+esc(title)+'</h1>'+body+'<footer>'+esc(contact)+'</footer></body></html>')
def make_docx(c,path,title,lines,certificate=False):
    try:from docx import Document
    except ImportError as e:raise ValueError('Install python-docx to use --docx') from e
    from docx.shared import Inches,Pt,RGBColor
    from docx.enum.section import WD_ORIENT
    d=Document();s=d.sections[0];s.page_width=Inches(11.6929 if certificate else 8.2677);s.page_height=Inches(8.2677 if certificate else 11.6929)
    if certificate:s.orientation=WD_ORIENT.LANDSCAPE
    s.top_margin=s.bottom_margin=s.left_margin=s.right_margin=Inches(.85)
    d.styles['Normal'].font.name='Arial';d.styles['Normal'].font.size=Pt(11)
    d.add_heading(c['name'],0);d.add_heading(title,1)
    for line in lines:d.add_paragraph(line.replace('[Business name]',c['name']))
    d.sections[0].footer.paragraphs[0].text=' / '.join(c.get('contacts',{}).values())
    d.save(path)

def build(c,out,docx=False,render=False):
    out=Path(out).resolve()
    if out.exists() and any(out.iterdir()):raise ValueError('Output must be absent or empty; existing work will not be overwritten')
    if docx:
        try:import docx as docx_module
        except ImportError as e:raise ValueError('Install python-docx before --docx') from e
    if render and not shutil.which('inkscape'):raise ValueError('Install Inkscape before --render')
    out.mkdir(parents=True,exist_ok=True);co=c['colors'];name=c['name'];rows=[]
    def save(rel,w,h,body,bg=None):
        p=out/(rel+'.svg');write(p,svg(w,h,body,bg));rows.append([str(p.relative_to(out)),w,h,'SVG'])
        if render:
            for fmt in ('png','pdf'):
                dest=p.with_suffix('.'+fmt)
                subprocess.run(['inkscape',str(p),'--export-type='+fmt,'--export-filename='+str(dest)],check=True,capture_output=True)
                rows.append([str(dest.relative_to(out)),w,h,fmt.upper()])
    for label,fg,bg in [('ink',co['ink'],None),('black','#000000',None),('white','#FFFFFF',None),('color',co['primary'],None),('reversed','#FFFFFF',co['ink'])]:
        body=logo(c,40,40,220,fg)+text(name,310,165,58,fg)
        save('01_Logos/horizontal-'+label,1600,300,body,bg)
        save('01_Logos/symbol-'+label,400,400,logo(c,40,40,320,fg),bg)
    for n in (16,24,32,48,64,96,128,180,192,256,384,512,1024):save(f'04_Website/icons/icon-{n}',n,n,logo(c,n*.14,n*.14,n*.72,'#FFFFFF'),co['primary'])
    formats=[('avatar',1080,1080),('facebook-cover',1702,630),('instagram-square',1080,1080),('instagram-portrait',1080,1350),('instagram-story',1080,1920),('linkedin-company',1512,256),('linkedin-personal',1584,396),('og-image',1200,630)]
    for label,w,h in formats:
        size=min(w*.32,h*.5)
        body=logo(c,(w-size)/2,max(25,h*.12),size,'#FFFFFF')
        if label!='avatar':body+=text(name,w*.08,h*.77,min(w*.05,h*.13),'#FFFFFF')
        save('02_Digital/'+label,w,h,body,co['ink'])
    docs=list(DOCS)
    for theme in ('Cobalt','Ink','Monochrome'):docs.append(('Letterhead_'+theme,theme+' letterhead',['Date: [Date]','To: [Recipient]','Subject: [Subject]','[Editable letter body]','Authorized signature: __________________']))
    for filename,title,lines in docs:
        write(out/'05_Documents'/(filename+'.html'),document_html(c,title,lines))
        if docx:make_docx(c,out/'05_Documents'/(filename+'.docx'),title,lines)
    for filename,title in CERTIFICATES:
        lines=['Presented to [Recipient full name]','[Verified contribution, role, completion or award details]','Period: [Dates / year]','Date of issue: [Date] / Reference: [Internal reference]','Authorized signature: __________________',c.get('certificate_notice','Company-issued record; not a government certificate.')]
        if 'Declaration' in filename:lines=['Subject: [Declared founder / owner name]','[Company-issued declaration based on verified details.]','Date: [Date]','Declarant signature: __________________','Self-declaration; not a government certificate or registry extract.']
        write(out/'06_Certificates'/(filename+'.html'),document_html(c,title,lines,True))
        if docx:make_docx(c,out/'06_Certificates'/(filename+'.docx'),title,lines,True)
    write(out/'03_Colors/palette.json',json.dumps(co,indent=2)+'\n')
    write(out/'03_Colors/brand.css',':root {\n'+''.join(f'  --brand-{k}: {v};\n' for k,v in co.items())+'}\n')
    write(out/'04_Website/site.webmanifest',json.dumps({'name':name,'short_name':name,'icons':[{'src':f'icons/icon-{n}.png','sizes':f'{n}x{n}','type':'image/png'} for n in (192,512)] if render else [],'theme_color':co['primary'],'background_color':co['paper'],'display':'standalone'},indent=2)+'\n')
    planned=['Design an original approved master; fallback initials are placeholders.','Produce primary and stacked final lockups and inspect minimum sizes.','For supplied logos, create approved recolored masters manually: imported artwork preserves its colors.','Select licensed fonts; outline production wordmarks.','Finish creative campaign layouts, three distinct letterheads and stamps.','Create billboard vector artwork using actual vendor dimensions and print profile.','Export an ICO favicon container from approved PNG sizes.','Render and visually inspect all Word/HTML documents as PDF/PNG.','Complete factual placeholders and signatures only against actual records.','Check platform crops, contrast, print proof and complete handoff formats.']
    write(out/'handoff-checklist.md','# Remaining production steps\n\n'+''.join('- [ ] '+s+'\n' for s in planned))
    write(out/'README.md',f'# {name} — starter kit\n\nThis is a generated scaffold, not a trademark-cleared final identity.\n\nSVGs: always. PNG/PDF graphic exports: {render}. Word templates: {docx}. HTML templates: always.\n\nImported logo colors are preserved; variant labels change wordmark/background colors, not source artwork.\n\nSee handoff-checklist.md for remaining design and export work. No uploaded documents or private archives are included.\n')
    known={row[0]:row for row in rows}
    for p in sorted(out.rglob('*')):
        if p.is_file() and p.name!='asset-index.csv':
            rel=str(p.relative_to(out))
            if rel not in known:rows.append([rel,'','',p.suffix.lstrip('.').upper()])
    with (out/'asset-index.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(['file','width','height','format']);w.writerows(rows)
    return out

def render_documents(folder):
    folder=Path(folder).resolve();docs=sorted(folder.rglob('*.docx'))
    if not docs:raise ValueError('No DOCX files found')
    so=shutil.which('libreoffice') or shutil.which('soffice');pp=shutil.which('pdftoppm')
    if not so or not pp:raise ValueError('Install LibreOffice and Poppler (pdftoppm)')
    import tempfile
    for p in docs:
        pdf=p.with_suffix('.pdf')
        if pdf.exists():raise ValueError(f'Refusing to overwrite {pdf}')
        with tempfile.TemporaryDirectory() as td:
            profile=Path(td).as_uri()
            subprocess.run([so,'-env:UserInstallation='+profile,'--headless','--convert-to','pdf','--outdir',str(p.parent),str(p)],check=True,capture_output=True)
        if not pdf.exists():raise ValueError(f'No PDF rendered for {p}')
        subprocess.run([pp,'-png','-scale-to','1600',str(pdf),str(p.with_suffix(''))],check=True,capture_output=True)

def pack(folder,dest):
    folder=Path(folder).resolve();dest=Path(dest).resolve()
    if not folder.is_dir():raise ValueError('Input must be a directory')
    if dest.exists():raise ValueError('Archive already exists')
    if dest.is_relative_to(folder):raise ValueError('Archive must be outside the kit')
    files=sorted(folder.rglob('*'))
    if any(p.is_symlink() for p in files):raise ValueError('Refusing symlinks in kit')
    if not any(p.is_file() for p in files):raise ValueError('Cannot archive an empty directory')
    dest.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
        for p in files:
            if p.is_file():z.write(p,str(Path(folder.name)/p.relative_to(folder)))
    with zipfile.ZipFile(dest) as z:
        if z.testzip():raise ValueError('Archive integrity check failed')
    return dest

def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__);sub=ap.add_subparsers(dest='cmd',required=True)
    for cmd in ('validate','build'):
        s=sub.add_parser(cmd);s.add_argument('config')
        if cmd=='build':s.add_argument('--output',required=True);s.add_argument('--docx',action='store_true');s.add_argument('--render',action='store_true')
    s=sub.add_parser('pack');s.add_argument('folder');s.add_argument('--output',required=True)
    s=sub.add_parser('render-documents');s.add_argument('folder')
    args=ap.parse_args(argv)
    try:
        if args.cmd=='validate':load_config(args.config);print('Configuration valid')
        elif args.cmd=='build':print(build(load_config(args.config),args.output,args.docx,args.render))
        elif args.cmd=='pack':print(pack(args.folder,args.output))
        else:render_documents(args.folder);print('Documents rendered; visually inspect every page before publishing.')
        return 0
    except (ValueError,OSError,ET.ParseError,subprocess.CalledProcessError) as e:print('Error: '+str(e),file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
