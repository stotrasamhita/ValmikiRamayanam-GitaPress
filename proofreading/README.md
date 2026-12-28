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

# Proofreading round VR2 (2026-12-28)

VR1 could not see a misprint that `ValmikiRamayanam` shares, nor a half verse it had nothing to set against. This round
used the metre of every line, the proofreader's own word and metre checks against the gold texts, the lines where both
texts agree but Tokunaga's critical text differs, the half verses VR1 left out, and the sarga headings and colophons.
The lines the checks flagged were read, not every verse: a misprint that makes another real word can remain.

- `decisions-VR2.tsv`: the 64 corrections Karthik approved: 41 misprints in verses, 9 in headings and colophons, 14
  of spacing only. The misprints were looked at on the page and are printed that way.
- Looked at and left as printed: 1-28-7 सार्चिमाली (or सार्चिर्माली), 7-2-26 श्रम्यमाणेन्द्रियस्य (भ्राम्यमाण-),
  7-4-12 भुक्षिताभुक्षितैः (भुङ्क्षित-), 7-7-50 महाभ्रः (महाभ्राः), 7-95-17 निश्चयम् (a syllable short; निश्चयं वै).
