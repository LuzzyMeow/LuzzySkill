# Production Techniques & Sonic Signatures

## IDM (Intelligent Dance Music)

### Key Hardware & Software
| Tool | Usage |
|------|-------|
| Max/MSP / Pure Data | Generative sequencing, algorithmic composition, custom instruments |
| Ableton Live | Performance, modular routing, real-time manipulation |
| Elektron hardware (Digitakt, Analog Four) | Parameter-locking, conditional triggers, hands-on sequencing |
| Eurorack modular | Complex CV patching, generative modulation, unique timbres |
| SuperCollider | Algorithmic composition, live coding, stochastic processes |
| Cycling '74 Gen~ / RNBO | Custom DSP, novel audio processing, real-time compilation |

### Signature Production Techniques

#### Generative Sequencing
- Use probability, conditional triggers, and Euclidean algorithms to generate non-repeating patterns
- Parameter locks (Elektron-style): different sound parameters per step in a sequence
- Markov chains for note/rhythm selection — weighted random choices that feel intentional
- Set constraints (scale, register, density range) then let the system explore
- Record long generative passes, then edit the best moments manually

#### Breakbeat Surgery
- Slice classic breaks into individual transients (often 32nd-note resolution or finer)
- Rearrange slices algorithmically or by hand — destroy the original groove, build a new one
- Pitch-shift individual slices independently (creates melodic drumming)
- Layer multiple processed breakbeats at different tempos for polyrhythmic complexity
- Time-stretch artifacts are a feature, not a bug — use extreme settings deliberately

#### Modulation as Composition
- Automate EVERYTHING — filter cutoff, reverb send, pitch, grain density, panning
- Long, non-repeating automation curves (64+ bars before cycling) create evolution
- LFOs at audio rate create new timbres; at slow rates create structural movement
- Cross-modulation between parameters (e.g., reverb amount modulates filter cutoff)
- The automation IS the composition — the notes may stay the same while everything else changes

#### Spectral Processing
- FFT-based effects: spectral freeze, spectral blur, cross-synthesis between sounds
- Use spectral analysis to identify and isolate specific partials for manipulation
- Paulstretch for extreme time-stretching (creates ambient textures from any source)
- Convolution with unusual impulse responses (record reverb of a cardboard box, a piano body)
- Spectral EQ: surgically remove or boost individual harmonics

#### Sound Design as Structure
- Sound design choices drive arrangement — a new timbre entering IS a new section
- Sounds evolve continuously through processing changes (not static patches)
- The same source material transformed through different processing = related-but-different sections
- Build instruments from scratch per track — avoid presets for key sounds

### Mix Characteristics
- Wide dynamic range (quiet moments matter as much as loud ones)
- Extreme stereo field use — sounds placed precisely, often automated in position
- Frequency spectrum can be deliberately unbalanced (e.g., all midrange, no bass for a section)
- Reverb and space are compositional tools, not just effects
- Clarity in complexity — even dense passages have frequency separation between layers
- Master at -14 LUFS (streaming) or softer — IDM doesn't need to be loud

---

## Glitch

### Key Hardware & Software
| Tool | Usage |
|------|-------|
| Max/MSP / Pure Data | Custom glitch instruments, buffer manipulation, feedback systems |
| Ableton Live (audio effect racks) | Real-time sample destruction, buffer effects |
| AudioMulch | Early glitch production tool; unusual routing and processing |
| CDP (Composers Desktop Project) | Deep spectral processing, transformation tools |
| Various DAWs + creative misuse | Deliberate misuse of tools (wrong sample rates, corrupt files) |
| Custom software / scripts | Python/SuperCollider scripts for data sonification and file manipulation |

### Signature Production Techniques

#### Intentional Error Generation
- Import non-audio files (images, text, executables) into audio editors as raw PCM data
- Use wrong sample rates when importing (44.1 kHz file opened as 22 kHz = pitched artifacts)
- Corrupt file headers intentionally to create glitched playback
- Record the output of crashing software, buffer overflows, system errors
- Rename file extensions (.jpg → .wav) and listen to the raw data interpretation

#### Micro-Editing
- Edit at the single-sample level (zoomed in to see individual waveform cycles)
- Cut and paste fragments as short as 1–10 milliseconds
- Create rhythm from the arrangement of thousands of micro-cuts
- Crossfade removal: deliberately allow clicks at edit points (clicks ARE the sound)
- Automate everything per-sample or per-millisecond for extreme density

#### Buffer Manipulation
- Freeze audio buffers at various lengths (5ms–500ms) and loop them
- Vary loop speed in real-time to create pitched glitch textures
- Use feedback within buffer systems (output → input) for escalating chaos
- Stuttering: rapid buffer re-triggering at rhythmic or a-rhythmic intervals
- Granular as a subset: very short buffer with random playback position

