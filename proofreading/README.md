# Proofreading round VR1 (2026-12-26)

The Gita Press text compared with `ValmikiRamayanam` half verse by half verse, spelling conventions folded, with
Tokunaga's text of the critical edition as a third witness. Only differences of one or two letters are in this round.

- `round-VR1.json`: the 630 suggested corrections, in the proofreader's round format. They are suggestions; the
  decisions are made on the review page and nothing is applied until then.
  - Gita Press: conversion (202): the print is right, the decoder or `cut.py` is wrong: a vowel sign out of order
    (`च्छि्र`), `एे`, the anusvāra lost on र्ि (`महर्षि` for `महर्षिं`), long ॄ shortened by `cut.py`.
  - Gita Press: misprints (79) and doubtful (24): each one looked at on the page and printed that way.
  - ValmikiRamayanam: slips (325).
- `variants-VR1.tsv`: other small differences, not proposed as corrections: variants, spelling, spacing, and some
  unsorted ones. Karthik's rule: keep ours, list the differences.
- `scripts/`: how it was made. Kept as a record: they hold paths of the session that ran them.

Not in this round: differences of three letters or more, half verses with no counterpart, and 2-48 to 2-88 of
`ValmikiRamayanam` (1,872 of its 2,816 half verses differ there: words split apart, sandhi undone, ITRANS slips).
