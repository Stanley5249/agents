---
name: diagram
description: Use when planning, drawing, or reviewing diagrams, including diagrams for slides and documents.
---

# Diagram

## Plan

- Choose the view that makes the point clear. Prefer prose, lists or tables when equally effective.
- Check existing systems against source. Mark proposals.
- Split levels of detail across diagrams.
- Sketch in ASCII when agreement is needed first.
- Default to Mermaid. Use SVG or HTML for meaningful geometry and plotting libraries for measurements.

## Draw

- Order events along one axis.
- Separate distinct items visually.
- Scale lengths and sizes proportionally or mark them "not to scale".
- Compare paths side by side. Keep positions stable across diagrams.
- Group by ownership or execution. Minimize crossings and nesting.
- Improve layout before cutting useful technical detail.
- Put code names beside the parts they label. Avoid repeating surrounding text.

| Shape or line     | Meaning                                |
| ----------------- | -------------------------------------- |
| Rectangle         | Function, type, module, hardware part  |
| Rounded rectangle | Data in memory, buffer, queue          |
| Cylinder          | Stored data                            |
| Double border     | Executable                             |
| Dashed border     | Abstract component                     |
| Diamond           | Decision                               |
| Enclosing box     | Ownership or execution boundary        |
| Solid arrow       | Data flow                              |
| Dashed arrow      | Control, lifecycle, or synchronization |

## Color

- Start gray. Highlight only differences readers need to notice. Give each color one meaning.
- Compare designs with unchanged parts in the default color, changes in yellow and additions in green.

## Review

- Check readability without narration at final rendered size.
- Verify names, arrows and boundaries against source.
