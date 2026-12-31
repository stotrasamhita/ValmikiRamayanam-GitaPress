# Proofreading round VR1 (2026-12-26)

The Gita Press text compared with `ValmikiRamayanam` half verse by half verse, spelling conventions folded, with
Tokunaga's text of the critical edition as a third witness. Only differences of one or two letters are in this round.

- `round-VR1.json`: the 436 suggested corrections, in the proofreader's round format. They are the
  suggestions as made; line numbers and words are those before the decisions were applied.
  - Gita Press: misprints (87) and doubtful (24): each one looked at on the page and printed that way.
  - ValmikiRamayanam: slips (325).
  - The first issue also had 202 conversion rows (V0001 to V0202). On 2026-12-27 the decoder was fixed instead and
    the text made again, so they are gone; five of the words turned out to be the print's own and are in misprints.
- `decisions-VR1.tsv`: what Karthik decided for the Gita Press rows, applied to `TeX/` on 2026-12-28 (16 were put back in VR3): 99 fixed (87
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

- `decisions-VR2.tsv`: the corrections Karthik approved: 37 misprints in verses, 9 in headings and colophons, 14 of
  spacing only; and six readings first corrected, then put back (next section). The misprints were looked at on the
  page and are printed that way.

## The commentaries (2026-12-29)

Gita Press mostly follows the text of the Tilaka. A reading that differs from the critical text, or from the southern
text of Govindarāja, is therefore not a misprint if the Tilaka has it. The doubtful readings of VR2 were read in the
edition with three commentaries (Tilaka, Śiromaṇi, Bhūṣaṇa; scans `srv-1-bk` to `srv-7-uk` at archive.org), whose
footnotes give the readings of Govindarāja (गो.) and the Śiromaṇi (रा.), and set against Gita Press's own English.
The rule: **a word is a misprint only if none of the commentaries' texts has it, or if Gita Press's own translation
renders a different word.**

- Put back as printed:
  - 1-21-15 सूतेऽस्त्राणि शस्त्राणि. Tilaka: ते सूते सुवाते इत्यर्थः. सुवाते is the reading of the other two.
  - 3-41-12 भुज्यन्ते. Tilaka: भुज्यन्ते स्वसमतया स्थाप्यन्ते; Śiromaṇi: भुज्यन्ते दुःखानीति शेषः (English: "reap
    suffering"). भज्यन्ते is Govindarāja's.
  - 6-82-25 जुहवेन्द्रजित्. All three gloss it: जुहव जुहाव.
- Corrected differently:
  - 7-1-41 पाप्रच्छतश्चास्य (Tilaka), without तत्. Govindarāja has तत्पृच्छतश्चास्य; the print joined the two, a syllable
    too many. English: "exceedingly inquisitive". Also वराश्च लब्धाः for the print's वरांश्च लब्धाः.
  - 7-4-12 भुङ्क्षिताभुङ्क्षितैः. Tilaka: बुभुक्षिताबुभुक्षितैरित्यस्य स्थाने … आर्षमभ्यासलोपानुस्वाराभ्याम्.
- Correction kept: 1-77-14 सहिता (Govindarāja, Śiromaṇi; Tilaka मुदिता), 6-4-120 प्रवल्गन्तम् (Govindarāja; Tilaka
  प्रलपन्तम्; English "dancing"), 6-36-6 परुषाण्युक्तः (before पर-; उक्तो goes with the Tilaka's मम).
- Left as printed: 1-28-7 सार्चिमाली (Tilaka: सार्चिमाल्यादयः), 7-2-26 श्रम्यमाण- (Govindarāja; Tilaka श्राम्यमाण-),
  7-7-50 महाभ्रः (Tilaka, Śiromaṇi), 7-95-17 निश्चयम् (Tilaka; a syllable short there too; Govindarāja निश्चयं वै).

The other verse corrections of VR1 and VR2 (133) were then read against the same edition (round VR3). In 19 the
commentaries' texts have the printed word too, so on Karthik's decision the print was put back: `decisions-VR3.tsv`, with the
evidence. Their rows in the VR1 and VR2 lists now say "keep the print". 7-21-17 stays रूक्षांश्च, the usual spelling, though that
edition prints रुक्षांश्च like Gita Press. 7-23-52 stays वृथा: the Tilaka text has यथा, but Gita Press translates "in vain". Not
seen in that edition, but plain slips: 2-18-14 मातृणां, 4-67-22 प्वलमानः.

# Proofreading round VR4 (2026-12-29)

The proofreader's word and metre checks were run again on the corrected text and showed nothing new. Its corpus checks were
run on the Rāmāyaṇa for the first time: near-miss words (`neardup.py`), moved letters, run-together words, doubled words, case
endings, sandhi, repha, class nasals and unsplit consonant-final words. `decisions-VR4.tsv` lists the 16 corrections Karthik
approved (the last two found by the house-style check): 5 misprints, looked at on the Gita Press page and in the commentary edition (2-70-30 on the page only); 7 of spacing; 1 avagraha; 3 of sandhi. A 17th, 5-51-39 सर्वाँल्लोकान्, was added on 2026-12-31.

- `neardup.py` skips a word that occurs more than twice in the texts, and no check sees a wrong word that is itself a good
  word and fits the metre. `metrefix.py` and `metrerepair.py` were not run.
- Looked wrong but right: 4-24-18 अंहो ("sin"), 6-67-171 हिमवत् प्रकाशं (English "like the Himālaya"; the commentary edition
  has हि महत्प्रकाशं), 3-66-11 नेत्रौ (Tilaka).

# House conventions, VR5 (2026-12-29)

The text as Gita Press prints it, with only the misprints corrected, is `kandas-orig.tex` (commit `4835de0`); never edit it. The house
conventions were applied on top of it, by rule, on Karthik's decision. `house-VR5.tsv` has one row for each change:

- class nasal inside a word, 3,500 (लङ्का, सङ्ख्ये, किञ्चित्, सन्न्यस्य); संज्ञा keeps its anusvāra;
- avagraha, 2,118 words (वाऽपि, चाऽऽत्मानं, जगामाऽऽश्रमं): 436 by rule on 2026-12-29, the other 1,682 on 2026-12-30 from a list of every
  word whose long ā could hide a second word, each read as a word and, where unclear, in its verse. ā+a is ाऽ; a+ā and ā+ā are ाऽऽ;
  a+a (चापि, तत्राहम्) and compounds (यथागतम्, सिद्धाश्रमः) are left unmarked;
- visarga, 3: सर्गः॥ for सर्ग॥ in the closing lines of 5.15, 6.49 and 6.109;
- words written apart, 179: consonant-final ones (तद् वाक्यं), and three wrong joins on Karthik's decision, 2026-12-30: तदा सुखम् (2-12-3),
  आगच्छ सम्भ्रमात् (4-25-17), मनसा दर्शयन् (5-43-2);
- -न् before श, 31: -ञ्श- became -न् श-; -ञ्छ- stays;
- rare spellings, 8: मूर्च्छित, शूर्पणखा, कोसल, गर्धिन्.

Kept as printed: निःस्वन, निःश्वस्य, दुःसह; बद्ध्य/युद्ध्य; हनुमान्/हनूमान्; कैकयी/कैकेयी. Not changed, after reading: तदागच्छ (तद् आगच्छ),
सायं "evening", तदाश्रमे, तत्तोयविक्लेदं. `proof.py style` still lists about 210 places; they are its wrong suggestions
(निर् यान्तं, मुनेऽस्तु), so never run it here with `--apply all`. A comparison that ignores these spellings finds the two texts identical.

**Avagraha left unmarked, for Karthik to decide** (the split is open, or it may be one word): 1.26 and 1.59 (तदाश्रमपदं, तदाज्ञया), 2.3 and 2.5 सहासीनाः,
2.14 तथानन्दं, 2.32 तदाशिषः, 2.36 माहिते, 2.74 कौसल्यायात्मसम्भवम्, 2.82 कोट्यापरान्ताः, 2.116 चायुक्तं, 2.118 तदानम्य, 4.65 तदासीन्मे, 5.7 जात्यानुरूपाः,
5.27 तदाख्यातुं, 5.38 तवाविशम्, 5.57 मुदिता वानराभवन्, 6.67 तदापतन्तं (twice), 6.111 तदागतम्, 7.34 पर्वतेन्द्रापि, 7.56 तदाविशत्,
7.76 and 7.78 तदाभरणमुत्तमम्.
