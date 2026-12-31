# ValmikiRamayanam-GitaPress

The Vālmīki Rāmāyaṇa as printed by the Gita Press, Gorakhpur (seven kāṇḍas, Sanskrit text only), one
TeX file per sarga. It is kept apart from the older `ValmikiRamayanam` (renamed `ValmikiRamayanam-WikiSource`),
whose readings and verse divisions differ.

**State: two proofreading rounds applied (VR1 and VR2, 2026-12-28), then checked against the commentaries (VR3, 2026-12-29).**
The text follows the print except for the misprints corrected in them, listed in `proofreading/decisions-VR1.tsv` and
`decisions-VR2.tsv`; `decisions-VR3.tsv` lists the readings put back as printed,
and `decisions-VR4.tsv` 17 later corrections (2026-12-29, the last on 2026-12-31). The house conventions were
applied on top (`house-VR5.tsv`); the text before them, as printed, is `kandas-orig.tex` (one file; never edit it). The ornate PDF is older than the avagrahas added on 2026-12-30 and needs one more build.

- `source/`: the text decoded from the PDFs' own font encoding (not OCR), copied unchanged from
  `lipi-drishti`, branch `gitapress-text`, where the method and the PDFs' checksums are recorded.
- `scripts/cut.py`: turns `source/` into `TeX/`, `kandas.tex` and `REPORT.md`. Its header lists the
  repairs it makes. **It overwrites `TeX/`, which now holds proofreading corrections: do not run it again.**
- `scripts/fixes.tsv`: 49 verses corrected after comparing all of them with the text layer of the PDFs, read in
  its own order (`lipi-drishti`, branch `gitapress-text`, `gitapress/full/`): 38 where the decoder had put a
  line in a neighbouring verse, one it had dropped (1-1-100), ten with a wrong or undecoded letter.
- `source/` and `TeX/` were made again on 2026-12-27 with the corrected decoder (`lipi-drishti`,
  `helper-scripts/`): the anusvāra of महर्षिं, long ॄ, vowel signs in order, spaces the print makes by moving the pen.
- `scripts/added.tsv`: 5-1-154, of which the print has only the English, and the verses the print gives in a
  footnote after 6-67-142 (set without numbers).
- `scripts/padas.tsv`: how the long-metre verses are parted into four (or six) pādas where the print's line break is not
  simply a space (354 half verses: the print, and what is set). The other breaks are the print's own.
- `REPORT.md`: what is still open, and the 23 half verses that the PDFs do number on their own.
- `TeX/N-Kanda/…-sarga-NNN.tex`: 645 sargas, and three the print marks प्रक्षिप्तः
  (`…-prakshipta-N`: one after Araṇya 56, two after Uttara 59). 23,701 verses.

Each verse ends with a comment `%kanda-sarga-verse`. The Gita Press print has no
titles of sargas. Those in the headings are borrowed from the older `ValmikiRamayanam-WikiSource`, matched by the content of
each sarga since the numbers differ in 2-101 to 2-104 and from 6-88 on; `proofreading/sarga-titles.tsv` lists each title, its
number there, the 14 spellings corrected, and one title still in question (1-8). The colophons are as printed.

## Against ValmikiRamayanam (2026-12-23)

Share of verses identical letter for letter, ignoring spacing, avagraha and anusvāra/class nasal:

| Bāla | Ayodhyā | Araṇya | Kiṣkindhā | Sundara | Yuddha | Uttara | All |
|---|---|---|---|---|---|---|---|
| 87% | 52% | 92% | 96% | 96% | 96% | 44% | 79% |

In Ayodhyā much of the other text is split into words with the sandhi undone; in Uttara the verses are
divided differently. The rest is mostly single-letter differences, some of them slips on either side.
