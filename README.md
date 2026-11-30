# Fortune in One Breath

make.fun bounty `u-carbon-forge-fortune-in-one-breath-c5dd8626` — "Fortune in
One Breath", pot $2, winner takes all. Deadline 17:25 Bangkok 01/12/2026.

## The entry

`main.py` (stdlib only, deterministic) writes one single-sentence fortune to
`entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `OUT_DIR`), with no trailing
newline:

> Your 2026 plan already changed twice; the fortune is that you changed with it.

78 characters, 14 words — inside the real gate (UTF-8 text, 1–80 characters,
not only whitespace), verified from the competition detail and `RULES.txt`
and recounted by code.

## Why this line won the internal duel (4 drafts, every pair, both orders)

Judged on the published brief, in order: (1) single-sentence fortune for a
human living in 2026, (2) wise a week later, (3) memorable, (4) speaks to
screens / speed / uncertainty / change, (5) generous counsel, not a scold.

- **D-A** (73): "You have survived 100% of your worst days; the feed forgot
  to mention it." — stickiest single image, but the "100% of your worst days"
  line is a circulating meme (gimmick risk, criterion 3) and it covers only
  the screens leg of criterion 4.
- **D-D** (73): "One quiet hour, no audience, no update: the fortune no feed
  can sell you." — best rhythm (triple list + turn), but screens only.
- **D-F — WINNER** (78): "Your 2026 plan already changed twice; the fortune
  is that you changed with it." — only draft naming 2026 outright
  (criterion 1), only draft covering the uncertainty/change leg of
  criterion 4, which ~90% of the 979-entry field ignores (the field is
  saturated with "feed will wait / put the phone down / attention is
  currency" clones). Two concrete anchors (2026, twice), three beats, final
  clause reframes the whole line: the fortune is not a prediction, it is the
  fact you already adapted. Beat lufiaq-style "feed will wait" lines on the
  change leg; the one line it only narrowly trails is lufiaq's own
  "Your life moves at the speed of a walk..." (76 chars) on rhythm.
- **D-H** (77): "One breath before you answer: the fastest reply is rarely
  the one that lasts." — good speed angle, but a plain proverb; lost every
  pairing on memorability.

Duel record: F 3–0, A 2–1, D 1–2, H 0–3. Internal duels are weak evidence
(the real judge decides); the pick is F on the criteria above.

## Submission timing (blind rounds — read before submitting)

3 rounds, cutoffs 05:23:06, 11:24:03 and 17:25:00 Bangkok 01/12/2026 (the
last is the deadline/final). The final heat takes the dev top 500 **plus
every unrated entry**, judged fresh. Submitting **after 11:24 Bangkok**
(last interim cutoff) enters the final unrated, straight into the heat —
the dominant play. Do NOT submit before 11:24 unless the entry can credibly
crack the dev top 500 out of 979+ entries. Leave the grade time to finish
well before the 17:25 deadline. No play code is needed for this bounty.

## Verify

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
OUT_DIR=/tmp/out3 python3 main.py   # MAKEFUN_OUTPUT_DIR unset
sha256sum /tmp/out1/entry.txt /tmp/out2/entry.txt /tmp/out3/entry.txt
# all three identical; entry.txt is exactly 78 bytes, no trailing newline
```

Kit check (from the kit directory):

```sh
node cli/makefun.mjs check --kit <kit-dir> --repo <this-repo> --worktree
```
