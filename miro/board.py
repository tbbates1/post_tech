#!/usr/bin/env python3
"""Navigate the G13-TM board export (a PDF of tall whiteboard frames).

Usage (run from this folder):
  python3 board.py info                      # pages, sizes, text/image counts
  python3 board.py text  [PAGES]             # reading-order text blocks with positions
  python3 board.py find  REGEX [PAGES]       # search text (case-insensitive), with page + position
  python3 board.py render PAGE [--zoom Z] [--clip x0,y0,x1,y1] [--out FILE]
                                                   # PNG of a page or region (coords in PDF points, or 0-1 fractions)
  python3 board.py tiles PAGE [--rows N] [--cols M] [--zoom Z]
                                                   # split a page into readable PNG tiles (for viewing with Read)
  python3 board.py ocr PAGE [--zoom Z] [--rows N]
                                                   # OCR the rendered page (for text inside images / pages with no text layer)
  python3 board.py ocrimg IMG [IMG ...]       # OCR any image file, e.g. a screenshot

PAGES: "5", "2-4", "1,3,7" (1-based). Default: all.
Positions are shown as [x%,y%] of the page, origin top-left, so you can map text to regions of the frame.
Uses the newest *.pdf in this folder (or --pdf FILE). Images go to a temp folder unless --out is given.
"""
import glob, os, re, subprocess, sys, tempfile
import fitz  # PyMuPDF

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(tempfile.gettempdir(), "g13-board")

# Apple Vision OCR via JXA (swiftc is broken on this Mac, osascript works).
# Output per image: "=== path WxH", then "x y w h conf<TAB>text" (normalised 0..1, origin top-left).
OCR_JS = r"""
ObjC.import('Foundation');
ObjC.import('Vision');
ObjC.import('AppKit');

function run(argv) {
  const out = [];
  for (const path of argv) {
    const url = $.NSURL.fileURLWithPath(path);
    const rep = $.NSBitmapImageRep.imageRepWithContentsOfFile(path);
    const w = rep.isNil() ? '?' : rep.pixelsWide, h = rep.isNil() ? '?' : rep.pixelsHigh;
    const req = $.VNRecognizeTextRequest.alloc.init;
    req.recognitionLevel = 0; // accurate
    req.usesLanguageCorrection = true;
    req.recognitionLanguages = $(['en-US', 'de-DE', 'fr-FR']);
    const handler = $.VNImageRequestHandler.alloc.initWithURLOptions(url, $({}));
    const err = Ref();
    const ok = handler.performRequestsError($([req]), err);
    const res = req.results;
    if (!ok && (res.isNil() || res.count === 0)) {
      let msg = 'unknown';
      try { msg = ObjC.unwrap(err[0].localizedDescription); } catch (e) { msg = String(e); }
      out.push('=== ' + path + ' ERROR: ' + msg + ' (ok=' + ok + ')');
      continue;
    }
    out.push('=== ' + path + ' ' + w + 'x' + h);
    const rows = [];
    for (let i = 0; i < res.count; i++) {
      const o = res.objectAtIndex(i);
      const c = o.topCandidates(1).objectAtIndex(0);
      const bb = o.boundingBox;
      rows.push({
        x: bb.origin.x, y: 1 - (bb.origin.y + bb.size.height), w: bb.size.width, h: bb.size.height,
        conf: c.confidence, text: ObjC.unwrap(c.string)
      });
    }
    rows.sort((a, b) => (Math.abs(a.y - b.y) > 0.01 ? a.y - b.y : a.x - b.x));
    for (const r of rows) {
      out.push([r.x, r.y, r.w, r.h].map(v => v.toFixed(3)).join(' ') + ' ' + r.conf.toFixed(2) + '\t' + r.text);
    }
  }
  return out.join('\n');
}
"""


def ocr(paths):
    js = os.path.join(WORK, "ocr.js")
    with open(js, "w") as f:
        f.write(OCR_JS)
    res = subprocess.run(["osascript", "-l", "JavaScript", js, *paths], capture_output=True, text=True)
    return res.stdout or res.stderr


def pages_arg(s, n):
    if not s:
        return list(range(1, n + 1))
    out = []
    for part in s.split(","):
        if "-" in part:
            a, b = part.split("-")
            out += range(int(a), int(b) + 1)
        else:
            out.append(int(part))
    return [p for p in out if 1 <= p <= n]


