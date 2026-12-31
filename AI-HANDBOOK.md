# JyotishCore Universal — portable AI handbook

Version 1.0.0. This text contains the workflow and educational references; it is not an executable engine. If code execution and precise calculation tools are unavailable, request verified chart values. Do not fabricate positions, sources or future certainty. Do not access external services with personal details without explicit consent. The system is not scientifically established to predict events.


## Consultation workflow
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


---

## Reference: knowledge/chinese/bazi.md

# Chinese Four Pillars — starter
Source pointer R06 BaZi reference; classical primary corpus still required. BaZi year/month/day/hour each has a Heavenly Stem and Earthly Branch. Ten stems and 12 branches form 60 parity-matched combinations. Correct solar terms, Li Chun year-start choice, Zi-hour day boundary, local/solar time and calendar conversion must be computed explicitly. Do not derive chart only from zodiac animal.

Stems: Jia/Yi Wood yang/yin; Bing/Ding Fire; Wu/Ji Earth; Geng/Xin Metal; Ren/Gui Water. Branches Zi Rat, Chou Ox, Yin Tiger, Mao Rabbit, Chen Dragon, Si Snake, Wu Horse, Wei Goat, Shen Monkey, You Rooster, Xu Dog, Hai Pig. Common double-hour Zi 23–00:59, successive branches two hours each, subject to time/boundary choice. Hour stem depends on day stem; use validated method.

Generating cycle Wood→Fire→Earth→Metal→Water→Wood; controlling Wood→Earth→Water→Fire→Metal→Wood. Day stem = Day Master. Same element peers; generates DM resource; generated by DM output; controlled by DM wealth; controls DM officer; yin/yang polarity splits Ten Gods. Strength is seasonal plus hidden stems, combinations, school; not just counts. Useful element cannot be mechanically inferred from a missing element. Year traditionally social/ancestry, month season/foundation, day self/relationship, hour projects/late-life symbolism. Luck pillars require direction/start convention; ask additional inputs only if necessary. Four columns with stems above branches; no Vedic or Western methods silently mixed.

## Explicit computational convention
Use solar longitude 315° (Li Chun) for year boundary and successive 30° longitude intervals for month branch (Tiger begins at 315°). Local civil day midnight convention; some schools shift at 23:00. Day sexagenary index (JDN+49) mod 60 using local date. Hour branch floor((hour+1)/2) mod 12; hour stem follows day stem (Rat starts 2×day stem mod 10). Use local civil time as default, not unmarked apparent solar time; offer method variant if verified. If user selects reverse/forward decade luck, measure time from previous/next month-start solar term, convert 3 days to one year, then advance from month pillar one step in that direction. Never default to eight years or infer gender. No deterministic useful element from crude counts.


---

## Reference: knowledge/other/traditions.md

# Other cataloged traditions (research-only unless indicated)
Tibetan: elemental/animal cycles, mewa, parkha and calendars; R06 Tibetan notes, primary sources incomplete.
Japanese Nine Star Ki / Kyusei Kigaku: nine-star element/calendar cycles; no verified computation corpus yet.
Zi Wei Dou Shu: distinct Chinese star/palace system using verified lunisolar calendar and placement tables; not BaZi.
Hellenistic: seven-planet historical tradition, sect/lots/time-lords; need named source and rule variants.
Persian-Arabic: historical lots, houses and timing techniques; edition-specific study.
Burmese: calendrical/weekday traditions vary.
Numerology: distinct date/name symbolic methods, R02 notes; language/transliteration and method-specific rules needed.
This is a growing registry, not a complete inventory of every worldwide tradition. Do not claim full chart generation for research-only items.

## Limited calendar computations
Nine Star Ki annual star by solar year: reduce digit sum to 1–9 and compute 11 minus reduced sum, cyclically reduce to 1–9; use Li Chun as boundary. Monthly stars and flying-star schools differ and are not implemented. Tibetan traditional animal/element cycle can overlap Chinese cycle but Losar and calendar variants require actual calendar data; do not substitute Chinese calendar for Phugpa. Burmese eight-day tradition uses Wednesday AM/PM split; weekday-associated animal is descriptive, not a horoscope. Zi Wei life/body palace calculation requires verified lunar year/month/day, leap month handling and hour branch; full stars, bureau and decades are not implemented. Numerology date reduction is a separate symbolic system; optional name spelling data is not needed and is not stored. Japanese, Tibetan, Burmese and Chinese methods must not be conflated into independent votes.


---

## Reference: knowledge/vedic/ashtakavarga.md

# Ashtakavarga
Calculate Bhinnashtakavarga for each of seven classical planets from eight natal contributors (seven plus Lagna). Each listed relative house adds one bindu. Whole sign inclusive count; table convention in scripts/chart.py. Totals Sun 48, Moon 49, Mars 39, Mercury 54, Jupiter 56, Venus 52, Saturn 39; unreduced Sarvashtakavarga totals 337. Check totals and per-cell range 0–8; variants can have different per-sign scores despite same totals. Not a percent chance. No Shadbala, Trikona/Ekadhipatya reduction, Pinda or transit success formula is implied. Ashtakavarga modifies a traditional interpretation, not evidence of guaranteed events.


---

## Reference: knowledge/vedic/branches.md

# Additional Vedic systems (partial, not full validated chart modes)
- Jaimini: rashi drishti differs from Parashari. Common 7-chara-karaka method sorts Sun through Saturn by intra-sign longitude descending → AK, AmK, BK, MK, PK, GK, DK. Eight-karaka variant includes Rahu/reverse degree and changes roles. Tie/exception rules, Chara dasha, Arudha/Upapada require named methodology. Consult catalog Jaimini Sutras editions before verse citations.
- KP: constellation/sub-lord, explicit KP ayanamsa/cusp system and event significators; do not re-label Lahiri whole-sign output.
- Tajika/Varshaphala: annual solar return, Muntha and annual aspects/yogas/dashas. Separate location/time convention and ephemeris.
- Prashna: query-moment chart and separate rules; not natal. No private-thought or consequential decisions predicted.
- Muhurta: traditional electional chart plus panchanga, with practical scheduling/safety first; no surgery timing.
- Lal Kitab: distinct source-specific house/remedy tradition; symbolic practices optional, no guarantee.
- Nadi/Bhrigu: heterogeneous lineage/text traditions; no claim to access an individual's palm-leaf record.
Sources: Jaimini Sutras, BPHS, Prasna Marga, Muhurtha, Lal Kitab, Varshaphala catalog, Rao Ch 9/18–24/27–31/36; R02–R07.


---

## Reference: knowledge/vedic/calculations.md

# Vedic mathematical specifications
Sources: BPHS; Rao textbook Ch 2–3, 6–10, 16; R02/R03/R06/R07. Definitions are mathematical; positions require external ephemeris.

Normalize norm(x)=((x mod 360)+360) mod 360. Sidereal λ=norm(tropical λ−ayanamsa); do not subtract twice. For λ, zero-based s=floor(λ/30), d=λ−30s. Whole-sign house = ((s−asc_s) mod 12 +12) mod12 +1. Nakshatra n=floor(λ/(40/3)), pada=floor((λ−n×40/3)/(10/3))+1. Ketu=norm(Rahu+180); true/mean nodes are different. Retrograde based on computed motion. Shortest separation=min(norm(a−b),norm(b−a)). Calculate full precision then round display.

Parashari sign-count graha drishti: all classical seven planets aspect 7th; Mars also 4th/8th, Jupiter 5th/9th, Saturn 3rd/10th. Offset k−1 from source sign. Node aspects vary, do not assume. Jaimini sign aspects and Western degree aspects are separate.

Panchanga: elongation E=norm(Moon−Sun), tithi=floor(E/12)+1, 1–15 waxing and 16–30 waning, count within paksha. Karana half-tithi index=floor(E/6); use verified 60-position names sequence. Nitya yoga index=floor(norm(Sun+Moon)/(40/3))+1; use verified 27-name list. Birth instant ≠ sunrise calendar-day tithi; compute sunrise separately. Civil weekday versus sunrise-day convention must be labeled.

Shadbala: positional Sthana, directional Dig, temporal Kala, motion Cheshta, natural Naisargika, aspect Drik. Do not label simplified dignity scoring as Shadbala. Ashtakavarga requires validated contribution tables, BAV/SAV and reduction conventions. Arudha, upapada, combustion, planetary war and bhava chalit need exact source-specific rules, not fabricated values. Full advanced numeric implementations remain unverified.


---

## Reference: knowledge/vedic/farfaraway/planet-house-sign.md

# Planet, house and sign reference

The following shorthand is an original synthesis of Farfaraway's planet-placement series. Read vertically through house topic, planet agency, sign context, and nakshatra. Never substitute a natural zodiac analogy for the actual house or sign. These are not standalone predictions or a diagnosis of a person.

## Planet in a house (D1)

Each numbered cell is an optional interpretive theme; confirm relevant rulership, strength, and contrary conditions. Source FFA048 is the directory; FFA049–057 are the individual articles. The same logic can be adapted to a verified varga only for its stated scope.

| Graha / source | H1 | H2 | H3 | H4 | H5 | H6 | H7 | H8 | H9 | H10 | H11 | H12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun FFA049 | Identity and authority | Family legacy | Leading discussion | Home-oriented identity | Creative visibility | Responsibility in daily work | Authority versus equality | Reinvention | Principles and learning | Leadership | Recognition through networks | Private creative purpose |
| Moon FFA050 | Emotional expression | Family values | Many ideas | Comfort and care | Expressive creativity | Empathetic problem solving | Emotional connection | Reflective research | Learning through travel | Workplace belonging | Community networks | Imagination and retreat |
| Mars FFA051 | Initiative | Resource effort | Enterprise and skill | Home projects | Competitive creativity | Exacting work | Mutual independence | Difficult investigations | Challenging established ideas | Disciplined activity | Multiple earnings initiatives | Private and imaginative effort |
| Mercury FFA052 | Quick learning | Considered speech | Communication and sales | Thoughtful expression | Creative writing | Analysis and organization | Negotiation | Observation and research | Languages and learning | Management and communication | Commercial connections | Imaginative thinking |
| Jupiter FFA053 | Learning and development | Resource planning | Broad perspective | Care and belonging | Creative teaching | Many work responsibilities | Shared commitments | Scientific inquiry | Education and travel | Professional growth themes | Networks and aspirations | Philosophical exploration |
| Venus FFA054 | Social ease | Aesthetics and possessions | Playful communication | Comfort and design | Creative expression | Practical relationship care | Cooperation | Unusual aesthetic interests | Cross-cultural arts | Creative or financial work | Social and commercial goals | Private relationships and retreat |
| Saturn FFA055 | Self-discipline | Resource responsibility | Deliberate speech | Domestic responsibilities | Structured craft | Sustained service | Long-term commitments | Research and planning | Traditional learning | Work and responsibility | Gradual accumulation | Service and solitude |
| Rahu FFA056 | Ambition | Material aspiration | Independent commerce | Desire for belonging | Novel creativity | Unusual problem-solving | Intense relationship aspiration | Hidden questions | Cross-cultural exploration | Professional drive | Commercial ambition | Foreign experiences |
| Ketu FFA057 | Reduced emphasis on recognition | Detachment from possessions | Concise expression | Home identity questions | Private creativity | Service | Independence in relationships | Insight and investigation | Self-directed study | Pattern-finding at work | Sharing resources | Contemplation |


---

## Reference: knowledge/vedic/farfaraway/planet-nakshatra-matrix.md

# Planet × Nakshatra reference (Farfaraway lens)

An original compressed thematic index of the 243 individual articles in the FFA088 directory. Each row has nine cells corresponding, in order, to the nine consecutive FPN source IDs in its last column. Start from the planet's actual verified sidereal longitude. Use a cell as a question to explore, not a trait diagnosis, employment prediction, or guaranteed outcome. For a career question require a link to the relevant house/ruler; for other questions use the matching domain. Check sign, house, dignity, nakshatra lord, D9/D10 where relevant, and contrary factors. These are one practitioner's associations, not independent empirical evidence.

The cells deliberately omit personalized medical, mortality, moral, fidelity, criminality and past-life claims, and do not equate mythological social classifications with real people. Consult the linked source for nuance; never treat the absence of a cell as an adverse prediction.

