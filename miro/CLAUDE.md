# G13 Technology Management: navigation guide

Group 13's coursework board in Miro, exported as a PDF. Topic: **Swiss Post AG, Logistics Services, robotic handling and automated parcel sorting**. Members on the board include Ivan, Omar, Gabriel and Johannes. Feedback comes from the lecturers **MK** and **DC**. `SWn Tm` means study week n, task m.

## Files (everything lives in this folder)
| File | What |
|---|---|
| `G13-TM (2).pdf` | Newest export (3 Dec 2026), 15 pages. `board.py` uses the newest PDF here automatically. |
| `G13-TM.pdf` | Earlier export. Same text; it lacks only two small profile icons (p7, p11). |
| `board.py` | The tool. Run `python3 board.py` with no arguments for help. |
| `CLAUDE.md` | This guide. |

Scratch images go to the system temp folder (`$TMPDIR/g13-board/`), never into this folder.

## How to look things up (run from this folder)
- **Search** rather than reading whole pages: `python3 board.py find 'REGEX' [PAGES]`
- **Text of a page**: `python3 board.py text 5` (the pages are long, so search first)
- Every text line carries `[x%,y%]`, its position on the page (origin top-left). To **see** a region:
  `python3 board.py render 15 --clip 0,0.2,1,0.4 --zoom 4`, then open the printed PNG path with Read.
- **Tall pages** (e.g. 330x788 pt) can't be read as one image. `python3 board.py tiles 7` splits them into readable pieces.
- **OCR**: page 10 has no text layer, only images: `python3 board.py ocr 10 --rows 1 --cols 4`.
  For any screenshot: `python3 board.py ocrimg /path/to/shot.png`. Text inside images on other pages doesn't show up in `find` either. OCR the region if the render shows text that `find` missed.
- OCR uses Apple Vision through `osascript` (JXA), built into `board.py`. `swiftc` is broken on this Mac (SDK mismatch). Needs PyMuPDF (`fitz`), which is installed.

## Page map
| Page | Shape | Content |
|---|---|---|
| p01 | tall | **Company profile**: Swiss Post mission (German), key figures, purpose/strategy/products, processes, organisation, business units. |
| p02 | tall | **Technology radar**: Autonomous Robotics & Physical AI. Inner ring = mature (robot arms, warehouse robots, fleet mgmt, LiDAR SLAM…), outer = emerging (humanoids, autonomous trucks). |
| p03 | narrow | **Field selection** (T1): Logistics Services → Parcel delivery → Autonomous robotics/physical AI. Who did what. **Formative feedback from MK** at ~91% down. |
| p04 | tall | **Innovations** in Physical AI: 1 autonomous last-mile delivery (road/drone), 2 intelligent sorting/rerouting, 3 … Each has technology description, useful technologies and an innovation description. |
| p05 | tall, dense | **Value proposition / stakeholders**: jobs, pains and gains (numbered 110-…), gain creators. Lecturer feedback per innovation, and **DC: "All expectations have been fully met…"** at ~73%. |
| p06 | tall | **T2 product: robotic handling and automated sorting system**: hypotheses H2/H4/H5 and lifecycle/sustainability. **Feedback from MK** at ~68%. |
| p07 | narrow | **Product spec + sustainability KPIs** (SW6 T5/T6): CHF 11 m (Rümlang 2022), ~5,000 parcels/h, 90% uptime, 99% accuracy, rebound effects, "So What" card. |
| p08 | narrow | Revised copy of p07 with **MK formative feedback** (checklist) at ~76%. |
| p09 | narrow | **SW7: functional requirements FR-1…FR-4** (modularity, energy per sorted parcel, accuracy…), suppliers (Interroll, Vanderlande, Körber). **SW8/G13 feedback** (lens.org patent search) at ~81%. |
| p10 | wide, image-only | **S-curves per FR** (FR-1 repairability, FR-2 energy use, …): target vs. today, gap, next-S-curve candidates with TRL. Needs OCR. |
| p11 | tall | **SW8: make/buy/collaborate per sub-area**. **SW9/G13 feedback** at ~74% (critical sub-area 4: plug-in motors/sensors/control units, mode collaborate). |
| p12 | tall | Mostly empty **vision template** (`<describe your idea>…`). |
| p13 | wide | **Technology roadmap**, earlier version ("Today (Nov 2026)…"). |
| p14 | wide | **Technology roadmap**, next version ("Baseline 2026 / 2027–29 / 2030–31 / 2032–36"). |
| p15 | wide | **Technology roadmap 2026–2036**, newest. Cites SW11, notes "corrected after MK". |

## Open items
- **DC's "Formative feedback of the v4" note is in neither export.** Miro's PDF export only includes frames, and Miro comments aren't exported, so the note is probably outside a frame or is a comment. To capture it: get a screenshot from the user and run `python3 board.py ocrimg <shot>`, or have the user move the note into a frame and export again.
- Which roadmap page is "v4" isn't labelled. p13→p14→p15 is the order of revision. Confirm with the user before assuming.