def opt(args, name, default=None, cast=str):
    if name in args:
        i = args.index(name)
        v = args[i + 1]
        del args[i:i + 2]
        return cast(v)
    return default


def blocks(page):
    """Text blocks in reading order: top-to-bottom, then left-to-right within a band."""
    W, H = page.rect.width, page.rect.height
    bl = []
    for b in page.get_text("blocks"):
        x0, y0, x1, y1, txt = b[:5]
        txt = re.sub(r"[ \t​]+", " ", txt).strip()
        txt = re.sub(r"\s*\n\s*", " ", txt)
        if txt:
            bl.append((y0, x0, x1, y1, txt, W, H))
    bl.sort(key=lambda t: (round(t[0] / (H * 0.004)), t[1]))
    return bl


def fmt_block(b):
    y0, x0, x1, y1, txt, W, H = b
    return f"[{100*x0/W:4.0f}%,{100*y0/H:5.1f}%] {txt}"


def render(page, zoom=3.0, clip=None, out=None):
    if clip:
        vals = [float(v) for v in clip.split(",")]
        if all(v <= 1.0 for v in vals):
            r = page.rect
            vals = [vals[0] * r.width, vals[1] * r.height, vals[2] * r.width, vals[3] * r.height]
        clip = fitz.Rect(*vals)
    pix = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=clip, alpha=False)
    pix.save(out)
    return out, pix.width, pix.height


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return
    cmd = args.pop(0)
    os.makedirs(WORK, exist_ok=True)
    if cmd == "ocrimg":
        print(ocr(args))
        return
    pdf = opt(args, "--pdf") or max(glob.glob(os.path.join(HERE, "*.pdf")), key=os.path.getmtime)
    doc = fitz.open(pdf)
    n = len(doc)
    print(f"[{os.path.basename(pdf)}]", file=sys.stderr)

    if cmd == "info":
        for i, p in enumerate(doc, 1):
            t = p.get_text()
            first = next((b[4] for b in blocks(p)), "")[:70]
            print(f"p{i:02d}  {p.rect.width:5.0f}x{p.rect.height:4.0f}pt  chars={len(t):6d}  images={len(p.get_images()):2d}  first: {first}")

    elif cmd == "text":
        for pn in pages_arg(args[0] if args else None, n):
            print(f"\n######## PAGE {pn} ########")
            for b in blocks(doc[pn - 1]):
                print(fmt_block(b))

    elif cmd == "find":
        rx = re.compile(args[0], re.I)
        for pn in pages_arg(args[1] if len(args) > 1 else None, n):
            for b in blocks(doc[pn - 1]):
                if rx.search(b[4]):
                    print(f"p{pn:02d} {fmt_block(b)}")

    elif cmd == "render":
        pn = int(args.pop(0))
        zoom = opt(args, "--zoom", 3.0, float)
        clip = opt(args, "--clip")
        out = opt(args, "--out", os.path.join(WORK, f"p{pn:02d}{'_clip' if clip else ''}.png"))
        print("%s %dx%d" % render(doc[pn - 1], zoom, clip, out))

    elif cmd in ("tiles", "ocr"):
        pn = int(args.pop(0))
        zoom = opt(args, "--zoom", 3.0, float)
        p = doc[pn - 1]
        aspect = p.rect.height / p.rect.width
        rows = opt(args, "--rows", max(1, round(aspect * 1.2)), int)  # ~1.2 tiles per page-width of height
        cols = opt(args, "--cols", max(1, round(1 / aspect)) if aspect < 1 else 1, int)
        outs = []
        for r in range(rows):
            for c in range(cols):
                # small overlap so text on a boundary appears whole in one tile
                y0 = max(0, r / rows - 0.01); y1 = min(1, (r + 1) / rows + 0.01)
                x0 = max(0, c / cols - 0.01); x1 = min(1, (c + 1) / cols + 0.01)
                out = os.path.join(WORK, f"p{pn:02d}_r{r+1}c{c+1}.png")
                render(p, zoom, f"{x0},{y0},{x1},{y1}", out)
                outs.append(out)
                if cmd == "tiles":
                    print(f"{out}   y {100*y0:.0f}-{100*y1:.0f}%  x {100*x0:.0f}-{100*x1:.0f}%")
        if cmd == "ocr":
            print(ocr(outs))

    else:
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
