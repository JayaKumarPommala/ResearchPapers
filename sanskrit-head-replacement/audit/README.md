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

Sāyaṇa, Śaṅkara and Gaṅgāsahāya each have their own page. A fourth page documents a fragment from the edition labelled Śrīdhara. Attribution of that fragment remains uncertain pending a check of the printed page. The commentary excerpts are excluded from every primary count.

Run `python3 audit/test_scan.py` from the atlas directory to check references, passage counts, Devanāgarī, cross-links and the CSV against the published reader. This consistency check does not re-fetch the editions.
