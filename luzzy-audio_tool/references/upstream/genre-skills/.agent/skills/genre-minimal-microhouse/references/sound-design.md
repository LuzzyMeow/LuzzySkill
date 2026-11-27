# Sound Design Palette

## Microhouse / Click House

### Signature Sounds

#### Micro-Clicks (Primary Percussion)
- **Character**: Tiny, acoustic-sourced transients — pen clicks, mouth sounds, crinkles, finger taps, button presses
- **Synthesis approach**: Sample-based — record real-world micro-sounds, trim to 5–50ms
- **Frequency range**: 2–12 kHz (mostly high-mid transient information)
- **Processing**: High-pass at 1 kHz, minimal reverb, slight compression for consistency
- **Role in mix**: Replace traditional hi-hats; provide rhythmic texture and groove
- **Key principle**: Each click in a pattern should be a DIFFERENT sample — variety is essential

#### Micro-Pops (Pitched Percussion)
- **Character**: Short, pitched transients — bubble sounds, digital blips, tiny tonal clicks
- **Synthesis approach**: Very short sine/triangle oscillator with pitch envelope (1–5ms attack, 10–30ms decay)
- **Frequency range**: 500 Hz–8 kHz (pitched content provides implied harmony)
- **Processing**: Slight reverb for space, pitch randomization ±2 semitones for variety
- **Role in mix**: Provide melodic/harmonic interest through pitch relationships between pops

#### Kick Drum
- **Character**: Soft, clean, round — NOT dominant or aggressive
- **Synthesis approach**: Sine wave with pitch envelope, short decay, minimal click
- **Frequency range**: 40–100 Hz fundamental, very little above 3 kHz
- **Processing**: Minimal — gentle saturation, HPF at 30 Hz
- **Role in mix**: Pulse provider, background anchor — should not draw attention

#### Bass
- **Character**: Warm, simple, understated — a bed, not a feature
- **Synthesis approach**: Filtered saw or sine with subtle harmonics
- **Frequency range**: 50–200 Hz fundamental, harmonics to 400 Hz
- **Processing**: Sidechain to kick, low-pass filter, light saturation
- **Role in mix**: Provides warmth and low-end weight without being melodically interesting

#### Micro-Sample Fragments (Akufen-style)
- **Character**: Chopped radio/audio fragments — 1/32nd to 1/64th note lengths
- **Synthesis approach**: Real audio (radio, speech, music) chopped into micro-fragments and sequenced rhythmically
- **Frequency range**: Full spectrum (depends on source material)
- **Processing**: Gating (ultra-short), no reverb, volume leveling between fragments
- **Role in mix**: Creates the primary texture and implied melody/harmony from source audio content

#### Space / Silence
- **Character**: The gaps between elements are compositional — silence is a sound
- **Synthesis approach**: N/A — achieved through arrangement restraint
- **Frequency range**: N/A
- **Processing**: N/A
- **Role in mix**: Provides breathing room; prevents the micro-elements from becoming noise

---

## Minimal House

### Signature Sounds

#### Kick Drum (House Character)
- **Character**: Warm, round, moderate attack — house lineage, not techno
- **Synthesis approach**: 909-derived or sine-based with gentle click layer
- **Frequency range**: 45–100 Hz fundamental, click at 2–4 kHz (subtle)
- **Processing**: Gentle compression, slight saturation for warmth, HPF at 30 Hz
- **Role in mix**: Groove anchor — more present than microhouse kick, less aggressive than techno

#### Hi-Hats
- **Character**: Functional, tight, traditional — providing groove without flash
- **Synthesis approach**: Noise-based (band-passed noise burst) or sample-based
- **Frequency range**: 6–14 kHz
- **Processing**: High-pass at 5 kHz, light compression, minimal reverb
- **Role in mix**: Groove partner with kick — standard house hi-hat function

#### Bass
- **Character**: Simple, warm, repetitive — house bass DNA
- **Synthesis approach**: Filtered sawtooth or square with resonance, or simple FM bass
- **Frequency range**: 50–150 Hz fundamental, harmonics to 500 Hz
- **Processing**: Sidechain to kick, low-pass filter (cutoff modulation for movement)
- **Role in mix**: Groove-locked foundation, one or two notes only

