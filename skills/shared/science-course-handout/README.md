# Science Course Handout Skill

A [Claude Code](https://claude.ai/code) skill for creating structured science course teaching handouts in LaTeX. Designed for mathematics, physics, chemistry, biology, and other exam-oriented STEM subjects.

## Features

- **Dual version output** — generates both Student (answers hidden) and Teacher (full solutions) PDFs
- **Bilingual support** — English-only, Chinese-only, or Chinese-English bilingual modes
- **Exam-aligned** — all questions strictly match the target exam's style, difficulty, and command words
- **Chapter-based architecture** — each chapter as a standalone `.tex` source file
- **Rich visuals** — matplotlib (Python) for all scientific diagrams, graphs, circuits, chemical structures, and flowcharts
- **Formula & vocabulary chapter** — auto-generated summary of key formulae, definitions, and academic vocabulary
- **Study companion** — default on-screen dashboard over the finished PDFs: page renders, chapter outline, notes, timed drill, and a local copilot pane backed by the `study-copilot` skill

## Quick Start

1. Copy this directory into your project:

```text
your-project/
└── .claude/
    └── skills/
        └── science-course-handout/
            ├── SKILL.md
            ├── workflow.md
            ├── syllabus-intake.md
            ├── chapter-structure.md
            ├── latex-style-guide.md
            ├── assessment-alignment.md
            ├── language-policy.md
            ├── student-teacher-version-rules.md
            ├── formula-vocabulary-chapter.md
            ├── study-companion.md
            └── templates/
                ├── macros.tex
                ├── main-student.tex
                ├── main-teacher.tex
                └── chapter-template.tex
```

2. In Claude Code, invoke the skill:

```text
Use the science-course-handout skill to create a bilingual IGCSE Physics handout
on Forces and Motion. Target exam: Cambridge IGCSE Physics 0625.
Year 10 students, 2 hours per chapter. Generate the chapter plan first.
```

## Skill Architecture

| File | Purpose |
|---|---|
| `SKILL.md` | Main entry point — triggers, rules, quality checklist |
| `workflow.md` | 8-stage production pipeline (intake → LaTeX output → study companion) |
| `syllabus-intake.md` | 10 mandatory questions to collect before generation |
| `chapter-structure.md` | Fixed 7-section chapter format |
| `latex-style-guide.md` | XeLaTeX, Microsoft YaHei, 12pt, 1.5x line spacing, matplotlib |
| `assessment-alignment.md` | Question difficulty and style aligned to target exam |
| `language-policy.md` | English / Chinese / bilingual mode rules |
| `student-teacher-version-rules.md` | `\ifteacher` boolean switch for answer visibility |
| `formula-vocabulary-chapter.md` | Final chapter: formulae, definitions, vocabulary |
| `study-companion.md` | On-screen dashboard: page renders, `data.json`, pane wiring, acceptance |
| `templates/` | LaTeX templates: macros, main files, chapter template |

## LaTeX Stack

- **Compiler:** XeLaTeX
- **Document class:** `ctexbook` (12pt, A4)
- **Chinese font:** Microsoft YaHei
- **Math:** `amsmath`, `mathtools`, `physics`, `siunitx`
- **Boxes:** `tcolorbox` (8 color-coded educational box styles)
- **Graphics:** matplotlib (Python) for all scientific images, `graphicx` for inclusion in LaTeX
- **Version control:** `\ifteacher` boolean — `\teacherfalse` (student) / `\teachertrue` (teacher)

## Chapter Structure

Each chapter follows a fixed 7-section format:

1. Chapter title
2. Learning objectives (boxed checklist)
3. Knowledge point sections (with diagrams and visual models)
4. Worked examples (one per question type, visible in both versions)
5. In-class practice (3 questions per worked example, answers hidden in student version)
6. Success criteria checklist
7. Homework (90-120 min workload, answers hidden in student version)

## Language Modes

| Mode | Explanation | Academic Content |
|---|---|---|
| English only | All content in English | English |
| Chinese only | All content in Chinese | Chinese |
| Bilingual | Chinese for concepts & intuition | English for questions, solutions, exam terminology |

## License

MIT
