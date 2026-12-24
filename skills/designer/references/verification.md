# Interaction and layout checks

Choose cases that exercise the change. Watch what happens between states as well as where the controls end up.

## Layout

- Try the window sizes the audience uses, including a shorter or narrower window. Check phone sizes when the project supports them.
- Replace a short name with a long unbroken filename. Check that nearby actions stay reachable and the full name is available when needed.
- Change a count from 9 to 100 or reveal an extra action. Check that the next click still hits the intended target.
- Compare empty, loading, and populated views. Watch for controls that move under the pointer as data arrives.
- Capture screenshots in the browser if HDR makes desktop captures look washed out.

## Interaction

- Complete the main task without a pointer. Check that focus stays visible as the page scrolls.
- Open a dialog, cancel it, and check that focus returns to the trigger or a useful next control if the trigger disappeared.
- Refresh a filtered list halfway down. Check that the same item stays in view and the active filter remains clear.
- Repeat an action while it's pending. Check that the app avoids duplicate work and shows progress.
- Force a recoverable failure with a fixture or test double. Retry without reentering valid input.
