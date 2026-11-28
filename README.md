# Tabdeck for Zen

A Zen Browser mod that restyles the Ctrl+Tab panel: a card layout inspired by Arc and Dia, tight spacing, Space-colored selection, and an optional icon-only "Lite mode" modeled on the old macOS Cmd+Tab.

CSS only. No animation. Optional blur mode (off by default). It restyles Firefox's built-in panel (`#ctrlTab-panel`), so it adds almost no CPU or GPU cost.

## Install (macOS, about 3 min)

1. In Zen, open `about:support`, find "Profile Folder", click "Open Folder".
2. Create `chrome/zen-themes/b3c1f8a2-6d4e-4f7a-9a52-2e7c1d0a8f31/` and put `chrome.css`, `preferences.json`, and `theme.json` inside.
3. In the profile root, open (or create) `zen-themes.json` and add this entry next to any existing ones:

```json
"b3c1f8a2-6d4e-4f7a-9a52-2e7c1d0a8f31": {
  "id": "b3c1f8a2-6d4e-4f7a-9a52-2e7c1d0a8f31",
  "name": "Tabdeck",
  "author": "Zane",
  "version": "0.4.0",
  "enabled": true,
  "isLocal": true,
  "style": "chrome.css",
  "preferences": "preferences.json"
}
```

4. Quit Zen (Cmd+Q) and reopen. If the panel still looks stock, open `about:support`, click "Clear startup cache", then restart.
5. Settings > General > Tabs: turn ON "Ctrl+Tab cycles through tabs in recently used order".
6. Disable the Better CtrlTab Panel mod if you have it, so the two don't fight.

After you edit `chrome.css`: quit Zen, replace the file, reopen, then switch the mod off and on in Settings > Zen Mods so Zen rebuilds its generated stylesheet.

## Options

Settings > Zen Mods > Tabdeck:

- "Lite mode (icons only, no thumbnails)"
- "Blur mode (frosted glass panel)"

## Known limits

- Firefox waits 200 ms (hard-coded) before showing the panel. CSS cannot change that.
- Ctrl+Shift+Tab is bound to "Show all tabs" in Zen, so reverse cycling needs a core change.
- Tested on macOS only.
