# UI/UX source map

Source scan checked 2026-10. Prefer current standards and official platform guidance for conformance and behavior; use textbooks for process and underlying concepts. This is a synthesis map, not a substitute for licensed full-text study. Do not quote or copy book passages.

## Textbooks and psychology

1. **Rex Hartson & Pardha S. Pyla, _The UX Book: Agile Design for a Quality User Experience_, 3rd ed. (Elsevier, 2025).** Recent course-ready UX lifecycle and practice. [Publisher](https://shop.elsevier.com/books/the-ux-book/hartson/978-0-443-13443-2)
2. **Yvonne Rogers, Helen Sharp & Jenny Preece, _Interaction Design: Beyond Human-Computer Interaction_, 6th ed. (Wiley).** Interaction-design process, research, prototyping, and evaluation. [Publisher](https://www.wiley.com/en-us/shop/general-introductory-computer-science/interaction-design-beyond-human-computer-interaction-6th-edition-p-9781119901099)
3. **Jon Yablonski, _Laws of UX_, 2nd ed. (2024).** Psychology concepts and design methods; use them as context-dependent heuristics, not literal laws. [Author/publisher information](https://jonyablonski.com/articles/2024/laws-of-ux-the-2nd-edition/)

## Standards and accessible interaction

4. **ISO 9241-210:2019, Human-centred design for interactive systems.** Lifecycle-level principles and activities. [ISO](https://www.iso.org/standard/77520.html)
5. **WCAG 2.2.** Testable web-content accessibility success criteria. [W3C Recommendation](https://www.w3.org/TR/WCAG22/)
6. **WAI-ARIA Authoring Practices Guide.** Accessible web-widget patterns and keyboard interaction; prefer native semantics where they suffice. [W3C WAI](https://www.w3.org/WAI/ARIA/apg/)

## Usability and platform/service systems

7. **Nielsen Norman Group, 10 Usability Heuristics.** Heuristic-inspection prompts, not a substitute for user research or testing. [NN/g](https://www.nngroup.com/articles/ten-usability-heuristics/)
8. **Google Material Design 3.** Android-oriented interaction patterns, components, foundations, and tokens. [Google](https://m3.material.io/)
9. **Apple Human Interface Guidelines.** Apple-platform conventions and behaviors. [Apple Developer](https://developer.apple.com/design/human-interface-guidelines/)
10. **Microsoft Fluent 2.** Microsoft product and cross-platform design-system guidance. [Microsoft](https://fluent2.microsoft.design/)
11. **GOV.UK Service Standard.** User needs, accessibility, iteration, and whole-service quality. [GOV.UK](https://www.gov.uk/service-manual/service-standard)
12. **GOV.UK Design System.** Reusable components and patterns for public-service interfaces. [GOV.UK](https://design-system.service.gov.uk/)
13. **U.S. Web Design System (USWDS).** Accessible federal web components, styles, and implementation guidance. [USWDS](https://designsystem.digital.gov/)
14. **Vercel Web Interface Guidelines.** Practical web-interface review criteria; fetch the latest source when performing a code audit. [Source](https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md)

## Source use

- Resolve conflicts in this order: legal/accessibility requirements → platform conventions → user evidence and product constraints → general heuristics/style preference.
- WCAG and ARIA APG apply to web content/widgets; do not blindly map web criteria to native desktop or mobile UI. Use the corresponding platform guidance and assistive-technology tests.
- Re-check links and current versions before making a compliance claim. Summarize in original wording and cite the relevant source when useful.
