# Six-issue diagnostic investigation — v0.3

**Scope frozen:** no BCE/CE epoch, no astronomical constant change, no replacement of transmitted year numerals, no missing-name invention, no use of the Greek target as an optimization objective. The prior 153/154 hypothesis and 496-row baseline are preserved unchanged. All new witnesses are in [v03_evidence.json](v03_evidence.json); the source URLs in that file are keyed below. This is a source-critical investigation, not proof of a continuous prehistoric historical chronology.

## 1. Direct Vāyu and Brahmāṇḍa extraction; manuscript limits

Two primary Sanskrit electronic witnesses now supplement Pargiter's 1913 manuscript apparatus:
* **BD**: Brahmāṇḍa 2.74.109–241 (corresponds to iii.74 in other numbering), GRETIL mirror of the Bombay Venkateśvara Press edition, visibly OCR-corrupted. 
* **VA**: Vāyu Uttarārdha 37.289–422 (continuous ch.99 in other numbering), Sanskrit Wikisource transcription. Its edition identity and individual manuscript stemma are not established here.

These are editions/transcriptions, **not** inspected palm-leaf/folio images. Pargiter's printed apparatus is indirect manuscript evidence, not a substitute for re-collation. No folios were independently collated in this run. The new ledger stores independent name/duration clauses by witness. In particular, nameless clauses and terms with damaged numerals remain separate and are not taken as established kings.

| Dynasty | BD known year sum / stated | VA known year sum / stated | Finding |
|---|---:|---:|---|
| Bārhadratha | 945 / 1000 | 916 / 1000 | 21 / 22 visible clauses after Sahadeva; totals 22 / 32 stated; scope uncertain, unknown reigns retained |
| Pradyota | 138 / 138 | 148 / 138 | Ajaka 21 versus 31, direct locus |
| Śiśunāga | 314 + unknown / 360 | 332 / unclear (362 possible) | Kākavarṇa numeral OCR damaged in BD; if 36 then sum 350; not adopted |
| Nanda | 88 + 12 = 100 / 100 | 28 + 12 = 40 / 100 | raw VA reading not corrected |
| Maurya | 115 + two unknown / 137 | 123 / 137 | both declare nine, whereas VP/BP declare ten |
| Śuṅga | 142 / 112 | 127 + unknown / 112 | raw mismatch preserved |
| Kāṇva | 45 / 45 | 55 / 45 | BD 5+24+12+4, VA 9+24+12+10 |
| Āndhra | 257 + unknown / 456 | 211 + unknown / 456 | many slots missing; ambiguous clauses marked as such |

The sums are of legible clauses, not elapsed history, and cannot be used to infer unknown durations. VA 37.303 explicitly reads 1000; 37.302 has 32, whereas BD 2.74.121 has 22. In VA 37.307, Ajaka's duration is *ekatriṃśat* (31), versus BD *ekaviṃśat* (21). This isolates the ten-year discrepancy without editorial substitution.

**Highest-value exact arithmetic finding:** VA 37.325–330 lists Maurya reigns 24, 25, 26, 8, 8, 10, 7, 8, 7, making 123. In contrast, the same passage gives 137 collectively. Both BD 2.74.228–229 and VA 37.410–411 preserve 836 for the post-Mahāpadma interval through the Andhra end. The previously recorded aggregate sum is 100+137+112+45+456=850. A diagnostic, one-at-a-time substitution of the complete individual Maurya terms produces

    100 + (24+25+26+8+8+10+7+8+7) + 112 + 45 + 456 = 836.

This isolates the **14-year difference exactly**. The loop tests each fully numeric post-Nanda row's individual sum against its stated aggregate; this is the only nontrivial single replacement yielding 836 in the new witness sample. It is a candidate explanation, not an adopted chronology: the aggregate 137 stays intact, other VA individual series also disagree with their aggregates, and the scope/endpoint of 836 is not separately established from manuscript images. The 123-year reading must be photographed and collated; do not infer that a single lost Maurya reigned 14 years.

