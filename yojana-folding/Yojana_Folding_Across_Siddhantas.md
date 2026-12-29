# Yojana Folding Across the Siddhāntas, Vedas and Purāṇas

**Planetory Software — Vedic metrology research**  
**Research checkpoint:** 20 December 2026 · v1.7  
**Scope:** Native yojanas, their subdivision and geometrical projection, and source-specific angular kalā. No modern distance calibration or propagation-speed calculations.  
**Status:** Comparative research register; not an exhaustive critical edition.

## Contents

1. Research question and evidence rules
2. Vedic witnesses and textual discrepancies
3. Native definitions of yojana
4. Solar, lunar and terrestrial diameters
5. Sūrya Siddhānta: folding and the 64-part structure
6. Āryabhaṭīya: multiples of five and their computational purpose
7. Lalla, Bhāskara I and other commentary witnesses
8. Comparative Siddhānta tables
9. Purāṇic hypotheses and their limits
10. Common mathematical principle and exact tests
11. Research ledger and references (v1.0 checkpoint)
12. Earlier Siddhāntas and Sanskrit commentary (v1.1 expanded findings)
13. Restored research illustrations
14. Source recovery and common-formula investigation (v1.2)
15. Independent-constant investigation: Raṅganātha, Nīlakaṇṭha and the origin of the numerical grids (v1.3)
16. Independent rank and alphabet anchors: visibility, Govindasvāmin, Kātantra and endpoint identifiability (v1.4)
17. Śākalya’s independent endpoint, Parameśvara’s geometry, and Lalla–Mallikārjuna source audit (v1.5)
18. Native-scale hypothesis tests, original optical-correction commentary, and Śākalya variant audit (v1.6)
19. Dhavale 1996 manuscript apparatus, rank transformations without fitted target numbers, and identifiability (v1.7)

## 1. Research question and evidence rules

The investigation asks whether the apparently inconsistent diameters and distances across Indian astronomical texts can be understood through reduction to one reference disk, and whether the Sūrya Siddhānta (SS) fractions and Āryabhaṭīya fractions originate from a shared mathematical principle.

Three working categories are useful:

- Linear diameter or extent: the stated length in a particular text's yojanas.
- Orbital measure: radius or circumference; these must not be confused.
- Reduced/projected diameter: the equivalent linear diameter at a specified reference distance.

These are analytical categories, not three independently authenticated ancient units. Aṅgula, hasta, dhanus, nṛ, yojana and angular kalā retain their source-specific meanings. No uniform cross-text physical yojana is assumed.

Evidence grades: **T** = Sanskrit wording inspected; **C** = commentary or published translation inspected; **D** = exact arithmetic derived from identified inputs; **H** = conditional hypothesis; **P** = pending original-source authentication. A dash means no comparable value authenticated in the specified passage. It does not prove absence from the entire literature.

Existing related files: the Library's `Sun_Moon_Distance_Ratios.md` (v5), `Research/vedicAstro/time-and-distance/METROLOGY.md` (v22), and the independent detailed metrology assessment. The existing `Planetory Software/folding.csv` concerns 108/54/36/18-cell motion-error tests, not yojana disk projection. This dedicated Markdown report was created at v1.0 and updated in place at v1.1 and v1.2; related files remain unchanged. Previously discussed modern comparisons are outside this report.

## 2. Vedic witnesses and textual discrepancies

| Corpus | Reference | Wording or subject | Evidence / limitation |
|---|---|---|---|
| Ṛgveda | 10.86.20 | yojanāni | Distance question; no numerical celestial diameter established |
| Ṛgveda | 2.16.3 | yojana-related distance terminology | No fixed astronomical conversion established |
| Atharvaveda Śaunaka | 4.26.1 | amitā yojanāni | Unmeasured/countless yojanas |
| Atharvaveda Paippalāda | 4.36.1 | ye 'prathethām amitā yojanāni | Extension of heaven and earth; T [R1] |
| Sāmaveda | Naigeya Kāṇḍa 38ab | amitam abhi yojanam | Parallel recension; T/C [R1] |
| Yajurveda Maitrāyaṇī | 3.16.5 | amitebhir ojobhir | Parallel, immeasurable powers; wording from prior search, P direct edition |
| Yajurveda Kāṭhaka | 22.15 | amitebhir ojobhir | Parallel, immeasurable powers; P direct edition |
| Yajurveda Taittirīya | 4.7.15.6 | amitebhir ojobhir | Parallel, immeasurable powers; P direct edition |

Paippalāda 4.36.1 contains **अमिता योजनानि**, referring to immeasurable extensions of dyāvāpṛthivī (heaven and earth). The Sāmavedic parallel has **अमितम् अभि योजनम्**. The Yajurvedic parallels use power-related wording in the earlier comparative search; verify each recension against its own critical text. This is evidence of a textual discrepancy, not proof of different numerical yojana standards.

No numerical Sun/Moon/Earth diameter is authenticated in the reviewed passages of the four root Saṃhitās. Later commentaries must not be attributed to the root Veda.

### 2.1 Sāyaṇa and 5,059 yojanas

The published commentary translation on Ṛgveda 1.123.8 gives a daily solar circuit around Meru of 5,059 yojanas, and dawn 30 yojanas in advance [R2]. SS 1.59 yields an Earth circumference of 1600√10 = 5059.644256 yojanas.

Difference = 0.644256 yojanas, about 0.01273% of the Siddhāntic value. This is a numerical resemblance, not an identity between the referents: the commentary describes a diurnal solar circuit, whereas SS specifies terrestrial circumference. The original Sāyaṇa manuscript wording and pathway of numerical transmission remain pending. It is not a root Ṛgvedic Earth circumference.

## 3. Native definitions of yojana

| Source | Native relationship | Qualification |
|---|---|---|
| Āryabhaṭīya Gītikā 7 | 8,000 nṛ per yojana | Clark; Bhāskara I commentary treats nṛ/puruṣa/dhanus/daṇḍa as synonyms in context [R6, R7] |
| Arthaśāstra 2.20.25–26 Sanskrit | 2,000 dhanus per goruta; 4 goruta per yojana | 8,000 dhanus; T [R3] |
| Shamasastry English translation of Arthaśāstra | 1,000 dhanus per goruta; 4 per yojana | 4,000 dhanus; divergent English reading, edition/translation audit required [R3] |
| Brahmāṇḍa Purāṇa 3.2.124–126 and metrological chapter | 2,000 dhanus per gavyūti; 4 per yojana | 8,000 dhanus; earlier contextual research, see [R4] |
| Vāyu Purāṇa 8.97–102 (edition numbering) | 8,000 dhanus per yojana | Translation and table [R4] |
| SS commentary tradition (Burgess notes, 1.59) | Alternative 16,000 and 32,000 cubits | Historical alternatives; no universal root-text choice inferred [R5] |

Arthaśāstra Sanskrit fragments: **द्विधनुःसहस्रं गोरुतम्** and **चतुर्गोरुतं योजनम्**. Hence 2,000 × 4 = 8,000. The divergent 4,000 value remains a textual/translation discrepancy, not an automatically authenticated second standard.

Where the corresponding native definitions are 24 aṅgula/hasta and 4 hasta/dhanus, one dhanus is 96 aṅgula, one yojana 32,000 hasta or 768,000 aṅgula. This chain is contextual, not transportable without source evidence. The alternative 2:1 lengths cannot by themselves reconcile the 1600:1050 Earth-diameter ratio.

## 4. Solar, lunar and terrestrial diameters

All lengths in this table are source-specific yojanas; Purāṇic *vistāra* is an extent and is treated as a diameter only under the stated interpretation.

