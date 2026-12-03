#!/usr/bin/env python3
"""Build the finished Group 13 report as a Word file.

Input (only read): build/Group13_report_full_draft_ORIGINAL.docx, a copy of the group's
  04_roadmap_report/rewrite/Group13_report_full_draft.docx (the file behind Group13_report_full_draft.pdf).
Output: ../Group13_roadmap_report_final.docx, plus a PDF made with LibreOffice to count pages.

The group's formatting stays as it is (A4, Arial 11, 2 cm margins, header line, landscape page for
Figure 3.1). Only the text changes listed below, the sources (renumbered, 7.5 pt) and the notes (7.5 pt).

Usage: python3 build_report.py [--fig41-after PREFIX] [--land-after PREFIX] [--no-pdf]
The final version was built with:
  python3 build_report.py --fig41-after "machine availability at least as high" --land-after "Milestones (●) demonstrate"
  --fig41-after: start of the paragraph that Figure 4.1 and its caption follow (default: where it is)
  --land-after:  start of the paragraph that the landscape page with Figure 3.1 follows (default: end of 3.1)
"""
import copy
import pathlib
import re
import subprocess
import sys

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / 'Group13_report_full_draft_ORIGINAL.docx'
OUT = HERE.parent / 'Group13_roadmap_report_final.docx'
SCRATCH = pathlib.Path('/private/tmp/claude-501/s/780455457936/scratchpad')
SOFFICE = '/opt/homebrew/bin/soffice'
SMALL = Pt(7.5)

# ---------------------------------------------------------------- text
DECISION = ("At ◆1 (2027), incorporating the quotes from the suppliers into this plan, we ask the Executive Board "
            "to approve the P1 pilot; the initial agreements with the start-up Omnimod, to develop the open plug-in "
            "standard (P2), and with the Karlsruhe Institute of Technology (KIT), to research self-controlling modules "
            "for the future control system; and the plan and funding for P3's robotic testing.")

CONCLUSION = ("Swiss Post will renovate its three national parcel centres over the next 10 to 15 years, starting with "
              "Härkingen from 2030, yet today only about 60% of critical parts can be replaced without replacing major "
              "parts of the installation. Our roadmap adds technology in order of maturity: we buy a proven modular "
              "line (P1), develop an open plug-in standard with Omnimod (P2) and test AI picking before we invest in it "
              "(P3). Each step ends at a milestone or key decision, so the Executive Board can continue, change or stop "
              "based on our own measurements. Along the way, our technicians learn to repair the line themselves, and "
              "employees affected by automation are offered a redeployment assessment and training before rollout.")

RECOMMEND_INTRO = "We recommend that the Executive Board:"
RECOMMENDATIONS = [
    "approves ◆1 in 2027: the P1 pilot, the initial agreements with Omnimod and KIT, and the plan and funding for "
    "P3's robotic testing;",
    "rolls out the modular line at ◆3 (2028) only if the pilot meets its targets and affected employees have been "
    "offered a redeployment assessment and training;",
    "uses the pilot results in the renovation tenders, starting with Härkingen from 2030;",
    "publishes the connector specification once Omnimod agrees, so that suppliers compete on every module;",
    "decides on adaptive picking at ◆8 (2032) and on building or buying the control system at ◆9 (around 2036) "
    "from our own measurements.",
]

NEW_SOURCES = [
    "Swiss Post Ltd (2023). *Annual Report 2022.* Bern. Page used: 11.",
    "DHL Group (2025). *DHL Group signs MoU with Boston Dynamics and accelerates cross-business automation "
    "strategy* [press release].",
    "Swiss Post Ltd (2022). *Annual Report 2021.* Bern. Page used: 27.",
]
SHIFT = len(NEW_SOURCES)

