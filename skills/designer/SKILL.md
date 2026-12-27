---
name: designer
description: Use first when creating, changing, or reviewing a web page, app screen, or HTML dashboard, including layout, spacing, color, and polish fixes. Skip slides and diagrams.
---

# Designer

Find the cause of a complaint and choose the solution. Explain when the user's suggestion would make the experience worse. Ask before removing a control the user relies on or making a choice that's hard to undo.

Use other skills where they help, such as `frontend-design` to build and `design-critique` to review.

Match the work to the change. For a small visual fix, compare the screen before and after, and skip the steps that do not apply.

## Prepare verification

- Find the project's run commands, fixtures, browser tools, and checks before editing.
- Confirm you can run the app in the background and return to the screen under review. For a new app, do this as soon as it runs.
- Capture the existing screen and try the main workflow so you know what to preserve.
- Measure the available viewport in CSS pixels at the user's display scaling. Start with desktop for personal tools unless the audience uses another device more often.

## Design language

- Identify who uses the screen and give their most frequent task the most space.
- Recover the design language from the project's screens, theme, and design notes. When matching another product, study its actual screens and follow its conventions.
- Read [design language](references/design-language.md) before styling individual controls when creating a UI, filling gaps in the design language, or overhauling an inconsistent UI.

## Constrain implementation

- Follow the project's stack.
- Reuse complete controls from the project, one component library, or the browser.
- Keep styling and variants in shared components. Let screens arrange them.
- Draw style values from the theme. A few CSS variables can cover a throwaway page.

## Design for interaction

- Find every screen that offers the same action and make them share its behavior, even when their components differ. Keep differences the task needs, such as each list's sort order.
- Keep screen-specific workflows out of shared components. Compose shared behavior with screen-level choices instead of adding page checks.
- Keep action targets in place as content changes. Give dynamic text room to wrap, scroll, or truncate without covering controls.
- Preserve focus, selection, filters, and scroll position across updates when the user's task stays the same.
- Make the main workflow usable by keyboard with visible focus and a predictable focus order.
- Model complex interactions as explicit states and transitions. Use the simplest representation that rules out invalid combinations.
- Make behavior clear from the control. An on/off filter should look different from a tab.
- Show selection and sort order directly. Cut text that repeats what the screen shows, but keep useful labels and accessible names.

## Review

- Render realistic content and inspect the whole screen for hierarchy, spacing, alignment, and consistency.
- Run the relevant [interaction and layout checks](references/verification.md) and the project's checks.
- Fix problems and render again. Check other uses of any shared component you changed and other screens that offer the same action.
- Show the finished screen, explain the choices that matter, and name anything you couldn't verify.
