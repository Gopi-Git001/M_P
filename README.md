# ✦ మోటూ పట్లూ కామెడీ (`M_P`) — Autonomous 3D Telugu Comedy Shorts Studio

An AI-orchestrated production studio for creating **100% clean 3D animated vertical Telugu comedy reels (`9:16`)** starring Motu, Patlu, and recurring neighborhood characters for Instagram Reels and YouTube Shorts.

Starting from a short joke premise or rough Telugu/English dialogue idea, the studio runs an autonomous **8-stage pipeline**: scriptwriting and duration-tier selection, consistent character portrait generation, ordered 15-second AI video generation via **Google Flow** (Flow credits first, zero API spend by default), multi-speed multimodal QA (`4 fps` listener-mouth checks, `8 fps` prop-physics checks, and syllable-by-syllable Telugu audio audits), iterative fix regeneration/splicing, FFmpeg broadcast mastering, word-audited Telugu subtitles, and automatic post-mortem documentation updates.

---

## Core Capabilities & Studio Standards

- **100% Clean 3D Animated World:** Strictly zero live-action meme clips, laughing-person reaction cutaways, or copyrighted third-party inserts—every frame from `00:00` to the outro stays inside the 3D Motu Patlu neighborhood world.
- **Authentic Andhra / Telangana Telugu & Tenglish Street Banter:** Family-safe everyday comedy dialogue (`అన్నా`, `అమ్మా`, `అలా కాదన్నా`, `ఓహో!`, `-ఆ?!`) timed tightly so speech always finishes cleanly before each 15-second clip cut (`≤ 14.0s`).
- **Google Flow Credits First (`Nano Banana 2.1` + `Omni 1.2 Flash`):** Reuses verified cast sheets stored in Flow's **`MP Master Cast Vault`** (`≤ 3` Ingredients per clip) and generates ordered `9:16`, `720p`, `15s` video segments. An opt-in Interactions API fallback script ([generate_omni_clip.py](./generate_omni_clip.py)) exists solely for explicit API requests.
- **Director-Level Multimodal QA:** Every clip (`v1 → v4`) and final reel undergoes viewer scroll-stop review plus technical audits: `4 fps` zoomed face sheets on silent listeners, `8 fps` full-counter prop-physics checks, and syllable-by-syllable Telugu audio verification.
- **FFmpeg Broadcast Mastering & Styled Telugu Subtitles:** Outputs `1080×1920`, `24 fps`, `bt709` H.264 MP4 with `-14 LUFS` stereo AAC audio (`TP=-2.0`), crisp corner-safe `Nirmala UI` ASS subtitles (gold-highlighted punchline keywords), and the clean top-left `✦ మోటూ పట్లూ కామెడీ` pill badge.
- **Self-Improving Studio Memory:** Whenever a repeatable visual, audio, pacing, or workflow defect is caught and solved, the permanent rule is synced back into the workspace skill and blueprint docs so future episodes never repeat it.

---

## How It Works — The 8-Stage Autonomous Pipeline

```mermaid
flowchart TD
  S0["Stage 0: Inspect SERIES_LOG.md and characters/"] --> S1["Stage 1: Create isolated episodes/epXX_slug/ folder"]
  S1 --> S2["Stage 2: Write script.md, select Tier 1-3, polish Telugu slang"]
  S2 --> S3["Stage 3: Reuse MP Master Cast Vault or create portrait via Nano Banana 2.1"]
  S3 --> S4["Stage 4: Generate ordered 15s clips in Google Flow (Omni 1.2 Flash, 9:16, 720p)"]
  S4 --> S5["Stage 5: Watch end-to-end + 4fps face check + 8fps prop check + audio audit"]
  S5 -->|"Defect found"| S6["Stage 6: Prompt/Flow regen (v2-v4) or FFmpeg frame/audio splice"]
  S6 --> S5
  S5 -->|"All checks pass"| S7["Stage 7: Word-audit .ass subtitles + FFmpeg master + final watch"]
  S7 --> S8["Stage 8: Write publish_pack.md, update SERIES_LOG.md, sync lessons to docs"]
```

### Stage-by-Stage Breakdown