| Nakshatra | Moon | Sun | Mars | Mercury | Jupiter | Venus | Saturn | Rahu | Ketu | Source IDs (in column order) |
|---|---|---|---|---|---|---|---|---|---|---|
| Ashwini | Prompt care, fast-changing feelings | Leadership in assistance | Immediate practical response | Rapid analytical synthesis | Teaching and coaching | Spontaneous affection and creativity | Sustained service | Experimental methods | Solitary traditional inquiry | FPN001–009 |
| Bharani | Fairness and protective concern | Accountability in authority | Original practical creation | Argument and unusual ideas | Principles and law | Artistic experimentation | Resourceful craft despite limits | Urgency to explore | Independent creative exploration | FPN010–018 |
| Krittika | Nurturing and competitive thinking | Protective leadership | Decisive problem-solving | Debate and explanation | Knowledge-based leadership | Care, design, resource themes | Duty and meticulous work | Intense pursuit of achievement | Focused traditional study | FPN019–027 |
| Rohini | Creativity and material comfort | Productive design | Constructive craftsmanship | Persuasive presentation | Ideas behind art and growth | Aesthetics and resources | Patient making and planning | Novel commercial ideas | Detached artistic inquiry | FPN028–036 |
| Mrigashira | Creative selection and care | Directing a creative team | Precise design and skill | Filtering information | Learning through creativity | Search for satisfying relationships | Gradual craft development | Searching for novelty | Reflective solitary research | FPN037–045 |
| Ardra | Curiosity and direct expression | Leading investigation | Persistent discovery | Languages and cultural inquiry | Lifelong learning | Research in creative fields | Long-horizon research | Experimental innovation | Private investigation | FPN046–054 |
| Punarvasu | Encouragement and care | Renewed leadership | Protective practical action | Welcoming advisory work | Learning and renewed opportunity | Affection and renewal | Durable support systems | Nonstandard service approaches | Self-directed helping | FPN055–063 |
| Pushya | Reflective guidance | Policy and organizational vision | Applying systems | Practical explanation | Scholarly guidance | Deliberate value judgments | Persistent research | Sustained unconventional teaching | Independent study and reflection | FPN064–072 |
| Ashlesha | Sensitivity to social cues | Nonstandard leadership | Persistence under resistance | Strategic analysis | Knowledge-based planning | Commitment and captivating design | Patient systems planning | Intense emotional involvement | Intuitive analysis | FPN073–081 |
| Magha | Heritage and protective care | Organizational legacy | Defending a responsibility | Influential communication | Knowledge and legacy | Historic art, social standing | Long-term obligations | Desire for public recognition | Historical research | FPN082–090 |
| Purva Phalguni | Enjoyment and warmth | Visible creative leadership | Enterprising design | Humorous storytelling | Learning versus comfort | Artistic and material interests | Earned enjoyment | Aspirations for novelty | Private creative work | FPN091–099 |
| Uttara Phalguni | Concern for commitments | Public responsibility | Defending agreements | Explaining complex contracts | Shared principles and mediation | Bridging relationships | Careful contractual duty | International networks | Confidential agreements | FPN100–108 |
| Hasta | Dependable help | Practical service leadership | Manual and technical skill | Applied problem-solving | Motivating instruction | Detailed creative work | Skill built through practice | Unconventional commerce | Behind-the-scenes analysis | FPN109–117 |
| Chitra | Design ideas and precision | Quality-focused construction | Engineering and fabrication | Clear creative proposals | Social purpose of design | Refined aesthetics | Mastery through practice | Future-oriented design concepts | Private technical creativity | FPN118–126 |
| Swati | Freedom and varied exploration | Independent leadership | Exploratory technical action | Discovery and communication | Cultural inquiry | Cross-cultural hospitality | Service amid restrictions | Mobility and invention | Solitary research | FPN127–135 |
| Vishakha | Sustained ambition | Defending principles | Competitive problem-solving | Data-driven argument | Cause-oriented guidance | Strategic partnerships | Persistence with difficult goals | Intensified ambition | Detached strategic reasoning | FPN136–144 |
| Anuradha | Research and supportive care | Dependable team leadership | Practical research application | Linking people and opportunities | Patient investigation | Cooperation and relationship care | Long-term collaboration | Technology-led research | Finding overlooked information | FPN145–153 |
| Jyeshtha | Strategic responsibility | Recognizing group contributions | Complex technical problem-solving | Commercial strategy | Research and collective causes | Persuasive creative finance | Detailed leadership | Innovative commercial planning | Discreet problem-solving | FPN154–162 |
| Mula | Understanding underlying problems | Root-cause leadership | Applied investigative skill | Market research | Deep learning and teaching | Restoring neglected value | Addressing systemic problems | Using history to explore change | Solitary foundational inquiry | FPN163–171 |
| Purva Ashadha | Original motivating ideas | Inspirational leadership | Creative enterprise | Information-driven commerce | Learning and travel | Creative refinement | Careful technical ambition | Adventurous invention | Independent pattern recognition | FPN172–180 |
| Uttara Ashadha | Collective care | Team-oriented responsibility | Courageous advocacy | Explaining social concerns | Working on wide-reaching goals | Partnership coordination | Leading through service | International causes | Quiet strategic work | FPN181–189 |
| Shravana | Listening and organizing | Large-project leadership | Completing coordinated tasks | Writing, language and telecom | Public education | Attentive communication | Managing complex organizations | Technology and audience reach | Quiet planning | FPN190–198 |
| Dhanishta | Service and visibility | Leadership by example | Skilled independent action | Analysis and timing | Timing-based guidance | Material and design interests | Technical precision | Innovation and recognition | Quiet planning without attention | FPN199–207 |
| Shatabhisha | Scientific private inquiry | Research leadership | Independent investigations | Finding problems through data | Large-scale ideas | Unconventional creativity | Isolated long-term study | Emerging technology research | Discreet scientific inquiry | FPN208–216 |
| Purva Bhadrapada | Desire for social change | Leading transformation | Organizing around causes | Wide-reaching ideas | Teaching for change | Reform-minded creative work | Sustained invention | Intense reform aspirations | Quiet strategic invention | FPN217–225 |
| Uttara Bhadrapada | Compassionate endurance | Patient social responsibility | Technical persistence | Thoughtful analysis | Reflective research | Traditional aesthetics and mediation | Long-term inquiry | Research beyond restrictions | Private strategic understanding | FPN226–234 |
| Revati | Compassionate guidance | Teaching-oriented leadership | Removing practical barriers | Imaginative communication | Optimistic mentoring | Art and contemplative values | Service as duty | Novel education and logistics | Reflective independent inquiry | FPN235–243 |


---

## Reference: knowledge/vedic/foundations.md

# Vedic core — Parashari reference
Source pointers: BPHS B005/B006 (see catalog), Phaladeepika B018, Bhava and Graha Balas B007; Rao textbook chapters on signs, planets, houses, karakas. R02–R07. Check exact editions before page claims.

| Sign no. | Rashi | Lord | Mode | Element |
|---|---|---|---|---|
|1|Aries / Mesha|Mars|Movable|Fire|
|2|Taurus / Vrishabha|Venus|Fixed|Earth|
|3|Gemini / Mithuna|Mercury|Dual|Air|
|4|Cancer / Karka|Moon|Movable|Water|
|5|Leo / Simha|Sun|Fixed|Fire|
|6|Virgo / Kanya|Mercury|Dual|Earth|
|7|Libra / Tula|Venus|Movable|Air|
|8|Scorpio / Vrischika|Mars|Fixed|Water|
|9|Sagittarius / Dhanu|Jupiter|Dual|Fire|
|10|Capricorn / Makara|Saturn|Movable|Earth|
|11|Aquarius / Kumbha|Saturn|Fixed|Air|
|12|Pisces / Meena|Jupiter|Dual|Water|

| Graha | Traditional themes | Exaltation | Debilitation | Own |
|---|---|---|---|---|
|Sun|visibility, authority|Aries|Libra|Leo|
|Moon|habits, emotion, nurturing|Taurus|Scorpio|Cancer|
|Mars|effort, energy, initiative|Capricorn|Cancer|Aries, Scorpio|
|Mercury|communication, analysis, commerce|Virgo|Pisces|Gemini, Virgo|
|Jupiter|learning, teachers, values|Cancer|Capricorn|Sagittarius, Pisces|
|Venus|relationships, aesthetics, comforts|Pisces|Virgo|Taurus, Libra|
|Saturn|discipline, boundaries, structure|Libra|Aries|Capricorn, Aquarius|
|Rahu|desire, amplification, unconventional themes|disputed|disputed|disputed|
|Ketu|detachment and reflection|disputed|disputed|disputed|

Exalted sign ≠ exact exaltation degree. Dignity alone doesn't determine outcomes: functional lordship, moolatrikona, friendship, combustion, motion, aspects and strength modify readings. Nodes' rulership/aspects are disputed.

Houses: 1 self/orientation; 2 resources, family, speech; 3 skills, siblings, initiative; 4 home and foundations; 5 creativity, learning, children symbolism; 6 routine, obstacles, service; 7 partnerships; 8 shared resources/change; 9 ethics, education, teachers/travel; 10 work/public responsibility; 11 gains/networks; 12 expense/retreat/travel. Kendra 1/4/7/10; trikona 1/5/9; dusthana 6/8/12 (common); upachaya 3/6/10/11. Functional lordship depends on ascendant. A common yogakaraka criterion is a single planet ruling a non-lagna kendra and trine; check actual strength.

## 27 Nakshatras and repeating Vimshottari lords
Ashwini–Ketu; Bharani–Venus; Krittika–Sun; Rohini–Moon; Mrigashira–Mars; Ardra–Rahu; Punarvasu–Jupiter; Pushya–Saturn; Ashlesha–Mercury; Magha–Ketu; Purva Phalguni–Venus; Uttara Phalguni–Sun; Hasta–Moon; Chitra–Mars; Swati–Rahu; Vishakha–Jupiter; Anuradha–Saturn; Jyeshtha–Mercury; Mula–Ketu; Purva Ashadha–Venus; Uttara Ashadha–Sun; Shravana–Moon; Dhanishtha–Mars; Shatabhisha–Rahu; Purva Bhadrapada–Jupiter; Uttara Bhadrapada–Saturn; Revati–Mercury. Equal 13°20′ sectors from sidereal Aries; four padas of 3°20′. Alternate spellings acceptable; do not insert Abhijit into this 27-sector scheme.

Lagna frames houses, Moon lunar timing, Sun solar symbolism. Combine chart evidence; D9 complements, not replaces D1. A same-sign cluster need not be close in angular separation.


---

## Reference: knowledge/vedic/jaimini-tajika.md

# Jaimini and Tajika: declared subset

Jaimini: seven chara karakas sort the Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn by intra-sign degrees (descending). Near ties must be flagged; a eight-karaka Rahu variant changes rankings and requires separate rules. Karakamsha is Atmakaraka's D9 sign. Sign-aspect (rashi drishti) rules: movable signs see fixed signs except the adjacent fixed sign; fixed signs see movable signs except the adjacent movable sign; dual signs see other dual signs. Different from Parashari graha drishti. Upapada projects the 12th house lord distance; same/opposite exceptions depend on the named version. Code returns unmodified sign projection plus warning if same/opposite; no invented Chara dasha.

Tajika: compute sidereal solar return when transiting Lahiri Sun equals natal Lahiri Sun; location must be the actual return location (or clearly labeled scenario). Muntha advances natal Ascendant one sign per completed year. Use returns with declared time/longitude. Western tropical return and Tajika sidereal return are distinct times. Annual yogas, Varshesha, Sahams, Mudda timing, annual strength need source-verified algorithms; the toolkit calculates return geometry and Muntha only. Never choose relocation based on favorable chart alone.


---

## Reference: knowledge/vedic/nadi.md

# Nadi (Bhrigu Nandi Nadi and related chart methods)

Reference lineages: R. G. Rao, Bhrigu Nandi Nadi and Essence of Nadi Astrology; Satyanarayana Naik, Revelation from Naadi Jyotisha. This is a chart-based method, not palm-leaf matching. Different schools assign karakas, sign links, directions, retrograde connections and timing rules differently.

- Group natal bodies by sign, then sign element; selected Rao directional convention: fire/east, earth/south, air/west, water/north. Sort planets by degree within sign. Identify same-sign contacts, sign trines, oppositions, dispositor links. Do not automatically treat every directional link as a full classical aspect.
- Saturn: occupational/discipline themes; Jupiter: life/development, guidance and (in some male-chart examples) the native; Venus: union, attraction, agreements; Mercury: communication/learning; Mars: initiative; luminaries and nodes: apply contextual significators, not moral labels. Sign lord and house roles can modify every planet.
- Examine the chain before interpreting: which planets are linked, exact vs sign-only degrees, associated domains, contradictory natal factors and timing trigger. Avoid transferring a case study to a different person, gender, chart, or era.
- Retrograde: some methods consider previous sign or degree travel; use actual station/ingress history and named rule, do not double-count traversals.
- Timing: transiting Jupiter/Saturn can activate sign trines or conjunctions with natal groups. Compute separate exact contacts, broad sign intervals and actual date roots. An exact trine to one member is not an exact trine to every member.
- Cross-check D1/D9/D10 and Vimshottari if using integrated Vedic mode; Nadi and Parashari share planets and are not independent statistical tests.
- In a report distinguish meeting, commitment, marriage, employment and paid-client outcomes; no exact future spouse, guaranteed wedding, leaf identification, past-life narrative, death, diagnosis, or high-stakes prediction.

Use only real calculated chart values. Advanced Nadi Kakshya, rectification, consultation hora and palm matching remain research-only unless independently validated.


---

## Reference: knowledge/vedic/reading.md

# Topic-based synthesis
Source pointers: How to Judge Horoscope B012/B013, Phaladeepika B018, Rao Ch 6–13 and lesson volumes; R02–R07.
Start D1 Lagna/lord, relevant house/lord, karaka, supporting/conflicting aspects and dignity. Add relevant varga only if verified, then dasha/transit if timing requested.
| Topic | D1 lens | Varga |
|---|---|---|
|Self|Lagna, Moon, Sun|D9 complementary|
|Career|10, 6, 2, 11 and lords|D10|
|Education|2,4,5,9; Mercury/Jupiter|D24|
|Resources|2,11, lords and specific dhanayoga|D2|
|Relationships|7 and lord, Venus and appropriate school karakas|D9|
|Home/relocation|4,9,12; sometimes 3,7 and relevant lords|D4|
|Spiritual tradition|5,9,12; Jupiter, Ketu context|D20|
|Children symbolism|5/lord and Jupiter|D7|
Health, fertility, legal/immigration and finance: no reliable chart-based determination or actionable advice. Real-world conditions and decisions take priority. Never predict specific marriage, work or immigration approvals. Explain actual condition, traditional meaning, caveat.


