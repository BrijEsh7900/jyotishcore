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
