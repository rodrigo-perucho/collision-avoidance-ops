# End-to-End Collision Avoidance for a Sentinel-3A Digital Twin

Both halves of real satellite collision avoidance, built with real public data:
a mini space-surveillance centre that finds close approaches in the public
catalogue, and a mini control room that receives warnings, raises the alarm at
least two days before closest approach and executes a verified avoidance
manoeuvre.

The defended satellite is a digital twin of **Sentinel-3A** (NORAD 41335,
COSPAR 2016-011A). Its orbit is real (public catalogue and Copernicus precise
orbits). Its health data (battery, fuel, temperatures, thruster) is simulated
and always labelled as such.

## Status

Nothing is claimed as done until its "done when" test is met.

| Part | What | Status |
|---|---|---|
| Base | Linux (WSL) environment, daily OMM download from CelesTrak | In progress: download running daily since 2026-12-12 |
| A | Mini control room (Yamcs, XTCE database, replayed ESA conjunction warnings, alarms, manoeuvre procedure) | Not started |
| B | Public catalogue in SQL, population analysis, Gabbard diagrams | Not started |
| C | Error of public orbits (SGP4) vs Sentinel-3 precise orbits; propagator validation | Not started (needs collected data) |
| D | Collision probability recomputed for real ESA conjunction events | Not started |
| E | 7-day conjunction screening vs the whole catalogue, cross-checked with SOCRATES | Not started |
| F | E's warnings feed A's control room; overload test and emergency drill | Not started |

## Repository layout

    base/            daily download script and scheduling notes
    common/          shared code (time, frames, I/O, plotting)
    a-control-room/
    b-catalogue/
    c-truth-test/
    d-probability/
    e-screening/
    f-link-drill/
    notes/           lesson notes (PDF)

## Data

- Orbital data comes from **CelesTrak** in **OMM/JSON** format. TLE cannot hold
  the new 6-digit catalogue numbers.
- Raw data is never committed. It lives outside the repo, under
  `~/data/two-days-ahead/`.
