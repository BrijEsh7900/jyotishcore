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
