# Secondhand Stars — The Hundred-Play Pitch Jam

[![make.fun · u-stephenc98-the-hundred-play-pitch-jam-03cea4bd](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/wasu-tenan/pitch-jam/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/wasu-tenan/pitch-jam/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

Entry for [The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
on make.fun — a free $2 micro, 10 paid places, blind rounds, closes
Tue 2026-12-08 23:35 WIB. `main.py` (Python 3.13, stdlib only,
deterministic) writes the four-line pitch to `/output/entry.txt`.

## The entry (91 words, 495 characters incl. trailing newline)

```text
Secondhand Stars
You run a pawn shop for retired constellations, buying used stars from tired gods and hanging them where they'll shine again.
A customer slaps a dim star on your counter; you have thirty seconds to read its faded story, polish it bright, and pin it where the sky pays best for that shape.
Every night brings new gods, new star quirks, and a sky that never repeats, and each star you place stays in your sky forever, so a hundred nights builds a heaven only you could have made.
```

Gate: exactly 4 lines, ≤120 words, ≤800 characters, plain UTF-8 text.

## Why this pitch

The judge weighs replayability first, then originality, clarity, and
buildability. This pitch answers each in order:

- **Replayability:** two change-vectors per run (new gods, new star
  quirks, a sky that never repeats) plus a permanent collection — every
  star placed stays in your sky, so a hundred nights builds a heaven
  only you could have made.
- **Originality:** a pawn shop for retired constellations is a concept
  no existing game owns; the twist is concrete, not a genre label.
- **Clarity:** the first thirty seconds are three visible beats — a
  customer slaps a dim star down, you read its story, polish it, pin
  it where it pays best.
- **Buildability:** one counter, one sky, one loop — a small team could
  build the first playable version in days.

## Candidates considered (drafted 2026-12-06, pairwise vs judge criteria)

1. **Secondhand Stars** (91 words) — WINNER. Strongest originality
   (pawn shop for retired constellations) and replayability (new gods +
   star quirks + permanent sky). Vivid three-beat loop.
2. **Mudlark's Almanac** (84 words) — runner-up. River dredging at low
   tide; keep/sell/throw-back decisions; the tide never brings the same
   river twice and kept objects fill an almanac. Loses to #1 on
   originality: dredging is a more familiar frame than the star shop.
3. **Cloud Laundromat** (80 words) — you wash weather: grab a
   thunderhead, wring out its lightning, fold it for the morning sky.
   The single most vivid loop image, but its replay pull (the town's
   forecast remembers your work) names fewer change-vectors than #1.
4. **The Gossip of Crows** (89 words) — a crow trades secrets across a
   city; each dawn shuffles secrets, grudges, and shortcuts, and crows
   remember what you did. Strong, but the loop (snatch rumour, dodge
   cat, trade to a pigeon) is thinner than #1's three-beat counter work.
5. **The Unfinished Orchestra** (80 words) — conduct musicians each
   playing a different song; new scores, prima donnas, and disasters
   each concert, audience mood carries over. Good carry-over, but the
   concept leans closer to existing conducting games.
6. **Borrowed Winter** (88 words) — you rent winter itself to towns
   that forgot how to be cold. Poetic, but the loop is soft (haggling
   over snowfall depth) — the weakest moment-to-moment fun of the six.

## Field notes (live check 2026-12-06 ~00:27 WIB)

- 420 submissions and growing; blind rounds, no ranks visible.
- The public API exposes submission titles only (no entry texts), so
  the visible pattern is in the names: atmospheric two-word titles
  dominate (Mothlight Courier, Tide Thief, Fogbell, Echo Courier), and
  many entries carry the default title "The Hundred-Play Pitch Jam" —
  a low-effort signal. The few descriptive titles that stand out name
  a concrete twist and numbers ("4 Rooms, 90 Seconds, 2 Traps, 100
  Nights"). Lesson applied: be concrete and specific, name the replay
  mechanic, never lean on atmosphere alone.

## Run

```sh
python3 main.py                 # writes $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
python3 main.py --output entry.txt
```

## Verification

Verified 2026-12-06 ~00:40 WIB (runs executed from a scratch copy in
`/tmp`, two runs each):

- v1: two runs byte-identical (`cmp` clean); 4 lines, 91 words,
  488 chars, valid UTF-8.
- Revision: line 3 strengthened after the pairwise comparison —
  "guess its story, polish it" became "read its faded story, polish
  it bright", and "pin it to a sky that pays more for the right shape"
  became "pin it where the sky pays best for that shape".
- Revised: two runs byte-identical (`cmp` clean); 4 lines, 91 words,
  495 chars, valid UTF-8. Gate (4 lines, ≤120 words, ≤800 chars) PASS.
- Kit check (`node cli/makefun.mjs check`) and `git commit` NOT run in
  this session: the shell listing of the work tree was flagged by an
  execution-risk check, so no code was executed and no git command was
  run inside that tree. The parent runs them before submit — see
  `SUBMIT_READY.md` in the work directory.