#### Rimshot / Clap
- **Character**: Light, crisp, functional — not explosive
- **Synthesis approach**: Sample-based (808/909 rimshot) or layered noise + click
- **Frequency range**: 1–8 kHz (all midrange transient)
- **Processing**: Minimal — dry or with very short room reverb
- **Role in mix**: Backbeat marker on beats 2 and 4, understated

#### Chord Stab (Filtered)
- **Character**: Filtered, distant, rhythmic contribution more than harmonic
- **Synthesis approach**: Polyphonic synth pad (Juno-style) heavily filtered
- **Frequency range**: 300 Hz–3 kHz (low-passed aggressively)
- **Processing**: Heavy low-pass filter, subtle resonance, light reverb, sidechain to kick
- **Role in mix**: Provides occasional harmonic color without dominating — appears and disappears

#### Shaker / Percussion
- **Character**: Light, organic-feeling, subtle groove addition
- **Synthesis approach**: Sample-based (shaker, tambourine, or maracas)
- **Frequency range**: 5–12 kHz
- **Processing**: High-pass, light compression, panned slightly off-center
- **Role in mix**: Additional groove texture — only one or two extra elements maximum

---

## Glitch Minimal

### Signature Sounds

#### Buffer Glitch Texture
- **Character**: Digital artifacts from buffer overflows, granular clouds, stutters, digital noise
- **Synthesis approach**: Max/MSP or SuperCollider patches — real-time buffer manipulation, granular synthesis with randomized parameters
- **Frequency range**: Full spectrum (unpredictable, process-dependent)
- **Processing**: Often minimal post-processing — the process IS the sound
- **Role in mix**: Primary textural content — replaces traditional percussion/melody

#### Kick Drum (Clinical)
- **Character**: Precise, clean, mathematical — surgical kick
- **Synthesis approach**: Pure sine wave pitch drop, extremely precise envelope
- **Frequency range**: 40–80 Hz fundamental, almost no harmonics
- **Processing**: Minimal — possibly gentle HPF at 25 Hz
- **Role in mix**: The ONE stable, reliable element — anchor in chaos

#### Sine Tone / Sub
- **Character**: Pure, clean, possibly slowly drifting in frequency
- **Synthesis approach**: Pure sine oscillator, possibly with very slow LFO on pitch
- **Frequency range**: 40–200 Hz
- **Processing**: None or very minimal
- **Role in mix**: Low-frequency weight, pitch anchor (if any pitch exists)

#### Granular Cloud
- **Character**: Continuous texture of micro-grains — shimmering, shifting, evolving
- **Synthesis approach**: Granular synthesis (grain size 5–50ms, density variable, random position)
- **Frequency range**: 1–16 kHz (depends on source material)
- **Processing**: Reverb to smear, filtering to shape spectral content over time
- **Role in mix**: Background atmosphere or primary rhythmic texture (depending on density)

#### Digital Artifacts
- **Character**: CD skips, data corruption sounds, bit-reduction noise, aliasing
- **Synthesis approach**: Bit-crushing, sample-rate reduction, intentional aliasing, data-bending
- **Frequency range**: Variable — aliasing creates unpredictable frequency content
- **Processing**: May be filtered to control harshness
- **Role in mix**: Textural events — punctuation or continuous bed

#### Noise Bands
- **Character**: Filtered noise at specific frequency ranges — colored static
- **Synthesis approach**: White/pink noise through resonant band-pass filters
- **Frequency range**: Targeted (e.g., narrow band at 4 kHz, or slowly sweeping)
- **Processing**: Band-pass filter with resonance, possibly modulated
- **Role in mix**: Percussive substitute or atmospheric texture

---

## Rominimal

### Signature Sounds

#### Kick Drum (Deep, Warm)
- **Character**: Deep, warm, rounded — organic, not machine-like
- **Synthesis approach**: Sine-based with natural-sounding decay, subtle body harmonics
- **Frequency range**: 40–90 Hz fundamental, warm body at 100–200 Hz
- **Processing**: Very gentle saturation, minimal EQ, no aggressive transient shaping
- **Role in mix**: The heartbeat — unwavering, deep, hypnotic

#### Hi-Hat (Minimal)
- **Character**: Light, subtle, organic-sounding — never harsh or prominent
- **Synthesis approach**: Noise-based with short decay, or sample-based (real cymbal micro-hits)
- **Frequency range**: 6–12 kHz (restrained — not bright/airy)
- **Processing**: Gentle high-pass, barely any reverb, volume kept LOW
- **Role in mix**: Groove texture — almost subliminal, felt more than heard

