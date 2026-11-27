# Electronic Music Genre Skills

A comprehensive collection of AI agent skills for electronic music production guidance. Each skill encodes deep genre knowledge — arrangement structures, energy curves, sound design palettes, mixing benchmarks, and more — so an AI assistant can provide informed, genre-accurate feedback when composing, arranging, or analyzing electronic music.

## What This Is

This project is a set of **agent skills** (designed for the `.agent/skills/` convention) that give an AI detailed knowledge of 28 electronic music genres and their subgenres. Each skill acts as a structured reference that an agent can draw on to:

- Validate arrangements against genre conventions
- Suggest tempo ranges, section lengths, and energy curves
- Identify common production pitfalls for a given genre
- Guide sound design, mixing, and mastering decisions
- Recommend transition techniques and DJ-compatible structures

## Genres Covered

| Skill | Subgenres |
|---|---|
| African & Latin Electronic | Amapiano, Afro Tech, Baile Funk |
| Ambient & Downtempo | Ambient, Downtempo, Chillout |
| Dancehall & Afrobeats | Dancehall, Afrobeats |
| Deconstructed Club | Deconstructed Club, Experimental Club |
| Disco & Nu-Disco | Disco, Nu-Disco |
| Drum & Bass | Liquid, Neurofunk, Jump Up, Jungle, Halftime |
| Dubstep & Bass | Dubstep, Riddim, Tearout, Melodic Dubstep |
| Electro & Breakbeat | Electro, Breakbeat, Big Beat |
| Electroclash & Electrotech | Electroclash, Electrotech |
| Footwork & Juke | Footwork, Juke |
| Hard Dance & Happy Hardcore | Hard Dance, Hardstyle, Happy Hardcore |
| Hardcore & Bouncy | Hardcore, Bouncy Techno |
| Hardwave & Trance Revival | Hardwave, Trance Revival |
| Hip-Hop & Trap | Hip-Hop, Trap, Phonk |
| House | Deep House, Tech House, Progressive House, Afro House, Jackin' House, and more |
| IDM & Experimental | IDM, Experimental Electronic, Glitch |
| Industrial & EBM | Industrial, EBM, Dark Electro |
| Jersey & Baltimore Club | Jersey Club, Baltimore Club |
| Lo-Fi & Chillhop | Lo-Fi Hip-Hop, Chillhop |
| Melodic Techno & Progressive | Melodic Techno, Progressive Techno |
| Minimal & Microhouse | Minimal, Microhouse |
| Pop Electronic | Electropop, Synth-Pop, Future Pop |
| Psybass & Tribal Bass | Psybass, Tribal Bass, Psychedelic Bass |
| Reggaeton & Latin Club | Reggaeton, Dembow, Latin Club |
| Synthwave & Darkwave | Synthwave, Darkwave, Retrowave |
| Techno | Peak Time, Hard, Industrial, Minimal, Acid, Dub, Detroit, Hypnotic, Raw, and more |
| Trance | Uplifting, Tech Trance, Psytrance, Progressive Trance, Goa |
| UK Garage & Grime | UK Garage, 2-Step, Grime, Bassline |

## Skill Structure

Each genre skill follows the same format:

```
.agent/skills/genre-<name>/
├── SKILL.md                    # Main skill file
└── references/
    ├── artists-and-history.md  # Key artists, labels, and genre origins
    ├── dj-and-mixing-context.md # Genre compatibility and transition techniques
    ├── mixing-and-mastering.md # Frequency profiles, LUFS targets, EQ moves
    ├── music-theory.md         # Scales, chords, progressions, harmonic rhythm
    ├── production-techniques.md # DAW workflows, gear, signature approaches
    ├── rhythm-and-groove.md    # Drum patterns, swing, polyrhythmic relationships
    └── sound-design.md         # Synthesis, sample characteristics, processing chains
```

### SKILL.md Contents

The main skill file for each genre includes:

- **Subgenres covered** with tempo ranges and brief descriptions
- **Arrangement structures** — multiple named templates per subgenre with bar-by-bar breakdowns
- **Energy curves** — section-by-section energy ratings and narrative feel
- **Transition conventions** — preferred and avoided transition types
- **Key musical elements** — signature sounds, instruments, and influences
- **Arrangement rules** — structured rulesets for validation
- **Common issues to detect** — genre-specific pitfalls

### Reference Files

Each reference file provides deep-dive material on a specific production dimension, covering every subgenre within the skill. These include practical details like specific plugin recommendations, frequency targets, drum pattern notation, and historical context.

## Usage

These skills are designed for AI agents that support the `.agent/skills/` directory convention. Place the `.agent` folder in your project root (or workspace root) and the agent will have access to genre-specific knowledge when activated.

## Example Use Cases

These skills give an AI coding agent the domain knowledge it needs to build music production tools with genre-accurate logic. Here are some things you might build with this context available:

### Arrangement Validator

> "Build me a tool that analyzes a MIDI arrangement and flags structural issues based on genre conventions."

The agent can use the arrangement rules, section lengths, and energy curves from the skills to generate validation logic — checking that a deep house intro is 32 bars (not 8), that a DnB track doesn't have a 64-bar breakdown, or that a Baile Funk track isn't dragging on past 4 minutes.

### Intelligent Template Generator

> "Create a function that generates an arrangement template given a genre and subgenre."

With the structured arrangement data (section names, bar ranges, energy ratings, transition types), the agent can build template generators that output genre-correct scaffolding — complete with randomized variation within valid ranges.

### Mix Analysis Tool

> "Write an audio analysis module that compares a track's frequency spectrum against genre-appropriate targets."

The mixing-and-mastering references provide specific LUFS targets, frequency profiles, and stereo width norms per genre. The agent can use these as the baseline data for a comparison tool that flags when a mix deviates from genre expectations.

### Sound Design Preset Generator

> "Build a synth preset generator that outputs genre-appropriate parameters for a given sound role."

The sound design references include synthesis approaches, frequency ranges, envelope characteristics, and processing chains for every signature sound in each genre. The agent can translate these into preset data structures or actual synthesizer parameter values.

### DJ Set Planner

> "Create an app that suggests tracklist order and transition points based on genre compatibility."

The DJ-and-mixing-context references map genre compatibility, safe tempo ranges for crossover, shared elements between genres, and transition techniques. This gives the agent enough data to build a recommendation engine for set planning.

### Energy Curve Visualizer

> "Build a component that displays the expected energy arc of a track given its genre and arrangement."

Each skill defines energy ranges per section (e.g., intro: 3–4, peak: 7–8) and describes the overall energy character (warm/gradual, hypnotic/slow-build, high/immediate). The agent can map these directly to visualization logic.

### Rhythm Pattern Library

> "Generate a library of MIDI drum patterns that are authentic to each genre."

The rhythm-and-groove references contain pattern notation, swing amounts, ghost note placement, and polyrhythmic relationships. The agent can use this to generate MIDI data or step-sequencer patterns that actually feel right for the genre rather than being generic.

### Genre Classification Engine

> "Write a classifier that identifies the likely genre of a track based on its musical features."

The skills define clear boundaries — tempo ranges, key musical elements, structural conventions, and energy profiles — that serve as feature definitions for a rule-based or ML-assisted classifier.

## Version

All skills are at version 1.0.

## License

This is a knowledge base for personal and educational use.
