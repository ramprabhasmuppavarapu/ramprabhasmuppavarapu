# Portfolio design system

Use the midnight navy panel and broad margins for identity graphics. Use a white or navy reading surface, slate supporting copy, and blue for links and emphasis. The site follows the device color preference, and SVG artwork uses a solid background so its text stays readable against either GitHub theme.

| Role | Light mode | Dark mode |
|---|---|---|
| Page | #F8FAFF | #0C1728 |
| Surface | #FFFFFF | #15243A |
| Title and body | #18263B | #F8FAFF |
| Supporting copy | #475973 | #BAC8DA |
| Link | #27568C | #A7CAF8 |
| Divider | #D5DFED | #354963 |
| Brand panel | #101D32 | #101D32 |
| Brand accent | #9FC3F1 | #9FC3F1 |

Use Georgia for display headings and the system sans-serif font for body copy. Use one H1 on each page. Lead with a visible decision, purpose, or deliverable. Keep paragraphs short, tables focused, and section headings descriptive. Use bold for key results and code formatting for commands and paths.

## Repository README template

~~~markdown
# Project name

One sentence describing the question and intended audience.

![Descriptive alternative text](relative/path/to/cover.svg)

## Decision and findings

Identify the decision. State the result with the time range, data source,
and limitations.

## Run locally

List prerequisites, installation, test, and launch commands.

## Method and validation

Link the architecture, data definitions, tests, and any benchmark.

## Documentation

Link requirements, acceptance criteria, and supporting analysis.
~~~

## Asset rules

- Use `assets/profile-banner.svg` once on the profile. Its viewbox is 1200 × 300.
- Use the six 840 × 360 covers as case-study sections. Use adjacent text for their navigation labels.
- Use the 40 × 40 icon family alongside visible tool names. The line icons are original pictograms.
- Use the 1280 × 640 PNGs in `assets/social/` for GitHub repository social previews. SVG masters share the same file names.
- Use `assets/avatar.png` as the optional profile monogram. Keep the current photograph if preferred.
- Give informative standalone artwork descriptive alternative text. Use empty alternative text for an image whose linked heading already communicates its purpose.
- Keep the navy artboard fully opaque. Avoid colored statistics badges, motion, external font requests, and auto-updating widgets.

Regenerate editable SVGs with `python make_assets.py`. To render a PNG, open its SVG locally in a browser with a viewport matching the SVG dimensions and capture the artwork at 1× with no margins. Use only verified education and public project facts in profile copy.