| Text | Earth diameter | Sun diameter/extent | Moon diameter/extent | Sun:Moon | Reference |
|---|---:|---:|---:|---:|---|
| Sūrya Siddhānta | 1600 | 6500 | 480 | 325/24 = 13.5417 | 1.59; **4.1** [R5] |
| Āryabhaṭīya | 1050 | 4410 | 315 | 14 | Gītikā 7 (Clark's ten-gīti stanza 5) [R6] |
| Mahābhāskarīya | 1050 | 4410 | 315 | 14 | 5.2–4 [R8] |
| Lalla | 1050 | 4410 | 320 | 13.78125 | Madhyamādhikāra 56; Candragrahaṇādhikāra 6; Clark note [R6] |
| Brahmagupta tradition | — | 6522 (comparative table) | 480 | 13.5875 | [R12]; direct passage and other recension pending |
| Śrīpati | — | 6522 | 480 | 13.5875 | Comparative table in Shukla [R8] |
| Bhāskara II | — | 6522 | 480 | 13.5875 | Comparative table in Shukla [R8] |
| Kūrma Purāṇa | — | 9000 | 18000 (derived from double extent) | 1/2 | 41.13–14 [R15] |
| Liṅga Purāṇa | — | 9000 | 18000 (derived from double extent) | 1/2 | 1.61.28–29 [R16] |
| Bhāgavata Purāṇa | — | 10000 | 12000 | 5/6 | 5.24.2 ordinary Sanskrit reading [R17] |
| Four root Vedic Saṃhitās | — | — | — | — | Numerical diameters not established here |

Al-Bīrūnī explicitly attributes 6480 to Pauliśa and 6522 to Brahmagupta; see §12.5 for the midnight-reckoning witness and corrected classification.

### 4.1 Earth-normalization test — no external unit calibration

If the Āryabhaṭīya diameter scale is normalized to SS Earth = 1600, the factor is 1600/1050 = 32/21.

- Earth: 1050 × 32/21 = 1600.
- Moon: 315 × 32/21 = 480 exactly.
- Sun: 4410 × 32/21 = 6720, not 6500.
- Solar discrepancy: 220 yojanas, 3.384615% relative to SS 6500.

Both traditions have Moon/Earth = 3/10. The Sun ratio differs, so one scale factor does not reconcile the whole set.

Bhāskara I's distances (Mahābhāskarīya 5.2) are 459585 and 34377 yojanas for Sun and Moon [R8]. Compare SS at 4331500/(2π) and 324000/(2π), respectively. Distances belong to the native models; a shared Earth ratio alone is not evidence that their yojanas are physically identical.

## 5. Sūrya Siddhānta: folding and the 64-part structure

### 5.1 Actual projection of the Sun — SS 4.1–3

> सार्धानि षट्सहस्राणि योजनानि विवस्वतः ।  
> विष्कम्भो मण्डलस्येन्दोः सहाशीत्या चतुःशतम् ॥ ४.१ ॥
>
> स्फुटस्वभुक्त्या गुणितौ मध्यभुक्त्योद्धृतौ स्फुटौ ।  
> रवेः स्वभगणाभ्यस्तः शशाङ्कभगणोद्धृतः ॥ ४.२ ॥
>
> शशाङ्ककक्षागुणितो भाजितो वार्ककक्षया ।  
> विष्कम्भश्चन्द्रकक्षायां तिथ्याप्ता मानलिप्तिका ॥ ४.३ ॥

The verse gives corrected linear diameters using true/mean motion. For comparison at the mean inputs, set each correction to one. Projection to lunar orbit is by lunar/solar circumference or the corresponding revolution-count ratio [R5].

With C_M = 324000, C_S = 4331500:

$$
D_{S\to M}=6500\frac{324000}{4331500}=486.2057\ldots
$$

| Quantity | Computation | Result |
|---|---|---:|
| Lunar diameter | Stated | 480 |
| Solar projected diameter | 6500 × 324000 / 4331500 | 486.2057 |
| Difference | D_S→M − 480 | 6.2057 |
| Diameter ratio | 6500 / 480 | 13.541667 |
| Distance ratio | 4331500 / 324000 | 13.368827 |
| Projected ratio | D_S→M / 480 | 1.0129285 |
| Relative excess | (ratio − 1) × 100 | 1.292855% |

The projection compares sizes on one common orbit, not physically moving the objects. Because circumference ratios equal radius ratios in the same circular convention, π cancels. For independent linear radii using mathematical π, R_S ≈ 689379.64 and R_M ≈ 51566.20 yojanas. Distinguish this circular calculation from the native Earth-circumference rule using √10.

### 5.2 Lunar orbital scale

One circle = 21,600 angular kalās (liptās).

$$
324000/21600=15\ \text{yojanas per kalā on the mean lunar orbit}
$$

Moon = 480/15 = 32 kalās. Solar reduction = 486.2057/15 ≈ 32.4137 kalās. This is an orbit-specific arc conversion, not a universal linear-angular equivalence.

### 5.3 Five planetary disk constants — SS 7.13–14

> कुजार्किज्ञामरेज्यानां त्रिंशदर्धार्धवर्धिताः ।  
> विष्कम्भाश्चन्द्रकक्षायां भृगोः षष्टिरुदाहृताः ॥

The Sanskrit expression त्रिंशदर्धार्धवर्धिताः instructs successive increments by half the half of thirty: 30/2/2 = 7.5. The commentary published by Rashtriya Sanskrit Sansthan confirms lunar-orbit rather than individual planetary-orbit measurement [R9]. Verse 7.14 supplies the additional corrected-distance rule and division by 15.

| Graha | Reduced diameter (yojanas) | Simplest Moon fraction | Denominator 64 | Integer numerator binary | Mean kalās |
|---|---:|---:|---:|---|---:|
| Moon | 480 | 1 | 64/64 | 1000000 | 32 |
| Venus | 60 | 1/8 | 8/64 | 1000 | 4 |
| Jupiter | 52.5 | 7/64 | 7/64 | 0111 | 3.5 |
| Mercury | 45 | 3/32 | 6/64 | 0110 | 3 |
| Saturn | 37.5 | 5/64 | 5/64 | 0101 | 2.5 |
| Mars | 30 | 1/16 | 4/64 | 0100 | 2 |

The user-identified values **1, 3, 5, 7, 8, 16, 32, 64** arise in the reduced fractions. The underlying common denominator is 64 with numerators 8,7,6,5,4. Note that 2 and 4 also arise in the hierarchy even though they are not explicit denominators of the reduced planetary fractions.

| Halving exponent | Lunar diameter divided by 2^k |
|---:|---:|
| 0 | 480 |
| 1 | 240 |
| 2 | 120 |
| 3 | 60 (Venus) |
| 4 | 30 (Mars) |
| 5 | 15 (yojanas per kalā on lunar orbit) |
| 6 | 7.5 (planetary increment = half a kalā) |

Let n = 1,2,3,4,5 in the descending apparent-size order Venus, Jupiter, Mercury, Saturn, Mars.

$$D_n = D_M(9-n)/64$$

Native reasoning: start at the Mars value 30, increase by its quarter. Reconstructed reasoning: Moon divided into 64 units of 7.5, then integer coefficients 4–8. The latter follows exactly, but the original text does not state a modern binary encoding scheme.

A computational fixed-point representation requires six fractional binary bits for the planetary ratios; including the Moon's exact 1.0 requires an integer bit or equivalent representation. All five are exactly dyadic.

SS 7.14 correction is commonly rendered as mean diameter × 2R/(R+K₄). The Sanskrit commentary records disagreement over whether the denominator is the sum of third and fourth karṇas or radius and fourth karṇa; preserve these as separate interpretations rather than silently selecting one. Even with a common mean reference plane, the corrections differ by tradition.

## 6. Āryabhaṭīya: multiples of five and computational purpose

### 6.1 Sanskrit numerical encoding

Gītikāpāda 7 (Clark ten-gīti stanza 5):

> भृगुगुरुबुधशनिभौमाः शशिङञणनमांशकाः समार्कसमाः ॥

The critical fragment is शशि-ङ-ञ-ण-न-म-अंशकाः. Āryabhaṭa's consonant-number scheme assigns the following values [R6, R7]:

| Varga | Letters | Nasal | Number |
|---|---|---|---:|
| Ka | क ख ग घ ङ | ङ | 5 |
| Ca | च छ ज झ ञ | ञ | 10 |
| Ṭa | ट ठ ड ढ ण | ण | 15 |
| Ta | त थ द ध न | न | 20 |
| Pa | प फ ब भ म | म | 25 |

The 5,10,15,20,25 sequence is encoded deliberately, not an accidental result of normalization. That explains its notation, but not definitively the original choice of astronomical constants. Some automated translations corrupt the first divisor or the nṛ count; use the Sanskrit and Bhāskara I's explicit interpretation, and Clark's published translation.

| Graha | Native reduced yojanas | Moon ratio | Denominator 300 |
|---|---:|---:|---:|
| Moon | 315 | 1 | 300/300 |
| Venus | 63 | 1/5 | 60/300 |
| Jupiter | 31.5 | 1/10 | 30/300 |
| Mercury | 21 | 1/15 | 20/300 |
| Saturn | 15.75 | 1/20 | 15/300 |
| Mars | 12.6 | 1/25 | 12/300 |

LCM(5,10,15,20,25) = 300 = 2²×3×5². The divisors are arithmetic, the diameters harmonic. A common integer grid step is 315/300 = 1.05 yojanas. The planetary ratios are not finite dyadic fractions, so exact rational integers are appropriate for bit-native implementations.

$$D_n = D_M/(5n)$$

### 6.1a Why terminal nasals: complete phonetic and astronomical explanation (expanded v1.6)

The five nasals are the fifth positions of five Sanskrit consonant classes: velar ṅ, palatal ñ, retroflex ṇ, dental n and labial m. They are homorganic class-final consonants, not five arbitrary number signs. Āryabhaṭa's own numerical key (§16.3) independently names ṅ and m; counting the ordered consonants yields 5 and 25. The equal class interval then yields the other three without reading the diameter verse. This explains the encoding's compactness, not its astronomical origin.

The astronomical role of the sequence is threefold. First, Gola 4 establishes the descending apparent-size ranking through the increasing visibility thresholds, which Bhāskara I and Sūryadeva explicitly associate with Gītikā 7. Second, Bhāskara's Gītikā 7 commentary transfers the five fractions into effective yojana-distance divisors, making it possible to compute disk size together with lambana and nati corrections. Third, his commentary on Kālakriyā 25 expressly says the actual planets remain in their own orbits and the nasal-based multipliers serve a dṛṣṭiparikarma (correction for sight). Thus the denominators constitute an optical computational surrogate, not a new physical orbital arrangement.

A further test in §18.4 obtains 5 by linear approximation to an independently recorded successive-halving model, without supplying any Arya target multiplier. The criterion is a modern research hypothesis, not a Sanskrit-attested operation. Monotone visibility alone does not imply a linear increase in effective distance, nor a zero intercept. The full distinction and competing mathematical criteria are tested in §18.

### 6.2 Bhāskara I's explicit reason for using the projection

Āryabhaṭīyabhāṣya, passage 156 [R7], asks why the individual orbital-scale diameters are not given. It explains that the reduced values and corresponding bhāgahāras support diameter and observable parallax computations (lambana and nati).

| Graha | Fixed diameter | Bhāgahāra (yojanas) | Lunar distance multiple |
|---|---:|---:|---:|
| Moon | 315 | 34377 | 1 |
| Venus | 315 | 171885 | 5 |
| Jupiter | 315 | 343770 | 10 |
| Mercury | 315 | 515655 | 15 |
| Saturn | 315 | 687540 | 20 |
| Mars | 315 | 859425 | 25 |

The commentary calculates a common numerator and variable divisor. This is not merely later algebra imposed on a verse.

$$
\frac{D_M/k}{R_M}=\frac{D_M}{kR_M},\quad k=5n
$$

For Venus, 63/34377 = 315/171885. The same identity holds for all five. These are computational distance divisors; do not relabel them physical planetary orbit radii. The commentary gives additional true-distance corrections for the conjunction calculations.

## 7. Lalla, Bhāskara I and additional witnesses

### 7.1 Mahābhāskarīya 6.56–58

Verse 56 divides 32 by 5,10,15,20,25 to obtain planetary angular diameters; verse 57 multiplies lunar mean distance by the same numbers to determine parallax divisors, and verse 58 gives a true-distance procedure using assumed diameter 315 [R8]. This is a second explicit source for the dual computational role of the sequence. The 32 baseline in this rule differs from the exact 31.5 kalā result of 315/10, rather than being a reason to retroactively change the original value.

### 7.2 Lalla, Śiṣyadhīvṛddhida Tantra

Grahayutyadhikāra / chapter 11.1–4 retains the fractions 1/(5n) and lunar orbit as reference. Clark's note reports Lalla's lunar diameter of 320 yojanas. Divide reduced diameter by 10 for the mean angular quantity in the stated rule [R6, R10].

| Graha | Āryabhaṭīya | Lalla | Shared fraction |
|---|---:|---:|---:|
| Moon | 315 | 320 | 1 |
| Venus | 63 | 64 | 1/5 |
| Jupiter | 31.5 | 32 | 1/10 |
| Mercury | 21 | 64/3 | 1/15 |
| Saturn | 15.75 | 16 | 1/20 |
| Mars | 12.6 | 12.8 | 1/25 |

This is a natural control: fractions persist despite a changed base diameter. Lalla gives a combined manda and śīghra distance correction, unlike the commonly interpreted SS mean-of-radius-and-fourth-karṇa correction. Do not merge corrected formulas.

### 7.3 Sūryadeva Yajvan, Bhaṭaprakāśa

Commentary on Gītikā 7 distinguishes the solar and lunar measures on their own orbits from the five planets' projected measures on the Moon's orbit. It also explicitly interprets the five divisors as 5,10,15,20,25 [R11]. This confirms the intended reference geometry independent of the mathematical derivation.

See §12.4 for newly inspected Parameśvara Sanskrit; Nīlakaṇṭha and other recensions still need passage-level collation. A reported Laghu-bhāskarīya manuscript variant uses different apparent diameters and a correction resembling the mean-radius-and-śīghra-karṇa approach. Shukla classifies the extra verses as interpolated rather than securely authored by Bhāskara I [R14]; do not merge these into the accepted table.

### 7.4 Śākalya Saṃhitā quotation

The SS commentary at 7.13–14 cites an analogy comparing distant grahas with trees at different depths appearing aligned. Its explanation also quotes a rule for diameters beginning at 30 and increasing by 7.5. This is evidence of projection reasoning in the commentarial tradition [R9]. Independent Śākalya manuscript verse and chronology are not authenticated. The related Brahmasiddhānta edition is a lead, not independent confirmation of this quotation [R19].

## 8. Comparative Siddhānta tables

### 8.1 Native angular scale (kalās)

| Graha | SS | Āryabhaṭīya exactly (315/10 base) | Mahābhāskarīya rule / Lalla (32 base) | Brahmagupta (published table) | Bhāskara II |
|---|---:|---:|---:|---:|---:|
| Moon | 32 | 31.5 | 32 | ≈32 + 1/60 | 32 |
| Venus | 4 | 6.3 | 6.4 | 9 | 9 |
| Jupiter | 3.5 | 3.15 | 3.2 | 7 + 22/60 | 7 + 20/60 |
| Mercury | 3 | 2.1 | 32/15 | 6 + 14/60 | 6.25 |
| Saturn | 2.5 | 1.575 | 1.6 | 5.4 | 5 + 20/60 |
| Mars | 2 | 1.26 | 1.28 | 4 + 46/60 | 4.75 |

Brahmagupta's figures are from Sharma's comparative table, not yet checked in the complete original Sanskrit; Bhāskara II's from Siddhāntaśiromaṇi 1.10.1–2 in the source book [R12, R13]. The table in Sharma mixes rounded Āryabhaṭīya labels; the exact Āryabhaṭīya column above is calculated directly from 315 and the fractions. Gaṇeśa's Grahalāghava 13.1–4 gives 9,7,6,5,5 in the same ordering (Saturn/Mars tied), another simplification [R13].

### 8.2 Common 480-yojana comparison grid

The Āryabhaṭīya and Lalla columns below are normalized by their own lunar diameters, not calibrated as physical lengths. Brahmagupta and Bhāskara II are recast using the comparison grid of 15 yojanas per kalā (rounded lunar baseline 32). These are equivalent comparison lengths, not original stated linear data.

| Graha | SS | Āryabhaṭīya scaled | Lalla scaled | Brahmagupta approx. | Bhāskara II approx. |
|---|---:|---:|---:|---:|---:|
| Moon | 480 | 480 | 480 | 480 (rounded) | 480 |
| Venus | 60 | 96 | 96 | 135 | 135 |
| Jupiter | 52.5 | 48 | 48 | 110.5 | 110 |
| Mercury | 45 | 32 | 32 | 93.5 | 93.75 |
| Saturn | 37.5 | 24 | 24 | 81 | 80 |
| Mars | 30 | 19.2 | 19.2 | 71.5 | 71.25 |

The exact Brahmagupta angular table has lunar size ≈32′01″; exact lunar normalization instead would multiply each arcsecond count by 480/1921, a slightly different result. No source-independent physical conversion is claimed. Relative order in the four main traditions is Venus > Jupiter > Mercury > Saturn > Mars, not the order of orbital distances or physical sizes. The later Gaṇeśa approximation has a tie. This shared ranking does not establish a shared empirical calibration or prove transmission.

## 9. Purāṇic comparison and conditional folding

### 9.1 Kūrma Purāṇa 41.7–14

The earlier Sanskrit reading gives a solar sphere at 100000 yojanas from Earth and the lunar sphere another 100000 beyond it. Solar *viṣkambha* is 9000; lunar *vistāra* is twice the solar extent. Treating the extent ratio as a corresponding diameter ratio, and assuming a common nested radial coordinate:

| Quantity | Native yojanas | Status |
|---|---:|---|
| Earth–Sun | 100000 | Stated solar placement |
| Sun–Moon separation | 100000 | Stated relative placement |
| Earth–Moon | 200000 | Conditional additive interpretation |
| Solar diameter | 9000 | Stated |
| Lunar diameter | 18000 | Derived from doubled corresponding extent |

Relevant earlier Sanskrit fragments: भूमेर्योजनलक्षे तु भानोर्वै मण्डलं स्थितम्; लक्षे दिवाकरस्यापि मण्डलं शशिनः स्मृतम्; नवयोजनसाहस्रो विष्कम्भः सवितुः स्मृतः; द्विगुणस्तस्य विस्ताराद् विस्तारः शशिनः स्मृतः. Verse numbers 41.7–14. Translation chapter [R15]; exact Sanskrit edition link and full variant collation remain to be independently verified.

$$D_{M\to S}=18000(100000/200000)=9000$$

Both projected disk diameters coincide in this conditional reconstruction. Equivalently D_S/R_S = D_M/R_M = 0.09.

This reverses the SS arrangement (SS Sun larger and farther; here Moon larger and farther) while retaining near/equal relative angular diameter. It does not prove the Purāṇa explicitly intended Siddhāntic projection, that the nested levels are true observer-centered radii, or that the absolute angular sizes agree.

| Ratio | SS | Kūrma conditional |
|---|---:|---:|
| Sun/Moon diameter | 13.541667 | 0.5 |
| Sun/Moon radial distance | 13.368827 | 0.5 |
| Projected Sun/Moon | 1.0129285 | 1 |
| Relative disk excess | 1.29285% | 0% |
| Solar D/R | ≈0.0094288 | 0.09 |
| Lunar D/R | ≈0.0093084 | 0.09 |

The absolute diameter-to-distance ratios differ by about 9.5–9.7, not removable through any uniform scaling of yojanas. The original Purāṇic geometry/semantic interpretation must be investigated. A circle's radial distances, a vertical cosmographic hierarchy and physical observer distance cannot automatically be interchanged.

### 9.2 Other Purāṇic witnesses

- **Viṣṇu Purāṇa 2.7.5:** solar and lunar successive placements each 100000 yojanas. It is a distance parallel, not independent proof of the corresponding diameters [R16].
- **Liṅga Purāṇa 1.61.28–33:** solar diameter 9000 and lunar extent doubled; Venus is one-sixteenth of the lunar measure, Jupiter three-quarters of Venus. Exact colocated radial distance evidence still needed [R16].
- **Kūrma 41.16–17:** reported planetary fractions follow Venus = 1/16 of lunar measure, Jupiter = 3/4 Venus, Mars and Saturn = 3/4 Jupiter, Mercury = 3/4 those. If interpreted as corresponding linear diameters, the derived series from 18000 is Venus 1125, Jupiter 843.75, Mars/Saturn 632.8125, Mercury 474.609375. These are not the SS projected values and must not be treated as such. This is a conditional interpretation pending verse and commentary reconciliation; Liṅga also uses diameter, circumference and distance language, requiring separate quantity tagging.
- **Brahmāṇḍa Purāṇa, City of Śiva chapter 2 verse 129 (edition):** Moon 200000 above Sun, Sun described as more than 100000 from Earth. Unlike the Kūrma pattern; the 2:1 radial ratio cannot be imported [R18].
- Sanskrit diameter terms viṣkambha, vyāsa, vistāra and maṇḍala must be interpreted in context. Bhāskara I treats the first three as synonyms in his Gītikā 7 commentary; no blanket semantic distinction is justified [R7].

### 9.3 Bhāgavata Purāṇa: numerical variation

5.24.2 has the numerical expressions योजनायुतम्, द्वादशसहस्रम्, त्रयोदशसहस्रम्.

| Object | Ordinary Sanskrit numeric reading | Published alternative English |
|---|---:|---:|
| Sun | 10000 | 10000 |
| Moon | 12000 | 20000 |
| Rāhu | 13000 | 30000 |

The English edition retains the same Sanskrit wording while giving the different numbers [R17]. This is a visible translation inconsistency; independent commentary/edition collation remains open. No interpretation of Rāhu as a physical disk is imposed.

5.22.8 places the Moon a lakh yojanas above solar rays (arka-gabhasti). If interpreted conditionally as R_M = R_S + 100000, equal apparent size with diameters 10000 and 12000 requires R_M/R_S = 1.2. Algebra yields R_S = 500000 and R_M = 600000 yojanas. These are *predicted conditions*, not authenticated stated Bhāgavata orbital distances. Do not transplant the Kūrma distance into this system or use the cosmic-boundary distance as Earth–Sun distance.

## 10. Common mathematical principle and exact tests

For an observer-centered projection in a common geometry:

$$D_{P\to M}=D_P\frac{R_M}{R_P}$$

This is exact for the corresponding similar-triangle tangent construction, and an angular ratio approximation for small apparent diameters; distinguish linear chord/arc conventions if evaluating large extents.

| Feature | SS | Āryabhaṭīya / Lalla |
|---|---|---|
| Reference | Lunar disk / mean lunar orbit | Same |
| Moon ratio | 1 | 1 |
| Formula | (9−n)/64 | 1/(5n) |
| Progression | Arithmetic in diameter | Arithmetic in divisor; harmonic in diameter |
| Stable increment | 7.5 SS yojanas | 5 in divisor |
| Smallest common denominator | 64 | 300 |
| Native angular baseline | 32 kalās | 31.5 exact Ārya; 32 Bhāskara/Lalla rule |
| Exact dyadic representation | Yes | No for planetary fractions |
| Primary functional use | Conjunction / corrected disk | Diameter, conjunction and parallax |

SS: 32 kalās divided into 64 half-kalās. This provides a direct native astronomical interpretation for the denominator, additional to the dyadic structure. Why the starting Mars diameter 30 was chosen is still an open historical/observational question.

Āryabhaṭīya: the same ratio can be achieved by fixing diameter and using a rank-dependent divisor. The alphabetic system records the five multiples compactly; the Bhāskara I commentary confirms their function. Why the original constants were chosen as 5n is still open.

Both can be represented by D_n = D_M F(n) or D_M/k_n. This is a common abstraction, not one universal set of coefficients.

| Graha | SS k_n = 64/(9−n) | Ārya k_n = 5n |
|---|---:|---:|
| Venus | 8 | 5 |
| Jupiter | 64/7 | 10 |
| Mercury | 32/3 | 15 |
| Saturn | 64/5 | 20 |
| Mars | 16 | 25 |

No single multiplier reconciles all five. For example, SS/Ārya normalized ratio for Venus = 5/8, Jupiter = 35/32, Mercury = 45/32, Saturn = 25/16, Mars = 25/16. Thus even after unit cancellation the sequences are mathematically distinct. A historical common principle of projection and inverse-distance dependence is supported; a single historical derivation of both specific sets is not yet authenticated.

### 10.1 Illustrative geometry (not to scale)

```text
Observer O ---- near reference plane M -------- object plane P
               | D_P→M |                       | D_P |
               <-------- R_M --------> (reference)
               <---------------- R_P ---------------->
Diameter-to-distance invariance: D_P→M / R_M = D_P / R_P
```

For the Bhāskara computational substitution, the same apparent ratio is obtained by dividing the numerator by k or multiplying the denominator by k. Preserve correction factors and reference levels as explicitly typed inputs in Planetory/Khagola; select per-source profile. This is a proposed computational abstraction, not an implemented software change.

## 11. Research ledger (v1.0 historical checkpoint; current status in §12.8)

| ID | Task | Current state |
|---|---|---|
| YJ-01 | SS 4.1–3 and 7.13–14, solar/lunar projection | T/C/D checked |
| YJ-02 | Āryabhaṭīya Gītikā 7 and Bhāskara I | T/C/D checked |
| YJ-03 | Kūrma solar–lunar conditional equality | D/H; Sanskrit variant and coordinates pending |
| YJ-04 | Four Vedas parallel terminology | Partial; AV/SV parallel strong, YV edition checks pending |
| YJ-05 | Bhāgavata numeric translation discrepancy | T/C checked; commentary variants pending |
| YJ-06 | Liṅga diameters and distance correlation | Partial |
| YJ-07 | Brahmāṇḍa distance hierarchy and contextual definition | Partial |
| YJ-08 | Other Siddhāntas | Lalla and Mahābhāskarīya checked; Brahmagupta angular table secondary; Śrīpati and Pañcasiddhāntikā pending |
| YJ-09 | Unified physical yojana standard | Unresolved; no assumed calibration |
| YJ-10 | Explicit Purāṇic folding commentary | Pending; reconstruction is conditional |
| YJ-11 | 64 fractions / 5n fractions / common 32 kalā baseline | D with textual support |
| YJ-12 | Bhāskara's bhāgahāras and parallax | T/C/D checked |
| YJ-13 | Śākalya forest analogy and independent witness | Commentary quotation checked; manuscript pending |
| YJ-14 | Older Paitāmaha, Vāsiṣṭha, Romaka and Pauliśa origins | Pending |
| YJ-15 | Sāyaṇa 5059 and SS terrestrial circumference | C/D; original Sanskrit and transmission pending |

### References and textual witnesses

- **R1.** University of Zürich, Paippalāda Atharvaveda online critical edition, 4.36.1 and 4.36.2, parallel passages: https://www.atharvaveda-online.uzh.ch/edition/04/036/01 and https://www.atharvaveda-online.uzh.ch/edition/04/036/02. Other Ṛgveda references (2.16.3, 10.86.20) retained as prior search leads pending edition linkage.
- **R2.** H. H. Wilson translation with Sāyaṇa commentary, Ṛgveda 1.123.8: https://www.wisdomlib.org/hinduism/book/rig-veda-english-translation/d/doc830380.html
- **R3.** Arthaśāstra 2.20.25–26, Sanskrit with Shamasastry translation comparison: https://indike.org/pramana/in.niti.artha.kautilya.2.20.25 ; https://vedshala.org/arthashastra/2/20
- **R4.** Native units in Vāyu and Brahmāṇḍa traditions: https://rapeutation.com/vayupurana.pdf#page=129 ; https://www.wisdomlib.org/uploads/ocr/essays/arts/08-chapter-3.pdf#page=31 ; see also city-of-Śiva chapter in [R18]. Specific Brahmāṇḍa 3.2.124–126 witness to be collated.
- **R5.** SS 1.59, 4.1–3, 12.85–86, 7.13–14. Sanskrit 4: https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_४ ; Burgess and Whitney, Translation of the Sūrya-Siddhānta, pp.169–171: https://www.wilbourhall.org/pdfs/Translation_of_the_S__rya_Siddh__nta.pdf#page=186 ; Bāpū Deva Śāstrī translation: https://en.wikisource.org/wiki/Page:English_translation_of_the_Surya_Siddhanta_and_the_Siddhanta_Siromani_by_Sastri,_1861.djvu/51 ; solar/lunar circumferences also https://www.siva.sh/surya-siddhanta/12/85 and https://www.siva.sh/surya-siddhanta/12/86
- **R6.** W. E. Clark (1930), The Āryabhaṭīya of Āryabhaṭa, ten-gīti stanza 5, p.15 (Gītikā 7 in standard numbering); Lalla note: https://www.wilbourhall.org/pdfs/aryabhatiyaEnglish.pdf#page=44
- **R7.** Bhāskara I, Āryabhaṭīyabhāṣya, especially passage 156: https://indike.org/pramana/in.astro.siddhanta.early.aryabhatiya%21bhaskara1.156 ; complete commentary https://indike.org/pramana/in.astro.siddhanta.early.aryabhatiya%21bhaskara1 ; Sanskrit alternative https://sa.wikisource.org/wiki/आर्यभटीयम्_भास्कर-विरचित-भाष्योपेतम्
- **R8.** K. S. Shukla, Mahābhāskarīya, 5.2–4 and 6.56–58: https://iish.org/ebooks/maha_bhaskariya.pdf#page=52 and https://iish.org/ebooks/maha_bhaskariya.pdf#page=74
- **R9.** Rashtriya Sanskrit Sansthan, SS grahayutyadhikāra 7.13–14 Sanskrit commentary, including Śākalya quotation: https://www.csu-lucknow.edu.in/e-books/suryasiddhant/p150.html
- **R10.** B. V. Subbarayappa et al., Indian Astronomy: A Source Book, Lalla 11.1–11, p.268: https://www.wisdomlib.org/hinduism/book/indian-astronomy-a-source-book/ocr/1621529/312
- **R11.** K. V. Sarma edition of Sūryadeva Yajvan, commentary on Āryabhaṭīya, Gītikā 7: https://www.ebharatisampat.in/pdfs/ebharati-pdf-1644218746AryabhatiyaofAryabhata-Commentary-SuryadevYajan-KVSharma-Vol-3.pdf#page=75
- **R12.** Ram Swarup Sharma, Brahmasphutasiddhanta introduction, Table VI, p.315: https://www.wisdomlib.org/uploads/ocr/essays/brahmasphutasiddhanta/introduction.pdf#page=317 ; GRETIL partial text explicitly omits many astronomical chapters: https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/8_jyot/brsphutu.htm ; 6480 alternate witness: https://www.wilbourhall.org/pdfs/BSS_VOL_I.pdf#page=129
- **R13.** Indian Astronomy: A Source Book, Chapter 19, Siddhāntaśiromaṇi 1.10.1–2 and Grahalāghava 13.1–4: https://www.wisdomlib.org/hinduism/book/indian-astronomy-a-source-book/d/doc1621559.html
- **R14.** Shukla edition, Laghu-bhāskarīya introduction, manuscript variants: https://sa.wikisource.org/wiki/लघुभास्करीयम्
- **R15.** Kūrma Purāṇa chapter 41, translation witness: https://vedicpeople.com/puranas/maha-puranas/kurma-purana/read/as-is-translation/chapter-041/ ; Sanskrit excerpts retained from previous source inspection, exact independent edition pending.
- **R16.** Liṅga Purāṇa 1.61: https://www.wisdomlib.org/hinduism/book/the-linga-purana/d/doc1195274.html ; Viṣṇu Purāṇa 2.7.5: https://vedapath.app/en/vishnu-purana/amsha-2/7/5
- **R17.** Bhāgavata 5.24.2 Sanskrit and alternative translation on the same page: https://vedabase.io/en/library/sb/5/24/2/ ; 5.22.8: https://vedabase.io/en/library/sb/5/22/8/ ; Sanskrit comparison https://vedasaar.com/bhagavata/5/24
- **R18.** Brahmāṇḍa Purāṇa, description of City of Śiva, chapter 2: https://www.wisdomlib.org/hinduism/book/the-brahmanda-purana/d/doc362935.html
- **R19.** Brahmasiddhānta in Śākalyasaṃhitā, National Mission for Manuscripts edition (lead for independent verse verification): https://namami.gov.in/sites/default/files/Prakshika/Prakashika-44%20Brahmsiddhant-Final.pdf
- **R20.** Somasiddhānta, translated discussion of the SS diameter rule and proportional true distance, p.158: https://www.namami.gov.in/sites/default/files/Prakshika/Somsiddhanta-29-12%20%281%29_0.pdf#page=168 . Editorial comparison, not independent proof of original Soma constants.

### Conclusion

The strongest confirmed findings are the explicit common-lunar-reference projection, the SS 64-part arithmetic pattern, the Āryabhaṭīya rank-based reciprocal pattern encoded by the five nasals, and Bhāskara I's explanation of the dual diameter/distance-divisor calculation. The 32-kalā baseline links the SS half-kalā increments with Lalla and Mahābhāskarīya's common angular reference. The Kūrma equal-disk reconstruction is promising but conditional, and absolute angular scale discrepancies remain unresolved. Distinguish all these from a claim of a historical binary computing system or a universally calibrated yojana.

Pending questions are explicitly retained rather than marked complete. The following v1.1 sections supersede earlier pending statuses and extend the conclusion.

## 12. Earlier Siddhāntas and Sanskrit commentary: extended investigation (v1.1)

### 12.1 Pauliśa and Paitāmaha — an explicit geometric series

Al-Bīrūnī, *India*, chapter LV, Sachau vol. II, p. 73 [R21], reports Pauliśa's lunar baseline of 32 angular divisions, followed by repeated division by two for the five planets. He explicitly recognizes 32 as a power of two. With the lunar circumference 324000 and diameter 480 yojanas, a full orbit of 21600 divisions gives the familiar 15 yojanas per division. The earlier Sanskrit original of Pauliśa is not independently recovered here; this is a historical quotation preserved in Arabic (C), not a Sanskrit verse.

Further independent textual scholarship: Pingree, *History of Mathematical Astronomy in India*, Paitāmaha 3.6–8, Table V.8 [R22], gives exactly the same lunar-reference sequence in **yojanas** from the Paitāmaha preserved in the Viṣṇudharmottara tradition. Paitāmaha 3.27 gives the terrestrial circumference 5000 yojanas, and Table V.3 gives the solar circumference 4331497.5 and lunar circumference 324000 yojanas. This expanded Paitāmaha must not automatically be identified with the much shorter calendar-oriented Paitāmaha summarized in Pañcasiddhāntikā XII.

| Rank | Graha | Paitāmaha 3.8 (yojanas) | Pauliśa via al-Bīrūnī (equivalent yojanas) | Moon fraction | SS (yojanas) | Ārya (normalized to Moon 480) |
|---:|---|---:|---:|---|---:|---:|
| 0 | Moon | 480 | 480 | 1 | 480 | 480 |
| 1 | Venus | 240 | 240 | 1/2 | 60 | 96 |
| 2 | Jupiter | 120 | 120 | 1/4 | 52.5 | 48 |
| 3 | Mercury | 60 | 60 | 1/8 | 45 | 32 |
| 4 | Saturn | 30 | 30 | 1/16 | 37.5 | 24 |
| 5 | Mars | 15 | 15 | 1/32 | 30 | 19.2 |

Paitāmaha (corrected edition; see §14.2 for discrepant Sanskrit readings)/Pauliśa: D(n) = 480/2^n (n = 0…5). SS: D(n) = 480(9−n)/64 (n = 1…5; Moon defined separately). Ārya: D(n) = 480/(5n) (n = 1…5; comparison scale only).

**This is the clearest evidence of actual successive halving in an earlier named Siddhāntic tradition.** SS instead starts at Mars = 30 and adds quarters of 30; its 64-grid is a mathematically exact reconstruction. Pauliśa/Paitāmaha halve the *previous disk*, whereas SS adds one fixed increment. Both are dyadic but not the same algorithm.

The Paitāmaha associates its size ranking with visibility thresholds, which increase in successive odd values 9, 11, 13, 15, 17 (n = 1…5). These are visibility parameters, not yojanas. They are mentioned solely to explain the selection of the rank. The lunar threshold is separate. Al-Bīrūnī himself questions whether such a neat halving progression agrees with observation. The ancient record therefore supports a convenient numerical scheme but not a proven physical law.

### 12.2 Brahmagupta — another rank-dependent reciprocal rule

Brahmasphuṭasiddhānta 9.2, as reconstructed from Pingree's Table V.21 [R22], gives the mean angular diameter values that equal 81/k, where k is the visibility parameter above. On the common comparison plane, 15 yojanas per angular division, this is equivalent to D(n) = 1215/(2n+7). The formula is inferred exactly from the five published fractions; the Sanskrit verse has not been independently collated. The lunar baseline of 480 is used as a rounded reference here; it is not forced to reproduce all published lunar angular seconds.

| Graha | k | Exact comparison yojanas | Decimal | Ratio to 480 |
|---|---:|---|---:|---|
| Venus | 9 | 135 | 135 | 9/32 |
| Jupiter | 11 | 1215/11 | 110.454545 | 81/352 |
| Mercury | 13 | 1215/13 | 93.461538 | 81/416 |
| Saturn | 15 | 81 | 81 | 27/160 |
| Mars | 17 | 1215/17 | 71.470588 | 81/544 |

The comparison lengths are calculated, not quoted native linear BSS disk constants. BSS 9.3–4 corrects the size using the planetary distance parameter. Bhāskara II's corresponding apparent diameters (Siddhāntaśiromaṇi 1.10.1) are rounded from the Brahmagupta family [R22]; not the 5n series. His later visibility parameters differ for Venus and Mercury, so do not recompute his stated diameters using the modified thresholds without checking the local rule.

### 12.3 Earlier five Siddhāntas: source-by-source adjudication

Varāhamihira's Pañcasiddhāntikā is an epitome of earlier schools, not the full lost originals. Thibaut and Dvivedi's edition (1889) [R23] and Shukla's historical reconstruction [R24] must remain distinguishable.

| Tradition | Witness | Yojana finding | Limit |
|---|---|---|---|
| Old Saura | Pañcasiddhāntikā IX.15–16 | Editor interprets reduced calculation distances 5347 (Sun), 360 (Moon); numerical constants 5147080 and 333640 | Computational distance units; do not label them physical yojanas without restoration of the scale. Text/edition corrections remain open. |
| Romaka | Pañcasiddhāntikā VIII.14–15 | Solar:lunar mean apparent size = 30:34; on a comparison lunar disk of 480, solar disk = 7200/17 ≈ 423.529412 yojanas | This is derived normalized yojanas, not a stated linear diameter. |
| Pauliśa | Pañcasiddhāntikā VI.4; al-Bīrūnī LV | PS eclipse model has approximate lunar apparent measure 34 per Thibaut; al-Bīrūnī's separate witness = 480 yojanas on the 324000 lunar orbit and Sun 6480 | Not identical recensions; 34 and 32 must not be averaged. |
| Vāsiṣṭha | Pañcasiddhāntikā, Vāsiṣṭha portions | No directly authenticated complete Sun–Moon–Earth diameter set or five-disk sequence in the material retrieved | Pending original verses and separate tradition. |
| Paitāmaha | Pañcasiddhāntikā XII | Calendar-oriented epitome; no full disk sequence authenticated there | Paitāmaha 3.8 in the expanded tradition is separately attested, see §12.1. |
| Varāhamihira's geographical rule | Pañcasiddhāntikā XIII.15–19 | Earth circumference 3200, quadrant 800, one degree 80/9 yojanas | Circumference, not diameter. |

Shukla's later analysis reconstructs the old Saura model with orbital measures scaled down (including a factor 270 in the analysis) and mean solar/lunar apparent values around 32.1/32.2. Thibaut interprets different reduced-distance numerical constants and an omitted factor 30. It would be methodologically wrong to apply either factor indiscriminately to the other edition's numbers. Old Saura ≠ surviving SS without a verse-level concordance.

### 12.4 New Sanskrit commentary — Parameśvara and Sūryadeva Yajvan

**Parameśvara, Bhaṭadīpikā, sixth introductory unit / commentary to the diameter verse (digital segmentation 1.5)** [R25]. The text directly explains the five divisors as *pañcāṃśa-daśāṃśa-pañcadaśāṃśa-viṃśāṃśa-pañcaviṃśāṃśa*, and specifies “śaśikakṣyāsādhitā ete vyāsāḥ” — these diameters are established on the lunar orbit. It gives the division by the mean lunar distance in yojanas and a further correction using the mean of the manda and śīghra karṇas. It also quotes a rule attributed to Maya: “tricatuḥ karṇayutyāptāste dvinnāstrijyayā hṛtāḥ”. The exact normalization and correspondence of the karṇas to SS 7.14 should be collated separately. This is a direct cross-tradition commentarial witness to the same *class* of distance correction, not proof that the SS and Ārya coefficients are identical. The portal's link labeled 1.7 leads to commentary on an unrelated node passage due to numbering; use the actual Sanskrit containing nṛṣi yojanam in 1.5 instead. Its 1.6 also confirms the 96-aṅgula, four-hasta puruṣa.

**Sūryadeva Yajvan, Bhaṭaprakāśa, Gītikā 7** [R26]: independently explains the five natural-language fractions, explicitly distinguishes the Sun and Moon on their own orbits from the remaining planets on the lunar orbit, and grounds the interpretation in observational agreement and continuity of tradition (dṛksaṃvāda / sampradāya). Also confirms 8000 puruṣa per yojana, Earth 1050, Sun 4410, Moon 315. The phrase samārkasamāḥ is interpreted in this commentary as a statement about years and solar revolutions, not as a rule equating disk diameters. The machine translation of the root verse at the same portal misreads the Venus divisor as 10 and the yojana definition as 96 cubits; prefer the Sanskrit and these named commentaries.

**Nīlakaṇṭha Somayājī** [R27]: the digital text inspected is the commentary on the three subsequent pādas; its opening explains why these elucidate Gītikāpāda. The original digital link for Gītikā 7 does not supply a direct commentary on the disk numbers. Thus do not fabricate an independent endorsement from him; a later passage on size calculation remains to be located.

**Balabhadra, commentator on Brahmagupta, quoted in al-Bīrūnī LV** [R21]: al-Bīrūnī reports that the commentator prefers Pauliśa's corrected distance in yojanas as the divisor for solar/lunar apparent size, rather than a fixed mean distance. He gives the Pauliśa constants 22278240 and 1650240, which factor exactly as 6480×3438 and 480×3438, respectively. In a ratio comparison the common 3438 cancels. This is another historical attestation of the common diameter/distance principle and of a disagreement about which distance is used; it is an Arabic-mediated commentary witness, not a directly inspected Sanskrit manuscript.

**Soma, Śākalya, Śrīpati:** the accessible Somasiddhānta editorial explanation [R20] repeats SS planetary numbers, but this is not authenticated as the independent Soma root prescription. The Śākalya quotation is preserved in SS commentary (§7.4); the independent manuscript has not been located. Śrīpati's solar/lunar/earth numbers and the Bhāskara II inheritance are reported in Pingree Tables V.26 and V.45, as well as the earlier comparative table, but the original Śrīpati conjunction diameter verse is still pending.

### 12.5 Corrected native Sun–Moon–Earth figures, without calibration

| Source | Earth diameter | Earth circumference | Sun diameter | Moon diameter | Evidence |
|---|---:|---:|---:|---:|---|
| SS | 1600 | 1600√10 | 6500 | 480 | R5 |
| Āryabhaṭīya | 1050 | — | 4410 | 315 | R6, R7, R26 |
| Mahābhāskarīya, standard values | 1050 | — | 4410 | 315 | R8 |
| Midnight-reckoning comparison reported in BSS editions | 1600 | — | 6480 | 480 | R12/R28; distinct system |
| Pauliśa (al-Bīrūnī) | — | — | 6480 | 480 | R21; Earth 1600 reported by secondary witnesses, direct passage pending |
| Paitāmaha (expanded) | — | 5000 | — | 480 | R22 |
| Brahmagupta | 1581 | 5000 (traditional rule) | 6522 | 480 | R21/R22; lunar baseline rounded |
| Śrīpati | 1581 | — | 6522 | 480 | R22 comparative study |
| Bhāskara II | 1581 | ≈4967 | 6522 | 480 | R22, R29 |
| Varāhamihira | — | 3200 | — | — | R23 |
| Nīlakaṇṭha | — | 3300 (secondary report) | — | — | R29 |
| Kūrma | — | — | 9000 | 18000 (derived) | R30, conditional matching meaning |
| Liṅga | — | — | 9000 | 18000 (derived) | R16, conditional matching meaning |
| Bhāgavata Sanskrit | — | — | 10000 | 12000 | R17 |
| Root Veda Saṃhitās | — | — | — | — | No authenticated numerical diameter in reviewed witnesses |

Al-Bīrūnī clearly distinguishes Brahmagupta 6522 from Pauliśa 6480. The latter also occurs in a midnight-reckoning set reported in published BSS material. The earlier sentence calling 6480 a Brahmagupta variant is therefore superseded: it is not established as an alternative root BSS solar diameter. The 5000 and 3200 Earth circumferences are genuinely different stated numbers; no physical unit has been assumed.

### 12.6 Purāṇic audit — Kūrma Sanskrit and the 3/4 progression

The Sanskrit transcription of Kūrma 41.7–20 [R30] confirms the successive levels and widths in §9.1. Verse 13 explicitly juxtaposes solar viṣkambha 9000 and a three-times vistāra of the maṇḍala, so the latter may represent an approximate circuit measure. Verse 14 doubles the vistāra. If both use the same geometry and same diameter-to-circuit convention, solar diameter 9000 implies lunar diameter 18000; 18000 is not directly printed as a separate lunar viṣkambha. Calling both vistāras diameters without qualification would obscure the text.

Verses 16–17 establish the lunar 1/16 for Venus and the successive removal of one quarter for Jupiter, Mars/Saturn, Mercury. The Kūrma sequence has the different hierarchy Venus > Jupiter > Mars = Saturn > Mercury before any distance reduction. A further conditional model using the levels of verses 7–11 is useful as a falsification test:

| Graha | Fraction of lunar corresponding diameter | Derived diameter | Additive level from Earth | Projected to lunar level 200000 |
|---|---|---:|---:|---:|
| Moon | 1 | 18000 | 200000 | 18000 |
| Venus | 1/16 | 1125 | 700000 | 321.428571 |
| Jupiter | 3/64 | 843.75 | 1100000 | 153.409091 |
| Mercury | 27/1024 | 474.609375 | 500000 | 189.84375 |
| Saturn | 9/256 | 632.8125 | 1300000 | 97.355769 |
| Mars | 9/256 | 632.8125 | 900000 | 140.625 |

All quantities are yojanas; the distance column sums the successive layers. Even when forced into a radial model, the projected rank differs from SS (Mercury precedes Jupiter; Mars precedes Saturn). Thus Kūrma's dyadic fractions cannot simply be identified with SS's 64-part disk structure. The explicit words in verse 19 about decreasing star widths by hundreds of yojanas and verse 20 about a minimum half-yojana are not a planetary projection rule.

Liṅga remains a parallel for the width hierarchy (R16), but its separate distance context has not been matched to this exact calculation. The Viṣṇu and Brahmāṇḍa witnesses have different cosmographical categories; no common physical scale justified. Bhagavata 5.24.2 Sanskrit is corroborated by an independent transcription [R31], with 12 and 13 thousand as the grammatical readings. No verified Śrīdhara commentary supporting the English 20 and 30 thousand was found. The four Vedic witness ledger remains incomplete; no root numerical planetary diameters authenticated, and the Yajurvedic and Sāyaṇa recension searches have not established additional numeric standards.

### 12.7 Common mathematical principle — stronger conclusion, with exact differences

The shared operator is similar-triangle reduction / reciprocal distance, D(projected) = D(native) × R(reference)/R(native). This operator is supported by SS, Bhāskara I, Sūryadeva, Parameśvara and the al-Bīrūnī reports. The shared descending rank for the four Siddhāntic rule families is Venus, Jupiter, Mercury, Saturn, Mars. In the expanded Paitāmaha and BSS, the ranking is explicitly associated with the visibility parameters; the Āryabhaṭīya Gola 4 also gives the same visibility values per Pingree. This is a historical lead for why the same rank is used, not a proof that Ārya's divisor was computed from those thresholds.

| Profile | Moon | Rank law (n = 1…5) | Mathematical family | Exact grid |
|---|---:|---|---|---|
| Paitāmaha / Pauliśa | 480 | 480/2^n | Geometric, ratio 1/2 | 32 units |
| SS | 480 | 480(9−n)/64 | Arithmetic, decrement 7.5 yojanas | 64 units |
| Ārya / Lalla | 480 comparison base | 480/(5n) | Reciprocal of arithmetic sequence | 300 units |
| Brahmagupta | 480 rounded reference | 1215/(2n+7) | Reciprocal of odd visibility parameters | Rational |
| Kūrma | 18000 conditional diameter | 18000/16 × (3/4)^j | Geometric, ratio 3/4, with Mars/Saturn tie | 1024 units, pre-projection |

SS uses powers of two in its fractional structure because the step is exactly 30/4 = 480/64; the 32 subdivision lunar baseline makes this half a native angular division. Āryabhaṭa's varga-nasal encoding supplies integer divisors 5,10,15,20,25 and Bhāskara I explicitly uses them as distance multipliers as well. The earlier Pauliśa witness explicitly uses the power-of-two algorithm; the older Paitāmaha parallels it. The evidence establishes several distinct integer/rational methods applied to one projection problem, but no text inspected explains why each author selected the original constants or establishes a single ancestral formula.

The two dyadic families do not differ by a constant conversion: SS / Paitāmaha for Venus, Jupiter, Mercury, Saturn, Mars is 1/4, 7/16, 3/4, 5/4, 2. Even if all yojanas are scaled consistently, those unequal ratios persist. This is a direct test against the one-conversion hypothesis.

### 12.8 Pending-task ledger (v1.1 checkpoint; superseded by §14.10)

| ID | Result of this pass | Remaining work |
|---|---|---|
| YJ-01/02 | Existing rules retained; cross-commentary strengthened | Independent manuscript variants, not necessary to establish main ratios |
| YJ-03 | Kūrma 41.7–20 Sanskrit verified; additional planet folding tested | Actual geometrical referent of vistāra and independent commentary |
| YJ-04 | Root texts kept separate; no new numerical diameter established | Direct Yajurveda recension and disputed Ṛgveda references |
| YJ-05 | Independent Sanskrit transcription confirms 12/13 thousand | Śrīdhara and other commentary scans |
| YJ-06 | Liṅga parallel retained | Original Sanskrit and distance coordinate collation |
| YJ-07 | Native hierarchy kept separate | Brahmāṇḍa metrology and passages in multiple editions |
| YJ-08 | BSS rank formula reconstructed; older schools and Śrīpati contrasted | Direct BSS 9.2, Śrīpati, Vāsiṣṭha and old Saura critical text |
| YJ-09 | Multiple unit and scale discrepancies strengthened | No universal calibration assumed or proved |
| YJ-10 | Kūrma model calculated and dissimilar rank shown | No explicit Purāṇic commentary authorizing folding identified |
| YJ-11/12 | Four distinct rank laws; Bhāskara and Parameśvara confirm projection | Historical origin of individual coefficients |
| YJ-13 | Śākalya commentary lead retained; Parameśvara adds Maya quotation | Independent Śākalya witness and comparison of karṇa conventions |
| YJ-14 | Pauliśa and expanded Paitāmaha explicitly reconstructed; Romaka and old Saura compared | Original Pauliśa Sanskrit not recovered; direct Paitāmaha 3.8 edition, Vāsiṣṭha |
| YJ-15 | Sāyaṇa number compared but not identified as root Veda | Original Sanskrit and transmission evidence |

### Extended references

- **R21.** Al-Bīrūnī, *India*, trans. Edward Sachau, vol. II, chapter LV, pp. 72–75, Arabic text and translation: https://indike.org/pramana/inf.isl.ar.biruni.tahqiq-ma-lil-hind.55 ; scan: https://gretil.sub.uni-goettingen.de/gretil_elib/Alb9102__Alberuni_India_EN_Sachau_2.pdf#page=76
- **R22.** David Pingree, *History of Mathematical Astronomy in India*, Paitāmaha 3.6–9 and 3.27, Tables V.3, V.8, V.21, V.26, V.44–45; BSS 9.2–4 and Āryabhaṭa Gola 4: https://www.encyclopedia.com/science/dictionaries-thesauruses-pictures-and-press-releases/history-mathematical-astronomy-india
- **R23.** Thibaut and Sudhākara Dvivedi (1889), *Pañcasiddhāntikā*, introduction pp. xxxv ff., chapters VI, VIII, IX, XII, XIII: https://www.wilbourhall.org/pdfs/The_Pafichasiddhantika.pdf ; searchable witness https://www.scribd.com/document/877629604/The-Panchasiddhantika
- **R24.** K. S. Shukla et al., studies of early Siddhāntic astronomy, old Saura and Romaka reconstructions: https://www.wilbourhall.org/sansknet/jyotisha/papers_on_jyothisa/p_jyot.htm
- **R25.** Parameśvara, *Bhaṭadīpikā*, digital section 1.5 (actual diameter commentary) and 1.6 (native puruṣa): https://indike.org/pramana/in.astro.siddhanta.early.aryabhatiya%21paramesvara.1.5 and https://indike.org/pramana/in.astro.siddhanta.early.aryabhatiya%21paramesvara.1.6
- **R26.** Sūryadeva, *Bhaṭaprakāśa* 1.7, direct Sanskrit: https://indike.org/pramana/in.astro.siddhanta.early.aryabhatiya%21suryadeva.1.7
- **R27.** Nīlakaṇṭha, *Āryabhaṭīyabhāṣya*, digital text introduction pp. 3–7: https://indike.org/pramana/in.astro.siddhanta.early.aryabhatiya%21nilakantha
- **R28.** Sharma, *Brahmasphuṭasiddhānta* vol. I, p.86 (midnight day-reckoning values): https://www.ebharatisampat.in/pdfs/ebharati-pdf-1644318865BrahmaSphutaSiddhanta-with-Vasana-Vigyana-RamSwarupSharma-Vol-1_compressed.pdf#page=129
- **R29.** Michel Danino, *Issues in Indian Metrology from Harappa to Bhāskarācārya* (2015), Earth-circumference discussion: https://asc.iitgn.ac.in/assets/publications/research_papers/Issues_in_Indian_Metrology_from_Harappa_to_Bhaskaracharya_M_Danino_2015.pdf ; specific Nīlakaṇṭha circumference retained as a secondary lead, not a direct Sanskrit authentication. See Pingree [R22] for the Brāhma family and Bhāskara II native convention 3927/1250.
- **R30.** Kūrma Purāṇa Pūrvabhāga 41.7–20, Sanskrit transcription: https://dharmasthan.in/books/kurma-purana/purva-bhaga/adhyaya-41
- **R31.** Bhāgavata 5.24.2 independent Sanskrit transcription: https://www.sanskritsahitya.org/srimadbhagavatam/5.24.2


## 13. Restored research illustrations

The previous in-chat graphics were not available as standalone image files. The following eleven illustrations have been reconstructed as self-contained vector images from their data and descriptions, with a twelfth updated chart for the newly established halving sequence. They are illustrations, not manuscript facsimiles. Each embedded SVG includes a caption; viewers that suppress inline SVG may display only the captions and accompanying numerical tables.

### Figure 1. Kūrma: successive solar and lunar levels

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 360" width="860" role="img" aria-label="Kūrma: successive solar and lunar levels" font-family="Arial, Noto Sans Devanagari, sans-serif"><title>Kūrma: successive solar and lunar levels</title><desc>The two distances and corresponding inferred diameters double together. Diagram is schematic.</desc><rect x="0" y="0" width="860" height="360" rx="0" fill="#ffffff" stroke="none"/><text x="25" y="33" font-size="22" fill="#172c42" text-anchor="start" font-weight="bold">Kūrma: successive solar and lunar levels</text><circle cx="195" cy="180" r="125" fill="none" stroke="#287d9f"/><circle cx="195" cy="180" r="62.5" fill="none" stroke="#cf8528"/><circle cx="195" cy="180" r="9" fill="#40896c" stroke="none"/><circle cx="257.5" cy="180" r="10" fill="#cf8528" stroke="none"/><circle cx="320" cy="180" r="20" fill="#287d9f" stroke="none"/><line x1="195" y1="180" x2="320" y2="180" stroke="#526577" stroke-width="1.5" stroke-dasharray="5 4"/><text x="195" y="340" font-size="15" fill="#40896c" text-anchor="middle" font-weight="normal">Earth</text><text x="390" y="102" font-size="19" fill="#cf8528" text-anchor="start" font-weight="normal">Sun: level 100,000; diameter 9,000</text><text x="390" y="141" font-size="19" fill="#287d9f" text-anchor="start" font-weight="normal">Moon: level 200,000; diameter 18,000</text><text x="390" y="181" font-size="18" fill="#172c42" text-anchor="start" font-weight="normal">D / R = 0.09 for both</text><text x="390" y="222" font-size="17" fill="#526577" text-anchor="start" font-weight="normal">Conditional radial interpretation</text><text x="390" y="251" font-size="15" fill="#526577" text-anchor="start" font-weight="normal">Kūrma 41.7–14</text></svg>

*The two distances and corresponding inferred diameters double together. Diagram is schematic.*

### Figure 2. Sun and Moon on a common comparison plane

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 320" width="860" role="img" aria-label="Sun and Moon on a common comparison plane" font-family="Arial, Noto Sans Devanagari, sans-serif"><title>Sun and Moon on a common comparison plane</title><desc>SS solar disk 486.2057 versus lunar 480 yojanas; Kūrma both 9000 at solar level. Each panel has its own scale.</desc><rect x="0" y="0" width="860" height="320" rx="0" fill="#ffffff" stroke="none"/><text x="25" y="33" font-size="22" fill="#172c42" text-anchor="start" font-weight="bold">Sun and Moon on a common comparison plane</text><text x="235" y="75" font-size="19" fill="#172c42" text-anchor="middle" font-weight="normal">Sūrya Siddhānta</text><circle cx="235" cy="170" r="75.969640625" fill="#f7dfad" stroke="#cf8528"/><circle cx="235" cy="170" r="75" fill="none" stroke="#287d9f"/><text x="235" y="265" font-size="17" fill="#cf8528" text-anchor="middle" font-weight="normal">Sun 486.2057</text><text x="235" y="290" font-size="17" fill="#287d9f" text-anchor="middle" font-weight="normal">Moon 480</text><text x="625" y="75" font-size="19" fill="#172c42" text-anchor="middle" font-weight="normal">Kūrma (conditional)</text><circle cx="625" cy="170" r="75.0" fill="#f7dfad" stroke="#cf8528"/><circle cx="625" cy="170" r="75" fill="none" stroke="#40896c"/><text x="625" y="265" font-size="17" fill="#cf8528" text-anchor="middle" font-weight="normal">Sun 9,000</text><text x="625" y="290" font-size="17" fill="#40896c" text-anchor="middle" font-weight="normal">Moon 9,000</text></svg>

*SS solar disk 486.2057 versus lunar 480 yojanas; Kūrma both 9000 at solar level. Each panel has its own scale.*

### Figure 3. SS versus Āryabhaṭīya: planetary yojanas

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 355" width="860" role="img" aria-label="SS versus Āryabhaṭīya: planetary yojanas" font-family="Arial, Noto Sans Devanagari, sans-serif"><title>SS versus Āryabhaṭīya: planetary yojanas</title><desc>Both on a Moon=480 comparison grid. Bars are linear diameters.</desc><rect x="0" y="0" width="860" height="355" rx="0" fill="#ffffff" stroke="none"/><text x="25" y="33" font-size="22" fill="#172c42" text-anchor="start" font-weight="bold">SS versus Āryabhaṭīya: planetary yojanas</text><text x="145" y="68" font-size="16" fill="#287d9f" text-anchor="start" font-weight="normal">SS</text><text x="215" y="68" font-size="16" fill="#cf8528" text-anchor="start" font-weight="normal">Ārya normalized</text><text x="24" y="109" font-size="16" fill="#172c42" text-anchor="start" font-weight="normal">Venus</text><rect x="140" y="90" width="300" height="16" rx="3" fill="#287d9f" stroke="none"/><text x="445" y="103" font-size="14" fill="#287d9f" text-anchor="start" font-weight="normal">60</text><rect x="140" y="110" width="480" height="16" rx="3" fill="#cf8528" stroke="none"/><text x="625" y="123" font-size="14" fill="#cf8528" text-anchor="start" font-weight="normal">96</text><text x="24" y="158" font-size="16" fill="#172c42" text-anchor="start" font-weight="normal">Jupiter</text><rect x="140" y="139" width="262.5" height="16" rx="3" fill="#287d9f" stroke="none"/><text x="407.5" y="152" font-size="14" fill="#287d9f" text-anchor="start" font-weight="normal">52.5</text><rect x="140" y="159" width="240" height="16" rx="3" fill="#cf8528" stroke="none"/><text x="385" y="172" font-size="14" fill="#cf8528" text-anchor="start" font-weight="normal">48</text><text x="24" y="207" font-size="16" fill="#172c42" text-anchor="start" font-weight="normal">Mercury</text><rect x="140" y="188" width="225" height="16" rx="3" fill="#287d9f" stroke="none"/><text x="370" y="201" font-size="14" fill="#287d9f" text-anchor="start" font-weight="normal">45</text><rect x="140" y="208" width="160" height="16" rx="3" fill="#cf8528" stroke="none"/><text x="305" y="221" font-size="14" fill="#cf8528" text-anchor="start" font-weight="normal">32</text><text x="24" y="256" font-size="16" fill="#172c42" text-anchor="start" font-weight="normal">Saturn</text><rect x="140" y="237" width="187.5" height="16" rx="3" fill="#287d9f" stroke="none"/><text x="332.5" y="250" font-size="14" fill="#287d9f" text-anchor="start" font-weight="normal">37.5</text><rect x="140" y="257" width="120" height="16" rx="3" fill="#cf8528" stroke="none"/><text x="265" y="270" font-size="14" fill="#cf8528" text-anchor="start" font-weight="normal">24</text><text x="24" y="305" font-size="16" fill="#172c42" text-anchor="start" font-weight="normal">Mars</text><rect x="140" y="286" width="150" height="16" rx="3" fill="#287d9f" stroke="none"/><text x="295" y="299" font-size="14" fill="#287d9f" text-anchor="start" font-weight="normal">30</text><rect x="140" y="306" width="96.0" height="16" rx="3" fill="#cf8528" stroke="none"/><text x="241.0" y="319" font-size="14" fill="#cf8528" text-anchor="start" font-weight="normal">19.2</text></svg>

*Both on a Moon=480 comparison grid. Bars are linear diameters.*

### Figure 4. SS: 64 equal parts

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 325" width="860" role="img" aria-label="SS: 64 equal parts" font-family="Arial, Noto Sans Devanagari, sans-serif"><title>SS: 64 equal parts</title><desc>One part = 7.5 yojanas; exactly dyadic.</desc><rect x="0" y="0" width="860" height="325" rx="0" fill="#ffffff" stroke="none"/><text x="25" y="33" font-size="22" fill="#172c42" text-anchor="start" font-weight="bold">SS: 64 equal parts</text><text x="130" y="63" font-size="16" fill="#526577" text-anchor="start" font-weight="normal">One part = 7.5 yojanas; exactly dyadic.</text><text x="24" y="101" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">Moon</text><rect x="130" y="85" width="600" height="20" rx="0" fill="#eef3f7" stroke="#526577"/><rect x="130" y="85" width="600.0" height="20" rx="0" fill="#287d9f" stroke="none"/><text x="742" y="101" font-size="14" fill="#172c42" text-anchor="start" font-weight="normal">64/64</text><line x1="139.375" y1="85" x2="139.375" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="148.75" y1="85" x2="148.75" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="158.125" y1="85" x2="158.125" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="167.5" y1="85" x2="167.5" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="176.875" y1="85" x2="176.875" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="186.25" y1="85" x2="186.25" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="195.625" y1="85" x2="195.625" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="205.0" y1="85" x2="205.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="214.375" y1="85" x2="214.375" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="223.75" y1="85" x2="223.75" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="233.125" y1="85" x2="233.125" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="242.5" y1="85" x2="242.5" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="251.875" y1="85" x2="251.875" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="261.25" y1="85" x2="261.25" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="270.625" y1="85" x2="270.625" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="280.0" y1="85" x2="280.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="289.375" y1="85" x2="289.375" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="298.75" y1="85" x2="298.75" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="308.125" y1="85" x2="308.125" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="317.5" y1="85" x2="317.5" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="326.875" y1="85" x2="326.875" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="336.25" y1="85" x2="336.25" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="345.625" y1="85" x2="345.625" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="355.0" y1="85" x2="355.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="364.375" y1="85" x2="364.375" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="373.75" y1="85" x2="373.75" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="383.125" y1="85" x2="383.125" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="392.5" y1="85" x2="392.5" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="401.875" y1="85" x2="401.875" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="411.25" y1="85" x2="411.25" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="420.625" y1="85" x2="420.625" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="430.0" y1="85" x2="430.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="439.375" y1="85" x2="439.375" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="448.75" y1="85" x2="448.75" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="458.125" y1="85" x2="458.125" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="467.5" y1="85" x2="467.5" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="476.875" y1="85" x2="476.875" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="486.25" y1="85" x2="486.25" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="495.625" y1="85" x2="495.625" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="505.0" y1="85" x2="505.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="514.375" y1="85" x2="514.375" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="523.75" y1="85" x2="523.75" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="533.125" y1="85" x2="533.125" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="542.5" y1="85" x2="542.5" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="551.875" y1="85" x2="551.875" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="561.25" y1="85" x2="561.25" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="570.625" y1="85" x2="570.625" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="580.0" y1="85" x2="580.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="589.375" y1="85" x2="589.375" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="598.75" y1="85" x2="598.75" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="608.125" y1="85" x2="608.125" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="617.5" y1="85" x2="617.5" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="626.875" y1="85" x2="626.875" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="636.25" y1="85" x2="636.25" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="645.625" y1="85" x2="645.625" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="655.0" y1="85" x2="655.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="664.375" y1="85" x2="664.375" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="673.75" y1="85" x2="673.75" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="683.125" y1="85" x2="683.125" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="692.5" y1="85" x2="692.5" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="701.875" y1="85" x2="701.875" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="711.25" y1="85" x2="711.25" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="720.625" y1="85" x2="720.625" y2="105" stroke="#ffffff" stroke-width="0.45"/><text x="24" y="139" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">Venus</text><rect x="130" y="123" width="600" height="20" rx="0" fill="#eef3f7" stroke="#526577"/><rect x="130" y="123" width="75.0" height="20" rx="0" fill="#287d9f" stroke="none"/><text x="742" y="139" font-size="14" fill="#172c42" text-anchor="start" font-weight="normal">8/64</text><line x1="139.375" y1="123" x2="139.375" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="148.75" y1="123" x2="148.75" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="158.125" y1="123" x2="158.125" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="167.5" y1="123" x2="167.5" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="176.875" y1="123" x2="176.875" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="186.25" y1="123" x2="186.25" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="195.625" y1="123" x2="195.625" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="205.0" y1="123" x2="205.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="214.375" y1="123" x2="214.375" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="223.75" y1="123" x2="223.75" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="233.125" y1="123" x2="233.125" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="242.5" y1="123" x2="242.5" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="251.875" y1="123" x2="251.875" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="261.25" y1="123" x2="261.25" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="270.625" y1="123" x2="270.625" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="280.0" y1="123" x2="280.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="289.375" y1="123" x2="289.375" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="298.75" y1="123" x2="298.75" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="308.125" y1="123" x2="308.125" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="317.5" y1="123" x2="317.5" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="326.875" y1="123" x2="326.875" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="336.25" y1="123" x2="336.25" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="345.625" y1="123" x2="345.625" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="355.0" y1="123" x2="355.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="364.375" y1="123" x2="364.375" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="373.75" y1="123" x2="373.75" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="383.125" y1="123" x2="383.125" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="392.5" y1="123" x2="392.5" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="401.875" y1="123" x2="401.875" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="411.25" y1="123" x2="411.25" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="420.625" y1="123" x2="420.625" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="430.0" y1="123" x2="430.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="439.375" y1="123" x2="439.375" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="448.75" y1="123" x2="448.75" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="458.125" y1="123" x2="458.125" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="467.5" y1="123" x2="467.5" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="476.875" y1="123" x2="476.875" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="486.25" y1="123" x2="486.25" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="495.625" y1="123" x2="495.625" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="505.0" y1="123" x2="505.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="514.375" y1="123" x2="514.375" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="523.75" y1="123" x2="523.75" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="533.125" y1="123" x2="533.125" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="542.5" y1="123" x2="542.5" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="551.875" y1="123" x2="551.875" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="561.25" y1="123" x2="561.25" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="570.625" y1="123" x2="570.625" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="580.0" y1="123" x2="580.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="589.375" y1="123" x2="589.375" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="598.75" y1="123" x2="598.75" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="608.125" y1="123" x2="608.125" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="617.5" y1="123" x2="617.5" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="626.875" y1="123" x2="626.875" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="636.25" y1="123" x2="636.25" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="645.625" y1="123" x2="645.625" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="655.0" y1="123" x2="655.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="664.375" y1="123" x2="664.375" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="673.75" y1="123" x2="673.75" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="683.125" y1="123" x2="683.125" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="692.5" y1="123" x2="692.5" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="701.875" y1="123" x2="701.875" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="711.25" y1="123" x2="711.25" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="720.625" y1="123" x2="720.625" y2="143" stroke="#ffffff" stroke-width="0.45"/><text x="24" y="177" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">Jupiter</text><rect x="130" y="161" width="600" height="20" rx="0" fill="#eef3f7" stroke="#526577"/><rect x="130" y="161" width="65.625" height="20" rx="0" fill="#287d9f" stroke="none"/><text x="742" y="177" font-size="14" fill="#172c42" text-anchor="start" font-weight="normal">7/64</text><line x1="139.375" y1="161" x2="139.375" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="148.75" y1="161" x2="148.75" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="158.125" y1="161" x2="158.125" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="167.5" y1="161" x2="167.5" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="176.875" y1="161" x2="176.875" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="186.25" y1="161" x2="186.25" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="195.625" y1="161" x2="195.625" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="205.0" y1="161" x2="205.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="214.375" y1="161" x2="214.375" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="223.75" y1="161" x2="223.75" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="233.125" y1="161" x2="233.125" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="242.5" y1="161" x2="242.5" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="251.875" y1="161" x2="251.875" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="261.25" y1="161" x2="261.25" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="270.625" y1="161" x2="270.625" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="280.0" y1="161" x2="280.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="289.375" y1="161" x2="289.375" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="298.75" y1="161" x2="298.75" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="308.125" y1="161" x2="308.125" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="317.5" y1="161" x2="317.5" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="326.875" y1="161" x2="326.875" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="336.25" y1="161" x2="336.25" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="345.625" y1="161" x2="345.625" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="355.0" y1="161" x2="355.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="364.375" y1="161" x2="364.375" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="373.75" y1="161" x2="373.75" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="383.125" y1="161" x2="383.125" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="392.5" y1="161" x2="392.5" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="401.875" y1="161" x2="401.875" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="411.25" y1="161" x2="411.25" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="420.625" y1="161" x2="420.625" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="430.0" y1="161" x2="430.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="439.375" y1="161" x2="439.375" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="448.75" y1="161" x2="448.75" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="458.125" y1="161" x2="458.125" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="467.5" y1="161" x2="467.5" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="476.875" y1="161" x2="476.875" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="486.25" y1="161" x2="486.25" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="495.625" y1="161" x2="495.625" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="505.0" y1="161" x2="505.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="514.375" y1="161" x2="514.375" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="523.75" y1="161" x2="523.75" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="533.125" y1="161" x2="533.125" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="542.5" y1="161" x2="542.5" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="551.875" y1="161" x2="551.875" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="561.25" y1="161" x2="561.25" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="570.625" y1="161" x2="570.625" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="580.0" y1="161" x2="580.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="589.375" y1="161" x2="589.375" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="598.75" y1="161" x2="598.75" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="608.125" y1="161" x2="608.125" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="617.5" y1="161" x2="617.5" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="626.875" y1="161" x2="626.875" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="636.25" y1="161" x2="636.25" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="645.625" y1="161" x2="645.625" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="655.0" y1="161" x2="655.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="664.375" y1="161" x2="664.375" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="673.75" y1="161" x2="673.75" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="683.125" y1="161" x2="683.125" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="692.5" y1="161" x2="692.5" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="701.875" y1="161" x2="701.875" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="711.25" y1="161" x2="711.25" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="720.625" y1="161" x2="720.625" y2="181" stroke="#ffffff" stroke-width="0.45"/><text x="24" y="215" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">Mercury</text><rect x="130" y="199" width="600" height="20" rx="0" fill="#eef3f7" stroke="#526577"/><rect x="130" y="199" width="56.25" height="20" rx="0" fill="#287d9f" stroke="none"/><text x="742" y="215" font-size="14" fill="#172c42" text-anchor="start" font-weight="normal">6/64</text><line x1="139.375" y1="199" x2="139.375" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="148.75" y1="199" x2="148.75" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="158.125" y1="199" x2="158.125" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="167.5" y1="199" x2="167.5" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="176.875" y1="199" x2="176.875" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="186.25" y1="199" x2="186.25" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="195.625" y1="199" x2="195.625" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="205.0" y1="199" x2="205.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="214.375" y1="199" x2="214.375" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="223.75" y1="199" x2="223.75" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="233.125" y1="199" x2="233.125" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="242.5" y1="199" x2="242.5" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="251.875" y1="199" x2="251.875" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="261.25" y1="199" x2="261.25" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="270.625" y1="199" x2="270.625" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="280.0" y1="199" x2="280.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="289.375" y1="199" x2="289.375" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="298.75" y1="199" x2="298.75" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="308.125" y1="199" x2="308.125" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="317.5" y1="199" x2="317.5" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="326.875" y1="199" x2="326.875" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="336.25" y1="199" x2="336.25" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="345.625" y1="199" x2="345.625" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="355.0" y1="199" x2="355.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="364.375" y1="199" x2="364.375" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="373.75" y1="199" x2="373.75" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="383.125" y1="199" x2="383.125" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="392.5" y1="199" x2="392.5" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="401.875" y1="199" x2="401.875" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="411.25" y1="199" x2="411.25" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="420.625" y1="199" x2="420.625" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="430.0" y1="199" x2="430.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="439.375" y1="199" x2="439.375" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="448.75" y1="199" x2="448.75" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="458.125" y1="199" x2="458.125" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="467.5" y1="199" x2="467.5" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="476.875" y1="199" x2="476.875" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="486.25" y1="199" x2="486.25" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="495.625" y1="199" x2="495.625" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="505.0" y1="199" x2="505.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="514.375" y1="199" x2="514.375" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="523.75" y1="199" x2="523.75" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="533.125" y1="199" x2="533.125" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="542.5" y1="199" x2="542.5" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="551.875" y1="199" x2="551.875" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="561.25" y1="199" x2="561.25" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="570.625" y1="199" x2="570.625" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="580.0" y1="199" x2="580.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="589.375" y1="199" x2="589.375" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="598.75" y1="199" x2="598.75" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="608.125" y1="199" x2="608.125" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="617.5" y1="199" x2="617.5" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="626.875" y1="199" x2="626.875" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="636.25" y1="199" x2="636.25" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="645.625" y1="199" x2="645.625" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="655.0" y1="199" x2="655.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="664.375" y1="199" x2="664.375" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="673.75" y1="199" x2="673.75" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="683.125" y1="199" x2="683.125" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="692.5" y1="199" x2="692.5" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="701.875" y1="199" x2="701.875" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="711.25" y1="199" x2="711.25" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="720.625" y1="199" x2="720.625" y2="219" stroke="#ffffff" stroke-width="0.45"/><text x="24" y="253" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">Saturn</text><rect x="130" y="237" width="600" height="20" rx="0" fill="#eef3f7" stroke="#526577"/><rect x="130" y="237" width="46.875" height="20" rx="0" fill="#287d9f" stroke="none"/><text x="742" y="253" font-size="14" fill="#172c42" text-anchor="start" font-weight="normal">5/64</text><line x1="139.375" y1="237" x2="139.375" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="148.75" y1="237" x2="148.75" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="158.125" y1="237" x2="158.125" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="167.5" y1="237" x2="167.5" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="176.875" y1="237" x2="176.875" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="186.25" y1="237" x2="186.25" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="195.625" y1="237" x2="195.625" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="205.0" y1="237" x2="205.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="214.375" y1="237" x2="214.375" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="223.75" y1="237" x2="223.75" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="233.125" y1="237" x2="233.125" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="242.5" y1="237" x2="242.5" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="251.875" y1="237" x2="251.875" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="261.25" y1="237" x2="261.25" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="270.625" y1="237" x2="270.625" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="280.0" y1="237" x2="280.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="289.375" y1="237" x2="289.375" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="298.75" y1="237" x2="298.75" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="308.125" y1="237" x2="308.125" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="317.5" y1="237" x2="317.5" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="326.875" y1="237" x2="326.875" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="336.25" y1="237" x2="336.25" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="345.625" y1="237" x2="345.625" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="355.0" y1="237" x2="355.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="364.375" y1="237" x2="364.375" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="373.75" y1="237" x2="373.75" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="383.125" y1="237" x2="383.125" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="392.5" y1="237" x2="392.5" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="401.875" y1="237" x2="401.875" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="411.25" y1="237" x2="411.25" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="420.625" y1="237" x2="420.625" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="430.0" y1="237" x2="430.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="439.375" y1="237" x2="439.375" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="448.75" y1="237" x2="448.75" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="458.125" y1="237" x2="458.125" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="467.5" y1="237" x2="467.5" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="476.875" y1="237" x2="476.875" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="486.25" y1="237" x2="486.25" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="495.625" y1="237" x2="495.625" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="505.0" y1="237" x2="505.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="514.375" y1="237" x2="514.375" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="523.75" y1="237" x2="523.75" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="533.125" y1="237" x2="533.125" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="542.5" y1="237" x2="542.5" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="551.875" y1="237" x2="551.875" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="561.25" y1="237" x2="561.25" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="570.625" y1="237" x2="570.625" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="580.0" y1="237" x2="580.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="589.375" y1="237" x2="589.375" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="598.75" y1="237" x2="598.75" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="608.125" y1="237" x2="608.125" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="617.5" y1="237" x2="617.5" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="626.875" y1="237" x2="626.875" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="636.25" y1="237" x2="636.25" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="645.625" y1="237" x2="645.625" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="655.0" y1="237" x2="655.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="664.375" y1="237" x2="664.375" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="673.75" y1="237" x2="673.75" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="683.125" y1="237" x2="683.125" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="692.5" y1="237" x2="692.5" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="701.875" y1="237" x2="701.875" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="711.25" y1="237" x2="711.25" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="720.625" y1="237" x2="720.625" y2="257" stroke="#ffffff" stroke-width="0.45"/><text x="24" y="291" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">Mars</text><rect x="130" y="275" width="600" height="20" rx="0" fill="#eef3f7" stroke="#526577"/><rect x="130" y="275" width="37.5" height="20" rx="0" fill="#287d9f" stroke="none"/><text x="742" y="291" font-size="14" fill="#172c42" text-anchor="start" font-weight="normal">4/64</text><line x1="139.375" y1="275" x2="139.375" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="148.75" y1="275" x2="148.75" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="158.125" y1="275" x2="158.125" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="167.5" y1="275" x2="167.5" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="176.875" y1="275" x2="176.875" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="186.25" y1="275" x2="186.25" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="195.625" y1="275" x2="195.625" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="205.0" y1="275" x2="205.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="214.375" y1="275" x2="214.375" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="223.75" y1="275" x2="223.75" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="233.125" y1="275" x2="233.125" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="242.5" y1="275" x2="242.5" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="251.875" y1="275" x2="251.875" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="261.25" y1="275" x2="261.25" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="270.625" y1="275" x2="270.625" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="280.0" y1="275" x2="280.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="289.375" y1="275" x2="289.375" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="298.75" y1="275" x2="298.75" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="308.125" y1="275" x2="308.125" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="317.5" y1="275" x2="317.5" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="326.875" y1="275" x2="326.875" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="336.25" y1="275" x2="336.25" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="345.625" y1="275" x2="345.625" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="355.0" y1="275" x2="355.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="364.375" y1="275" x2="364.375" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="373.75" y1="275" x2="373.75" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="383.125" y1="275" x2="383.125" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="392.5" y1="275" x2="392.5" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="401.875" y1="275" x2="401.875" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="411.25" y1="275" x2="411.25" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="420.625" y1="275" x2="420.625" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="430.0" y1="275" x2="430.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="439.375" y1="275" x2="439.375" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="448.75" y1="275" x2="448.75" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="458.125" y1="275" x2="458.125" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="467.5" y1="275" x2="467.5" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="476.875" y1="275" x2="476.875" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="486.25" y1="275" x2="486.25" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="495.625" y1="275" x2="495.625" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="505.0" y1="275" x2="505.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="514.375" y1="275" x2="514.375" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="523.75" y1="275" x2="523.75" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="533.125" y1="275" x2="533.125" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="542.5" y1="275" x2="542.5" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="551.875" y1="275" x2="551.875" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="561.25" y1="275" x2="561.25" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="570.625" y1="275" x2="570.625" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="580.0" y1="275" x2="580.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="589.375" y1="275" x2="589.375" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="598.75" y1="275" x2="598.75" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="608.125" y1="275" x2="608.125" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="617.5" y1="275" x2="617.5" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="626.875" y1="275" x2="626.875" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="636.25" y1="275" x2="636.25" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="645.625" y1="275" x2="645.625" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="655.0" y1="275" x2="655.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="664.375" y1="275" x2="664.375" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="673.75" y1="275" x2="673.75" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="683.125" y1="275" x2="683.125" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="692.5" y1="275" x2="692.5" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="701.875" y1="275" x2="701.875" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="711.25" y1="275" x2="711.25" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="720.625" y1="275" x2="720.625" y2="295" stroke="#ffffff" stroke-width="0.45"/></svg>

*One part = 7.5 yojanas; exactly dyadic.*

### Figure 5. Āryabhaṭīya: 300 equal parts

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 325" width="860" role="img" aria-label="Āryabhaṭīya: 300 equal parts" font-family="Arial, Noto Sans Devanagari, sans-serif"><title>Āryabhaṭīya: 300 equal parts</title><desc>One part = 1.05 native yojanas; Moon=315.</desc><rect x="0" y="0" width="860" height="325" rx="0" fill="#ffffff" stroke="none"/><text x="25" y="33" font-size="22" fill="#172c42" text-anchor="start" font-weight="bold">Āryabhaṭīya: 300 equal parts</text><text x="130" y="63" font-size="16" fill="#526577" text-anchor="start" font-weight="normal">One part = 1.05 native yojanas; Moon=315.</text><text x="24" y="101" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">Moon</text><rect x="130" y="85" width="600" height="20" rx="0" fill="#eef3f7" stroke="#526577"/><rect x="130" y="85" width="600.0" height="20" rx="0" fill="#cf8528" stroke="none"/><text x="742" y="101" font-size="14" fill="#172c42" text-anchor="start" font-weight="normal">300/300</text><line x1="140.0" y1="85" x2="140.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="150.0" y1="85" x2="150.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="160.0" y1="85" x2="160.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="170.0" y1="85" x2="170.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="180.0" y1="85" x2="180.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="190.0" y1="85" x2="190.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="200.0" y1="85" x2="200.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="210.0" y1="85" x2="210.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="220.0" y1="85" x2="220.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="230.0" y1="85" x2="230.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="240.0" y1="85" x2="240.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="250.0" y1="85" x2="250.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="260.0" y1="85" x2="260.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="270.0" y1="85" x2="270.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="280.0" y1="85" x2="280.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="290.0" y1="85" x2="290.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="300.0" y1="85" x2="300.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="310.0" y1="85" x2="310.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="320.0" y1="85" x2="320.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="330.0" y1="85" x2="330.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="340.0" y1="85" x2="340.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="350.0" y1="85" x2="350.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="360.0" y1="85" x2="360.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="370.0" y1="85" x2="370.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="380.0" y1="85" x2="380.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="390.0" y1="85" x2="390.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="400.0" y1="85" x2="400.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="410.0" y1="85" x2="410.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="420.0" y1="85" x2="420.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="430.0" y1="85" x2="430.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="440.0" y1="85" x2="440.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="450.0" y1="85" x2="450.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="460.0" y1="85" x2="460.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="470.0" y1="85" x2="470.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="480.0" y1="85" x2="480.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="490.0" y1="85" x2="490.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="500.0" y1="85" x2="500.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="510.0" y1="85" x2="510.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="520.0" y1="85" x2="520.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="530.0" y1="85" x2="530.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="540.0" y1="85" x2="540.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="550.0" y1="85" x2="550.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="560.0" y1="85" x2="560.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="570.0" y1="85" x2="570.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="580.0" y1="85" x2="580.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="590.0" y1="85" x2="590.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="600.0" y1="85" x2="600.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="610.0" y1="85" x2="610.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="620.0" y1="85" x2="620.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="630.0" y1="85" x2="630.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="640.0" y1="85" x2="640.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="650.0" y1="85" x2="650.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="660.0" y1="85" x2="660.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="670.0" y1="85" x2="670.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="680.0" y1="85" x2="680.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="690.0" y1="85" x2="690.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="700.0" y1="85" x2="700.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="710.0" y1="85" x2="710.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><line x1="720.0" y1="85" x2="720.0" y2="105" stroke="#ffffff" stroke-width="0.45"/><text x="24" y="139" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">Venus</text><rect x="130" y="123" width="600" height="20" rx="0" fill="#eef3f7" stroke="#526577"/><rect x="130" y="123" width="120.0" height="20" rx="0" fill="#cf8528" stroke="none"/><text x="742" y="139" font-size="14" fill="#172c42" text-anchor="start" font-weight="normal">60/300</text><line x1="140.0" y1="123" x2="140.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="150.0" y1="123" x2="150.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="160.0" y1="123" x2="160.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="170.0" y1="123" x2="170.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="180.0" y1="123" x2="180.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="190.0" y1="123" x2="190.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="200.0" y1="123" x2="200.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="210.0" y1="123" x2="210.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="220.0" y1="123" x2="220.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="230.0" y1="123" x2="230.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="240.0" y1="123" x2="240.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="250.0" y1="123" x2="250.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="260.0" y1="123" x2="260.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="270.0" y1="123" x2="270.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="280.0" y1="123" x2="280.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="290.0" y1="123" x2="290.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="300.0" y1="123" x2="300.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="310.0" y1="123" x2="310.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="320.0" y1="123" x2="320.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="330.0" y1="123" x2="330.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="340.0" y1="123" x2="340.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="350.0" y1="123" x2="350.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="360.0" y1="123" x2="360.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="370.0" y1="123" x2="370.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="380.0" y1="123" x2="380.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="390.0" y1="123" x2="390.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="400.0" y1="123" x2="400.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="410.0" y1="123" x2="410.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="420.0" y1="123" x2="420.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="430.0" y1="123" x2="430.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="440.0" y1="123" x2="440.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="450.0" y1="123" x2="450.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="460.0" y1="123" x2="460.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="470.0" y1="123" x2="470.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="480.0" y1="123" x2="480.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="490.0" y1="123" x2="490.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="500.0" y1="123" x2="500.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="510.0" y1="123" x2="510.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="520.0" y1="123" x2="520.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="530.0" y1="123" x2="530.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="540.0" y1="123" x2="540.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="550.0" y1="123" x2="550.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="560.0" y1="123" x2="560.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="570.0" y1="123" x2="570.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="580.0" y1="123" x2="580.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="590.0" y1="123" x2="590.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="600.0" y1="123" x2="600.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="610.0" y1="123" x2="610.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="620.0" y1="123" x2="620.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="630.0" y1="123" x2="630.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="640.0" y1="123" x2="640.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="650.0" y1="123" x2="650.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="660.0" y1="123" x2="660.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="670.0" y1="123" x2="670.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="680.0" y1="123" x2="680.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="690.0" y1="123" x2="690.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="700.0" y1="123" x2="700.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="710.0" y1="123" x2="710.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><line x1="720.0" y1="123" x2="720.0" y2="143" stroke="#ffffff" stroke-width="0.45"/><text x="24" y="177" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">Jupiter</text><rect x="130" y="161" width="600" height="20" rx="0" fill="#eef3f7" stroke="#526577"/><rect x="130" y="161" width="60.0" height="20" rx="0" fill="#cf8528" stroke="none"/><text x="742" y="177" font-size="14" fill="#172c42" text-anchor="start" font-weight="normal">30/300</text><line x1="140.0" y1="161" x2="140.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="150.0" y1="161" x2="150.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="160.0" y1="161" x2="160.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="170.0" y1="161" x2="170.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="180.0" y1="161" x2="180.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="190.0" y1="161" x2="190.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="200.0" y1="161" x2="200.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="210.0" y1="161" x2="210.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="220.0" y1="161" x2="220.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="230.0" y1="161" x2="230.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="240.0" y1="161" x2="240.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="250.0" y1="161" x2="250.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="260.0" y1="161" x2="260.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="270.0" y1="161" x2="270.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="280.0" y1="161" x2="280.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="290.0" y1="161" x2="290.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="300.0" y1="161" x2="300.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="310.0" y1="161" x2="310.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="320.0" y1="161" x2="320.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="330.0" y1="161" x2="330.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="340.0" y1="161" x2="340.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="350.0" y1="161" x2="350.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="360.0" y1="161" x2="360.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="370.0" y1="161" x2="370.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="380.0" y1="161" x2="380.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="390.0" y1="161" x2="390.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="400.0" y1="161" x2="400.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="410.0" y1="161" x2="410.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="420.0" y1="161" x2="420.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="430.0" y1="161" x2="430.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="440.0" y1="161" x2="440.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="450.0" y1="161" x2="450.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="460.0" y1="161" x2="460.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="470.0" y1="161" x2="470.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="480.0" y1="161" x2="480.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="490.0" y1="161" x2="490.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="500.0" y1="161" x2="500.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="510.0" y1="161" x2="510.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="520.0" y1="161" x2="520.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="530.0" y1="161" x2="530.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="540.0" y1="161" x2="540.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="550.0" y1="161" x2="550.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="560.0" y1="161" x2="560.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="570.0" y1="161" x2="570.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="580.0" y1="161" x2="580.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="590.0" y1="161" x2="590.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="600.0" y1="161" x2="600.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="610.0" y1="161" x2="610.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="620.0" y1="161" x2="620.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="630.0" y1="161" x2="630.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="640.0" y1="161" x2="640.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="650.0" y1="161" x2="650.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="660.0" y1="161" x2="660.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="670.0" y1="161" x2="670.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="680.0" y1="161" x2="680.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="690.0" y1="161" x2="690.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="700.0" y1="161" x2="700.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="710.0" y1="161" x2="710.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><line x1="720.0" y1="161" x2="720.0" y2="181" stroke="#ffffff" stroke-width="0.45"/><text x="24" y="215" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">Mercury</text><rect x="130" y="199" width="600" height="20" rx="0" fill="#eef3f7" stroke="#526577"/><rect x="130" y="199" width="40.0" height="20" rx="0" fill="#cf8528" stroke="none"/><text x="742" y="215" font-size="14" fill="#172c42" text-anchor="start" font-weight="normal">20/300</text><line x1="140.0" y1="199" x2="140.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="150.0" y1="199" x2="150.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="160.0" y1="199" x2="160.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="170.0" y1="199" x2="170.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="180.0" y1="199" x2="180.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="190.0" y1="199" x2="190.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="200.0" y1="199" x2="200.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="210.0" y1="199" x2="210.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="220.0" y1="199" x2="220.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="230.0" y1="199" x2="230.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="240.0" y1="199" x2="240.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="250.0" y1="199" x2="250.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="260.0" y1="199" x2="260.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="270.0" y1="199" x2="270.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="280.0" y1="199" x2="280.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="290.0" y1="199" x2="290.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="300.0" y1="199" x2="300.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="310.0" y1="199" x2="310.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="320.0" y1="199" x2="320.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="330.0" y1="199" x2="330.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="340.0" y1="199" x2="340.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="350.0" y1="199" x2="350.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="360.0" y1="199" x2="360.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="370.0" y1="199" x2="370.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="380.0" y1="199" x2="380.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="390.0" y1="199" x2="390.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="400.0" y1="199" x2="400.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="410.0" y1="199" x2="410.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="420.0" y1="199" x2="420.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="430.0" y1="199" x2="430.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="440.0" y1="199" x2="440.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="450.0" y1="199" x2="450.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="460.0" y1="199" x2="460.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="470.0" y1="199" x2="470.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="480.0" y1="199" x2="480.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="490.0" y1="199" x2="490.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="500.0" y1="199" x2="500.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="510.0" y1="199" x2="510.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="520.0" y1="199" x2="520.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="530.0" y1="199" x2="530.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="540.0" y1="199" x2="540.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="550.0" y1="199" x2="550.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="560.0" y1="199" x2="560.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="570.0" y1="199" x2="570.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="580.0" y1="199" x2="580.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="590.0" y1="199" x2="590.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="600.0" y1="199" x2="600.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="610.0" y1="199" x2="610.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="620.0" y1="199" x2="620.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="630.0" y1="199" x2="630.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="640.0" y1="199" x2="640.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="650.0" y1="199" x2="650.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="660.0" y1="199" x2="660.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="670.0" y1="199" x2="670.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="680.0" y1="199" x2="680.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="690.0" y1="199" x2="690.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="700.0" y1="199" x2="700.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="710.0" y1="199" x2="710.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><line x1="720.0" y1="199" x2="720.0" y2="219" stroke="#ffffff" stroke-width="0.45"/><text x="24" y="253" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">Saturn</text><rect x="130" y="237" width="600" height="20" rx="0" fill="#eef3f7" stroke="#526577"/><rect x="130" y="237" width="30.0" height="20" rx="0" fill="#cf8528" stroke="none"/><text x="742" y="253" font-size="14" fill="#172c42" text-anchor="start" font-weight="normal">15/300</text><line x1="140.0" y1="237" x2="140.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="150.0" y1="237" x2="150.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="160.0" y1="237" x2="160.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="170.0" y1="237" x2="170.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="180.0" y1="237" x2="180.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="190.0" y1="237" x2="190.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="200.0" y1="237" x2="200.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="210.0" y1="237" x2="210.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="220.0" y1="237" x2="220.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="230.0" y1="237" x2="230.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="240.0" y1="237" x2="240.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="250.0" y1="237" x2="250.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="260.0" y1="237" x2="260.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="270.0" y1="237" x2="270.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="280.0" y1="237" x2="280.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="290.0" y1="237" x2="290.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="300.0" y1="237" x2="300.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="310.0" y1="237" x2="310.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="320.0" y1="237" x2="320.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="330.0" y1="237" x2="330.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="340.0" y1="237" x2="340.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="350.0" y1="237" x2="350.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="360.0" y1="237" x2="360.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="370.0" y1="237" x2="370.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="380.0" y1="237" x2="380.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="390.0" y1="237" x2="390.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="400.0" y1="237" x2="400.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="410.0" y1="237" x2="410.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="420.0" y1="237" x2="420.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="430.0" y1="237" x2="430.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="440.0" y1="237" x2="440.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="450.0" y1="237" x2="450.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="460.0" y1="237" x2="460.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="470.0" y1="237" x2="470.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="480.0" y1="237" x2="480.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="490.0" y1="237" x2="490.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="500.0" y1="237" x2="500.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="510.0" y1="237" x2="510.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="520.0" y1="237" x2="520.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="530.0" y1="237" x2="530.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="540.0" y1="237" x2="540.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="550.0" y1="237" x2="550.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="560.0" y1="237" x2="560.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="570.0" y1="237" x2="570.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="580.0" y1="237" x2="580.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="590.0" y1="237" x2="590.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="600.0" y1="237" x2="600.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="610.0" y1="237" x2="610.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="620.0" y1="237" x2="620.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="630.0" y1="237" x2="630.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="640.0" y1="237" x2="640.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="650.0" y1="237" x2="650.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="660.0" y1="237" x2="660.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="670.0" y1="237" x2="670.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="680.0" y1="237" x2="680.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="690.0" y1="237" x2="690.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="700.0" y1="237" x2="700.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="710.0" y1="237" x2="710.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><line x1="720.0" y1="237" x2="720.0" y2="257" stroke="#ffffff" stroke-width="0.45"/><text x="24" y="291" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">Mars</text><rect x="130" y="275" width="600" height="20" rx="0" fill="#eef3f7" stroke="#526577"/><rect x="130" y="275" width="24.0" height="20" rx="0" fill="#cf8528" stroke="none"/><text x="742" y="291" font-size="14" fill="#172c42" text-anchor="start" font-weight="normal">12/300</text><line x1="140.0" y1="275" x2="140.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="150.0" y1="275" x2="150.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="160.0" y1="275" x2="160.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="170.0" y1="275" x2="170.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="180.0" y1="275" x2="180.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="190.0" y1="275" x2="190.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="200.0" y1="275" x2="200.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="210.0" y1="275" x2="210.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="220.0" y1="275" x2="220.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="230.0" y1="275" x2="230.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="240.0" y1="275" x2="240.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="250.0" y1="275" x2="250.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="260.0" y1="275" x2="260.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="270.0" y1="275" x2="270.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="280.0" y1="275" x2="280.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="290.0" y1="275" x2="290.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="300.0" y1="275" x2="300.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="310.0" y1="275" x2="310.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="320.0" y1="275" x2="320.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="330.0" y1="275" x2="330.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="340.0" y1="275" x2="340.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="350.0" y1="275" x2="350.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="360.0" y1="275" x2="360.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="370.0" y1="275" x2="370.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="380.0" y1="275" x2="380.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="390.0" y1="275" x2="390.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="400.0" y1="275" x2="400.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="410.0" y1="275" x2="410.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="420.0" y1="275" x2="420.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="430.0" y1="275" x2="430.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="440.0" y1="275" x2="440.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="450.0" y1="275" x2="450.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="460.0" y1="275" x2="460.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="470.0" y1="275" x2="470.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="480.0" y1="275" x2="480.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="490.0" y1="275" x2="490.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="500.0" y1="275" x2="500.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="510.0" y1="275" x2="510.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="520.0" y1="275" x2="520.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="530.0" y1="275" x2="530.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="540.0" y1="275" x2="540.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="550.0" y1="275" x2="550.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="560.0" y1="275" x2="560.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="570.0" y1="275" x2="570.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="580.0" y1="275" x2="580.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="590.0" y1="275" x2="590.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="600.0" y1="275" x2="600.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="610.0" y1="275" x2="610.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="620.0" y1="275" x2="620.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="630.0" y1="275" x2="630.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="640.0" y1="275" x2="640.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="650.0" y1="275" x2="650.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="660.0" y1="275" x2="660.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="670.0" y1="275" x2="670.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="680.0" y1="275" x2="680.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="690.0" y1="275" x2="690.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="700.0" y1="275" x2="700.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="710.0" y1="275" x2="710.0" y2="295" stroke="#ffffff" stroke-width="0.45"/><line x1="720.0" y1="275" x2="720.0" y2="295" stroke="#ffffff" stroke-width="0.45"/></svg>

*One part = 1.05 native yojanas; Moon=315.*

### Figure 6. SS and Ārya: comparative profiles

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 380" width="860" role="img" aria-label="SS and Ārya: comparative profiles" font-family="Arial, Noto Sans Devanagari, sans-serif"><title>SS and Ārya: comparative profiles</title><desc>Native formulas normalized to common lunar disk; planet-only y-axis in yojanas.</desc><rect x="0" y="0" width="860" height="380" rx="0" fill="#ffffff" stroke="none"/><text x="25" y="33" font-size="22" fill="#172c42" text-anchor="start" font-weight="bold">SS and Ārya: comparative profiles</text><line x1="25" y1="55" x2="45" y2="55" stroke="#287d9f" stroke-width="3"/><text x="50" y="60" font-size="14" fill="#287d9f" text-anchor="start" font-weight="normal">SS</text><line x1="300" y1="55" x2="320" y2="55" stroke="#cf8528" stroke-width="3"/><text x="325" y="60" font-size="14" fill="#cf8528" text-anchor="start" font-weight="normal">Ārya</text><line x1="100" y1="330" x2="800" y2="330" stroke="#d8e2e9" stroke-width="1.5"/><text x="90" y="335" font-size="13" fill="#526577" text-anchor="end" font-weight="normal">0</text><line x1="100" y1="270" x2="800" y2="270" stroke="#d8e2e9" stroke-width="1.5"/><text x="90" y="275" font-size="13" fill="#526577" text-anchor="end" font-weight="normal">60</text><line x1="100" y1="210" x2="800" y2="210" stroke="#d8e2e9" stroke-width="1.5"/><text x="90" y="215" font-size="13" fill="#526577" text-anchor="end" font-weight="normal">120</text><line x1="100" y1="150" x2="800" y2="150" stroke="#d8e2e9" stroke-width="1.5"/><text x="90" y="155" font-size="13" fill="#526577" text-anchor="end" font-weight="normal">180</text><line x1="100" y1="90" x2="800" y2="90" stroke="#d8e2e9" stroke-width="1.5"/><text x="90" y="95" font-size="13" fill="#526577" text-anchor="end" font-weight="normal">240</text><text x="100" y="355" font-size="15" fill="#172c42" text-anchor="middle" font-weight="normal">Venus</text><text x="275" y="355" font-size="15" fill="#172c42" text-anchor="middle" font-weight="normal">Jupiter</text><text x="450" y="355" font-size="15" fill="#172c42" text-anchor="middle" font-weight="normal">Mercury</text><text x="625" y="355" font-size="15" fill="#172c42" text-anchor="middle" font-weight="normal">Saturn</text><text x="800" y="355" font-size="15" fill="#172c42" text-anchor="middle" font-weight="normal">Mars</text><circle cx="100" cy="270" r="4" fill="#287d9f" stroke="none"/><text x="106" y="265" font-size="12" fill="#287d9f" text-anchor="start" font-weight="normal">60</text><line x1="100" y1="270" x2="275" y2="277.5" stroke="#287d9f" stroke-width="2.6"/><circle cx="275" cy="277.5" r="4" fill="#287d9f" stroke="none"/><text x="281" y="272.5" font-size="12" fill="#287d9f" text-anchor="start" font-weight="normal">52.5</text><line x1="275" y1="277.5" x2="450" y2="285" stroke="#287d9f" stroke-width="2.6"/><circle cx="450" cy="285" r="4" fill="#287d9f" stroke="none"/><text x="456" y="280" font-size="12" fill="#287d9f" text-anchor="start" font-weight="normal">45</text><line x1="450" y1="285" x2="625" y2="292.5" stroke="#287d9f" stroke-width="2.6"/><circle cx="625" cy="292.5" r="4" fill="#287d9f" stroke="none"/><text x="631" y="287.5" font-size="12" fill="#287d9f" text-anchor="start" font-weight="normal">37.5</text><line x1="625" y1="292.5" x2="800" y2="300" stroke="#287d9f" stroke-width="2.6"/><circle cx="800" cy="300" r="4" fill="#287d9f" stroke="none"/><text x="806" y="295" font-size="12" fill="#287d9f" text-anchor="start" font-weight="normal">30</text><circle cx="100" cy="234" r="4" fill="#cf8528" stroke="none"/><text x="106" y="229" font-size="12" fill="#cf8528" text-anchor="start" font-weight="normal">96</text><line x1="100" y1="234" x2="275" y2="282" stroke="#cf8528" stroke-width="2.6"/><circle cx="275" cy="282" r="4" fill="#cf8528" stroke="none"/><text x="281" y="277" font-size="12" fill="#cf8528" text-anchor="start" font-weight="normal">48</text><line x1="275" y1="282" x2="450" y2="298" stroke="#cf8528" stroke-width="2.6"/><circle cx="450" cy="298" r="4" fill="#cf8528" stroke="none"/><text x="456" y="293" font-size="12" fill="#cf8528" text-anchor="start" font-weight="normal">32</text><line x1="450" y1="298" x2="625" y2="306" stroke="#cf8528" stroke-width="2.6"/><circle cx="625" cy="306" r="4" fill="#cf8528" stroke="none"/><text x="631" y="301" font-size="12" fill="#cf8528" text-anchor="start" font-weight="normal">24</text><line x1="625" y1="306" x2="800" y2="310.8" stroke="#cf8528" stroke-width="2.6"/><circle cx="800" cy="310.8" r="4" fill="#cf8528" stroke="none"/><text x="806" y="305.8" font-size="12" fill="#cf8528" text-anchor="start" font-weight="normal">19.2</text></svg>

*Native formulas normalized to common lunar disk; planet-only y-axis in yojanas.*

### Figure 7. Āryabhaṭa: five vargas and the nasal divisors

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 365" width="860" role="img" aria-label="Āryabhaṭa: five vargas and the nasal divisors" font-family="Arial, Noto Sans Devanagari, sans-serif"><title>Āryabhaṭa: five vargas and the nasal divisors</title><desc>The fifth consonant of each row encodes 5, 10, 15, 20, 25.</desc><rect x="0" y="0" width="860" height="365" rx="0" fill="#ffffff" stroke="none"/><text x="25" y="33" font-size="22" fill="#172c42" text-anchor="start" font-weight="bold">Āryabhaṭa: five vargas and the nasal divisors</text><rect x="105" y="62" width="106" height="49" rx="3" fill="#eef3f7" stroke="none"/><text x="158" y="85" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">क</text><text x="158" y="104" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">1</text><rect x="221" y="62" width="106" height="49" rx="3" fill="#eef3f7" stroke="none"/><text x="274" y="85" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">ख</text><text x="274" y="104" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">2</text><rect x="337" y="62" width="106" height="49" rx="3" fill="#eef3f7" stroke="none"/><text x="390" y="85" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">ग</text><text x="390" y="104" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">3</text><rect x="453" y="62" width="106" height="49" rx="3" fill="#eef3f7" stroke="none"/><text x="506" y="85" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">घ</text><text x="506" y="104" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">4</text><rect x="569" y="62" width="106" height="49" rx="3" fill="#fae4b9" stroke="none"/><text x="622" y="85" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">ङ</text><text x="622" y="104" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">5</text><rect x="105" y="119" width="106" height="49" rx="3" fill="#eef3f7" stroke="none"/><text x="158" y="142" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">च</text><text x="158" y="161" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">6</text><rect x="221" y="119" width="106" height="49" rx="3" fill="#eef3f7" stroke="none"/><text x="274" y="142" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">छ</text><text x="274" y="161" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">7</text><rect x="337" y="119" width="106" height="49" rx="3" fill="#eef3f7" stroke="none"/><text x="390" y="142" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">ज</text><text x="390" y="161" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">8</text><rect x="453" y="119" width="106" height="49" rx="3" fill="#eef3f7" stroke="none"/><text x="506" y="142" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">झ</text><text x="506" y="161" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">9</text><rect x="569" y="119" width="106" height="49" rx="3" fill="#fae4b9" stroke="none"/><text x="622" y="142" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">ञ</text><text x="622" y="161" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">10</text><rect x="105" y="176" width="106" height="49" rx="3" fill="#eef3f7" stroke="none"/><text x="158" y="199" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">ट</text><text x="158" y="218" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">11</text><rect x="221" y="176" width="106" height="49" rx="3" fill="#eef3f7" stroke="none"/><text x="274" y="199" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">ठ</text><text x="274" y="218" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">12</text><rect x="337" y="176" width="106" height="49" rx="3" fill="#eef3f7" stroke="none"/><text x="390" y="199" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">ड</text><text x="390" y="218" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">13</text><rect x="453" y="176" width="106" height="49" rx="3" fill="#eef3f7" stroke="none"/><text x="506" y="199" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">ढ</text><text x="506" y="218" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">14</text><rect x="569" y="176" width="106" height="49" rx="3" fill="#fae4b9" stroke="none"/><text x="622" y="199" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">ण</text><text x="622" y="218" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">15</text><rect x="105" y="233" width="106" height="49" rx="3" fill="#eef3f7" stroke="none"/><text x="158" y="256" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">त</text><text x="158" y="275" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">16</text><rect x="221" y="233" width="106" height="49" rx="3" fill="#eef3f7" stroke="none"/><text x="274" y="256" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">थ</text><text x="274" y="275" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">17</text><rect x="337" y="233" width="106" height="49" rx="3" fill="#eef3f7" stroke="none"/><text x="390" y="256" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">द</text><text x="390" y="275" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">18</text><rect x="453" y="233" width="106" height="49" rx="3" fill="#eef3f7" stroke="none"/><text x="506" y="256" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">ध</text><text x="506" y="275" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">19</text><rect x="569" y="233" width="106" height="49" rx="3" fill="#fae4b9" stroke="none"/><text x="622" y="256" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">न</text><text x="622" y="275" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">20</text><rect x="105" y="290" width="106" height="49" rx="3" fill="#eef3f7" stroke="none"/><text x="158" y="313" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">प</text><text x="158" y="332" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">21</text><rect x="221" y="290" width="106" height="49" rx="3" fill="#eef3f7" stroke="none"/><text x="274" y="313" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">फ</text><text x="274" y="332" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">22</text><rect x="337" y="290" width="106" height="49" rx="3" fill="#eef3f7" stroke="none"/><text x="390" y="313" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">ब</text><text x="390" y="332" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">23</text><rect x="453" y="290" width="106" height="49" rx="3" fill="#eef3f7" stroke="none"/><text x="506" y="313" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">भ</text><text x="506" y="332" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">24</text><rect x="569" y="290" width="106" height="49" rx="3" fill="#fae4b9" stroke="none"/><text x="622" y="313" font-size="22" fill="#172c42" text-anchor="middle" font-weight="normal">म</text><text x="622" y="332" font-size="13" fill="#526577" text-anchor="middle" font-weight="normal">25</text></svg>

*The fifth consonant of each row encodes 5, 10, 15, 20, 25.*

### Figure 8. Bhāskara I: equivalent diameter and distance divisors

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 340" width="860" role="img" aria-label="Bhāskara I: equivalent diameter and distance divisors" font-family="Arial, Noto Sans Devanagari, sans-serif"><title>Bhāskara I: equivalent diameter and distance divisors</title><desc>Equal angular ratio from either reduction, schematic.</desc><rect x="0" y="0" width="860" height="340" rx="0" fill="#ffffff" stroke="none"/><text x="25" y="33" font-size="22" fill="#172c42" text-anchor="start" font-weight="bold">Bhāskara I: equivalent diameter and distance divisors</text><circle cx="65" cy="165" r="5" fill="#172c42" stroke="none"/><line x1="65" y1="165" x2="760" y2="75" stroke="#287d9f" stroke-width="2"/><line x1="65" y1="165" x2="760" y2="255" stroke="#287d9f" stroke-width="2"/><line x1="65" y1="165" x2="760" y2="165" stroke="#526577" stroke-width="1" stroke-dasharray="6 5"/><line x1="250" y1="141.0431654676259" x2="250" y2="188.9568345323741" stroke="#cf8528" stroke-width="5"/><line x1="760" y1="75.0" x2="760" y2="255.0" stroke="#287d9f" stroke-width="5"/><text x="65" y="193" font-size="16" fill="#172c42" text-anchor="start" font-weight="normal">O</text><text x="250" y="116" font-size="18" fill="#cf8528" text-anchor="middle" font-weight="normal">D/k</text><text x="760" y="65" font-size="18" fill="#287d9f" text-anchor="middle" font-weight="normal">D</text><text x="250" y="208" font-size="17" fill="#cf8528" text-anchor="middle" font-weight="normal">R</text><text x="760" y="281" font-size="17" fill="#287d9f" text-anchor="middle" font-weight="normal">kR</text><text x="430" y="315" font-size="21" fill="#172c42" text-anchor="middle" font-weight="normal">(D/k)/R = D/(kR)</text></svg>

*Equal angular ratio from either reduction, schematic.*

### Figure 9. Successive halving of 480 yojanas

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 335" width="860" role="img" aria-label="Successive halving of 480 yojanas" font-family="Arial, Noto Sans Devanagari, sans-serif"><title>Successive halving of 480 yojanas</title><desc>Pauliśa/Paitāmaha use ranks 0–5; SS Mars/Venus/step use exponents 4,3,6 respectively.</desc><rect x="0" y="0" width="860" height="335" rx="0" fill="#ffffff" stroke="none"/><text x="25" y="33" font-size="22" fill="#172c42" text-anchor="start" font-weight="bold">Successive halving of 480 yojanas</text><text x="24" y="77" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">2^0</text><rect x="110" y="60" width="600.0" height="23" rx="3" fill="#40896c" stroke="none"/><text x="720.0" y="77" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">480</text><text x="24" y="114" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">2^1</text><rect x="110" y="97" width="300.0" height="23" rx="3" fill="#40896c" stroke="none"/><text x="420.0" y="114" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">240</text><text x="24" y="151" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">2^2</text><rect x="110" y="134" width="150.0" height="23" rx="3" fill="#40896c" stroke="none"/><text x="270.0" y="151" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">120</text><text x="24" y="188" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">2^3</text><rect x="110" y="171" width="75.0" height="23" rx="3" fill="#287d9f" stroke="none"/><text x="195.0" y="188" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">60</text><text x="24" y="225" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">2^4</text><rect x="110" y="208" width="37.5" height="23" rx="3" fill="#287d9f" stroke="none"/><text x="157.5" y="225" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">30</text><text x="24" y="262" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">2^5</text><rect x="110" y="245" width="18.75" height="23" rx="3" fill="#40896c" stroke="none"/><text x="138.75" y="262" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">15</text><text x="24" y="299" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">2^6</text><rect x="110" y="282" width="9.375" height="23" rx="3" fill="#287d9f" stroke="none"/><text x="129.375" y="299" font-size="15" fill="#172c42" text-anchor="start" font-weight="normal">7.5</text></svg>

*Pauliśa/Paitāmaha use ranks 0–5; SS Mars/Venus/step use exponents 4,3,6 respectively.*

### Figure 10. Śākalya commentary: forest analogy

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 335" width="860" role="img" aria-label="Śākalya commentary: forest analogy" font-family="Arial, Noto Sans Devanagari, sans-serif"><title>Śākalya commentary: forest analogy</title><desc>Schematic observer projection of differently distant objects onto a common reference plane.</desc><rect x="0" y="0" width="860" height="335" rx="0" fill="#ffffff" stroke="none"/><text x="25" y="33" font-size="22" fill="#172c42" text-anchor="start" font-weight="bold">Śākalya commentary: forest analogy</text><circle cx="55" cy="170" r="6" fill="#172c42" stroke="none"/><line x1="55" y1="170" x2="790" y2="65" stroke="#526577" stroke-width="1.5"/><line x1="55" y1="170" x2="790" y2="275" stroke="#526577" stroke-width="1.5"/><line x1="235" y1="144.28571428571428" x2="235" y2="195.71428571428572" stroke="#40896c" stroke-width="5"/><circle cx="235" cy="152.28571428571428" r="13" fill="#40896c" stroke="none"/><line x1="420" y1="117.85714285714286" x2="420" y2="222.14285714285714" stroke="#40896c" stroke-width="5"/><circle cx="420" cy="125.85714285714286" r="13" fill="#40896c" stroke="none"/><line x1="600" y1="92.14285714285714" x2="600" y2="247.85714285714286" stroke="#40896c" stroke-width="5"/><circle cx="600" cy="100.14285714285714" r="13" fill="#40896c" stroke="none"/><line x1="790" y1="65.0" x2="790" y2="275.0" stroke="#40896c" stroke-width="5"/><circle cx="790" cy="73.0" r="13" fill="#40896c" stroke="none"/><line x1="235" y1="57" x2="235" y2="280" stroke="#cf8528" stroke-width="2" stroke-dasharray="4 4"/><text x="235" y="55" font-size="17" fill="#cf8528" text-anchor="middle" font-weight="normal">Lunar reference</text><text x="55" y="192" font-size="14" fill="#172c42" text-anchor="start" font-weight="normal">Observer</text><text x="425" y="308" font-size="17" fill="#172c42" text-anchor="middle" font-weight="normal">Different depths, same apparent direction</text></svg>

*Schematic observer projection of differently distant objects onto a common reference plane.*

### Figure 11. Four Siddhāntic profiles

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 380" width="860" role="img" aria-label="Four Siddhāntic profiles" font-family="Arial, Noto Sans Devanagari, sans-serif"><title>Four Siddhāntic profiles</title><desc>Comparison yojanas, Moon=480 rounded where needed.</desc><rect x="0" y="0" width="860" height="380" rx="0" fill="#ffffff" stroke="none"/><text x="25" y="33" font-size="22" fill="#172c42" text-anchor="start" font-weight="bold">Four Siddhāntic profiles</text><line x1="25" y1="55" x2="45" y2="55" stroke="#287d9f" stroke-width="3"/><text x="50" y="60" font-size="14" fill="#287d9f" text-anchor="start" font-weight="normal">SS</text><line x1="300" y1="55" x2="320" y2="55" stroke="#cf8528" stroke-width="3"/><text x="325" y="60" font-size="14" fill="#cf8528" text-anchor="start" font-weight="normal">Ārya</text><line x1="575" y1="55" x2="595" y2="55" stroke="#40896c" stroke-width="3"/><text x="600" y="60" font-size="14" fill="#40896c" text-anchor="start" font-weight="normal">Brahmagupta</text><line x1="25" y1="79" x2="45" y2="79" stroke="#775da6" stroke-width="3"/><text x="50" y="84" font-size="14" fill="#775da6" text-anchor="start" font-weight="normal">Bhāskara II</text><line x1="100" y1="330" x2="800" y2="330" stroke="#d8e2e9" stroke-width="1.5"/><text x="90" y="335" font-size="13" fill="#526577" text-anchor="end" font-weight="normal">0</text><line x1="100" y1="270" x2="800" y2="270" stroke="#d8e2e9" stroke-width="1.5"/><text x="90" y="275" font-size="13" fill="#526577" text-anchor="end" font-weight="normal">60</text><line x1="100" y1="210" x2="800" y2="210" stroke="#d8e2e9" stroke-width="1.5"/><text x="90" y="215" font-size="13" fill="#526577" text-anchor="end" font-weight="normal">120</text><line x1="100" y1="150" x2="800" y2="150" stroke="#d8e2e9" stroke-width="1.5"/><text x="90" y="155" font-size="13" fill="#526577" text-anchor="end" font-weight="normal">180</text><line x1="100" y1="90" x2="800" y2="90" stroke="#d8e2e9" stroke-width="1.5"/><text x="90" y="95" font-size="13" fill="#526577" text-anchor="end" font-weight="normal">240</text><text x="100" y="355" font-size="15" fill="#172c42" text-anchor="middle" font-weight="normal">Venus</text><text x="275" y="355" font-size="15" fill="#172c42" text-anchor="middle" font-weight="normal">Jupiter</text><text x="450" y="355" font-size="15" fill="#172c42" text-anchor="middle" font-weight="normal">Mercury</text><text x="625" y="355" font-size="15" fill="#172c42" text-anchor="middle" font-weight="normal">Saturn</text><text x="800" y="355" font-size="15" fill="#172c42" text-anchor="middle" font-weight="normal">Mars</text><circle cx="100" cy="270" r="4" fill="#287d9f" stroke="none"/><text x="106" y="265" font-size="12" fill="#287d9f" text-anchor="start" font-weight="normal">60</text><line x1="100" y1="270" x2="275" y2="277.5" stroke="#287d9f" stroke-width="2.6"/><circle cx="275" cy="277.5" r="4" fill="#287d9f" stroke="none"/><text x="281" y="272.5" font-size="12" fill="#287d9f" text-anchor="start" font-weight="normal">52.5</text><line x1="275" y1="277.5" x2="450" y2="285" stroke="#287d9f" stroke-width="2.6"/><circle cx="450" cy="285" r="4" fill="#287d9f" stroke="none"/><text x="456" y="280" font-size="12" fill="#287d9f" text-anchor="start" font-weight="normal">45</text><line x1="450" y1="285" x2="625" y2="292.5" stroke="#287d9f" stroke-width="2.6"/><circle cx="625" cy="292.5" r="4" fill="#287d9f" stroke="none"/><text x="631" y="287.5" font-size="12" fill="#287d9f" text-anchor="start" font-weight="normal">37.5</text><line x1="625" y1="292.5" x2="800" y2="300" stroke="#287d9f" stroke-width="2.6"/><circle cx="800" cy="300" r="4" fill="#287d9f" stroke="none"/><text x="806" y="295" font-size="12" fill="#287d9f" text-anchor="start" font-weight="normal">30</text><circle cx="100" cy="234" r="4" fill="#cf8528" stroke="none"/><text x="106" y="229" font-size="12" fill="#cf8528" text-anchor="start" font-weight="normal">96</text><line x1="100" y1="234" x2="275" y2="282" stroke="#cf8528" stroke-width="2.6"/><circle cx="275" cy="282" r="4" fill="#cf8528" stroke="none"/><text x="281" y="277" font-size="12" fill="#cf8528" text-anchor="start" font-weight="normal">48</text><line x1="275" y1="282" x2="450" y2="298" stroke="#cf8528" stroke-width="2.6"/><circle cx="450" cy="298" r="4" fill="#cf8528" stroke="none"/><text x="456" y="293" font-size="12" fill="#cf8528" text-anchor="start" font-weight="normal">32</text><line x1="450" y1="298" x2="625" y2="306" stroke="#cf8528" stroke-width="2.6"/><circle cx="625" cy="306" r="4" fill="#cf8528" stroke="none"/><text x="631" y="301" font-size="12" fill="#cf8528" text-anchor="start" font-weight="normal">24</text><line x1="625" y1="306" x2="800" y2="310.8" stroke="#cf8528" stroke-width="2.6"/><circle cx="800" cy="310.8" r="4" fill="#cf8528" stroke="none"/><text x="806" y="305.8" font-size="12" fill="#cf8528" text-anchor="start" font-weight="normal">19.2</text><circle cx="100" cy="195.0" r="4" fill="#40896c" stroke="none"/><text x="106" y="190.0" font-size="12" fill="#40896c" text-anchor="start" font-weight="normal">135</text><line x1="100" y1="195.0" x2="275" y2="219.54545454545456" stroke="#40896c" stroke-width="2.6"/><circle cx="275" cy="219.54545454545456" r="4" fill="#40896c" stroke="none"/><text x="281" y="214.54545454545456" font-size="12" fill="#40896c" text-anchor="start" font-weight="normal">110.5</text><line x1="275" y1="219.54545454545456" x2="450" y2="236.53846153846155" stroke="#40896c" stroke-width="2.6"/><circle cx="450" cy="236.53846153846155" r="4" fill="#40896c" stroke="none"/><text x="456" y="231.53846153846155" font-size="12" fill="#40896c" text-anchor="start" font-weight="normal">93.5</text><line x1="450" y1="236.53846153846155" x2="625" y2="249.0" stroke="#40896c" stroke-width="2.6"/><circle cx="625" cy="249.0" r="4" fill="#40896c" stroke="none"/><text x="631" y="244.0" font-size="12" fill="#40896c" text-anchor="start" font-weight="normal">81</text><line x1="625" y1="249.0" x2="800" y2="258.52941176470586" stroke="#40896c" stroke-width="2.6"/><circle cx="800" cy="258.52941176470586" r="4" fill="#40896c" stroke="none"/><text x="806" y="253.52941176470586" font-size="12" fill="#40896c" text-anchor="start" font-weight="normal">71.5</text><circle cx="100" cy="195" r="4" fill="#775da6" stroke="none"/><text x="106" y="190" font-size="12" fill="#775da6" text-anchor="start" font-weight="normal">135</text><line x1="100" y1="195" x2="275" y2="220" stroke="#775da6" stroke-width="2.6"/><circle cx="275" cy="220" r="4" fill="#775da6" stroke="none"/><text x="281" y="215" font-size="12" fill="#775da6" text-anchor="start" font-weight="normal">110</text><line x1="275" y1="220" x2="450" y2="236.25" stroke="#775da6" stroke-width="2.6"/><circle cx="450" cy="236.25" r="4" fill="#775da6" stroke="none"/><text x="456" y="231.25" font-size="12" fill="#775da6" text-anchor="start" font-weight="normal">93.8</text><line x1="450" y1="236.25" x2="625" y2="250" stroke="#775da6" stroke-width="2.6"/><circle cx="625" cy="250" r="4" fill="#775da6" stroke="none"/><text x="631" y="245" font-size="12" fill="#775da6" text-anchor="start" font-weight="normal">80</text><line x1="625" y1="250" x2="800" y2="258.75" stroke="#775da6" stroke-width="2.6"/><circle cx="800" cy="258.75" r="4" fill="#775da6" stroke="none"/><text x="806" y="253.75" font-size="12" fill="#775da6" text-anchor="start" font-weight="normal">71.2</text></svg>

*Comparison yojanas, Moon=480 rounded where needed.*

### Figure 12. Earlier halving law versus later rank laws

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 380" width="860" role="img" aria-label="Earlier halving law versus later rank laws" font-family="Arial, Noto Sans Devanagari, sans-serif"><title>Earlier halving law versus later rank laws</title><desc>Expanded Paitāmaha and Pauliśa are identical in this sequence; no single conversion reconciles the others.</desc><rect x="0" y="0" width="860" height="380" rx="0" fill="#ffffff" stroke="none"/><text x="25" y="33" font-size="22" fill="#172c42" text-anchor="start" font-weight="bold">Earlier halving law versus later rank laws</text><line x1="25" y1="55" x2="45" y2="55" stroke="#a74d55" stroke-width="3"/><text x="50" y="60" font-size="14" fill="#a74d55" text-anchor="start" font-weight="normal">Pauliśa / Paitāmaha</text><line x1="300" y1="55" x2="320" y2="55" stroke="#287d9f" stroke-width="3"/><text x="325" y="60" font-size="14" fill="#287d9f" text-anchor="start" font-weight="normal">SS</text><line x1="575" y1="55" x2="595" y2="55" stroke="#cf8528" stroke-width="3"/><text x="600" y="60" font-size="14" fill="#cf8528" text-anchor="start" font-weight="normal">Ārya</text><line x1="25" y1="79" x2="45" y2="79" stroke="#40896c" stroke-width="3"/><text x="50" y="84" font-size="14" fill="#40896c" text-anchor="start" font-weight="normal">Brahmagupta</text><line x1="100" y1="330" x2="800" y2="330" stroke="#d8e2e9" stroke-width="1.5"/><text x="90" y="335" font-size="13" fill="#526577" text-anchor="end" font-weight="normal">0</text><line x1="100" y1="270" x2="800" y2="270" stroke="#d8e2e9" stroke-width="1.5"/><text x="90" y="275" font-size="13" fill="#526577" text-anchor="end" font-weight="normal">60</text><line x1="100" y1="210" x2="800" y2="210" stroke="#d8e2e9" stroke-width="1.5"/><text x="90" y="215" font-size="13" fill="#526577" text-anchor="end" font-weight="normal">120</text><line x1="100" y1="150" x2="800" y2="150" stroke="#d8e2e9" stroke-width="1.5"/><text x="90" y="155" font-size="13" fill="#526577" text-anchor="end" font-weight="normal">180</text><line x1="100" y1="90" x2="800" y2="90" stroke="#d8e2e9" stroke-width="1.5"/><text x="90" y="95" font-size="13" fill="#526577" text-anchor="end" font-weight="normal">240</text><text x="100" y="355" font-size="15" fill="#172c42" text-anchor="middle" font-weight="normal">Venus</text><text x="275" y="355" font-size="15" fill="#172c42" text-anchor="middle" font-weight="normal">Jupiter</text><text x="450" y="355" font-size="15" fill="#172c42" text-anchor="middle" font-weight="normal">Mercury</text><text x="625" y="355" font-size="15" fill="#172c42" text-anchor="middle" font-weight="normal">Saturn</text><text x="800" y="355" font-size="15" fill="#172c42" text-anchor="middle" font-weight="normal">Mars</text><circle cx="100" cy="90" r="4" fill="#a74d55" stroke="none"/><text x="106" y="85" font-size="12" fill="#a74d55" text-anchor="start" font-weight="normal">240</text><line x1="100" y1="90" x2="275" y2="210" stroke="#a74d55" stroke-width="2.6"/><circle cx="275" cy="210" r="4" fill="#a74d55" stroke="none"/><text x="281" y="205" font-size="12" fill="#a74d55" text-anchor="start" font-weight="normal">120</text><line x1="275" y1="210" x2="450" y2="270" stroke="#a74d55" stroke-width="2.6"/><circle cx="450" cy="270" r="4" fill="#a74d55" stroke="none"/><text x="456" y="265" font-size="12" fill="#a74d55" text-anchor="start" font-weight="normal">60</text><line x1="450" y1="270" x2="625" y2="300" stroke="#a74d55" stroke-width="2.6"/><circle cx="625" cy="300" r="4" fill="#a74d55" stroke="none"/><text x="631" y="295" font-size="12" fill="#a74d55" text-anchor="start" font-weight="normal">30</text><line x1="625" y1="300" x2="800" y2="315" stroke="#a74d55" stroke-width="2.6"/><circle cx="800" cy="315" r="4" fill="#a74d55" stroke="none"/><text x="806" y="310" font-size="12" fill="#a74d55" text-anchor="start" font-weight="normal">15</text><circle cx="100" cy="270" r="4" fill="#287d9f" stroke="none"/><text x="106" y="265" font-size="12" fill="#287d9f" text-anchor="start" font-weight="normal">60</text><line x1="100" y1="270" x2="275" y2="277.5" stroke="#287d9f" stroke-width="2.6"/><circle cx="275" cy="277.5" r="4" fill="#287d9f" stroke="none"/><text x="281" y="272.5" font-size="12" fill="#287d9f" text-anchor="start" font-weight="normal">52.5</text><line x1="275" y1="277.5" x2="450" y2="285" stroke="#287d9f" stroke-width="2.6"/><circle cx="450" cy="285" r="4" fill="#287d9f" stroke="none"/><text x="456" y="280" font-size="12" fill="#287d9f" text-anchor="start" font-weight="normal">45</text><line x1="450" y1="285" x2="625" y2="292.5" stroke="#287d9f" stroke-width="2.6"/><circle cx="625" cy="292.5" r="4" fill="#287d9f" stroke="none"/><text x="631" y="287.5" font-size="12" fill="#287d9f" text-anchor="start" font-weight="normal">37.5</text><line x1="625" y1="292.5" x2="800" y2="300" stroke="#287d9f" stroke-width="2.6"/><circle cx="800" cy="300" r="4" fill="#287d9f" stroke="none"/><text x="806" y="295" font-size="12" fill="#287d9f" text-anchor="start" font-weight="normal">30</text><circle cx="100" cy="234" r="4" fill="#cf8528" stroke="none"/><text x="106" y="229" font-size="12" fill="#cf8528" text-anchor="start" font-weight="normal">96</text><line x1="100" y1="234" x2="275" y2="282" stroke="#cf8528" stroke-width="2.6"/><circle cx="275" cy="282" r="4" fill="#cf8528" stroke="none"/><text x="281" y="277" font-size="12" fill="#cf8528" text-anchor="start" font-weight="normal">48</text><line x1="275" y1="282" x2="450" y2="298" stroke="#cf8528" stroke-width="2.6"/><circle cx="450" cy="298" r="4" fill="#cf8528" stroke="none"/><text x="456" y="293" font-size="12" fill="#cf8528" text-anchor="start" font-weight="normal">32</text><line x1="450" y1="298" x2="625" y2="306" stroke="#cf8528" stroke-width="2.6"/><circle cx="625" cy="306" r="4" fill="#cf8528" stroke="none"/><text x="631" y="301" font-size="12" fill="#cf8528" text-anchor="start" font-weight="normal">24</text><line x1="625" y1="306" x2="800" y2="310.8" stroke="#cf8528" stroke-width="2.6"/><circle cx="800" cy="310.8" r="4" fill="#cf8528" stroke="none"/><text x="806" y="305.8" font-size="12" fill="#cf8528" text-anchor="start" font-weight="normal">19.2</text><circle cx="100" cy="195.0" r="4" fill="#40896c" stroke="none"/><text x="106" y="190.0" font-size="12" fill="#40896c" text-anchor="start" font-weight="normal">135</text><line x1="100" y1="195.0" x2="275" y2="219.54545454545456" stroke="#40896c" stroke-width="2.6"/><circle cx="275" cy="219.54545454545456" r="4" fill="#40896c" stroke="none"/><text x="281" y="214.54545454545456" font-size="12" fill="#40896c" text-anchor="start" font-weight="normal">110.5</text><line x1="275" y1="219.54545454545456" x2="450" y2="236.53846153846155" stroke="#40896c" stroke-width="2.6"/><circle cx="450" cy="236.53846153846155" r="4" fill="#40896c" stroke="none"/><text x="456" y="231.53846153846155" font-size="12" fill="#40896c" text-anchor="start" font-weight="normal">93.5</text><line x1="450" y1="236.53846153846155" x2="625" y2="249.0" stroke="#40896c" stroke-width="2.6"/><circle cx="625" cy="249.0" r="4" fill="#40896c" stroke="none"/><text x="631" y="244.0" font-size="12" fill="#40896c" text-anchor="start" font-weight="normal">81</text><line x1="625" y1="249.0" x2="800" y2="258.52941176470586" stroke="#40896c" stroke-width="2.6"/><circle cx="800" cy="258.52941176470586" r="4" fill="#40896c" stroke="none"/><text x="806" y="253.52941176470586" font-size="12" fill="#40896c" text-anchor="start" font-weight="normal">71.5</text></svg>

*Expanded Paitāmaha and Pauliśa are identical in this sequence; no single conversion reconciles the others.*

## 14. Source recovery and common-formula investigation (v1.2)

### 14.1 New findings and evidence hierarchy

This pass investigates why the constants were chosen, rather than merely finding numerical coincidences. All computed linear dimensions remain in yojanas; the traditional visibility indices and fractional coefficients are dimensionless inputs. When a source states a disk in angular subdivisions rather than yojanas, its comparison value is explicitly recalculated on the SS lunar reference of 480 yojanas; it is not represented as a native physical diameter.

Three important advances:

1. A Sanskrit witness for Paitāmaha 3.8 is located in Viṣṇudharmottara 2.168. Its transmitted readings are partly corrupt and differ from the reconstructed halving series.
2. Bhāskara II and the Mahāsiddhānta commentary explicitly appeal to observation for the mean disk values. This is evidence about the intended selection method, not proof of empirical accuracy or a derivation of every individual coefficient.
3. Kamalākara supplies both planetary radii and actual linear diameters in yojanas. Refolding his published numbers recovers the SS five-disk sequence to within 0.0034 yojana, a concrete reversible mathematical example.

### 14.2 Paitāmaha 3.8: direct passage and transmission discrepancy

Viṣṇudharmottara Purāṇa, second khaṇḍa 168, contains the expanded Paitāmaha material, not the brief Paitāmaha calendar excerpt in Pañcasiddhāntikā XII. The Sanskrit immediately after orbital-measure instructions contains the five planetary numbers and then the visibility thresholds. [R32]

Short root-text excerpts:

> पञ्चदश भौमस्य । षष्टिर्बुधस्य । खार्का जीवस्य । खखयमाः शुक्रस्य । त्रिंशत्सौरस्य ।

The preceding lunar expression is transmitted in these digital witnesses as वेदावेदाश्चन्द्रमसः. It is unclear/corrupt as a numerical reading for 480; do not silently emend it. The transcription reads Venus खखयमाः (0,0,2 in positional reverse order = 200), whereas Pingree's corrected Paitāmaha table gives 240. Jupiter खार्का (0,12 = 120), Mercury 60, Saturn 30 and Mars 15 match the halving model. These two web transcriptions agree verbatim in the problematic place and may share an edition; they are not necessarily independent manuscripts.

| Graha | Digital Sanskrit reading | Literal numerical interpretation | Pingree corrected table | Pauliśa via al-Bīrūnī |
|---|---|---:|---:|---:|
| Moon | वेदावेदाश्चन्द्रमसः | uncertain | 480 | 480 |
| Venus | खखयमाः शुक्रस्य | 200 | 240 | 240 |
| Jupiter | खार्का जीवस्य | 120 | 120 | 120 |
| Mercury | षष्टिर्बुधस्य | 60 | 60 | 60 |
| Saturn | त्रिंशत्सौरस्य | 30 | 30 | 30 |
| Mars | पञ्चदश भौमस्य | 15 | 15 | 15 |

All diameter values shown are yojanas (reduced as explained in [R22]). A literal Venus 200 yields 40 yojanas less than the reconstructed 240; the exact doubling from Mars remains intact for the four smaller planets (15, 30, 60, 120). Pauliśa independently supplies the complete 480, 240, 120, 60, 30, 15 sequence via al-Bīrūnī (R21). This is not grounds to alter the Sanskrit witness without collation of the Benares and Bombay edition readings. R33 confirms Pingree's use of a corrected edition.

The same Sanskrit paragraph explicitly sets the visibility indices after the numeric disk values: Venus 9, Jupiter 11, Mercury 13, Saturn 15, Mars 17. Let k = 2n+7 for rank n = 1…5. This adjacency supplies a stronger textual link between visibility ranking and the chosen disk sizes, but the text does not state that an individual diameter was calculated from k by the exponential formula. The latter is a mathematical reconstruction of the corrected values. Al-Bīrūnī expressly describes repeated halving in Pauliśa, while reporting doubts about the neat progression as an observational result.

### 14.3 Brahmasphuṭasiddhānta 9.2: a crucial editorial qualification

The Sanskrit print of BSS vol. II, Grahayutyadhikāra, printed pp. 515–519, digital leaf 532–535, includes the verse prescribing division by the planets' visibility parameters. The commentary explicitly decodes **भूगज (81)**, and calculates the five quotients (R34). On the 15-yojana comparison subdivision the constant becomes 1215 yojanas, as derived in §12.2.

A significant textual-critical qualification appears on digital leaf 532: the editorial Sanskrit explanation states that the second āryā is not available in the examined original books and that the editor composed a replacement in light of the intended subsequent calculation and verse count. The supplied Sanskrit has an explicit admission, including the words **द्वितीया नूतना रचिता**. The digital OCR is noisy; the context nevertheless shows the missing-verse issue plainly. Consequently:

- The exact arithmetic 81/k is verified in the printed commentary.
- Attribution of the reconstructed verse directly to Brahmagupta's autograph is not independently secure.
- The later Śrīpati calculation and the Bhāskara II related values supply supporting tradition, but do not restore an original verse by themselves.
- The earlier status of BSS 9.2 is upgraded to printed edition/commentary located, with manuscript originality expressly disputed.

In the comparison grid, the product k × reduced diameter is exactly 1215 yojanas for all five planets. This is a specific common-product law, not a universal measurement scale.

### 14.4 Śrīpati: Siddhāntaśekhara, Grahayutyadhyāya 8–10

The Babuaji Miśra edition, printed pp. 467–468, preserves the corrected-diameter procedure; the commentary substitutes 81 divided by the visibility index for the mean disk and derives the corrected result with 27 (=81/3). [R35] The surviving OCR carries variant markers and the formula is typographically damaged. Use the explicit explanatory structure rather than reconstructing a supposedly perfect root quotation.

If A = mean reduced disk in yojanas, T = reference trijyā, E = maximum correction's sine/length in the same internal scale as T, and K = current śīghra-karṇa in that scale, then the commentator's linear interpolation is

A_corrected = A [1 + (T−K)/(3E)].

Taking A = 1215/k on the comparison grid gives

A_corrected = (405/k) [3E+T−K]/E.

At K=T it returns A; at K=T−E it returns 4A/3; at K=T+E it returns 2A/3. All actual output values are yojanas. T,K,E can equivalently be jointly rescaled to a yojana reference without changing the result. The 27 in the original calculation is 405 on this comparison scale. This is a strong link between Śrīpati's and the Brāhma-family procedure. It is not the same correction as SS 2T/(T+K) and does not prove that the author's independent mean-diameter values arose solely from the reconstructed BSS verse.

### 14.5 Bhāskara II and Nṛsiṃha: explicit observational explanation

Siddhāntaśiromaṇi, Grahayutyadhikāra 1–2, with Vāsanābhāṣya and Nṛsiṃha's Vāsanāvārttika, provides a particularly important explicit rationale (R36).

The Vāsanābhāṣya states **अत्रोपपत्तिरुपलब्धिरेव** — observation itself is the justification — and describes a two-rod sighting technique used to establish the mean apparent disk when the śīghra-karṇa equals the radius. It explains enlargement at lesser distance and diminution at greater distance, and treats the extreme differences as one-third of the mean disk with linear interpolation between them. This is the historical text's own explanation, not independent proof that the observations were precise enough to resolve physical diameters.

The Vārttika further distinguishes the SS sum of the third and fourth karṇas, interpreted in the Śākalya tradition as manda-karṇa plus cala-karṇa, from interpreting it as trijyā plus śīghra-karṇa. It attributes the latter interpretation to familiarity with Bhāskara's system. Preserve these distinct native geometrical readings rather than silently replacing both with the same distance.

Bhāskara's mean-disk instructions use fractions of units; in the comparison yojana scale the results are:

| Graha | Bhāskara II | Brahmagupta commentary | Difference (Bhāskara − Brahma) |
|---|---:|---:|---:|
| Venus | 135 | 135 | 0 |
| Jupiter | 110 | 110.454545 | −0.454545 |
| Mercury | 93.75 | 93.461538 | +0.288462 |
| Saturn | 80 | 81 | −1 |
| Mars | 71.25 | 71.470588 | −0.220588 |

Saturn's root wording **सत्रिलवेषवः** indicates five plus one-third, supporting the 80-yojana comparison value in the source book (R37). Pingree's Table V.45 instead prints five and one-half, equivalent to 82.5 yojanas (R22); retain this as a secondary-source discrepancy, not an authenticated second root variant. His table's values for other planets agree with the root fractions. Āryabhaṭīya-style rank divisors cannot produce these numbers by uniform scaling.

### 14.6 Āryabhaṭa II: Mahāsiddhānta, Grahayutyadhikāra XI.1–3

This is distinct from Āryabhaṭa I's Āryabhaṭīya and from Bhāskara I's Mahābhāskarīya. A Sanskrit source with Sudhākara Dvivedi's commentary gives the following alphabet-coded numerators, divided by four (R38):

> पेधा रेमा रुधा लेता रेटा घभक्ताः स्युः ।

The commentary decodes the numbers as 19, 29, 29, 36, 21 (Mars, Mercury, Jupiter, Venus, Saturn). The digit-coded mean values are not a progression of multiples of five. Recast onto the common SS comparison yojana scale, the five values are:

| Graha | Encoded numerator | Comparison yojanas |
|---|---:|---:|
| Venus | 36 | 135 |
| Jupiter | 29 | 108.75 |
| Mercury | 29 | 108.75 |
| Saturn | 21 | 78.75 |
| Mars | 19 | 71.25 |

These are derived comparison lengths, not native linear disk diameters. The uncorrected Jupiter and Mercury values are equal, so the strict SS ranking does not apply to this system. The commentary on XI.1 gives **प्रत्यक्षोपलब्धिरेव** (direct observation as justification) and remarks that Āryabhaṭa II's mean values differ from Bhāskara's. The next verses provide an analogous linear distance correction, with an extreme change of a third. The commentary explicitly compares Bhāskara's correction and notes Kamalākara's objections to it. This is substantive evidence that multiple numerical calibrations and distance laws coexisted.

### 14.7 Kamalākara — reversing the fold using native planetary yojanas

Siddhāntatattvaviveka, Madhyamādhikāra 231–245, explicitly discusses planetary orbital distances in yojanas and linear planetary diameters. The Sanskrit text quotes the SS solar/lunar constants and discusses projection into the lunar sphere as well as a Śākalya witness. The digitized transcription is unreliable for several numbers; use Pingree Table VIII.28 for the complete numerical comparison and retain the edition scan as textual evidence. [R39, R22]

Use the native mean lunar distance Rm = 51229 yojanas, from the same table. For each planet with native orbital distance R and native linear diameter d, calculate

fold(d,R) = d × 51229 / R.

Sexagesimal fractions in the published linear-diameter table are interpreted as fractional yojanas, not decimal digits (e.g. 754;20 = 754 + 20/60).

| Graha | Orbital distance (yojanas) | Linear diameter (yojanas) | Folded diameter (yojanas) | SS expected (yojanas) | Residual |
|---|---:|---:|---:|---:|---:|
| Moon | 51,229 | 480 | 480 | 480 | 0 |
| Venus | 421,316 | 493;27 | 59.999976 | 60 | −0.000024 |
| Jupiter | 8,123,221 | 8324;45 | 52.499940 | 52.5 | −0.000060 |
| Mercury | 164,945 | 144;54 | 45.003377 | 45 | +0.003377 |
| Saturn | 20,186,123 | 14776;25 | 37.500071 | 37.5 | +0.000071 |
| Mars | 1,288,139 | 754;20 | 29.999668 | 30 | −0.000332 |
| Sun | 684,870 | 6500 | 486.206871 | 486.2057 (SS mean circumference ratio) | approximately +0.0012 |

The maximum residual for the five star-planets is 0.003378 yojana (Mercury). This confirms that the apparently very different planetary dimensions in Kamalākara are an **unfolded form of the SS reference-disk constants**. The agreement is internal, not a comparison against external astronomy and not statistically independent evidence of the original values' correctness. Kamalākara explicitly builds on the Saura orbital system; the test is independent arithmetic on another text's stated quantities, not independent observational validation.

The reverse calculation is equally important:

d = fold × R/Rm.

For Jupiter: 52.5 × 8123221 / 51229 = about 8324.7595 yojanas, agreeing closely with the recorded 8324;45. For Venus: 60 × 421316 / 51229 = about 493.45019 yojanas, corresponding almost exactly to 493;27. No universal yojana length is introduced.

### 14.8 Common index and exact parametric formula

The strongest mathematically unified index is the traditional five-planet visibility rank k = 9,11,13,15,17, or n = (k−7)/2. It is textual in the Paitāmaha/Brahma family. Its use as a shared indexing variable for SS and Ārya is an analytical construction, not a claim that those texts derive their disk constants from visibility thresholds.

| School | Reduced length F(k), using Moon=480 comparison base | Check at k=9 | Check at k=17 |
|---|---|---:|---:|
| Paitāmaha / Pauliśa corrected | 480 × 2^((7−k)/2) | 240 | 15 |
| SS | 15(25−k)/4 | 60 | 30 |
| Āryabhaṭīya/Lalla | 192/(k−7) | 96 | 19.2 |
| Brahma/Śrīpati comparison | 1215/k | 135 | 71.470588 |

The formula for SS follows exactly from k=2n+7 and 480(9−n)/64. The Ārya formula follows from 480/(5n). However, the distinct transformations on k mean the common rank alone does not determine a unique yojana value.

A compact *modern mathematical representation*, using only yojanas and dimensionless parameters, is a power-transformed decay law:

F(n; A,c,p) = A[1 + p c(n−1)]^(−1/p), p ≠ 0;
F(n; A,c,0) = A exp[−c(n−1)].

This is a derived parameterization of the discrete sequences, not a recovered Sanskrit formula. A is the rank-one planetary diameter in comparison yojanas.

| School | A (yojanas) | c | p | Why exact |
|---|---:|---|---:|---|
| Paitāmaha/Pauliśa | 240 | ln 2 | 0 | Successive halving |
| SS | 60 | 1/8 | −1 | Subtract 7.5 at each rank |
| Āryabhaṭīya | 96 | 1 | 1 | Divide by n |
| Brahmagupta | 135 | 2/9 | 1 | Divide by 1+2(n−1)/9 |

Since Kūrma has a tied rank and a pre-projection reference of its own, it must not be forced into this exact five-rank geometry. Its width reduction does separately match the geometric member with A=1125 yojanas and c=ln(4/3), p=0, if the conditional diameter interpretation in §12.6 is used; the rank variable counts distinct reductions, not all five individual planets.

The Moon is a separate reference, not an artificial n=0 in reciprocal formulas. Some formula families diverge or return the wrong Moon value at n=0. This is an important guard against overfitting.

### 14.9 What is common and what cannot be unified

The exact recurrence invariants, tested at all four adjacent pairs, show why a one-constant universal sequence fails:

| Traditional sequence | Constant quantity across ranks |
|---|---|
| SS | F(n)−F(n+1) = 7.5 yojanas |
| Paitāmaha/Pauliśa | F(n+1)/F(n) = 1/2 |
| Āryabhaṭīya | 1/F(n+1)−1/F(n) = 1/96 inverse yojana |
| Brahma-family | 1/F(n+1)−1/F(n) = 2/1215 inverse yojana |

No common arithmetic difference, common geometric ratio, or common reciprocal slope fits all four. For example, predicting Jupiter from Venus 60 by Pauliśa halving gives 30, not SS 52.5; predicting by the Ārya reciprocal rule also gives 30. Differences are intrinsic, not eliminated by unit calibration. Mahāsiddhānta further breaks strict monotone ordering with its Mercury-Jupiter tie.

The physically interpretable classical common rule is **projection by the ratio of distances**; the numerical rank rule is a separate input. It has two directions:

- Fold: d_ref = d_native × R_ref/R_native.
- Unfold: d_native = d_ref × R_native/R_ref.

Here every distance and every diameter uses yojanas in the same source's coordinate convention. This is a central projection on a reference plane; arcs and spherical tangent geometry are not exactly the same representation for all possible sizes. The common rule is validated as the calculation used by multiple commentaries. It does not determine the individual starting apparent diameters without an additional source-specific assumption or observation.

The original choice of SS 30 and quarter-step, and Ārya's 5-based divisors, consequently remains historically underdetermined. We can explain their computational convenience, the 480-based 64 grid, the Ārya nasal encoding and the distance-divisor application, and the earlier doubling system. Bhāskara II and Mahāsiddhānta give positive testimony of observational justification. The evidence does **not** establish an original common generating equation from which all schools independently deduced their numbers.

### 14.10 Remaining traditions: source recovery ledger (v1.2 checkpoint; see §15.7)

| Source / issue | Result in this pass | Outstanding verification |
|---|---|---|
| Expanded Paitāmaha | Sanskrit 2.168 located; four interior numbers support corrected progression | Independent printed edition or manuscript for discrepant Moon/Venus readings |
| Pauliśa | Explicit halving in al-Bīrūnī; comparison with Paitāmaha strengthened | Original Sanskrit Pauliśa lost/unrecovered; epitome differs |
| Romaka and old Saura | Prior comparative apparent-size rules retained | Original scale restoration from critical Pañcasiddhāntikā |
| Vāsiṣṭha | No authenticated five-disk law recovered | Locate original relevant text, if extant, independent of epitomes |
| BSS 9.2 | Printed Sanskrit and commentary verified, 81/k with missing-verse concern | Manuscript/alternative editions |
| Śrīpati | Corrected-diameter Sanskrit and 81-to-27 commentary verified | Better scan/critical collation of exact root verses |
| Bhāskara II | Root and own vāsanā verified; Nṛsiṃha on Śākalya / Saura corrections | Further observational-method and manuscript comparison |
| Āryabhaṭa II | Direct quarter-coded values and observational rationale located | Independently authenticate full native orbital scale before claiming native yojana disks |
| Kamalākara | Native yojana unfold/fold independently recalculated and tested | Compare all printed digit variants, particularly Mercury and Venus |
| Soma | Published general notes confirm same correction structure; Nṛsiṃha cites Soma on conjunction method | A distinct original root five-disk sequence not authenticated |
| Śākalya | Additional Kamalākara and Nṛsiṃha quotation witnesses located | Independent Śākalya manuscript or exact edition |
| Nīlakaṇṭha | Earlier available commentary scope retained | Direct planetary disk passage still missing |
| Purāṇas/Vedas | Prior tables/disputes retained; no new unsupported numbers inserted | Liṅga, Brahmāṇḍa and Vedic original commentary collation |

A further historical lead in the Pañcasiddhāntikā scholarship is a division of the lunar disk into 15 parts; it is not evidence that this is identical to 15 yojanas per lunar subdivision, so the two are not merged (R40).

### 14.11 Added references

- **R32.** Viṣṇudharmottara Purāṇa, khaṇḍa II, adhyāya 168, Sanskrit astronomical passage: https://sa.wikisource.org/wiki/विष्णुधर्मोत्तरपुराणम्/_खण्डः_२/अध्यायाः_१६६-१७० and https://www.transliteral.org/pages/z221221200102/view . Parallel transcriptions, possibly shared source.
- **R33.** National Mission for Manuscripts, *Brahmasiddhānta*, introduction p. 21: https://www.namami.gov.in/sites/default/files/book_pdf/Prakashika-44%20Brahmsiddhant-Final.pdf#page=29 . Describes the expanded Paitāmaha and Pingree's corrected-edition method.
- **R34.** Brahmasphuṭasiddhānta, vol. II, Grahayutyadhikāra, leaves 532–535, Sanskrit and Hindi commentary: https://sa.wikisource.org/wiki/पृष्ठम्:ब्राह्मस्फुटसिद्धान्तः_भागः_२.djvu/५३२ ; https://sa.wikisource.org/wiki/पृष्ठम्:ब्राह्मस्फुटसिद्धान्तः_भागः_२.djvu/५३३ ; https://sa.wikisource.org/wiki/पृष्ठम्:ब्राह्मस्फुटसिद्धान्तः_भागः_२.djvu/५३५ . Unproofread OCR; verse originality caveat explicit.
- **R35.** Śrīpati, Siddhāntaśekhara, Babuaji Miśra edition, Grahayutyadhyāya 8–10, printed pp. 467–468: https://vishvasa.github.io/jyotiSham/observation/history/hindu/prakIrNam/pramANa-sankalanam/early_siddhantasekhara/sarva-prastutiH/03/#७०२२३८८४८२_१०१४ ; https://sa.wikisource.org/wiki/पृष्ठम्:सिद्धान्तशेखरः.pdf/५२४ . Damaged formula OCR cross-checked with explanatory text; title page identifies later chapter commentary as editorial.
- **R36.** Bhāskara II, Siddhāntaśiromaṇi, Grahayutyadhikāra 1–2, Vāsanābhāṣya and Nṛsiṃha's Vāsanāvārttika, M.D. Chaturvedi edition: https://sa.wikisource.org/wiki/SIDDHANTA-SIROMANI_of_Bhaskaracharaya_by_M._D._Chaturvedi (lines 6484–6519). The solar/lunar Vāsanābhāṣya also explains inverse distance and motion-based disk correction.
- **R37.** Subbarayappa & Sarma, *Indian Astronomy: A Source Book*, chapter 19, p. 313 digital leaf: https://www.wisdomlib.org/hinduism/book/indian-astronomy-a-source-book/ocr/1621529/313 . Saturn value agrees with the direct Sanskrit fractional expression, not Table V.45's alternative.
- **R38.** Āryabhaṭa II, Mahāsiddhānta, Sudhākara Dvivedi edition, chapter XI.1–3 with commentary: https://sa.wikisource.org/wiki/महासिद्धान्तः (lines 416–419); Sanskrit root cross-check https://vishvasa.github.io/jyotiSham/observation/history/hindu/prakIrNam/pramANa-sankalanam/early_aryasiddhanta/sarva-prastutiH/04/ (digital segmentation 4.1–4.3, not the edition chapter number).
- **R39.** Kamalākara, Siddhāntatattvaviveka, Madhyamādhikāra 231–245: https://sa.wikisource.org/wiki/सिद्धान्ततत्त्वविवेकः (lines 139–142); numerical table from Pingree, R22, Table VIII.28 (lines 2697–2709). The unproofread Sanskrit OCR has discrepancies; calculation uses the published scholarly numerical table, with sexagesimal fractions of yojanas.
- **R40.** Dennis Duke, *Early Mathematical Astronomy*, discussion of division of lunar disks, p. 19: https://people.sc.fsu.edu/~dduke/Duke-Neugebauer-2.pdf#page=19 . Research lead only; not evidence of a common yojana measurement.


## 15. Independent-constant investigation: Raṅganātha, Nīlakaṇṭha and the origin of the numerical grids (v1.3)

**Research target:** recover the reason for the starting SS diameter and its increment, and the Āryabhaṭīya reciprocal scale, without putting any of these three target constants into the derivation. All linear quantities are yojanas. The target numbers from the two root texts are held out when testing proposed formulas. A dimensionless rank, alphabet position, or count of orbital subdivisions is not a distance.

### 15.1 Raṅganātha's Gūḍhārthaprakāśaka: attribution verified and rationale recovered

The Central Sanskrit University digital edition of the SS with *Gūḍhārthaprakāśaka* explicitly identifies Raṅganātha in its concluding colophon. Its chapter VII commentary on verses 13–14 (printed digital pp. 117–118) corresponds to the previously consulted Lucknow HTML transcription [R9]. Thus the latter can now be attributed to Raṅganātha; these are two presentations of the same commentary, **not two independent historical witnesses**. The Hall–Bāpūdeva 1859 edition confirms the distinct publication and name of the commentary [R41–R42]. The digital PDF's OCR is badly corrupted, so use the cleaner Lucknow transcription to read the clause.

Selected Sanskrit words from the latter:

> चन्द्रकक्षाप्रमाणेन न स्वकक्षाप्रमाणेन

Meaning: the measure is on the scale of the lunar orbit, not the respective planet's own orbit. Raṅganātha then explains that the distant planets appear as if situated on the lunar sphere; he assumes that their actual disk diameters were known and says that they were reduced to the lunar orbit by the same procedure used for the Sun in the eclipse chapter. He cites the Śākalya forest analogy and gives an inverse-distance correction for varying apparent size. He also explains that the Venus endpoint resolves a possible ambiguity in interpreting the compound for successive increments.

**What the commentary establishes:** the numbers refer to reduced diameters, and the origin claimed by the commentator is a reduction of previously known linear diameters, not a purely abstract sequence. His explanation also confirms that the successive addition is one quarter of the initial diameter.

**What it does not establish:** he does not enumerate independently measured initial true diameters or a separate set of observations from which the starting diameter and its increment can be recovered. He explicates the supplied numerical rule. His discussion of observational differences in the distance correction does not itself establish the origin of the starting constant.

The geometry implied by his account is:

- Let Rm be the lunar reference radius in yojanas.
- Let Rp and dp be a planet's reference radius and independent physical disk diameter, both in yojanas.
- The folded diameter is f(p) = dp × Rm / Rp.

If the planetary orbital scale is given by the inverse revolution-count law used in SS for the Sun, the corresponding fold is f(p) = dp × Np / Nm, with the appropriate revolution counts Np and Nm for that model. For a five-planet table, this requires the actual diameters and distances appropriate to the same model. The Kamalākara reconstruction in §14.7 verifies that these operations reproduce the sequence; it is a reverse test, not an independent determination of the original inputs.

### 15.2 SS: independently recover the native length quantum

Do not use SS 7.13's starting value, increment, or Venus endpoint for this step. Take the already established independent SS lunar circumference C = 324,000 yojanas and lunar diameter M = 480 yojanas (SS 12 orbital scale and 4.1, respectively; §5.1–2), and the traditional full-circle subdivision count L = 21,600.

    Q = C / L = 324000 / 21600 = 15 yojanas
    M / Q = 480 / 15 = 32 = 2^5.

This recovers a dyadic lunar diameter independently of the planetary constants. If a half-subdivision of the lunar circumference is selected as the resolution of the planetary comparison grid, the resulting interval is

    H = Q / 2 = 7.5 yojanas
    M / H = 64.

Thus the length represented by one half of the basic orbit subdivision is recovered exactly from another chapter, without using SS 7.13's numbers. However, selecting **half** rather than a quarter or a full subdivision as the planetary grid still requires a rule. The native lunar circumference alone cannot establish this selection. Likewise, even after choosing H, the Mars coefficient could be any positive integer; choosing 4 is extra information.

### 15.3 Earlier halving law as an independent source of candidate anchors

The four smallest entries in the expanded Paitāmaha Sanskrit passage (§14.2) survive the digital transmission issue, and are confirmed by the Pauliśa report:

| Older apparent-size rank | Direct Paitāmaha value (yojanas) | In SS native lunar quantum Q |
|---|---:|---:|
| Mars | 15 | 1 Q |
| Saturn | 30 | 2 Q |
| Mercury | 60 | 4 Q |
| Jupiter | 120 | 8 Q |

The independent earlier-source evidence supplies the length values; they are **not extracted from SS 7.13**. Note that the date and transmission of the expanded Paitāmaha are separate from the brief calendar work of that name; the later surviving Pauliśa report is not proof of direct historical borrowing.

An exact conditional reconstruction now becomes possible:

1. Use the independent lunar quantum Q.
2. Use the two consecutive interior dyadic anchors 2Q and 4Q of the four reliably transmitted older planetary values.
3. Replace the four intervals between the five apparent-size ranks with equal intervals between those anchors.
4. Obtain the SS series in increasing apparent-size order.

    A = 2Q
    B = 4Q
    Number of gaps = 5 - 1 = 4
    H = (B - A) / (5 - 1) = Q / 2
    f(i) = 2Q + i Q/2, i = 0, 1, 2, 3, 4.

| Graha | Derived expression | Predicted yojanas | SS held-out value | Error (yojanas) |
|---|---:|---:|---:|---:|
| Mars | 2Q | 30 | 30 | 0 |
| Saturn | 5Q/2 | 37.5 | 37.5 | 0 |
| Mercury | 3Q | 45 | 45 | 0 |
| Jupiter | 7Q/2 | 52.5 | 52.5 | 0 |
| Venus | 4Q | 60 | 60 | 0 |

The reconstruction gives both sought length constants and the entire five-entry table exactly. It also accounts for the 64-fold structure since M = 32Q and H = Q/2.

**Important qualification: why these anchors?** The older four secure numbers show three equally viable adjacent dyadic intervals. Without an independently attested decision to use the two interior values, there is no unique prediction:

| Adjacent old anchors (yojanas) | Equal interval across five ranks (yojanas) | Predicted series (yojanas) |
|---|---:|---|
| 15–30 | 3.75 | 15, 18.75, 22.5, 26.25, 30 |
| 30–60 | 7.5 | 30, 37.5, 45, 52.5, 60 |
| 60–120 | 15 | 60, 75, 90, 105, 120 |

Only the middle interval reproduces SS. It is the central adjacent interval among the four directly secure values, which supplies a simple selection hypothesis, but no Sanskrit commentator recovered in this pass says to choose that interval or to interpolate earlier values. Moreover, the corrected full old table has additional larger anchors, so the center depends on selecting the four secure values. This is an independently sourced candidate construction, **not a proven historical derivation**. Its exact numerical fit is useful to guide further manuscript research, not a reason to assert causation.

General family: choose integer j, with f_j(i) = Q × 2^j × (1 + i/4), i = 0…4. The quarter-step pattern and doubling of the endpoints hold for every j. For SS j=1 is the unique member matching the held-out sequence. No chapter cited so far establishes j=1 independently as a planetary-selection law.

### 15.4 Āryabhaṭīya: generate the divisors from Sanskrit phonetic structure

Gītikāpāda 2 establishes the letter-number system before Gītikāpāda 7 encodes the disk fractions. The varga consonants form five ordered classes, each comprising five consonants; the final consonant of each class is nasal. A class's terminal index is obtained from class count and class width alone, without entering any of the target divisor numerals:

    m = number of consonants in each varga
    n = 1-based varga index, also the apparent-size rank
    k(n) = count of consonants through the terminal nasal of varga n = m × n
    f(n) = M / k(n).

With the native lunar diameter M = 315 yojanas, and with m counted from the Sanskrit alphabet, this predicts:

| Varga terminal | Graha | Calculated divisor | Result in yojanas | Sanskrit 1.7 result in yojanas | Error |
|---|---|---:|---:|---:|---:|
| ङ | Venus | 5 | 63 | 63 | 0 |
| ञ | Jupiter | 10 | 31.5 | 31.5 | 0 |
| ण | Mercury | 15 | 21 | 21 | 0 |
| न | Saturn | 20 | 15.75 | 15.75 | 0 |
| म | Mars | 25 | 12.6 | 12.6 | 0 |

This is a true derivation of the **encoded divisor numbers** from the varga indexing rule and the nasal positions, independently of their explicit decimal values. Computationally it also uses a common lunar numerator and only a single class count and a rank; Bhāskara I explicitly exploits this reciprocal structure for the conjunction distance divisors (§6.2). No need to introduce a universal yojana scale.

But the **astronomical** choice of those consonants is another question. The alphabet also permits the first consonant in each class, with positions 1,6,11,16,21, the second 2,7,12,17,22, etc. Those sequences are equally regular but imply different starting diameters. Similarly, the fact that there are five planets gives a natural mnemonic matching five classes, without proving that the physical diameter divisor should be the number of planets. The selection of the terminal nasals is explicit in the root verse; the physical motivation for this selection is not explained by the numeral key alone.

Bhāskara I, Parameśvara (*Bhaṭadīpikā*) and Sūryadeva Yajvan (*Bhaṭaprakāśa*) substantiate the meaning and computational utility of the reciprocal progression. Their recovered passages do not give five independently measured disk sizes from which that progression can be derived. Lalla, whose lunar diameter is 320 yojanas, nevertheless retains the divisors: this is evidence of portability of the dimensionless constants despite a change of native lunar length. It is also evidence against treating the factors as a direct consequence of 315 alone.

### 15.5 Nīlakaṇṭha: scope clarified by his own Sanskrit introduction

The partly digitized Nīlakaṇṭha *Āryabhaṭīyabhāṣya*, p. 3, explicitly introduces the commentary on the three later pādas, rather than separately commenting on the Gītikāpāda. His reason is that the latter's meaning becomes clear through the exposition of the three later sections. [R43]

Short source expression:

> tatreyaṃ tripādyasmābhirvyācikhyāsitā

The Pramāṇa catalogue lists the work under commentaries on the root verse, but the listing alone does **not** prove the existence of a verse-by-verse explanation of Gītikā 7 in this text. Searches of the available initial transcription do not establish a direct planetary-diameter passage. Later Kālakriyā/Gola volumes may discuss related geometry and should still be investigated. This removes one false assumption from the pending commentary ledger: do not seek a dedicated Gītikā 7 gloss in the opening commentary when the author himself announces a different scope.

A separate machine-translation issue: the Pramāṇa page for Gītikā 7 renders the first pair as two identical 1/10 fractions, despite the root text's first nasal ṅa and second ña. Correct them by Gītikā 2 and Bhāskara I's explicit actual divisors, not by the automated translation [R44].

### 15.6 Common formula versus common mathematical principle: independent identifiability

Define a dimensionless comparison rank n = 1…5 from Venus through Mars. For the two sequences the common geometric relationship is

    f(n) = M × rho(n),
    rho(n) = (d(n)/M) × (Rm/R(n)).

This scales the actual planetary diameter to the Moon's orbit, and then compares it with the lunar disk. It is compatible with both root-text systems, and the additional pauliśa/paitāmaha, Brahmagupta and other profiles in §14.8 can all be compared on this basis. The target coefficients are dimensionless; the returned dimensions remain native yojanas.

The two special parametrizations differ:

    SS (candidate dyadic-anchor interpolation):
        f(n) = Q(9-n)/2,  M = 32Q.
    Ārya (varga-terminal rank):
        f(n) = M/(m n),  m = varga width.

Both use five ranked apparent sizes, a common lunar disk, simple numerical encodings, and an inverse-distance projection. But SS linearly spaces the diameters; Ārya linearly spaces their reciprocals. The independent geometric law does not force either rank parametrization. Different positive actual diameter and orbital-distance pairs can produce any chosen positive reference sizes.

For a formal check, let the endpoint ratio between the largest and smallest folded disk be measured without knowing the yojana scale. The SS candidate has ratio 2; the Ārya candidate has ratio 5. Multiplying all measurements by any constant (including a yojana conversion) preserves that endpoint ratio. Thus the two are not alternative units for an identical set of five relative disk sizes. Likewise, the earlier repeated-halving sequence has ratio 16. All three respect an ordering, but ordering alone cannot determine the scale, exponent, or reciprocal law.

**Historical interpretation:** the strongest common principle is projection plus rank-based simplification of computational constants. A single exact, independently justified historical numerical formula generating both series has not been established. The two conditional derivations above explain how the numbers can arise without entering the target decimal values, while identifying exactly which choices still require evidence.

### 15.7 Remaining-commentary ledger (v1.3 checkpoint; superseded by §16.7)

| Witness or task | Current resolution | Still needed |
|---|---|---|
| Raṅganātha, SS 7.13–14 | Named Sanskrit edition recovered; projection, quarter-increment and alternative karṇa interpretations verified | Independently recorded pre-fold disk sizes; no anchor selection rule in recovered passage |
| Parameśvara, SS *Vivaraṇa* (distinct from his Āryabhaṭīya commentary) | 1957 K. S. Shukla edition located in library catalogues; online copy is login-gated [R45] | Read chapter VII 13–14 and collate the authorial and manuscript readings |
| Mallikārjuna Sūri on SS and Lalla | Commentary traditions identified separately; public Lalla root PDF and 1957 edition apparatus leads found | Direct Sanskrit comments on the disk constants; do not treat root text as gloss |
| Yallaya, Rāmakṛṣṇa Ārādhya, Bhūdhara, Tamma Yajvā | Manuscript witnesses reported in Shukla's edition [R46] | Obtain the actual relevant manuscript passages; language and attribution verification |
| Śākalya Brahmasiddhānta | National Mission for Manuscripts critical edition located; forest-analogy phrase not located by unreliable PDF OCR [R47] | Manual collation of exact relevant text with Raṅganātha and Kamalākara quotations; no negative inference from OCR |
| Nīlakaṇṭha | Author's decision not to gloss Gītikā separately verified from p. 3 | Inspect later-volume discussions of graha-bimba and parallax |
| Bhāskara I, Sūryadeva, Parameśvara (Ārya), Lalla | Existing exact reciprocal calculations retained; purpose verified | Seek an independent historical determination of why the nasal series was chosen |
| Origin of SS starting length and spacing | Exact older-anchor and native-grid reconstruction, with alternatives tested | Independent textual justification of the chosen interval or original observations |
| Origin of Ārya factor | Exact alphabet-generated divisors and counterexamples | Independent astronomical justification for using the class finals as divisors |

No remaining source is marked complete without recovery of the pertinent passage. Previous Purāṇic/Vedic tables and twelve restored SVG illustrations are preserved unchanged. No external distance calibration is used.

### 15.8 Added references

- **R41.** Raṅganātha, *Sūryasiddhānta-Gūḍhārthaprakāśaka*, VII.13–14, Central Sanskrit University digitized Sanskrit edition, printed pp. 117–118, colophon near end: https://www.sanskrit.nic.in/DigitalBook/S/suryasiddhanta.pdf ; clean parallel HTML: https://www.csu-lucknow.edu.in/e-books/suryasiddhant/p150.html . The text is the same commentary; PDF OCR is corrupt.
- **R42.** Fitzedward Hall and Bāpūdeva Śāstrin (eds.), *The Sūrya-Siddhānta with Raṅganātha's exposition*, Calcutta, 1859, chapter VII starts at p. 209 (Sanskrit), public-domain ETH-Bibliothek edition: https://doi.org/10.3931/e-rara-88338 . Edition identification and contents checked, exact commentary wording taken from R41.
- **R43.** Nīlakaṇṭha Somayājī, *Āryabhaṭīyabhāṣya*, introductory p. 3, digitised text: https://indike.org/pramana/in.astro.siddhanta.early.aryabhatiya%21nilakantha .
- **R44.** Āryabhaṭīya 1.7 source and commentary catalogue: https://indike.org/pramana/in.astro.siddhanta.early.aryabhatiya%2Adasagitisutra-aryabhata-i.1.7 ; Bhāskara I source and calculation p. 156: https://indike.org/pramana/in.astro.siddhanta.early.aryabhatiya%21bhaskara1 . Root Sanskrit and arithmetic, not the automated English rendering, govern the first divisor.
- **R45.** K. S. Shukla (ed.), *Sūryasiddhānta with the Commentary of Parameśvara*, University of Lucknow, 1957: https://openlibrary.org/books/OL3709443M/Su%CC%84rya-siddha%CC%84ntah%CC%A3 ; catalogued digital holding (registration required): https://lucknowdigitallibrary.com/publications/surya-siddhanta-with-the-commentary-of-parameshvara .
- **R46.** David Reigle, Indology mailing list, 9 April 2023, bibliographic report of Shukla's manuscript variants and consulted commentaries: https://list.indology.info/pipermail/indology/2023-April/057528.html . Secondary source lead, not direct passage evidence. Lalla's root text (edition-based transliteration): https://grantha.jiva.org/texts/sisyadhivrddhida-tantra_-_lalla.pdf .
- **R47.** *Brahmasiddhānta in Śākalyasaṃhitā*, critical edition, National Mission for Manuscripts: https://namami.gov.in/sites/default/files/Prakshika/Prakashika-44%20Brahmsiddhant-Final.pdf . Edition identified and targeted OCR searches attempted; relevant verse not yet manually collated.


## 16. Independent rank and alphabet anchors: visibility, Govindasvāmin, Kātantra and endpoint identifiability (v1.4)

**Question:** Why were the two SS anchors selected, and why were the five terminal nasals selected in the Āryabhaṭīya? This investigation excludes the target disk-indicating verses from the inputs of proposed independent constructions. It distinguishes (a) the origin of an ordering, (b) the origin of the numerical coding, (c) the reason for a computational model, and (d) a genuinely independent astronomical derivation of its calibration. All length outputs are native yojanas. Dimensionless numbers, ranks and traditional visibility indices are not themselves lengths.

### 16.1 Independent Sanskrit evidence for the rank: Bhāskara I on Golapāda 4

The Āryabhaṭīya's visibility verse (Gola 4), a different chapter from the diameter verse, establishes the increasing visibility-threshold sequence. Bhāskara I's commentary quotes the Gītikā 7 diameter verse while explaining the ranking. His short explanation of ślakṣṇa is:

> yathā ślakṣṇāḥ | ete grahāḥ ślakṣṇāḥ parihīyamānaśarīrāḥ pratipāditāḥ

He interprets the planets in descending order of bodily size, then explicitly refers to the diameter passage. He explains that the fixed Venus threshold is a conventional baseline and can vary in actual observation, particularly with retrograde motion; thus it is not an invariant observed diameter. [R48]

This is new evidence beyond §14.8: it is not merely the researcher's discovery of a correlation. A classical commentary explicitly connects the diameter ordering and the visibility ordering. Nevertheless the textual direction is sizes/order already given → interpretation of visibility. It does not say to convert visibility indices back into disk diameters, or supply an equation establishing that conversion.

Let the visibility index k be dimensionless for our rank computation. Āryabhaṭa stipulates a starting index 9 and successive increases of 2. Then n = 1 + (k − 9)/2 is a reference rank calculated independently of the numerical disk constants. It does not yet supply a reference yojana length.

### 16.2 Govindasvāmin: two direct discussions in his Mahābhāskarīyabhāṣya

The Sanskrit commentary is now recovered at Mahābhāskarīya VI.44 and VI.56–60 (Pramāṇa's segmentation 16.44, 16.56–60). These are substantive additional witnesses, not mere catalogue entries. The digital transcription interleaves root, bhāṣya and some Parameśvara subcommentary material, identifiable by its colophons; attribution of isolated appended notes requires edition collation.

1. **VI.44:** Govindasvāmin links the increasing visibility thresholds to progressively smaller bodies, invoking the Gītikā diameter verse. The same passage explicitly spells out the five fractions of the lunar diameter in words. He explains the repeated mention of Venus because its actual visibility is not fixed invariably at the conventional threshold. This independently confirms Bhāskara I's interpretation of the connected subject matter.
2. **VI.56:** The commentator explains that the factors in an arithmetic sequence beginning at five govern planetary diameters, and that calculating with the nominal lunar disk and the correspondingly enlarged lunar karṇas is intentional. He also clarifies that the nominal lunar angular value rounded to 32 is properly 31.5 before dividing in this rule. In particular:

   > svayojanakarṇe hi bhāgahāre grahāṇāṃ manāgapi natilambanaṃ na syāt

   Meaning: using the planets' own orbital yojana-distance divisors would make the correction for parallax/depression negligibly small in this computational treatment. The commentator explains reliance on the alternative divisors by reference to the observed parallax/depression. This is evidence of a historical computational purpose, not external confirmation of the assumed values.
3. **VI.57–60:** The true correction is based on the appropriate Earth-to-planet distance; the edition's appended explanation says the divisor lengths are constructed with reference to the assigned disk lengths. This gives a reason to distinguish the computational effective distances from actual orbit distances. The source itself invites further geometrical scrutiny of the procedure.

Let M be the lunar diameter and Rm the lunar reference distance in Ārya yojanas. The reported identity is

    (M/k_n)/Rm = M/(k_n × Rm).

For example, with M=315 and Rm=34,377, both sides give the same dimensionless ratio for each planet. The commentarial purpose is now independently corroborated by Govindasvāmin, in addition to the earlier Bhāskara I commentary in §6. But neither text states independent observations for determining the exact five multipliers. A working model for corrections can justify the use of effective divisors without fixing their calibration.

**Status:** Govindasvāmin VI.44, VI.56–60 reached and read. Distinct Parameśvara subcommentary *Siddhāntadīpikā* entry located; its relevant paragraph separation in the mixed e-text remains to be checked against the print scan. Makki Bhaṭṭa's *Gaṇitavilāsa* catalogue entry has no useful passage for the present question in the accessible transcription. Śaṅkaranārāyaṇa's Mahābhāskarīya commentary is listed as not digitized. [R49]

### 16.3 Why terminal nasals? An independent pair of anchors in Gītikā 2

A stronger result than §15.4 arises from the numeral-definition verse itself, without reading the planetary fractions. The root Gītikā 2 explicitly contains **ṅmau** (the two consonants ṅ and m). Bhāskara I explains the classification using a separate Sanskrit grammar, Kātantra 1.1.10:

> te vargāḥ pañca pañca

The grammar's full transmitted maxim is *te vargāḥ pañca pañca pañca*; it organizes the consonants from ka to ma into five groups of five. This is confirmed independently by the Kātantra edition and Sanskrit Library sūtra entry [R50]. Bhāskara's commentary explains that numerical value follows the order of pronunciation/recitation. He specifically explains why the two letters ṅ and m are employed in the numeral rule: their values combine to define the value of ya. This is a **separate use in the root numeral key**, prior to the planetary disk constants.

Thus the following is a genuine independent **alphabetic** construction:

- Obtain the first and last named consonant anchors from Gītikā 2: ṅ and m, not from Gītikā 7.
- Obtain the five-by-five consonant grid from Sanskrit grammar, not from the planetary constants.
- Count the position of ṅ from ka and the position of m from ka. They are the terminal characters of the first and final vargas respectively: a=5, b=25.
- Use the five-class count and partition the named-anchor interval into four equal gaps: (b−a)/(5−1).
- Choose the character with that resulting position in each class.

This generates the intermediate nasals ñ, ṇ, n and thereby the complete sequence ṅ, ñ, ṇ, n, m, without assuming any letters from the disk-indicating verse. Selecting equally spaced indices within the stated numeral-key anchors is an extra construction rule, but terminal placement now follows automatically rather than being inserted by hand.

More formally, a consistent column choice j in the ordered five classes of width m gives index k(n)=m(n−1)+j. A no-intercept divisor law k(n)∝n forces j=m. The no-intercept assumption is a mathematically simple rank law, not an independently attested rule of astronomical diameter selection. The two Gītikā 2 anchors independently yield that same column.

| Candidate consistent column | Indices | Implied Venus-to-Mars endpoint ratio |
|---|---|---:|
| First | 1, 6, 11, 16, 21 | 21 |
| Second | 2, 7, 12, 17, 22 | 11 |
| Third | 3, 8, 13, 18, 23 | 23/3 |
| Fourth | 4, 9, 14, 19, 24 | 6 |
| Fifth, derived from Gītikā 2 anchors | 5, 10, 15, 20, 25 | 5 |

With the independent lunar diameter 315 yojanas, these anchor-generated indices yield 63, 31.5, 21, 15.75, 12.6 yojanas in the fifth-column case. All five match the held-out diameter verse.

**Important distinction:** Gītikā 2 establishes the two letter anchors specifically for numeral encoding, not for a physical disk-size law. Bhāskara I provides an independent philological reason for ṅ and m in numeral notation. Govindasvāmin provides an astronomical reason for using the resulting sequence as effective reciprocals. The combination supports an economical encoding hypothesis but does not prove the author chose the diameter law *because* of the numeral-key anchors.

In particular the sum of the two endpoint indices is 30, which defines ya in the numeral system. This is dimensionless and is not evidence for the SS Mars length of 30 yojanas; the numerical coincidence cannot be treated as a unit correspondence.

### 16.4 SS independent visibility control: chapter IX distinguishes apparent-size states

SS IX.6–9 is a new control for the endpoint hypothesis. Unlike treating all planets as having identical fixed visibility offsets in every state, SS makes a distinction between the two observed regimes of Venus and Mercury. IX.7 expressly associates Venus's two values with greater and smaller appearance. IX.8 distinguishes Mercury's motion states. The classical English translation by Bāpūdeva Śāstrin independently supports the wording. [R51]

| Graha | SS visibility indices (dimensionless comparison labels) | Arithmetic center (research calculation) | Diameter rank n |
|---|---|---:|---:|
| Venus | 8, 10 | 9 | 1 |
| Jupiter | 11 | 11 | 2 |
| Mercury | 12, 14 | 13 | 3 |
| Saturn | 15 | 15 | 4 |
| Mars | 17 | 17 | 5 |

The centers are exactly the independent Ārya/Paitāmaha visibility-index series. No diameter constant has been used to construct this rank! The SS does not explicitly instruct taking the arithmetic center of the two states for this purpose, so this is a declared research calculation, not an additional SS rule.

This provides a stronger cross-text justification for assigning the five ranks before looking at the diameters. It also furnishes a negative test: the SS diameter values cannot be obtained by directly substituting each individual visibility index in the affine formula of §14.8. Doing so would yield two different nominal disk lengths for Venus and Mercury, each shifted from the mean by 3.75 yojanas. The SS diameter rule supplies a fixed base and uses its own distance adjustment when determining actual appearances.

For example, the rank-defined mean comparison law would be f(k)=Q(25−k)/4. It reproduces 60, 52.5, 45, 37.5, 30 yojanas exactly at the centers. But 25 and the denominator 4 are not independently determined by SS IX. Neither SS IX nor the recovered commentary states that the visibility index should be subtracted from the size of the Sanskrit consonant grid. This overlap is therefore an algebraic relation to investigate, not an authenticated link between SS and the alphabet.

### 16.5 Does the independent rank force 2Q and 4Q? Exact identifiability test

From SS's native orbital circumference and subdivision count (§15.2) Q=15 yojanas follows, and from the independently specified lunar diameter M=480, M/Q=32. From SS IX and/or the related visibility tradition the number of planets and their rank follow. From the earlier halving tradition the dyadic candidate factors follow. None of these facts supplies the anchoring exponent.

Consider the following deliberately restricted family, not using the target SS verse:

    N = 5 (rank count)
    a = 2^j Q
    b = 2^(j+1) Q
    d(n)=b − (n−1)(b−a)/(N−1).

For the two adjacent dyadic endpoints in each row, the following are exact:

| j | Predicted endpoints (yojanas) | Step (yojanas) | Fits positive rank, earlier halving anchors, uniform gaps? |
|---:|---:|---:|---|
| 0 | 15, 30 | 3.75 | Yes |
| 1 | 30, 60 | 7.5 | Yes |
| 2 | 60, 120 | 15 | Yes |
| 3 | 120, 240 | 30 | Yes (corrected earlier tradition) |

All obey the independently recovered rank and chosen dyadic interpolation structure. Only j=1 matches the held-out SS diameters. If the earlier four secure Sanskrit values 15,30,60,120 are taken as the domain, then choosing the unique central pair gives j=1; however the premise restricting the domain and selecting its central pair is not attested as an SS authorial operation. Alternatively, adding a grid restriction to half of Q and requiring the minimum positive dyadic interval compatible with that rule gives j=1; again the grid restriction is an extra hypothesis. Therefore §15.3 remains a conditional reconstruction, not an independent proof of why SS originally selected the two anchors.

An alternative model could choose the coarsest gap that maintains whole/half subdivisions, yielding a different pair. This illustrates how a plausibly motivated computational simplicity criterion can give a different historical prediction. The only independently recovered Sanskrit commentary evidence for the specific numerical starting size remains the asserted reduction of known diameters plus the stated arithmetic instruction (Raṅganātha, §15.1), not an explanation for the choice of the dyadic anchors.

### 16.6 Source recovery for the remaining SS commentaries

- **Parameśvara's SS Vivaraṇa**: discovered the actual publicly uploaded 1957 Shukla scan via Lubomír Ondračka's dated Indology correspondence, 10 April 2023, correcting the v1.3 finding that only a registration-gated catalogue was found. The archive item and direct PDF lookup did not return accessible content through the available web retrieval. A separate original witness exists in Royal Asiatic Society collection South Indian Sanskrit MS 137 (Whish MS 139), catalogued as Parameśvara's commentary in 13 adhyāyas. Its catalogue incipit and identity can be verified but not the targeted diameter passage. Neither lead may be counted as a reading of VII.13–14. [R52]
- **Mallikārjuna Sūri**: the Siddhāntasundara National Mission for Manuscripts edition's modern notes (p.127) attribute an orbital-distance correction proportion to Mallikārjuna and relate the Arya five divisors. The note is secondary, its wording combines separate topics, and it does not explain why the chosen five numerical factors were selected. The precise original gloss on Lalla or SS is still needed. The Bina Chatterjee critical edition's catalogue is identified. [R53]
- **Nīlakaṇṭha Somayājī**: the 1931 volume 2 scan identification and Wilbour Hall holding for Kālakriyāpāda are recovered. They are not a separate Gītikā commentary, and do not establish a relevant Golapāda 4 reading. The Gola material and planetary-diameter passages are still to be manually collated.
- **Śākalya, Yallaya, Rāmakṛṣṇa Ārādhya, Bhūdhara and Tamma Yajvā**: existing leads remain open. No new directly authenticated relevant passages were recovered this pass; no negative inference is drawn from missing digitization or unavailable scans.

### 16.7 Research ledger at v1.4 (superseded by §17.7)

| Task | Status at v1.4 |
|---|---|
| Independent planetary-size rank | Stronger: Arya Gola 4 + Bhāskara I and Govindasvāmin explicitly link visibility and size rank; SS IX independently supplies matching rank at arithmetic centers |
| Independent SS lunar quantum | Established: 15 yojanas and Moon=32Q |
| SS anchor choice | Conditional interpolation reproduces 2Q and 4Q; still lacks independent textual derivation or calibrated observations |
| Independent Ārya letter pair | Established from Gītikā 2, which names ṅ and m for numeral encoding |
| Independent width of varga | Established from Bhāskara I's explicit Kātantra quotation and separate grammar text |
| Intermediate terminal nasals | Generated uniquely given independent anchors and equal class steps |
| Why nasals were used for *astronomy* | Computational-purpose witness strengthened by Govindasvāmin; exact physical calibration not independently determined |
| Govindasvāmin VI.44, VI.56–60 | Relevant commentary passages reached; edition-level attribution for mixed subcommentary requires checking |
| SS Parameśvara Vivaraṇa | Public scan located; relevant contents unavailable through retrieved sources |
| Mallikārjuna / Śākalya / later commentators | Partial bibliographic and secondary leads; original explanatory passages pending |

**Conclusion:** it is now possible to generate the Ārya numeral sequence from independently attested letter anchors and a grammar rule, and to determine the planetary rank independently from the visibility chapter. The SS dyadic anchor selection still remains mathematically underdetermined. Neither text's complete original astronomical calibration is established. A common mathematical principle of ranking, lunar-plane reduction and economical numerical representation is substantiated; a universal historical constant-generating formula is not yet proven. Preserve all previous twelve illustrations and all native yojana tables.

### 16.8 References added in v1.4

- **R48.** Bhāskara I, Āryabhaṭīya commentary on Gola 4 (GRETIL lines 3401–3411): https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AryabhaTa-AryabhaTIya-comm.htm . Sanskrit size-rank explanation explicitly quotes Gītikā 7.
- **R49.** Govindasvāmin, *Mahābhāskarīyabhāṣya*, VI.44 and VI.56–60 (Pramāṇa segmentation 16.44 etc., lines 355–359 and 403–425): https://indike.org/pramana/in.astro.siddhanta.early.mahabhaskariya%21govindasvamin.16 . Commentary catalogue: https://indike.org/pramana/in.astro.siddhanta.early.mahabhaskariya ; Makki Bhaṭṭa listing https://indike.org/pramana/in.astro.siddhanta.early.mahabhaskariya%21makkibhatta .
- **R50.** Gītikā 2 and Bhāskara I's explanation of the numeral key (GRETIL lines 90–101, same link as R48); Kātantra 1.1.10, https://www.sanskritlibrary.org/grammatical/data/K.1.1.10.html ; Jīvarāma Śāstrin (1895), Kātantra with Rūpamālā, 1.1.1 and 1.1.10: https://saktumiva.org/wiki/chakraborty/public/katantra/katantrarupamala/katantrarupamala .
- **R51.** Sūryasiddhānta IX.6–9, Sanskrit https://www.siva.sh/surya-siddhanta/9/6-10 ; Bāpūdeva Śāstrin translated edition, p.67: https://upload.wikimedia.org/wikipedia/commons/7/7d/Translation_of_the_Surya_Siddhanta_%28IA_pli.kerala.rare.11437%29.pdf#page=69 .
- **R52.** Lubomír Ondračka, Indology, 10 April 2023, public scan announcement: https://list.indology.info/pipermail/indology/2023-April/057535.html ; scan item https://archive.org/details/suryasiddhanta-shukla (not accessible for passage reading); Royal Asiatic Society manuscript catalogue https://royalasiaticcollections.org/south-indian-sanskrit-ms-137-whish-ms-139suryasiddhantavivara%E1%B9%87a/ .
- **R53.** *Siddhāntasundara*, National Mission for Manuscripts edition, notes p.127: https://www.namami.gov.in/sites/default/files/Prakshika/Prakashika59%20Siddhanta%20Sundara.pdf#page=135 ; Lalla critical edition Bina Chatterjee catalogue: https://ci.nii.ac.jp/ncid/BA84685798?l=en .
- **R54.** Nīlakaṇṭha, *Āryabhaṭīyabhāṣya*, vol. 2, K. Sambasiva Sastri (ed.), Trivandrum, 1931: https://www.thebharatrepo.com/sources/sastri-1931-aryabhatiya-bhashya-nilakantha ; Wilbour Hall electronic edition index https://www.wilbourhall.org/index.html . Holdings identified, not treated as direct relevant Sanskrit passage evidence.


## 17. Śākalya’s independent endpoint, Parameśvara’s geometry, and Lalla–Mallikārjuna source audit (v1.5)

**Scope:** Native yojanas and dimensionless ratios only. This checkpoint distinguishes a numerical derivation using a different textual witness from an independent determination of the physical constants. The root Āryabhaṭīya Gītikā 7 and SS VII.13 are treated as held-out tests where indicated. Previous sections and all twelve illustrations are retained. The earlier claim that Śākalya's relevant passage had not been located is superseded.

### 17.1 Śākalya Brahmasiddhānta II.82–90 — original text reached

The National Mission for Manuscripts edition, edited text p.47 and transliteration pp.121–122, second praśna, chapter II, supplies the relevant passage directly [R55]. The forest analogy is not merely Raṅganātha's quotation.

The chapter first discusses changing apparent sizes, then corrected karṇas (II.75–81). In II.82 the author likens the view of distant planetary bodies to taller trees in the interior of a forest appearing as though at its edge. The key words are *dūratvāccandrakakṣāyāṃ dṛśyante sakalāstathā* (all are thus seen at the lunar orbit owing to distance).

| Verse | Directly recovered subject | Significance |
|---|---|---|
| II.75–81 | Apparent size and corrected karṇa | Gives the geometrical setting, not independent diameter measurements |
| II.82 | Apparent projection of distant bodies into the lunar orbit | The forest analogy is authenticated in Śākalya's own text |
| II.83 | Thirty in the planetary diameter rule; Venus sixty at the lunar orbit | Independent textual witness for the endpoints, with the increment reading disputed |
| II.84 | Correction by trijyā and sphuṭakarṇa | Base diameter and variable distance correction are separate |
| II.85–88 | Rule of three with lunar/orbital reference measures and actual disk sizes; II.86 expresses lunar size as sixty multiplied by eight | Explicit native numerical and geometrical context |
| II.89–90 | Correction to apparent solar/lunar sizes; apparent smallness or largeness of distant objects | Distinguishes perceived size from size at the object's own location |

The II.83 phrase *viṣkambhāścandrakakṣāyāṃ ṣaṣṭiḥ śukrasya kīrtitāḥ* identifies the Venus diameter at the lunar orbit as 60 (yojanas in this context). The preceding half-verse contains 30 and names Mars and the other planets. The 1912 Sudhākara Dvivedī edition independently contains this same block, printed pp.22–23, albeit with severely corrupt searchable OCR [R56].

**Critical discrepancy:** the NMM searchable transliteration of the increment in II.83 reads *trimśadambhodhivardhitāḥ*. This cannot be silently equated with 7.5; a conventional ocean-number reading of four yields an increment of four rather than 7.5. Used as an arithmetic progression it would end at 46, conflicting with the explicitly stated 60. The 1912 searchable text and its variant note are also damaged by OCR; the actual glyphs could not be inspected through the available PDF image retrieval. Hence this is a **retrieved-reading discrepancy**, not a verified manuscript stemma or proof that Śākalya intended four. Raṅganātha's quoted older rule in §15.1 unambiguously interprets the increment as eight less a half. The surviving readings must be collated against the Sanskrit page images. Do not emend the NMM text or fabricate a unanimous historical reading.

### 17.2 Deriving j without entering SS VII.13 constants

The independent SS lunar-orbit unit from §15.2 is Q = 324000/21600 = 15 yojanas. The SS lunar disk M = 480 yojanas, so M/Q = 32. Independently obtain the five ranks from §16.4. Retain the adjacent-dyadic-endpoint hypothesis of §16.5:

    N = 5
    lo(j) = 2^j Q
    hi(j) = 2^(j+1) Q

Previously all j from 0 to 3 were indistinguishable using these premises alone. Now obtain the upper anchor from Śākalya II.83, NOT from SS VII.13. It is 60 yojanas. Consequently:

    2^(j+1) = 60/Q = 4
    j = log2(4) − 1 = 1
    lo = 2Q = 30
    hi = 4Q = 60
    interval = (hi − lo)/(N − 1) = 15/2 = 7.5 yojanas.

The lower endpoint is also independently concordant with the beginning of Śākalya II.83. Under the prior interpolation model, the result matches the held-out SS VII.13.

| j | Lower endpoint | Upper endpoint | Difference from Śākalya's upper anchor | Candidate result |
|---:|---:|---:|---:|---|
| 0 | 15 | 30 | −30 | Rejected |
| 1 | 30 | 60 | 0 | Unique fit |
| 2 | 60 | 120 | +60 | Rejected |
| 3 | 120 | 240 | +180 | Rejected |

An additional non-target numerical clue is Śākalya II.86, where the lunar diameter is represented as *ṣaṣṭir aṣṭāhatā* (60 multiplied by eight). The 1912 searchable edition explicitly prints 480 in this passage. This separates the number 60 from its earlier specialized application to Venus. If one takes that unmultiplied native lunar coefficient as the upper reference anchor, it yields the same j before reading either diameter-grid verse. Equivalently:

    candidate hi = M/8 = 60
    candidate lo = M/16 = 30
    candidate step = M/64 = 7.5.

This reproduces the entire grid in exact binary fractions of M. But the choice to make that lunar coefficient the **planetary upper anchor** is not stated in II.86. It is a candidate model; II.83 verifies the resulting anchor rather than explaining its selection. Neither an arbitrary choice of division by eight nor the fact that it matches the text can establish the cause. The Śākalya and SS witnesses may share, borrow, or inherit a numerical convention; direct borrowing direction and textual chronology have not been proven. This is a cross-text independent *retrieval* and a conditional unique mathematical derivation, not independent astronomical calibration.

| Body, ranked by apparent disk | Derived lunar-projected length (yojanas) | Fraction of lunar disk | SS VII.13 held-out result |
|---|---:|---:|---:|
| Venus | 60 | 8/64 | 60 |
| Jupiter | 52.5 | 7/64 | 52.5 |
| Mercury | 45 | 6/64 | 45 |
| Saturn | 37.5 | 5/64 | 37.5 |
| Mars | 30 | 4/64 | 30 |

**Evidence classification:** textual anchoring T; derivation D conditional on dyadic family and interpolation; physical explanation H/P. The notation j is this research's parameter, not an SS technical term.

### 17.3 Parameśvara — independent geometry, not a newly recovered SS gloss

Parameśvara's Āryabhaṭīya commentary *Bhaṭadīpikā* (see §12.4, R25) identifies the five disk diameters as calculated on the lunar orbit. It also cites Maya's separate numerical rule. This is direct cross-tradition evidence and must not be confused with his separate SS *Vivaraṇa*.

A new corroborating text is Parameśvara's *Goladīpikā*, second version, critical edition and translation by Sho Hirose (2017), verses 277–280 and 286–300 [R57]. The author sets the lunar mean radial distance at 34,377 yojanas, the Sun/Moon/Earth diameters at 4410/315/1050 yojanas, and develops a ratio-of-lengths derivation for the projection of apparent disks and the Earth-shadow disk. The gnomon/lamp comparison gives a similar-triangle reasoning route, not an independently observed set of five planetary sizes. In native yojanas the shadow geometry gives:

    shadow_length = R_s × D_e/(D_s−D_e)
    shadow_disk_at_Rm = D_e × (shadow_length−Rm)/shadow_length

where the radial distances and diameters are all expressed in the same source-specific yojana. These rules establish why projection to a common plane has astronomical utility: eclipse contact and obscuration depend on comparable disk lengths. They do not derive 5, 10, 15, 20, 25 or j = 1.

The public 1957 SS *Vivaraṇa* scan and RAS South Indian Sanskrit MS 137 were checked as recovery leads again, but no new legible passage of SS VII.13–14 was recovered (R52). No direct attribution about the origin of j to this Sanskrit commentary is warranted.

### 17.4 Mallikārjuna on Lalla — distinction between source text and missing gloss

A newly located Sanskrit e-text explicitly identifies its base as Bina Chatterjee's INSA 1981 critical edition of Lalla with Mallikārjuna Sūri's commentary [R58]. The relevant Grahayutyadhikāra verses are presented as digital segment 21.1–4 (chapter heading calls it the tenth chapter; the Subbarayappa/Sarma sourcebook cites chapter 11.1–4, a numbering difference that must be kept visible).

The root's verse 2 begins *pañcabhir daśabhir indriyendubhiḥ* and divides the Moon's yojana diameter by five, ten, fifteen, twenty and twenty-five (the last three expressed with number words), giving Venus, Jupiter, Mercury, Saturn and Mars. Verse 1 introduces corrected Earth–planet distance via manda and śīghra karṇas; verse 3 converts normalized diameters using the distance correction; verse 4 gives a shortcut. This is an unambiguous astronomical use of the divisor series in a text not employing Āryabhaṭa's terminal-nasal encoding for these constants. The Sanskrit lines of the root and the sourcebook translation agree on the five divisors.

**Source limitation:** the relevant e-text labels these four passages solely as *mūlam*. No intervening Mallikārjuna prose gloss is displayed there. Elsewhere in the same transcription Mallikārjuna's name occurs in chapter colophons, and the distinct Śiṣyadhītantra electronic recension includes other commentaries. These facts do not license assigning the root text or another commentary's prose to Mallikārjuna. The complete 1981 print edition and exact gloss at this locus must still be consulted; this is direct verification of Lalla and an audit of the limits of the available Mallikārjuna witness, not an authenticated quotation of his reasoning.

### 17.5 Why the nasal divisors have an astronomical purpose (and what remains unproven)

Combine independent pieces established before looking at the target Gītikā 7:

1. Gītikā 2 names ṅ and m in its numeral key, and Bhāskara I independently cites the five-column grammatical organization (§16.3). Equal column steps across their alphabetic indices generate the five terminal nasals.
2. Ārya Gola 4 and the independently recovered visibility comparison give the same apparent-size ranks as Lalla (§16.1 and §16.4).
3. Govindasvāmin's Mahābhāskarīya VI.44,56–60 speaks of apparent diameter/visibility and effective distance divisors used for parallax/depression correction (§16.2). Using orbital distances without the intended rescaling would diminish these corrections. This is historically attested astronomical motivation for reciprocal lengths.
4. Lalla's explicitly numerical version separates that astronomical prescription from a particular alphabetic code. The five factors are portable between number words and consonants.

Let k(n) = w(n−1)+c for column c and width w. The condition that effective denominators be proportional to rank with no additive intercept gives c=w. Grammar independently gives w=5. Hence with the *declared* rank-proportional hypothesis, k(n)=5n; the unique alphabet column is terminal/nasal. The independent anchors supply the same result. For the Ārya lunar disk M=315 and Rm=34,377 yojanas, use:

    folded disk F(n) = M/k(n)
    effective distance E(n) = k(n) × Rm
    F(n)/Rm = M/E(n).

| Rank | Body | Generated letter | k | F (Ārya yojanas) | E (effective Ārya yojanas; not actual orbital distance) |
|---:|---|---|---:|---:|---:|
| 1 | Venus | ṅ | 5 | 63 | 171885 |
| 2 | Jupiter | ñ | 10 | 31.5 | 343770 |
| 3 | Mercury | ṇ | 15 | 21 | 515655 |
| 4 | Saturn | n | 20 | 15.75 | 687540 |
| 5 | Mars | m | 25 | 12.6 | 859425 |

All match the Āryabhaṭīya Gītikā 7 holdout. The identity is exact, not observational proof of the resulting effective distance. Where F is given independently for a planet, one can invert the model to infer k=M/F; if rank proportionality is supported for all five, then w=k/n. For example, an independently calibrated Venus F would determine w=M/F(1), which could then be tested on all four other bodies. The known visibility ranks alone provide inequalities and cannot determine that numerical w or the proportionality hypothesis.

The terminal nasals were exceptionally economical because the same column packs the equal-step reciprocal denominators into five consecutive varga finals. This is a defensible computational/philological explanation; the statement that they were chosen *because* of a particular astronomical measurement is not in the recovered texts. Lalla's number-word version supports the numerical astronomical function independently of the nasal spelling; it does not resolve the original order of invention.

### 17.6 Common law, tests and remaining degrees of freedom

For any graha i, let D_i be its diameter, R_i its distance and Rm the lunar reference distance (all source-specific yojanas):

    F_i = D_i × Rm/R_i
    F_i/M = (D_i/M) × (Rm/R_i).

The SS table is affine in the rank of F_i; the Ārya table is affine in the rank of 1/F_i. These are distinct specializations of the same projection law. The SS rank sequence in normalized units is (8,7,6,5,4)/64; for Ārya it is (1/5,1/10,1/15,1/20,1/25). The numbers are dimensionless until multiplied by their respective lunar disk in yojanas. A scale transformation cannot turn an endpoint ratio of 2 into 5. Projection, ranking, and distance correction are independently established; an identical astronomical constant-generating law for both is not.

An observational test would need a separately recorded relative apparent disk or independently calibrated effective distance, exact conditions and yojana standard, then hold the numerical grid out of the calibration. Neither the forest analogy, similar-triangle geometry nor alphabet classifications alone furnish that observation.

### 17.7 Research ledger at v1.5 (superseded by §18.7)

| Task | v1.5 result | Remaining |
|---|---|---|
| Śākalya II.82–90 | Direct relevant text located; forest analogy, 30 and 60, lunar 60×8, projection and distance correction verified via transliteration and OCR | Images/manuscripts of v.83 to settle increment discrepancy; chronology and transmission |
| Determine SS j without presupposing j or using SS VII.13 | Unique j=1 in defined adjacent-dyadic family, using separately retrieved Śākalya Venus anchor | Historical origin of the 60 anchor and equal interpolation |
| Parameśvara Ārya and Goladīpikā | Direct Ārya gloss retained; new independent native geometry/relative-distance evidence via critical translation | Specific Sanskrit SS Vivaraṇa VII.13–14 remains unavailable |
| Mallikārjuna | Relevant Sanskrit edition/transcription and its root section recovered; 5-divisor astronomical use independently checked | Actual prose gloss is missing at this locus in retrieved text; print collation |
| Ārya terminal nasals | Independently generated via numeral-key anchors or rank-proportional hypothesis and grammar; effective-divisor astronomical purpose corroborated | Demonstrate original astronomical calibration and why rank-proportionality was selected |
| Common formula | Exact lunar-reference projection and reciprocal equivalence established | One historically authenticated numerical generator for both progressions not established |

Remaining earlier commentary leads (Yallaya, Rāmakṛṣṇa Ārādhya, Bhūdhara, Tamma Yajvā, Nīlakaṇṭha, other original witnesses) are unchanged. This checkpoint does not claim their completion.

### 17.8 References added in v1.5

- **R55.** Śākalya, *Brahmasiddhānta*, National Mission for Manuscripts, Prakashika 44; second praśna, ch. II.82–90, edited text pp.47–48 and transliteration pp.121–122: https://namami.gov.in/sites/default/files/book_pdf/Prakashika-44%20Brahmsiddhant-Final.pdf . Searchable transliteration read; image-level collation unsuccessful.
- **R56.** Sudhākara Dvivedī (ed.), *Jyotiṣasiddhāntasaṃgraha*, Benares Sanskrit Series, 1912, Śākalya Brahmasiddhānta II.82–90, pp.22–23 and variant note (OCR unreliable): https://upload.wikimedia.org/wikipedia/commons/3/39/%E0%A4%9C%E0%A5%8D%E0%A4%AF%E0%A5%8C%E0%A4%A4%E0%A4%BF%E0%A4%B7%E0%A4%B8%E0%A4%BF%E0%A4%A6%E0%A5%8D%E0%A4%A7%E0%A4%BE%E0%A4%A8%E0%A5%8D%E0%A4%A4%E0%A4%B8%E0%A4%82%E0%A4%97%E0%A5%8D%E0%A4%B0%E0%A4%B9%E0%A4%83.pdf .
- **R57.** Sho Hirose, *Critical Edition of the Goladīpikā (Illumination of the Sphere) by Parameśvara with Translation and Commentaries*, doctoral dissertation, 2017, GD2 277–300, translation pp.112–114, discussion §22.5–6: https://www.academia.edu/77471799/Critical_edition_of_the_Golad%C4%ABpik%C4%81_Illumination_of_the_sphere_by_Parame%C5%9Bvara_with_translation_and_commentaries .
- **R58.** Lalla, *Śiṣyadhīvṛddhidatantra*, Bina Chatterjee (ed.), INSA, 1981, Sanskrit edition with Mallikārjuna; digital section 21.1–4, https://vishvasa.github.io/jyotiSham/observation/history/hindu/prakIrNam/pramANa-sankalanam/early_sisyadhivrddhida/sarva-prastutiH/02/ (root, not gloss). Edition attribution: https://vishvasa.github.io/jyotiSham/observation/history/hindu/prakIrNam/pramANa-sankalanam/early_sisyadhivrddhida/sarva-prastutiH/ . Catalogue R53. Compare sourcebook printed p.268, Lalla 11.1–4: https://www.wisdomlib.org/hinduism/book/indian-astronomy-a-source-book/ocr/1621529/312 .


## 18. Native-scale hypothesis tests, original optical-correction commentary, and Śākalya variant audit (v1.6)

**Scope:** only native yojana lengths and dimensionless ratios. No modern astronomical diameters, distance calibration or propagation-speed calculation. This section expands §6.1 and tests the two numerical selection problems without entering the target numbers. The source texts establish the methods and endpoints; the proposed compression objectives below are modern mathematical reconstructions, not newly discovered Sanskrit rules.

### 18.1 Śākalya variant audit: three editions, named manuscript witnesses, and corrected chronology

A cleaner alternate copy of Somenath Chatterjee's 2019 NMM edition (R59) was retrieved. Its Sanskrit edited text p.47 and Roman transliteration p.121 **both** read the same substantive increment compound, *triṃśadambhodhivardhitāḥ* (त्रिंशदम्भोधिवर्धिताः), in II.83. The preceding planet names are clear in the transliteration as *bhaumārkibudhajīvānām* (Mars, Saturn, Mercury, Jupiter). Venus is explicitly 60 on the lunar orbit. The edition's English explanatory section also reports the thirty and sixty endpoints but does not resolve the amount of the increase.

II.86 supplies the solar 6500 and lunar 480 yojana diameters; the lunar value is expressed as *ṣaṣṭir aṣṭāhatā* (sixty multiplied by eight). II.88 identifies the disk length on the Moon's mean orbit as bimbayojana. II.90 distinguishes apparent smallness/largeness at distance from an object's unchanged size at its own location.

| Witness | Exact locator | Increment evidence | Status |
|---|---|---|---|
| Chatterjee 2019 NMM edited Sanskrit | II.83, p.47 | ambhodhi compound | Searchable Sanskrit confirmed |
| Same editor's transliteration | II.83, p.121 | ambhodhi compound | Corroborates edition reading; not an independent manuscript |
| Same editor's English notes | II.83–84, around printed pp.181–183 | Increase unspecified, endpoints 30 and 60 | Does not adjudicate amount |
| V. P. Dvivedī 1912 Benares Sanskrit Series 152 | II.83, pp.22–23; footnote to v.83 | OCR damaged; variant note cannot be assigned a secure text | Image collation required |
| D. G. Dhavale 1996 BORI, Government Oriental Series Class A no. 8 | Independent critical edition of Śākalyasaṃhitā | Passage not available | Identified, public archive item returns 404 / item not found |
| Raṅganātha on SS VII.13 | R41 | Eight less half, i.e. 7.5, in the quoted older rule | Direct commentary, not a manuscript of II.83 |
| SS VII.13 | R9/R41 | arddhārdha: half of half of thirty | Secure arithmetic rule |

The earlier section called the discrepancy a possible OCR problem. The agreement between the 2019 Sanskrit and Roman text strengthens it to a **printed-edition reading discrepancy**. It does not establish which manuscript supplied the phrase or whether an editor made an error. The line lacks a legible witness-specific apparatus in the retrieved passage; no manuscript is silently assigned the reading.

If ambhodhi is interpreted as the usual four oceans, the first four disks are 30,34,38,42 yojanas and Venus is separately specified as 60. Extending the same increment to Venus would predict 46, fourteen less than the specified 60. If a seven-ocean interpretation is tried, the progression would reach 58, still two short; independent Venus could be an exception. SS's 7.5 reaches 60 exactly. The Sanskrit alternatives have compatible eight-syllable pādas, so metre alone does not decide the reading. An interpolated 7.5 is the unique constant increment if both endpoints and uniform spacing of all five are imposed. That mathematical result does not authorize correcting the printed Sanskrit.

**Witness inventory, directly from Appendix A, p.215, Chatterjee edition [R60]:**

| Siglum | Institution and identifier | Script | Relevant reading |
|---|---|---|---|
| B1 | Asiatic Society, Kolkata G 767, fols.1–38 | Devanagari | II.83 folio not independently inspected |
| Be | Asiatic Society SC IB 12 (V.1/2), 23498, pp.6–32 | Bengali | II.83 folio not independently inspected |
| D1 | BORI Pune, no.345 of 1882–83, 22 folios | Devanagari | II.83 folio not independently inspected |
| Ba | V. P. Dvivedī 1912 printed text | Devanagari | Damaged searchable text; check printed note |
| Additional catalogue lead | Oriental Research Institute Mysore, P.2563, IGNCA OIR418/OI3174 | Telugu palm leaf, incomplete | Contents of II.83 not confirmed; distinct witness lead |

The 1996 Dhavale edition was traced to a specific public scan URL, but the site displayed item not found. The alternative 2019 PDF is text-retrievable but its page images could not be loaded. Thus direct folio-by-folio collation remains incomplete. A later worker should obtain Dhavale's II.83 apparatus and the original B1, Be, D1 folios; first establish whether each preserves II.83, then transcribe exactly and record variants without normalization.

**Chronology correction:** Chatterjee's introduction and conclusion place Śākalya's compilation no earlier than the ninth century and associate it with the Saura tradition. Consequently §17's “independent endpoint” means independently retrieved wording, not a chronologically prior or genetically independent origin for SS. The chronology and transmission of the expanded Paitāmaha/Pauliśa traditions also require care: an older model is reported by later surviving texts. No direct borrowing chain is supposed.

### 18.2 Why 60? Independent earlier-table anchor and a new quantitative holdout test

The successive-halving model attributed to Pauliśa by al-Bīrūnī (India, chapter 55, R61) gives the following Moon-normalized ratios for the five ranked planets. These are independently confirmed in part by the older-family expanded Paitāmaha readings discussed in §14.2. The corrected whole table is a model witness, not a claim that all yojana standards were physically identical.

| Rank n | Body | Earlier halving ratio | Earlier-family comparison length on M=480 (yojanas) |
|---:|---|---:|---:|
| 1 | Venus | 1/2 | 240 |
| 2 | Jupiter | 1/4 | 120 |
| 3 | Mercury | 1/8 | 60 |
| 4 | Saturn | 1/16 | 30 |
| 5 | Mars | 1/32 | 15 |

The median of the five is 480/2^3 = 60, which also equals their geometric mean: because the exponents 1 through 5 average to 3. This derives the number using the complete earlier halving law and five ranked bodies, without the Venus constant from SS or Śākalya. Choosing the median as a new upper endpoint is an additional hypothesis; note that it originally belongs to Mercury, not Venus.

A stronger *conditional* derivation does not even assume that the median itself is the selected upper endpoint. Suppose we replace a steep five-rank geometric progression with the prior adjacent-dyadic endpoint family of §16.5 (retaining the independently recovered Q=15 and number of planets, and the already-declared equal-spacing/endpoint-doubling hypotheses). Choose the member that minimizes the sum of squared logarithmic changes from the earlier model. This criterion treats multiplication and division by the same factor symmetrically, which is appropriate for a proposed multiplicative compression of length ratios. It is NOT attested as an ancient selection rule.

Let old_n=M/2^n and new_n(j)=Q 2^j (2−(n−1)/4). On both sides M=480 (the comparison convention, same as native SS lunar diameter). Define:

    E(j) = sum over n=1..5 of [ln(new_n(j)/old_n)]^2
    r_n = 2 − (n−1)/4
    geometric mean(old_n) = M/8
    geometric mean(r_n) = (2 × 7/4 × 3/2 × 5/4 × 1)^(1/5)
                         = (105/16)^(1/5).

For continuous j, setting the derivative of E(j) to zero yields:

    j* = log2[(M/8)/(Q × (105/16)^(1/5))]
       = 1.457150896...
    E(j) is a strictly convex quadratic in j.

For integral j, therefore, the unique nearest integer is 1. This independently selects the previously undetermined exponent. The **target 60, 30 and 7.5 are never input** to this calculation: they appear after the exponent selection.

| Candidate j | Upper endpoint (yojanas) | Lower endpoint (yojanas) | Squared log-change sum | Absolute length error sum (yojanas) | Squared length error (yojanas²) |
|---:|---:|---:|---:|---:|---:|
| 0 | 30 | 15 | 7.816877 | 352.5 | 54421.875 |
| 1 | 60 | 30 | 3.218217 | 285 | 37462.5 |
| 2 | 120 | 60 | 3.424086 | 255 | 19575 |
| 3 | 240 | 120 | 8.434486 | 435 | 47925 |

Consequently j=1 gives Venus 4Q, Mars 2Q, increment Q/2 and the intermediate three lengths. The five held-out SS root values agree exactly. Śākalya II.83's two endpoints are also reproduced.

**Sensitivity and negative control:** if we instead minimize absolute or squared yojana differences, j=2 wins among these candidates, not j=1. Maximum absolute log-change ties j=1 and j=2. Thus this is an exact mathematical reconstruction *conditional on the chosen error measure*, potentially useful in studying earlier/later rank-system transformation. There is no evidence that SS authors minimized logarithmic differences, and we are testing the merit of an independently reported table retrospectively. It cannot establish historical motivation. The new result improves upon assuming j but not upon the underlying historical identifiability problem.

The older data also permit a simple median-to-median-lower-neighbour interpolation as in §15.3, and Śākalya's lunar M=60×8 corroborates the scale. None explains the original planetary association on its own.

### 18.3 Bhāskara I and Sūryadeva: the missing astronomical explanation of the terminal nasals

A second original commentary passage has been located in Bhāskara I's gloss on Āryabhaṭīya Kālakriyāpāda 25, under the heading tārāgrahāṇām sphuṭayojanakarṇānayanam (obtaining the corrected yojana-distance divisor of the star-planets), GRETIL lines 3343–3344 [R62]. The key phrase is:

> ṅādiguṇakāraiḥ dṛṣṭiparikarma kriyate

The multipliers beginning with ṅ are used for a correction of sight. The preceding sentences explicitly answer an objection that such distances contradict the actual orbits: planets remain on their orbits; these multipliers are used for a distinct optical computation. Bhāskara then describes the correction using the mean divisor, manda and śīghra karṇas, and a combination of two proportional calculations.

In dimensionless normalized geometry, let u=mandakarṇa/trijyā and v=śīghrakarṇa/trijyā. Then:

    E_mean(n) = k(n) × Rm
    E_corrected(n) = E_mean(n) × u × v
    D_common = M
    projected diameter-equivalent = M × Rm / E_corrected(n).

All E and D quantities are yojanas. For mean correction u=v=1, the last expression becomes M/k(n). The commentator's point is that the effective distance denominator is not an assertion about actual orbital radius. It is used for conjunction geometry, including the corrections for the observer's position. This is more specific than the earlier Gītikā 7 commentary alone.

Sūryadeva Yajvan's Bhataprakāśa on Gola 4 [R63] explicitly connects the increasing visibility thresholds with progressively smaller disks and cites the Gītikā 7 body order. This is another original commentary witness in addition to Bhāskara I and Govindasvāmin. It provides independent support for the **order** of the ranks and the astronomical meaning of the nasal sequence, not for the magnitude of the reciprocal slope.

| Source | Role |
|---|---|
| Āryabhaṭīya Gītikā 2 | Alphabetic numeral key, including named endpoint characters |
| Gītikā 7 | Direct five terminal-nasal diameter fractions |
| Gola 4, Bhāskara I and Sūryadeva's glosses | Independently given visibility order; explicit linkage to decreasing disk size |
| Bhāskara I on Gītikā 7 | Five effective distance divisors; observed conjunction corrections motivate their use |
| Bhāskara I on Kālakriyā 25 | Explicit optical-correction justification and separate actual-orbit geometry |
| Govindasvāmin on Mahābhāskarīya VI.56–60 | Same effective-distance method, including observed correction motivation |
| Lalla Grahayutyadhikāra 2–4 | Same five numerical denominators without terminal-nasal code |

Sūryadeva's printed Gītikā 7 gloss also spells out all five division values in words, while the source's searchable OCR is damaged in parts. The digitization must not turn those errors into new root-text variants. The five-factor rule is already verified from Bhāskara I's Sanskrit. Mallikārjuna's specific prose remains missing at the relevant Lalla locus.

### 18.4 Derive the factor five from a declared effective-distance approximation (new holdout)

The earlier halving model in §18.2 can be represented on any chosen lunar diameter M in that model's yojana scale as M/2^n. Using the optically equivalent distance formulation established by Bhāskara I, this earlier size profile is algebraically equivalent to effective multipliers a_n=2^n, namely 2,4,8,16,32. This is a mathematical bridge; we do NOT claim Pauliśa used Bhāskara's particular distance interpretation.

Now approximate these five effective multipliers using one increasing integer multiple per rank:

    k(n)=m n, n=1..5.

The single-parameter zero-intercept model is the simplest arithmetic map with an equal increment and no independent intercept. It is compatible with consecutive class-terminal numerals when m is a class width. **This is a hypothesized simplification, not something the visibility order logically forces.** Keep the Arya target divisor m=5 out of the calculation.

Choose m to minimize squared changes in the effective yojana-distance denominators measured in units of lunar radial distance Rm. The factor Rm² cancels:

    L(m) = sum [Rm(2^n−m n)]²/Rm²
         = sum (2^n−m n)².
    dL/dm = 0
    m* = sum n 2^n / sum n²
       = (2+8+24+64+160)/(1+4+9+16+25)
       = 258/55 = 4.69090909...

Because L is strictly convex, the nearest integer uniquely minimizes the integer-constrained objective:

    m = 5.

| m | Predicted effective multipliers | L(m) |
|---:|---|---:|
| 1 | 1,2,3,4,5 | 903 |
| 2 | 2,4,6,8,10 | 552 |
| 3 | 3,6,9,12,15 | 311 |
| 4 | 4,8,12,16,20 | 180 |
| 5 | 5,10,15,20,25 | 159 |
| 6 | 6,12,18,24,30 | 248 |
| 7 | 7,14,21,28,35 | 447 |
| 8 | 8,16,24,32,40 | 756 |

This is a notable exact *holdout reproduction*: no Arya numerical diameter is fitted; the factor five follows from the earlier geometric system, the chosen one-parameter family, and a stated effective-distance loss. The integer optimum also agrees with the separate Sanskrit grammatical class width derived in §16.3. For M=315 native Arya yojanas the results are:

| Rank | Body | Earlier modeled equivalent factor | Predicted factor | Terminal nasal | Native folded Arya yojanas | Effective mean Arya yojana-distance (Rm=34377) |
|---:|---|---:|---:|---|---:|---:|
| 1 | Venus | 2 | 5 | ङ ṅ | 63 | 171885 |
| 2 | Jupiter | 4 | 10 | ञ ñ | 31.5 | 343770 |
| 3 | Mercury | 8 | 15 | ण ṇ | 21 | 515655 |
| 4 | Saturn | 16 | 20 | न n | 15.75 | 687540 |
| 5 | Mars | 32 | 25 | म m | 12.6 | 859425 |

**Why rank proportionality is not yet derived historically:** the least-squares reconstruction *assumes a one-parameter through-origin arithmetic family* rather than deriving that family from observations. Allowing a free intercept improves the arithmetic fit (unconstrained least squares yields 7.2 n−9.2, but its first prediction is negative and thus unsuitable as a positive optical divisor). Other positive affine and non-linear models remain possible. A log-error objective on the same through-origin multipliers gives continuous optimum 3.0708156 and integer optimum 3, not 5. Therefore the successful least-squares reconstruction is sensitive to its loss scale. Ancient selection of the approximation criterion and the rank-proportional law is not attested in the inspected Sanskrit texts.

This is the most promising additional mathematical hypothesis: a geometric sequence of effective yojana-distance multipliers can be simplified to a uniformly stepped arithmetic sequence, and the one-parameter squared-error projection gives exactly the terminal-nasal pattern. Bhāskara's optical correction explains why using effective distance rather than disk length is a meaningful space to investigate. But the data available do not prove that such a projection was performed historically.

### 18.5 Visibility thresholds as an independent rank coordinate, not a calibration

Gola 4 specifies the visibility sequence 9,11,13,15,17 (dimensionless threshold labels for this comparison), explicitly linked by Bhāskara I and Sūryadeva to decreasing apparent sizes. Set a rank n=(v−9)/2+1 from that independently transmitted sequence. The no-intercept factor rule then gives k=m(v−7)/2. With the independently reconstructed candidate m=5:

    k(v)=(5/2)(v−7)
    F(v)=315/k(v)=126/(v−7) yojanas.

The origin v=7 is the extrapolated zero, not a separately measured threshold; it is algebraically determined by numbering the first planet as rank 1. A model through a different origin or a nonlinear brightness/visibility relation yields other possible sizes. Venus's own multiple visibility states are discussed by Bhāskara I; that fact further warns against making a universal exact visibility-to-diameter rule. The Moon has a separately stated threshold and diameter and is not an artificial zero-rank member.

### 18.6 Common reconstruction from one earlier rank profile

A common input profile is now available for two distinct simplifications:

    old normalized F(n)/M = 2^(−n)
    old effective distance multiplier = 2^n.

| Model | Quantity simplified | Restricted family and research objective | Derived result |
|---|---|---|---|
| SS | Folded diameter profile | Adjacent dyadic endpoint grid; minimize squared proportional (log) changes | j=1, 60 down to 30 in equal 7.5 yojana steps |
| Arya | Effective yojana-distance multiplier | Positive integer slope through origin; minimize squared distance changes | m=5, five terminal nasals, F=315/(5n) |
| Both | Optical geometry | F=D×Rm/R | Same lunar reference projection |

Neither simplification requires the target numbers as inputs; both depend on explicitly declared modeling criteria chosen for this research. These distinct objective functions are not a single historically attested generating principle, and they cannot be claimed to establish transmission from the earlier halving tradition. Same geometry; different parameterization and loss choices. The results are testable working hypotheses only.

Replication (Python 3, arithmetic and logarithms, no external datasets):

    from math import log, log2
    from fractions import Fraction as F
    M, Q = 480, 15
    a = [M / (2**n) for n in range(1,6)]
    def pred(j,n): return Q * 2**j * (2-(n-1)/4)
    def loss(j): return sum(log(pred(j,n)/a[n-1])**2 for n in range(1,6))
    j = min(range(-8,9), key=loss)
    m0 = F(sum(n*2**n for n in range(1,6)), sum(n*n for n in range(1,6)))
    m = min(range(1,65), key=lambda m:sum((m*n-2**n)**2 for n in range(1,6)))
    assert j == 1 and m0 == F(258,55) and m == 5
    assert [F(pred(j,n)) for n in range(1,6)] == [60,F(105,2),45,F(75,2),30]
    assert [F(315,m*n) for n in range(1,6)] == [63,F(63,2),21,F(63,4),F(63,5)]

### 18.7 Outstanding primary-source ledger (v1.6)

| Investigation | Result | Open task |
|---|---|---|
| Śākalya II.83 | Sanskrit + transliteration concordantly read ambhodhi; printed edition conflict with SS identified | Collate Dhavale 1996, B1, Be, D1, Ba images and any applicable Telugu witness |
| SS 60 origin | Earlier halving geometric median gives 60; proportional-loss minimization gives j=1 without using SS or Śākalya 60 | Authenticate the selection criterion and historical relation |
| Ārya rank proportionality | Visibility order from three commentaries; Bhāskara's explicit optical-correction passage; least-squares effective-factor fit uniquely gives 5 under rank-proportional hypothesis | Deduce or authenticate the choice of approximation family and criterion independently of known result |
| Sūryadeva | Gola 4 explicitly connects visibility order and Gītikā 7 | Exact printed apparatus for Gola 4 and other relevant passages |
| Parameśvara SS Vivaraṇa | Previous leads retained, no new direct VII.13–14 reading | Obtain 1957 edition or MS passage |
| Mallikārjuna Sūri | Prior root/edition identification retained | Original relevant gloss still inaccessible |
| Other listed commentators | Pending from prior ledger (Nīlakaṇṭha, Yallaya, Rāmakṛṣṇa Ārādhya, Bhūdhara, Tamma Yajvā) | Passage-level verification; do not mark complete |

### 18.8 New references

- **R59.** Somenath Chatterjee (ed.), *Brahmasiddhānta in Śākalyasaṃhitā*, NMM, 2019, pp.1–2,47–48,121–122, translation notes II.83–84, concluding p.206; cleaner alternate PDF: https://www.namami.gov.in/sites/default/files/Prakshika/Prakashika-44%20Brahmsiddhant-Final.pdf . Same edition as R55, not an additional manuscript. Printed-page images not recovered.
- **R60.** Same edition Appendix A p.215, manuscript list: https://namami.gov.in/sites/default/files/book_pdf/Prakashika-44%20Brahmsiddhant-Final.pdf#page=223 . IGNCA *Catalogue of Manuscripts*, Jyotish vol.6 part 1, p.162, entry 1391: https://ignca.gov.in/PDF_data/Jyotish-Vol-6-Part-1.pdf#page=180 . D. G. Dhavale (ed.), *The Brahmasiddhānta of Śākalyasaṃhitā*, BORI, 1996, Government Oriental Series Class A No.8, bibliographic catalogue https://ci.nii.ac.jp/author/DA03074659?p=2 ; scan listing cited by a recent bibliography: https://archive.org/details/BrahmasiddhantaOf-Shakalyasamhita (item not found at access). Correct 1912 editor name Vidhyeśvarī/Vindhyeśvarī Prasād Dvivedī as stated by NMM; earlier attribution to Sudhākara as editor in R56 should not be relied on without the title-page collation.
- **R61.** Al-Bīrūnī, *India*, ch.55, Sachau translation vol. II, Pauliśa successive-halving disk fractions: https://classicalastrologer.com/wp-content/uploads/2012/12/alberunis_india_vol-ii.pdf#page=96 ; Arabic text/translation https://indike.org/pramana/inf.isl.ar.biruni.tahqiq-ma-lil-hind.55 . Historical quotation witness, not a surviving original Pauliśa manuscript. Compare R32 and R22 for the expanded Paitāmaha data and textual discrepancies.
- **R62.** Āryabhaṭa, *Āryabhaṭīya*, Bhāskara I bhāṣya on Kālakriyā 25, section tārāgrahāṇām sphuṭayojanakarṇānayanam, GRETIL lines 3343–3344 (K. S. Shukla 1976 edition): https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AryabhaTa-AryabhaTIya-comm.htm . Cross-reference Gītikā 7 and Gola 4; machine translation for orientation only https://indike.org/pramana/in.astro.siddhanta.early.aryabhatiya%21bhaskara1.1614-1713 .
- **R63.** Sūryadeva Yajvan, *Bhaṭaprakāśa* on Āryabhaṭīya Gola 4, K. V. Sarma edition, Sanskrit text under Candrādīnām udayāstamayaḥ: https://sa.wikisource.org/wiki/ARYABHATIYA_OF_ARYABHATA (line 1255 in retrieved view); alternative PDF https://www.ebharatisampat.in/pdfs/ebharati-pdf-1644218746AryabhatiyaofAryabhata-Commentary-SuryadevYajan-KVSharma-Vol-3.pdf . OCR checked against context; do not count as separate historical witnesses.


## 19. Dhavale 1996 manuscript apparatus, rank transformations without fitted target numbers, and identifiability (v1.7)

**Scope:** native yojanas and dimensionless ratios. All previous sections and twelve embedded illustrations preserved. No external physical calibration or propagation calculations. This section supersedes the inaccessible-Dhavale status in §§18.1 and 18.7 and the broken archive link in R60.

### 19.1 Direct critical-edition recovery: II.83, p.22

The correct archive identifier is **BrahmasiddhantaOfShakalyasamhita**, without the hyphen previously used in R60. D. G. Dhavale (ed.), *The Brahmasiddhānta of Śākalyasaṃhitā*, BORI, 1996, Government Oriental Series Class A no.8 [R64], was opened in the Internet Archive BookReader. The two printed pages 22–23 are scanned together on leaf 22 (reader notation 22/62). The image, not merely OCR, was inspected and magnified.

The base text in II.83 contains the increment compound **त्रिंशदम्भोधिवर्धिताः** (*triṃśadambhodhivardhitāḥ*) and states Venus's diameter as 60 at the lunar orbit. This verifies that the ocean-number reading predates the 2019 edition and is not an invention of its OCR. However, Dhavale's apparatus documents a decisive alternative:

- The additional verse after II.83 is placed in the footnote of Ba (the 1912 printed edition) but in the running text of **all other manuscript witnesses**, according to Dhavale's note.
- Its first line contains a wording apparently beginning *vyardhāṣṭavardhita-* (reading of the magnified scan, provisional at the individual conjunct level), followed by the thirty/diameter wording; compare Raṅganātha's explicit eight-minus-half interpretation in §15.1. Its second line lists the same four planets in the lunar-orbit context. The editor explicitly cites SS VII.13 for comparison.
- The mathematical sense of the alternative, supported by that commentary, is an addition of 8−1/2 = 7.5 from an initial 30. The alternative does not provide a reason why 30 was originally selected.
- The separate II.83d variant is recorded against Ba, Be, D₁. It concerns the last word, not an independently assigned numerical increment. Do not infer that only these three witnesses contain the numerical alternative.
- The critical report is evidence of editorial collation, not a direct reading of every original manuscript folio. No individual original leaf or Telugu witness has been independently inspected in this checkpoint. The exact compound in the additional verse should be retranscribed from the high-resolution scan or print copy before publishing a diplomatic Sanskrit transcription.

This distinction matters: two different formulations coexist in the textual tradition; they are not merely incompatible data from different schools. The supplement is expressly compared to SS VII.13. It also means the two rules must not be treated as statistically or genealogically independent. Dhavale's introduction is reported to regard this Śākalya work as based upon the received SS; Chatterjee's chronology likewise dates the compilation later (§18.1).

| Source/reading | Mars | Saturn | Mercury | Jupiter | Venus | Evidence |
|---|---:|---:|---:|---:|---:|---|
| Śākalya II.83 base text, ocean = four (interpretation) | 30 | 34 | 38 | 42 | 60 explicitly | T for compound and endpoint; D/H for numerical interior |
| Śākalya II.83 additional verse, read with Raṅganātha | 30 | 37.5 | 45 | 52.5 | 60 | T for existence and placement; C/D for increment interpretation |
| SS VII.13 | 30 | 37.5 | 45 | 52.5 | 60 | T/D |
| Śākalya II.86 | — | — | — | — | — | Lunar diameter 480 and solar diameter 6500 yojanas |

For the base text, applying a four-yojana increment even to Venus would give 46, not 60. The supplement yields all five values in one progression. That is a reason the supplementary reading is computationally coherent, not proof it represents the earliest archetype. Nor should ambhodhi be silently replaced with the supplementary reading in the base verse.

II.85–90 on the same scanned page distinguish lunar-orbit equivalent disk lengths, the conversion to a body's own disk length using proportional measures, the solar/lunar own-orbit diameters, and corrected bimbayojana. II.90 explains changes in apparent magnitude with distance without changing the object itself. These are direct geometric statements, not a logarithm algorithm. The forest analogy in II.82 had already been verified in the 2019 edition (§17.1). The new collation confirms the arithmetic supplement's broad attestation.

### 19.2 Deriving the logarithmic *form* without assuming logarithms

Index the five bodies from largest to smallest folded disk (Venus, Jupiter, Mercury, Saturn, Mars). In the earlier Pauliśa quotation, the reference profile is obtained by successive halvings. Write the old folded diameter as Xₙ, with lunar diameter M_old:

    Xₙ = M_old / 2^n, n=1..5.

In SS its independent textual rule is an additive step in the reverse body order. Write Yₙ = A−(n−1)B yojanas, with A and B for now unspecified.

Neither source's recurrence assumes a logarithm. The old recurrence gives a **unique integer count of halvings**:

    n = log₂(M_old/Xₙ).

Substitution, not fitting:

    Yₙ = A+B−B log₂(M_old/Xₙ)
       = A+B+B log₂(Xₙ/M_old).

Thus equal old multiplicative steps correspond to equal new additive steps; a logarithm is the mathematical consequence **on this five-point grid**, not an asserted ancient computational operation. The formula's shape follows from the two source rules even before using the SS endpoints or step. If one demanded that all successive doublings of the old ratio generate the same change, the recurrence extends uniquely to the integer dyadic grid; extension to a continuous logarithm additionally requires a suitable regularity and constant proportional response across all multiplicative factors. No such general law has been found in the Sanskrit.

The previously reported 64-part grid and half-division quantum are checked, not assumed in this algebra. Insert textual SS A=60, B=7.5 and M_SS=480 only now:

    Yₙ / M_SS = (9−n)/64
              = [9+log₂(Xₙ/M_old)]/64.

The ratio of first to fifth changes from 16:1 (earlier profile) to 2:1 (SS). This is genuine numerical compression of the dynamic range. But **the numeric outputs do not by themselves identify the historical selection principle**. The texts could be independent approximations to perceived disk sizes; the old and new grids can be related algebraically even if no author transformed one into the other. Neither the arbitrary continuous extension nor the squared log-loss optimization (§18.2) may be attributed to SS without evidence. The earlier fit obtained j=1 under one declared loss; other losses chose j=2 or tied.

### 19.3 Āryabhaṭīya: from optical geometry to the question of rank proportionality

Bhāskara I's gloss on Kālakriyā 25 and Gītikā 7 establishes a common assumed lunar disk with different effective distance factors for sight correction (§18.3). Let Eₙ be an effective yojana-distance divisor at the mean configuration and R_m the lunar radial distance. Define kₙ=Eₙ/R_m. Geometrically,

    Fₙ=M_A/kₙ.

This derives the reciprocal relationship but does not prescribe kₙ. The numeral key and Sanskrit consonant classes independently establish five rows of five letters, with terminal nasals at the fifth position of each row. If the rule is to select one common within-row column c in each consecutive varga, the grammar (not a fitted planetary formula) yields:

    k_c(n)=5(n−1)+c,  c∈{1,2,3,4,5}.

This is not a prior assumption of proportionality through zero; it derives fixed-column affine spacing from the numeral grid. Only c=5 produces k=5n, by the additional rule that the selected letter closes each row. Gītikā 7 verifies that the author selected those nasals, but there is no independent evidence that astronomy requires terminal rather than initial or medial class members.

| Column | Effective divisor candidate | Sum squared difference from prior dyadic effective factors |
|---:|---|---:|
| 1 | 1,6,11,16,21 | 135 |
| 2 | 2,7,12,17,22 | 126 |
| 3 | 3,8,13,18,23 | 127 |
| 4 | 4,9,14,19,24 | 138 |
| 5 (nasal) | 5,10,15,20,25 | 159 |

**New negative control:** remove the arbitrary through-origin restriction of §18.4 while retaining the independent five-column width and earlier dyadic data [2,4,8,16,32]. Then squared effective-distance loss chooses c=2, not c=5. Derivation: minimize Σ[2^n−5(n−1)−c]²; its real optimum is (62−50)/5=12/5=2.4, giving integer c=2. The winning row is numerically different from the ancient rule despite using the same earlier profile and the independently attested class width. Allowing arbitrary positive integer slope a and initial value c yields minimum loss 93 at a=6, c=1, i.e. [1,7,13,19,25]. This is the constrained positive solution; real unconstrained slope and intercept are 7.2 and −9.2 in the n formulation, which produces a negative first factor. If the Moon is imposed as rank zero with k=1, using k=1+a*n gives nearest integer slope 4 since a*=243/55, also not the ancient sequence. Hence neither equal spacing nor a standard geometric reference forces the zero-intercept law.

A sufficient *conditional* rule is additivity of the multiplier across ranks, k(n+m)=k(n)+k(m). By induction k(n)=n k(1). The integer code fixes the class width if one selects successive varga endpoints. The older-data least-squares optimum under that additive model independently rounds to 5 (§18.4). But additivity is an extra hypothesis, and planetary ranks are ordinal categories, not demonstrably additive physical lengths. Bhāskara identifies the divisors as effective correction quantities, not uniformly spaced actual orbital radii. No commentator yet located derives equal effective distance increments across the five ranked planets using separate observations.

### 19.4 Single rank coordinate, two different projections

The earlier halving count n, independently stated visibility order (threshold indices 9,11,13,15,17), and consecutive consonant classes all provide rank coordinates. They are bijections of these five ordered bodies, not proof of causal equivalence. With both source rules verified, their exact cross-normalized relation is:

| Body | n | Earlier M_old/Xₙ | SS Yₙ (yojanas) | SS Yₙ/M_SS | Ārya Fₙ (yojanas) | Ārya Fₙ/M_A |
|---|---:|---:|---:|---|---:|---|
| Venus | 1 | 2 | 60 | 8/64 | 63 | 1/5 |
| Jupiter | 2 | 4 | 52.5 | 7/64 | 31.5 | 1/10 |
| Mercury | 3 | 8 | 45 | 6/64 | 21 | 1/15 |
| Saturn | 4 | 16 | 37.5 | 5/64 | 15.75 | 1/20 |
| Mars | 5 | 32 | 30 | 4/64 | 12.6 | 1/25 |

    r_SS = (9−n)/64
    r_A  = 1/(5n)
    64 r_SS + 1/(5 r_A) = 9.

Using yojanas directly:

    64 Yₙ/480 + 315/(5 Fₙ) = 9
    Yₙ = (480/64)(9−63/Fₙ).

All ratios are dimensionless; 480 and 315 are native lunar diameters in their own source scales. This exact identity is a cross-table coordinate transformation, not a common physical yojana conversion. It is derived *after* the numbers are authenticated and is not evidence that one author used the other rule. The common geometry F=D R_m/R is explicitly grounded; the two ordinal numerical maps are distinct. To select them historically would require separate measurements of planet-specific own-orbit diameters and corresponding reference distances, or an independently attested rule of selection, prior to the target table.

A constructive non-identifiability proof: any alternative positive monotonic normalized table Gₙ can satisfy the same projection law for independently unspecified true diameters Dₙ=Gₙ Rₙ/R_m; and for a common assumed disk M, any positive Fₙ gives Eₙ=M R_m/Fₙ. The projection and rank alone therefore cannot force either sequence. This is an information gap, not a reason to assume the sought result.

### 19.5 Remaining commentary investigation

New lookup of the 2011 scholarly analysis by Ramasubramanian, Srinivas and Sriram [R65], appendix F.7, identifies Nīlakaṇṭha's Āryabhaṭīyabhāṣya, Kālakriyā 25 (1931 vol.2 pp.53–54) as the source for interpreting the product of manda and śīghra karṇas in terms of an adjusted concentric radius. This is a secondary discussion of a precise Sanskrit locus; the Sanskrit page itself was not verified in this checkpoint. It supports geometry, not the arithmetic choice of optical multipliers. The same study reports the native Tantrasaṅgraha IV mean lunar radius 34380, lunar diameter 315, solar diameter 4410, and Earth circumference 3300 yojanas (table F.6). The authors describe the separate later planetary-distance prescription as speculative and not a derivation of the nasal code. Avoid conflating effective optical divisors with actual orbital geometry.

| Remaining source | New result / precise locus | Status |
|---|---|---|
| Dhavale 1996 | II.83 p.22 both base text and manuscript supplement; comparison to SS VII.13 | Critical page inspected; original witness folios still pending |
| Nīlakaṇṭha, Āryabhaṭīyabhāṣya | Kālakriyā 25, 1931 pp.53–54, secondary explanation of corrected distance | Precise locus recovered; direct Sanskrit pending |
| Nīlakaṇṭha, Tantrasaṅgraha IV | Independent native lunar and solar diameter/radius data, secondary discussion F.7.2 | Secondary verification; no nasal rationale established |
| Parameśvara SS Vivaraṇa | Shukla 1957, 153 pp.; Open Library identifier OL3709443M; INSA holding C212 [R66] | Bibliographic confirmation only; VII.13–14 primary page pending |
| Mallikārjuna Sūri, Lalla commentary | Relevant grahayuti section retained from §§12,17 | Primary prose still not retrieved; no historical proportionality claim |
| Yallaya, Rāmakṛṣṇa Ārādhya, Bhūdhara, Tamma Yajvā | Prior leads retained | Specific Sanskrit passages still pending |
| Bhāskara I, Sūryadeva, Govindasvāmin | Verified optical correction and order from §§16–18 | Astronomical purpose established; equal increment criterion remains open |

The new manuscript collation materially strengthens identification of the arithmetic rule. It does not solve the historical origin of the logarithmic relation or the choice of the nasal column. Do not mark unfinished commentary research complete.

### 19.6 Reproduction and sources

    from fractions import Fraction as Q
    old = [2**n for n in range(1,6)]
    loss = lambda a,c: sum((v-(a*i+c))**2 for i,v in enumerate(old))
    assert [loss(5,c) for c in range(1,6)] == [135,126,127,138,159]
    assert min((loss(a,c),a,c) for a in range(1,40) for c in range(1,40)) == (93,6,1)
    for n in range(1,6):
        y = Q(15,2)*(9-n)
        f = Q(315,5*n)
        assert 64*y/480 + Q(315,5)/f == 9

- **R64.** D. G. Dhavale (ed.), *The Brahmasiddhānta of Śākalyasaṃhitā*, Pune: Bhandarkar Oriental Research Institute, 1996, Govt Oriental Series Class A no.8, chapter II.83–90, printed p.22, scan leaf 22: https://archive.org/details/BrahmasiddhantaOfShakalyasamhita . Exact scan file named *Brahmasiddhanta Of Sakalyasamhita - Dhavale (1996).pdf*. Correct archive URL independently identified in https://www.oriental-msu.ru/articles/article/25997/ . OCR alone is insufficient for the additional verse; the printed critical note was visually examined. The publisher catalogue is corroborated by https://ci.nii.ac.jp/author/DA03074659?p=2 .
- **R65.** K. Ramasubramanian, M. D. Srinivas, M. S. Sriram, *The traditional Indian planetary model and its revision by Nīlakaṇṭha Somayājī*, appendix F, pp.524–525, eqs. F.30–31, note 42, table F.6: https://iks.iitgn.ac.in/wp-content/uploads/2016/02/The-Traditional-Indian-Planetary-Model-and-its-Revision-by-Nilakantha-Somayaji-K-Ramasubramanian-MD-Srinivas-MS-Sriram-2011.pdf . Secondary scholarly account; not original folio verification.
- **R66.** K. S. Shukla (ed.), *Sūrya-siddhānta with the Vivaraṇa commentary of Parameśvara*, Lucknow, 1957, catalogue https://openlibrary.org/books/OL3709443M/ ; INSA astronomy holdings https://www.insaindia.res.in/pdf/library/Astronomy.pdf . Catalogue only.

**Checkpoint conclusion:** source-root recurrences establish geometric halvings, arithmetic disk increments and reciprocal optical divisors. Their relationship on the discrete rank grid is mathematically derived without postulating logarithms. Historical selection of the specific compression and rank-proportional multiplier remains underdetermined; the new negative control demonstrates that the previous positive fit is not robust to broader candidate families. The critical apparatus provides a real textual advance rather than another numerical fitting claim.

## 20. First Brahmāṇḍa covering and disk folding (v1.8)

### 20.1 Sanskrit witnesses

**Svacchandatantra 10.2–3 and 10.618–620.** The GRETIL Sanskrit text describes the kaṭāha beneath Kālāgnirudra as *koṭiyojanabāhulyaḥ* (a crore of yojanas in thickness/bulk). At 10.618–619 the kaṭāha is below and above the Brahmāṇḍa, *koṭiyojanamānena ghanākāreṇa* (of one-crore yojana measure, solid in form). The earth principle is described as fifty crores above the earth surface and fifty below, all around, giving one hundred crores at 10.620. The next verse calls it golden and round. The one-crore shell measure and the 50+50-crore extent are distinct quantities. The explicit upward/downward wording supports a two-sided extent; it does not by itself establish a spherical circumference or turn the one-crore kaṭāha into a tenfold shell. Kṣemarāja's commentary has not been collated here. [Svacchandatantra, GRETIL](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_svacchandatantra.htm).

**Abhinavagupta, Tantrāloka 8.166.** The parallel begins *pañcāśatkoṭayaś cordhvaṃ bhūpṛṣṭhād adharam tathā* and concludes *evaṃ koṭiśataṃ bhūḥ syāt*. It independently attests the 50 above plus 50 below formulation for earth. The parallel does not prove identity of every cosmographic layer. [Sanskrit verse](https://www.wisdomlib.org/hinduism/book/tantraloka-sanskrit-text/d/doc487746.html).

**Varāha and Śivarahasya.** Viṣṇucitta's gloss on Viṣṇu Purāṇa 2.4.95–96 records another interpretation taking *vistāra* as half-diameter, and quotes the Varāha as *bhūmaṇḍalaṃ tu śatakoṭivistāraṃ sāṇḍakaṭāham*. He refers to the position being explained in the Skanda's Śivarahasya and another Śaiva tantra. This is a quotation in a commentary, not an independently located Varāha chapter and verse. The exact Varāha and Skanda/Śivarahasya loci remain open; the compound designation does not warrant treating two independent witnesses as verified. The Svacchanda parallel above is independently locatable but the identity of the unnamed Śaiva tantra remains unproven. [Sanskrit commentary](https://vishvasa.github.io/purANam_vaiShNavam/viShNu-purANam/shrIdhara-viShNu-chittau/2/04_plaxa-shAlmalAdi-dvIpa-varNanam/).

**Viṣṇu Purāṇa 2.7.22–26.** Śrīdhara distinguishes the earth-shell from the water tenfold relative to the shell. Viṣṇucitta discusses the alternative of counting the unlimited primal principle among the coverings. Compare the commentary's denominator with the whole egg including the shell in Aṇṇaṅgarācārya's Yatīndramatadīpikā §69. These are different comparison measures. Neither *pramāṇa* nor *āvaraṇa* alone specifies a radial thickness. [Commentary](https://vishvasa.github.io/purANam_vaiShNavam/viShNu-purANam/shrIdhara-viShNu-chittau/2/07_bhUr-bhuvar-Adi-loka-varNanam/).

### 20.2 Geometry and the 60x connection

Let R be the inner radius, t the radial thickness, D=2R and C=2πR. For concentric spheres, R_out/R = D_out/D = C_out/C = 1+t/R. A tenfold outer measure gives 10R, whereas a thickness of 10R gives 11R as outer radius and 22R as outer diameter. A thickness of 10D gives 21R and 42R respectively. The number 22 here compares an outer diameter with an inner radius. A radial path of 22R is not implied.

Retain the earlier conditional SS baseline from the propagation research. Put x=324000×57753336/4320000=21657501/5 and C=4320000000x. Then Bhakakṣā=60x and C/(60x)=72000000. With π=√10, R=C/(2√10). Set Y=1577917828/4320000 native yojanas per solar year and v=4404×405000 native yojanas per day, conditional on the half-Nimeṣa interpretation and a 405000-Nimeṣa day. The radial travel time is T=R/(vY)=4541.39335536 years. The target multiplier is M=100000/T=22.0196737378. Thus 22R takes 99910.653818 years, short of the target by 89.346182 years. The target determines M algebraically; no cited Sanskrit verse independently fixes this multiplier or a light path to that endpoint. The 60x circuit relation does not select a Purāṇic shell or equate its yojanas to SS yojanas.

### 20.3 Verification status

The GRETIL Svacchanda and indexed Tantrāloka verses supply direct Sanskrit parallels. The Varāha quotation and Skanda/Śivarahasya attribution were checked in Viṣṇucitta's Sanskrit commentary, not independently in their cited original texts. Original editions, Kṣemarāja's gloss, exact Varāha and Skanda loci, and the intended geometrical measure remain open. No modern speed or fitted π was used to select a textual reading. The 22.0196737378 result is a conditional inverse calculation.

## 21. Why Āryabhaṭa's divisors? Optical rationale and a discriminating test (v1.9)

### 21.1 What the commentary actually explains

Bhāskara I on Gītikā 7 asks why the diameters expressed at the planets' own orbits are not used directly. His answer is that the corresponding own-orbit distances would give negligible corrections for lambana and dṛkkṣepa in this calculation, whereas appreciable corrections are observed. He therefore introduces the stated divisors for the optical calculation. He multiplies the lunar distance divisor by 5, 10, 15, 20 and 25 and uses the lunar diameter as numerator. The result is an effective diameter at lunar distance. The explanation gives a purpose for the scaling. It does not give an observation or an optimization that fixes the five numerical multipliers uniquely.

Primary Sanskrit: [Bhāskara I, Gītikā 7, GRETIL critical-edition e-text](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/8_jyot/aryabhcu.htm), especially the discussion following *atha kim iti svakakṣyāpramāṇasambhavāni eva ca yojanāni na ucyante?* and the numerical examples. Compare the [Shukla 1976 combined edition](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AryabhaTa-AryabhaTIya-comm.htm). The combined edition title does not make every sentence a statement by Someśvara. Attribution here is to Bhāskara I's gloss.

### 21.2 What would independently determine five?

Let M=315 be the lunar diameter in native yojanas and Rm the mean lunar distance. Write k_n=E_n/Rm for the effective distance multiplier. Then F_n=M/k_n. Given an independently observed angular diameter theta at mean configuration, the small-angle reconstruction is k_n approximately M/(Rm theta), with theta in radians. Alternatively, a horizontal parallax p in a spherical Earth model gives E_n=R_E/sin(p) and k_n=R_E/(Rm sin(p)). General parallax or depression observations require the observer's zenith geometry and the appropriate corrections. These inversions require observations independent of the diameter verse.

For a diagnostic only, take Rm=34377 as inferred from Bhāskara's example divisors and R_E=525 from the terrestrial diameter 1050. The values below are predictions from k=5n, not independent measurements. Angles are approximations to the effective spherical geometry.

| Body | n | k | E=Rm k | F=315/k | Effective disk, arcmin | Effective horizontal parallax, arcmin |
|---|---:|---:|---:|---:|---:|---:|
| Venus | 1 | 5 | 171885 | 63 | 6.3001 | 10.5002 |
| Jupiter | 2 | 10 | 343770 | 31.5 | 3.1500 | 5.2501 |
| Mercury | 3 | 15 | 515655 | 21 | 2.1000 | 3.5000 |
| Saturn | 4 | 20 | 687540 | 15.75 | 1.5750 | 2.6250 |
| Mars | 5 | 25 | 859425 | 12.6 | 1.2600 | 2.1000 |

Disk angle = 2 atan(F/(2Rm)); horizontal parallax = asin(525/E). These are effective-model quantities, not modern physical planetary diameters or proof of ancient observations. The small-angle ratio of disk angle to horizontal parallax is M/R_E=0.6 for every row under these assumptions. Thus a securely attested independent correction table could test the choice; the same table reconstructed from Gītikā 7 cannot.

### 21.3 Why rank alone cannot select five

Suppose k_n=a n for the five bodies in the independently attested order. Every positive a gives the same order and the same relative disk ratios. For a=4, 5, 6 the first disk is respectively 78.75, 63, 52.5 yojanas, and the fifth is 15.75, 12.6, 10.5. The fixed ratio F_1/F_5=5 cannot discriminate among them. One independent absolute measurement or an attested calibration rule is needed. Even exact equal spacing of the multipliers is an additional hypothesis. A nonlinear k_n can preserve the order.

The terminal nasal positions in the Sanskrit consonant classes supply the exact integers 5,10,15,20,25. This is an economical encoding, with independent grammatical support. It does not establish why the astronomical multiplier should equal a consonant's index. Nor does the visibility order alone determine the absolute sizes, since visibility also depends on solar separation and brightness. The earlier halving sequence and the alternative loss functions in §§18–19 are useful controls, with no unique historical selection established.

### 21.4 Evidence ledger

* Established in the root and Bhāskara's gloss — the order, fractions, lunar reference and numerical decoding.
* Explained by Bhāskara — the optical use of effective divisors and the motivation for avoiding negligible corrections from own-orbit distances.
* Supported by Gola 4 and its commentaries — the visibility ordering and its association with decreasing disk size, subject to visibility conditions.
* Still open — an independent calibration of the first divisor to 5, the derivation of equal increments, and a direct statement that the numeral-key anchors motivated the physical rule. A direct collation of Someśvara's relevant gloss and any independent observational table remains desirable. No new primary evidence for these claims is asserted here.

The next useful test is to locate independently tabulated conjunction corrections or apparent diameters in a prior source, retaining its stated configuration and units, and calculate k_n before comparing it to 5n. Using the target diameters to reconstruct corrections would be circular.

## 22. Next ledger item — Nīlakaṇṭha's corrected distance and the orbital-radius test (v2.0)

### 22.1 Source and attribution

Āryabhaṭīya Kālakriyāpāda 41 gives the Earth–planet distance as the product of the manda and śīghra karṇas divided by the standard radius. In the published analysis of Ramasubramanian, Srinivas and Sriram, Appendix F.7, equations F.30–31, Nīlakaṇṭha explains the geometrical meaning of this prescription. If the śīghra karṇa is normally evaluated relative to the standard concentric radius, the product expresses the śīghra distance evaluated on the concentric whose radius is the iterated manda karṇa. Converting the dimensionless result into yojanas requires the mean radius of the relevant orbit. This is the authors' interpretation of Nīlakaṇṭha, with a precise reference to the 1931 Āryabhaṭīyabhāṣya, vol. 2, pp. 53–54. The original printed pages have not been independently inspected in this checkpoint.

Sources — [Āryabhaṭīya Sanskrit edition](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AryabhaTa-AryabhaTIya-comm.htm); [Appendix F, pp. 524–525, equations F.30–31](https://iks.iitgn.ac.in/wp-content/uploads/2016/02/The-Traditional-Indian-Planetary-Model-and-its-Revision-by-Nilakantha-Somayaji-K-Ramasubramanian-MD-Srinivas-MS-Sriram-2011.pdf#page=37); [1931 edition catalogue lead](https://archive.org/details/aryabhatiyabhashyaofgargyakeralanilakanthasamabasivasastrik.vol2universityoftravancore110_464_G).

### 22.2 Derive the conversion

Let R be the trijyā in the traditional angular calculation, A the iterated manda karṇa and B the śīghra karṇa computed on radius R. Under the proportional rescaling described above, the corresponding śīghra distance on radius A is B'=B(A/R). Hence the true-distance prescription is B'=AB/R. If K is the mean orbital radius in yojanas, the distance in yojanas is K(AB/R)/R = KAB/R². If A=R, this reduces to KB/R. If B=R, it reduces to KA/R. The two ratios A/R and B/R are dimensionless.

This derivation concerns the corrected distance of a planetary centre. The projection F=D Rm/E in §§18–21 concerns a disk at a specified reference distance. Applying both requires an explicit common configuration and the relevant centre-to-observer distance. The product rule alone supplies no absolute calibration of the disk divisors.

### 22.3 Independent period-ratio check

In the equal-linear-speed orbital construction, K/Rm=N_m/N_p, where N_m is the lunar revolution count and N_p the relevant planetary or śīghrocca count. For an independent check, use the Āryabhaṭīya counts and only afterwards compare with the optical k=5n. For Mercury and Venus the counts used are their śīghroccas, not the common solar mean longitude. The two kinds of distance have different roles in this model.

| Body | N_p per mahāyuga | K/Rm | Optical k | K/(k Rm) |
|---|---:|---:|---:|---:|
| Venus | 7,022,388 | 8.224173 | 5 | 1.644835 |
| Jupiter | 364,224 | 158.565432 | 10 | 15.856543 |
| Mercury | 17,937,020 | 3.219784 | 15 | 0.214652 |
| Saturn | 146,564 | 394.048579 | 20 | 19.702429 |
| Mars | 2,296,824 | 25.144868 | 25 | 1.005795 |

Here N_m=57,753,336. The near agreement for Mars does not extend to the other planets. These are mean radii of the traditional construction, not instantaneous physical Earth–planet distances. In particular, using them as the optical E would yield F=315/(K/Rm), rather than 315/(5n). The comparison rules out a direct identification of the two tables under the stated assumptions.

Appendix F.6 also reports Nīlakaṇṭha's mean lunar radius 34,380 yojanas from 10 times trijyā=3438, and lunar and solar diameters 315 and 4410. Keep this rounded sine-radius convention separate from Bhāskara's example divisor 171885/5=34377 in §21. Their ratio 34380/34377 is about 1.0000873. Using the dimensionless period ratio avoids silently mixing the two radii.

### 22.4 Status and reproduction

The root prescription and published scholarly interpretation are located. The Sanskrit of Nīlakaṇṭha's 1931 commentary pp. 53–54 still needs direct collation. Do not infer that Nīlakaṇṭha derived the optical sequence from the period ratios. The precise choice of five remains deferred.

    from fractions import Fraction as Q
    moon = 57753336
    counts = [7022388, 364224, 17937020, 146564, 2296824]
    for n, count in enumerate(counts, 1):
        k_orbit = Q(moon, count)
        k_optical = 5*n
        print(n, float(k_orbit), float(k_orbit/k_optical))
