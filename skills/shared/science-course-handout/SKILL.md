---
name: science-course-handout
description: Use when the user asks to create, design, generate, structure, or refine science course handouts, exam preparation booklets, mathematics/physics/chemistry/biology teaching notes, bilingual STEM course materials, student/teacher versions, or LaTeX STEM resources - including the default on-screen study companion.
---

# Science Course Handout Skill

## Purpose

This skill helps create a complete set of science course teaching handouts in LaTeX.

The final output must include two PDF versions:

1. **Student Version** — hides all answers for student-completed parts. Worked examples still show the demonstrated solution process. Practice questions, checklist tasks, and homework must not show answers.
2. **Teacher Version** — every question includes the full solution process and final answer, including worked examples, in-class practice, homework, and any assessment-style questions.

## Core requirements

The handout must be designed as a formal course booklet. Content is divided into chapters according to:

1. the user's provided syllabus or exam specification;
2. the number of teaching hours required for each chapter;
3. the target exam's question style and difficulty;
4. the selected language policy.

Each chapter must be generated as a separate LaTeX source file.

## Required reference files

Before creating the handout, read and follow:

- `workflow.md` — complete 7-stage production workflow
- `syllabus-intake.md` — mandatory information to collect before generation
- `chapter-structure.md` — fixed internal structure for every chapter
- `latex-style-guide.md` — LaTeX排版、字体、宏包、绘图规范
- `assessment-alignment.md` — 题目难度和形式对齐目标考试
- `language-policy.md` — English/Chinese/bilingual language rules
- `student-teacher-version-rules.md` — 学生版与教师版答案显示规则
- `formula-vocabulary-chapter.md` — 公式、背诵知识点、核心词汇章节规则
- `study-companion.md` — on-screen study dashboard contract

## Mandatory pre-generation process

Before generating chapter content, do NOT start writing the full handout immediately.

First collect the following information from the user:

1. Subject.
2. Target exam or curriculum.
3. Official syllabus or list of required topics.
4. Student level or grade.
5. Total course duration.
6. Desired teaching hours per chapter.
7. Language mode: English only / Chinese only / Chinese-English bilingual.
8. Desired depth: foundation / standard exam preparation / advanced-extension.
9. Whether diagrams, graphs, geometric figures, experimental setups, or data tables are expected.
10. Any preferred textbook, exam board, or sample paper style.

If the user has not provided a syllabus, ask for it first or help draft a provisional syllabus and clearly mark it as provisional.

## Output expectations

The final project should include:

1. A proposed chapter breakdown.
2. Separate `.tex` source files for every chapter.
3. A student version main LaTeX file (`main-student.tex`).
4. A teacher version main LaTeX file (`main-teacher.tex`).
5. A shared macro/style file (`macros.tex`).
6. A final formula and key knowledge chapter.
7. If bilingual mode is selected, a core academic vocabulary list for each chapter.

## Important behavior rules

- Do not invent exam requirements when a target exam specification is provided.
- Do not make questions easier or harder than the target exam standard unless the user asks for differentiation.
- Do not replace necessary diagrams with long text descriptions.
- 所有理科学科图像（几何图形、函数图像、流程图、电路图、化学结构、实验装置图等）统一使用 Python（matplotlib）绘制，导出为 PDF 或 PNG，再通过 `\includegraphics` 引入 LaTeX。
- Use concise, direct, and visually intuitive explanations.
- Prefer graphical reasoning, number lines, diagrams, tables, charts, and visual models when suitable.
- All generated problems must have complete solutions in the teacher version.
- Student version must hide answers for practice and homework.

## Study companion dashboard (default)

PDF booklets are studied on screen, so ship one companion next to them: the real pages, a hideable outline, notes, a timed drill, and a chat pane that answers questions about the current page.

- Build it unless the user says the handout is print-only or declines it.
- Reuse the `study-copilot` skill (user skills directory) for the executable parts: start from `references/dashboard-template.html`, plus `references/bridge.mjs` and `references/checklist.md`. Copy those files; do not rewrite the shell, pane, or bridge from scratch.
- Handout-specific steps: `study-companion.md`.
- If `study-copilot` is unavailable, ship the viewer alone and say so. Never put a provider API key in the page.

## Quality checklist before final output

Before finalising any chapter, verify:

1. The chapter matches the confirmed syllabus.
2. The chapter duration matches the user's requested teaching hours.
3. Learning objectives are measurable.
4. Each knowledge point has a clear explanation.
5. Visuals are used where they improve understanding.
6. Each exam question type has a worked example.
7. Each worked example is followed by exactly three similar in-class practice questions.
8. Student version hides all practice and homework answers.
9. Teacher version includes complete solutions for all questions.
10. Homework can be completed by an average student within 2 hours.
11. The difficulty matches the target exam standard.
12. 所有图像统一使用 matplotlib 生成。
13. Language mode is followed consistently.
14. The final formula and key knowledge chapter is included.
15. Bilingual vocabulary lists are included when bilingual mode is selected.
16. The companion renders every in-scope page, and outline and pane each hide without collapsing the stage.
17. Companion chat sees the current page and shows Pi-reported tokens and cost; no API key is in the page.
