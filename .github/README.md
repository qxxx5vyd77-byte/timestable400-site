# What's on this site

This repository is published by GitHub Pages. In practice it does two jobs for River Road Labs:

1. **It hosts pages that Apple and TikTok check.** These are app support pages, privacy policies, terms, and the TikTok sign-in and verification files.
2. **It hosts images and videos so social posts can link to them.**

Despite the repository name, it holds files for many projects, not just Times Table 400.

**The one rule: every address on this site is permanent.** GitHub Pages cannot redirect an image or a video. If you move, rename, overwrite or delete a file, every post that links to it breaks. Files that are already here stay exactly where they are. The folders below are for new files only.

This README lives in `.github/` on purpose. GitHub shows it on the repository's front page, but GitHub Pages does not publish folders whose names start with a dot, so this map stays off the public site.

---

## Never touch

Outside services have these exact addresses on file. Do not edit, rename or move them without a deliberate reason.

| File | Registered with | Why |
|---|---|---|
| `index.html` | Apple (App Store) | Times Table 400 support page. It is also the site's home page. |
| `privacy.html` | Apple (App Store) | Times Table 400 privacy policy |
| `rrl-privacy.html` | TikTok developer portal | RRL Poster privacy policy |
| `rrl-terms.html` | TikTok developer portal | RRL Poster terms of service |
| `tiktok-callback.html` | TikTok developer portal | Page TikTok sends you back to after sign-in (OAuth redirect) |
| `tiktok5WbCX9NtTnTPv0a1htMSIgEhEFbE2C4J.txt` | TikTok developer portal | Domain verification. It must stay at the root of the site. |

GitHub Pages also serves the `.html` pages without the extension, for example `/privacy`. Those short addresses count as registered too.

---

## Projects and their files

Every file in this list stays where it is. The list only records which project each file belongs to.

### River Road Labs apps

**Times Table 400.** Multiplication app.
- `index.html`, `privacy.html` (see Never touch)

**100 Kanji.** Kanji learning app with Mochi the shiba.
- `kanji-carousel/01.jpg` to `06.jpg`: carousel of app screenshots
- `kanji-day054.mp4`: "Kanji of the Day" No. 54, light theme
- `kanji-night-046.mp4`: kanji No. 46, dark "night" theme

The two kanji videos were added as backups for "rrl-drop" (see Videos below).

**Weather Gnome.** Weather app.
- `wg-story-1-tokyo.png`, `wg-story-2-london.png`, `wg-story-3-newyork.png`, `wg-story-4-sydney.png`, `wg-story-5-appstore.png`: story set

**Stock Gnome.** "Cozy Markets" stocks app.
- `stories-cob-20260731/story_1.png` to `story_4.png`: close-of-business recap for Friday, July 31, 2026 (AAPL, NVDA, TSLA, then an app promo)

**Gem Gnome.** Gnome-vs-gnome falling-block puzzle game.
- `gg_20260910_sakura.mp4`: reaction-style ad showing gameplay. What "sakura" means is unconfirmed (see Open questions).

**Hard Time: Prison Workout.** Card-deck workout app.
- `hardtime-deck.mp4`: demo reel ("Draw a card. Pay the reps.")
- `hardtime-story-card.jpg`: story card

**QSO Globe.** Ham radio logging app.
- `qso-1-globe-blog.png`, `qso-3-share-blog.png`, `qso-4-log-blog.png`: screenshots for a blog post

### Books

**Weather Gnome Coloring Book.** Paperback on Amazon.
- `coloring-slides-01/01.jpg` to `08.jpg`: carousel

### Music

**The Weather Gnome (music act).** Folk act. Single: "Rain on the Window".
- `wg-single-presave-story.png`: pre-save story. It shares the "wg" code with the app, but it is a separate product.

**Rushmore Rejects.** Hip-hop act. Single: "Gentleman Boss".
- `gb-single-presave-story.png`: pre-save story

### Channels and series

**The Transmission.** Channel @thetransmission1111.
- `tx-rrl-story.png`: "11:11, the channel opens" teaser

**Strudel.** Live-coding reels. Which channel it belongs to is unknown.
- `strudel-ep01.mp4`: Episode 1, "A beat in four lines"
- `strudel-ep01-cover.jpg`: cover for Episode 1

**lsd.** Joke dating-app profiles for dogs. What "lsd" stands for is unknown.
- `lsd_01_brayden_match.png`, `lsd_01_brayden_profile.png`
- `lsd_07_marlowe_match.png`, `lsd_07_marlowe_profile.png`
- `lsd_08_biscuit_match.png`, `lsd_08_biscuit_profile.png`
- `lsd_09_hank_match.png`, `lsd_09_hank_profile.png`

### Internal tools

**RRL Poster.** River Road Labs tool that uploads our own videos to our TikTok account as drafts.
- `rrl-privacy.html`, `rrl-terms.html`, `tiktok-callback.html`, `tiktok5WbCX9NtTnTPv0a1htMSIgEhEFbE2C4J.txt` (see Never touch)

### Personal / workshop (not River Road Labs)

**Model rocket launch controller.** DIY electronics.
- `model-rocket-launch-controller-wiring-diagram-rev-b.png`: wiring diagram, revision B

---

## Where new files go

Each project gets **one folder** at the top level of the site. Create the folder when the project gets its first new file.

