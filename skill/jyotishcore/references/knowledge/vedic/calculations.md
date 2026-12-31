# Vedic mathematical specifications
Sources: BPHS; Rao textbook Ch 2–3, 6–10, 16; R02/R03/R06/R07. Definitions are mathematical; positions require external ephemeris.

Normalize norm(x)=((x mod 360)+360) mod 360. Sidereal λ=norm(tropical λ−ayanamsa); do not subtract twice. For λ, zero-based s=floor(λ/30), d=λ−30s. Whole-sign house = ((s−asc_s) mod 12 +12) mod12 +1. Nakshatra n=floor(λ/(40/3)), pada=floor((λ−n×40/3)/(10/3))+1. Ketu=norm(Rahu+180); true/mean nodes are different. Retrograde based on computed motion. Shortest separation=min(norm(a−b),norm(b−a)). Calculate full precision then round display.

Parashari sign-count graha drishti: all classical seven planets aspect 7th; Mars also 4th/8th, Jupiter 5th/9th, Saturn 3rd/10th. Offset k−1 from source sign. Node aspects vary, do not assume. Jaimini sign aspects and Western degree aspects are separate.

Panchanga: elongation E=norm(Moon−Sun), tithi=floor(E/12)+1, 1–15 waxing and 16–30 waning, count within paksha. Karana half-tithi index=floor(E/6); use verified 60-position names sequence. Nitya yoga index=floor(norm(Sun+Moon)/(40/3))+1; use verified 27-name list. Birth instant ≠ sunrise calendar-day tithi; compute sunrise separately. Civil weekday versus sunrise-day convention must be labeled.

Shadbala: positional Sthana, directional Dig, temporal Kala, motion Cheshta, natural Naisargika, aspect Drik. Do not label simplified dignity scoring as Shadbala. Ashtakavarga requires validated contribution tables, BAV/SAV and reduction conventions. Arudha, upapada, combustion, planetary war and bhava chalit need exact source-specific rules, not fabricated values. Full advanced numeric implementations remain unverified.
