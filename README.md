<p align="center"><img src="assets/web/academy.png" alt="Sorcery Academy" width="320"></p>

[Download Android APK](https://github.com/amirol52/Sorcery-Academy/releases/download/v2.0.9/Sorcery-Academy-2.0.9-public.apk) · [Full 2.0.9 source](https://github.com/amirol52/Sorcery-Academy/releases/download/v2.0.9/Sorcery-Academy-2.0.9-public-source.zip)

**An unofficial Android practice app for Sorcery: Contested Realm.** Learn the game in short lessons, play offline against the AI, or test a deck against a friend on the same device.

The **Guided vs AI** mode lets you explore a decision twice. After the AI takes its turn, go back to one of your moves, try a different play, and see how the opponent responds.

**Current version** · [2.0.9 release notes](RELEASE_NOTES.md) · Android 8.0 or later · Targets Android 16

## Screenshots

### Home

Choose decks for both players, start a tutorial or jump into a duel.

![Sorcery Academy home screen with deck selection and duel controls](home-209.png)

### Battlefield

Follow the highlighted move in a guided duel against the AI. The board, your hand and the coach’s instructions share one landscape screen.

![Guided duel showing the battlefield, cards in hand and turn instructions](docs/battlefield.png)

### Card library

Search 1,166 cards on the left while editing a copy of the Frost Mage deck on the right. Switch to **Collection** to change its reserve cards.

![Deck Workshop with the searchable card list beside a Frost Mage deck](docs/card-library.png)

## Features

- **Online duel beta** lets you share a private room link with a friend. Use the same version, keep both apps open and share only with trusted players. Both clients process the full game state. Public relays may time out.
- **Audio and animation** give each draw, placement, spell, attack and hit its own effect. Tap the music note to set separate music and effects levels or choose a local track.
- **Learn the rules** with six lessons, 33 practice steps and an in-game field guide.
- **Practice against the AI** at your own pace. See the opponent’s cards and targets as it acts, then advance when you’re ready.
- **Try a different move** by rewinding a guided duel and continuing from an earlier decision.
- **Test a matchup** with 13 built-in decks or assign custom decks to either side, including mirror matches.
- **Build decks offline** with a searchable catalog of 1,166 entries. Save multiple lists, edit their Collections and keep the originals intact.
- **Play with a friend** on one device using local two-player mode.
- **Read cards on a phone** with press-and-hold magnification and a landscape view of the board and your hand.

## Install or update

1. Open **Releases** on this repository and choose **v2.0.9**.
2. Under **Assets**, download `Sorcery-Academy-2.0.9-public.apk` to your Android device.
3. Open the APK and follow Android’s installation prompts. If prompted, allow the browser or file manager you used to install this APK.
4. Launch **Sorcery Academy** using the hooded mage icon.

Users of Sorcery Touch Music v2.0.3–2.0.8 with matching signatures can update in place. Older packages use separate storage. Keep your earlier installation to preserve its saves.

The card catalog, artwork and built-in decks are included. You can start a duel offline without importing a JSON file.

## Play your first duel

| Choose | What you can do |
| --- | --- |
| **Start tutorial** | Learn the basics through six lessons and 33 practice steps. |
| **Guided vs AI** | Follow highlighted cards and targets, read the reasoning behind moves, and advance the AI one step at a time. |
| **Versus AI** | Choose both decks and play a regular duel against the computer. |
| **Local two-player** | Pass one Android device between two players. |

For a first match, choose **Frost Mage** for yourself and **Lavamancer** for your opponent. Tap **Guided vs AI**, confirm your opening hand, and follow the highlighted actions.

- **Read a card** by holding it down. Release to return to the board.
- **Review a turn** with **Back** in a guided duel. Choose **Play from here** on a player move to try another action.
- **See the battlefield and hand together** by turning your device sideways.
- **Check remaining Collection cards** in **Storyline**. In landscape, open **Menu** first.
- **Continue a saved duel** by choosing **Save duel** when available, then **Resume save** on the home screen.

## Build and test a deck

The **Deck Workshop** includes 1,166 catalog entries and 13 built-in deck lists. In landscape, the card browser and your deck appear side by side.

1. Open **Deck Workshop** and select **Precons** to edit a copy of a built-in list. For a fresh deck, choose **My decks → New deck**.
2. Search by name or use the filters. Switch between **Main deck** and **Collection** to choose where cards go.
3. Tap **Save deck** and enter a name. Use a different name to keep a separate copy. The original built-in list stays unchanged.
4. In **My decks**, select **Use for me** or **Use for AI**. You can assign the same saved deck to both sides.
5. Return to the duel screen and start a match.

### Deck requirements in the app

| Deck type | Avatar | Minimum sites | Minimum spells |
| --- | ---: | ---: | ---: |
| New custom decks and standard copies | 1 | 30 | 60 |
| Copies of Geomancer, Necromancer, Persecutor or Savior starter lists | 1 | 16 | 36 |

You can save unfinished decks as drafts. Once a deck meets its requirements, it appears in the duel selectors. Each deck can have up to **10 Collection cards**. Rarity limits count copies across the main deck and Collection together. Collection cards stay outside the draw piles until a supported effect accesses them.

### Built-in decks

| Starter lists | Additional lists |
| --- | --- |
| Frost Mage | War-Mage · Battlemage |
| Lavamancer | Mist Druid · Pete |
| Geomancer | MISTer Druid · Duo |
| Necromancer | Skeletoad II · Necromancer |
| Persecutor · Gothic | Indy 3rd · Pathfinder |
| Savior | A bit of Theatre · Imposter |
| | Anywhere but Surface · Harbinger |

## Known limitations

- Some printed abilities, simultaneous effects and unusual custom-deck interactions are simplified or inactive. The AI and coach can make mistakes. Consult the [official game resources](https://sorcerytcg.com/) for disputed rulings.
- Decks and duel progress are stored locally. There is no cloud sync.
- The Android package and browser-based game interface have been tested. Physical Android 16 device testing is still pending.

## Build from source

Download the full public source ZIP under Releases and follow its README, or run `python3 prepare209.py` from this checkout to combine `academy-209-changes.zip` with the existing artwork in `assets/web`. Build the resulting `build209/app` directory using Apktool 2.9.3, then align and sign with Android SDK Build Tools. The original root Java project, BUILD.md and tests refer to version 1.9.8.

## Report a problem

Include the app version, device model, Android version, screen orientation, game mode, both deck names, and steps to reproduce the problem. For a rules issue, include the cards involved, their board positions, and what you expected to happen. A screenshot of the board or Storyline helps.

## Acknowledgments

Sorcery Academy is an independent fan project. It is not affiliated with or endorsed by the publisher of Sorcery: Contested Realm. Game names, artwork, logos and card text belong to their respective rights holders.

Card and deck references include [Sorcery: Contested Realm](https://sorcerytcg.com/), the [Sorcery card API](https://api.sorcerytcg.com/api/cards) and [Realms](https://www.realmsapp.com/sorcery_tcg/cards). Credit also goes to the artists and deck creators whose work appears in the app.
