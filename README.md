# Tabdeck

![Tabdeck preview](preview.png)

I built this because Firefox's stock Ctrl+Tab panel feels out of place in Zen and ignores your Space color. Tabdeck turns it into a compact row of cards tinted by the active Space, with a clean lighter fill on the selected tab.

It's plain CSS with no blur and no transition delay, so moving between tabs stays instant. If you'd rather skip thumbnails, there's also a Lite mode that turns the panel into a centered icon dock like macOS Cmd+Tab.

## Setup

1. Install Tabdeck from Zen Mods (`Settings > Zen Mods > Explore Mods`).
2. Go to `Settings > General > Tabs` and turn on "Ctrl+Tab cycles through tabs in recently used order".
3. Disable any other Ctrl+Tab mod (like Better CtrlTab Panel) so they don't fight each other.

## Options

In `Settings > Zen Mods > Tabdeck`, you can toggle "Lite mode (icons only, no thumbnails)" if you want a smaller dock without tab previews.

## Good to know

- Firefox has a hard-coded 200 ms delay before the panel pops up, so a quick tap still jumps straight to your last tab.
- Zen binds `Ctrl+Shift+Tab` to "Show all tabs", which CSS can't override for reverse cycling.
- Built and tested on macOS (Zen 1.25.1b). It should work on Windows and Linux too, I just haven't tested those yet.

<details>
<summary>Manual install (for local testing)</summary>

1. Open `about:support` in Zen, find "Profile Folder", and click "Open Folder".
2. Create `chrome/zen-themes/b3c1f8a2-6d4e-4f7a-9a52-2e7c1d0a8f31/` and copy `chrome.css`, `preferences.json`, and `theme.json` inside.
3. Open (or create) `zen-themes.json` in the profile root and add this entry next to any existing ones:

```json
"b3c1f8a2-6d4e-4f7a-9a52-2e7c1d0a8f31": {
  "id": "b3c1f8a2-6d4e-4f7a-9a52-2e7c1d0a8f31",
  "name": "Tabdeck",
  "author": "Zane",
  "version": "0.8.0",
  "enabled": true,
  "isLocal": true,
  "style": "chrome.css",
  "preferences": "preferences.json"
}
```

4. Quit Zen (`Cmd+Q`) and reopen it. If the panel still looks stock, open `about:support`, click "Clear startup cache", and restart.

</details>