**Interval readings require source-specific endpoint tracking.** VA 37.409: *pañcadaśottaram* (1015) with the problematic preceding reading *mahādevābhiṣekāt tu*. BD 2.74.227 reads *pañcāśaduttaram* (1050), but *mahānandābhiṣekānta*, not unambiguous Mahāpadma. VP 4.24.24 has 1015 and BP 12.2.26 has 1115 from Parīkṣit birth to Nanda consecration. The prior Pargiter normalized 1050 is retained as a collation reading; these direct differences supersede any assumption that every VA/BD e-text has it. No endpoint or number is silently repaired.

### Corpus coverage

The coverage register retains all 18 Mahāpurāṇas, Vāyu as an alternate member, and Narasiṃha as supplementary. This run directly accessed VA/BD and selected additional Sanskrit passages: Padma 1.8.120–124 (Ilā, Sudyumna and Purūravas); Liṅga 1.67.1–13 (Yayāti designates Pūru and allocates other sons geographically; explicit partition); Kūrma 1.22 (lunar and Haihaya material); Varāha 17 (local king narrative); Bhaviṣya 3.1.6.21 (Magadha naming, not the target continuous succession). Search screening was carried out for Śiva, Nārada, Mārkaṇḍeya, Brahmavaivarta, Skanda and Vāmana; indexed matches and topic leads were inspected but no complete Magadha chain was extracted. For Mārkaṇḍeya, Pargiter's translation ch.101 identifies a royal genealogy, not a substitute for its Sanskrit. The Narasiṃha ch.22 lead remains secondary. A failed search does not establish absence. Complete chapter-by-chapter recension and manuscript collation remains open. No assertion is made that all extant versions were read.

## 2. Original classical commentaries: a material resolution

**Śrīdhara Svāmin, Bhāvārthadīpikā, BP 12.2.26** (BP_COMMENT): 
> वस्तुतस् तु परीक्षिन्-नन्दयोर् अन्तरं द्वाभ्यां न्यूनं वर्षाणां सार्ध-सहस्रं भवति ।

He explicitly gives a thousand and five hundred less two years between Parīkṣit and Nanda, using Bārhadrathas 1000, Pradyotas 138, Śiśunāgas 360; 1498 exactly. He reads the verse's 1115 in a qualified/subordinate intent (kāyāpi vivakṣayā), without supplying a precise mapping.

**Viśvanātha Cakravartī, Sārārthadarśinī, BP 12.2.26** (same source):
> एतद्-वर्ष-सहस्रम् इत्य् एषैव सङ्ख्या प्रमाणी कर्तव्या ।

He prioritizes the verse count and explains the approximately 1500-year total by successively counting the enjoyments of regional rulers (khaṇḍa-maṇḍala-pati). This is a textual basis for distinguishing aggregate reign-time from unique elapsed years. The two commentators do not give an identical historical chronology. Vaṃśīdhara's Bhāvārthadīpikāprakāśa refers to Śrīdhara on v.26 and explains the ten Saptarṣi stations on v.32.

**Bharata duration, Śrīdhara at BP 9.20.32** (BP_BHARATA_COMMENT):
> त्रिणवसाहस्रीः समाः सप्तविंशतिसहस्रं वत्सरान् । चक्रं सेना आज्ञा वा ।

He explicitly glosses 27,000 years and interprets the cakra as army or command. Therefore 27,000 is not our own conjectural multiplication. It is a hard counterexample to the model where Bharata's sovereignty belongs to a single literal human-year Greek interval of 6042 or 6451.25 years. Do not convert it to months, compress reigns or assume divine years; a different interpretation would require independent proof.

Classical glosses directly consulted: Śrīdhara, Viśvanātha, Vaṃśīdhara and (for the clock) Bhaṭṭotpala. The online transcriptions require edition/facsimile corroboration, and the Viṣṇu commentaries Ātmaprakāśa and Viṣṇucittīya have not been verified at the relevant loci. The interpretation issue is resolved in the sense of locating the actual competing explanations, not choosing a historical length by authority.

## 3. Nanda names — independent cross-tradition candidate, no false merge

Śrīdhara on BP 12.1.11–12 explains *nava nandān* as Nanda plus his sons, explicitly nine. The direct BD/VA text names Mahāpadma and gives eight sons collectively, whereas VP/BP designate Sumālya as foremost, and Mt Sukalpa. Seven individual Purāṇic names therefore remain unidentified.

