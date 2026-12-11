---
name: motu-patlu-reel-producer
description: >-
  Master end-to-end production skill for creating 100% clean 3D animated vertical
  Telugu Motu Patlu comedy reels (✦ మోటూ పట్లూ కామెడీ — 15s, ~20–30s, or ~45–60s)
  from a basic joke or premise using Google Flow (Nano Banana 2.1 for characters,
  Omni 1.2 Flash for ordered 15-second clips), authentic Andhra/Telangana Telugu &
  Tenglish slang, multimodal user-perspective QA (including 4fps closed-mouth
  listener checks), iterative fixing, and studio video assembly with strictly ZERO
  live-action meme cutaways. ALWAYS read and follow this file FIRST whenever the
  user shares a new comedy idea or requests scriptwriting, character creation,
  clip generation, or QA review.
---

# Master Production Skills & Orchestration Guide (`Skills.md`)
**Series:** `✦ మోటూ పట్లూ కామెడీ` (M_P — Motu Patlu Telugu Comedy Shorts & Reels)  
**Workspace Root:** `C:\Users\akhil\Documents\M_P\`  
**Entry Rule:** **ALWAYS read this file FIRST** on every new comedy idea or video production request, then load the companion `.md` files at their designated stages below.

---

## 1. Master File Map — When, Where & How to Use Every `.md` File

Never guess rules from memory. Read and apply each workspace file at its exact stage:

| File | Role | When to Read | How to Implement |
| :--- | :--- | :--- | :--- |
| **[Skills.md](file:///C:/Users/akhil/Documents/M_P/Skills.md)** *(this file)* | **Master Orchestrator & Skill Hub** | **FIRST — before doing anything** on a new comedy idea | Governs overall 8-stage order, 3 flexible reel tiers (`15s` / `20–30s` / `45–60s`), Google Flow `.env` login, Nano Banana character creation, user-perspective QA, and extra quality skills. |
| **[MASTER_SCRIPT_STANDARD.md](file:///C:/Users/akhil/Documents/M_P/MASTER_SCRIPT_STANDARD.md)** | **Script Template & Folder Standard** | **Stage 1 & Stage 2** (Folder creation & writing `script.md`) | Enforce the isolated episode folder (`episodes/epXX_<slug>/`), 3 Reel Tiers (`1`, `2`, or `3–4` clips), 3 Comedy Archetypes (A/B/C), 12 writing laws (incl. **ZERO live-action meme cutaways** & authentic Telugu/Tenglish slang), exact copy-paste `script.md` template, and pre-flight quality gate. |
| **[MP_EP2_PRODUCTION_BLUEPRINT.md](file:///C:/Users/akhil/Documents/M_P/MP_EP2_PRODUCTION_BLUEPRINT.md)** | **Creative, Visual, Slang, Audio & Retention Bible** | **Stage 2, Stage 3, Stage 6 & Stage 7** | Enforce deadpan-setup → echo/scratch → lightbulb pun → clean 3D belly-laugh/shock rhythm, authentic Andhra/Telangana Telugu slang, 3D Indian Pixar/cartoon character bible, `9:16` `180°` framing, minimalist comic stings, top-left `✦ మోటూ పట్లూ కామెడీ` pill badge, gold-highlighted Telugu subtitles, and all 6 frame-level QA guardrails. |
| **[GOOGLE_FLOW_INSTRUCTIONS.md](file:///C:/Users/akhil/Documents/M_P/GOOGLE_FLOW_INSTRUCTIONS.md)** | **Google Flow & Defect-Fix Manual** | **Stage 3, Stage 4, Stage 5 & Stage 6** | Follow Google Flow `Ingredients-to-Video` (max 3 per clip), `Nano Banana 2.1`, ordered `1–4 × 15s` clip generation (`seg_01`–`seg_0N`), hardened Motu Patlu prompt template, 7-category defect matrix, `qa_report.md` logging, and `v1 → v2 → v3` fix routing. |
| **`characters/`** | **Global Master Character Library** | **Stage 2, Stage 3 & Stage 4** | Reuse existing Motu/Patlu/supporting portraits verbatim (`Motu_Classic.jpg`, `Motu_Casual.jpg`, `Motu_Swamiji.jpg`, `Patlu_Classic.jpg`, `Kirana_Aunty_Wife.jpg`); add every newly created Nano Banana character/costume here permanently. |
| **`VIDEOS/.env`** *(or root `.env`)* | **API & Login Credentials** | **Stage 3 & Stage 4** (Video generation) | Read `GMAIL_USER`/`GMAIL_PASS` silently if Flow sign-in is ever needed; `GEMINI_API_KEY` is **OPT-IN ONLY** (NEVER spend API credits unless the user explicitly asks for API generation). **NEVER** echo, print, or write keys/passwords into chat, scripts, logs, or reports. |
| **[generate_omni_clip.py](file:///C:/Users/akhil/Documents/M_P/generate_omni_clip.py)** | **Opt-In API 15s Video Generator** | **Opt-In Fallback Only** | Calls `gemini-omni-1.2-flash` Interactions API (`9:16`, `720p`, `15s`). **STRICTLY DO NOT USE** unless the user explicitly requests API credits; default to **Google Flow Credits** (`https://flow.google.com`) via the browser agent. |
| **[episodes/SERIES_LOG.md](file:///C:/Users/akhil/Documents/M_P/episodes/SERIES_LOG.md)** | **Series Continuity & Anti-Duplicate Log** | **Stage 0 & Stage 8** (Pre-flight check & post-delivery log) | Tracks episode numbers (`ep01`, `ep02`...), reel tiers, comedy archetypes, Motu costume variants, characters added, and punchlines so every new reel stays fresh and avoids duplicate jokes. |

---

## 2. Complete 8-Stage Autonomous Production Workflow

Execute these 8 stages in strict sequential order for every new Motu Patlu comedy idea. **Standing Full-Autonomy Execution Rule:** The user has granted standing permission to run Stages 0–8 end-to-end without pausing to ask for routine script approval, video-generation permission, or manual `Start generation` clicks — deliver the final **100% clean 3D animated QA-approved `epXX_final.mp4`** directly!

### Stage 0 — Initialize & Context Load
1. Read `Skills.md` (this file).
2. Inspect `characters/` to see all currently available Motu costume variants, Patlu, and recurring supporting cast images.
3. Inspect `episodes/` and `episodes/SERIES_LOG.md` to determine the next episode number (`ep01`, `ep02`, ...) and avoid repeating recent jokes, settings, or identical punchline beats.

### Stage 1 — Create Isolated Episode Workspace
Follow [MASTER_SCRIPT_STANDARD.md](file:///C:/Users/akhil/Documents/M_P/MASTER_SCRIPT_STANDARD.md):
- Create a separate dedicated folder for the episode:
  ```text
  episodes/epXX_<short_english_slug>/
  ├── script.md
  ├── flow_prompts/      # ALL_FLOW_PROMPTS.md + per-clip _v1/_v2/_v3 prompts
  ├── clips/             # Ordered 15s clips (v1, v2, v3, frame-accurate v4)
  ├── assemble_epXX.ps1  # Studio ffmpeg mastering, custom time-skip & ASS burn-in script
  ├── qa_report.md
  └── final/             # epXX_subtitles.ass, publish_pack.md, epXX_final.mp4
  ```
- Never mix clips or final exports from different episodes in the same folder.

### Stage 2 — Write Standardized Script (`script.md`)
Read [MASTER_SCRIPT_STANDARD.md](file:///C:/Users/akhil/Documents/M_P/MASTER_SCRIPT_STANDARD.md) + [MP_EP2_PRODUCTION_BLUEPRINT.md](file:///C:/Users/akhil/Documents/M_P/MP_EP2_PRODUCTION_BLUEPRINT.md):
1. **Select Exact Reel Tier & Comedy Archetype (Pro Skill #1):** Match runtime to what the joke/story naturally demands:
   - **Tier 1 (`12–15s` | `1 × 15s` clip — Archetype A):** Quick single-location deadpan riddle & echo pun (`14–22` Telugu/Tenglish words) → snap lightbulb reveal → smug confirm + clean 3D belly-laugh.
   - **Tier 2 (`20–29s` | `2 × 15s` clips — Archetype B or C, Recommended Sweet Spot):**
     - *Archetype B:* Rule-of-3 rapid `1.2–1.5s` ping-pong escalation + shocking fakeout twist (`seg_01`) → silent physical sprint/shutter run + innocent polite anti-climax + cartoon sweat-drop shock freeze (`seg_02`).
     - *Archetype C:* Visitor problem + Roleplay Motu's tricky condition (`seg_01`) → custom `1.2s` animated `ffmpeg` time-skip card (`3 రోజుల తర్వాత...`, never copyrighted SpongeBob footage) → excited return + Motu's savage deadpan roast + belly-laugh & victim jaw-drop gasp (`seg_02`).
   - **Tier 3 (`42–59.5s` | `3–4 × 15s` clips, strictly `< 60.0s`):** Full multi-twist Motu + Patlu + supporting cast comedy mini-episode.
2. **Apply Authentic Telugu & Tenglish Voice Slang Polish (Pro Skill #2):**
   - Write strictly in **natural spoken Andhra/Telangana street banter + everyday Tenglish** (`ఆయిల్ ప్యాకెట్`, `షాప్`, `డ్యూటీ`, `ఫ్రీడమ్`, `ఫోన్`, `క్వార్టర్లు`, `సమోసా`), using real kinship tags (`-అమ్మా`, `-అన్నా`, `స్వామీజీ`, `గురూ`, `మా ఆయన`), questioning `-ఆ?!`, and comedy connectors (`అలా కాదన్నా`, `ఎలాగో...కదా`, `అది [X] కాదమ్మా... [Y] కదా!`, `ఓహో!`).
   - Keep all irritation/scolding **100% family-safe** (`"ఒరేయ్ మెంటల్ గాడా, పెట్టేయ్ ఫోన్!"` / `"నీకు బుర్ర పనిచేయట్లేదా?!"` — strictly zero profanity!).
   - Cap words cleanly (`14–22` for Tier 1; `22–30` per 15s clip for Tiers 2–3) so ALL dialogue finishes by **`14.0s`** with zero clipped final syllables.
3. **Enforce 100% Clean 3D Animated Ending:** NEVER script live-action laughing people, viral meme clips, or third-party footage. Close cleanly inside the 3D Motu Patlu world (Motu belly-laugh `"హహహహహ!"` + victim jaw-drop gasp `"ఆ?!"` or cartoon sweat-drop shock freeze / Patlu facepalm).
4. Complete the **Pre-Flight Script Quality Gate** inside `script.md` before touching Google Flow.

### Stage 3 — Character Audit & New Character Creation (`characters/`)
Read [GOOGLE_FLOW_INSTRUCTIONS.md](file:///C:/Users/akhil/Documents/M_P/GOOGLE_FLOW_INSTRUCTIONS.md) + Section 3 below:
1. Compare the cast & Motu costume variant in `script.md` against `characters/`.
2. **Reuse Existing Flow Cast Directly:** Select verified recurring portraits (`Motu_Classic.jpg`, `Motu_Casual.jpg`, `Motu_Swamiji.jpg`, `Patlu_Classic.jpg`, `Kirana_Aunty_Wife.jpg`, etc.) directly inside Flow via **`Add ingredients` → `Select project` → `MP Master Cast Vault`** once populated (NEVER attach assets from unrelated Tenali Rama / Martian Dynamics projects!).
3. **For EVERY New Character or Motu Costume Variant Not Already in `characters/`:**
   - Generate a clean, solo, full-body 3D Indian Pixar/cartoon reference portrait inside **Google Flow** using **Nano Banana 2.1 (`9:16` Portrait, Flow credits only)**.
   - **Mandatory Verification:** Download and inspect via `read_file` to verify:
     - Exact 3D style match with our reference videos (warm skin glow, oversized eyes with catchlights, tactile Indian everyday fabrics).
     - For Motu variants: plump round belly, shiny bald dome with **fluffy black hair tufts strictly at lower sides and back**, thick curled black handlebar mustache.
     - Clean **5-finger hands**, distinct contrasting co-star outfit color, and **strictly ZERO text, `@handles`, AI sparkles, logos, or background extras**.
   - Save the verified image permanently into `C:\Users\akhil\Documents\M_P\characters\<Character_Name>.jpg`.

### Stage 4 — Ordered 15-Second Clip Generation (Autonomous Google Flow Credits First)
Follow [GOOGLE_FLOW_INSTRUCTIONS.md](file:///C:/Users/akhil/Documents/M_P/GOOGLE_FLOW_INSTRUCTIONS.md):
1. **Primary Autonomous Path (Google Flow Credits Only — Default):** Open `https://flow.google.com/` via the browser agent (`Model: "flash"`), open/create the episode's Flow project, set **`Video` → `Ingredients` → `Omni 1.2 Flash` → `9:16` Portrait → `720p` → `15 Sec` → `x1`**, and generate the required ordered `15s` clips (`seg_01` → `seg_0N`, `1` to `4` clips) sequentially, downloading each `720p` MP4 immediately before starting the next.
   - **Clean `Start generation` Rule:** Click `Start generation` cleanly (`{ force: true }`) and monitor tile `%` progress. **NEVER** include anti-bot/challenge keywords (`captcha`, `recaptcha`, `verify`, `human`) inside Playwright `script` strings.
   - **Vault Selection Over Local Upload:** Always select recurring cast exclusively via **`Add ingredients` → `Select project` → `MP Master Cast Vault`**; never rely on automated `setInputFiles` on `flow.google.com` (`Upload media` blocks headless file pickers — ask the user once for manual upload only when a brand-new custom local image is strictly required).
   - **Zero Unnecessary Permission Stops:** Do NOT pause for routine script confirmation, credit confirmation, or manual `Start generation` clicks — run autonomously until `epXX_final.mp4` is finished.
2. **Mandatory Story-Accurate Character Verification Lock (CRITICAL):**
   - Before clicking `Start generation` on EVERY clip, verify the attached Ingredient thumbnails and exact order (`Ingredient 1 / 2 / 3`) against that segment's cast table in `script.md`.
   - Attach **ONLY** the `≤ 3` characters/props belonging to the current Motu Patlu segment — NEVER attach unrelated characters from other projects or episodes!
3. **Opt-In API Path (`generate_omni_clip.py` — STRICTLY DO NOT USE BY DEFAULT):** Only use `python C:\Users\akhil\Documents\M_P\generate_omni_clip.py` with `GEMINI_API_KEY` from `VIDEOS/.env` if the user **explicitly asks** to spend API credits instead of Google Flow credits.
4. **Mandatory Prompt Locks (Hardened from Reference Videos & `ep01–ep02`):**
   - **100% Clean 3D World Lock:** Explicitly ban live-action humans, laughing-person meme cutaways, and real-world footage.
   - **Strict Character Separation Lock:** Lock Motu's bald dome + lower side/back black hair tufts + thick curled mustache + exact outfit vs. co-star's build, glasses/bindi, and contrasting outfit (*"NEVER blend faces or swap outfits!"*).
   - **Strict Voice Gender & Telugu Slang Lock:** Lock speaker gender, age, and colloquial Andhra/Telangana street cadence on every spoken line.
   - **Active-Speaker Closed-Mouth Listener Lock:** Command that every non-speaking listener (and all characters during off-screen VO) keeps lips pressed tightly CLOSED with ZERO syllable flapping.
   - **`0.2–0.3s` Instant Start, Tight Beat Windows & `14.0s` Finish Buffer:** Start `seg_01` AND `seg_02+` speech/action immediately (`0.2–0.3s`, no `1.2s+` dead air), size every dialogue window tightly to word count (`~2.0–2.5 words/sec`, NEVER `4.5s` for a 6-word line), allocate `4.0–4.4s` with an explicit `0.3s` breath pause for 2-part co-star realization+reaction lines (`6–7` words), pace standard 4th-wall Follow CTAs (`"నచ్చితే లైక్ కొట్టి, పేజ్‌ని ఫాలో అవ్వండి!"`) briskly in `2.6–3.0s` (`~9.8–12.7s`) with co-star smiling closed-mouth + `1.5–2.0s` 3D wink/wave hold, and finish all speech cleanly by `14.0s`.
   - **Grounded Prop Staging & Zero Shelf Gibberish:** Either script an explicit `1.0s` reach-back turn that empties the shelf spot OR stage props visibly on the foreground counter from `00:00` (preventing pickup pop-ins/duplicates), and forbid subtitles, `@handles`, corner sparkles, 4-finger hands, and legible gibberish shelf labels.
5. Save clips in strict order inside `episodes/epXX_<slug>/clips/` (`epXX_seg_01_v1.mp4` … `epXX_seg_0N_v1.mp4`) and verify specs with `ffprobe`.

### Stage 5 — User-Perspective & Director-Level Multimodal Watch (Every Clip)
Watch **every single clip end-to-end** using `read_file` alongside `script.md` and `characters/`. Watch with **two hats**:

#### Hat A: Viewer / Audience Perspective (Mobile Reels Scroll Test)
Ask honestly as a real Telugu Instagram Reels / YouTube Shorts viewer:
- **0–1s Scroll-Stop Test:** Does Motu's visual entrance + instant Telugu hook grab attention immediately, or is there awkward dead air?
- **Deadpan & Slang Authenticity Test:** Does the Telugu/Tenglish sound like real funny street-corner banter (`అన్నా`, `అమ్మా`, `అలా కాదన్నా`, `ఓహో!`) — or stiff/translated/robotic?
- **Comedy Timing & Payoff Test:** Does the head-scratch/escalation build real anticipation, and does the punchline + clean 3D belly-laugh/shock freeze genuinely make me laugh and want to share/replay?
- **Clean Immersion Test:** Does the entire video stay 100% clean 3D Motu Patlu animation with zero jarring real-world meme cuts, watermarks, or gibberish shelf text?

#### Hat B: Technical & Continuity Director Audit (7-Category Matrix)
Inspect every second against [GOOGLE_FLOW_INSTRUCTIONS.md](file:///C:/Users/akhil/Documents/M_P/GOOGLE_FLOW_INSTRUCTIONS.md):
1. **Character, Hair-Tuft & Visual Alignment:** Exact match vs `characters/`, Motu's lower side/back hair tufts & mustache intact, Patlu's round glasses crisp, eye-line safely inside `25%–45%` vertical band.
2. **Lip-Sync, Closed-Mouth Listeners & Facial Acting:** Mouth synced to exact Telugu syllables; **non-speaking listeners keep mouths 100% closed (verify suspicious reaction/VO windows at `4 fps` zoomed on faces!)**; expressive deadpan/confusion/lightbulb/shock/belly-laugh acting.
3. **Comedy Timing, Pacing & Clean 3D Ending:** Zero live-action cuts, `≤ 0.3s` start on every segment, `≤ 1.0s` total cross-clip dialogue gap, crisp `1.2–2.5s` banter beats (and `2.6–3.0s` CTA + `1.5–2.0s` clean 3D wink/laugh/shock hold).
4. **Graphics, 5-Finger Anatomy, Prop Continuity & Watermarks:** Clean 5-finger hands, zero prop morphing or pickup pop-ins/duplicate shelf objects (verify pickup-to-handover at `8 fps` full-counter crop), zero garbled shelf text, zero baked-in subtitles, `@handles`, or AI corner sparkles.
5. **Telugu/Tenglish Slang & Voice Accuracy:** Crisp colloquial pronunciation, **syllable-by-syllable Telugu phonetic audio audit** (catch doubled *vattulu*/geminate stutters like `"కొరకొద్దని"` → `"కొరకొద్దద్దని"`, slurred consonants, rushed multi-sentence lines, and dropped punchline words like `"పళ్లతో"`), zero duplicate/echoed phrases (`"లైక్ కొట్టి, లైక్ కొట్టి"`), locked voice identity & gender, zero profanity, no clipped final syllable at `15.0s`.
6. **Audio Mix, Street Ambience & Comic Stings:** Grounded street/room ambience during setup (no loud distracting BGM), crisp comic flute/chime/sting hits, clean `-14 LUFS` headroom.
7. **Cross-Clip Seam, 180° Spatial Lock & Time-Skip Alignment:** Motu stays screen-left / Co-Star screen-right across cuts, consistent lighting/color warmth, smooth joins (or clean custom `1.2s` `ffmpeg` time-skip card for Archetype C).

Log all findings with exact timestamps in `episodes/epXX_<slug>/qa_report.md`.

### Stage 6 — Iterative Correction & Re-Watch Loop (`v1 → v2 → v3 → v4`)
For every defect detected in Stage 5:
- **Regenerate in Flow (`_v2.mp4`, `_v3.mp4`):** For character/hair-tuft/mustache drift, wrong voice gender, listener lip-flapping, garbled shelf text, Telugu stutters, duplicate CTA/dialogue echoes from over-wide beat windows, rushed co-star lines, prop pickup pop-ins, clipped final words, or off-style ending frames. Tighten dialogue beat windows to `~2.0–2.5 words/sec`, add explicit `0.3s` breath pauses or `1.0s` shelf reach-back / `00:00` foreground prop staging, use positive action locks (tuck hands behind the back in the preceding beat rather than negative phrasing over props), and never overwrite earlier versions.
- **Frame-Accurate Hybrid Video-Only Splice (`ffmpeg`):** If `v2` has 10/10 Telugu slang audio + other shots, and `v3` fixes ONLY one shot's visual/lip-sync on the exact same hard cut, splice ONLY that shot's video frames (`trim=start_frame:end_frame`) onto `v2`'s untouched audio track (`0 ms` audio drift).
- **Fix Surgically via `ffmpeg`:** Trim `seg_01` tail holds to `~0.5s` and `seg_02+` opening dead air to `0.2–0.3s` (`≤ 1.0s` total cross-clip dialogue gap), trim clean pre-cut repeated phrases via `ffmpeg` (`25ms` fades) when the surrounding clip is clean, crop/clean any corner AI sparkle, add `30–40ms` edge audio fades on multi-clip joins, render custom `1.2s` `3 రోజుల తర్వాత...` time-skip cards (Archetype C), and normalize to `-14 LUFS` (`TP=-2.0`).
- **Mandatory Re-Watch + `4 fps` / `8 fps` Zoom Verification:** Watch every fixed clip end-to-end via `read_file`, run a **`4 fps` zoomed face contact sheet** on every listener/VO reaction window, AND run an **`8 fps` full-prop/counter contact sheet** on pickup-to-handover and physical prop-contact beats (using a hard cut to a prop-level close-up if a bend-down beat ever causes AI prop levitation). **NEVER skip a fresh syllable-by-syllable Telugu audio audit on a visual-fix regeneration (`v2`/`v3`/`v4`)** — fixing a visual bug can introduce a new audio stutter (e.g., `"కొరకొద్దని"` → `"కొరకొద్దద్దని"`); if a visual-fix take has 10/10 visuals but a syllable stutter while an earlier take has 10/10 clean audio, regenerate or perform a clean audio/video hybrid splice.

### Stage 7 — Studio Final Assembly, Word-Audited Subtitles & Master Watch
1. **Audit Subtitles Word-for-Word Against Final Audio:** Verify every spoken Telugu/Tenglish word and exact millisecond of the approved clip(s), update `final/epXX_subtitles.ass` to match spoken audio 100%, split 2-part realization + reaction lines into **2 sequential subtitle cards**, highlight the **punchline keyword in bright gold/yellow**, leave **NO subtitle over the final peak belly-laugh / jaw-drop shock freeze / 3D wink-wave hold**, and **visually preview the widest Telugu subtitle lines via `ffmpeg` + `read_file`** (`840–890px` box width) so zero text crowds the border.
2. **Stitch & Master (`assemble_epXX.ps1`):** Upscale cleanly (`lanczos` to `1080×1920`), uniform `24 fps` (or `30 fps`), H.264 High (`yuv420p`, `bt709`, `8–10 Mbps`), AAC-LC `48 kHz` Stereo (`~192 kbps`), `-14 LUFS` (use `TP=-2.0` in `loudnorm` or two-pass `loudnorm` so post-AAC true peak stays strictly `≤ -1.5 dBTP`), matching the episode's tier (`12–15s` / `20–29s` / `42–59.5s`, strictly `< 60.0s`), burning in the clean top-left `✦ మోటూ పట్లూ కామెడీ` pill badge and gold-highlighted `Nirmala UI` Telugu subtitles.
3. **Final End-to-End Master Watch:** Watch `episodes/epXX_<slug>/final/epXX_final.mp4` completely from `00:00` to the final frame via `read_file` from a real viewer's perspective. Confirm **ZERO live-action meme cuts**, zero `@handles`/sparkles, zero sync drift, zero subtitle typos, and strong comedy punch before delivering!

### Stage 8 — Publish Pack, Series Memory & Automatic Skill-Memory Sync
1. Generate `episodes/epXX_<slug>/final/publish_pack.md` (Pro Skill #5 below) with 3 viral Telugu + English Titles, pinned Telugu comment prompt, caption, and comedy Shorts/Reels hashtags.
2. Append a 1-line summary to `episodes/SERIES_LOG.md` (episode ID, reel tier, comedy archetype, title, Motu costume variant, characters used/added, ending payoff style, status).
3. **Automatic Self-Learning Memory Sync (Conditional — Quality-Driven Only):**
   - **ONLY trigger when** during this episode we either: (a) caught and fixed a **repeatable mistake/defect** (via QA or user feedback), OR (b) discovered a **reusable prompt, Telugu slang, editing, audio, subtitle, or workflow upgrade** that measurably improved output.
   - **Auto-Update the Exact Right Master Docs:**
     - Prompt, Flow, lip-sync, or defect-fix lesson → update [GOOGLE_FLOW_INSTRUCTIONS.md](file:///C:/Users/akhil/Documents/M_P/GOOGLE_FLOW_INSTRUCTIONS.md) & [Skills.md](file:///C:/Users/akhil/Documents/M_P/Skills.md).
     - Screenplay, tier pacing, Telugu slang, visual, or subtitle lesson → update [MASTER_SCRIPT_STANDARD.md](file:///C:/Users/akhil/Documents/M_P/MASTER_SCRIPT_STANDARD.md) & [MP_EP2_PRODUCTION_BLUEPRINT.md](file:///C:/Users/akhil/Documents/M_P/MP_EP2_PRODUCTION_BLUEPRINT.md).
     - High-priority non-negotiable guardrail → sync into [AGENTS.md](file:///C:/Users/akhil/Documents/M_P/AGENTS.md).
   - Keep rules concise and deduplicated, and briefly list which master docs were updated in the final delivery message.

---

## 3. Nano Banana Character Creation Protocol (Inside Google Flow)

Whenever a script introduces a character or Motu costume variant NOT already present in `characters/`:

1. **Tool:** Use **Nano Banana 2.1** inside Google Flow (`https://flow.google.com` → Create Image / Ingredients, Flow credits only).
2. **Consistency Anchors:** Match our 3D Indian Pixar/cartoon comedy look (warm golden-afternoon sunlight, soft subsurface skin glow, expressive oversized eyes with crisp catchlights, tactile cotton/silk Indian fabrics, warm Indian neighborhood street softly blurred in shallow bokeh).
3. **Motu Identity & Co-Star Color Rules:**
   - Every Motu variant MUST preserve his exact plump round belly, shiny bald head with **fluffy black hair tufts strictly at lower sides/back**, thick curled black handlebar mustache, and clean 5-finger hands.
   - Give every co-star a vibrant contrasting single-color outfit against Motu's red/saffron (e.g., royal purple floral saree for Aunty/Wife, mustard yellow + round glasses for Patlu, pale blue pajamas for Sleepy Shop Owner, khaki uniform for Chingum).
4. **Framing Rule:** Full-body solo standing portrait, centered, `9:16` vertical, expressive character-defining pose, holding signature prop if needed, **strictly ZERO text, `@handles`, watermarks, AI sparkles, or extra people**.
5. **Save & Reuse Rule:**
   - Verify via `read_file` first.
   - Save permanently to `C:\Users\akhil\Documents\M_P\characters\<Character_Name>.jpg`.
   - Keep recurring cast stored inside Flow's **`MP Master Cast Vault`** project so all future Motu Patlu reels can attach them cleanly with zero local upload friction.

---

## 4. Google Flow Autonomous Execution, Login (`.env`) & Standing Permissions

### A. Standing Autonomy & Zero-Prompt Rule
The user has granted **standing full permission** for Antigravity to execute the entire Google Flow pipeline end-to-end (`https://flow.google.com`) and deliver ONLY the final **100% clean 3D animated QA-approved `epXX_final.mp4`** without stopping for routine approvals:
- **DO NOT** pause to ask for script sign-off, video-generation confirmation, Flow credit confirmation, or manual clicks on `Start generation`.
- **DO NOT** attach leftover characters from unrelated projects (like Tenali Rama or Martian Dynamics) — use ONLY `MP Master Cast Vault` / current-episode Motu Patlu Ingredients.
- **ONLY** pause for user input if Google presents a real unresolvable login/2FA/CAPTCHA challenge on screen (never attempt to bypass or solve a real CAPTCHA/2FA gate).

### B. `.env` File Location, Keys & Security Rules
Credentials are stored in `VIDEOS/.env` (`C:\Users\akhil\Documents\M_P\VIDEOS\.env`, with fallback check at workspace root `.env`):

```dotenv
GMAIL_USER=<google_account_email>                      # Flow sign-in if session expires
GMAIL_PASS=<google_account_password>                   # Flow sign-in if session expires
GEMINI_API_KEY=<optional_api_key>                      # OPT-IN ONLY: NEVER use unless user explicitly requests API credits!
```
Google Flow URL: `https://flow.google.com/` (or `https://labs.google/fx/tools/flow`)

- **Strict Secret Hygiene:** Antigravity reads `.env` silently only if needed and **NEVER** prints, logs, commits, or repeats API keys/passwords/tokens in chat replies, `script.md`, or `qa_report.md`.
- **Flow Credits Default:** Always use Google Flow Credits (`Omni 1.2 Flash`, `9:16`, `720p`, `15s`, `x1`) unless the user explicitly instructs otherwise.

---

## 5. Extra Pro-Level Skills Built Into Every Reel

To make every Motu Patlu Telugu comedy reel punchier and cleaner than the last, Antigravity applies these **6 value-add skills** automatically:

1. **Comedy Tier & Hook Optimizer:** Automatically matches the joke to its ideal runtime (**Tier 1 `15s`**, **Tier 2 `20–29s`**, or **Tier 3 `42–59.5s`**) and drafts 3 candidate `< 0.5s` hooks before locking the snappiest opener.
2. **Authentic Telugu & Tenglish Street-Slang Polish:** Converts stiff ideas into natural Andhra/Telangana comedy banter (`అన్నా`, `అమ్మా`, `అలా కాదన్నా`, `ఎలాగో...కదా`, `ఓహో!`, `-ఆ?!`, everyday Tenglish, family-safe roasts) capped strictly to finish by `14.0s` per 15s clip with zero AI stutters.
3. **Cross-Episode Continuity & Freshness Memory (`episodes/SERIES_LOG.md`):** Tracks every completed reel, Motu costume variant, supporting character added to `characters/`, comedy archetype, and payoff style so every reel feels fresh while keeping Motu & Patlu 100% consistent.
4. **Clean Studio Audio, Time-Skip & Seam Mastering (`ffmpeg`):** Trims `> 0.4s` silent opening dead air, removes any AI corner sparkle, renders custom `1.2s` Telugu/English time-skip cards (`3 రోజుల తర్వాత...`) when needed, normalizes stereo audio to `-14 LUFS`, applies `30–40ms` edge fades on multi-clip joins, and verifies exact `1080×1920`, uniform `24/30 fps`, and **100% clean 3D animation**.
5. **Shorts/Reels Publish Pack (`episodes/epXX_<slug>/final/publish_pack.md`):** Automatically generates 3 viral Telugu + English titles, a playful pinned comment prompt (e.g., *"పెళ్లైన మీ ఫ్రెండ్‌ని ట్యాగ్ చేయండి!"*), crisp description, and high-relevance Telugu Motu Patlu comedy hashtags ready to post immediately.
6. **Self-Improving Memory Loop (Automatic Doc Sync on Real Fixes):** Whenever a repeatable defect is caught and resolved or a workflow/slang/prompt upgrade measurably boosts quality, automatically distills that lesson into [Skills.md](file:///C:/Users/akhil/Documents/M_P/Skills.md), [GOOGLE_FLOW_INSTRUCTIONS.md](file:///C:/Users/akhil/Documents/M_P/GOOGLE_FLOW_INSTRUCTIONS.md), [MASTER_SCRIPT_STANDARD.md](file:///C:/Users/akhil/Documents/M_P/MASTER_SCRIPT_STANDARD.md), [MP_EP2_PRODUCTION_BLUEPRINT.md](file:///C:/Users/akhil/Documents/M_P/MP_EP2_PRODUCTION_BLUEPRINT.md), and [AGENTS.md](file:///C:/Users/akhil/Documents/M_P/AGENTS.md).

---

## 6. Lessons Learned & Never-Repeat Guardrails (`ep01–ep02` Post-Mortem)

Every real mistake caught during `ep01_samosa_alarm` (`v1 → v4`) and `ep02_freedom_oil_kirana` (`v1 → v3`) and its permanent fix so future reels never repeat it:

| # | Mistake Caught | Root Cause | Permanent Fix (Never Repeat) |
| :--- | :--- | :--- | :--- |
| **1** | **Hands-free gag broken (`seg_01` `v1`/`v2`):** Motu grabbed the samosa with both hands instead of biting hands-free. | Hands were lifted in front of chest on the prior beat (`4.2s`) + negative phrasing (*"NEVER touching the samosa"*) inside the action beat primed the model to grab it. | Tuck both arms behind the back in the **preceding** beat (`4.2s`) and use purely positive physical staging (*"arms tucked out of sight behind back, leaning straight forward onto plate"*). |
| **2** | **Dropped punchline keyword (`seg_01` `v2`):** Motu omitted `"పళ్లతో"` and spoke only `"కొరకొద్దని చెప్పలేదుగా!"`. | Fast/crowded `11.1–13.9s` dialogue window without explicit per-word articulation emphasis. | Run a **word-for-word audio check** against `script.md` on every clip and explicitly emphasize critical punchline words inside the prompt's audio line. |
| **3** | **Prop levitation / gravity cheat (`seg_01` `v3`):** Samosa floated off the plate up to Motu's mouth, missed by face-only `4 fps` crop. | Wide MCU forced a huge vertical bend-down + `4 fps` face crop cut off the plate/table surface. | For bend-down prop contact beats, hard-cut to a **low-angle prop/table-level close-up** and inspect an **`8 fps` full-character + full-prop/table contact sheet** (never face-only crops). |
| **4** | **Telugu syllable stutter (`seg_01` `v4` at `00:13`):** `"కొరకొద్దని"` spoken with a doubled *vattu* (`"కొరకొద్దద్దని"`), missed after focusing on the visual fix. | Stacked double-consonant Telugu compound (`ద్ద`) triggers AI TTS geminate stuttering, AND skipping a fresh syllable audit on a visual-fix regen (`v4`) lets new audio regressions slip through. | Break dense *vattulu* compounds in scripts into natural two-word splits (`"కొరకొద్దు అని"`), run a **mandatory syllable-by-syllable Telugu audio audit on EVERY version (`v1`–`v4`)**, and splice clean audio or regenerate if any syllable stutters. |
| **5** | **True peak overshoot (`ep01_final.mp4`):** Single-pass `loudnorm=I=-14:TP=-1.5` measured `-1.4 dBFS` after AAC encoding. | AAC lossy encoding adds ~`0.1–0.3 dB` inter-sample peak above `-1.5 dBTP`. | Always set `TP=-2.0` in `loudnorm` (or use two-pass `loudnorm`) so post-AAC true peak stays strictly `≤ -1.5 dBTP`. |
| **6** | **Cross-Clip Continuity & Dialogue Lag (`ep02_seg_01` → `seg_02` `3.4s` gap):** `1.2s` trailing chin-tap hold in `seg_01` + `2.4s` silent opening lead-in in `seg_02_v1` killed momentum at the join. | Leaving un-trimmed tail holds at the end of `seg_01` while `seg_02` started with an unprompted visual settle instead of instant dialogue/action. | Enforce **`≤ 1.0s` total cross-clip dialogue gap**: trim `seg_01` tail hold to `~0.5s` AND start `seg_02+` speech/action immediately by **`0.2–0.3s`**. |
| **7** | **Repeated Phrases / Wrong-Speaker Echo (`ep02_seg_01_v1` `"పెళ్లయిన వాడికి లేనిదా"` & `ep02_seg_02_v2` `"లైక్ కొట్టి, లైక్ కొట్టి"`):** Over-wide beat windows caused TTS to pad silence by duplicating words/phrases. | Beat duration exceeded natural Telugu speech rate (`4.5s` allocated for a 6-word CTA or extra padding before a cut). | Match dialogue beat windows tightly to word count (`~2.0–2.5 words/sec`, e.g., `2.6–3.0s` for a 6-word CTA, NEVER `4.5s`); audit every clip for duplicate phrases and trim clean pre-cut echoes via `ffmpeg` (`25ms` fades) or tighten & regenerate. |
| **8** | **Rushed / Colliding Multi-Sentence Co-Star Dialogue (`ep02_seg_02_v1` Kirana Aunty line):** Realization + reaction lines ran together breathlessly while handing over the pouch. | Multi-sentence reaction compressed into a tight window with no scripted breath beat and a single crowded subtitle card. | For realization + reaction lines during prop handling, keep wording lean (`6–7` words), allocate **`4.0–4.4s`**, script an explicit `0.3s` breath pause (`"ఓహో! ఫ్రీడమ్ ఆయిల్! ... భలే జోక్ వేశావ్ మోటూ!"`), and split subtitles into **2 sequential cards**. |
| **9** | **Prop Pop-In / Duplicate Shelf Object During Pickup (`ep02_seg_02_v2`/`v3` at `4.125–4.5s`):** Pouch transitioned edge-on / risked duplicating on the shelf during reach-and-handover. | Reaching from a stocked shelf without emptying the exact spot or staging the prop visibly in the foreground. | Either script an explicit **`1.0s` reach-back turn** to empty the shelf spot OR stage the prop visibly on the **foreground counter from `00:00`**, and verify pickup-to-handover frames at **`8 fps` full-counter crop**. |
| **10** | **Flow Automated Local File Upload Blocked (`NAVIGATION_NEEDS_PERMISSION` on `Upload media`):** Headless `setInputFiles` cannot bypass native file-picker permission gates on `flow.google.com`. | Attempting automated local uploads from disk instead of reusing Flow's persistent project asset library. | Store recurring cast inside Flow's **`MP Master Cast Vault`** and select exclusively via **`Add ingredients` → `Select project` → `MP Master Cast Vault`**; never rely on automated `setInputFiles` on `flow.google.com` (ask user once for manual upload only when a custom local image is strictly required). |
| **11** | **Standard Telugu 4th-Wall Follow CTA Pacing (`ep02_seg_02_v3`):** Overlong or poorly framed CTA triggers phrase repeats or subtitle clutter over the closing wink. | Uncalibrated CTA window length and missing listener/outro hold separation. | Pace `"నచ్చితే లైక్ కొట్టి, పేజ్‌ని ఫాలో అవ్వండి!"` briskly in **`2.6–3.0s`** (`~9.8–12.7s`) facing camera with co-star smiling closed-mouth, followed by a clean **`1.5–2.0s` 3D wink/wave hold** with **ZERO subtitles** over the final wink. |
