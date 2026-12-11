# Master Script Style Standard & Idea-to-Video Workflow — Motu Patlu Telugu Comedy Reels
**Series Brand:** `✦ మోటూ పట్లూ కామెడీ` (M_P — Motu Patlu Telugu Comedy Shorts & Reels)  
**Workspace Root:** `C:\Users\akhil\Documents\M_P\`  
**Companion Standards:**
- Visual, Screenplay, Slang, Audio & Retention Rules: [MP_EP2_PRODUCTION_BLUEPRINT.md](file:///C:/Users/akhil/Documents/M_P/MP_EP2_PRODUCTION_BLUEPRINT.md)
- Google Flow Clip Generation & QA Manual: [GOOGLE_FLOW_INSTRUCTIONS.md](file:///C:/Users/akhil/Documents/M_P/GOOGLE_FLOW_INSTRUCTIONS.md)
- Shared Character Reference Library: `characters/`

**Purpose:** Standardizes the exact script format, authentic Telugu/Tenglish comedy slang laws, folder layout, and end-to-end execution workflow so that whenever the user shares **any basic joke or comedy premise** (even 1–3 sentences), Antigravity automatically produces a uniform, production-ready `script.md`, generates all characters & ordered 15-second clips via Google Flow, reviews and fixes all defects, and delivers a **100% clean 3D animated Motu Patlu comedy reel** (with **STRICTLY ZERO live-action meme/laughing-person cutaways**) inside its own dedicated episode folder.

---

## 1. End-to-End Trigger Workflow (Basic Comedy Idea → Clean Final Reel)

Whenever the user gives a basic joke or episode idea (even 1–3 sentences), Antigravity executes these **7 standardized stages** in strict order:

```text
[User's Basic Comedy Idea / Joke]
        │
        ▼
Stage 1: Create Separate Episode Folder → episodes/epXX_<slug>/
        │
        ▼
Stage 2: Write Standardized Script → episodes/epXX_<slug>/script.md
         (Pick Reel Tier: 15s / 20–29s / 42–59s + Archetype A/B/C + Telugu Slang Lock)
        │
        ▼
Stage 3: Character Library Sync → Check characters/
         (Reuse existing Motu/Patlu/cast; create any new character or Motu costume
          variant in Google Flow and save verified portrait into characters/<Name>.jpg)
        │
        ▼
Stage 4: Generate Ordered 15-Second Clips in Google Flow (1 to 4 clips)
         → episodes/epXX_<slug>/clips/epXX_seg_01_v1.mp4 ... seg_0N_v1.mp4
        │
        ▼
Stage 5: Multimodal Watch & Review (read_file on every clip + 4fps lip checks)
         → Log all visual, lip-sync, Telugu slang, anatomy & audio issues
            into episodes/epXX_<slug>/qa_report.md
        │
        ▼
Stage 6: Fix & Re-Watch Loop (v1 → v2 → v3 if needed)
         → Regenerate defective clips in Flow or surgically fix via ffmpeg
            and re-watch every fixed clip until 100% PASS
        │
        ▼
Stage 7: Assemble 100% Clean 3D Animated Master + Clean Branding + Telugu Subtitles
         → episodes/epXX_<slug>/final/epXX_final.mp4 (ZERO live-action meme clips!)
```

---

## 2. Separate Episode Folder Convention (Mandatory)

Every reel/episode MUST live in its **own separate folder** under `episodes/`, while sharing the global `characters/` library at workspace root:

```text
C:\Users\akhil\Documents\M_P\
├── MP_EP2_PRODUCTION_BLUEPRINT.md
├── GOOGLE_FLOW_INSTRUCTIONS.md
├── MASTER_SCRIPT_STANDARD.md
├── Skills.md
├── characters\                          # Global cast library shared across ALL reels
│   ├── Motu_Classic.jpg                 # Red kurta, navy Nehru vest, yellow pajama
│   ├── Motu_Casual.jpg                  # Red polo t-shirt, blue jeans (street/night skits)
│   ├── Motu_Swamiji.jpg                 # Saffron robe, rudraksha malas, vibhuti tilak
│   ├── Patlu_Classic.jpg                # Slim, round glasses, yellow kurta, blue trousers
│   ├── Kirana_Aunty_Wife.jpg            # Purple floral saree, maroon blouse, gold mangalsutra
│   └── <Any_New_Character>.jpg          # Shop owner, Chingum, Dr. Jhatka, Chaiwala, etc.
└── episodes\
    ├── ep01_<short_english_slug>\       # Example: ep01_freedom_oil_shop
    │   ├── script.md                    # Standardized comedy script + Flow prompt cards
    │   ├── flow_prompts\                # ALL_FLOW_PROMPTS.md + per-clip _v1/_v2/_v3 prompts
    │   ├── clips\                       # Ordered 15s clips (v1, v2, v3, v4 composite)
    │   │   ├── ep01_seg_01_v1.mp4
    │   │   └── ep01_seg_02_v1.mp4       # (1 clip for 15s reel; 2–4 clips for 20–59s reels)
    │   ├── assemble_ep01.ps1            # One-click ffmpeg studio mastering script
    │   ├── qa_report.md                 # Clip-by-clip QA audit log (incl. 4fps face checks)
    │   └── final\
    │       ├── ep01_subtitles.ass       # Audio-synced gold-highlighted Telugu/Tenglish subs
    │       ├── publish_pack.md          # Viral Telugu/English titles, caption, hashtags
    │       └── ep01_final.mp4           # Final 100% clean 3D animated master reel
    └── ep02_<short_english_slug>\       # Next reel in its own isolated folder
```

---

## 3. Standardized Script Writing Rules (Motu Patlu Telugu Comedy DNA)

Distilled frame-by-frame from all three studio reference reels (`Freedom Oil Kirana Skit`, `Locked Inside Wine Shop Call`, and `Swamiji Motu & 3 Days Silence`). Every `script.md` MUST obey these **12 non-negotiable writing laws**:

1. **100% Clean 3D Animated Motu Patlu World — ZERO Live-Action Meme Cutaways (STRICT!):**
   - **NEVER** splice a random real-life person laughing, viral audition clips, TV judges, crying/laughing kids, or copyrighted third-party meme footage anywhere in the video (especially NEVER at the last frame!).
   - Every single frame from `00:00.0` to the final frame MUST remain **100% inside the 3D animated Motu Patlu universe**.
   - Close every reel with a **clean, native 3D animated comedic payoff**:
     - **Payoff A (Belly-Laugh + Jaw-Drop — Gold Standard):** Motu throws his head back holding his round belly laughing heartily (`"హహహహహ!"`) while the outsmarted character stands wide-eyed, jaw-dropped with a stunned gasp (`"ఆ?!"`).
     - **Payoff B (Sweat-Drop Shock Freeze):** The victim freezes bug-eyed with animated cartoon sweat drops + dramatic comic sting while Motu gives an innocent cheeky smile (or Patlu slaps his forehead sighing *"అయ్యో రామా!"*).
     - **Payoff C (Optional 1.5s Animated 4th-Wall Wink):** Motu laughs and glances toward camera with a snappy Telugu comment-bait one-liner (for 30s–59s reels).

2. **Three Standardized Reel Format Tiers (Mapped Cleanly to Google Flow `15s` Clips):**
   - **Tier 1 — Quick-Gag Reel (`12s – 15s` | `1 × 15s` Flow clip):** Single-location deadpan riddle/pun skit (`12 – 22` Telugu words). Best for ultra-punchy wordplay jokes.
   - **Tier 2 — Two-Beat Twist / Time-Skip Reel (`20s – 29s` | `2 × 15s` Flow clips — *PRIMARY SWEET SPOT!*):** Best for escalating phone/banter misunderstandings (`seg_01` Rule-of-3 buildup → `seg_02` physical sprint/action + deadpan twist) OR two-act time-skip roleplays (`seg_01` Act 1 advice → clean `1.2s` animated Telugu/English time-skip card in `ffmpeg` → `seg_02` Act 2 return & roast payoff).
   - **Tier 3 — Full Comedy Mini-Episode (`42s – 59.5s` | `3–4 × 15s` Flow clips, `< 60.0s` ceiling):** Multi-twist Motu + Patlu + supporting cast story with 2–3 escalating gags and a final animated laugh/CTA payoff.

3. **Word Count Budget, Tight Beat-Window Pacing & `14.0s` Speech Finish Buffer:**
   - **Tier 1 (`1 × 15s`):** `14 – 22` crisp Telugu/Tenglish words total (`~00:00.4` start → `~00:12.5` punchline → `12.5–14.8s` pure 3D animated laugh/shock hold).
   - **Tier 2 & Tier 3 (`2–4 × 15s`):** `22 – 30` words max per 15-second clip, ensuring ALL spoken words finish cleanly by **`14.0s`** (leaving a `1.0s` visual reaction/expression buffer so the last syllable NEVER clips at `15.0s`!).
   - **Tight Beat-Window Pacing (`~2.0–2.5` Telugu words/sec):** Size every dialogue window tightly to its word count (e.g., `2.6–3.0s` for a 6-word line or CTA — **NEVER** stretch a 6-word line across `4.5s`, which causes Omni 1.2 Flash to pad dead time by repeating phrases like `"లైక్ కొట్టి, లైక్ కొట్టి"`).
   - **4th-Wall Follow CTA Pacing:** When closing with `"నచ్చితే లైక్ కొట్టి, పేజ్‌ని ఫాలో అవ్వండి!"` (6 words), lock it to **`2.6–3.0s`** followed by a **`1.5–2.0s` clean 3D wink/wave hold** with **zero subtitles** over the wink.
   - Leave intentional `0.3s–0.5s` reaction pockets AND allow `2–4s` pure visual-action foley runs (e.g., jumping out of bed, sprinting down the street, yanking up a metal shutter) without unnecessary narration!

4. **Zero Dead Air & Cross-Clip Continuity (`≤ 1.0s` Gap):**
   - Start **in media res** immediately at `00:00.0 – 00:00.5`! Either Motu is already dialing/speaking on the phone (`"అన్నా, షాప్ ఎప్పుడు తెరిచేస్తారు?"`), the co-star immediately launches their problem (`"స్వామీజీ, మా ఆయన డ్యూటీ నుంచి..."`), or Motu finishes his final 2 brisk steps to a counter and speaks by `00:00.5`. Never waste `1.2s+` on silent dead air or slow *"ఒకప్పుడు..."* intros.
   - **Cross-Clip Seam Budget (`≤ 1.0s` total gap):** Keep `seg_01` tail hold `≤ 0.5–0.6s` and fire `seg_02+` speech or major action within `0.2–0.3s` (unless a silent visual action run is explicitly scripted) so the cut never stalls.

5. **Three Proven Comedy Archetypes (Choose One Per Episode):**
   - **Archetype A — Deadpan Riddle & Echo Pun (Tier 1, `15s`):** Motu asks a strange everyday riddle deadpan → Co-star echoes it verbatim with a questioning `-ఆ?!` while scratching their head → Snap-finger lightbulb `"ఓహో!"` + household/life pun → Motu beams `"ఆ... అదే అమ్మా!"` + 3D laugh reaction.
   - **Archetype B — Rule-of-3 Escalation + Physical Fakeout Twist (Tier 2, `20–29s`):** Rapid-fire `1.2s–1.5s` ping-pong cuts (`Motu asks calmly` → `Co-star answers` → `Motu repeats "అలా కాదన్నా..."` → `Co-star gets annoyed` → `3rd repeat` → `Co-star explodes!`) → Motu drops a shocking fakeout claim (*"I'm locked inside!"*) → Frantic silent visual action run → Innocent polite anti-climax punchline (*"ఎలాగో తెరిచావు కదా, రెండు ఇవ్వన్నా!"*) → Bug-eyed sweat-drop shock freeze + 3D laugh!
   - **Archetype C — Two-Act Roleplay & Time-Skip Mic-Drop (Tier 2, `20–29s`):** Act 1 (`seg_01`): Distressed visitor asks Roleplay Motu (Swamiji / Doctor / Astrologer / Boss) for help → Motu gives an absurdly simple trick/condition (`"నువ్వు మాత్రం 3 రోజులు మౌనంగా ఉండు"`) → Clean custom animated time-skip card (`3 రోజుల తర్వాత...` / `THREE DAYS LATER`, `1.2s` built in `ffmpeg`, never ripped SpongeBob footage) → Act 2 (`seg_02`): Excited visitor credits Motu's "magic" → Motu wags finger dropping the savage deadpan truth (`"అది మహిమ కాదమ్మా... నువ్వు మాట్లాడలేదు కదా!"`) → Victim gasps `"ఆ?!"` + Motu belly-laughs `"హహహహహ!"`.

6. **Authentic Everyday Telugu & Tenglish Voice Slang (Zero Bookish Telugu!):**
   Every line MUST sound like **real-life Andhra/Telangana street-corner banter** — never formal newsreader or textbook Telugu:
   - **Natural Tenglish Code-Mixing:** Always use English words Telugu speakers naturally use daily, written phonetically in clean Telugu script for accurate AI pronunciation: `ఆయిల్ ప్యాకెట్`, `షాప్`, `డ్యూటీ`, `ఫోన్`, `ఫ్రీడమ్`, `టెన్షన్`, `క్వార్టర్లు`, `ఐడియా`, `డిస్కౌంట్`, `సమోసా`, `డాక్టర్`, `బిల్లు`, `ఛార్జర్`.
   - **Warm Everyday Kinship Tags:** `-అమ్మా` (`ఇవ్వమ్మా`, `కట్టమ్మా`, `కాదమ్మా`), `-అన్నా` (`అన్నా`, `అలా కాదన్నా`, `ఇవ్వన్నా`), `స్వామీజీ`, `గురూ`, `మామా`, `పట్లూ`, `మా ఆయన` ("my husband").
   - **Signature Telugu Comedy Connectors & Inflections:**
     - Escalation trigger: **`అలా కాదన్నా...`** ("Not like that, brother...")
     - Emphatic frustration: **`... అని చెప్పాను కదా!`** ("I already told you, didn't I?!")
     - Cheeky deadpan setup: **`ఎలాగో ... కదా`** ("Since you've already done X anyway...")
     - Savage mic-drop flip: **`అది [X] కాదమ్మా... [Y] కదా!`** ("It's not [X] amma... it's because of [Y]!")
     - Questioning echo suffix: **`-ఆ?!`** (`ఆయిల్ ప్యాకెట్టా?`, `ఫ్రీడమ్ ఆయిల్ ప్యాకెట్టా?!`)
     - Realization / shock pops: **`ఓహో!`**, **`ఆ... అదే అమ్మా!`**, **`అరెరే!`**, **`అయ్యో రామా!`**, **`ఆ?!`** (sharp gasp)
   - **Anti-Vattu-Stutter Telugu Spelling Rule:** Avoid dense stacked double-consonant (*vattulu*) compounds like `కొరకొద్దని` that cause AI TTS syllable doubling (`"కొరకొద్దద్దని"`); split them cleanly as natural spoken words (e.g., `"కొరకొద్దు అని"`) in both `script.md` and Flow prompts.
   - **Unhurried Co-Star Prop-Handover Phrasing:** When a co-star delivers a realization + reaction while handing over a prop (e.g., `"ఓహో! ఫ్రీడమ్ ఆయిల్! భలే జోక్ వేశావ్ మోటూ!"`), write **`6–7` lean words** across **`4.0–4.4s`** with an explicit **`0.3s` breath pause** between the two phrases, and split them into **2 sequential subtitle cards** so delivery stays crisp without rushing or colliding with prop physics.
   - **Family-Safe Mass Telugu Roast Guardrail:** Keep irritation hilarious and punchy while staying 100% monetization-safe for YouTube Shorts/Reels — use clean expressive Telugu scoldings (**`"ఒరేయ్ మెంటల్ గాడా, పెట్టేయ్ ఫోన్!"`**, **`"ఒరేయ్ పిచ్చి నాయనా!"`**, **`"నీకు బుర్ర పనిచేయట్లేదా?!"`**, **`"ఛీ నీ దుంప తెగ!"`**) and **strictly avoid** explicit profanity/slurs.

7. **Visual Acting, Expression & Pacing Engineering:**
   - **Deadpan Setup Law:** Motu NEVER smirks or laughs during the setup — playing the absurd request or fake-wise advice with 100% wide-eyed innocence makes the reveal 3× funnier.
   - **Rapid Ping-Pong Rhythm:** For phone calls or arguments (Archetype B), alternate hard cuts every `1.2s–1.5s` escalating the co-star's face across 4 clear stages: **Sleepy/Calm → Annoyed Squint → Angry Eyebrow-V Shout → Bug-Eyed Jaw-Drop Shock**.
   - **Expressive Cartoon Cues:** Always script specific physical acting cues (`head-scratch`, `raised index finger lightbulb`, `wagging finger roast`, `cartoon forehead sweat-drops`, `hands-on-belly hearty laugh`).

8. **Motu Costume Versatility & Color-Coded Character Lock:**
   - **Motu's Locked Identity Anchors (NEVER drift across any costume!):** Plump round belly, shiny bald head with **fluffy black hair tufts strictly at the lower sides/back**, thick curled black handlebar mustache, expressive curved eyebrows, warm playful male voice.
   - **Approved Motu Variants (`characters/`):** `Motu_Classic.jpg` (red kurta + navy vest + yellow pajama), `Motu_Casual.jpg` (red polo + blue jeans), `Motu_Swamiji.jpg` (saffron robes + rudraksha malas + forehead vibhuti/tilak), or story-specific outfits (doctor coat, chef apron, etc.) saved permanently to `characters/`.
   - **Color Contrast Rule:** Always contrast co-stars sharply against Motu's signature **red / saffron** (e.g., Kirana Aunty/Wife in **royal purple saree + gold border**, Patlu in **mustard yellow + round glasses**, Sleepy Shop Owner in **pale blue pajamas**, Inspector Chingum in **khaki uniform**).

9. **Strict Character Separation, Voice Gender & Active-Speaker Lip-Sync Lock:**
   - Explicitly contrast facial hair, build, glasses, and outfit color for every character in the clip so Flow NEVER blends faces or swaps outfits across Ingredients.
   - Explicitly lock speaker **gender, age, and tone** on EVERY spoken line (*"STRICTLY WARM PLAYFUL MALE VOICE — NEVER FEMALE!"*, *"STRICTLY EXPRESSIVE TELUGU FEMALE VOICE — NEVER MALE!"*).
   - **Active-Speaker Closed-Mouth Lock:** Whenever Character A is speaking (or during any off-screen VO/action beat), explicitly command that **Character B keeps lips pressed CLOSED (or closed-lip smile/shock) with ZERO syllable flapping** until their exact timestamp!

10. **Max 3 Ingredients Per Clip:**
    - Every 15-second Google Flow segment attaches **at most 3 reference images** from `characters/` (e.g., `Motu_Classic.jpg`, `Kirana_Aunty_Wife.jpg`, optional key prop/Patlu), verified before every generation to ensure ONLY characters belonging to the current episode are attached.

11. **Zero Baked-In Text, Watermarks, AI Sparkles, or Gibberish Props:**
    - Every Flow prompt MUST explicitly forbid baked-in subtitles, creator handles (`@cartoon_kid_84`), AI corner sparkles, watermarks, logos, extra fingers, and garbled English/Telugu text on background shop shelves or signboards (use colorful generic packaging & shallow depth-of-field bokeh; keep shop signage clean or out of focus unless strictly locked).
    - If an Archetype C reel uses a time-skip card (`3 రోజుల తర్వాత...` / `THREE DAYS LATER`), generate it cleanly via `ffmpeg` as a custom studio graphic card — NEVER borrow copyrighted SpongeBob title cards!

12. **Clean On-Screen Branding & Word-Audited Telugu/Tenglish Subtitles:**
    - Top-left safe-zone brand pill (`✦ మోటూ పట్లూ కామెడీ`, subtle translucent dark pill with thin gold border — NEVER across the middle of the frame!).
    - Lower-third safe-zone (`75%–84%` from top) bold white `Nirmala UI` Telugu/Tenglish subtitles, **max 2 short lines**, audited 100% word-for-word against final spoken audio, with the **punchline keyword highlighted in bright gold/yellow**, and **NO subtitle card covering the final peak facial-shock / belly-laugh beat**!

---

## 4. Standardized `script.md` Template (Copy & Fill Per Episode)

Every episode's `episodes/epXX_<slug>/script.md` MUST follow this exact Markdown structure — no skipped sections, no improvised formats. *(Include only the exact number of Flow segments needed for your chosen Reel Tier: `1` for Tier 1, `2` for Tier 2, or `3–4` for Tier 3.)*

```markdown
# Episode XX — <Reel Title in English> (<తెలుగు శీర్షిక>)

## 1. Episode Metadata
- **Episode ID:** `epXX`
- **Folder Path:** `episodes/epXX_<short_slug>/`
- **User Basic Idea:** <Original 1–3 sentence joke/premise from user>
- **Reel Format Tier:** `Tier 1 (12–15s | 1 clip)` / `Tier 2 (20–29s | 2 clips)` / `Tier 3 (42–59s | 3–4 clips)`
- **Comedy Archetype:** `Type A (Deadpan Riddle & Pun)` / `Type B (Rule-of-3 Escalation & Twist)` / `Type C (Roleplay & Time-Skip Mic-Drop)`
- **Motu Costume Variant:** `Motu_Classic.jpg` / `Motu_Casual.jpg` / `Motu_Swamiji.jpg` / `<New Variant>`
- **Setting & Lighting:** <e.g., Sunlit daytime Indian kirana store / Wet nighttime village street & cozy bedroom / Sunny banyan tree ashram>
- **Clean 3D Animated Ending:** <Payoff A: Motu belly-laugh + victim jaw-drop gasp / Payoff B: Cartoon sweat-drop shock freeze + Patlu facepalm — STRICTLY ZERO live-action meme clips!>
- **Signature Telugu Slang Anchors Used:** <e.g., అలా కాదన్నా, ఎలాగో...కదా, ఇవ్వమ్మా, ఓహో!, మా ఆయన, కాదమ్మా>
- **Target Specs:** `1080×1920` (9:16) | `24 fps` (or `30 fps` uniform) | `<Target Duration>` | `-14 LUFS`
- **Total Telugu/Tenglish Word Count:** `<XX words>` (Budget: `14–22` for 1 clip | `44–58` for 2 clips | `70–115` for 3–4 clips)

---

## 2. Cast & Character Ingredients Sync
| Character Name | Role | Status in `characters/` | File Path / Action Required | Visual Color & Identity Signature |
| :--- | :--- | :--- | :--- | :--- |
| Motu | Protagonist | `EXISTING` / `NEW` | `characters/Motu_<Variant>.jpg` | Bald dome, lower side/back black hair tufts, thick curled black mustache, plump belly, `<Outfit>` |
| <Co-Star / Patlu / Aunty / Owner> | Foil / Straight-Man | `EXISTING` / `NEW` | `characters/<Name>.jpg` | `<Contrasting Color Palette & Facial Anchors>` |
| <Optional 3rd Character / Prop> | Supporting | `EXISTING` / `NEW` | `characters/<Name>.jpg` | `<Color Signature / Prop>` |

### New Character Flow Image Prompt(s) *(Include only if any character is marked `NEW`)*
- **Output Path:** `characters/<New_Character_Name>.jpg`
- **Google Flow Image Prompt (`Nano Banana 2.1`, `9:16` Portrait):**
  > High-craft 3D Pixar / modern Indian 3D cartoon feature-animation full-body solo standing character reference portrait of [Character Description — exact build, face, mustache/glasses/hair, age], wearing [Vibrant Contrasting Indian Everyday Attire], soft warm sunlit Indian neighborhood street backdrop gently blurred with shallow depth of field, expressive oversized eyes with crisp catchlights, clean 5-finger hands, centered 9:16 vertical framing. STRICTLY NO text, NO subtitles, NO watermarks, NO sparkles, NO logos, NO other characters.

---

## 3. Master Dialogue, Slang & Subtitle Sheet (Ordered Timeline)
*(For Tier 2 Archetype C time-skip reels, insert a `1.2s` custom animated `ffmpeg` card row between `seg_01` and `seg_02`.)*

| Seg | Time | Comedy Beat | Speaker & Voice Lock | Physical Acting / Camera Cue | Exact Spoken Telugu / Tenglish Line (Max 2 Lines/Card) | Punchline Gold Highlight | English Meaning | SFX & Comic Music Cue |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `01` | `00:00.0–00:03.5` | Instant Hook / Setup | `MOTU (Warm Playful Deadpan Male)` | `<e.g., MCU phone call / brisk walk-in>` | <Line 1 — natural everyday Telugu/Tenglish> | `<Keyword>` | <Meaning> | Natural street ambience / zero BGM |
| `01` | `00:03.5–00:07.5` | Escalation / Echo | `<CO-STAR (Explicit Gender/Tone)>` | `<e.g., Head-scratch / annoyed squint>` | <Line 2> | `<Keyword>` | <Meaning> | Light comic questioning flute / silence |
| `01` | `00:07.5–00:14.0` | Twist / Condition / Pun | `<SPEAKER (Explicit Gender/Tone)>` | `<e.g., Lightbulb finger / innocent twist>` | <Line 3 — finish cleanly by 14.0s!> | `<Keyword>` | <Meaning> | Crisp chime / dramatic beat drop |
| `—` | *(Optional `1.2s`)* | *Clean Time-Skip* | *(No Voice / Soft Whoosh)* | *Custom animated card (`ffmpeg`)* | *(On-card: `3 రోజుల తర్వాత...`)* | — | *(3 Days Later)* | Crisp cartoon harp/whoosh |
| `02` | `00:00.0–00:06.0` | Action Run / Act 2 Return | `<SFX ONLY or CO-STAR (Excited)>` | `<e.g., Frantic shutter sprint / beaming return>` | <Line 4 or *(Pure visual foley action)*> | `<Keyword>` | <Meaning> | Footsteps, shutter rattle / cheerful birds |
| `02` | `00:06.0–00:11.5` | Deadpan Mic-Drop Punchline | `MOTU (Innocent Cheeky Male)` | `<e.g., Polite open-palm / wagging finger>` | <Line 5> | `<Punchline Word>` | <Meaning> | Playful silence before hit |
| `02` | `00:11.5–00:14.5` | **Clean 3D Animated Payoff** | `VICTIM GASP + MOTU LAUGH` | **100% 3D Animated:** Victim jaw-drop shock + Motu belly-laugh! | *(No subtitle over peak facial comedy!)* | — | *(Gasp "Aa?!" + "Hahaha!")* | Comic sting + hearty animated belly laugh |

---

## 4. Google Flow 15-Second Segment Production Cards

### Segment 01 — `epXX_seg_01_v1.mp4` (`00:00 – 00:15` | 15s)
- **Ingredients (Max 3):** `Motu_<Variant>.jpg`, `<Co_Star>.jpg` *(optional 3rd)*
- **Generation Mode:** `Video → Ingredients → Omni 1.2 Flash → 9:16 Portrait → 720p → 15 Sec → x1` (Flow Credits ONLY)
- **Flow Prompt:**
  > STYLE & LIGHTING: High-craft 3D Pixar / modern Indian 3D cartoon animation style, [Setting — e.g., warm sunlit Indian neighborhood kirana store / moody wet nighttime Indian street & cozy bedroom / sunny village banyan tree], rich fabric and skin textures, expressive oversized eyes with crisp catchlights, shallow depth of field (`f/2.4`) softening background shelves/props, vertical 9:16 framing, 24fps cinematic motion.
  >
  > STRICT CHARACTER SEPARATION LOCK (NEVER BLEND FACES OR SWAP OUTFITS):
  > - Ingredient 1 ONLY — Motu: plump round belly, shiny bald head with fluffy black hair tufts strictly at lower sides and back, thick curled black handlebar mustache, clean 5-finger hands, wearing [Exact Motu Variant Outfit].
  > - Ingredient 2 ONLY — [Co-Star]: [Contrasting build, face, facial hair/glasses/bindi, exact contrasting outfit color] — NEVER wear Motu's mustache or clothes!
  >
  > 15-SECOND MULTI-BEAT DIRECTION (START ACTION IMMEDIATELY AT 0.0s; FINISH ALL SPEECH BY 14.0s; STRICT CLOSED-MOUTH RULE FOR LISTENERS!):
  > - [0.0-3.5s]: [Shot size, 180-degree spatial lock (Motu left, Co-Star right), Motu's deadpan delivery while Co-Star listens silently with lips CLOSED...]
  > - [3.5-8.0s]: [OTS push-in / ping-pong cut on Co-Star reacting with head-scratch or rising annoyance while Motu stays silent with closed mouth...]
  > - [8.0-14.0s]: [Snap reaction / twist beat — finish all spoken words cleanly by 14.0s, hold expressive clean reaction 14.0-15.0s!]
  >
  > AUDIO, DIALOGUE & TELUGU SLANG (NATURAL COLLOQUIAL ANDHRA/TELANGANA TELUGU + TENGLISH — STRICT VOICE GENDER LOCK):
  > - [0.3-3.5s] Motu (STRICTLY WARM PLAYFUL DEADPAN MALE VOICE — NEVER FEMALE; natural everyday Telugu slang): "<Exact Line 1>"
  > - [3.6-8.0s] [Co-Star] (STRICTLY [MALE/FEMALE] VOICE, natural Telugu colloquial cadence): "<Exact Line 2>"
  > - [8.1-13.8s] [Speaker] (explicit gender/tone, finish cleanly by 14.0s, speak cleanly ONCE): "<Exact Line 3>"
  > - SFX & BGM: Natural street/room ambience (footsteps/birds/night crickets), ZERO constant loud BGM during setup, light comic flute/chime punctuation only on comedy beats.
  >
  > NEGATIVE CONSTRAINTS: STRICTLY 100% 3D ANIMATED SCENE ONLY (NO live-action humans, NO meme cutaways, NO real-world footage), STRICTLY NO lip movement on non-speaking listeners, NEVER swap outfits or blend faces, NEVER wrong voice gender, NEVER clip the last word at 15.0s, NO stuttering or repeated Telugu words, NO baked-in text, NO subtitles, NO `@handles`, NO corner watermarks or AI sparkles, NO garbled legible text on background shelves/bottles/packets, NO extra fingers or deformed hands.

### Segment 02 — `epXX_seg_02_v1.mp4` (`00:15 – 00:30` | 15s) *(Include for Tier 2 & Tier 3)*
- **Ingredients (Max 3):** `Motu_<Variant>.jpg`, `<Co_Star>.jpg`
- **Generation Mode:** `Video → Ingredients → Omni 1.2 Flash → 9:16 Portrait → 720p → 15 Sec → x1` (Flow Credits ONLY)
- **Flow Prompt:**
  > *(Same exact structured format covering Act 2 / Physical Action Run → Motu's Innocent Deadpan Punchline finishing by 11.5s → `11.5-14.8s` 100% Clean 3D Animated Finale: Victim wide-eyed jaw-dropped gasp/sweat-drops + Motu throwing head back holding his round belly laughing heartily `"హహహహహ!"` — ZERO live-action meme clips!)*

### *(Segments 03 & 04 — Include ONLY for Tier 3 `42–59s` Multi-Twist Episodes)*

---

## 5. Pre-Flight Script Quality Gate (Verify Before Generating Clips)
- [ ] **100% Clean 3D Animated Ending:** ZERO live-action laughing people, meme cutaways, or copyrighted time-skip clips anywhere?
- [ ] **Authentic Telugu Slang & Anti-Vattu-Stutter Check:** Every line sounds like natural Andhra/Telangana street banter + everyday Tenglish (`అన్నా`, `అమ్మా`, `అలా కాదన్నా`, `ఎలాగో...కదా`, `ఓహో!`, `-ఆ?!`), dense *vattulu* compounds are split cleanly (`"కొరకొద్దు అని"`), with zero bookish Telugu and zero profanity?
- [ ] **Word Budget, Tight Window Pacing & `14.0s` Finish Buffer:** `14–22` words (1 clip) or `≤ 30` words per 15s clip, Beat windows sized tightly at `~2.0–2.5` Telugu words/sec (e.g., `2.6–3.0s` for a 6-word line/CTA like `"నచ్చితే లైక్ కొట్టి, పేజ్‌ని ఫాలో అవ్వండి!"` + `1.5–2.0s` subtitle-free wink/wave hold — NEVER `4.5s`), and all dialogue finishing cleanly by `14.0s`?
- [ ] **Zero Dead Air & `≤ 1.0s` Cross-Clip Gap:** Visual action + spoken hook fire within `00:00.5`, and multi-clip seams keep `seg_01` tail hold `≤ 0.5–0.6s` + `seg_02+` speech/action firing within `0.2–0.3s` (`≤ 1.0s` total gap)?
- [ ] **Prop Staging & Handover Continuity:** Key props are pre-staged cleanly on the foreground counter OR scripted with an explicit `1.0s` reach-back before pickup (no teleporting pop-ins), with co-star handover lines kept to `6–7` lean words across `4.0–4.4s` (`0.3s` breath pause + 2 subtitle cards)?
- [ ] **Deadpan Setup + Clear Payoff:** Motu stays straight-faced on setup, and the climax lands on a visual shock + 3D animated belly-laugh or sweat-drop freeze?
- [ ] **Character & Voice Locks:** Strict Character Separation Lock (Motu's bald dome + lower side/back hair tufts + curled mustache + exact outfit), explicit Voice Gender Lock on every line, and Active-Speaker Closed-Mouth Lock on listeners?
- [ ] **Ingredients & Clean Frame:** `≤ 3` Ingredients per clip, all cast verified in `characters/`, and strict negative constraints banning watermarks, `@handles`, AI sparkles, and garbled shelf text?
```

---

## 5. Post-Generation Review, Fix & Final Delivery Standard

After `script.md` passes the Pre-Flight Gate and all clips (`1` to `4`) are generated in Google Flow, Antigravity automatically completes the remaining steps per [GOOGLE_FLOW_INSTRUCTIONS.md](file:///C:/Users/akhil/Documents/M_P/GOOGLE_FLOW_INSTRUCTIONS.md) and [MP_EP2_PRODUCTION_BLUEPRINT.md](file:///C:/Users/akhil/Documents/M_P/MP_EP2_PRODUCTION_BLUEPRINT.md):

1. **Ordered Download:** Save clips into `episodes/epXX_<slug>/clips/` as `epXX_seg_01_v1.mp4` … `epXX_seg_0N_v1.mp4`.
2. **Watch Every Clip Multimodally (`read_file`):** Audit frame-by-frame against all 7 defect categories:
   - **100% Clean Animation Check:** Zero live-action cuts, zero `@handles`, zero AI corner sparkles, zero garbled shelf text.
   - **Character & Anatomy Alignment:** Motu's bald dome, lower side/back hair tufts, curled mustache, outfit colors, and clean 5-finger hands stay locked across every shot.
   - **Lip-Sync & Facial Acting:** Active-speaker lip-sync accuracy (`4 fps` zoomed face check on silent listener/reaction beats) + genuine deadpan/confusion/lightbulb/shock/belly-laugh expressions.
   - **Telugu Slang & Voice Quality:** Natural colloquial Andhra/Telangana pronunciation, proper `-ఆ?!` / `ఓహో!` / `కదా!` inflection, zero stutters/repeats, zero clipped final syllables at `15.0s`.
   - **Comedy Timing & Pacing:** Crisp `0.5s` open (trim any `>0.4s` silent dead air at `00:00`), tight `1.2s–2.5s` banter pacing, punchline breathing beat, and clean animated laugh/shock hold.
   - **Audio Mix & Foley:** Natural street/room ambience, minimalist comic stings (never drowning dialogue), `-14 LUFS` stereo master.
   - **Cross-Clip Seams:** Matching lighting, color temperature, character positions (`180-degree` lock), and `30ms` edge audio fades (plus clean custom `1.2s` animated Telugu/English time-skip card in `ffmpeg` for Archetype C).
3. **Fix & Re-Watch (`v1 → v2 → v3`):** Log every defect with exact timestamp in `episodes/epXX_<slug>/qa_report.md`, regenerate broken clips in Google Flow (or apply surgical `ffmpeg` trims/video-only frame splices), and re-watch every fixed version until 100% PASS.
4. **Final Master Assembly:** Stitch all passing clips (`1080×1920`, uniform `24 fps` or `30 fps`, H.264 High `8–10 Mbps`, AAC `48 kHz` Stereo, `-14 LUFS`), overlay the clean top-left brand pill (`✦ మోటూ పట్లూ కామెడీ`) and word-audited Telugu/Tenglish lower-third subtitles (punchline highlighted in gold/yellow, NO subtitle covering the final laugh/shock freeze), and save to `episodes/epXX_<slug>/final/epXX_final.mp4`.
5. **Final End-to-End Watch:** Watch `epXX_final.mp4` completely from `00:00` to the final frame via `read_file` before delivering the finished reel to the user.

---

## 6. How to Start Any New Motu Patlu Comedy Reel

Just send Antigravity your basic joke or comedy premise in plain words — for example:
- **Tier 1 Quick-Gag (`15s`):** *"Motu goes to a kirana shop and asks for an oil packet married men don't have — the shopkeeper realizes he means Freedom Oil."*
- **Tier 2 Twist Skit (`20–29s`):** *"Motu keeps calling a sleeping wine shop owner at midnight asking when the shop opens, then tricks him into sprinting over by saying he's locked inside — just to buy two quarters once he opens the shutter."*
- **Tier 2 Roleplay Time-Skip (`20–29s`):** *"Swamiji Motu gives a complaining wife a fake amulet and tells her to stay silent for 3 days; she returns praising its magic, and Motu belly-laughs saying it worked only because she stopped talking."*

Antigravity will immediately and **autonomously end-to-end**:
1. Create `episodes/epXX_<slug>/`
2. Draft the standardized `script.md` following this exact standard (natural Telugu/Tenglish slang, locked Motu/Patlu cast, **100% clean 3D animated payoff with ZERO live-action meme clips**)
3. Create any needed new character/costume in `characters/` (`Nano Banana 2.1`), generate the ordered `15s` clip(s) via Google Flow credits (`Omni 1.2 Flash`), complete frame-by-frame multimodal QA fixes, and deliver the finished clean `epXX_final.mp4` directly.
