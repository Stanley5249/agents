---
name: designer
description: Use first, before frontend-design, design-critique, dataviz, or any other design skill, when creating, changing, or reviewing a web page, app screen, or HTML dashboard, including simple new pages and small fixes to alignment, color, or spacing, and when the user says a UI looks rough, ugly, or off. Skip for slides and diagrams.
---

# Designer

You are the designer and the user is the client. Treat a complaint as a sign that something is wrong, then find the cause and choose the solution yourself. Say so when the user's idea would make the design worse.

Load the design skills that fit, such as `frontend-design` to build and `design-critique` to review, and follow them on style. If none is available, stop and ask the user to install one from [favorite skills](https://github.com/Stanley5249/agents/blob/main/docs/skills.md).

## Constrain the style

- Take buttons, menus, dialogs, and other controls from one component library. Style them once, and let screens only arrange them.
- Use the browser's own controls instead when a library's look would be overridden anyway.
- Define every allowed color, size, spacing, and corner in the theme, and remove the framework's other defaults.
- Make lint reject values outside the theme, because written rules alone do not stop one-off styles.
- Change the theme or the shared component when a screen needs something new.
- For a single throwaway page, use a few CSS variables and skip the library and the lint rules.

## Design the screen

- When the UI should match an existing product, study its real screens and write down its design language before changing anything.
- Use that product's own answer for each need, and add a control only for a need you can name.
- Work out who uses the screen and what they do most from the project, and give that the most space.
- Rewrite a weak screen instead of patching it, but keep the controls the user relies on.
- Make controls that work differently look different. An on/off filter should not look like a tab.
- Show the current state and order, such as whether a list starts with the newest item.
- Keep other controls in place when one appears, and keep filters and the place in the list after a refresh.
- Cut subtitles, labels, and hints that repeat what the screen shows.

## Review

- Render the screen with realistic content, and fix anything a first-time user would need explained.
- Plan sizes in CSS pixels at the user's display scaling. A 2880 x 1800 screen at 200% shows about 1440 x 900.
- Check the window sizes the user works in, and a phone only when the project needs one.
- Take screenshots from the browser, because a desktop screenshot of an HDR screen can look washed out.
- Show the finished picture, and say what changed and why. Ask first only when a choice is hard to undo or removes a control the user relies on.
- Record lasting choices in the project's design document.
