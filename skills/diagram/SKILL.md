---
name: diagram
description: Use when drawing, reviewing, or revising a diagram of architecture, data flow, timing, states, schemas, or hardware, including diagrams for slides and documents.
---

# Diagram

## Plan

- Decide what the reader should see, then choose the view that shows it. Use a sentence, list, or table when it works as well.
- Read the source before drawing an existing system. Mark parts that are only proposed.
- Keep one level of detail per diagram. Split a diagram that needs two.
- Sketch the structure in ASCII when you need to agree on it first.
- Use Mermaid by default. Use SVG or HTML when exact positions or sizes carry meaning, and a plotting library for measured data.

| To show                       | Use           |
| ----------------------------- | ------------- |
| Components and boundaries     | Architecture  |
| How data moves and changes    | Data flow     |
| Who calls whom, in what order | Sequence      |
| What overlaps or waits        | Timeline      |
| Allowed changes of state      | State         |
| Types or tables and links     | Class or ER   |
| Bytes in a file or in memory  | Binary layout |
| Hardware organization         | Block         |

## Draw

- Show order on one axis. Repeating the same drawing for each step hides that one follows the other.
- Keep separate things visibly separate, so three programs do not look like one long bar.
- Draw lengths and sizes in proportion to their values, or say that they are not to scale.
- Place comparable paths side by side, and keep each part in the same place across related diagrams.
- Group parts by what owns or runs them. Avoid crossing lines and unneeded nesting.
- Keep interesting technical details when they fit. Improve the layout before removing them.
- Name parts as the code does. Put each label beside its part, and drop labels that repeat the title or text.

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

- Start in gray. Add a color only for a difference the reader needs to notice, and give it one meaning.
- When comparing two designs, leave kept parts in the default color, and use yellow for changed parts and green for new ones.

## Review

- Render the diagram at its final size and look at it.
- Check that someone new to the system can say what it shows without your explanation.
- Compare names, arrows, and boundaries with the source.
