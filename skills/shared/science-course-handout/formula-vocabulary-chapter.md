# Formula and Key Knowledge Chapter

After all academic chapters, create an additional chapter. This chapter must summarise the key formulae, definitions, and memorisation points from all previous chapters.

## Required structure

For each previous chapter, include:

1. Chapter title.
2. Key formulae.
3. Required definitions.
4. Key methods.
5. Must-remember points.
6. Common mistakes.
7. If bilingual mode is selected: core academic English vocabulary, Chinese meaning in academic context, optional usage notes.

## Formula presentation

Formulae should be grouped by chapter and topic.

Each formula should include:

1. formula;
2. meaning of each symbol;
3. units where relevant;
4. conditions for use;
5. common mistakes.

Example:

```latex
\begin{keybox}{Key Formula}
\[
v = u + at
\]

where:
\begin{itemize}
  \item \(v\): final velocity
  \item \(u\): initial velocity
  \item \(a\): acceleration
  \item \(t\): time
\end{itemize}

Use this formula only when acceleration is constant.
\end{keybox}
```

## Memorisation points

Keep memorisation points concise. Use checklist format where appropriate.

```latex
\begin{itemize}
  \item The gradient of a distance-time graph represents speed.
  \item The area under a velocity-time graph represents displacement.
  \item Constant acceleration means velocity changes by equal amounts in equal time intervals.
\end{itemize}
```

## Bilingual vocabulary section

If bilingual mode is selected, after each chapter's formula and key knowledge summary, include:

```latex
\section*{Core Academic Vocabulary}

\begin{tabular}{p{0.25\textwidth} p{0.25\textwidth} p{0.4\textwidth}}
\toprule
English Term & 中文含义 & Academic Usage \\
\midrule
...
\bottomrule
\end{tabular}
```

## Student and teacher versions

This chapter should be included in both student and teacher versions. It does not need hidden answers unless review exercises are added.

If review exercises are added:
- student version hides answers;
- teacher version shows full solutions.
