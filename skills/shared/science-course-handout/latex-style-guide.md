# LaTeX Style Guide

## Compilation engine

Use **XeLaTeX** as the default compiler. The handout contains Chinese and English mixed content, so XeLaTeX is required for reliable font support.

## Document class

```latex
\documentclass[12pt,a4paper]{ctexbook}
```

For shorter booklets, `ctexart` may be used, but the default should be `ctexbook` because the handout is chapter-based.

## Font requirements

Use Microsoft YaHei as the main Chinese font.

```latex
\setCJKmainfont{Microsoft YaHei}
\setCJKsansfont{Microsoft YaHei}
\setCJKmonofont{Microsoft YaHei}
```

If Microsoft YaHei is not available on the compiling machine, provide fallback instructions.

## Font size

Use 12pt as the base font size.

## Line spacing

Use one-and-a-half line spacing:

```latex
\usepackage{setspace}
\onehalfspacing
```

## Required packages

```latex
\usepackage{geometry}
\usepackage{setspace}
\usepackage{amsmath, amssymb, amsfonts}
\usepackage{mathtools}
\usepackage{physics}
\usepackage{siunitx}
\usepackage{graphicx}
\usepackage{xcolor}
\usepackage{tcolorbox}
\usepackage{enumitem}
\usepackage{booktabs}
\usepackage{array}
\usepackage{multicol}
\usepackage{hyperref}
\usepackage{fancyhdr}
\usepackage{titlesec}
\usepackage{ifthen}
```

## 图像绘制

所有理科学科图像（几何图形、函数图像、流程图、电路图、化学结构、实验装置图等）统一使用 **Python（matplotlib）** 绘制，导出为 PDF，再通过 `\includegraphics` 引入 LaTeX。

### 外部图像文件管理

所有 matplotlib 生成的图像文件统一存放在 `figures/` 目录下，命名规则：`{章节编号}-{描述}.pdf`（如 `03-quadratic-graph.pdf`、`05-force-diagram.pdf`）。

### LaTeX 图像引入

```latex
\usepackage{graphicx}
```

图像通过 `\includegraphics` 命令引入 LaTeX 文档，无需额外的 LaTeX 绘图宏包。

## Page layout

```latex
\geometry{
  a4paper,
  left=2.2cm,
  right=2.2cm,
  top=2.2cm,
  bottom=2.2cm
}
```

## Visual style

Use clean educational boxes:

- Learning objectives box
- Key idea box
- Worked example box
- Practice box
- Exam tip box
- Common mistake box
- Success criteria box
- Homework box

## Mathematical formatting

Use standard LaTeX math notation. For generated Markdown explanations outside LaTeX, all math must be written using double-dollar math delimiters only. Inside LaTeX source files, use normal LaTeX math syntax.

## Diagrams

When a question needs a graph, geometric diagram, circuit, experimental setup, or visual model, generate the image using **Python (matplotlib)** and include it with `\includegraphics`:

- 所有图像（几何图形、函数曲线、流程图、电路图、化学结构、实验装置图等）统一使用 matplotlib 绘制，导出 PDF 引入。
- **数据表**：使用 LaTeX `booktabs` 表格。

Do not replace necessary diagrams with purely textual descriptions.

## File structure

```text
course-handout/
├── main-student.tex
├── main-teacher.tex
├── macros.tex
├── chapters/
│   ├── chapter01.tex
│   ├── chapter02.tex
│   ├── chapter03.tex
│   └── formula-vocabulary.tex
└── figures/
```