#### Percussion (Organic, Subtle)
- **Character**: Light shakers, gentle rim clicks, soft brush-like textures
- **Synthesis approach**: Sample-based — real percussion recordings trimmed and processed
- **Frequency range**: 2–10 kHz (midrange presence without brightness)
- **Processing**: Gentle compression, room reverb (short, natural), subtle filtering
- **Role in mix**: Groove augmentation — enters and exits barely noticed

#### Bass (Deep, Hypnotic)
- **Character**: Deep, warm, simple — one note that becomes hypnotic through repetition
- **Synthesis approach**: Sine + subtle harmonics, or sampled electric bass (filtered)
- **Frequency range**: 40–120 Hz fundamental, warmth at 150–250 Hz
- **Processing**: Sidechain to kick, gentle saturation, low-pass at 300 Hz
- **Role in mix**: Hypnotic anchor — its simplicity enables the trance state

#### Spoken Word Fragments
- **Character**: Romanian or English phrases, emerging from and disappearing into reverb
- **Synthesis approach**: Recorded speech samples — phrases, single words, fragments
- **Frequency range**: 200 Hz–6 kHz (natural speech range)
- **Processing**: Long reverb (pre-delay for emergence effect), delay, gentle filtering
- **Role in mix**: The "event" — provides focus/interest without being melodic. Appears and fades.

#### Atmosphere (Negative Space)
- **Character**: The space between sounds — silence as compositional tool
- **Synthesis approach**: N/A — achieved through restraint and sparse arrangement
- **Frequency range**: N/A
- **Processing**: N/A
- **Role in mix**: Creates depth and hypnotic quality — the emptiness IS the sound

---

## Schaffel

### Signature Sounds

#### Kick Drum (Bouncy)
- **Character**: Bouncy, mid-weight, slightly longer than minimal techno — feels physical
- **Synthesis approach**: Sine-based with longer pitch envelope, subtle harmonics for body
- **Frequency range**: 45–100 Hz fundamental, body at 100–200 Hz
- **Processing**: Gentle compression, light saturation, careful EQ for punch without harshness
- **Role in mix**: Provides the physical BOUNCE — more body than typical minimal kick

#### Hi-Hat (Triplet/Swung)
- **Character**: Shuffled, swinging, bouncy — triplet feel embedded
- **Synthesis approach**: Noise-based with short decay, or sample-based (crisp closed hat)
- **Frequency range**: 6–14 kHz
- **Processing**: High-pass at 5 kHz, consistent velocity with subtle accents on triplet beats
- **Role in mix**: Carries the shuffle feel — removes this and the genre collapses

#### Percussion (Funky)
- **Character**: Shuffled rimshots, swung shakers — everything bounces
- **Synthesis approach**: Sample-based percussion sequenced on triplet grid
- **Frequency range**: 2–12 kHz
- **Processing**: Light processing, panned for width, follows shuffle grid exactly
- **Role in mix**: Groove augmentation — adds funk and physicality to the shuffle

#### Bass (Shuffled, Groovy)
- **Character**: Bouncy, follows the triplet grid, groovy and funky
- **Synthesis approach**: Simple synth bass (saw or square filtered) with envelope following shuffle rhythm
- **Frequency range**: 50–200 Hz fundamental, harmonics to 500 Hz
- **Processing**: Sidechain to kick, light saturation, rhythmic filter modulation
- **Role in mix**: Groove partner with kick — together they create the bounce

#### Warm Pad (Kompakt Aesthetic)
- **Character**: Warm, enveloping, sustained — the emotional core of schaffel
- **Synthesis approach**: Analog-style polysynth (Juno, Prophet-style) — warm saw/pulse pads
- **Frequency range**: 200 Hz–5 kHz (wide, warm midrange)
- **Processing**: Chorus, medium-long reverb, gentle low-pass filter, subtle LFO modulation
- **Role in mix**: Emotional bed — provides warmth, harmony, and the characteristic Kompakt glow

#### Shuffled Vocal Snippets
- **Character**: Short vocal fragments following the triplet grid
- **Synthesis approach**: Sampled vocal chops, quantized to shuffle grid
- **Frequency range**: 300 Hz–6 kHz (natural voice)
- **Processing**: Reverb, delay (triplet-timed), gentle pitch processing
- **Role in mix**: Occasional textural/melodic interest — appears in peak sections
