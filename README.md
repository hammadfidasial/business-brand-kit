<p align="center"><img src="assets/brevta-original-logo.svg" width="360" alt="Brevta Systems original approved logo"></p>

<p align="center">
  <a href="examples/brevta/CASE_STUDY.md"><img alt="Brevta Systems reference" src="https://img.shields.io/badge/BREVTA-SYSTEMS-4255FF?style=for-the-badge&amp;labelColor=101C2C"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/Open_Source-MIT-D5F56A?style=for-the-badge&amp;labelColor=101C2C"></a>
  <a href="https://github.com/hammadfidasial/business-brand-kit/actions/workflows/check.yml"><img alt="Validate toolkit build status" src="https://github.com/hammadfidasial/business-brand-kit/actions/workflows/check.yml/badge.svg"></a>
</p>

<p align="center">
  <img src="assets/cover-brevta-original.jpg" alt="Business Brand Kit by Brevta Systems — stationery, color palette, app icon and certificate cover" width="100%">
</p>
<p align="center">
  <a href="LICENSE"><img alt="MIT licensed" src="https://img.shields.io/badge/license-MIT-4255ff"></a>
  <img alt="Python 3.10 and above" src="https://img.shields.io/badge/Python-3.10%2B-101c2c">
  <img alt="No required paid API" src="https://img.shields.io/badge/paid_API-not_required-d5f56a?labelColor=101c2c">
  <a href="https://hammadfidasial.github.io/"><img alt="Created by Hammad Hussain" src="https://img.shields.io/badge/by-Hammad_Hussain-101c2c"></a>
</p>

# Business Brand Kit — Open-Source Branding Toolkit

**Create your own business brand kit: brand guidelines, logo workflows, color palettes, social media assets and editable business templates.**

A reusable Python scaffold, six copy-ready AI prompts, production checklists and editable business/certificate templates. Built from the practical **Brevta Systems** identity workflow by **Hammad Hussain**.