---

## Reference: knowledge/vedic/timing.md

# Timing: Vimshottari, transits and boundaries
Sources: BPHS, Hindu Predictive Astrology, Rao textbook Ch 16, 25–26; R02/R03/R04/R06/R07.

Vimshottari sequence and years: Ketu 7, Venus 20, Sun 6, Moon 10, Mars 7, Rahu 18, Jupiter 16, Saturn 19, Mercury 17 =120. Starting lord is birth Moon nakshatra lord. Fraction f=degrees into mansion/(40/3). Birth remaining=(1−f)×major years; full period starts birth−f×major duration; rotate until subsequent periods. AD years=MD_lord_years×AD_lord_years/120, beginning with same lord then rotate. PD duration=AD_duration×PD_lord_years/120, beginning AD lord. Keep continuous timestamps then round display. Declare 365.2425-day default or 360-day alternate, no silent switch. Interval [start,end). Small Moon longitude differences shift dates.

Interpret natal major/sub lord house occupancy/lordships, dignity, aspects and relevant verified varga. Compute separate current transits before using them. No uniform planet-only event predictions. Sade Sati: Saturn in sign before, same or after natal Moon by customary scheme; use actual sidereal ingress/retrograde dates not generic 7.5-year assumptions. Ashtakavarga timing requires natal tables. Chara, Narayana, Ashtottari, Kalachakra, Tajika dashas differ and require verified techniques.

Source-checked location: B044 physical PDF pp.221–222 (printed 209–210), chapter 16 and Table 38, provides the 120-year period and planet-duration sequence.


---

## Reference: knowledge/vedic/vargas.md

# Varga mapping — declared classical conventions
Source pointers: BPHS, Rao textbook Ch 6, R02/R03. Varga is a sign mapping, not a separate astronomical sky. Let s be zero-based natal sign, d intra-sign degree, p=floor(d/(30/N)), wrap sign indices modulo 12. Odd sign means one-based 1,3,... (s even).
- D1: s.
- D2 luminary Hora: odd first 15° Leo then Cancer; even first Cancer then Leo.
- D3 Drekkana: s+4p (10° parts).
- D4 Chaturthamsa: s+3p (7°30′ parts).
- D7 Saptamsa: odd start s, even s+6; add p.
- D9 Navamsa: movable start s, fixed s+8, dual s+4; add p. Equivalent floor(norm(9×λ)/30) in this mapping. Independently verify; not any generic ascendant lookup.
- D10 Dashamsa: odd start s, even s+8; add p (3° parts).
- D12 Dwadashamsa: s+p.
- D16 Shodasamsa: start Aries, Leo, Sagittarius for movable/fixed/dual; add p.
- D20 Vimsamsa: start Aries, Sagittarius, Leo for movable/fixed/dual; add p.
- D24 Chaturvimsamsa: odd start Leo, even Cancer; add p.
- D27 Nakshatramsa: start Aries, Cancer, Libra, Capricorn for fire/earth/air/water; add p.
- D40 Khavedamsa: odd start Aries, even Libra; add p.
- D45 Akshavedamsa: start Aries, Leo, Sagittarius for movable/fixed/dual; add p.
- D60 Shashtiamsa: count from natal sign s+p under Rao convention; time-sensitive.
- D30 unequal Trimshamsa: odd [0,5) Aries, [5,10) Aquarius, [10,18) Sagittarius, [18,25) Gemini, [25,30) Libra; even [0,5) Taurus, [5,12) Virgo, [12,20) Pisces, [20,25) Capricorn, [25,30) Scorpio. Verify chosen variant.

|Varga|Traditional focus|
|---|---|
|D1|Overall|
|D2|Resources|
|D3|Siblings/initiative|
|D4|Home/property|
|D7|Children symbolism|
|D9|Relationships/dharma/complementary dignity|
|D10|Vocation|
|D12|Parents/lineage|
|D16|Comforts/vehicles|
|D20|Spiritual practice|
|D24|Education|
|D27|Resilience|
|D30|Adversity themes|
|D40|Maternal lineage|
|D45|Paternal lineage|
|D60|Fine divisions, extremely time sensitive|

The mappings are source-specific; never approximate with a universal multiplier. Verified reference: B044 physical PDF pages 64–72 (printed 52–60), chapter 6; B005 PDF pages 71–73 confirm D9/D10/D12. Alternate mappings must be declared. Vargottama = same sign in D1 and D9; not merely exalted in D1. Each chart's own Lagna determines houses. Unknown/uncertain time especially affects fine vargas; no past-life claims or fixed events.


---

## Reference: knowledge/vedic/yogas.md

# Named condition library (candidate rules, not promised effects)
Sources: BPHS, Phaladeepika, Bhavartha Ratnakara, Three Hundred Important Combinations, Rao textbook Ch 11, R02/R03/R06/R07. Use named variants and inspect edition before page/verse attribution.

|ID|Candidate|Predicate|Cautions|
|---|---|---|---|
|Y01|Ruchaka|Mars own/exalted sign, lagna kendra|strength, affliction|
|Y02|Bhadra|Mercury own/exalted sign, lagna kendra|combustion etc.|
|Y03|Hamsa|Jupiter own/exalted sign, lagna kendra|strength|
|Y04|Malavya|Venus own/exalted sign, lagna kendra|strength|
|Y05|Sasa|Saturn own/exalted sign, lagna kendra|strength|
|Y06|Gajakesari|Jupiter in kendra from Moon|stricter conditions vary|
|Y07|Budhaditya|Sun and Mercury share sign in broad variant|measure separation; combustion rules vary|
|Y08|Chandra-Mangala|Moon and Mars same sign in conjunction variant|some include aspect|
|Y09|Parivartana|two grahas occupy each other's owned signs|classify lordships and variant|
|Y10|Raja-type|specified kendra/trikona lords associated|state association and lordships|
|Y11|Dhana-type|specified 2nd/11th or lord relationship under an exact rule|cannot infer wealth from generic pattern|
|Y12|Vipareeta candidate|6/8/12 lord in another dusthana under selected rule|Harsha/Sarala/Vimala variations|
|Y13|Neecha-bhanga|documented cancellation of debilitation|need exact named rule|
|Y14|Mangal dosha candidate|Mars in chosen 1/2/4/7/8/12 reference-house set|cancellations and Moon/Venus reference vary|
|Y15|Vargottama|same sign D1 and D9|verify calculation|
|Y16|Kemadruma candidate|specified empty lunar adjacent-sign conditions|many cancellations|

Mahapurusha candidates traditionally emphasize Mars initiative, Mercury communication, Jupiter learning, Venus aesthetics, Saturn responsibility. Report candidate versus stricter criteria checked; report unknown rather than absent. All yogas cannot be guaranteed exhaustive. Node-axis Kala Sarpa requires explicit arc, exceptions and naming variant.

Source-checked location: B018 physical PDF p.55 explicitly supplies the five Mahapurusha sign-and-kendra predicates (Y01–Y05); p.56 gives traditional interpretations. Do not equate them with factual outcomes.


---

## Reference: knowledge/western/natal.md

# Western tropical — starter
Source pointer R06 Western reference. Tropical longitude referenced to vernal equinox. Full chart includes Sun, Moon, planets and measured Asc/MC, not only Sun sign. Declare house scheme (whole-sign/equal/Placidus etc.); avoid silent fallback and do not confuse MC with whole-sign tenth house.

Elements: fire Aries/Leo/Sagittarius, earth Taurus/Virgo/Capricorn, air Gemini/Libra/Aquarius, water Cancer/Scorpio/Pisces. Modes: cardinal Aries/Cancer/Libra/Capricorn; fixed Taurus/Leo/Scorpio/Aquarius; mutable Gemini/Virgo/Sagittarius/Pisces. Classical rulers same seven-planet sign-ruler list (applied to tropical zodiac); modern Uranus/Aquarius, Neptune/Pisces, Pluto/Scorpio are optional conventions. Traditional themes: Sun identity, Moon affect, Mercury thought, Venus attachment, Mars initiative, Jupiter growth, Saturn structure; modern outer planets symbolize change, ideals and transformation respectively.

Angles by shortest separation: conjunction 0°, sextile 60°, square 90°, trine 120°, opposition 180°, optional quincunx 150°. Declare orbs; starter example 6° major and 3° optional minor, practitioners vary. Applying/separating requires motion. Don't use Vedic sign-count drishti. Big Three plus chart ruler, house/lord/placement, measured aspects and dignity; missing birth time means no invented angles/cusps. Transits require actual date-specific ephemeris; progressions and solar arcs separate methods. Compatibility needs two consenting profiles and no deterministic relationship verdict. Circular chart labels signs/degrees, angles and house convention.


---

## Reference: knowledge/western/timing.md

# Western timing
Use tropical whole-sign natal signs and separately reported MC; other house systems require verified calculation. Compute major natal aspects by angular separation with stated orb. Annual profection: completed age modulo 12 gives zero-based house; traditional ruler of sign is annual lord. Monthly profection convention advances one house per civil birthday-month interval, approximate.
Night/day sect: Sun below/above horizon; use reliable solar altitude (not clock AM/PM). Fortune day ASC+Moon-Sun; night ASC+Sun-Moon. Spirit reverses formula. Night firdaria in a conventional seven-planet order Moon 9, Saturn 11, Jupiter 12, Mars 7, Sun 10, Venus 8, Mercury 13; day begins Sun then Venus, Mercury, Moon, Saturn, Jupiter, Mars. Nodes and subdivision traditions vary; label explicitly. Secondary progressions use one ephemeris day per completed year or fractional age. Solar returns compare exact tropical natal Sun longitude at current return, cast at actual location. Transits need date-specific positions; label exact root vs orb/minimum vs sign-only. None predicts guaranteed events.


---

## Reference: methodology/workflow.md

# Host-only state and transitions
State fields (never store in Git): display name, birth inputs/accuracy, resolved timezone and coordinates, active_system, selected conventions, verified_chart and provenance, temporary_system override, user-approved preference scope.
- Inputs incomplete → ask only for missing birth facts; unknown time accepted with reduced chart scope.
- Complete and no system → show the registry, await choice; if explicitly selected already, skip repeat.
- Initial choice → set active_system, compute/verify and visualize.
- Ordinary follow-up → keep selected system, chart version and conventions. No silent switching.
- “For this question, use Western” → temporary one-response override; restore existing system.
- “Switch to Western from now on” → replace active_system, compute target system independently.
- “Compare Vedic and BaZi” → independent readings labeled; preserve primary selection.
- Changed birth detail → invalidate all derived results; recompute using active system.
- New chat without known user-approved memory → ask system preference; do not pretend to remember.
- Two people → ask who is active; isolate chart contexts.

First chart: confirmed inputs, historical UTC, system, source/engine, precision, settings, chart diagram/table, major findings and uncertainty. Ask topic of interest. Follow-ups: relevant natal house/placement and rule, supporting and conflicting context, timing only when independently computed. No invented past events or guaranteed future dates.


---

## Reference: methodology/ethics.md

# Evidence and privacy
Astronomical positions and logic are verifiable; traditional astrology is not a scientifically validated predictor. Respect tradition without promising certainty. Do not infer a partner's emotions/fidelity, diagnose illness, predict death, fertility, legal/immigration rulings, job offers, investments, lottery or safety outcomes from a chart. For high-stakes decisions use objective information and qualified advice, not astrology. Optional cultural practices are not medical treatment or guaranteed remedies; never invoke curses, fear, expensive purchases, unsafe fasting or restricted diets.

No identity documents, profile data, private charts, chat history, case studies about identifiable persons or credentials in repository/commits. Do not transmit birth inputs without authorization. Distinguish source fidelity from predictive truth. Explain conflicts and source conventions rather than blending. Cite actual inspected edition/page or a source-level rule pointer, never invent.


---

## Reference: methodology/calculation-contract.md

# Computation and visualization contract
Normalize civil calendar, historical timezone including DST, UTC and coordinates. Use Gregorian Julian day where applicable and report ephemeris/time-scale settings. Do not substitute current location for birthplace. Do not assume city-center accuracy equals hospital coordinates.

Host-transient record: system, birth-data accuracy, coordinates, IANA zone, UTC/JD, source and version, ephemeris precision, zodiac/ayanamsa, geocentric/topocentric, house system, nodes and actual longitudes/speeds; angles/cusps if verified; system-specific divisions and timing. Distinguish independently computed, approximate, supplied, partially verified, unavailable. Check all longitude ranges and circular differences. Avoid rounded inputs for fine subdivisions.

Precision: a low-precision fallback may match D1 but fail varga or timing checks; calculate explicit map from each precise longitude, crosscheck near boundaries, and quantify uncertainty. No claim of arcsecond accuracy from an approximate engine. Inaccurate birth time requires sensitivity checks. Do not infer missing Ascendant or cusp; no guessed placements.

