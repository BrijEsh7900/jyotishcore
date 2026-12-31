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