| Project | Folder |
|---|---|
| Times Table 400 | `times-table-400/` |
| 100 Kanji | `100-kanji/` |
| Weather Gnome (app) | `weather-gnome/` |
| Stock Gnome | `stock-gnome/` |
| Gem Gnome | `gem-gnome/` |
| Hard Time | `hard-time/` |
| QSO Globe | `qso-globe/` |
| Weather Gnome Coloring Book | `weather-gnome-coloring-book/` |
| The Weather Gnome (music) | `the-weather-gnome-music/` |
| Rushmore Rejects | `rushmore-rejects/` |
| The Transmission | `the-transmission/` |
| Strudel | `strudel/` (working name) |
| lsd | `lsd/` (working name) |
| RRL Poster | `rrl-poster/` |
| Rocket launch controller | `rocket-launch-controller/` |

For a new project, add a row here first.

### Naming rules

1. **Start the file name with the date the post goes out**, as `YYYY-MM-DD`, then a few words saying what it is.
   - Single file: `weather-gnome/2027-01-15-launch-reel.mp4`
   - Set of images (carousel or stories): a dated folder with numbered files, such as `weather-gnome/2027-01-15-city-forecasts/01.png`, `02.png`, and so on.
2. **Use lowercase letters, numbers and hyphens only.** No spaces, underscores or capital letters. Number files `01`, `02`, … so they sort in order.
3. **Never overwrite or reuse a name that is already online.** Posts point at it. For a fix, upload a new file, for example `...-v2.png`, and link the new one.
4. **New app pages** go in the app's folder: `<project>/privacy.html`, `<project>/terms.html`, and `<project>/index.html` for support.
5. **Keep to one folder level per project.** Don't nest projects inside categories such as `apps/weather-gnome/`. Short addresses are easier to paste, and a project never has to move if its category changes.

### Reserved names

- **Do not create a folder named** `privacy`, `rrl-privacy`, `rrl-terms`, `tiktok-callback` or `index`. A folder with one of these names would take over the short form of an existing page's address (for example `/privacy`).
- **Do not start a public file or folder name with `_` or `.`.** GitHub Pages does not publish those.
- **Never move or rename** `tiktok5WbCX9NtTnTPv0a1htMSIgEhEFbE2C4J.txt`. TikTok expects it at the root of the site.

### Videos

The 2026-10-04 history note says videos moved to "rrl-drop", and the two kanji videos were added here as "drop-host fallback". Where new videos should go has not been decided:

- **Option A: rrl-drop first, this site as backup.** Upload to rrl-drop and add a copy here only when a backup is needed. This keeps this repository small.
- **Option B: host here.** Put videos in the project folder like any other file. This means one place to look, but the repository grows. GitHub Pages sites have a soft limit of about 1 GB.

---

## Old codes in file names

| Code | Means |
|---|---|
| `wg` | Weather Gnome. Used for both the app (`wg-story-*`) and the music act (`wg-single-presave-story`). |
| `gb` | "Gentleman Boss", the Rushmore Rejects single. It is the song's code, not the artist's. |
| `cob` | Close of business (the Stock Gnome daily recap) |
| `tx` | The Transmission |
| `gg` | Gem Gnome |
| `lsd` | Unknown (dog dating-profile series) |
| `rrl` | River Road Labs |
| `qso` | QSO Globe (QSO is ham radio shorthand for a contact) |

---

## Checking that nothing broke

`linkcheck.py`, in this folder, downloads every published file and confirms it is **byte-for-byte identical** to the version in an earlier commit. It also checks that links between pages point to files that exist. It needs only Python 3.

Run it from the repository root before you commit a change:

```sh
# 1. Fingerprint every public file as it was before your change (default: HEAD)
python3 .github/linkcheck.py manifest . /tmp/before.json HEAD

# 2. Serve the working folder locally (leave this running)
python3 -m http.server 8765 --bind 127.0.0.1

# 3. In a second terminal, check every old address, then the links between pages
python3 .github/linkcheck.py check /tmp/before.json http://127.0.0.1:8765
python3 .github/linkcheck.py links .
```

**Pass:** every line says OK, and step 3 ends with `0 FAIL`. Also run `git status`. It should list only **new** files, with nothing modified or deleted outside `.github/`.

**After publishing**, you can run the same check against the live site. `--pages-mode` also tests the short addresses without `.html`:

```sh
python3 .github/linkcheck.py check /tmp/before.json https://qxxx5vyd77-byte.github.io/timestable400-site --pages-mode
```

The baseline on 2026-12-22 (local server) was 52 OK, 0 FAIL: 51 files plus the home page. The live check has not been run yet.

---

## Open questions

- **`gg_20260910_sakura.mp4`:** what "sakura" refers to. Possibly the 100 Kanji app's hero avatar; unconfirmed.
- **`lsd_*`:** what "lsd" stands for. Also, the numbering jumps from 01 to 07. Were 02–06 hosted somewhere else?
- **Strudel:** which channel or project the series belongs to.
- **The Weather Gnome (music act):** whether it should share the Weather Gnome folder instead of having its own.
- **Videos:** Option A or Option B above.
- **`qso-2`:** was a `qso-2` image ever hosted? The files go 1, 3, 4. If it was hosted, its old address is broken now. The full pre-2026-10-04 history is in `timestable400-site-history-20261004.bundle`, which is not in this repository.
