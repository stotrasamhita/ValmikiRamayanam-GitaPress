# Proofreading round VR1 (2026-12-26)

The Gita Press text compared with `ValmikiRamayanam` half verse by half verse, spelling conventions folded, with
Tokunaga's text of the critical edition as a third witness. Only differences of one or two letters are in this round.

- `round-VR1.json`: the 436 suggested corrections, in the proofreader's round format. They are the
  suggestions as made; line numbers and words are those before the decisions were applied.
  - Gita Press: misprints (87) and doubtful (24): each one looked at on the page and printed that way.
  - ValmikiRamayanam: slips (325).
  - The first issue also had 202 conversion rows (V0001 to V0202). On 2026-12-27 the decoder was fixed instead and
    the text made again, so they are gone; five of the words turned out to be the print's own and are in misprints.
- `decisions-VR1.tsv`: what Karthik decided for the Gita Press rows, applied to `TeX/` on 2026-12-28: 99 fixed (87
  misprints, 12 of the doubtful), 12 left as printed, and two misprints the round had missed (5-51-6, 5-33 colophon).
  The slips in `ValmikiRamayanam` were not applied: that repository is being retired.
- `variants-VR1.tsv`: other small differences, not proposed as corrections: variants, spelling, spacing, and some
  unsorted ones. Karthik's rule: keep ours, list the differences.
- `scripts/`: how it was made. Kept as a record: they hold paths of the session that ran them.

Not in this round: differences of three letters or more, half verses with no counterpart, and 2-48 to 2-88 of
`ValmikiRamayanam` (1,872 of its 2,816 half verses differ there: words split apart, sandhi undone, ITRANS slips).