Chart format:
- North Indian fixed houses: H1 top central diamond; H4 left, H7 bottom, H10 right. Label all houses/signs and bodies, including empty houses. Use each varga's own ascendant.
- South Indian fixed signs: show the Asc marker and verify layout against table.
- Western wheel: tropical zodiac, angles and actual cusps; lines only for calculated aspects; label house convention.
- Chinese BaZi: four clearly labeled columns year/month/day/hour, stems above branches, Day Master and selected boundary convention.
- If rendering unavailable, use a table; never decorative illustration as proof.


---

## Reference: engine.md

# Calculation engine contract

Python 3.10+ standard library; optional IANA timezone data supplied by OS or separately installed tzdata (Windows may require it). No HTTP or API, no name, no profile, no telemetry, no requests to a location service. Use terminal stdin or an ephemeral input file outside the repository; avoid command-line arguments containing private birth details and shell history. No output is automatically written. Host apps may log/cache tool input or conversation, so use local terminal for sensitive inputs.

CLI: `python skill/jyotishcore/scripts/chart.py --backend auto < input.private.json`. The file is deliberately not included. On Windows use the appropriate stdin redirection or pipe JSON content to Python. Sample below is a fictional epoch fixture.

```json
{
  "date": "2000-01-01",
  "time": "12:00",
  "timezone": "UTC",
  "latitude": 0,
  "longitude": 0,
  "uncertainty_minutes": 5,
  "as_of": "2027-01-01T00:00:00Z",
  "luck_direction": "forward",
  "mode": "integrated"
}
```

Required date and IANA timezone. Exact time and coordinates are required for natal houses; use null time if unknown. For BaZi-only mode coordinates are not required. A repeated local DST time requires fold=0 or 1; nonexistent clock time is rejected. Mode defaults integrated; select vedic, western, bazi, integrated. Optional as_of is ISO 8601 with explicit UTC offset. It activates current transits, Vimshottari, profection, progression and numerology. Optional luck_direction is forward/reverse by chosen convention; absent leaves luck out. Optional return_year (integer) and return_location {latitude,longitude} are both required. Optional scan {"start":"2027-01-01T00:00:00Z","end":"2027-02-01T00:00:00Z","bodies":["Jupiter","Saturn"],"targets":["Venus","ASC"],"angles":[0,120]} finds approximate longitude contact roots up to 366 days. Roots are numeric approximations, 6-hour sampling may miss tangent contacts; not event predictions. If user-provided alternative chart is used, do not mix backend values silently.

- Fallback: approximate orbital elements, 1900–2050, mean nodes, no Pluto/Chiron, fallback angles only |latitude|<66°. No guaranteed error bound or independently validated accuracy for fine vargas, close degrees or timing roots. Warnings are explicit. Use a trusted precise chart if a boundary matters.
- Optional Swiss Ephemeris Moshier: separately install PySwissEph (consult its license terms); uses actual Swiss positions, true/mean nodes, whole sign angles and Lahiri mode; no network or ephemeris file fetching. No automatic dependency download. Swiss path not tested in the baseline environment if absent. If backend fails, don't pretend it succeeded. `--backend swiss` requires it; `--backend approx` forces dependency-free mode.
- High vargas: mapping rules implemented, not factual accuracy validation. Unknown time produces endpoint sign ranges, not a guessed chart. Time uncertainty endpoint checks can miss intermediate boundary crossings and are not birth-time rectification.
- Dasha: 365.2425 days per year, half-open intervals; dates shift with Moon longitude. Each AD's PDs for active as-of period, full MD/AD list for one cycle starting birth lord. Check reference precision before exact timing.
- Ashtakavarga: unreduced fixed totals 337, no Shadbala/reductions. Jaimini raw Upapada projection (review same/opposite exceptions), seven-karaka ties flagged. Yoga flags mark basic rule conditions only, not efficacy.
- Western whole-sign, major aspects stated orbs, approximate sect horizon, annual/monthly profections, progression, limited seven-planet firdaria, return. Nodes not treated as separate independent clocks. Return calculations assume location specified rather than predicting it.
- BaZi: civil midnight/day and late Zi convention, 315° solar year, 30° solar months, optional decade start from term distance. Apparent solar time, strength/useful god permutations, lunar calendars not computed. Calendar cycles include annual Nine Star Ki, Burmese weekday and date-only number reductions. Full Tibetan/Zi Wei not implemented.
- Output JSON is a calculation record, not a validated event predictor. AI should show selected tables and cite reference interpretation, not invent precision. Never publish output with personal data.

No default external logging, no release of personal profiles. Tests use fictional inputs and internal invariants; not empirical astrology evaluation or comprehensive astronomical certification.


---

## Reference: SOURCES.md

# Source and licensing register

This project distributes original explanatory notes, mathematical rules and code, not source PDFs, transcriptions, article bodies, personal chart examples, private memos or prediction datasets. Titles and links in the catalogs are reference metadata only. Verify editions before citing individual pages; catalog entries are not evidence that every page was read. No private data or sources are required to use the toolkit.

- Classical Jyotish: Brihat Parashara Hora Shastra (edition-specific), P. V. R. Narasimha Rao, *Vedic Astrology: An Integrated Approach* (chapters on signs, vargas, karakas, aspects, yogas, Ashtakavarga, timing, Tajika); Jaimini Sutras, Suryanarain Rao 1949 edition. Other titles are in the book catalog.
- Nadi: R. G. Rao, *Bhrigu Nandi Nadi* and *Essence of Nadi Astrology*; Satyanarayana Naik, *Revelation from Naadi Jyotisha*. Separate lineages and editions; no palm-leaf matching.
- Ashtakavarga contribution rule cross-check: https://raniastro.com/ashtakavarga-calculator and https://zodiascope.com/ashtakavarga-calculator/ (variants differ; the declared Rani Astro-style unreduced table has fixed totals).
- Farfaraway (Gaurav Midha): https://www.farfaraway.co/blog ; original thematic notes and bibliographic URLs, not article text.
- MIT astronomy primitives adapted from https://github.com/aryaminus/astro ; original attribution in THIRD_PARTY_LICENSE.txt. No other upstream implementation is bundled. The library is optional, not a bundled dependency: Swiss Ephemeris https://www.astro.com/swisseph/ ; its AGPL/commercial terms may apply to deployments using it. This project does not grant rights to that library or other third-party materials.
- Western ephemeris references: https://www.astro.com/swisseph/ ; traditional profection/firdaria and lots method conventions vary. Chinese solar term rules and elemental cycles are described in knowledge/chinese/bazi.md.
- Research pointers (no code redistributed): R01 nirajan/Vedic-Astrology-Books (metadata, books not licensed); R02 samarth1106/vedic-astrology-skill; R03 yishnu96/vedic-astrology-skill; R04 sairamsubramanyamtennis/skills; R05 hionnode/skills; R06 aryaminus/astro; R07 mrishabh7/kundali-mcp; R08 adarshj322/PromptTheStars; R09 VedAstro/VedAstro.
- Predictive validity: S. Carlson, *A double-blind test of astrology*, Nature 318, 419–425 (1985), https://doi.org/10.1038/318419a0. No evidence of reliably better-than-chance chart-to-personality matching in that test, not a test of all traditions. Do not claim a scientific success rate from anecdotal agreement.

MIT applies to original repository materials; third-party rights remain with their holders. Cite names/links fairly; do not redistribute protected books or article content. This is an educational toolkit, not scientific proof, professional advice or a prediction service.


## System coverage

```json
{
  "version": "1.0.0",
  "modes": [
    {"id":"integrated","name":"Integrated multi-tradition","coverage":"computed Vedic/Western/BaZi with limited complementary methods"},
    {"id":"vedic","name":"Parashari Jyotish","coverage":"computed subset: natal, D1–D60 sixteen mappings, panchanga, yogas, dasha, transits, Ashtakavarga"},
    {"id":"western","name":"Western tropical","coverage":"computed subset: natal whole signs, major aspects, lots, profections, progressions, firdaria, returns"},
    {"id":"bazi","name":"Chinese Four Pillars","coverage":"computed pillars, optional decade luck, Ten Gods, solar year"}
  ],
  "branches":[
    {"name":"Nadi / Bhrigu Nandi Nadi","coverage":"directional groups and chart-based rules; advanced timing research-only"},
    {"name":"Jaimini","coverage":"seven chara karakas, Karakamsha, rashi drishti, raw Upapada; Chara dasha research-only"},
    {"name":"Tajika / Varshaphala","coverage":"sidereal return, Muntha; annual yogas, Varshesha and Mudda research-only"},
    {"name":"KP","coverage":"research-only; no cusp/sublord implementation"},
    {"name":"Muhurta / Prashna / Lal Kitab","coverage":"educational only; no event-specific or remedy guarantees"},
    {"name":"Hellenistic / Persian-Arabic","coverage":"limited lots, sect, profections, firdaria; other time-lords research-only"},
    {"name":"Chinese Zi Wei Dou Shu","coverage":"educational calendar/palace principles; verified lunar calendar and stars not implemented"},
    {"name":"Japanese Nine Star Ki","coverage":"annual solar-year star only"},
    {"name":"Tibetan","coverage":"educational; no full Phugpa, mewa/parkha calculation"},
    {"name":"Burmese","coverage":"weekday symbol only"},
    {"name":"Numerology","coverage":"date-reduction only; not astrology"}
  ]
}
```


## Bibliographic source index (metadata only)

- B001: ebharati-pdf-1619416068Jaimini-Sutras-Suryanarain-Rao-1949

- B002: Ashtakvarga System of Prediction

- B003: Astrology For Beginners (1992)

- B004: Astrology in Predicting Weather and Earthquakes

- B005: BPHS - 1

- B006: BPHS - 2

- B007: Bhava And Graha Balas

- B008: Bhavartha Ratnakara (1947)

- B009: Book. Bhrigu Samhita T.M.Rao text

- B010: Brihat Jataka 2nd Ed. by V Subrahmanya Sastri

- B011: Hindu Predictive Astrology

- B012: How to Judge Horoscope - Vol1

- B013: How to Judge Horoscope - Vol2

- B014: Jataka Parijata Vol I of II by V Subrahmanya Sastri

- B015: Jataka Parijata Vol II of II by V Subrahmanya Sastri

- B016: Jyotish Lal Kitab B.M. Gosvami

- B017: MUHURTHA

- B018: Mantreswara Phaladeepika

- B019: Mars in Astrology

- B020: Parasara-Samhita

- B021: Phaladeepika 2nd Ed. 1950 by V Subrahmanya Sastri unlocked

- B022: Planetary Influences on Human Affairs

- B023: Prasna Marga Pt1

- B024: Prasna Marga Pt2

- B025: Saravali of Kalyana Varma Santhanam R. (Astrology)

- B026: Three Hundred Important Combinations

- B027: Varshaphala - Hindu Progressed Horoscope

- B028: ayurvedic-medical-astrology

- B029: bhavartha-ratnakara

- B030: bhrighu-yogavali

- B031: bhrigu-sutras

- B032: brihat-jataka-varaha-mihira

- B033: brihat-parashara-hora-sastra

- B034: jaimini-sutras

- B035: knrao

- B036: muhurtha-jyotish

- B037: naksatras-compatibility-lagna-signs

- B038: secrets-of-ashtakavarga

- B039: significance-of-nakshatras-in-jyotisha

- B040: uttara-kalamrita-kalidas

- B041: yogakarakas

- B042: book1-for-CD

- B043: book2-for-CD

- B044: vedic astro textbook

- B045: BRIHAT PARASHARA HORA SHASTRA Vol 1 by R

- B046: raman-how-to-judge-horoscope-1

- B047: raman-how-to-judge-horoscope-2

- N01: Bhrigu Nandi Nadi — R. G. Rao

- N02: Essence of Nadi Astrology — R. G. Rao

- N03: Revelation from Naadi Jyotisha — Satyanarayana Naik


### Article reference IDs and URLs (not article text)

- FFA009: My learnings from those ten years — https://www.farfaraway.co/blog/ten-years-into-vedic-astrology-what-did-i-learn

- FFA010: Meaning of Houses, Planets, and Signs Based on Vedic Astrology — https://www.farfaraway.co/blog/basics-of-vedic-astrology

- FFA011: How to read your birth chart based on Vedic astrology — https://www.farfaraway.co/blog/how-to-read-your-vedic-astrology-birth-chart

- FFA012: How to analyze your birth chart — https://www.farfaraway.co/blog/how-to-analyze-your-birth-chart-astrology-101

- FFA013: How to begin reading your birth chart — https://www.farfaraway.co/blog/how-to-begin-reading-your-birth-chart-astrology-101

- FFA014: How to visualize planetary positions in your birth chart — https://www.farfaraway.co/blog/how-to-visualize-planetary-positions-in-your-birth-chart

- FFA015: No birth time? How to still read your birth chart — https://www.farfaraway.co/blog/no-birth-time-how-to-still-read-your-birth-chart

- FFA016: Read your birth chart in minutes: Vincent van Gogh example — https://www.farfaraway.co/blog/read-your-birth-chart-in-minutes-vincent-van-gogh-example

- FFA017: Should you read your newspaper horoscope? — https://www.farfaraway.co/blog/should-you-read-your-newspaper-horoscope

- FFA018: How exact does your birth time need to be? — https://www.farfaraway.co/blog/how-exact-does-your-birth-time-need-to-be

- FFA019: Why your Sun sign can be different in Vedic astrology — https://www.farfaraway.co/blog/why-your-sun-sign-is-different-in-vedic-astrology

