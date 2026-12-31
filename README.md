# JyotishCore Universal

**An offline, provider-neutral astrology knowledge toolkit and calculation engine.** Ask an AI to generate a source-aware natal chart reading or compare traditional systems. The project includes a portable Agent Skill, a single-file AI handbook, a Python CLI, source catalogs, and tests. It is not a trained AI model, oracle, paid service, or customer-data system.

## 1. Any chat AI — one instruction

Download **AI-HANDBOOK.md** from this repository and attach it as a knowledge file to any assistant that supports documents (or paste the text into its context). Then send:

> Use JyotishCore Universal from the attached handbook. Ask only for missing birth inputs and my preferred system; calculate with verified tools or ask me for a chart, then produce the report with uncertainty and source notes.

This works as a **portable instruction/reference** wherever file context is supported, not a universal native installation. Models without Python execution or reliable ephemeris tools must ask for user-supplied chart values. A link alone is not guaranteed to be accessible. In a persistent project/Gem/assistant space, add it once and use that space; ordinary chats may require reattachment.

- ChatGPT: project/file upload; native Skills upload only where available and enabled.
- Claude: project knowledge or (eligible plans with code execution) custom Skill upload.
- Gemini: new Gem instructions + knowledge attachment; Gemini CLI has local Agent Skills.
- Any other chat or local model: provide the handbook and computed JSON or trusted chart. No provider API keys.

See official [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), [Claude Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview), [Gemini Gems](https://support.google.com/gemini/answer/15146780), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/), and [Codex skill locations](https://learn.chatgpt.com/docs/build-skills).

## 2. Local coding agents — two lines

Clone or unzip this repository into the project where you want to install the skill. After cloning, run from the **parent project**:

```sh
git clone <your-GitHub-repository-URL> jyotishcore-universal
python3 jyotishcore-universal/install.py --target all
```

Replace the placeholder with this repository's actual GitHub clone URL. `--target codex`, `claude`, or `gemini` installs only one. `--scope user` explicitly installs in your user directory instead; default is project-scoped. The installer copies the same skill to the documented discovery paths (.agents/skills, .claude/skills, .gemini/skills), never overwrites existing directories, and has `--dry-run`. The `all` option uses .agents (shared by Codex and Gemini CLI) plus .claude to avoid duplicate discovery; the Gemini-only target uses .gemini. Requires Python 3.10+. Reopen/reload agent discovery as appropriate; say “Use JyotishCore for my integrated chart.” No remote script piping, background tasks, hidden account setup, or credentials.

For chat assistants that support uploaded Agent Skills, run `python3 build.py` and upload the generated **jyotishcore-skill.zip** through the supported skill interface. If native skills are unavailable, use the handbook.

## 3. Local deterministic chart calculations

```sh
python3 skill/jyotishcore/scripts/chart.py --help
python3 skill/jyotishcore/scripts/chart.py --backend auto < input.private.json
```

Enter birth date, time, IANA timezone, coordinates, optional as-of UTC timestamp and system in a private input file **outside the repo** (see [engine contract](skill/jyotishcore/references/engine.md)). Pipe input; stdout is JSON. The software does not store or transmit data. A host's logs or history are outside our control. Unknown or ambiguous time is explicitly handled. IANA timezone database is required (normally OS supplied; Windows may need `tzdata`). No dependencies required on systems with timezone data. Optional PySwissEph/Moshier can improve astronomical accuracy; consult its separate AGPL/commercial license. **The default fallback is approximate, mean nodes only, no Pluto/Chiron**, bounded 1900–2050; not sufficient for precision-sensitive predictions. The code explicitly labels backend and conventions. No silent switch from failed Swiss calculations.

## Coverage

| Tradition | Supported computations and limits |
|---|---|
| Parashari Jyotish | D1 whole-sign, 16 vargas, nakshatras, tithi/yoga/karana, graha aspects, 120-year Vimshottari (MD/AD/current PD), yoga candidate flags, unreduced Ashtakavarga 337 |
| Jaimini, Nadi, Tajika | Seven karakas, sign aspects, Karakamsha, unmodified Upapada; Nadi element/direction grouping, same-sign degree/dispositor context; sidereal annual return and Muntha. Advanced branches remain research-only |
| Western traditional/modern | Tropical natal geometry, major aspects, sect/lots, profections, secondary progression, seven-planet firdaria subset, returns, transits |
| BaZi | Four pillars (solar terms, local civil clock), Ten Gods, optional solar-term decade luck; no guessed useful-element rankings |
| Other systems | Annual Japanese Nine Star Ki, Burmese weekday, date numerology; Tibetan, Zi Wei, KP, Prashna, Muhurta, Lal Kitab and other branches documented for research, not full computation |
| Timing | As-of transit positions, explicit transit aspect root scan bounded to 366 days, conditional return location |

## Evidence and privacy

This is a traditional educational framework, not scientifically established prediction. Astrological symbolism is not a reliable basis for immigration/legal, medical, financial, safety, career or relationship decisions. No invented accuracy, exact wedding or job guarantee. Computations ≠ predictive validity. Source metadata is not a claim of full reading or permission to redistribute sources. No user data, private source files, example personal profiles, account details, reports or chat transcripts. Tests use only fictional fixtures.

## Structure

- `skill/jyotishcore/SKILL.md`: portable Agent Skill and guidance.
- `skill/jyotishcore/scripts/`: offline calculation engine, approximate astronomy primitives.
- `skill/jyotishcore/references/`: traditional rules, methodology, source metadata and licenses.
- `AI-HANDBOOK.md`: generated single-file knowledge pack for non-coding assistants.
- `install.py`, `build.py`, `tests/`: local install, release packaging and reproducible tests.
- `.github/workflows/ci.yml`: runs unit tests and handbook reproducibility checks on pushes/PRs.

```sh
python3 -m unittest discover -s tests -v
python3 build.py --check
```

The tests cover math invariants, date ambiguity, privacy contract, chart mapping, synthetic fixture, time uncertainty, transit scan and install conflict handling. The optional Swiss backend and actual host assistant behavior require additional testing on installed platforms. No test validates supernatural or event-prediction accuracy.

License: MIT for original code/notes, MIT attribution for adapted astronomy primitives, third-party rights remain with respective owners. No external content or books distributed.
