# Chapter Structure Requirements

Each chapter must be generated as a standalone LaTeX source file.

## Required chapter structure

Each chapter must include the following sections.

### 1. Chapter title

Use a clear title aligned with the syllabus topic.

```latex
\chapter{Quadratic Functions}
```

### 2. Learning objectives

Use a boxed or highlighted list. Learning objectives should be concrete and measurable.

Examples:
- Understand the standard, factorised, and completed-square forms of a quadratic function.
- Sketch the graph of a quadratic function using key features.
- Solve quadratic equations using factorisation, completing the square, and the quadratic formula.
- Apply quadratic models to exam-style problems.

### 3. Knowledge point sections

Each major knowledge point should include:

1. concise explanation;
2. intuitive visual or numerical interpretation;
3. diagram, graph, model, table, or worked layout when helpful (统一使用 matplotlib 绘制);
4. exam relevance;
5. common misconception where useful.

The explanation must be simple, direct, and classroom-friendly.

**Prefer:** diagrams (统一使用 matplotlib 绘制), graphs, geometric interpretation, number lines, tables, visual models, step-by-step transformation.

**Avoid:** overly abstract definitions without examples, long text-only explanations when a visual would be clearer, unnecessary university-level detail unless requested.

### 4. Worked examples

For each distinct exam question type, include at least one worked example.

Worked examples must include:

1. question statement;
2. method selection;
3. full solution process;
4. final answer;
5. exam tip or common mistake where useful.

Worked examples are shown in both student and teacher versions.

### 5. In-class practice

After each worked example, include exactly three in-class practice questions with the same exam style or same underlying method.

- **Student version:** show questions only; hide answers and solutions.
- **Teacher version:** show full solutions and final answers.

### 6. Success criteria checklist

At the end of each chapter, include a checklist. The checklist should be student-facing and measurable.

Example:
- I can identify the key features of a quadratic graph.
- I can choose a suitable method to solve a quadratic equation.
- I can explain the meaning of the vertex in context.
- I can solve exam-style quadratic modelling questions.

### 7. Homework

Homework must:

1. match the target exam style;
2. cover all key knowledge points in the chapter;
3. include a mix of routine, application, and exam-style questions;
4. be completable by an average student within 2 hours;
5. include diagrams using matplotlib when diagrams are required.

- **Student version:** questions only; no answers.
- **Teacher version:** full solutions and answers.

## Question quantity control

As a default:

- short computational questions: 8 to 12;
- medium exam-style questions: 4 to 6;
- longer structured questions: 2 to 4;
- mixed total workload: around 90 to 120 minutes.

Adjust according to the difficulty and target student level.