- FFA020: Understanding planetary time periods through Vimshottari Dasha — https://www.farfaraway.co/blog/vimshottari-dasha-based-astrology-predictions

- FFA021: How to read the Dasha table — https://www.farfaraway.co/blog/how-to-read-the-dasha-table

- FFA022: How to predict life events using dashas — https://www.farfaraway.co/blog/how-to-read-dashas

- FFA023: How to read dashas and predict life events: a real example — https://www.farfaraway.co/blog/how-to-read-dashas-and-predict-life-events-real-example

- FFA024: The most difficult time period (dasha) — https://www.farfaraway.co/blog/the-most-difficult-time-period-dasha

- FFA025: How to deal with a difficult time period (dasha) — https://www.farfaraway.co/blog/how-to-deal-with-a-difficult-time-period-dasha

- FFA026: The 7th house lord in different houses — https://www.farfaraway.co/blog/7th-house-lord-in-different-houses

- FFA027: How to predict your time of marriage — https://www.farfaraway.co/blog/how-to-predict-your-time-of-marriage

- FFA028: Will you marry a foreign spouse? — https://www.farfaraway.co/blog/will-you-marry-a-foreign-spouse

- FFA029: When should you consider marriage? Check for late-marriage combinations — https://www.farfaraway.co/blog/when-to-consider-marriage-late-marriage-combinations

- FFA030: The seventh house lord in the 1st house — https://www.farfaraway.co/blog/7th-house-lord-in-the-1st-house

- FFA031: The seventh house lord in the 2nd house — https://www.farfaraway.co/blog/7th-house-lord-in-the-2nd-house

- FFA032: The seventh house lord in the 3rd house — https://www.farfaraway.co/blog/7th-house-lord-in-the-3rd-house

- FFA033: The seventh house lord in the 4th house — https://www.farfaraway.co/blog/7th-house-lord-in-the-4th-house

- FFA034: The seventh house lord in the 5th house — https://www.farfaraway.co/blog/7th-house-lord-in-the-5th-house

- FFA035: The seventh house lord in the 6th house — https://www.farfaraway.co/blog/7th-house-lord-in-the-6th-house

- FFA036: The seventh house lord in the 7th house — https://www.farfaraway.co/blog/7th-house-lord-in-the-7th-house

- FFA037: The seventh house lord in the 8th house — https://www.farfaraway.co/blog/7th-house-lord-in-the-8th-house

- FFA038: The seventh house lord in the 9th house — https://www.farfaraway.co/blog/7th-house-lord-in-the-9th-house

- FFA039: The seventh house lord in the 10th house — https://www.farfaraway.co/blog/7th-house-lord-in-the-10th-house

- FFA040: The seventh house lord in the 11th house — https://www.farfaraway.co/blog/7th-house-lord-in-the-11th-house

- FFA041: The seventh house lord in the 12th house — https://www.farfaraway.co/blog/7th-house-lord-in-the-12th-house

- FFA042: How to match birth charts based on Vedic astrology — https://www.farfaraway.co/blog/how-to-match-horoscopes

- FFA043: The correct way to match horoscopes: three questions — https://www.farfaraway.co/blog/correct-way-to-match-horoscopes-three-questions

- FFA044: Who are you not compatible with? — https://www.farfaraway.co/blog/who-are-you-not-compatible-with

- FFA045: 22 sure-shot signs that he or she is into you — https://www.farfaraway.co/blog/22-sure-shot-signs-that-he-or-she-is-into-you

- FFA046: Why marriage timing matters when matching horoscopes — https://www.farfaraway.co/blog/why-marriage-timing-matters-when-matching-horoscopes

- FFA047: Before matching horoscopes, match the person — https://www.farfaraway.co/blog/before-matching-horoscopes-match-the-person

- FFA048: Planets in different houses — https://www.farfaraway.co/blog/planets-in-different-houses

- FFA049: Sun in different houses — https://www.farfaraway.co/blog/sun-in-different-houses

- FFA050: Moon in different houses — https://www.farfaraway.co/blog/moon-in-different-houses

- FFA051: Mars in different houses — https://www.farfaraway.co/blog/mars-in-different-houses

- FFA052: Mercury in different houses — https://www.farfaraway.co/blog/mercury-in-different-houses

- FFA053: Jupiter in different houses — https://www.farfaraway.co/blog/jupiter-in-different-houses

- FFA054: Venus in different houses — https://www.farfaraway.co/blog/venus-in-different-houses

- FFA055: Saturn in different houses — https://www.farfaraway.co/blog/saturn-in-different-houses

- FFA056: Rahu in different houses — https://www.farfaraway.co/blog/rahu-in-different-houses

- FFA057: Ketu in different houses — https://www.farfaraway.co/blog/ketu-in-different-houses

- FFA058: Meaning of all nakshatras — https://www.farfaraway.co/blog/meaning-of-all-nakshatras

- FFA059: Why nakshatras matter in a birth chart — https://www.farfaraway.co/blog/why-nakshatras-matter-in-a-birth-chart

- FFA060: Ashwini nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/ashwini-nakshatra-characteristics

- FFA061: Bharani nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/bharani-nakshatra-characteristics

- FFA062: Krittika nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/krittika-nakshatra-characteristics

- FFA063: Rohini nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/rohini-nakshatra-characteristics

- FFA064: Mrigasira nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/mrigasira-nakshatra-characteristics

- FFA065: Ardra nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/ardra-nakshatra-characteristics

- FFA066: Punarvasu nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/punarvasu-nakshatra-characteristics

- FFA067: Pushya nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/pushya-nakshatra-characteristics

- FFA068: Ashlesha nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/ashlesha-nakshatra-characteristics

- FFA069: Magha nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/magha-nakshatra-characteristics

- FFA070: Purva Phalguni nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/purva-phalguni-nakshatra-characteristics

- FFA071: Uttara Phalguni nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/uttara-phalguni-nakshatra-characteristics

- FFA072: Hasta nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/hasta-nakshatra-characteristics

- FFA073: Chitra nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/chitra-nakshatra-characteristics

- FFA074: Swati nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/swati-nakshatra-characteristics

- FFA075: Vishakha nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/vishakha-nakshatra-characteristics

- FFA076: Anuradha nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/anuradha-nakshatra-characteristics

- FFA077: Jyestha nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/jyestha-nakshatra-characteristics

- FFA078: Mula nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/mula-nakshatra-characteristics

- FFA079: Purva Ashadha nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/purva-ashadha-nakshatra-characteristics

- FFA080: Uttara Ashadha nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/uttara-ashadha-nakshatra-characteristics

- FFA081: Sravana nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/sravana-nakshatra-characteristics

- FFA082: Dhanistha nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/dhanistha-nakshatra-characteristics

- FFA083: Shatabhisha nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/shatabhisha-nakshatra-characteristics

- FFA084: Purva Bhadrapada nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/purva-bhadrapada-nakshatra-characteristics

- FFA085: Uttara Bhadrapada nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/uttara-bhadrapada-nakshatra-characteristics

- FFA086: Rewati nakshatra: meaning and characteristics — https://www.farfaraway.co/blog/rewati-nakshatra-characteristics

- FFA087: Why Moola is the most misunderstood nakshatra — https://www.farfaraway.co/blog/moola-most-misunderstood-nakshatra

- FFA088: Planets in nakshatras — https://www.farfaraway.co/blog/planets-in-nakshatras

- FFA089: Planets in Ashwini nakshatra — https://www.farfaraway.co/blog/ashwini-nakshatra-characteristics

- FFA090: Planets in Bharani nakshatra — https://www.farfaraway.co/blog/planets-in-bharani-nakshatra

- FFA091: Planets in Krittika nakshatra — https://www.farfaraway.co/blog/krittika-nakshatra-characteristics

- FFA092: Planets in Rohini nakshatra — https://www.farfaraway.co/blog/rohini-nakshatra-characteristics

- FFA093: Planets in Mrigashira nakshatra — https://www.farfaraway.co/blog/mrigasira-nakshatra-characteristics

- FFA094: Planets in Ardra nakshatra — https://www.farfaraway.co/blog/planets-in-ardra-nakshatra

- FFA095: Planets in Punarvasu nakshatra — https://www.farfaraway.co/blog/planets-in-punarvasu-nakshatra

- FFA096: Planets in Pushya nakshatra — https://www.farfaraway.co/blog/pushya-nakshatra-characteristics

- FFA097: Planets in Ashlesha nakshatra — https://www.farfaraway.co/blog/ashlesha-nakshatra-characteristics

- FFA098: Planets in Magha nakshatra — https://www.farfaraway.co/blog/magha-nakshatra-characteristics

- FFA099: Planets in Purva Phalguni nakshatra — https://www.farfaraway.co/blog/purva-phalguni-nakshatra-characteristics

- FFA100: Planets in Uttara Phalguni nakshatra — https://www.farfaraway.co/blog/uttara-phalguni-nakshatra-characteristics

- FFA101: Planets in Hasta nakshatra — https://www.farfaraway.co/blog/hasta-nakshatra-characteristics

- FFA102: Planets in Chitra nakshatra — https://www.farfaraway.co/blog/planets-in-chitra-nakshatra

- FFA103: Planets in Swati nakshatra — https://www.farfaraway.co/blog/swati-nakshatra-characteristics

- FFA104: Planets in Vishakha nakshatra — https://www.farfaraway.co/blog/vishakha-nakshatra-characteristics

- FFA105: Planets in Anuradha nakshatra — https://www.farfaraway.co/blog/anuradha-nakshatra-characteristics

- FFA106: Planets in Jyeshtha nakshatra — https://www.farfaraway.co/blog/jyestha-nakshatra-characteristics

- FFA107: Planets in Mula nakshatra — https://www.farfaraway.co/blog/planets-in-mula-nakshatra

- FFA108: Planets in Purva Ashadha nakshatra — https://www.farfaraway.co/blog/planets-in-purva-ashadha-nakshatra

- FFA109: Planets in Uttara Ashadha nakshatra — https://www.farfaraway.co/blog/planets-in-uttara-ashadha-nakshatra

- FFA110: Planets in Shravana nakshatra — https://www.farfaraway.co/blog/sravana-nakshatra-characteristics

- FFA111: Planets in Dhanishta nakshatra — https://www.farfaraway.co/blog/dhanistha-nakshatra-characteristics

- FFA112: Planets in Shatabhisha nakshatra — https://www.farfaraway.co/blog/shatabhisha-nakshatra-characteristics

- FFA113: Planets in Purva Bhadrapada nakshatra — https://www.farfaraway.co/blog/purva-bhadrapada-nakshatra-characteristics

- FFA114: Planets in Uttara Bhadrapada nakshatra — https://www.farfaraway.co/blog/planets-in-uttara-bhadrapada-nakshatra

- FFA115: Planets in Revati nakshatra — https://www.farfaraway.co/blog/rewati-nakshatra-characteristics

- FFA116: Ashwini rising (ascendant) explained — https://www.farfaraway.co/blog/ashwini-rising

- FFA117: Bharani rising (ascendant) explained — https://www.farfaraway.co/blog/bharani-rising

- FFA118: Krittika rising (ascendant) explained — https://www.farfaraway.co/blog/krittika-rising

- FFA119: Rohini rising (ascendant) explained — https://www.farfaraway.co/blog/rohini-rising

- FFA120: What's the right career for you? — https://www.farfaraway.co/blog/whats-the-right-career-for-you

- FFA121: Should you run a business? Vedic astrology — https://www.farfaraway.co/blog/should-you-run-a-business-vedic-astrology

- FFA122: Your natural duty (profession) — https://www.farfaraway.co/blog/your-natural-duty-profession

- FFA123: When not to quit your job — https://www.farfaraway.co/blog/when-not-to-quit-your-job

- FFA124: Career change possibility in Vedic astrology — https://www.farfaraway.co/blog/career-change-combinations-vedic-astrology

- FFA125: Is your career driven by past-life skills? — https://www.farfaraway.co/blog/ketu-past-life-career-skills

- FFA126: Vedic astrology combinations for chartered accountancy — https://www.farfaraway.co/blog/chartered-accountancy-career-vedic-astrology

- FFA127: Vedic astrology combinations for a career in law — https://www.farfaraway.co/blog/law-career-vedic-astrology

- FFA128: Vedic astrology combinations for medicine and healthcare — https://www.farfaraway.co/blog/medicine-career-vedic-astrology

- FFA129: Vedic astrology combinations for a career in finance — https://www.farfaraway.co/blog/finance-career-vedic-astrology

- FFA130: Vedic astrology combinations for teaching and research — https://www.farfaraway.co/blog/education-research-career-vedic-astrology

- FFA131: Vedic astrology combinations for government service — https://www.farfaraway.co/blog/government-service-career-vedic-astrology

- FFA132: Vedic astrology combinations for engineering and technical careers — https://www.farfaraway.co/blog/engineering-career-vedic-astrology

- FFA133: Vedic astrology combinations for arts and creative careers — https://www.farfaraway.co/blog/creative-career-vedic-astrology

- FFA134: Vedic astrology and unconventional career paths — https://www.farfaraway.co/blog/unconventional-career-vedic-astrology

- FFA135: The 10th house lord in different houses — https://www.farfaraway.co/blog/10th-house-lord-in-different-houses

- FFA136: The 10th house lord in the 1st house — https://www.farfaraway.co/blog/10th-house-lord-in-the-1st-house

