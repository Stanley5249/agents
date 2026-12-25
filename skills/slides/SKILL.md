---
name: slides
description: Use when planning, drafting, building, or revising a presentation from notes, research, or a progress update.
---

# Slides

- Stop at the stage the presenter asked for. A request for a draft ends with Markdown.
- In a checkout of [Stanley5249/slides](https://github.com/Stanley5249/slides), read `AGENTS.md` and follow the project links to its slide design and authoring guides first. They decide what goes on a slide and how it looks.
- Look for those guides in the repository when there is no checkout. If you cannot read them, say so and continue with the available material.

## Plan the talk

- Identify the audience, what they already know, and what they should understand or decide.
- Start from what the audience heard last time. Leave out versions and internal names that came and went since then.
- Use earlier talks the presenter liked as examples.
- Check past decisions about the talk before proposing a change.
- Draft the presenter's plan first, then suggest improvements. If there is no plan, propose an outline.
- Ask about the point you are least sure of and keep working on the rest.

## Draft in Markdown

- Separate slides with `---` on its own line, with a blank line before and after it.
- Describe what the audience should notice in each figure and recommend one way to show it. Use the `diagram` skill for diagrams.
- Take terms from the project's glossary, paper, specification, or code.
- Verify each measurement against its source, and check that the presenter can explain it.

## Build and review

- Record the presenter's decisions in one brief on the deck branch and update it when a decision changes.
- Agree on the direction first, then review two or three slides at a time. Suggest improvements for each slide and keep a list of what was deferred.
- Keep a dev server running during the review, and commit after the presenter accepts a change.
- When a slide is confusing, try a better title, order, or figure before adding text.
- Ask before changing the argument or removing evidence that the conclusion needs.
- Inspect the rendered slides in order and check that the audience can follow the explanation from one slide to the next.
- Delete the Markdown draft once the slides replace it.