# (start of paragraph, old text, new text). Citation numbers are already shifted by SHIFT when these run.
EDITS = [
    # Section 1, decided with the user sentence by sentence
    ("Swiss Post's parcel centres", "so pilot results gathered now can feed into those tenders.",
     "so results from the 2028 pilot can feed into the renovation tenders."),
    ("By 2028, the pilot", "20% more parcels per hour at a lower cost", "20% more parcels per hour at peak, at a lower cost"),
    ("By 2028, the pilot",
     "each parcel should use at most 90% of today's energy (FR-2), and every affected employee is offered training "
     "and a redeployment assessment beforehand (FR-4).",
     "each parcel should use at most 90% as much energy as today (FR-2), and employees affected by automation "
     "should be offered a redeployment assessment and training beforehand (FR-4)."),
    ("Three R&D projects add", "Three R&D projects add technologies in order of their maturity, each ending in a release:",
     "Through R&D projects, we will evaluate and release three technologies, beginning with the most mature:"),
    ("The roadmap ends with", "build or buy the control around 2036.",
     "build or buy the control system for these new lines around 2036."),
    # 2.1: sources found in the course folder; the unsourced 2030 forecast is dropped
    ("Our PESTEL analysis",
     "letters have fallen by 38% in ten years and will fall by another 30% by 2030, while competitors such as DHL "
     "invest heavily in automation. Swiss Post plans about CHF 1.2 billion for parcel processing by 2030.",
     "letters have fallen by about a third in ten years [1], while competitors such as DHL invest heavily in "
     "automation [2]. Swiss Post plans about CHF 1.5 billion for parcel processing by 2030 [3]."),
    ("Our Want, Find, Get", "We own the connector standard and develop it with Omnimod.",
     "We develop the connector standard in collaboration with Omnimod."),
    # 2.3
    ("Today only about 60%", "60% of the parts", "60% of critical parts"),
    ("Since we do not develop", ", and we may share the connector specification with other suppliers.", "."),
    ("Since we do not develop", "We dropped ATR because", "We dropped the US supplier ATR because"),
    # 3.1: spelling, broken sentences and the same terms as elsewhere
    ("The 2026 baseline", "decentralized control and the ability to pick models to learn",
     "decentralised control and the ability of picking models to learn"),
    ("Three projects (P1, P2 and P3)", "using established AI sorting, vision, and controlled drives",
     "using established AI singulation, vision and load-controlled drives"),
    ("Three projects (P1, P2 and P3)",
     "Its pilot targets to include 20% higher peak throughput, 30% fewer misroutes, and electricity consumption per "
     "correctly sorted parcel smaller or equal to 90% of the validated baseline.",
     "Its pilot targets include 20% higher peak throughput, 30% fewer misroutes and electricity per correctly sorted "
     "parcel of at most 90% of the validated baseline."),
    ("Three projects (P1, P2 and P3)", "At milestone 7, this standard operates in one sorting center",
     "At ●7, this standard operates in one sorting centre"),
    ("Three projects (P1, P2 and P3)", "only if key decision 8 is approved.", "only if key decision ◆8 is approved."),
    # 3.2
    ("◆1 — 2027", "the P1 pilot, two agreements and P3’s test set", "the P1 pilot, the Omnimod and KIT agreements, and P3’s test set"),
    ("●2 — 2028", "at least 90% uptime", "availability at least as high as today"),
    # 4: cut repeats (the user asked to cut from the R&D part)
    ("Three R&D projects build",
     " At ◆1 (2027) we ask the Executive Board to approve the P1 pilot, the agreements with the start-up Omnimod and "
     "the Karlsruhe Institute of Technology (KIT), and P3's bench test.", ""),
    ("Three R&D projects build", "report before Härkingen, the first of Swiss Post's three national parcel centres, is renovated",
     "report before Härkingen is renovated"),
    ("The operating profit", " Only part of our components can be swapped without replacing a larger section of the line.", ""),
    ("We buy technology at TRL 9", " (see P3)", ""),
    ("At ◆3 (2028)",
     " Before ◆1 we evaluate Interroll's offer, and everyone whose work changes is offered training and a "
     "redeployment assessment.",
     " Before rollout, everyone whose work changes is offered a redeployment assessment and training."),
    ("Interroll's plug-and-play", " We build the link to our parcel-management system.", ""),
    ("Interroll's plug-and-play", " ●6 (2029): KIT's simulated sorter keeps running with one module down.", ""),
    ("Interroll's plug-and-play", " ●7 (about 2031): the standard runs in one centre with P3's pilot cell.", ""),
    ("Interroll's plug-and-play", "◆9 (about 2036): the Executive Board builds or buys the control.",
     "◆9 (about 2036): the Executive Board decides whether to build or buy the control system."),
    ("Staff still", "on our own test set of irregular parcels", "in a test setup with our own set of irregular parcels"),
]