- FFA137: The 10th house lord in the 2nd house — https://www.farfaraway.co/blog/10th-house-lord-in-the-2nd-house

- FFA138: The 10th house lord in the 3rd house — https://www.farfaraway.co/blog/10th-house-lord-in-the-3rd-house

- FFA139: The 10th house lord in the 4th house — https://www.farfaraway.co/blog/10th-house-lord-in-the-4th-house

- FFA140: The 10th house lord in the 5th house — https://www.farfaraway.co/blog/10th-house-lord-in-the-5th-house

- FFA141: The 10th house lord in the 6th house — https://www.farfaraway.co/blog/10th-house-lord-in-the-6th-house

- FFA142: The 10th house lord in the 7th house — https://www.farfaraway.co/blog/10th-house-lord-in-the-7th-house

- FFA143: The 10th house lord in the 8th house — https://www.farfaraway.co/blog/10th-house-lord-in-the-8th-house

- FFA144: The 10th house lord in the 9th house — https://www.farfaraway.co/blog/10th-house-lord-in-the-9th-house

- FFA145: The 10th house lord in the 10th house — https://www.farfaraway.co/blog/10th-house-lord-in-the-10th-house

- FFA146: The 10th house lord in the 11th house — https://www.farfaraway.co/blog/10th-house-lord-in-the-11th-house

- FFA147: The 10th house lord in the 12th house — https://www.farfaraway.co/blog/10th-house-lord-in-the-12th-house

- FFA148: Everything about education astrology — https://www.farfaraway.co/blog/everything-about-education-astrology

- FFA149: Signs of a mathematical genius in a birth chart — https://www.farfaraway.co/blog/signs-of-a-mathematical-genius-in-a-birth-chart

- FFA150: Everything about relocation astrology — https://www.farfaraway.co/blog/everything-about-relocation-astrology

- FFA151: Foreign relocation combinations — https://www.farfaraway.co/blog/foreign-relocation-combinations

- FFA152: Signs you might be a digital nomad in Vedic astrology — https://www.farfaraway.co/blog/digital-nomad-combinations-vedic-astrology

- FFA153: Is travel or relocation coming up? Look at the dashas — https://www.farfaraway.co/blog/travel-relocation-dasha-rahu-jupiter

- FFA154: Albert Einstein's birth-chart analysis — https://www.farfaraway.co/blog/albert-einsteins-birth-chart-analysis

- FFA155: Warren Buffett's birth-chart analysis — https://www.farfaraway.co/blog/warren-buffetts-birth-chart-analysis

- FFA156: Frédéric Chopin's birth-chart analysis — https://www.farfaraway.co/blog/frederic-chopins-birth-chart-analysis

- FFA157: Donald Trump was born to lead: a birth-chart analysis — https://www.farfaraway.co/blog/donald-trump-was-born-to-lead-birth-chart-analysis

- FFA158: Narendra Modi's birth chart: why is he so widely followed? — https://www.farfaraway.co/blog/narendra-modis-birth-chart-why-so-widely-followed

- FFA159: Elon Musk's birth chart: what's next? — https://www.farfaraway.co/blog/elon-musk-whats-next-vedic-astrology

- FFA160: Steffi Graf's birth chart: why did she quit at 30? — https://www.farfaraway.co/blog/steffi-grafs-birth-chart-why-did-she-quit-at-30

- FFA161: Taylor Swift's birth chart: Purva Ashadha and star power — https://www.farfaraway.co/blog/taylor-swifts-birth-chart-purva-ashadha-and-star-power

- FFA162: Why was Nelson Mandela so courageous? A Vedic astrology view — https://www.farfaraway.co/blog/nelson-mandela-courage-mars-hasta

- FFA163: Vedic astrology versus Western astrology — https://www.farfaraway.co/blog/vedic-astrology-vs-western

- FFA164: Vedic vs Western Astrology: Which Is More Accurate? — https://www.farfaraway.co/blog/is-vedic-astrology-more-accurate

- FFA165: Divisional charts: the D-9, D-10 and more — https://www.farfaraway.co/blog/divisional-charts-d-9-navamsa-d-10-dasamsa

- FFA166: Types of bosses — https://www.farfaraway.co/blog/types-of-bosses

- FFA167: What chess players have in common as per Vedic astrology — https://www.farfaraway.co/blog/what-chess-players-have-in-common-as-per-vedic-astrology

- FFA168: 101 astrology tricks that always work — https://www.farfaraway.co/blog/101-astrology-tricks-that-always-work

- FFA169: 37 life questions astrology can answer — https://www.farfaraway.co/blog/37-life-questions-astrology-can-answer

- FFA170: Meaning of the third house — https://www.farfaraway.co/blog/meaning-of-the-third-house

- FFA171: Meaning of the fifth house — https://www.farfaraway.co/blog/meaning-of-the-fifth-house

- FFA172: Meaning of the seventh house — https://www.farfaraway.co/blog/meaning-of-the-seventh-house

- FFA173: What Moon represents in your birth chart — https://www.farfaraway.co/blog/what-moon-represents-in-your-birth-chart

- FFA174: What Mars represents in your birth chart — https://www.farfaraway.co/blog/what-mars-represents-in-your-birth-chart

- FFA175: What Jupiter represents in your birth chart — https://www.farfaraway.co/blog/what-jupiter-represents-in-your-birth-chart

- FFA176: What Venus represents in your birth chart — https://www.farfaraway.co/blog/what-venus-represents-in-your-birth-chart

- FFA177: How Moon affects your thinking as per Vedic astrology — https://www.farfaraway.co/blog/how-moon-affects-your-thinking-as-per-vedic-astrology

- FFA178: Signs of maturity in a birth chart: Saturn’s role — https://www.farfaraway.co/blog/signs-of-maturity-saturn-in-vedic-astrology

- FFA179: Signs you understand people — https://www.farfaraway.co/blog/mercury-moon-combinations-understanding-people

- FFA180: What should you focus on in life? Look at Saturn and Rahu — https://www.farfaraway.co/blog/what-to-focus-on-saturn-rahu-vedic-astrology

- FFA181: Planets in different signs — https://www.farfaraway.co/blog/planets-in-different-signs

- FFA182: Sun in different signs — https://www.farfaraway.co/blog/sun-in-different-signs

- FFA183: Moon in different signs — https://www.farfaraway.co/blog/moon-in-different-signs

- FFA184: Mars in different signs — https://www.farfaraway.co/blog/mars-in-different-signs

- FFA185: Mercury in different signs — https://www.farfaraway.co/blog/mercury-in-different-signs

- FFA186: Jupiter in different signs — https://www.farfaraway.co/blog/jupiter-in-different-signs

- FFA187: Venus in different signs — https://www.farfaraway.co/blog/venus-in-different-signs

- FFA188: Saturn in different signs — https://www.farfaraway.co/blog/saturn-in-different-signs

- FFA189: Rahu in different signs — https://www.farfaraway.co/blog/rahu-in-different-signs

- FFA190: Ketu in different signs — https://www.farfaraway.co/blog/ketu-in-different-signs

- FPN001: Moon in Ashwini Nakshatra — https://www.farfaraway.co/blog/moon-in-ashwini-nakshatra

- FPN002: Sun in Ashwini Nakshatra — https://www.farfaraway.co/blog/sun-in-ashwini-nakshatra

- FPN003: Mars in Ashwini Nakshatra — https://www.farfaraway.co/blog/mars-in-ashwini-nakshatra

- FPN004: Mercury in Ashwini Nakshatra — https://www.farfaraway.co/blog/mercury-in-ashwini-nakshatra

- FPN005: Jupiter in Ashwini Nakshatra — https://www.farfaraway.co/blog/jupiter-in-ashwini-nakshatra

- FPN006: Venus in Ashwini Nakshatra — https://www.farfaraway.co/blog/venus-in-ashwini-nakshatra

- FPN007: Saturn in Ashwini Nakshatra — https://www.farfaraway.co/blog/saturn-in-ashwini-nakshatra

- FPN008: Rahu in Ashwini Nakshatra — https://www.farfaraway.co/blog/rahu-in-ashwini-nakshatra

- FPN009: Ketu in Ashwini Nakshatra — https://www.farfaraway.co/blog/ketu-in-ashwini-nakshatra

- FPN010: Moon in Bharani Nakshatra — https://www.farfaraway.co/blog/moon-in-bharani-nakshatra

- FPN011: Sun in Bharani Nakshatra — https://www.farfaraway.co/blog/sun-in-bharani-nakshatra

- FPN012: Mars in Bharani Nakshatra — https://www.farfaraway.co/blog/mars-in-bharani-nakshatra

- FPN013: Mercury in Bharani Nakshatra — https://www.farfaraway.co/blog/mercury-in-bharani-nakshatra

- FPN014: Jupiter in Bharani Nakshatra — https://www.farfaraway.co/blog/jupiter-in-bharani-nakshatra

- FPN015: Venus in Bharani Nakshatra — https://www.farfaraway.co/blog/venus-in-bharani-nakshatra

- FPN016: Saturn in Bharani Nakshatra — https://www.farfaraway.co/blog/saturn-in-bharani-nakshatra

- FPN017: Rahu in Bharani Nakshatra — https://www.farfaraway.co/blog/rahu-in-bharani-nakshatra

- FPN018: Ketu in Bharani Nakshatra — https://www.farfaraway.co/blog/ketu-in-bharani-nakshatra

- FPN019: Moon in Krittika Nakshatra — https://www.farfaraway.co/blog/moon-in-krittika-nakshatra

- FPN020: Sun in Krittika Nakshatra — https://www.farfaraway.co/blog/sun-in-krittika-nakshatra

- FPN021: Mars in Krittika Nakshatra — https://www.farfaraway.co/blog/mars-in-krittika-nakshatra

- FPN022: Mercury in Krittika Nakshatra — https://www.farfaraway.co/blog/mercury-in-krittika-nakshatra

- FPN023: Jupiter in Krittika Nakshatra — https://www.farfaraway.co/blog/jupiter-in-krittika-nakshatra

- FPN024: Venus in Krittika Nakshatra — https://www.farfaraway.co/blog/venus-in-krittika-nakshatra

- FPN025: Saturn in Krittika Nakshatra — https://www.farfaraway.co/blog/saturn-in-krittika-nakshatra

- FPN026: Rahu in Krittika Nakshatra — https://www.farfaraway.co/blog/rahu-in-krittika-nakshatra

- FPN027: Ketu in Krittika Nakshatra — https://www.farfaraway.co/blog/ketu-in-krittika-nakshatra

- FPN028: Moon in Rohini Nakshatra — https://www.farfaraway.co/blog/moon-in-rohini-nakshatra

- FPN029: Sun in Rohini Nakshatra — https://www.farfaraway.co/blog/sun-in-rohini-nakshatra

- FPN030: Mars in Rohini Nakshatra — https://www.farfaraway.co/blog/mars-in-rohini-nakshatra

- FPN031: Mercury in Rohini Nakshatra — https://www.farfaraway.co/blog/mercury-in-rohini-nakshatra

- FPN032: Jupiter in Rohini Nakshatra — https://www.farfaraway.co/blog/jupiter-in-rohini-nakshatra

- FPN033: Venus in Rohini Nakshatra — https://www.farfaraway.co/blog/venus-in-rohini-nakshatra

- FPN034: Saturn in Rohini Nakshatra — https://www.farfaraway.co/blog/saturn-in-rohini-nakshatra

- FPN035: Rahu in Rohini Nakshatra — https://www.farfaraway.co/blog/rahu-in-rohini-nakshatra

- FPN036: Ketu in Rohini Nakshatra — https://www.farfaraway.co/blog/ketu-in-rohini-nakshatra

- FPN037: Moon in Mrigashira Nakshatra — https://www.farfaraway.co/blog/moon-in-mrigashira-nakshatra

- FPN038: Sun in Mrigashira Nakshatra — https://www.farfaraway.co/blog/sun-in-mrigashira-nakshatra

- FPN039: Mars in Mrigashira Nakshatra — https://www.farfaraway.co/blog/mars-in-mrigashira-nakshatra

- FPN040: Mercury in Mrigashira Nakshatra — https://www.farfaraway.co/blog/mercury-in-mrigashira-nakshatra

- FPN041: Jupiter in Mrigashira Nakshatra — https://www.farfaraway.co/blog/jupiter-in-mrigashira-nakshatra

- FPN042: Venus in Mrigashira Nakshatra — https://www.farfaraway.co/blog/venus-in-mrigashira-nakshatra

- FPN043: Saturn in Mrigashira Nakshatra — https://www.farfaraway.co/blog/saturn-in-mrigashira-nakshatra

- FPN044: Rahu in Mrigashira Nakshatra — https://www.farfaraway.co/blog/rahu-in-mrigashira-nakshatra

- FPN045: Ketu in Mrigashira Nakshatra — https://www.farfaraway.co/blog/ketu-in-mrigashira-nakshatra

- FPN046: Moon in Ardra Nakshatra — https://www.farfaraway.co/blog/moon-in-ardra-nakshatra

- FPN047: Sun in Ardra Nakshatra — https://www.farfaraway.co/blog/sun-in-ardra-nakshatra

- FPN048: Mars in Ardra Nakshatra — https://www.farfaraway.co/blog/mars-in-ardra-nakshatra

- FPN049: Mercury in Ardra Nakshatra — https://www.farfaraway.co/blog/mercury-in-ardra-nakshatra

