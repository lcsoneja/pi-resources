# Study companion for a handout

The booklet is the source of truth; the companion is how it gets studied. Build both PDFs first, then render from those exact files.

## 1. Pages

- `pdfinfo` for page counts; one deck per booklet (`student`, `teacher`).
- `pdftoppm -jpeg -r 120 -jpegopt quality=86 -f N -l N` per page into `slides/<deck>/`; `-r 34` into `slides/thumbs/`.
- Pad names to the digit count of the largest page number (`p-001.jpg` for 100+ pages, `p-01.jpg` below that). Mixed widths break every path.

## 2. Text

Use the LaTeX sources, not OCR: they already hold the clean text and survive recompilation.

- Title: the chapter `\chapter`/`\section` heading on that page.
- Body: learning objectives, worked-example statements, practice and homework question stems. Drop macro definitions, figure-only pages, and answer keys from the student deck.
- Store `{p, t, b, n}` with `n` a one-line takeaway.
- Teacher deck: keep solutions in `b` and set `role: "teacher"` so the pane warns that answers are visible.

```json
{"decks":[{"key":"student","label":"Student","slides":[{"p":12,"t":"2.3 Quadratic graphs","b":"...","n":"Vertex form shifts the parabola."}]}]}
```

## 3. Shell

Copy `dashboard-template.html` from the `study-copilot` skill references; it is the canonical shell and already carries the four layout states. Map its rail to chapters rather than raw page numbers, keep deck tabs for student/teacher, and store progress per deck in `localStorage`. `panel.html` is the same pane in isolation when a different shell must be kept.

## 4. Pane

Child of `<main>`, third grid column, hideable. Every chat request carries deck, chapter, page, title, takeaway, page text, and the deck role, so the tutor can say "this is the teacher copy, solutions are on screen".

## 5. Bridge

Copy `bridge.mjs` unchanged; default port 4319. No API key in the page. If the bridge cannot start, keep the viewer and notes working and surface the failure in the pane.

## 6. Study tools

- Drill: draw items from the in-class practice and homework questions; the teacher deck is the key. 10-20 items with a timer.
- Export: Markdown of notes plus missed drill items, so the next revision round starts from known gaps.
- Formula chapter: expose it as its own deck; it is the highest-traffic page before an exam.

## Acceptance

Run `references/checklist.md` from the `study-copilot` skill, plus:

1. Both decks render every page, and switching decks keeps notes separate.
2. Rail groups read as chapters, not as page numbers.
3. Chat answers cite the current chapter and never leak teacher solutions into the student deck.
4. Formulas stay readable: MathML or Unicode (`⌊ ⌋`, ×, −), never raw LaTeX or `x_2`.
