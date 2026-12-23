# ValmikiRamayanam-GitaPress

The Vālmīki Rāmāyaṇa as printed by the Gita Press, Gorakhpur (seven kāṇḍas, Sanskrit text only), one
TeX file per sarga. It is kept apart from `ValmikiRamayanam`, whose readings and verse divisions differ.

**State: first import, not proofread.** The text follows the print. The house conventions (avagraha,
consonant-final words apart, ṇatva) have not been applied, and the PDFs have not been built from it yet.

- `source/`: the text decoded from the PDFs' own font encoding (not OCR), copied unchanged from
  `lipi-drishti`, branch `gitapress-text`, where the method and the PDFs' checksums are recorded.
- `scripts/cut.py`: turns `source/` into `TeX/`, `kandas.tex` and `REPORT.md`. Its header lists the
  repairs it makes. **It overwrites `TeX/`: once proofreading has begun there, do not run it again.**
- `REPORT.md`: places the script could not settle; each needs the printed page.
- `TeX/N-Kanda/…-sarga-NNN.tex`: 645 sargas, and three the print marks प्रक्षिप्तः
  (`…-prakshipta-N`: one after Araṇya 56, two after Uttara 59). 23,699 verses.

Each verse ends with a comment `%kanda-sarga-verse`. Titles of sargas are not in the source.

## Against ValmikiRamayanam (2026-12-23)

Share of verses identical letter for letter, ignoring spacing, avagraha and anusvāra/class nasal:

| Bāla | Ayodhyā | Araṇya | Kiṣkindhā | Sundara | Yuddha | Uttara | All |
|---|---|---|---|---|---|---|---|
| 87% | 52% | 92% | 96% | 96% | 96% | 44% | 79% |

In Ayodhyā much of the other text is split into words with the sandhi undone; in Uttara the verses are
divided differently. The rest is mostly single-letter differences, some of them slips on either side.
