# Sources, attribution and known gaps

This file records where every fact in this repository comes from,
what each source does and does not cover, and what is knowingly
missing. Nothing here is invented: a time that is not published is
listed as `TBD`.

## License of this compilation

The compilation in this repository (the season files and the
generated JSON) is dedicated to the public domain under
**CC0 1.0 Universal** (see `LICENSE`). Anyone may copy, modify and
use it, including commercially, with no restrictions.

## Primary source: Wikipedia (CC BY-SA 4.0)

Race dates, circuits, winners, classifications and standings were
compiled from the English Wikipedia season and class articles
("1949 Grand Prix motorcycle racing season" and the per-class
championship articles), and from nowhere else for those facts.

## Session times: official Dorna timetables (facts)

Session start times are facts transcribed from official Dorna /
motogp.com timetable publications (the official timetable feed,
official programmes and racecards, and the 11 Dec 2026 announcement
of 2027 Grand Prix and Sprint start times). Coverage:

- 2023–2025: complete timetables for all rounds and classes.
- 2026: complete timetables for all rounds and classes.
- 2027: MotoGP Sprint and Grand Prix start times for all rounds;
  Moto2/Moto3 Thailand race times; everything else TBD until the
  official timetables are published.
- 2002–2022: race and qualifying start times compiled from
  Dorna's official artefacts — the session chronology appended to
  the official race classification PDFs (resources.motogp.com),
  official programmes, racecards and Time Schedule PDFs, and
  official motogp.com timetable publications. Where a round's
  complete official weekend programme survives, its free practice
  and warm-up times are compiled too. A race or qualifying session
  whose exact start is not documented in any surviving official
  artefact carries an approximate time instead, marked
  `"approx": true` in the JSON (`| Approx` in the text files):
  the approximation follows this project's Formula precedent —
  the most common local start time for the same Grand Prix, class
  and session across all compiled exact seasons, or, where the
  Grand Prix has no exact time in any compiled season, the era's
  standard Dorna slot for the class and session. Free practice
  and warm-up times are never approximated.
- Before 2002: per-session clock times were not published in a
  citable, complete form; sessions are listed by date with TBD
  times, following each era's standard weekend format.

## Known gaps

- Seasons 2020–2025: race-level data (dates, circuits, winners,
  classifications, standings) pending compilation — the Wikipedia
  API rate limit stopped the first pass on 2026-12-15. Session
  times for 2023–2025 are already compiled (above); the race data
  follows in a later pass. Nothing is published for those seasons
  until the pass completes.
