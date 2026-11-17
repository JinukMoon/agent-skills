# Problems met while formatting decks — cause and fix

Add a dated row every time a new one shows up. Every row was confirmed on a real deck,
not guessed.

| date | symptom | cause | fix |
|---|---|---|---|
| 2026-11-03 | PowerPoint warns on open: "remove restricted fonts" (제한된 글꼴 제거) | An embedded font has the print/preview-only permission (EOT header fsType = 4 at bytes 32-34 of `ppt/fonts/*.fntdata`). Korean NanumSquare files are like this | `ppt_fontfix.py --drop-embedded`. Trade-off: on a PC without that font PowerPoint substitutes another |
| 2026-11-03 | After changing the Korean font, the line count stays the same but the breaks land elsewhere ("…기반 Large ⏎ Scale…") | The new font has different glyph widths (NanumSquare is narrower than Malgun Gothic). A line-count check misses this | Compare line **content** with `ppt_audit.py --before`. Put the old break back with `ppt_break.py` |
| 2026-11-03 | Merging "NanumSquareOTF Bold" into the family "나눔스퀘어" + b=1 made only the Korean bold; the Latin in the same line stayed regular | That face name was not installed, so the original never rendered bold. Adding b=1 made it bold for real | `ppt_fontfix.py` adds b=1 only when the Latin runs of the same paragraph are bold too. Otherwise it keeps regular weight. Compare with the original render |
| 2026-11-03 | Korean word split mid-word ("에\|너지", "대\|비") | The run has **no `lang` attribute**, so PowerPoint breaks Hangul at any character. Changing `eaLnBrk` (0, 1 or removed) had **no effect** (measured) | Add `lang="ko-KR"` to Hangul runs (`ppt_wrap.py … wordwrap`) |
| 2026-11-03 | English word split mid-word ("migratio\|n") | Master default `latinLnBrk="1"` (allow Latin words to break) | Set `latinLnBrk="0"` on the paragraph (`ppt_wrap.py … wordwrap`) |
| 2026-11-03 | After switching to word wrap, a lone word drops to an extra last line | Whole words now wrap and the line is a few points short | Tighten tracking: `spc=-30` to `-50` (-0.3 to -0.5 pt) restores the line count. Otherwise break before a meaning unit with `ppt_break.py` |
| 2026-11-03 | Hyphenated word split across lines ("Dy-\|doped") | A hyphen is a legal break point | Break before the whole word with `ppt_break.py` |
| 2026-11-03 | Shapes look overlapped in the render | Animated shapes that appear or disappear in turn. A static render shows all of them | Do not "fix" it. Compare with the original render: if the original overlaps too, it is the animation. Only confirm with `ppt_diff.py` |
| 2026-11-03 | The audit flagged a manual line break as a mid-word split, and a narrow 2-line label ("Fold ⏎ 1") as an orphan | Wrapping and Shift+Enter looked the same in the dump | The dump marks Shift+Enter line ends `<BR>`. The orphan check skips boxes narrower than 60 pt |
| 2026-11-03 | Every title box reported "overflows by 2.4 pt" | Template trait (text bounds a bit taller than the box), invisible | The overflow threshold is > 3 pt |

## Notes
- lxml re-serialisation of a slide is safe for animations as long as `<p:timing>` is
  c14n-identical, which `ppt_diff.py` checks.
- Theme fonts: `+mn-lt` / `+mj-lt` resolve through `ppt/theme/theme1.xml`. If the theme's Latin font
  is a Korean face, every "inherited" Latin run uses it. Fix the theme, not just the runs.
- The East Asian theme font is often empty (`<a:ea typeface=""/>`). Korean then comes from
  `<a:font script="Hang" …/>`, and `ppt_fontfix.py` sets that one as well.
- 2026-11-10 — Inserting a slide from another deck (`Slides.InsertFromFile`) with a different slide size: PowerPoint scales shapes (x0.794 here), but text that had **no explicit `sz`** under `<a:spAutoFit/>` came out as a tiny explicit `sz="556"` (5.6 pt). Fix: find runs with that odd size and set source size x scale. Also the destination theme replaces the source theme fonts and title colors, so re-check titles.
- 2026-11-10 — Korean decks often carry `latinLnBrk="1"` on paragraphs. After translating to English this breaks words mid-word ("Splitti/ng"). Set `latinLnBrk="0"` on every pPr/lvlNpPr of translated slides.
- 2026-11-10 — `ppt_diff.py` pairs slides by order, so after inserting slides it reports a false animation FAIL. Match slides by content and compare `<p:timing>` c14n plus the target `spid`s instead.
- 2026-11-10 — Translating Korean labels that were **positioned with leading spaces** (e.g. "           41 편") drifts them sideways once the word length changes ("편" → "papers"); in small circles the text left the circle. Fix: strip the spaces, `algn="ctr"`, and shift the centering window with paragraph `marL`/`marR` (= 2 x offset between text-box center and target-shape center, offsets read from the PowerPoint dump). Check every translated label against its container in a zoomed render.
- 2026-11-11 — `latinLnBrk="0"` did nothing on many paragraphs: they had **no `<a:pPr>`** at all, so a script that only edits existing pPr skips them. Insert an empty `<a:pPr/>` as the first child of every `<a:p>` first.
- 2026-11-11 — The PowerPoint dump (and so the audit) prints **English default shape names** ("Rectangle 29") while the XML stores the localized one ("직사각형 29"); `ppt_wrap.py`/`ppt_break.py` then report 0 hits. Match both names (Rectangle↔직사각형) or match by text.
- 2026-11-11 — `ppt_break.py` breaks at the **first** occurrence of the anchor text in the shape. In a publication list "Interatomic Potentials" hit item 8 instead of item 9. Use an anchor unique within the shape ("through Machine Learning").
- 2026-11-11 — Latin → Arial on a deck whose body face is "나눔스퀘어 Bold" (the 0629 lab template): mapping Bold → Arial Bold made Latin visibly heavier than the Hangul next to it and wrapped 33 boxes ("PART ⏎ 3"). Map "나눔스퀘어 Bold" → Arial regular and only "ExtraBold" → Arial Bold; then one-line labels that still wrap get `wrap="none"`, lines that gained a line get `spc=-40..-50`, and list items that lost a line (number badges beside them) get a Shift+Enter back so the badge rows stay aligned.
- 2026-11-17 — "Font not available: Helvetica Neue" on a deck whose slides are all Arial: the font lived in the **speaker notes** (notes slides + notes master, carried over from a Keynote origin) and `tableStyles.xml`, plus invisible slide run props. `ppt_dump`/`ppt_audit` only read slide text, so they never flag it. Fix: rewrite `typeface="Helvetica…"` → Arial in every `ppt/**.xml` (notes too), leave symbol fonts (Wingdings).
- 2026-11-17 — Two consecutive "build" slides (slide N+1 = slide N plus one more panel): a panel already visible at the end of N had a click-entrance again on N+1, so advancing made it vanish and reappear. Fix: delete that click `par` (and its `bldP`) on N+1 only; `ppt_diff` then reports FAIL for N+1 by design (effects 4 → 3) — check that every other slide is OK.
- 2026-11-17 — After the user re-saves the deck in PowerPoint (e.g. a manual tweak on the Drive copy), every zip part is rewritten: pull that version as the new base (`orig2/`) and apply further steps to it, never re-push an older local build over it.
