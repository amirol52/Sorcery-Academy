# Sorcery Academy v1.9.8

**Emberfield Academy is now Sorcery Academy.** This release updates the app name and home screen branding. Gameplay and deck-building rules are unchanged from v1.9.7.

## First time playing?

Sorcery Academy is an unofficial offline Android app for learning and practicing Sorcery: Contested Realm. Start with **Start tutorial**, then play **Guided vs AI** to see which cards to play, where to move and why the opponent responds.

- Follow six lessons and 33 practice steps.
- Rewind a guided duel, pick another move and continue from there.
- Choose from 13 built-in decks, or build and save your own from 1,166 catalog entries.
- Edit the Collection for each custom deck and assign a saved deck to the AI.
- Play against a friend on one device, hold cards to read them and rotate for a full-board view.

## What changed

- The Android launcher now shows **Sorcery Academy** under the existing hooded mage icon.
- The home screen displays the transparent Sorcery Academy logo in portrait and landscape.
- The Deck Workshop heading and in-app version labels now use the new branding.

## Install or update

Download **Sorcery-Academy-1.9.8.apk** from the release assets and open it on your Android device.

If you have Emberfield Academy v1.9.7, **install the update without uninstalling the previous version**. The application ID and signing certificate are unchanged so Android can retain your local data. After updating, look for **Sorcery Academy** in the app drawer.

If you see `games.emberfield.academy` in the package details, that is the expected identifier.

## Release checks

- Verified the APK signature, archive integrity, alignment, launcher label and bundled logo.
- Checked the home screen at seven landscape sizes and one portrait size in Chromium.
- Opened both deck lists, confirmed that deck selections survived rotation, and started a duel.

Physical Android 16 testing is still pending. Some advanced card interactions and AI decisions remain approximate. This release does not change those mechanics.

## APK details

| Property | Value |
| --- | --- |
| File | `Sorcery-Academy-1.9.8.apk` |
| Size | 88,799,765 bytes (84.69 MiB) |
| Version code | 28 |
| Application ID | `games.emberfield.academy` |
| Minimum Android version | Android 8.0 (API 26) |
| Target Android version | Android 16 (API 36) |

### SHA-256 checksum

```text
75ba4c8aa3408c6e936723a0653b795350f3f2bbf6f88bcce68dc2f1a20bdfce
```

To verify the download in Windows PowerShell, run the following command in the folder containing the APK and compare the result with the checksum above.

```powershell
Get-FileHash -Algorithm SHA256 .\Sorcery-Academy-1.9.8.apk
```