CITE = re.compile(r'\[(\d+)(?=\]|, pp?\. )')
INLINE = re.compile(r'(\*.+?\*)')


def paras(doc):
    return doc.paragraphs


def find(doc, prefix):
    hits = [p for p in paras(doc) if p.text.startswith(prefix)]
    assert len(hits) == 1, f'{len(hits)} paragraphs start with {prefix!r}'
    return hits[0]


def set_text(p, text):
    assert len(p.runs) == 1, f'paragraph has {len(p.runs)} runs: {p.text[:60]!r}'
    p.runs[0].text = text


def edit(doc, prefix, old, new):
    p = find(doc, prefix)
    t = p.text
    assert t.count(old) == 1, f'{old!r} found {t.count(old)} times in {t[:60]!r}'
    set_text(p, t.replace(old, new))


def renumber(doc, start, stop):
    """Shift every citation number in the body and notes by SHIFT (sources list itself is rebuilt)."""
    for i, p in enumerate(paras(doc)):
        if start <= i < stop:
            continue
        for r in p.runs:
            if CITE.search(r.text):
                r.text = CITE.sub(lambda m: f'[{int(m.group(1)) + SHIFT}', r.text)


def markup(p):
    return ''.join(f'*{r.text}*' if r.italic else r.text for r in p.runs)


def fill_runs(p, text, size=None):
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    for part in INLINE.split(text):
        if not part:
            continue
        r = p.add_run(part[1:-1] if part.startswith('*') else part)
        r.italic = True if part.startswith('*') else None
        if size:
            r.font.size = size


def insert_after(anchor, template, text, size=None):
    el = copy.deepcopy(template._element)
    anchor._element.addnext(el)
    from docx.text.paragraph import Paragraph
    p = Paragraph(el, anchor._parent)
    fill_runs(p, text, size)
    return p


def move_block(doc, first, last, after_prefix):
    """Move paragraphs first..last (inclusive, by object) to directly after the paragraph starting with after_prefix."""
    body = first._element.getparent()
    els, el = [], first._element
    while True:
        els.append(el)
        if el is last._element:
            break
        el = el.getnext()
    target = find(doc, after_prefix)._element
    for e in els:
        body.remove(e)
    for e in els:
        target.addnext(e)
        target = e


