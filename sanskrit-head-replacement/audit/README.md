# Passage verification

[Open the study](https://jayakumarpommala.github.io/ResearchPapers/sanskrit-head-replacement/index.html#overview) · [One row per unit](verified.csv) · [Primary passages](../README.md)

25 passages · 54 Sanskrit units · 14 works. The Purāṇic subset contains 17 passages and 41 verses from 8 works.

Each passage describes putting a head onto a body. Some passages specify a different head, others restore the original, and one leaves the identity of the head open. A passage may span several verses. Retellings and quotations count as separate passages.

Each row gives the original unit, the chapter or edition link and the act described by the complete selection. Adjacent verses can supply the actor, object or result. The phrase field belongs to the passage as a whole. The edition notes preserve difficult readings. Word breaks, verse punctuation and number formatting may be regularized. The reader displays Devanāgarī even where the linked electronic edition uses another script.

The primary selections were compared with the cited Sanskrit chapters. The GRETIL line links on the Kathāsaritsāgara point to the two lines of each verse. The Bhagavata references 4.7.8 and 4.7.9 are now one passage. The Śiva account of Gaṇeśa includes verse 49 with verses 50–51. The reader redirects the previous links for those units.

## Five readings that do not establish an additional fitting

### [Vāyu Purāṇa · Uttarārdha 35.143](https://sa.wikisource.org/wiki/वायुपुराणम्/उत्तरार्धम्/अध्यायः_३५)

> समानीय ततः काये

Bhṛgu brings the head to the body and takes water. The passage lacks the explicit joining word found in Brahmāṇḍa 2.72.144.

### [Liṅga Purāṇa 1.100.44–47](https://sa.wikisource.org/wiki/लिङ्गपुराणम्_-_पूर्वभागः/अध्यायः_१००)

> शिरसा

The list reports the restoration of heads. Bhava fashions a face for Dakṣa with a head. The lines do not explicitly place or join a head to the torso.

### [Śiva Purāṇa 7.1.23.37](https://www.wisdomlib.org/hinduism/book/shiva-purana-sanskrit/d/doc1960607.html)

> जरच्छागमुखं मुखम्

Brahmā makes Dakṣa’s face like that of an old goat. This verse leaves the act of fitting a head unstated.

### [Brahmavaivarta Purāṇa 3.12.17–18](https://sa.wikisource.org/wiki/ब्रह्मवैवर्तपुराणम्/खण्डः_३_%28गणपतिखण्डः%29/अध्यायः_१२)

> मुण्डातुण्डं पृथक्कृत्य

The reading for the part removed from another elephant is difficult. A second complete head replacement cannot be inferred from this wording alone. Compare the explicit reference to a dead elephant’s head in Lakṣmīnārāyaṇa 1.104.41–42.

### [Bhaviṣya Purāṇa 3.4.12.99–100](https://sa.wikisource.org/wiki/भविष्यपुराणम्_/तृतीय_पर्व_चतुर्थ_भागः/अध्यायः_१२)

> कर्कटस्य तदा शिरः

The first half of 99 places the elephant’s head on the child. A new clause about a crab begins in the second half. The receiving body is unclear, so the clause adds no further case.

## Limits

The review covers the linked digital Sanskrit editions. It does not establish a complete census of manuscripts or recensions. A narrative can identify an actor or describe a result without documenting a medical technique.

Sāyaṇa, Śaṅkara and Gaṅgāsahāya each have their own page. A fourth page documents a fragment from the edition labelled Śrīdhara. Attribution of that fragment remains uncertain pending a check of the printed page. Two further pages separate Cakrapāṇidatta’s direct explanations of Caraka from Śivadāsa Sena’s general vocabulary. The commentary excerpts are excluded from every primary count.

Run `python3 audit/test_scan.py` from the atlas directory to check references, passage counts, Devanāgarī, cross-links and the CSV against the published reader. This consistency check does not re-fetch the editions.

## Supplemental study of मृतसञ्जीवनी

[Findings](https://jayakumarpommala.github.io/ResearchPapers/sanskrit-head-replacement/index.html#findings-revival) · [Chapter register](revival.csv) · [Search script](revival.py)

The complete GRETIL ranges Agni 278–291 and Garuḍa 1.142–204 include 77 chapters. Agni 278–285 introduces the question and contains the four numbered matches. The following chapters include veterinary teaching by several speakers. Garuḍa 1.146–174 contains Dhanvantari’s diagnostic and therapeutic teaching. The adjacent chapters establish the frame and later changes of speaker. No new head fitting qualified for the primary register.

The chapter rows give local verse numbers for lexical matches. They include false positives. An empty field means no match for the recorded patterns. The narrower union search returns Agni 291.30 and Garuḍa 1.171.11, both concerning fractures. The broader action search also finds ordinary joints, mixtures, wounds and unrelated word fragments. The proximity column marks head or neck candidates with an action or revival match within two numbered units on either side. It includes adjacent chapters within each work. A second pass reads the relevant context to determine the object of each action.

The 2,639 base numbers combine 552 in Agni and 2,087 in Garuḍa. These are reference counts. The script retains both copies of Garuḍa 1.160.1 under the same label and searches the extra line pair 1.168.25*1 separately. It counts the base number 25 once. The compound field covers numbered verses. The Agni 284 heading and closing formula are repetitions outside that count.

### Reproduction

Use Python 3 and the [pinned XML mirror](https://github.com/mmehner/gretil-corpus-tei/tree/bf1ec8ec247fe59ae4fa48388e4f7cab59353016). Save the raw [Agni XML](https://raw.githubusercontent.com/mmehner/gretil-corpus-tei/bf1ec8ec247fe59ae4fa48388e4f7cab59353016/sa_agnipurANa.xml) and [Garuḍa XML](https://raw.githubusercontent.com/mmehner/gretil-corpus-tei/bf1ec8ec247fe59ae4fa48388e4f7cab59353016/sa_garuDapurANa.xml) without line-ending changes in a directory named `sources` in the atlas directory.

```sh
python3 audit/revival.py sources --context > rebuilt.csv 2> candidates.txt
diff -u audit/revival.csv rebuilt.csv
python3 audit/test_scan.py
```

The script checks the two source blob identifiers, chapter boundaries and continuity of base verse labels. Its search uses the XML transcription with markup, spaces and punctuation removed. The optional context output is for local inspection. Candidate detection cannot decide whether an episode occurred. The website supplies selected complete Devanāgarī units, English editorial readings and separate links to the sources. No Sanskrit commentary specific to these selections was verified.

GRETIL credits Jun Takashima for [Agni](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm) based on Rajendralal Mitra, and SANSKNET for [Garuḍa](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_garuDapurANa.htm) based on the Veṅkaṭeśvara Steam Press edition or a reprint. The source transcriptions carry [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The displayed readings follow the linked Sanskrit Wikisource chapters with light punctuation and spacing normalization.

## Medical Saṃhitās

[Read the comparison](https://jayakumarpommala.github.io/ResearchPapers/sanskrit-head-replacement/index.html#findings-samhitas) · [Search register](samhitas.csv) · [Script](samhitas.py)

The register gives candidate locations for every file searched. Each result is a label within its file, with the fourth witness using chapter and physical line. References follow the electronic sources, including their spelling, duplicate numbers and gaps. An empty field only records the absence of a pattern.

| Sanskrit source | Digital scope | Blocks or lines with मृतसञ्जीव or मृतसंजीव |
| --- | --- | --- |
| Caraka, 1981, via SARIT | 120 files, 10,896 base blocks | Cikitsā 23.37, 58, 60 |
| Bhela, 1977, via SARIT | 8 files, 2,973 base blocks | None |
| Kāśyapa, Vṛddhajīvakīya, via Vedic Reserve | 8 files, 5,002 base blocks | None |
| Kāśyapa, snakebite work, 1933 | Chapters 1–13, 1,902 lines | 8 at lines 2219, 2225 and 2230, 10 at 2735 |

In the first three sources the scanner reads only blocks marked मूलम्. For the fourth it reads Devanāgarī-bearing lines within the chapter boundaries, dropping standalone footnotes. Headings, inline variants and some editorial matter remain in those lines. Printed counters, spacing, verse punctuation and inline footnotes have been regularized for display. Excerpts preserve doubtful readings and identify the second edition at Caraka 23.58–60. Caraka and Bhela excerpts via SARIT and Pramāṇa are shared under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).

The search ignores punctuation, spaces and digits. It normalizes the irregular स्ंजीव at 23.58 for matching. The name and closing label in 23.60 count once. Agni comparisons include the ordered syllables and three ingredient strings in 286.21–22. The script also checks those strings and the revival compound across unit boundaries in each file. It does not infer botanical identities or reconstruct missing text.

Head terms and action stems can occur up to two units apart in the same file. Nearby terms include false positives such as the plant शिरीष and applications to the head. Mortality matches include unrelated compounds with अमृत and स्मृति. The decisive evidence is the described action in context. Head restoration in Caraka 1.4.41 and the scalp site in 23.65–67 were checked separately. An absent digital match does not exclude a lost passage or variant.

The commentary pages link to individual source passages. [Cakrapāṇidatta](../commentaries/cakrapani.md) directly discusses the Caraka passages. [Śivadāsa Sena](../commentaries/sivadasa.md) is cited only for terminology. No direct Sanskrit gloss for the selected Bhela or Kāśyapa passages was verified.

### Repeat the search

From the study directory use a [kalpAntaram checkout](https://github.com/vishvAsa/kalpAntaram/tree/09af89d8bc885e521ee0c1cd199cf02c1ff9881e) containing the pinned revision and its AyurvedaH files. Python 3 and Git are sufficient. The optional context log includes snippets of every match for review.

```sh
python3 audit/samhitas.py /path/to/kalpAntaram --context > /tmp/samhitas.csv 2> /tmp/samhitas-context.tsv
diff -u audit/samhitas.csv /tmp/samhitas.csv
python3 audit/test_scan.py
```

## Suśruta and the history of surgery

[Findings](https://jayakumarpommala.github.io/ResearchPapers/sanskrit-head-replacement/index.html#findings-susruta) present one complete prose unit and eight numbered verses as supplementary readings. The first is also quoted on the earlier comparison page. No primary selection or surgical case was added.

| Passage | Source | What the text identifies |
| --- | --- | --- |
| Sūtrasthāna 1.17 | [Chapter](https://ayanaayurveda.com/learn/classical-texts/sushruta-samhita/sutrasthanam/vedotpattyadhyayah/) | The Aśvins join Yajña’s head. |
| Sūtrasthāna 16.27–31 | [Chapter](https://ayanaayurveda.com/learn/classical-texts/sushruta-samhita/sutrasthanam/karnavyadhabandhavidhyadhyayah/) · [Parallel text](https://github.com/vishvAsa/kalpAntaram/blob/09af89d8bc885e521ee0c1cd199cf02c1ff9881e/AyurvedaH/sushruta-saMhitA/sarva-prastutiH/01_sUtrasthAnam/16.md?plain=1#L686-L756) | Cheek tissue provides the material for a nasal repair. |
| Cikitsāsthāna 2.31–33 | [Chapter](https://ayanaayurveda.com/learn/classical-texts/sushruta-samhita/cikitsasthanam/sadyovranacikitsitam/) · [Parallel text](https://github.com/vishvAsa/kalpAntaram/blob/09af89d8bc885e521ee0c1cd199cf02c1ff9881e/AyurvedaH/sushruta-saMhitA/sarva-prastutiH/04_chikitsAsthAnam/02.md?plain=1#L604-L641) | An ear and the back of the neck occur in consecutive verses. |

Display readings follow the Ayana Ayurveda chapters, including प्रतिसन्दधीत, प्रोन्नम्य, सञ्छाद्य, तैलेन and सर्पिषा where the SARIT transcription differs. The parallel text via Pramāṇa carries [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Spacing, punctuation and numerals were regularized. The separate [Nibandhasaṅgraha page](../commentaries/dalhana.md) identifies each gloss by the verse it explains. The grouping of 2.31–33 under one comment must not obscure the change of subject from the ear to the neck.

For comparison see the [history of nasal reconstruction](https://pubmed.ncbi.nlm.nih.gov/34074876/), the [review of ophthalmic surgery](https://www.aao.org/lifetime-engaged-ophthalmologist/perspective/article/sushruta) and the original reports linked from the six surgical findings. The [antidote protocol](https://journaljpri.com/index.php/JPRI/article/view/2945) cites Caraka 23 in its [references](https://journaljpri.com/index.php/JPRI/article/download/2945/5899/4656#page=10). It is a proposal for a poisoning study. No completed outcome data were verified for that protocol.

## Suśruta’s Yuga · 30 December 2026

[Findings](https://jayakumarpommala.github.io/ResearchPapers/sanskrit-head-replacement/index.html#findings-yuga) · [Chronology register](yuga.csv) · [Readings and notes](https://jayakumarpommala.github.io/ResearchPapers/sanskrit-head-replacement/index.html#findings-yuga/sources)

The supplementary register has 78 numbered units. The original 75 entries are retained. Sūtrasthāna 6.9, Nidānasthāna 7.3 and Kalpasthāna 1.3 complete the comparison of calendar usage and teaching lineage. Each row contains the topic, reference, Devanāgarī, an English rendering and the source. Its coverage includes a second use of Bhāgavata 9.16.20 for context. No new head-fitting event is counted. Punctuation, spacing and verse numerals have been regularized. The reference column preserves the source chapter. Verse 18 in Caraka Sūtra 1 is joined across an intervening commentary block. The Kūrma 52.9 entry follows the grouping of lines in the linked transcription.

The key reading is in the Hārīta appendix, after the conclusion of Śārīrasthāna, at [printed p. 346](https://vedicreserve.miu.edu/harita/shashtham_sharira_sthanam.pdf#page=8). The [mirror](https://www.planetayurveda.com/ayurveda-ebooks/shashtham-sharira-sthanam.pdf#page=8) was byte-identical when checked. The printed reading takes precedence over differences in search extracts. The appendix's age attribution supplies no ordinal and cannot independently date composition.

The medical narrative, royal genealogies and compiler lists are assessed separately. Mahābhārata 13.8.25 in the Wikisource text specifies the priest’s parentage. The Ambuda parallel in 13.31 does not give that wording. The two passages are not counted as independent historical events. The Viṣṇu, Kūrma and Devībhāgavata lists are kept distinct. A genealogical inference is not treated as a dated statement.

The [Bhānumatī](../commentaries/bhanumati.md) starts on printed p. 1, PDF p. 71. The separate [introduction](../references/sen.html) is on printed p. 5, PDF p. 13. The [two dictionary entries](../references/sabdakalpadruma.html) are later identifications. None of these excerpts enters the CSV of primary chronology passages.

## Root-text check

A literal search of the root text across all 186 chapters of e-Suśruta found the phrase युगम् इति in Sūtrasthāna 6 and the compound विश्वामित्रसुत in Cikitsāsthāna 2 and Uttaratantra 66. The seven age terms listed in the audit returned no matches. The result is limited to this edition and these spellings.

[Source description](https://sushrutaproject.github.io/eTexts/eSushruta/about/) · [TEI file](https://sushrutaproject.github.io/eTexts/eSushruta/assets/tei/susrutasamhita-full.xml) · [Search script](susruta_yuga.py) · [All passages](../SUSRUTA.md)

The check uses the 1938-based e-Suśruta edition. It selects only the root-text blocks and excludes variant notes, labels and page markers. The six sections contain 46, 16, 10, 40, 8 and 66 chapters. The script verifies the edition checksum, normalizes Unicode and spacing, and searches the edition’s romanized text. The table gives the corresponding Sanskrit forms in Devanāgarī.

| Literal strings or stems | Matching chapters |
| --- | --- |
| द्वापर, त्रेता, कलियुग, कृतयुग, महायुग, चतुर्युग, मन्वन्तर | None in the selected text |
| युगम् इति | Sūtrasthāna 6, at 6.9 |
| विश्वामित्रसुत | Cikitsāsthāna 2 and Uttaratantra 66 |

Other forms, indirect allusions and other recensions may differ. The explicit attribution to Dvāpara in this register comes from Hārīta’s appendix. That work is outside the Suśruta root-text scan.

Run the check from this directory with <code>python3 susruta_yuga.py</code>, or give the saved TEI file as the first argument for an offline check.