| Stage | What Happens | Output / Gate |
| :--- | :--- | :--- |
| **0. Continuity & Cast Check** | Reads [Skills.md](./Skills.md), [SERIES_LOG.md](./episodes/SERIES_LOG.md), and [characters/](./characters/) to assign the next `epXX` ID and avoid repeating settings or punchlines. | Next episode slot + reusable cast list |
| **1. Isolated Workspace** | Creates a dedicated episode directory (`episodes/epXX_<slug>/`) with `flow_prompts/`, `clips/`, `final/`, `script.md`, `qa_report.md`, and `assemble_epXX.ps1`. | Clean per-episode workspace |
| **2. Script & Tiering** | Picks the ideal runtime tier and comedy archetype, writes beat-timed `0.2–0.3s` hooks, polishes natural Telugu/Tenglish slang (`~2.0–2.5 words/sec`), and passes the Pre-Flight Script Gate. | `episodes/epXX_<slug>/script.md` |
| **3. Cast & Props** | Attaches verified cast portraits from `MP Master Cast Vault`, or generates a new `9:16` solo portrait in Flow (`Nano Banana 2.1`) and archives it in [characters/](./characters/). | Verified `.jpg` portraits |
| **4. 15s Clip Generation** | Generates sequential `15s` segments (`seg_01`–`seg_0N`) in Google Flow (`Ingredients` → `Omni 1.2 Flash` → `9:16` → `720p` → `15 Sec`) with locked spatial, voice, and closed-mouth rules. | `clips/epXX_seg_0N_v1.mp4` |
| **5. Dual-Hat Multimodal QA** | Audits every clip as both a Reels viewer (hook, comedic rhythm, immersion) and technical director (7-category defect matrix, `4 fps` listener crop, `8 fps` prop crop, Telugu syllable audit). | `episodes/epXX_<slug>/qa_report.md` |
| **6. Iterative Fixes** | Fixes defects via targeted prompt tightening (`v2 → v4`), FFmpeg hybrid video/audio splicing, tail/lead-in lag trimming (`≤ 1.0s` cross-clip gap), or corner-sparkle cleanup—then re-audits audio and visuals. | Clean approved segment clips |
| **7. Final Mastering** | Audits `epXX_subtitles.ass` millisecond-for-millisecond against final audio, previews widest Telugu boxes, upscales (`lanczos` `1080×1920`), normalizes to `-14 LUFS`, burns in badge + subtitles, and watches end-to-end. | `final/epXX_final.mp4` |
| **8. Publish & Memory Sync** | Produces `publish_pack.md` (titles, pinned comment prompt, hashtags), logs the episode in [SERIES_LOG.md](./episodes/SERIES_LOG.md), and updates studio docs when new lessons are learned. | Ready-to-post pack + updated docs |

---

## Reel Duration Tiers & Comedy Archetypes

| Tier | Runtime & Clips | Comedy Archetype | Target Word Budget |
| :--- | :--- | :--- | :--- |
| **Tier 1** | `12–15s` (`1 × 15s` clip) | **Archetype A:** Single-location deadpan riddle, echo/scratch beat, lightbulb pun, 3D belly-laugh | `14–22` words total |
| **Tier 2** *(Sweet Spot)* | `20–29s` (`2 × 15s` clips) | **Archetype B / C / Hybrid:** Rapid rule-of-3 escalation or street setup → physical gag / `1.2s` custom `3 రోజుల తర్వాత...` time-skip card → punchline + shock freeze or 4th-wall wink CTA | `22–30` words per `15s` clip |
| **Tier 3** | `42–59.5s` (`3–4 × 15s` clips, `< 60.0s`) | Full multi-twist Motu + Patlu + supporting cast mini-episode | `22–30` words per `15s` clip |

---

## Repository Structure