[Quick start](#quick-start) · [What you get](#what-you-get) · [Complete checklist](docs/DELIVERABLES.md) · [Master prompt](prompts/03_COMPLETE_MASTER.md) · [Brevta reference](examples/brevta/CASE_STUDY.md)

## Build a brand kit for your business

Use this free, open-source branding toolkit to organize a startup identity, a small-business brand kit or an agency client handoff. Bring your own approved logo and business facts; use the prompts for creative direction and the offline Python CLI for repeatable asset scaffolding.

| Your goal | Start here |
|---|---|
| Make a brand kit without coding | [Complete brand kit prompt](prompts/03_COMPLETE_MASTER.md) and [step-by-step workflow](docs/WORKFLOW.md) |
| Create a logo and wordmark brief | [Brand discovery](prompts/01_DISCOVERY.md) → [logo directions](prompts/02_LOGO_DIRECTIONS.md) |
| Generate assets from an existing logo | [Starter configuration](examples/starter/brand.json) → [CLI quick start](#quick-start) |
| Plan Facebook, Instagram, LinkedIn and website branding | [Social asset and favicon checklist](docs/DELIVERABLES.md) |
| Design letterheads and business certificates | [Documents and certificates prompt](prompts/05_DOCUMENTS_CERTIFICATES.md) |
| Prepare Canva layouts | [Copy-ready Canva design brief](prompts/04_CANVA_BRIEF.md) |
| Check colors and print handoff | [Print and color guide](docs/PRINT_AND_COLOR.md) → [final audit](prompts/06_AUDIT_HANDOFF.md) |

Download the [source ZIP](https://github.com/hammadfidasial/business-brand-kit/archive/refs/heads/main.zip) or clone this repository. Designers and business owners can start with the Markdown prompts; developers can automate the scaffold with Python.

## What you get

| Layer | Included |
|---|---|
| **Discovery** | Structured brief, factual fields, audience and positioning prompts |
| **Logo workflow** | Direction selection, one-master rule, lockups, monochrome/reversed planning |
| **Local scaffold** | SVG logo layouts, digital canvases, icon sizes, JSON/CSS palette and web manifest |
| **Business templates** | Letterheads, offer, appointment, internship, experience, verification, relieving, invoice, quotation, receipt, proposal and meeting notes |
| **Certificates** | Founder/owner declarations, appreciation, yearly awards, service recognition, employment confirmation, completion and welcome |
| **Production** | Print/scale notes, font/license checklist, every-format handoff checklist and ZIP packer |
| **Reusable prompts** | Brief → directions → full kit → Canva layouts → documents → final audit |

**The scope is explicit.** The CLI creates a working scaffold. Original logo design, final creative layouts, stamp/billboard production, ICO assembly and human visual approval remain documented finishing steps. It does not turn a placeholder monogram into a trademark-cleared identity.

## Quick start

Requires Python 3.10+. The core has **no third-party Python dependencies, no network calls and no paid API requirement**.

```bash
git clone https://github.com/hammadfidasial/business-brand-kit.git
cd business-brand-kit
cp examples/starter/brand.json brand.json
# Edit brand.json with your actual business details.
python -m brandkit validate brand.json
python -m brandkit build brand.json --output build/my-brand
python -m brandkit pack build/my-brand --output dist/my-brand.zip
```

Do not reuse the Brevta Systems name or identity for an unrelated business. Start from `examples/starter/brand.json`.

### Add your own master logo

Set `"logo": "logo.svg"` or `"logo": "logo.png"` in your config. Paths are relative to that config file. Supply a clean local source; active/external SVG content is rejected.

Without a logo, the generator uses a **clearly disclosed initials placeholder**. Imported artwork keeps its original colors; variant names adjust wordmark/background colors rather than recoloring your source logo. Supply approved recolored masters during finishing.

### Optional PNG, PDF and Word exports

Install **Inkscape** locally for graphic PNG/PDF exports. For Word documents, install the optional Python dependency:

```bash
python -m pip install -e '.[documents]'
python -m brandkit build brand.json --output build/my-brand-exported --docx --render
```

Then install **LibreOffice** and **Poppler** locally for Word → PDF → PNG conversion:

```bash
python -m brandkit render-documents build/my-brand-exported
```

Every rendered page must be visually checked. HTML templates are also editable and printable in a browser. The CLI reports missing renderers instead of pretending an export succeeded.

### Supported output, honestly

| Output | Core | Optional tools | Human finishing |
|---|---|---|---|
| SVG graphic layouts / HTML documents | Yes | — | Final layout and copy review |
| Palette JSON/CSS / manifest / asset CSV / ZIP | Yes | — | Deployment paths and icon review |
| Graphic PNG/PDF | — | Inkscape | Transparency, scale and contrast |
| Word templates | — | python-docx | Terms, recipients and pagination |
| Document PDF/PNG | — | LibreOffice + Poppler | Every-page visual inspection |
| ICO, EPS, font files, stamps, billboard production | Checklist / workflow | Your design tools | Licensing and vendor specification |

## One workflow, one master

1. **Collect facts.** Exact spelling, founder/owner name, audience, services, contacts, existing assets and requested formats.
2. **Choose a direction.** Explore options, select one logo, save its original geometry.
3. **Build the family.** Lockups, colors, black/white, icons, social and website assets.
4. **Build the business layer.** Stationery, stamps, hiring/commercial templates and certificates.
5. **Export and inspect.** Word, PDF and PNG must match. Check small icons, print scale, placeholders and blank signatures.
6. **Package the handoff.** Asset index, source/license notes, production instructions and a validated ZIP.

The full workflow is in [docs/WORKFLOW.md](docs/WORKFLOW.md). Copy [the complete master prompt](prompts/03_COMPLETE_MASTER.md) into your preferred assistant, or use [the Canva brief](prompts/04_CANVA_BRIEF.md) for editable layout exploration. No Canva integration or subscription is bundled.

## Reference palette: Brevta Systems

| Ink | Cobalt | Porcelain | Chartreuse |
|---|---|---|---|
| `#101C2C` | `#4255FF` | `#F5F4EF` | `#D5F56A` |

Brevta Systems provided the real workflow reference: a selected B mark expanded into a complete identity, stationery, social assets and company-issued certificates. [Read the case study](examples/brevta/CASE_STUDY.md). Its private kit, employee details and declarations are intentionally not public source files.

## Repository map

```text
brandkit/                 Offline CLI and generic template content
examples/starter/         Your starting configuration
examples/brevta/          Public reference configuration and case study
prompts/                  Six reusable prompts in workflow order
docs/                     Complete checklist, workflow, print and license notes
assets/                   README artwork
tests/                    Validation, safe-output and archive tests
.github/workflows/        Python checks and starter build
```

## Test it

```bash
python -m unittest discover -s tests -v
python -m brandkit validate examples/starter/brand.json
```

Tests cover valid scaffolds, invalid configuration, SVG active content, markup escaping, preservation of existing work, ZIP paths and archive integrity. They do not establish visual quality or trademark clearance.

## Business brand kit FAQ

### What should a business brand kit include?

An approved master logo, wordmark and lockups; color and typography rules; monochrome and reversed variants; social profile and cover assets; website icons; stationery; and source/export instructions. Choose commercial and hiring templates that fit your business. The [complete deliverables checklist](docs/DELIVERABLES.md) separates the workflow from generated outputs.

### Can I use this toolkit for my own business or client projects?

Yes. The code, documentation and generic templates use the [MIT license](LICENSE), including commercial use under its terms. Replace the example company details with your own. Brevta Systems logos and brand identity remain reference material with separate brand rights; they are not a logo template for another business.

### Is this a free AI logo generator?

It is a free branding workflow with reusable AI prompts and a local asset scaffold. It does not include an AI image service or automatically design an original finished logo. Your chosen design tools may have their own pricing and licenses.

### Do I need Python or Canva?

The prompts and checklists work without Python. Python 3.10+ is needed for the CLI. Canva is optional: the repository includes a design brief rather than a bundled integration.

### Can I create Word, PDF, PNG and favicon assets?

The core generates SVG/HTML layouts, palette files and a web manifest. Optional tools support Word, PNG and PDF exports. ICO assembly and final print production require finishing steps; see [supported outputs](#supported-output-honestly).

### How can I help other businesses find and use this?

Share the [repository link](https://github.com/hammadfidasial/business-brand-kit) with someone who needs a business branding workflow, [report a documentation gap](https://github.com/hammadfidasial/business-brand-kit/issues), or [contribute a reusable improvement](CONTRIBUTING.md). Keep examples generic and omit private client information.

## Explore related topics

[Brand kit](https://github.com/topics/brand-kit) · [Brand identity](https://github.com/topics/brand-identity) · [Brand guidelines](https://github.com/topics/brand-guidelines) · [Business templates](https://github.com/topics/business-templates) · [AI prompts](https://github.com/topics/ai-prompts)

## License and attribution

Code, documentation and generic templates are **MIT licensed**. See [LICENSE](LICENSE) and [brand-rights notes](docs/LICENSING.md). Font/stock licenses and trademark rights remain separate. Company-issued declarations and training templates are not government certificates or externally accredited qualifications.

Created and maintained by **Hammad Hussain**, founder of **Brevta Systems**.  
[Portfolio](https://hammadfidasial.github.io/) · [GitHub](https://github.com/hammadfidasial)
