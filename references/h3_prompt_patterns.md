# MiniMax H3 Reference-to-Video (ref2v) Prompt Specification

## 1. Input Reference Tagging
MiniMax H3 connects inputs sequentially. You must reference inputs by their explicit tags in the prompt:
- Images: `<Picture 1>`, `<Picture 2>`, `<Picture 3>` ...
- Videos: `<Video 1>`, `<Video 2>` ...
- Audios: `<Audio 1>`, `<Audio 2>` ...

### Standard Binding Pattern:
`"Anime MV style. Use <Picture 1> as reference character, and <Audio 1> as reference soundtrack."`

## 2. Four-Part Shot Architecture
H3 processes chronological video cues best when partitioned by Cuts and Transitions:
1. **Style Header & Asset Binding**: Define art medium, lighting, color palette, and input reference binding.
2. **CUT 1 (Intro / Establishing)**: Initial framing, eye contact, ambient atmosphere, floating UI/HUD layers.
3. **TRANSITION**: Dynamic camera acceleration, whip pan, light leak, chromatic glitch smear, or geometric cut.
4. **CUT 2 (Drop / Climax & Freeze)**: Heavy action beat, explosive motion graphics, kinetic typography burst, low-angle hero freeze frame.

## 3. Rhythm Phasing (Audio-Visual Sync)
When paired with `<Audio 1>`:
- **Phase A (0s - 3s Intro)**: Subtle motion, slow camera pull/push, breathing, eye opening, floating particles.
- **Phase B (3s - 6s Riser)**: Increasing camera motion speed, body sway, hair fluttering, split-screen emergence.
- **Phase C (Drop Peak ~6s)**: Extreme energy burst, whip pan, camera snap, shattering shapes, speed lines.
- **Phase D (7s - 10s Hook/Outro)**: High-energy dance/pose, kinetic typography lock, poster composition freeze.
