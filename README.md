# Tabdeck

![Tabdeck preview](preview.png)

I built this because Firefox's stock Ctrl+Tab panel feels out of place in Zen and ignores your Space color. Tabdeck turns it into a compact row of cards tinted by the active Space, with a clean lighter fill on the selected tab.

It's plain CSS with no blur and no transition delay, so moving between tabs stays instant. If you'd rather skip thumbnails, there's also a Lite mode that turns the panel into a centered icon dock like macOS Cmd+Tab.

## Install

No extra tools or terminal commands needed.

1. [Download userChrome.css](https://github.com/zane-castrence/zen-tabdeck/releases/latest/download/userChrome.css).
2. In Zen, open `about:support`, find "Profile Folder", and click "Open Folder".
3. Open the `chrome` folder inside (create one if it isn't there) and drop `userChrome.css` into it. If you already have a `userChrome.css`, open the downloaded file and paste its contents at the bottom of yours instead.
4. Open `about:config`, search for `toolkit.legacyUserProfileCustomizations.stylesheets`, and make sure it's set to `true`.
5. Go to `Settings > General > Tabs` and turn on "Ctrl+Tab cycles through tabs in recently used order", then restart Zen.

If you already use [Sine](https://github.com/CosmoCreeper/Sine), you can install directly from `zane-castrence/zen-tabdeck` instead.

If you have another Ctrl+Tab mod installed (like Better CtrlTab Panel), disable it so the two don't clash.

## Lite mode (icons only)

Want a smaller icon-only dock without thumbnails? Open `about:config`, type `mod.arc_ctrltab.lite_mode`, pick Boolean, click the `+` button, and set it to `true`. Set it back to `false` anytime to bring thumbnails back.

## Good to know

- Firefox has a hard-coded 200 ms delay before the panel pops up, so a quick tap still jumps straight to your last tab.
- Zen binds `Ctrl+Shift+Tab` to "Show all tabs", which CSS can't override for reverse cycling.
- Built and tested on macOS (Zen 1.25.1b). It should work on Windows and Linux too, I just haven't tested those yet.

<details>
<summary>Install as a local Zen Mod instead (adds a checkbox in Settings)</summary>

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

4. Quit Zen and reopen it. If the panel still looks stock, open `about:support`, click "Clear startup cache", and restart.

</details>
