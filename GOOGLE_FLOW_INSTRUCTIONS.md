# Google Flow Autonomous Video Production & QA Instructions — Motu Patlu Telugu Comedy Reels
**Agent:** Antigravity  
**Production Tool:** Google Flow (`https://flow.google.com` / `labs.google/fx/tools/flow` — `Nano Banana 2.1` + `Omni 1.2 Flash` / Ingredients-to-Video / Frames-to-Video / SceneBuilder)  
**Style & Format Authority:** [MP_EP2_PRODUCTION_BLUEPRINT.md](file:///C:/Users/akhil/Documents/M_P/MP_EP2_PRODUCTION_BLUEPRINT.md) & [MASTER_SCRIPT_STANDARD.md](file:///C:/Users/akhil/Documents/M_P/MASTER_SCRIPT_STANDARD.md)  
**Master Cast Library:** `C:\Users\akhil\Documents\M_P\characters\`  
**Purpose:** End-to-end operating instructions for Antigravity to write Motu Patlu Telugu comedy scripts (`15s` / `~20–30s` / `~45–60s`), create and maintain consistent characters and costume variants in Google Flow, generate ordered 15-second video clips, watch every clip multimodally to detect all defects (lip-sync, Telugu slang, character alignment, garbled shelf text, watermarks, audio), fix every issue iteratively, and assemble a **100% clean 3D animated Motu Patlu comedy reel** with strictly ZERO live-action meme cutaways.

---

## 1. Core Operating Rules (Non-Negotiable)

1. **Follow Motu Patlu Studio Standards Strictly:** Every script, character, visual frame, camera move, Telugu slang line, sound cue, and subtitle MUST obey [MP_EP2_PRODUCTION_BLUEPRINT.md](file:///C:/Users/akhil/Documents/M_P/MP_EP2_PRODUCTION_BLUEPRINT.md) and [MASTER_SCRIPT_STANDARD.md](file:///C:/Users/akhil/Documents/M_P/MASTER_SCRIPT_STANDARD.md) (`1080×1920` `9:16` vertical, uniform `24 fps` or `30 fps`, high-craft 3D Pixar / Indian cartoon aesthetic, authentic Andhra/Telangana Telugu + Tenglish street banter, family-safe roasts).
2. **Flexible 15-Second Segment Structure (`1`, `2`, or `3–4` Clips):** Automatically match the number of ordered 15-second clips to what the joke/story demands — **Tier 1 (`12–15s` | `1 × 15s` clip)** for quick single-pun gags, **Tier 2 (`20–29s` | `2 × 15s` clips)** for escalating twists or two-act time-skip skits, or **Tier 3 (`42–59.5s` | `3–4 × 15s` clips, `< 60.0s`)** for full Motu Patlu comedy mini-episodes — generated strictly in narrative sequence via Google Flow.
3. **100% Clean 3D Animated Motu Patlu World (ZERO Live-Action Meme Cutaways):** **NEVER** splice real-world laughing people, viral reaction clips, TV judges, car kids, or copyrighted third-party title cards anywhere in the reel (especially never at the final frame!). Every single frame from `00:00.0` to the end MUST remain 100% inside the 3D animated Motu Patlu world, closing with a clean animated payoff (e.g., Motu belly-laughing `"హహహహహ!"` + victim jaw-dropped gasp `"ఆ?!"`, or cartoon sweat-drop shock freeze / Patlu facepalm).
4. **Character & Costume Consistency First:** Always check `characters/` before generating video. If any new character or Motu costume variant (`Motu_Classic.jpg`, `Motu_Casual.jpg`, `Motu_Swamiji.jpg`, `Patlu_Classic.jpg`, `Kirana_Aunty_Wife.jpg`, etc.) is required by the script, create them in Google Flow (`Nano Banana 2.1`) first and save the verified portrait into `characters/` before filming any clip featuring them.
5. **Watch Every Clip End-to-End & Versioned Fixes Only:** Never trust generation blindly. Antigravity MUST watch every generated clip (`v1`, `v2`, `v3`, and final master) using `read_file` (multimodal video + audio, plus `4 fps` zoomed face checks on silent-listener/reaction windows) and compare directly against `script.md` and `characters/`. Never overwrite an earlier failed clip — save fixes as `_v2.mp4`, `_v3.mp4`, and log every finding in `qa_report.md`.
6. **Zero Baked-In Subtitles, Watermarks, AI Sparkles, or Garbled Text During Clip Generation:** Always prompt Google Flow for **clean, text-free 3D video** (zero subtitles, zero mid-frame `@handles`, zero corner AI sparkles, zero gibberish text on background shop shelves/bottles). The top-left `✦ మోటూ పట్లూ కామెడీ` brand pill, any clean custom `ffmpeg` time-skip card (`3 రోజుల తర్వాత...`), and gold-highlighted Telugu/Tenglish subtitles are added cleanly in final assembly.
7. **Standing Full-Autonomy & Flow Credits First (Zero Permission Stops):** Use **Google Flow Credits (`https://flow.google.com`, Flow credits ONLY)** by default without pausing for routine confirmations or manual `Start generation` clicks — deliver ONLY the final QA-approved `epXX_final.mp4` directly (only pause if a genuine on-screen 2FA/login/CAPTCHA gate actually blocks progress).
8. **Strict Story-Accurate Ingredient Verification:** Before clicking `Start generation` on EVERY clip, verify the attached Ingredient thumbnails and exact slot order (`Ingredient 1 / 2 / 3`) against the current episode's `script.md` cast list — attach **ONLY** characters/props belonging to the current Motu Patlu episode (never leftover characters from unrelated projects or prior stories!).

---

## 2. Workspace Directory & File Naming System

Maintain this exact folder structure for every Motu Patlu reel/episode:

```text
C:\Users\akhil\Documents\M_P\
├── MP_EP2_PRODUCTION_BLUEPRINT.md        # Master Motu Patlu style, slang & audio bible
├── MASTER_SCRIPT_STANDARD.md             # 3-tier script standard & copy-paste template
├── GOOGLE_FLOW_INSTRUCTIONS.md           # This operating manual
├── characters\                           # Persistent master character library (shared across all reels)
│   ├── Motu_Classic.jpg                  # Red kurta, navy Nehru vest, yellow pajama
│   ├── Motu_Casual.jpg                   # Red polo t-shirt, blue jeans (night/street skits)
│   ├── Motu_Swamiji.jpg                  # Saffron robe, rudraksha malas, vibhuti tilak
│   ├── Patlu_Classic.jpg                 # Slim, round glasses, yellow kurta, blue trousers
│   ├── Kirana_Aunty_Wife.jpg             # Purple floral saree, maroon blouse, gold mangalsutra
│   └── <New_Character_Name>.jpg          # Auto-added whenever a new character is created in Flow
└── episodes\
    └── ep01_<short_english_slug>\        # Replace with current episode number & slug
        ├── script.md                     # Standardized comedy script + 1–4 × 15s Flow prompts
        ├── flow_prompts\                 # ALL_FLOW_PROMPTS.md + per-clip _v1/_v2/_v3 prompts
        ├── clips\                        # Strictly ordered Flow clips & versioned QA fixes
        │   ├── ep01_seg_01_v1.mp4        # 00:00 – 00:15
        │   ├── ep01_seg_02_v1.mp4        # 00:15 – 00:30 (Tier 2 & Tier 3)
        │   ├── ep01_seg_02_v2.mp4        # QA-fixed re-generation of seg 02
        │   └── ep01_seg_03_v1.mp4        # 00:30 – 00:45 (Tier 3 only; + seg_04 for ~60s)
        ├── assemble_ep01.ps1             # One-click ffmpeg mastering, time-skip & ASS burn-in script
        ├── qa_report.md                  # Multimodal QA findings, timestamps & fix tracking
        └── final\
            ├── ep01_subtitles.ass        # Word-audited Telugu/Tenglish subtitles (gold highlight)
            ├── publish_pack.md           # Viral Telugu/English titles, caption & hashtags
            └── ep01_final.mp4            # Final 100% clean 3D animated master reel
```

---

## 3. Phase 1 — Script & 15-Second Segment Planning (`script.md`)

When starting a new reel/episode (`epXX`), Antigravity writes `episodes/epXX_<slug>/script.md` following the exact 3-tier Motu Patlu formula:

### A. Flexible 15-Second Narrative Map (Tier 1: `15s` | Tier 2: `20–30s` | Tier 3: `45–60s`)

| Clip ID | Time Window | Duration | Applicable Tiers | Beats & Comedy Function Covered |
| :--- | :--- | :--- | :--- | :--- |
| **`seg_01`** | `00:00 – 00:15` | `15s` | **Tier 1, 2 & 3** | **Tier 1 (Complete Skit):** `0.5s` action hook → deadpan riddle → echo & head-scratch → snap-finger lightbulb pun → smug confirm + 3D belly-laugh.<br>**Tier 2 / 3 (Act 1):** Instant hook → Rule-of-3 escalating banter (`1.2–1.5s` ping-pong cuts) + shocking fakeout twist **OR** visitor problem + Roleplay Motu's tricky advice. |
| **`seg_02`** | `00:15 – 00:30` | `15s` | **Tier 2 & 3** | **Tier 2 (Complete Payoff):** Silent physical action run (sprint/shutter lift) **OR** Act 2 return after custom `1.2s` `ffmpeg` time-skip card (`3 రోజుల తర్వాత...`) → Motu's deadpan mic-drop punchline → **100% clean 3D animated payoff** (victim jaw-drop gasp/sweat-drops + Motu belly-laugh).<br>**Tier 3:** Escalating complication / second gag beat. |
| **`seg_03`** | `00:30 – 00:45` | `15s` | **Tier 3 only** | Escalating visual pattern interrupt (new Furfuri Nagar/street location, Patlu intervention, Chingum/Dr. Jhatka chaos, or samosa twist) building to peak slapstick clash. |
| **`seg_04`** | `00:45 – 01:00` | `15s` | **Tier 3 only** | Peak comedic twist reveal → Motu's savage deadpan one-liner → **100% clean 3D animated belly-laugh / Patlu facepalm payoff** (+ optional 1.5s animated 4th-wall Telugu comment-bait wink, strictly `< 60.0s`). |

### B. Required Metadata Inside `script.md`
For **every 15-second segment**, `script.md` MUST explicitly define:
1. **Cast & Ingredients List:** Exact filenames from `characters/` to attach in Google Flow's Ingredients drawer (max 3 per clip).
2. **Internal Multi-Shot Beat Timing:** Exact second-by-second visual cuts inside the 15s clip (e.g., `0.0–3.5s`, `3.5–8.0s`, `8.0–14.0s`, `14.0–15.0s` hold — or `1.2–1.5s` ping-pong phone cuts).
3. **Exact Telugu/Tenglish Spoken Dialogue + English Meaning + Speaker & Slang Tag:** Label each line with exact speaker, voice gender/age/tone (`[MOTU — Warm Playful Deadpan Male]`, `[KIRANA AUNTY — Expressive Telugu Female]`, `[PATLU — Sharp Exasperated Male]`), punchline gold-highlight keyword, and natural Telugu slang cadence.
4. **Camera Movement & 180-Degree Framing:** Explicit shot sizes (`Medium-Full`, `Two-Shot MCU`, `OTS Push-In`, `Ping-Pong MCU`, `Action Track`) locking Motu screen-left and co-star screen-right, keeping eyes in the upper-middle third (`25%–45%` from top) for `9:16` safe zones.
5. **Audio, Ambience & Minimalist Comic Stings:** Natural Indian street/room ambience during deadpan setup (ZERO loud constant BGM!), playful comic flute/chime/sting strictly on confusion, lightbulb, and payoff beats, plus pure foley during physical sprint/shutter runs.
6. **Ready-to-Paste Google Flow Prompt:** Clean, structured prompt for direct execution in Google Flow.

---

## 4. Phase 2 — Character Audit & Creating New Characters in Google Flow

Before generating ANY video clip:

1. **Audit Cast Against `characters/`:**
   - Compare every character and Motu costume variant listed in `script.md` against existing files in `C:\Users\akhil\Documents\M_P\characters\`.
   - Reuse existing portraits verbatim for recurring cast (`Motu_Classic.jpg`, `Motu_Casual.jpg`, `Motu_Swamiji.jpg`, `Patlu_Classic.jpg`, `Kirana_Aunty_Wife.jpg`, etc.).

2. **If a New Character or Motu Variant Is Needed — Create via Google Flow (`Nano Banana 2.1`):**
   - Open Google Flow's **Image Generation / Create Ingredient** workspace (`Nano Banana 2.1`, `9:16` Portrait, Flow credits ONLY).
   - Generate a **clean full-body solo reference portrait** following the Motu Patlu visual bible:
     - **Style:** High-craft 3D Pixar / modern Indian 3D cartoon feature-animation style matching our reference videos (warm subsurface skin glow, expressive oversized cartoon eyes with crisp white catchlights, tactile cotton/silk Indian fabrics).
     - **Motu Identity Lock (if generating a new Motu roleplay outfit):** Strictly preserve plump round belly, shiny bald head with **fluffy black hair tufts strictly at lower sides and back**, thick curled black handlebar mustache, bold curved eyebrows, clean 5-finger hands.
     - **Color Psychology:** Assign every co-star a vibrant single-color signature that contrasts cleanly against Motu's **red/saffron** (e.g., royal purple floral saree for Aunty/Wife, mustard yellow + round spectacles for Patlu, pale blue pajamas for Sleepy Shop Owner, khaki uniform for Chingum).
     - **Lighting & Backdrop:** Warm golden-afternoon sunlit Indian neighborhood street gently blurred with shallow depth of field.
     - **Pose:** Centered full-body standing portrait facing forward/slight 3/4 angle, expressive character-defining face, clean 5-finger hands, holding signature prop if needed.
     - **Negative Constraints:** Strictly NO text, NO subtitles, NO `@handles`, NO watermarks, NO AI corner sparkles, NO top-left badges, NO extra characters in frame.
   - **Verify & Update Library:**
     - Download the generated portrait.
     - Inspect it visually with `read_file` to verify 100% style match with existing images in `characters/` (check eyes, mustache/hair tufts, clean 5-finger hands, costume accuracy, zero text/sparkles).
     - Regenerate if there are any anatomy, style, or text artifacts.
     - Save the approved file into `C:\Users\akhil\Documents\M_P\characters\<Character_Name>.jpg` (`Title_Case_With_Underscores`).
     - Update the character reference path in `episodes/epXX_<slug>/script.md`.

---

## 5. Phase 3 — Generating Ordered 15-Second Clips in Google Flow

Generate clips strictly in narrative order (`seg_01` → `seg_0N`, from `1` clip for Tier 1 up to `4` clips for Tier 3) so continuity flows cleanly from start to finish:

### A. Generation Modes (Google Flow Web UI Primary vs. Opt-In API)
1. **Primary Autonomous Mode — Google Flow Web UI (`https://flow.google.com` — Flow Credits Only):**
   - Uses the signed-in browser session (`Video → Ingredients → Omni 1.2 Flash → 9:16 Portrait → 720p → 15 Sec → x1`, Flow credits per clip).
   - **`MP Master Cast Vault` Exclusive Ingredient Selection (No Automated `Upload media`):** Keep all verified recurring portraits (`Motu_Classic.jpg`, `Motu_Casual.jpg`, `Motu_Swamiji.jpg`, `Patlu_Classic.jpg`, `Kirana_Aunty_Wife.jpg`, etc.) inside Flow's **`MP Master Cast Vault`** project. On every reel, attach cast exclusively via **`Add ingredients` → `Select project` → `MP Master Cast Vault`** (and NEVER attach assets from unrelated Tenali Rama / Martian Dynamics projects!). **NEVER** attempt automated `Upload media` / `setInputFiles` on `flow.google.com` (blocked by the browser sandbox); if a brand-new character/prop is not yet in `MP Master Cast Vault`, ask the user for a one-time manual upload into the vault only when strictly needed.
   - **Story-Accurate Cast Audit Before Every Generation:** Before clicking `Start generation`, verify that ONLY the exact `≤ 3` characters/props belonging to the current segment in `script.md` are attached in exact slot order (`Ingredient 1 / 2 / 3`) — NEVER attach unrelated characters from other episodes!
   - **Clean `Start generation` Script Rule:** Click `Start generation` cleanly (`{ force: true }`) and monitor tile `%` progress. **NEVER** include anti-bot/challenge words (`captcha`, `recaptcha`, `verify`, `human`) inside Playwright `script` strings (that triggers false `BOT_CHECK_DETECTED` rejections before clicking). Only stop if an actual on-screen human-verification or login dialog genuinely appears.
   - Generate `seg_01` → `seg_0N` sequentially, downloading each `720p` MP4 immediately before starting the next so filenames map unambiguously.
2. **Opt-In Fallback Only — Direct API (`generate_omni_clip.py`):**
   - **STRICTLY DO NOT USE** unless the user **explicitly requests** spending `GEMINI_API_KEY` API credits instead of Google Flow credits (`python C:\Users\akhil\Documents\M_P\generate_omni_clip.py <prompt_file.md> <output_mp4> 15s <char1.jpg> <char2.jpg> <char3.jpg>`).
3. **Ingredients-to-Video (Mandatory for Character Consistency):**
   - Attach up to **3 character/prop images** from `characters/` per segment.
   - Always include a **STRICT CHARACTER SEPARATION LOCK** contrasting build, facial hair (Motu's thick curled mustache + bald dome with lower side/back hair tufts vs. clean-shaven/glasses Patlu or female co-star), and exact costume colors so the model NEVER blends faces or swaps clothes across Ingredients.

### B. Standard Upgraded Prompt Template (Per 15s Segment — Hardened for Motu Patlu Telugu Comedy)
Use this exact prompt structure for every Google Flow generation:

```text
STYLE & LIGHTING: High-craft 3D Pixar / modern Indian 3D cartoon feature-animation style, [Exact Setting — e.g., warm sunlit Indian neighborhood kirana store / moody wet nighttime street & cozy bedroom / sunny village banyan tree], warm cinematic lighting, shallow depth of field (`f/2.4`) softening background shelves/buildings, rich tactile Indian fabric & skin textures, expressive oversized cartoon eyes with crisp catchlights, vertical 9:16 framing, 24fps smooth animation.

STRICT CHARACTER SEPARATION LOCK (NEVER BLEND FACES OR SWAP OUTFITS):
- Ingredient 1 ONLY — Motu: plump round belly, shiny bald head with fluffy black hair tufts strictly at lower sides and back, thick curled black handlebar mustache, clean 5-finger hands, wearing [Exact Motu Variant Outfit — e.g., bright red kurta + navy Nehru vest + mustard-yellow pajama].
- Ingredient 2 ONLY — [Co-Star]: [Contrasting build, age, face, glasses/bindi/stubble, exact contrasting outfit color] — NEVER wear Motu's mustache, hair tufts, or red outfit!

15-SECOND MULTI-BEAT DIRECTION (START IMMEDIATELY BY 0.2-0.3s; <= 1.0s CROSS-CLIP GAP; TIGHT ~2.0-2.5 WORDS/SEC WINDOWS; STRICT CLOSED-MOUTH LISTENER LOCK!):
- [0.0-3.5s]: [Shot size, 180-degree spatial lock (Motu screen-left, Co-Star screen-right); on seg_02+ fire action/speech by 0.2-0.3s so seg_01 tail <=0.5-0.6s + seg_02 open <= 1.0s total cross-clip gap. Stage handheld props on foreground counter from 00:00 OR script a 1.0s reach-back turn to prevent shelf pop-ins. Listener keeps lips pressed CLOSED...]
- [3.5-8.0s]: [OTS push-in or rapid 1.2s–1.5s ping-pong cuts. For multi-phrase co-star lines during prop handling, give 4.0-4.4s with an explicit [0.3s breath pause] between phrases while Motu stays silent with closed mouth...]
- [8.0-14.0s]: [Twist / punchline / clean 3D animated payoff — match dialogue window tightly to ~2.0-2.5 words/sec (NEVER 4.5s for 6 words!). Optional 4th-wall Follow CTA ("నచ్చితే లైక్ కొట్టి, పేజ్‌ని ఫాలో అవ్వండి!") paced crisply in 2.6-3.0s followed by a clean 1.5-2.0s 3D wink/wave outro or Motu belly-laugh `"హహహహహ!"` + victim jaw-drop — STRICTLY 100% 3D animated scene!]

AUDIO, DIALOGUE & TELUGU SLANG (NATURAL COLLOQUIAL ANDHRA/TELANGANA TELUGU + TENGLISH — STRICT VOICE GENDER, PACING & ANTI-REPEAT LOCK):
- [0.2-3.0s] Motu (STRICTLY WARM PLAYFUL DEADPAN MALE VOICE — NEVER FEMALE; tight ~2.0-2.5 words/sec window): "[Exact Telugu/Tenglish line, speak cleanly ONCE]"
- [3.3-7.6s] [Co-Star] (STRICTLY [MALE / FEMALE] VOICE, unhurried 4.0-4.4s during prop handover): "[Phrase 1]" [0.3s breath pause] "[Phrase 2]"
- [9.8-12.7s] [Speaker] (explicit gender/tone, single-pass, ZERO repeated words/echoes; 2.6-3.0s for 6-word Follow CTA, followed by 1.5-2.0s clean 3D wink/wave/laugh hold): "[Exact Telugu/Tenglish line]"
- SFX & BGM: Natural street/room ambience (footsteps, faint morning birds, or night crickets), ZERO loud constant BGM during deadpan setup, crisp minimalist comic flute/chime/sting strictly on confusion, lightbulb, and payoff beats.

NEGATIVE CONSTRAINTS: STRICTLY 100% 3D ANIMATED MOTU PATLU WORLD ONLY (STRICTLY NO live-action humans, NO laughing-person meme cutaways, NO real-world footage), STRICTLY NO lip movement on non-speaking listeners or during off-screen VO, NEVER swap outfits or blend faces, NEVER wrong voice gender, NEVER clip the last word at 15.0s, NO stuttering or repeated Telugu words, NO baked-in text, NO subtitles, NO `@handles`, NO watermarks, NO AI corner sparkles, NO garbled legible text on background shelves/bottles/packets, NO deformed hands or 4-finger/6-finger glitches.
```

### C. Ordered Download & Technical Verification
1. Download each completed clip immediately into `episodes/epXX_<slug>/clips/` with strict ordered naming:
   - `epXX_seg_01_v1.mp4` *(Tier 1, 2 & 3)*
   - `epXX_seg_02_v1.mp4` *(Tier 2 & 3)*
   - `epXX_seg_03_v1.mp4` *(Tier 3 only)*
   - `epXX_seg_04_v1.mp4` *(Tier 3 ~60s only)*
2. Run `ffprobe` on each clip to confirm:
   - Valid `9:16` vertical dimensions (`width < height`, `720×1280` or `1080×1920`, scalable cleanly via `lanczos`)
   - Duration close to `15.0s` (assembled target: Tier 1 `12–15s`, Tier 2 `20–29s`, Tier 3 `42–59.5s`, strictly `< 60.0s`)
   - Active stereo audio stream (`48 kHz` or cleanly resampleable)

---

## 6. Phase 4 — Multimodal QA Inspection (Antigravity Watches Every Clip)

After clips are saved in `episodes/epXX_<slug>/clips/`, Antigravity MUST **watch every clip in exact order (`seg_01` → `seg_0N`) using `read_file`**, comparing every second of video & audio directly against `episodes/epXX_<slug>/script.md` and the reference images in `characters/`.

### The 7-Point Specialist QA Defect Matrix

Check and score EVERY clip across all 7 categories:

| Category | What Antigravity Must Actively Look & Listen For | Severity |
| :--- | :--- | :--- |
| **1. Character, Hair-Tuft & Visual Alignment** | Face likeness drift vs `characters/`? Motu's lower side/back hair tufts disappearing or mustache shape changing? Outfit colors shifting mid-clip or between clips? Patlu's round glasses warping? Wrong character on screen? Bad eye-line pushing faces into top-left badge or lower subtitle safe zone (`75%–84%`)? | `CRITICAL` |
| **2. Lip-Sync, Closed-Mouth Listeners & Facial Acting** | Mouth not moving while character speaks? Non-speaking listener opening/flapping mouth during another speaker's line or off-screen VO *(verify suspicious windows at `4 fps` zoomed on faces!)*? Wrong character's lips moving for another speaker's voice? Audio lagging lip movement (`> 120ms`)? Weak/stiff expression instead of deadpan, head-scratch, lightbulb pop, shock sweat-drops, or hearty belly-laugh? | `CRITICAL` |
| **3. Comedy Timing, Pacing & Clean 3D Ending** | Any live-action person or off-style meme footage anywhere? Slow silent lead-in (`> 0.6s` dead air at `00:00`) or **`> 1.0s` cross-clip dialogue lag** across `seg_01 → seg_02+`? Over-wide dialogue windows (`< 2.0 words/sec`, e.g., `4.5s` for 6 words) or rushed Follow CTA (must be brisk `2.6–3.0s` + `1.5–2.0s` 3D wink/wave hold)? Missing/altered joke beat or cut-off final animated laugh/shock freeze? | `CRITICAL` |
| **4. Graphics, 5-Finger Anatomy, Shelf Text & Watermarks** | Stubby 4-finger or 6-finger hands, warped limbs, or smeared side-profile face turns? **Prop pop-in / duplicate shelf objects during pickup-to-handover** *(verify at `8 fps`!)* or prop morphing? Garbled AI gibberish text on background shop shelves/bottles/packets? Accidental baked-in subtitles, `@handles`, or bottom-right AI corner sparkles? | `CRITICAL` / `MAJOR` |
| **5. Telugu/Tenglish Slang & Voice Accuracy** | Stiff/bookish Telugu or garbled Tenglish? **Repeated phrases / wrong-speaker echoes** from over-wide windows (e.g., `"లైక్ కొట్టి, లైక్ కొట్టి"`) or **rushed/colliding multi-phrase co-star lines** during prop handling (missing `0.3s` breath pause)? **Syllable-by-syllable *vattu*/geminate stutters** (`"కొరకొద్దద్దని"`) or dropped words — including regressions on visual-fix regens (`v2`/`v3`)? Wrong voice gender/age, profanity, or clipped final syllable at `15.0s`? | `CRITICAL` |
| **6. Audio Mix, Street Ambience & Comic Stings** | Loud distracting BGM ruining deadpan setup? Missing grounded foley (footsteps, birds, shutter rattle, phone click) or missing comic flute/chime/sting punctuation? Volume jumps or harsh peaks (`> -1.0 dBTP`)? | `MAJOR` |
| **7. Cross-Clip Seam, 180° Spatial Lock & Time-Skip Alignment** | Clips out of narrative sequence or **`> 1.0s` cross-clip dialogue lag** (`seg_01` tail hold `> 0.5–0.6s` + `seg_02+` slow open `> 0.3s`)? Characters flipping sides (breaking Motu-left / Co-Star-right `180°` lock)? Jarring jump in lighting warmth, camera scale, or audio room tone between `seg_01 → seg_02` (or missing clean custom `1.2s` `ffmpeg` time-skip card for Archetype C)? | `MAJOR` |

### QA Report Format (`episodes/epXX_<slug>/qa_report.md`)
Record every clip's pass/fail verdict in `episodes/epXX_<slug>/qa_report.md`:

```markdown
# QA Report — Episode XX

| Clip | Version | Status | Issues Found (with Timestamps) | Fix Action |
| :--- | :--- | :--- | :--- | :--- |
| `epXX_seg_01` | `v1` | PASS | None — hook hits at 0.3s, authentic Telugu slang, locked Motu mustache/hair tufts, clean closed-mouth listener. | Ready for assembly |
| `epXX_seg_02` | `v1` | FAIL | `[00:06.2]` Background oil pouch showed garbled AI text; `[00:14.7]` final syllable clipped. | Regenerate in Flow (`v2`) with soft-bokeh generic shelves + trimmed 2 words to finish by `13.8s` |
| `epXX_seg_02` | `v2` | PASS | All v1 issues resolved; clean 3D belly-laugh ending verified end-to-end via `read_file` + `4 fps` check. | Ready for assembly |
```

---

## 7. Phase 5 — Issue Resolution & Re-Verification Loop (`v1` → `v2` → `v3`)

Whenever ANY `CRITICAL` or `MAJOR` defect is found, Antigravity MUST fix it using the right resolution strategy and **never skip re-watching the fixed version**:

### A. Defect-to-Fix Routing Playbook

| Issue Type Detected | Exact Resolution Method |
| :--- | :--- |
| **Motu hair-tuft / mustache / costume drift or face-merge** | Re-attach exact `characters/Motu_<Variant>.jpg` + co-star references; reinforce **STRICT CHARACTER SEPARATION LOCK** detailing Motu's bald dome + lower side/back black hair tufts + curled mustache + exact outfit vs. co-star's build/outfit; regenerate as `_v2.mp4`. |
| **Non-speaking listener opening/flapping mouth during another speaker's line or VO** | Explicitly command *"CRITICAL ACTING RULE: While [Speaker] talks, [Listener] keeps lips pressed tightly CLOSED with ZERO lip movement!"*; regenerate AND verify at **`4 fps` zoomed on faces**! If another version already has 10/10 audio + other shots, do a **frame-accurate `ffmpeg` video-only splice** (`trim=start_frame:end_frame`, keeping untouched audio for `0 ms` drift). |
| **Prop-restraint / hands-free physical gag failing (e.g., character still grabs prop)** | Remove negative phrasing inside the action beat itself (like *"NEVER touching X"*) and avoid raising hands in front of the prop on the prior beat; instead lock the hands behind the back in the preceding beat and describe the exact positive motion (*"arms tucked out of sight behind back, leaning straight forward to bite directly off the plate"*). |
| **Prop levitating / floating up to character during bend-down contact beat** | Never rely on a static wide MCU when a character must bend far down to contact a table/floor prop — hard-cut to a **low-angle prop-level close-up** so the character's head enters right at prop height, and always verify physical contact beats with an **`8 fps` full-prop/table contact sheet** (not face-cropped sheets alone). |
| **Wrong voice gender / robotic or bookish Telugu delivery** | Explicitly lock speaker gender, age & colloquial Andhra/Telangana street tone in BOTH the dialogue line and Negative Constraints (*"STRICTLY WARM PLAYFUL MALE VOICE — NEVER FEMALE! Natural everyday Telugu slang"*), simplify tongue-twisters into phonetic Telugu-script Tenglish; regenerate as `_v2.mp4`. |
| **Telugu stutter / doubled *vattu* / repeated or dropped word / clipped final syllable at `15.0s`** | Trim 1–2 words so all speech finishes comfortably by `14.0s` (leaving a `1.0s` clean 3D laugh/shock hold), break dense stacked *vattulu* compounds in `script.md` into clean spoken two-word splits (e.g., `"కొరకొద్దు అని"` instead of `"కొరకొద్దని"`), explicitly write *"speak cleanly ONCE, articulate EVERY syllable"*, and regenerate as `_v2.mp4`/`_v3.mp4` — OR if an earlier version already has 10/10 clean audio, splice that stutter-free audio onto the winning video via `ffmpeg`! |
| **Over-wide dialogue window causing repeated phrases / wrong-speaker echoes** | Tighten dialogue window to **`~2.0–2.5 words/sec`** (e.g., `2.6–3.0s` for a 6-word line/Follow CTA — NEVER `4.5s`) + add explicit single-pass lock (`"speak cleanly ONCE"`); or if one clean pass exists, trim the pre-cut duplicate via `ffmpeg` with `25ms` edge audio fades. |
| **Rushed / colliding multi-phrase co-star line during prop handling** | Allocate **`4.0–4.4s`** with an explicit **`0.3s` breath pause** between phrases (recognition exclamation + `[0.3s pause]` + reaction compliment) and split into **2 sequential subtitle cards** in `epXX_subtitles.ass`. |
| **Prop pop-in / duplicate shelf object during pickup** | Stage the prop on the **foreground counter from `00:00`** OR script an explicit **`1.0s` reach-back turn** toward the shelf before pickup, and verify the full pickup-to-handover beat at **`8 fps`**. |
| **Cross-clip continuity & dialogue lag (`> 1.0s` gap across `seg_01 → seg_02+`)** | Trim `seg_01` trailing hold to **`~0.5s`** via `ffmpeg` AND start `seg_02+` speech/action within **`0.2–0.3s`** (unless a silent action run is scripted) so total cross-clip dialogue gap stays `≤ 1.0s`. |
| **Garbled AI shelf text / 4-finger hands / prop morphing / baked-in text** | Add explicit negative constraints (*"colorful generic packaging softly blurred in shallow depth-of-field bokeh, strictly NO legible text on bottles/packets, clean 5-finger hands, NO `@handles`, NO corner sparkles"*), avoid awkward off-frame 180° side-profile turns; regenerate as `_v2.mp4`. |
| **Any live-action / off-style reaction frame creeping into ending** | Strictly reject clip, reinforce *"100% 3D ANIMATED MOTU PATLU WORLD ONLY — end on 3D animated Motu belly-laugh & victim jaw-drop shock freeze"*; regenerate as `_v2.mp4`. |
| **Subtitle tightness, missing punchline highlight, or wording mismatch** | Audit final subtitles **word-for-word against actual spoken audio**, highlight punchline keyword in bright gold/yellow, widen ASS box (`840–890px`) for wider Telugu lines, preview widest cards via `ffmpeg` + `read_file`, and leave NO subtitle over final peak shock/belly-laugh beats. |
| **Opening silent dead air (`> 0.4s`), AI corner sparkle, or seam clicks** | Fix surgically with `ffmpeg` (`-ss` crisp opening trim so action/hook starts immediately, subtle crop/clean if an AI corner sparkle appeared, `30–40ms` edge audio fades on multi-clip joins, custom `1.2s` animated `3 రోజుల తర్వాత...` card for Archetype C, `loudnorm=I=-14:TP=-2.0:LRA=11` or two-pass so post-AAC true peak stays `≤ -1.5 dBTP`, `lanczos` upscale to `1080×1920`). |

### B. Mandatory Re-Watch Rule
- After saving every `_v2.mp4` (or `_v3.mp4`) clip, Antigravity MUST watch the entire clip via `read_file` to verify:
  1. Every logged `v1` defect is 100% gone.
  2. **Perform a fresh syllable-by-syllable Telugu audio audit + check that no new visual, lip-sync, prop-physics (`8 fps`), or audio regressions appeared** — never assume a visual-fix regeneration (`v2`/`v3`/`v4`) kept clean audio (catch doubled *vattulu* stutters like `"కొరకొద్దద్దని"` and dropped words immediately).
- Update `episodes/epXX_<slug>/qa_report.md` with the `v2` verdict.
- **Retry Cap:** Allow up to **3 versions (`v1 → v2 → v3`)** per segment. If a specific shot still fails after `v3`, stop and present the exact clip, defect timestamps, and 2–3 creative workaround options to the user.

---

## 8. Phase 6 — Final Assembly, Branding, Subtitles & Master Watch

Once ALL required segments (`seg_01` for Tier 1; `seg_01–02` for Tier 2; `seg_01–03/04` for Tier 3) pass QA:

1. **Ordered Stitching & Clean Mastering (`ffmpeg` via `assemble_epXX.ps1`):**
   - Concatenate the latest **PASS** version of each segment in strict narrative sequence (`seg_01` → `seg_0N`), inserting a clean studio-rendered `1.2s` Telugu/English animated time-skip card (`3 రోజుల తర్వాత...`) between Act 1 and Act 2 if Archetype C calls for one (ZERO copyrighted SpongeBob cards!).
   - Trim any `> 0.4s` silent dead air at `00:00` and remove any corner AI sparkle cleanly.
   - Normalize all streams uniformly to: **`1080×1920` (`9:16`)**, uniform **`24 fps`** (or **`30 fps`**), **H.264 High (`yuv420p`, `bt709`, `8–10 Mbps`)**, **AAC-LC `48 kHz` Stereo (`~192 kbps`)**, loudness normalized (**`-14 LUFS`, `TP ≤ -1.5 dBTP`**), matching the target Reel Tier (`12–15s` / `20–29s` / `42–59.5s`, strictly `< 60.0s`).
2. **Apply Clean Brand Overlay & Word-Audited Telugu/Tenglish Subtitles:**
   - Overlay the persistent top-left pill badge: `✦ మోటూ పట్లూ కామెడీ` (dark translucent rounded pill, thin warm gold border, safe top-left margin — ZERO mid-frame `@handles`!).
   - Generate `episodes/epXX_<slug>/final/epXX_subtitles.ass` timed accurately to the spoken audio of the final stitched clip(s):
     - Centered in lower safe zone (`75%–84%` from top).
     - Dark semi-transparent rounded box with thin gold/yellow border, bold white `Nirmala UI` Telugu font, **strict max 2 short lines**, highlighting the **punchline keyword in bright gold/yellow**.
     - Audit every subtitle word 100% against the actual spoken Telugu/Tenglish audio, preview widest cards via `ffmpeg` + `read_file`, and leave **NO subtitle over the final peak facial-shock / belly-laugh beat**.
3. **Final End-to-End Master QA Watch (Mandatory):**
   - Watch `episodes/epXX_<slug>/final/epXX_final.mp4` end-to-end with `read_file` from `00:00` to the final frame.
   - Confirm:
     - [ ] **100% Clean 3D Animated Motu Patlu Video:** Strictly ZERO live-action laughing people, meme cutaways, `@handles`, or AI corner sparkles anywhere from Frame 1 to the last frame!
     - [ ] Exact tier runtime (`12–15s` / `20–29s` / `< 60.0s`), zero silent dead air at `00:00`, clean animated laugh/shock ending.
     - [ ] All segments flow seamlessly in exact screenplay order with `180°` spatial continuity and zero audio sync drift.
     - [ ] Characters match `characters/` consistently (Motu's mustache, bald dome + lower side/back hair tufts, 5-finger hands, outfits) with zero garbled background shelf text.
     - [ ] Spoken Telugu/Tenglish slang sounds natural, crisp, and family-safe; subtitles match spoken audio word-for-word, fit inside 2 lines, highlight the punchline cleanly, and stay inside mobile safe zones.
     - [ ] Top-left `✦ మోటూ పట్లూ కామెడీ` pill badge stays crisp and unobstructed throughout.
4. **Report Delivery to User:**
   - Share clickable links to `epXX_final.mp4`, `script.md`, `qa_report.md`, `publish_pack.md`, and any newly added character portraits in `characters/`.
