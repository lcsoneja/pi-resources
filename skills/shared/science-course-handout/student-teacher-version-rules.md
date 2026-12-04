# Student and Teacher Version Rules

The final handout must support two versions: Student Version and Teacher Version.

## Student Version

The student version must include:
- chapter explanations;
- learning objectives;
- knowledge point explanations;
- diagrams and visual models;
- worked examples with full demonstrated solutions;
- in-class practice questions without answers;
- success criteria checklist;
- homework questions without answers;
- formula and key knowledge chapter;
- vocabulary chapter if bilingual mode is used.

The student version must **not** include:
- answers to in-class practice;
- solutions to in-class practice;
- answers to homework;
- solutions to homework;
- teacher notes;
- marking schemes.

## Teacher Version

The teacher version must include:
- everything in the student version;
- full solutions to all in-class practice questions;
- full solutions to all homework questions;
- final answers;
- marking hints where useful;
- common student errors;
- suggested teaching notes where useful.

## Version implementation

Use a shared macro:

```latex
\newif\ifteacher
```

In `main-student.tex`:

```latex
\teacherfalse
```

In `main-teacher.tex`:

```latex
\teachertrue
```

Then use:

```latex
\ifteacher
Teacher-only content here.
\fi
```

## Worked examples

Worked example solutions must be visible in **both versions** because they are part of classroom demonstration. Use a separate environment for worked examples instead of hiding their solutions.

## Practice and homework solutions

Practice and homework solutions must be wrapped in teacher-only blocks.

```latex
\begin{practice}
Question here.
\end{practice}

\ifteacher
\begin{solution}
Full solution here.
\end{solution}
\fi
```

## Answer integrity

Every question must have a corresponding solution in the teacher version.

Before finalising a chapter, check:

1. Every worked example has a full demonstrated solution.
2. Every practice question has a teacher-only solution.
3. Every homework question has a teacher-only solution.
4. No hidden answer accidentally appears in the student version.