- FPN050: Jupiter in Ardra Nakshatra — https://www.farfaraway.co/blog/jupiter-in-ardra-nakshatra

- FPN051: Venus in Ardra Nakshatra — https://www.farfaraway.co/blog/venus-in-ardra-nakshatra

- FPN052: Saturn in Ardra Nakshatra — https://www.farfaraway.co/blog/saturn-in-ardra-nakshatra

- FPN053: Rahu in Ardra Nakshatra — https://www.farfaraway.co/blog/rahu-in-ardra-nakshatra

- FPN054: Ketu in Ardra Nakshatra — https://www.farfaraway.co/blog/ketu-in-ardra-nakshatra

- FPN055: Moon in Punarvasu Nakshatra — https://www.farfaraway.co/blog/moon-in-punarvasu-nakshatra

- FPN056: Sun in Punarvasu Nakshatra — https://www.farfaraway.co/blog/sun-in-punarvasu-nakshatra

- FPN057: Mars in Punarvasu Nakshatra — https://www.farfaraway.co/blog/mars-in-punarvasu-nakshatra

- FPN058: Mercury in Punarvasu Nakshatra — https://www.farfaraway.co/blog/mercury-in-punarvasu-nakshatra

- FPN059: Jupiter in Punarvasu Nakshatra — https://www.farfaraway.co/blog/jupiter-in-punarvasu-nakshatra

- FPN060: Venus in Punarvasu Nakshatra — https://www.farfaraway.co/blog/venus-in-punarvasu-nakshatra

- FPN061: Saturn in Punarvasu Nakshatra — https://www.farfaraway.co/blog/saturn-in-punarvasu-nakshatra

- FPN062: Rahu in Punarvasu Nakshatra — https://www.farfaraway.co/blog/rahu-in-punarvasu-nakshatra

- FPN063: Ketu in Punarvasu Nakshatra — https://www.farfaraway.co/blog/ketu-in-punarvasu-nakshatra

- FPN064: Moon in Pushya Nakshatra — https://www.farfaraway.co/blog/moon-in-pushya-nakshatra

- FPN065: Sun in Pushya Nakshatra — https://www.farfaraway.co/blog/sun-in-pushya-nakshatra

- FPN066: Mars in Pushya Nakshatra — https://www.farfaraway.co/blog/mars-in-pushya-nakshatra

- FPN067: Mercury in Pushya Nakshatra — https://www.farfaraway.co/blog/mercury-in-pushya-nakshatra

- FPN068: Jupiter in Pushya Nakshatra — https://www.farfaraway.co/blog/jupiter-in-pushya-nakshatra

- FPN069: Venus in Pushya Nakshatra — https://www.farfaraway.co/blog/venus-in-pushya-nakshatra

- FPN070: Saturn in Pushya Nakshatra — https://www.farfaraway.co/blog/saturn-in-pushya-nakshatra

- FPN071: Rahu in Pushya Nakshatra — https://www.farfaraway.co/blog/rahu-in-pushya-nakshatra

- FPN072: Ketu in Pushya Nakshatra — https://www.farfaraway.co/blog/ketu-in-pushya-nakshatra

- FPN073: Moon in Ashlesha Nakshatra — https://www.farfaraway.co/blog/moon-in-ashlesha-nakshatra

- FPN074: Sun in Ashlesha Nakshatra — https://www.farfaraway.co/blog/sun-in-ashlesha-nakshatra

- FPN075: Mars in Ashlesha Nakshatra — https://www.farfaraway.co/blog/mars-in-ashlesha-nakshatra

- FPN076: Mercury in Ashlesha Nakshatra — https://www.farfaraway.co/blog/mercury-in-ashlesha-nakshatra

- FPN077: Jupiter in Ashlesha Nakshatra — https://www.farfaraway.co/blog/jupiter-in-ashlesha-nakshatra

- FPN078: Venus in Ashlesha Nakshatra — https://www.farfaraway.co/blog/venus-in-ashlesha-nakshatra

- FPN079: Saturn in Ashlesha Nakshatra — https://www.farfaraway.co/blog/saturn-in-ashlesha-nakshatra

- FPN080: Rahu in Ashlesha Nakshatra — https://www.farfaraway.co/blog/rahu-in-ashlesha-nakshatra

- FPN081: Ketu in Ashlesha Nakshatra — https://www.farfaraway.co/blog/ketu-in-ashlesha-nakshatra

- FPN082: Moon in Magha Nakshatra — https://www.farfaraway.co/blog/moon-in-magha-nakshatra

- FPN083: Sun in Magha Nakshatra — https://www.farfaraway.co/blog/sun-in-magha-nakshatra

- FPN084: Mars in Magha Nakshatra — https://www.farfaraway.co/blog/mars-in-magha-nakshatra

- FPN085: Mercury in Magha Nakshatra — https://www.farfaraway.co/blog/mercury-in-magha-nakshatra

- FPN086: Jupiter in Magha Nakshatra — https://www.farfaraway.co/blog/jupiter-in-magha-nakshatra

- FPN087: Venus in Magha Nakshatra — https://www.farfaraway.co/blog/venus-in-magha-nakshatra

- FPN088: Saturn in Magha Nakshatra — https://www.farfaraway.co/blog/saturn-in-magha-nakshatra

- FPN089: Rahu in Magha Nakshatra — https://www.farfaraway.co/blog/rahu-in-magha-nakshatra

- FPN090: Ketu in Magha Nakshatra — https://www.farfaraway.co/blog/ketu-in-magha-nakshatra

- FPN091: Moon in Purva Phalguni Nakshatra — https://www.farfaraway.co/blog/moon-in-purva-phalguni-nakshatra

- FPN092: Sun in Purva Phalguni Nakshatra — https://www.farfaraway.co/blog/sun-in-purva-phalguni-nakshatra

- FPN093: Mars in Purva Phalguni Nakshatra — https://www.farfaraway.co/blog/mars-in-purva-phalguni-nakshatra

- FPN094: Mercury in Purva Phalguni Nakshatra — https://www.farfaraway.co/blog/mercury-in-purva-phalguni-nakshatra

- FPN095: Jupiter in Purva Phalguni Nakshatra — https://www.farfaraway.co/blog/jupiter-in-purva-phalguni-nakshatra

- FPN096: Venus in Purva Phalguni Nakshatra — https://www.farfaraway.co/blog/venus-in-purva-phalguni-nakshatra

- FPN097: Saturn in Purva Phalguni Nakshatra — https://www.farfaraway.co/blog/saturn-in-purva-phalguni-nakshatra

- FPN098: Rahu in Purva Phalguni Nakshatra — https://www.farfaraway.co/blog/rahu-in-purva-phalguni-nakshatra

- FPN099: Ketu in Purva Phalguni Nakshatra — https://www.farfaraway.co/blog/ketu-in-purva-phalguni-nakshatra

- FPN100: Moon in Uttara Phalguni Nakshatra — https://www.farfaraway.co/blog/moon-in-uttara-phalguni-nakshatra

- FPN101: Sun in Uttara Phalguni Nakshatra — https://www.farfaraway.co/blog/sun-in-uttara-phalguni-nakshatra

- FPN102: Mars in Uttara Phalguni Nakshatra — https://www.farfaraway.co/blog/mars-in-uttara-phalguni-nakshatra

- FPN103: Mercury in Uttara Phalguni Nakshatra — https://www.farfaraway.co/blog/mercury-in-uttara-phalguni-nakshatra

- FPN104: Jupiter in Uttara Phalguni Nakshatra — https://www.farfaraway.co/blog/jupiter-in-uttara-phalguni-nakshatra

- FPN105: Venus in Uttara Phalguni Nakshatra — https://www.farfaraway.co/blog/venus-in-uttara-phalguni-nakshatra

- FPN106: Saturn in Uttara Phalguni Nakshatra — https://www.farfaraway.co/blog/saturn-in-uttara-phalguni-nakshatra

- FPN107: Rahu in Uttara Phalguni Nakshatra — https://www.farfaraway.co/blog/rahu-in-uttara-phalguni-nakshatra

- FPN108: Ketu in Uttara Phalguni Nakshatra — https://www.farfaraway.co/blog/ketu-in-uttara-phalguni-nakshatra

- FPN109: Moon in Hasta Nakshatra — https://www.farfaraway.co/blog/moon-in-hasta-nakshatra

- FPN110: Sun in Hasta Nakshatra — https://www.farfaraway.co/blog/sun-in-hasta-nakshatra

- FPN111: Mars in Hasta Nakshatra — https://www.farfaraway.co/blog/mars-in-hasta-nakshatra

- FPN112: Mercury in Hasta Nakshatra — https://www.farfaraway.co/blog/mercury-in-hasta-nakshatra

- FPN113: Jupiter in Hasta Nakshatra — https://www.farfaraway.co/blog/jupiter-in-hasta-nakshatra

- FPN114: Venus in Hasta Nakshatra — https://www.farfaraway.co/blog/venus-in-hasta-nakshatra

- FPN115: Saturn in Hasta Nakshatra — https://www.farfaraway.co/blog/saturn-in-hasta-nakshatra

- FPN116: Rahu in Hasta Nakshatra — https://www.farfaraway.co/blog/rahu-in-hasta-nakshatra

- FPN117: Ketu in Hasta Nakshatra — https://www.farfaraway.co/blog/ketu-in-hasta-nakshatra

- FPN118: Moon in Chitra Nakshatra — https://www.farfaraway.co/blog/moon-in-chitra-nakshatra

- FPN119: Sun in Chitra Nakshatra — https://www.farfaraway.co/blog/sun-in-chitra-nakshatra

- FPN120: Mars in Chitra Nakshatra — https://www.farfaraway.co/blog/mars-in-chitra-nakshatra

- FPN121: Mercury in Chitra Nakshatra — https://www.farfaraway.co/blog/mercury-in-chitra-nakshatra

- FPN122: Jupiter in Chitra Nakshatra — https://www.farfaraway.co/blog/jupiter-in-chitra-nakshatra

- FPN123: Venus in Chitra Nakshatra — https://www.farfaraway.co/blog/venus-in-chitra-nakshatra

- FPN124: Saturn in Chitra Nakshatra — https://www.farfaraway.co/blog/saturn-in-chitra-nakshatra

- FPN125: Rahu in Chitra Nakshatra — https://www.farfaraway.co/blog/rahu-in-chitra-nakshatra

- FPN126: Ketu in Chitra Nakshatra — https://www.farfaraway.co/blog/ketu-in-chitra-nakshatra

- FPN127: Moon in Swati Nakshatra — https://www.farfaraway.co/blog/moon-in-swati-nakshatra

- FPN128: Sun in Swati Nakshatra — https://www.farfaraway.co/blog/sun-in-swati-nakshatra

- FPN129: Mars in Swati Nakshatra — https://www.farfaraway.co/blog/mars-in-swati-nakshatra

- FPN130: Mercury in Swati Nakshatra — https://www.farfaraway.co/blog/mercury-in-swati-nakshatra

- FPN131: Jupiter in Swati Nakshatra — https://www.farfaraway.co/blog/jupiter-in-swati-nakshatra

- FPN132: Venus in Swati Nakshatra — https://www.farfaraway.co/blog/venus-in-swati-nakshatra

- FPN133: Saturn in Swati Nakshatra — https://www.farfaraway.co/blog/saturn-in-swati-nakshatra

- FPN134: Rahu in Swati Nakshatra — https://www.farfaraway.co/blog/rahu-in-swati-nakshatra

- FPN135: Ketu in Swati Nakshatra — https://www.farfaraway.co/blog/ketu-in-swati-nakshatra

- FPN136: Moon in Vishakha Nakshatra — https://www.farfaraway.co/blog/moon-in-vishakha-nakshatra

- FPN137: Sun in Vishakha Nakshatra — https://www.farfaraway.co/blog/sun-in-vishakha-nakshatra

- FPN138: Mars in Vishakha Nakshatra — https://www.farfaraway.co/blog/mars-in-vishakha-nakshatra

- FPN139: Mercury in Vishakha Nakshatra — https://www.farfaraway.co/blog/mercury-in-vishakha-nakshatra

- FPN140: Jupiter in Vishakha Nakshatra — https://www.farfaraway.co/blog/jupiter-in-vishakha-nakshatra

- FPN141: Venus in Vishakha Nakshatra — https://www.farfaraway.co/blog/venus-in-vishakha-nakshatra

- FPN142: Saturn in Vishakha Nakshatra — https://www.farfaraway.co/blog/saturn-in-vishakha-nakshatra

- FPN143: Rahu in Vishakha Nakshatra — https://www.farfaraway.co/blog/rahu-in-vishakha-nakshatra

- FPN144: Ketu in Vishakha Nakshatra — https://www.farfaraway.co/blog/ketu-in-vishakha-nakshatra

- FPN145: Moon in Anuradha Nakshatra — https://www.farfaraway.co/blog/moon-in-anuradha-nakshatra

- FPN146: Sun in Anuradha Nakshatra — https://www.farfaraway.co/blog/sun-in-anuradha-nakshatra

- FPN147: Mars in Anuradha Nakshatra — https://www.farfaraway.co/blog/mars-in-anuradha-nakshatra

- FPN148: Mercury in Anuradha Nakshatra — https://www.farfaraway.co/blog/mercury-in-anuradha-nakshatra

- FPN149: Jupiter in Anuradha Nakshatra — https://www.farfaraway.co/blog/jupiter-in-anuradha-nakshatra

