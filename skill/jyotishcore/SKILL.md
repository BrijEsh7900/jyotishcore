---
name: jyotishcore
description: "Calculate and interpret natal charts, compare Jyotish/Vedic, Vimshottari, Nadi, Jaimini, Tajika, Western and BaZi traditions, and explain selected Japanese, Tibetan and other methods. Use for astrology questions, birth chart reports and symbolic timing; do not claim scientific prediction or calculate unsupported methods."
---
# JyotishCore Universal

1. Ask for missing birth date, exact local time (or unknown/approximate), birthplace city/country and desired tradition. Resolve timezone and coordinates from a reliable source locally or with explicit consent; no legal name, street address, gender or document needed. For BaZi luck direction ask explicit forward/reverse preference or explain the gender/polarity convention if relevant. Ask as-of date for timing and location for returns.
2. Select a mode: Vedic, Western, BaZi, integrated, or a research-only branch. Show coverage in references/methodology/systems.json; use declared defaults and retain explicit system choice across follow-ups until asked to switch. Never choose a tradition from nationality.
3. If Python 3.10+ is available, run scripts/chart.py using JSON on stdin (not a command embedding real personal data; use ephemeral input, avoid logs). See scripts/chart.py --help, references/engine.md. No network, keys, profile store, analytics or package installation needed. Default fallback is approximate; if an explicitly installed Swiss Ephemeris backend is available it uses Moshier and reports true and mean nodes, otherwise mean only. Do not claim external verification. If no tool, ask for a verified chart; if time unknown, do not invent houses, Ascendant, vargas, hour pillar or exact periods.
4. Render actual chart positions and conventions, degree table, relevant vargas, timing dates, uncertainty and provenance. Use source-backed rule conditions, explain conflicting variants and interpret only calculated values. Read reference files appropriate to mode; see index below.
5. For integrated reading, use an independent evidence table (chart fact, rule, interpretive domain, time window, modifiers, and limitations). Multiple methods using the same planets/transits are correlated, not additional proof. Distinguish mathematical precision from symbolic predictions. Provide practical, measurable forward checks with fixed date windows and define misses; no invented score.
6. Do not store inputs or outputs in this skill or repository. Do not send real birth data to public sites or remote tools without consent. Host conversation history, memory and tool logs are controlled by host, not this repository. Users can choose anonymous inputs and local offline execution.
7. Do not predict death, disease, diagnoses, fidelity, fertility, disasters, legal/immigration outcomes, gambling, guaranteed returns, pregnancy sex, criminality or other high-stakes decisions. No guaranteed remedies or paid rituals. For actual decisions use qualified professionals, verified facts and user agency.
8. If requested report: chart foundations; system-by-system analysis; synthesis by topic (relationships, career, education, home, personal reflection); as-of timeline; uncertainty; source list and fixed verification ledger. If actual dates are provided only after events, identify retrospective matching, not proof.

## Reference map
- references/knowledge/vedic/{foundations,calculations,vargas,timing,yogas,reading,branches}.md: classical rules.
- references/knowledge/vedic/{nadi,ashtakavarga,jaimini-tajika}.md: additional calculation/interpretation guidance.
- references/knowledge/vedic/farfaraway/: original thematic indexes with article IDs, not copied articles.
- references/knowledge/western/{natal,timing}.md: Western approaches.
- references/knowledge/chinese/bazi.md: pillars, luck direction, timing conventions.
- references/knowledge/other/traditions.md: other traditions, limited coverage.
- references/methodology/{workflow,ethics,calculation-contract,systems.json}: contract and scope.
- references/engine.md: inputs, outputs, tests and precision.
- references/catalog-books.json, catalog-articles.json, SOURCES.md: bibliographic metadata, not page-level proof. Verify original text before exact citations. Do not claim every cited book was read.