```text
M_P/
├── AGENTS.md                                  # Top-level non-negotiable studio rules for AI agents
├── Skills.md                                  # Master 8-stage orchestration guide & post-mortem lessons
├── .agents/skills/motu-patlu-reel-producer/
│   └── SKILL.md                               # Agent skill entrypoint synced with Skills.md
├── MASTER_SCRIPT_STANDARD.md                  # Episode folder layout, Tier 1-3 rules & script.md template
├── MP_EP2_PRODUCTION_BLUEPRINT.md             # Creative, visual, Telugu slang, audio & subtitle bible
├── GOOGLE_FLOW_INSTRUCTIONS.md                # Flow prompt locks, 7-category defect matrix & fix routing
├── generate_omni_clip.py                      # Opt-in Gemini Interactions API generator (fallback only)
├── .gitignore                                 # Excludes *.env, VIDEOS/.env, raw intermediates & OS/cache files
│
├── characters/                                # Permanent 9:16 cast reference portraits
│   ├── Motu_Classic.jpg
│   ├── Patlu_Classic.jpg
│   ├── Kirana_Aunty_Wife.jpg
│   └── Kirana_Aunty_Wife_FlowVault.jpg
│
├── episodes/
│   ├── SERIES_LOG.md                          # Anti-duplicate continuity log (M_P + legacy archive)
│   ├── ep01_samosa_alarm/                     # EP01: Samosa Alarm (29.10s, 2 clips)
│   │   ├── script.md
│   │   ├── assemble_ep01.ps1
│   │   ├── qa_report.md
│   │   ├── flow_prompts/                      # v1-v4 prompt iterations
│   │   ├── clips/                             # Generated & tightened 15s segments
│   │   └── final/                             # ep01_final.mp4, ep01_subtitles.ass, publish_pack.md
│   └── ep02_freedom_oil_kirana/               # EP02: Freedom Oil Kirana (27.10s, 2 clips)
│       ├── script.md
│       ├── assemble_ep02.ps1
│       ├── qa_report.md
│       ├── flow_prompts/
│       ├── clips/
│       └── final/                             # ep02_final.mp4, ep02_subtitles.ass, publish_pack.md
│
└── VIDEOS/                                    # Reference style clips (.env is strictly gitignored)
```

---

## Studio Documentation Map

| File | Purpose | When Loaded |
| :--- | :--- | :--- |
| [AGENTS.md](./AGENTS.md) | Hard studio invariants (clean 3D lock, Flow credits first, QA rules, series continuity) | Always active |
| [Skills.md](./Skills.md) | Complete 8-stage workflow, `.env` rules, pro skills, and `ep01–ep02` post-mortem lessons | Stage 0 (first read) |
| [SKILL.md](./.agents/skills/motu-patlu-reel-producer/SKILL.md) | Packaged skill entry point mirroring studio production workflow | Skill activation |
| [MASTER_SCRIPT_STANDARD.md](./MASTER_SCRIPT_STANDARD.md) | Folder schema, 3 reel tiers, 12 writing laws, and copy-paste `script.md` template | Stages 1–2 |
| [MP_EP2_PRODUCTION_BLUEPRINT.md](./MP_EP2_PRODUCTION_BLUEPRINT.md) | Comedy rhythm, Telugu street slang lexicon, `180°` camera rules, audio & ASS subtitle styling | Stages 2, 3, 6, 7 |
| [GOOGLE_FLOW_INSTRUCTIONS.md](./GOOGLE_FLOW_INSTRUCTIONS.md) | Flow UI workflow, Ingredient order lock, prompt templates, 7-category QA & `v1 → v4` fixes | Stages 3–6 |
| [SERIES_LOG.md](./episodes/SERIES_LOG.md) | Episode continuity ledger preventing duplicate premises, cast drift, or repeated gags | Stages 0 & 8 |

---

## Produced Episodes & Cast Vault

### Episodes

| Episode | Tier & Runtime | Title | Cast Used | Final Video |
| :--- | :--- | :--- | :--- | :--- |
| **`ep01`** | Tier 2 (`29.10s`, 2 clips) | **Motu Patlu: Samosa Alarm** (*మోటు పట్లూ: సమోసా అలారం*) | `Motu_Classic`, `Patlu_Classic` | [ep01_final.mp4](./episodes/ep01_samosa_alarm/final/ep01_final.mp4) ([Script](./episodes/ep01_samosa_alarm/script.md) · [QA](./episodes/ep01_samosa_alarm/qa_report.md) · [Publish Pack](./episodes/ep01_samosa_alarm/final/publish_pack.md)) |
| **`ep02`** | Tier 2 (`27.10s`, 2 clips) | **Motu Patlu: Freedom Oil Kirana** (*మోటు పట్లూ: ఫ్రీడమ్ ఆయిల్ కిరాణా*) | `Motu_Classic`, `Kirana_Aunty_Wife` | [ep02_final.mp4](./episodes/ep02_freedom_oil_kirana/final/ep02_final.mp4) ([Script](./episodes/ep02_freedom_oil_kirana/script.md) · [QA](./episodes/ep02_freedom_oil_kirana/qa_report.md) · [Publish Pack](./episodes/ep02_freedom_oil_kirana/final/publish_pack.md)) |

### Permanent Cast Library (`characters/`)