Pāli Mahāvaṃsa 5.15–17 independently gives nine Nandas, 22 years (*bāvīsa vassāni*), and the ninth Dhanananda. Its chronology is not the 100-year Purāṇic group. The following names are reported from Mahābodhivaṃsa p.98 by Malalasekera's dictionary; edition S. A. Strong 1891. This page and the underlying Pāli manuscript have not been directly collated here. A second scholarly transcription (PALI_VARIANTS) has Kaṭṭhapāla instead of Raṭṭhapāla, Govindasūka instead of Govisānaka. The 1863 manuscript ASU 3970 is catalogued at Penn, but the relevant leaves were not read.

| Pāli position | Reported name |
|---:|---|
| 1 | Uggasena |
| 2 | Paṇḍuka |
| 3 | Paṇḍugati |
| 4 | Bhūtapāla |
| 5 | Raṭṭhapāla / Kaṭṭhapāla |
| 6 | Govisānaka / Govindasūka |
| 7 | Dasasiddhaka |
| 8 | Kevaṭṭa |
| 9 | Dhana |

Pāli commentarial tradition treats these as brothers, not father + eight sons. Uggasena–Mahāpadma and Dhana–last unnamed son are comparison candidates, not demonstrated identifications; Sumālya/Sukalpa cannot be equated with Paṇḍuka etc. on position alone. The 78-year group discrepancy and relationship discrepancy both remain. No names inserted in hypothesis_153/154.csv.

## 4. Parallel dynasties — actual rule, not speculative serial sum

BD 2.74.135–138: *etaiḥ sārddhaṃ ... tāvatkālaṃ nṛpāḥ pare* and *tulyakālaṃ bhaviṣyanti*. VA 37.316–319 explicitly says these other royal groups exist contemporaneously. Mt 272.13–16 similarly has *ekakālam*. Liṅga 1.67 describes geographic divisions given to Yayāti's sons. The selected sources therefore support parallel branches rather than a single sum of every named king.

Define interval union U and accumulated reign-year sum S. If the same start/end scope and units can be established, S−U = integral of (active kings−1) over the interval (for times covered by at least one ruler); it counts excess concurrent-reign years, not a unique pairwise overlap schedule. Viśvanātha's interpretation motivates testing this. With S=1498, the conditional excess is 483, 448 or 383 for U=1015,1050,1115 respectively. These numbers are derived from native values, not corrections to them. VP's own aggregate 1500 would yield 485,450,385; its different Śiśunāga total is preserved separately.

Even a matching S−U cannot locate the overlap or identify kings. For 383 excess years, different schedules can yield the same total. Neither interval assignment nor specific political succession can be identified without additional anchors; also, the different VA/BD endpoints mean some S/U comparisons are only counterfactual. No fabricated overlapped reign calendar.

## 5. Dionysus—Pṛthu: test distinguishing features

BP 4.18.31 lists settlements (*grāmān puraḥ pattanāni durgāṇi*). The preceding narrative credits Pṛthu with provisioning and cultivation; Brahma 4.117 calls him ādirāja. Arrian Indica 7–9 attributes city foundation, agriculture, institutions, wine and Dionysiac motifs to the Indian Dionysus. This is a meaningful culture-founder comparison. Sethna 1966 proposed the identity and a speculative phonetic derivation from a Sanskrit royal epithet (SETHNA_ID), not a manuscript equivalence.

| Criterion | Pṛthu result |
|---|---|
| First/culture-founding monarch | Correspondence in Sanskrit |
| Agriculture/settlement | Correspondence in Sanskrit |
| Wine/Dionysiac ritual | No uniquely identifying matching passage demonstrated here |
| Name equivalence | Not attested, speculative etymology |
| Same endpoint and independent king count | Fails to establish 153; previous reconstruction gives 94 inclusive mixed genealogical slots to first Maurya |
| Literal time bound | Fails conditional on Bharata included with same years |

The shared motifs are not independent chronological anchors. No Sanskrit primary text inspected equates the Greek name with Pṛthu, Manu, Śiva or Indra; no alternate is inserted. The 153/154 arithmetic from Sethna remains an endpoint-changing hypothesis, not a successful independent validation. Greek numbers only used after extraction.

## 6. Saptarṣi–Yudhiṣṭhira Śaka: native algorithm recovered