def build(fig41_after=None, land_after=None):
    doc = Document(SRC)
    P = paras(doc)
    i_src = next(i for i, p in enumerate(P) if p.text == 'Sources' and p.style.name.startswith('Heading'))
    i_notes = next(i for i, p in enumerate(P) if p.text == 'Notes')
    old_sources = [markup(P[i]) for i in range(i_src + 1, i_notes)]
    src_template = P[i_src + 1]

    renumber(doc, i_src + 1, i_notes)
    for prefix, old, new in EDITS:
        edit(doc, prefix, old, new)

    # empty sections
    todo = [p for p in paras(doc) if p.text.strip() in ('[TODO]', 'TODO')]
    assert len(todo) == 3, len(todo)
    set_text(todo[0], DECISION)
    set_text(todo[1], CONCLUSION)
    set_text(todo[2], RECOMMEND_INTRO)
    bullet = find(doc, 'the modular line: pilot')
    anchor = todo[2]
    for item in RECOMMENDATIONS:
        anchor = insert_after(anchor, bullet, item)

    # sources: new ones first (order of first citation), old ones shifted, all 7.5 pt
    entries = NEW_SOURCES + [re.sub(r'^\d+\. ', '', s) for s in old_sources]
    P = paras(doc)
    i_src = next(i for i, p in enumerate(P) if p.text == 'Sources' and p.style.name.startswith('Heading'))
    i_notes = next(i for i, p in enumerate(P) if p.text == 'Notes')
    tmpl = copy.deepcopy(src_template._element)
    for p in P[i_src + 1:i_notes]:
        p._element.getparent().remove(p._element)
    from docx.text.paragraph import Paragraph
    anchor = paras(doc)[i_src]
    for n, e in enumerate(entries, 1):
        el = copy.deepcopy(tmpl)
        anchor._element.addnext(el)
        anchor = Paragraph(el, anchor._parent)
        fill_runs(anchor, f'{n}. {e}', SMALL)
        anchor.paragraph_format.space_after = Pt(1)
    notes_head = find(doc, 'Notes')
    for r in notes_head.runs:
        r.font.size = SMALL
    notes_head.paragraph_format.space_before = Pt(4)
    note = find(doc, 'a. CHF 15 million')
    for r in note.runs:
        r.font.size = SMALL

    # figure placement
    P = paras(doc)
    if fig41_after:
        cap = find(doc, 'Figure 4.1')
        img = P[[p._element for p in P].index(cap._element) - 1]
        move_block(doc, img, cap, fig41_after)
    if land_after:
        P = paras(doc)
        cap = find(doc, 'Figure 3.1')
        k = [p._element for p in P].index(cap._element)
        move_block(doc, P[k - 2], P[k + 1], land_after)   # sect break, image, caption, sect break

    # the empty paragraphs that carry the section breaks around the landscape page: 1 pt high, so they
    # can never spill onto a page of their own
    for p in paras(doc):
        if not p.text and p._element.pPr is not None and p._element.pPr.find(qn('w:sectPr')) is not None:
            pf = p.paragraph_format
            pf.space_before, pf.space_after, pf.line_spacing = Pt(0), Pt(0), Pt(1)
            rpr = p._element.pPr.get_or_add_rPr() if hasattr(p._element.pPr, 'get_or_add_rPr') else None
            if rpr is not None:
                sz = rpr.find(qn('w:sz'))
                if sz is None:
                    sz = OxmlElement('w:sz'); rpr.append(sz)
                sz.set(qn('w:val'), '2')

    doc.core_properties.author = 'Group 13'
    doc.save(OUT)
    return entries


def render():
    prof = SCRATCH / 'lo_profile'
    subprocess.run([SOFFICE, f'-env:UserInstallation=file://{prof}', '--headless', '--convert-to', 'pdf',
                    '--outdir', str(SCRATCH), str(OUT)], check=True, capture_output=True)
    import fitz
    pdf = fitz.open(SCRATCH / (OUT.stem + '.pdf'))
    print(f'pages: {len(pdf)}')
    for n, page in enumerate(pdf, 1):
        ys = []
        for b in page.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                t = ''.join(s['text'] for s in l['spans']).strip()
                if t and not t.startswith('G13 ·') and not t.isdigit():
                    ys.append((l['bbox'][3], t))
        for img in page.get_images():
            for r in page.get_image_rects(img[0]):
                ys.append((r.y1, '[image]'))
        bottom, last = max(ys) if ys else (0, '')
        free = page.rect.height - 56.7 - bottom
        print(f'  p{n}: free at bottom {free:5.0f} pt (~{free / 12.75:4.1f} lines)  last: {last[:70]!r}')


def export_md():
    """Plain-text copy of the Word file, so the text can be read and compared without Word."""
    doc = Document(OUT)
    out, figures = [], iter(['figure_3-1_roadmap.png', 'figure_4-1_rd_projects.png'])
    prefix = {'Title': '# ', 'Heading 1': '## ', 'Heading 2': '### ', 'Heading 3': '#### ', 'List Bullet': '- '}
    for p in doc.paragraphs:
        if 'graphic' in p._element.xml and not p.text:
            out.append(f'![]({next(figures)})')
        elif p.text.startswith('Figure '):
            out.append(f'*{p.text}*')
        elif p.text:
            out.append(prefix.get(p.style.name, '') + markup(p))
    md = OUT.with_suffix('.md')
    md.write_text('\n\n'.join(out) + '\n', encoding='utf-8')
    print('wrote', md)


if __name__ == '__main__':
    args = sys.argv[1:]
    opt = lambda k: args[args.index(k) + 1] if k in args else None
    build(opt('--fig41-after'), opt('--land-after'))
    print('wrote', OUT)
    export_md()
    if '--no-pdf' not in args:
        render()