- [Motu_Classic.jpg](./characters/Motu_Classic.jpg) — Plump belly, shiny bald dome with lower side/back black hair tufts, thick curled black mustache, red kurta & yellow dhoti.
- [Patlu_Classic.jpg](./characters/Patlu_Classic.jpg) — Slender frame, round eyeglasses, mustard kurta & blue sash.
- [Kirana_Aunty_Wife.jpg](./characters/Kirana_Aunty_Wife.jpg) & [Kirana_Aunty_Wife_FlowVault.jpg](./characters/Kirana_Aunty_Wife_FlowVault.jpg) — Neighborhood kirana shop aunty / comic co-star in vibrant purple floral saree with gold jewelry.

---

## Built-In QA Guardrails (Distilled from `ep01–ep02`)

Every script, prompt, and FFmpeg assembly script enforces fixes for real AI video failure modes discovered during production:

1. **Zero Cross-Clip Dialogue Lag (`≤ 1.0s`):** Trim `seg_01` tail holds to `~0.5s` and open `seg_02+` action/speech by `0.2–0.3s` so momentum never stalls across cuts.
2. **Tight Word-to-Window Pacing (`~2.0–2.5 words/sec`):** Oversized dialogue windows (`4.5s` for 6 words) cause AI models to pad time by repeating phrases (`"లైక్ కొట్టి, లైక్ కొట్టి"`); CTA beats are calibrated tightly (`2.6–3.0s`) ahead of a clean `1.5–2.0s` subtitle-free 3D wink/wave hold.
3. **Closed-Mouth Listener Lock (`4 fps` Check):** Every listener and off-screen VO frame is audited on a `4 fps` zoomed face sheet so non-speakers never flap lips silently.
4. **Grounded Prop Physics (`8 fps` Check):** Props are either staged visibly on the foreground counter from `00:00` or fetched with an explicit `1.0s` reach-back turn, and bend-down prop contact uses hard-cut table-level close-ups so objects never levitate or duplicate.
5. **Syllable-by-Syllable Telugu Audio Audit:** Every version (`v1–v4`) is checked for dropped keywords, rushed multi-sentence co-star lines (allocated `4.0–4.4s` with a `0.3s` breath pause and split into 2 sequential subtitle cards), and doubled *vattulu* stutters (`"కొరకొద్దని"` → `"కొరకొద్దద్దని"`), which are prevented by splitting dense compounds (`"కొరకొద్దు అని"`).
6. **Clean Mastering Headroom:** `loudnorm` targets `-14 LUFS` with `TP=-2.0` so post-AAC encoding true peak stays strictly `≤ -1.5 dBTP`.

---

## Getting Started & Usage

### Prerequisites
- **Windows + PowerShell 5.1+**
- **`ffmpeg` & `ffprobe`** available on `PATH` (for clipping, frame-accurate splicing, contact-sheet QA inspection, `Nirmala UI` ASS subtitle burn-in, and loudness normalization)
- **Google Flow account** ([flow.google.com](https://flow.google.com/)) with `MP Master Cast Vault` for default credit-based generation
- **Python 3.10+** *(optional — only needed if explicitly invoking the opt-in API fallback in [generate_omni_clip.py](./generate_omni_clip.py))*

### Local Environment File (Optional, Gitignored)
Credentials are never committed (`.env`, `*.env`, `**/.env`, and `VIDEOS/.env` are excluded in [.gitignore](./.gitignore)). For Flow session sign-in or opt-in API fallback, place a local `VIDEOS/.env`:

```dotenv
GMAIL_USER=your_google_account_email
GMAIL_PASS=your_app_or_account_password
GEMINI_API_KEY=optional_opt_in_api_key
```

### Producing a New Reel
Open this workspace in your Antigravity / agent IDE and share a basic joke or premise in Telugu or English (for example: *"Motu visits Patlu's clinic with a fake cough to dodge samosa payment"*). The agent automatically reads [Skills.md](./Skills.md) first and runs Stages `0 → 8` to output a QA-approved `episodes/epXX_<slug>/final/epXX_final.mp4` + `publish_pack.md`.

### Re-Assembling an Existing Episode Locally
Each finished episode includes its deterministic PowerShell FFmpeg assembly script:

```powershell
# Example: re-render EP02 final master from approved clips & subtitles
.\episodes\ep02_freedom_oil_kirana\assemble_ep02.ps1
```