Varāhamihira, Bṛhatsaṃhitā 13.3–4 (BS): specifies the sages in Maghā while Yudhiṣṭhira ruled and encodes the digits 6,2,5,2; Bhaṭṭotpala decodes 2526 and describes addition to the elapsed Śaka count, then division by 100 and modulo 27 (UTPALA, ch.13 commentary). He also quotes Vṛddhagarga's Kali/Dvāpara junction, and Kāśyapa on century-long station occupancy. This supplies the algorithm, not a date selected by us.

For relative elapsed Śaka parameter s:
    T = s + 2526
    q, r = divmod(T, 100)
    station = 1 + ((9 + q) mod 27)
    years in station = r
    years remaining = 100 − r

The station count begins with Maghā as 10 (one-based). At s=0 (purely symbolic, not a Gregorian year), T=2526, q=25, r=26, station 8 (Puṣya), remaining 74; s=74 advances to station 9 Āśleṣā. The 2700-year periodicity is exact in this algorithm. This is an ordinal calendar rule, not a physically established motion of Ursa Major.

Vaṃśīdhara at BP 12.2.32 explicitly identifies Pūrvāṣāḍhā as tenth from Maghā in the sense of ten elapsed stations and cites the nominal 1000 years. Śrīdhara and Viśvanātha at 12.2.27–28 describe the Pulaha–Kratu pair and a north–south alignment. The commentaries thus supply both calendar convention and observation description. Without unambiguous historical observational data, no astronomy-model epoch derivation follows.

Let pP,pN∈[0,100) be unknown positions within Maghā and Pūrvāṣāḍhā. The relative interval, conditional on the events occupying those respective bins, is

    Δ = 1000 + pN − pP + 2700k.

For the no-extra-cycle candidate, 900 < Δ < 1100. Integer-phase diagnostic:

| Native interval | phase difference | Integer phase pairs (0..99) | Feasible under same bins? |
|---:|---:|---:|---|
| 1015 | +15 | 85 | yes |
| 1050 | +50 | 50 | yes |
| 1115 | +115 | 0 | no |

Cycle indices cannot fix the 1115 local mismatch; the diagnostic does not reject the verse in isolation. The rulers' specific accession/birth/growth events need not be boundaries, and the VA/BD endpoint readings differ. Yudhiṣṭhira ruling, Parīkṣit birth and Kali entry are not shown to be one instant. The same Maghā designation is a 100-year shared bin, not a zero-day synchronism. No absolute era assumed, no 3102 or 6777 inserted, no changes to Āryabhaṭīya or Sūrya Siddhānta.

## 7. Loop outcomes and outstanding work

| Issue | Result | Next evidence required |
|---|---|---|
| I1 manuscript collation | partial; direct VA/BD and additional Sanskrit loci, 16 dynasty groups | Dated edition facsimiles and manuscript folio-level witnesses, complete corpus review |
| I2 reign durations | commentarial dispute verified; 836 residual isolated; 27000 confirmed | test manuscript variants of 123/137 and differing endpoint scopes; additional Viṣṇu commentaries |
| I3 unnamed Nandas | Pāli candidate register recovered; seven Sanskrit names still absent | Mahābodhivaṃsa p.98/facsimile and independently attested Sanskrit equivalences |
| I4 concurrent states | counting rule established; overlap schedule unknown | cross-dynastic synchronisms and explicit reign starts/ends |
| I5 Dionysus identity | Pṛthu comparison corroborated, not unique | unequivocal name or distinctive identity evidence |
| I6 Saptarṣi and Śaka | relative computation established; epoch not derived | independent event-phase synchronism / well-defined astronomical observation |

Run both validators from this directory:

    python3 validate.py > /tmp/v02.jsonl
    cmp /tmp/v02.jsonl diagnostics.jsonl
    python3 validate_v03.py 2> /tmp/v03.jsonl
    cmp /tmp/v03.jsonl diagnostics_v03.jsonl

The new loop logs each source-local group, one-at-a-time counterfactual aggregate substitutions, actual commentary rules, phase feasibility, relative clock, literal Bharata bound, external Nanda comparison, and all six issue statuses. It proves the arithmetic is reproducible. It does not prove historical facts beyond the textual claims. **153/154 independently named, continuous kings remain unestablished.** Repeated numerical processing cannot produce missing documentary evidence. The original hypothesis list and all previously frozen constants remain unchanged.