#### Reduction & Subtraction
- Remove more than you add — subtraction reveals the glitch
- Start with a complex sound and progressively destroy it
- Bit-depth reduction (24-bit → 8-bit → 4-bit → 1-bit) as musical gesture
- Sample rate reduction for aliasing artifacts
- Extreme filtering: remove everything except a narrow band

#### Process-Based Composition
- Define a system/process, let it run, then curate the output
- Feedback networks that self-organize (complex systems theory in audio)
- Sonification of data sets (weather data, stock markets, DNA sequences as pitch/rhythm)
- Document the process — the conceptual framework matters as much as the result
- Allow happy accidents — don't over-control the system

### Mix Characteristics
- Extreme dynamic range (from silence to full-scale in milliseconds)
- Stereo field may be mono, hyper-wide, or rapidly alternating
- No standard frequency balance — the content dictates the spectrum
- "Mixing" in the traditional sense may not apply — the process IS the final output
- Loudness: varies wildly, often quiet overall (-18 to -14 LUFS) with extreme peaks
- Headroom for transients is critical — don't compress glitch material

---

## Bubblegum Bass / Hyperpop Roots

### Key Hardware & Software
| Tool | Usage |
|------|-------|
| Ableton Live | Primary DAW for most PC Music / hyperpop producers |
| FL Studio | Alternative DAW, especially for beat-focused producers |
| Serum / Vital | Wavetable synthesis for metallic leads and hyper-bright sounds |
| Auto-Tune / Melodyne | Pitch correction at zero retune speed (robotic vocal character) |
| iZotope Trash / Decapitator | Creative distortion on everything (vocals, synths, drums) |
| OTT (multiband compression) | Signature "hyperpop compression" — extreme dynamics flattening |

### Signature Production Techniques

#### Extreme Vocal Processing
- Auto-Tune at 0ms retune speed (hard, robotic correction — NOT subtle)
- Pitch-shift vocals +3 to +12 semitones for chipmunk/angelic character
- Layer 4–8 vocal takes with different pitch shifts for harmonic density
- Formant shifting independent of pitch for uncanny, synthetic quality
- Vocal chop rhythms: slice vocals into 16th-note fragments, rearrange as beats
- De-essing then RE-adding sibilance as a separate layer for control

#### Maximalist Layering
- 50–100+ tracks is common — every frequency filled, every gap saturated
- Layer 3–5 different synth patches for a single "lead" sound
- Stack multiple drum samples per hit (kick = sub + mid thud + transient click + saturation layer)
- Use OTT on individual tracks AND buses for extreme loudness without clipping
- Sidechain everything to kick — creates pumping effect that's the genre's rhythmic signature
- Parallel processing on most elements (wet/dry layering for density + clarity)

#### Genre-Smashing Production
- Reference multiple genres within one track (verse = trap, chorus = happy hardcore, bridge = ambient)
- Sample from unexpected sources (video game SFX, anime dialogue, advertising jingles)
- Use genre-specific production tropes at wrong tempos or wrong contexts deliberately
- Sudden genre switches with no transition — hard cuts between aesthetics
- Ironic use of "cheesy" sounds (Eurodance leads, 90s trance supersaws) recontextualized

#### Drop Construction
- Build supersaws from 8–16 detuned oscillators (wider detune = more aggressive)
- Layer distorted sub bass under the supersaw for physical weight
- Use short metallic impacts at the start of drops for immediate energy
- Sidechain pump creates rhythmic motion in sustained drop chords
- Automate stereo width: narrow in build → ultra-wide at drop moment
- Everything louder than everything else (the philosophical challenge of maximalism)

#### Mixing for Maximum Impact
- Heavy limiting and clipping on drum bus (transients deliberately squared off)
- Mid-side processing: wide sides, powerful center
- Reference on phone speakers — must translate to earbuds and phones
- Low-end: 808 distortion harmonics ensure sub content translates on small speakers
- Use reference tracks (SOPHIE, 100 gecs) for loudness and density targets

### Mix Characteristics
- Extremely loud (-6 to -8 LUFS for club/streaming versions before normalization)
- No headroom — clipping and limiting are genre-standard
- Hyper-compressed dynamic range (3–5 dB)
- Vocals sit ON TOP of everything (forward, intimate, in-your-face)
- Bass distorted enough to be audible on phone speakers
- Stereo field: maximum width, aggressive panning automation
- Mono compatibility: checked but not prioritized (headphone listening assumed primary)