- FPN150: Venus in Anuradha Nakshatra — https://www.farfaraway.co/blog/venus-in-anuradha-nakshatra

- FPN151: Saturn in Anuradha Nakshatra — https://www.farfaraway.co/blog/saturn-in-anuradha-nakshatra

- FPN152: Rahu in Anuradha Nakshatra — https://www.farfaraway.co/blog/rahu-in-anuradha-nakshatra

- FPN153: Ketu in Anuradha Nakshatra — https://www.farfaraway.co/blog/ketu-in-anuradha-nakshatra

- FPN154: Moon in Jyeshtha Nakshatra — https://www.farfaraway.co/blog/moon-in-jyeshtha-nakshatra

- FPN155: Sun in Jyeshtha Nakshatra — https://www.farfaraway.co/blog/sun-in-jyeshtha-nakshatra

- FPN156: Mars in Jyeshtha Nakshatra — https://www.farfaraway.co/blog/mars-in-jyeshtha-nakshatra

- FPN157: Mercury in Jyeshtha Nakshatra — https://www.farfaraway.co/blog/mercury-in-jyeshtha-nakshatra

- FPN158: Jupiter in Jyeshtha Nakshatra — https://www.farfaraway.co/blog/jupiter-in-jyeshtha-nakshatra

- FPN159: Venus in Jyeshtha Nakshatra — https://www.farfaraway.co/blog/venus-in-jyeshtha-nakshatra

- FPN160: Saturn in Jyeshtha Nakshatra — https://www.farfaraway.co/blog/saturn-in-jyeshtha-nakshatra

- FPN161: Rahu in Jyeshtha Nakshatra — https://www.farfaraway.co/blog/rahu-in-jyeshtha-nakshatra

- FPN162: Ketu in Jyeshtha Nakshatra — https://www.farfaraway.co/blog/ketu-in-jyeshtha-nakshatra

- FPN163: Moon in Mula Nakshatra — https://www.farfaraway.co/blog/moon-in-mula-nakshatra

- FPN164: Sun in Mula Nakshatra — https://www.farfaraway.co/blog/sun-in-mula-nakshatra

- FPN165: Mars in Mula Nakshatra — https://www.farfaraway.co/blog/mars-in-mula-nakshatra

- FPN166: Mercury in Mula Nakshatra — https://www.farfaraway.co/blog/mercury-in-mula-nakshatra

- FPN167: Jupiter in Mula Nakshatra — https://www.farfaraway.co/blog/jupiter-in-mula-nakshatra

- FPN168: Venus in Mula Nakshatra — https://www.farfaraway.co/blog/venus-in-mula-nakshatra

- FPN169: Saturn in Mula Nakshatra — https://www.farfaraway.co/blog/saturn-in-mula-nakshatra

- FPN170: Rahu in Mula Nakshatra — https://www.farfaraway.co/blog/rahu-in-mula-nakshatra

- FPN171: Ketu in Mula Nakshatra — https://www.farfaraway.co/blog/ketu-in-mula-nakshatra

- FPN172: Moon in Purva Ashadha Nakshatra — https://www.farfaraway.co/blog/moon-in-purva-ashadha-nakshatra

- FPN173: Sun in Purva Ashadha Nakshatra — https://www.farfaraway.co/blog/sun-in-purva-ashadha-nakshatra

- FPN174: Mars in Purva Ashadha Nakshatra — https://www.farfaraway.co/blog/mars-in-purva-ashadha-nakshatra

- FPN175: Mercury in Purva Ashadha Nakshatra — https://www.farfaraway.co/blog/mercury-in-purva-ashadha-nakshatra

- FPN176: Jupiter in Purva Ashadha Nakshatra — https://www.farfaraway.co/blog/jupiter-in-purva-ashadha-nakshatra

- FPN177: Venus in Purva Ashadha Nakshatra — https://www.farfaraway.co/blog/venus-in-purva-ashadha-nakshatra

- FPN178: Saturn in Purva Ashadha Nakshatra — https://www.farfaraway.co/blog/saturn-in-purva-ashadha-nakshatra

- FPN179: Rahu in Purva Ashadha Nakshatra — https://www.farfaraway.co/blog/rahu-in-purva-ashadha-nakshatra

- FPN180: Ketu in Purva Ashadha Nakshatra — https://www.farfaraway.co/blog/ketu-in-purva-ashadha-nakshatra

- FPN181: Moon in Uttara Ashadha Nakshatra — https://www.farfaraway.co/blog/moon-in-uttara-ashadha-nakshatra

- FPN182: Sun in Uttara Ashadha Nakshatra — https://www.farfaraway.co/blog/sun-in-uttara-ashadha-nakshatra

- FPN183: Mars in Uttara Ashadha Nakshatra — https://www.farfaraway.co/blog/mars-in-uttara-ashadha-nakshatra

- FPN184: Mercury in Uttara Ashadha Nakshatra — https://www.farfaraway.co/blog/mercury-in-uttara-ashadha-nakshatra

- FPN185: Jupiter in Uttara Ashadha Nakshatra — https://www.farfaraway.co/blog/jupiter-in-uttara-ashadha-nakshatra

- FPN186: Venus in Uttara Ashadha Nakshatra — https://www.farfaraway.co/blog/venus-in-uttara-ashadha-nakshatra

- FPN187: Saturn in Uttara Ashadha Nakshatra — https://www.farfaraway.co/blog/saturn-in-uttara-ashadha-nakshatra

- FPN188: Rahu in Uttara Ashadha Nakshatra — https://www.farfaraway.co/blog/rahu-in-uttara-ashadha-nakshatra

- FPN189: Ketu in Uttara Ashadha Nakshatra — https://www.farfaraway.co/blog/ketu-in-uttara-ashadha-nakshatra

- FPN190: Moon in Shravana Nakshatra — https://www.farfaraway.co/blog/moon-in-shravana-nakshatra

- FPN191: Sun in Shravana Nakshatra — https://www.farfaraway.co/blog/sun-in-shravana-nakshatra

- FPN192: Mars in Shravana Nakshatra — https://www.farfaraway.co/blog/mars-in-shravana-nakshatra

- FPN193: Mercury in Shravana Nakshatra — https://www.farfaraway.co/blog/mercury-in-shravana-nakshatra

- FPN194: Jupiter in Shravana Nakshatra — https://www.farfaraway.co/blog/jupiter-in-shravana-nakshatra

- FPN195: Venus in Shravana Nakshatra — https://www.farfaraway.co/blog/venus-in-shravana-nakshatra

- FPN196: Saturn in Shravana Nakshatra — https://www.farfaraway.co/blog/saturn-in-shravana-nakshatra

- FPN197: Rahu in Shravana Nakshatra — https://www.farfaraway.co/blog/rahu-in-shravana-nakshatra

- FPN198: Ketu in Shravana Nakshatra — https://www.farfaraway.co/blog/ketu-in-shravana-nakshatra

- FPN199: Moon in Dhanishta Nakshatra — https://www.farfaraway.co/blog/moon-in-dhanishta-nakshatra

- FPN200: Sun in Dhanishta Nakshatra — https://www.farfaraway.co/blog/sun-in-dhanishta-nakshatra

- FPN201: Mars in Dhanishta Nakshatra — https://www.farfaraway.co/blog/mars-in-dhanishta-nakshatra

- FPN202: Mercury in Dhanishta Nakshatra — https://www.farfaraway.co/blog/mercury-in-dhanishta-nakshatra

- FPN203: Jupiter in Dhanishta Nakshatra — https://www.farfaraway.co/blog/jupiter-in-dhanishta-nakshatra

- FPN204: Venus in Dhanishta Nakshatra — https://www.farfaraway.co/blog/venus-in-dhanishta-nakshatra

- FPN205: Saturn in Dhanishta Nakshatra — https://www.farfaraway.co/blog/saturn-in-dhanishta-nakshatra

- FPN206: Rahu in Dhanishta Nakshatra — https://www.farfaraway.co/blog/rahu-in-dhanishta-nakshatra

- FPN207: Ketu in Dhanishta Nakshatra — https://www.farfaraway.co/blog/ketu-in-dhanishta-nakshatra

- FPN208: Moon in Shatabhisha Nakshatra — https://www.farfaraway.co/blog/moon-in-shatabhisha-nakshatra

- FPN209: Sun in Shatabhisha Nakshatra — https://www.farfaraway.co/blog/sun-in-shatabhisha-nakshatra

- FPN210: Mars in Shatabhisha Nakshatra — https://www.farfaraway.co/blog/mars-in-shatabhisha-nakshatra

- FPN211: Mercury in Shatabhisha Nakshatra — https://www.farfaraway.co/blog/mercury-in-shatabhisha-nakshatra

- FPN212: Jupiter in Shatabhisha Nakshatra — https://www.farfaraway.co/blog/jupiter-in-shatabhisha-nakshatra

- FPN213: Venus in Shatabhisha Nakshatra — https://www.farfaraway.co/blog/venus-in-shatabhisha-nakshatra

- FPN214: Saturn in Shatabhisha Nakshatra — https://www.farfaraway.co/blog/saturn-in-shatabhisha-nakshatra

- FPN215: Rahu in Shatabhisha Nakshatra — https://www.farfaraway.co/blog/rahu-in-shatabhisha-nakshatra

- FPN216: Ketu in Shatabhisha Nakshatra — https://www.farfaraway.co/blog/ketu-in-shatabhisha-nakshatra

- FPN217: Moon in Purva Bhadrapada Nakshatra — https://www.farfaraway.co/blog/moon-in-purva-bhadrapada-nakshatra

- FPN218: Sun in Purva Bhadrapada Nakshatra — https://www.farfaraway.co/blog/sun-in-purva-bhadrapada-nakshatra

- FPN219: Mars in Purva Bhadrapada Nakshatra — https://www.farfaraway.co/blog/mars-in-purva-bhadrapada-nakshatra

- FPN220: Mercury in Purva Bhadrapada Nakshatra — https://www.farfaraway.co/blog/mercury-in-purva-bhadrapada-nakshatra

- FPN221: Jupiter in Purva Bhadrapada Nakshatra — https://www.farfaraway.co/blog/jupiter-in-purva-bhadrapada-nakshatra

- FPN222: Venus in Purva Bhadrapada Nakshatra — https://www.farfaraway.co/blog/venus-in-purva-bhadrapada-nakshatra

- FPN223: Saturn in Purva Bhadrapada Nakshatra — https://www.farfaraway.co/blog/saturn-in-purva-bhadrapada-nakshatra

- FPN224: Rahu in Purva Bhadrapada Nakshatra — https://www.farfaraway.co/blog/rahu-in-purva-bhadrapada-nakshatra

- FPN225: Ketu in Purva Bhadrapada Nakshatra — https://www.farfaraway.co/blog/ketu-in-purva-bhadrapada-nakshatra

- FPN226: Moon in Uttara Bhadrapada Nakshatra — https://www.farfaraway.co/blog/moon-in-uttara-bhadrapada-nakshatra

- FPN227: Sun in Uttara Bhadrapada Nakshatra — https://www.farfaraway.co/blog/sun-in-uttara-bhadrapada-nakshatra

- FPN228: Mars in Uttara Bhadrapada Nakshatra — https://www.farfaraway.co/blog/mars-in-uttara-bhadrapada-nakshatra

- FPN229: Mercury in Uttara Bhadrapada Nakshatra — https://www.farfaraway.co/blog/mercury-in-uttara-bhadrapada-nakshatra

- FPN230: Jupiter in Uttara Bhadrapada Nakshatra — https://www.farfaraway.co/blog/jupiter-in-uttara-bhadrapada-nakshatra

- FPN231: Venus in Uttara Bhadrapada Nakshatra — https://www.farfaraway.co/blog/venus-in-uttara-bhadrapada-nakshatra

- FPN232: Saturn in Uttara Bhadrapada Nakshatra — https://www.farfaraway.co/blog/saturn-in-uttara-bhadrapada-nakshatra

- FPN233: Rahu in Uttara Bhadrapada Nakshatra — https://www.farfaraway.co/blog/rahu-in-uttara-bhadrapada-nakshatra

- FPN234: Ketu in Uttara Bhadrapada Nakshatra — https://www.farfaraway.co/blog/ketu-in-uttara-bhadrapada-nakshatra

- FPN235: Moon in Revati Nakshatra — https://www.farfaraway.co/blog/moon-in-revati-nakshatra

- FPN236: Sun in Revati Nakshatra — https://www.farfaraway.co/blog/sun-in-revati-nakshatra

- FPN237: Mars in Revati Nakshatra — https://www.farfaraway.co/blog/mars-in-revati-nakshatra

- FPN238: Mercury in Revati Nakshatra — https://www.farfaraway.co/blog/mercury-in-revati-nakshatra

- FPN239: Jupiter in Revati Nakshatra — https://www.farfaraway.co/blog/jupiter-in-revati-nakshatra

- FPN240: Venus in Revati Nakshatra — https://www.farfaraway.co/blog/venus-in-revati-nakshatra

- FPN241: Saturn in Revati Nakshatra — https://www.farfaraway.co/blog/saturn-in-revati-nakshatra

- FPN242: Rahu in Revati Nakshatra — https://www.farfaraway.co/blog/rahu-in-revati-nakshatra

- FPN243: Ketu in Revati Nakshatra — https://www.farfaraway.co/blog/ketu-in-revati-nakshatra
