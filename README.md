# Hannah — AI virtual receptionist for websites

Hannah greets visitors on a video-call style welcome page in front of a website. She is a **real
talking video** (one clip per sentence: Kokoro voice `af_bella` + Ditto talking-head video), answers
from a **knowledge file**, sends questions it doesn't cover to an **AI** (Groq, open model
`openai/gpt-oss-20b`), gives a **guided tour** while the page scrolls, collects **demo leads**
(name → phone → email, validated), and listens through the **microphone** (browser speech recognition).

Built by Jatta M Kommerce (first for Nexora, then TripGalileo). This copy is set up with
TripGalileo's knowledge as the example.

## What's in here

| Path | What it is |
|---|---|
| `hannah/hannah.js` | The welcome page, conversation, tour and actions. Configured with `window.HANNAH_CONFIG`. |
| `hannah/hannah-brain.js` | Picks her answer from the knowledge file (keywords, phrases, yes/no follow-ups, onboarding, lead questions). |
| `hannah/hannah-video.js` | Plays her clips: idle loop underneath, the sentence's clip on top, seamless joins. |
| `hannah/hannah-voice.js` | Listening (microphone, speech-to-text). |
| `hannah/hannah.css` | Her look (off-white, orange accent `--hn-yellow`). |
| `hannah/hannah-knowledge.json` | **Everything she knows. Edit this to train her** (see `_howToEdit` inside). |
| `hannah/video/` | `manifest.json` (exact sentence → clip), `idle.mp4`, `poster.jpg`, `avatar.jpg`, `names/` (796 visitor names she can say), sentence clips. |
| `api/hannah.php` | Server for the AI answers. Holds the Groq key; same-site only; rate limited. |
| `scripts/` | `make_clip_list.py` → `make_notebook.py` → `install_clips.py` (make new clips after editing her knowledge). |
| `notebooks/hannah_clips_kaggle_template.ipynb` | Kaggle notebook template (her picture is embedded). |
| `example/index.html` | A minimal page showing the whole setup. |

## Try it locally

```bash
GROQ_API_KEY=gsk_your_key php -S localhost:8000      # from this folder (PHP 8 with curl)
```
Open http://localhost:8000/example/?welcome. Without a key she still works from her knowledge file.

## Add her to your website

1. Copy `hannah/` to your web root (so it's served at `/hannah/`) and `api/hannah.php` to `/api/`.
2. Copy the `<head>` and end-of-`<body>` parts of `example/index.html` into your page.
3. Set `window.HANNAH_CONFIG`:

| Option | Meaning |
|---|---|
| `brandName`, `brandSub`, `logoUrl`, `contactEmail` | Shown on her page and in fallback replies |
| `storageKey` | sessionStorage key; must match the inline `<head>` script |
| `eventPrefix` | Events: `<prefix>hannah-lead`, `<prefix>hannah-demo`, `<prefix>hannah-navigate` |
| `openAttr` | Any element with this attribute reopens her (e.g. a "Talk to Hannah" button) |
| `sections` | Guided-tour steps → element ids on your page (`{1:'about', 2:'services'}`) |
| `apiUrl` | `/api/hannah.php`, or `null` for knowledge-file only |
| `base` | Where `hannah/` is served (default `/hannah/`) |

4. Handle her events: save `hannah-lead` in your CRM, open your form on `hannah-demo`,
   route on `hannah-navigate`.
5. URL flags: `?welcome` (show again), `?skipwelcome`, `?hannahlocal` (no AI), `?hannahmute`.

## The AI key (never in the website folder or git)

Get a key at console.groq.com. On the server, create `hannah-secrets.php` in your hosting **home
folder** or the folder **above** `public_html`:
```php
<?php return ['GROQ_API_KEY' => 'gsk_your_key_here'];
```
Or set the `GROQ_API_KEY` environment variable. The AI is told to use only the knowledge file's
facts, answer in 1–3 spoken sentences, and never invent prices or promises.

## Train her and make her new clips

She speaks a sentence only if a clip exists for that **exact** text; other sentences (and AI answers)
show in writing beside her live video. Names and 18 general sentences are already included.

1. Edit `hannah/hannah-knowledge.json` (your company, topics, roles, tour, lead questions).
2. `python3 scripts/make_clip_list.py` — lists every sentence and which still need a clip.
3. `python3 scripts/make_notebook.py` — writes `notebooks/hannah_clips_kaggle.ipynb`.
4. kaggle.com → New Notebook → **File → Import Notebook** → that file. Settings: **Accelerator →
   GPU T4 x2**, **Turn on internet**. **Save Version → Save & Run All (Commit)**. ~1.2 min per sentence.
5. When done: notebook → **Output** → download `hannah_clips.zip`.
6. `python3 scripts/install_clips.py ~/Downloads/hannah_clips.zip` — installs and updates the manifest.

## Notes

- Her video clips are about 116 MB (mostly the 796 name clips); each loads only when she says it.
- Voice: Kokoro-82M (Apache-2.0). Video: Ditto (Apache-2.0). Check the licences of any picture you use.
- The conversation is not stored anywhere except the leads your site saves.
