# Yudhiṣṭhira: independent Jaina natal witness audit

**Scope:** test whether the Tuesday reading of Devaprabhasūri's Pāṇḍavacarita 2.26 is an independently corroborated calendar anchor. Compare original Sanskrit birth passages; no commentary or translation is used as a computational input. Text composition dates below are bibliographical context, not assumed birth years. The search consulted readily available printed Sanskrit editions and their searchable transcriptions, not every manuscript or non-Sanskrit retelling.

## Earlier witnesses

| Witness | Original reference | Reading | Constraint |
| --- | --- | --- | --- |
| Jinasena, Harivaṃśapurāṇa (783 CE) | [45.37–38](https://jainqq.org/explore/001271/578), [64.137–138](https://jainqq.org/pagetext/Harivanshpuran/001271/834) | Genealogies of Kuntī's and Mādrī's sons. The former lists Y–Arjuna–Bhīma, the latter Y–Bhīma–Arjuna; neither list by itself specifies elapsed chronological gaps. | No Tuesday, natal month, tithi or mansion stated. |
| Guṇabhadra, Uttarapurāṇa | [70.115–116](https://jainqq.org/booktext/Uttara_Purana/002728), printed p. 346 | Uses chronological succession particles for sons; expressly calls Nakula the elder of the twins in Sanskrit (the Hindi rendering on the page reverses this). | Ordinal only; twins excluded from this branch search. No natal calendar. |
| Hemacandra, Triṣaṣṭiśalākāpuruṣacaritra (12th century) | [8.6.271–274](https://jainqq.org/explore/009658/280) | Names Kuntī's three sons, Mādrī's two, and respect in order of seniority. | No natal weekday or other new astronomical marker. |

## Later witnesses and grammatical audit

- [Devaprabhasūri Pāṇḍavacarita 2.26–27](https://jainqq.org/explore/023200/66): **vāre maṅgalanāmani** is an explicit weekday specification. The Moon joined with Jyeṣṭhā and Vṛścika support the natal Moon, but the syntax does not expressly assign Vṛścika to the ascendant. Plural exalted grahas are not individually identified. This is the first explicit Tuesday attestation found in this consulted set, not proof of its invention or historical observation.
- [Pāṇḍavacarita 2.188–189](https://jainqq.org/booktext/Pandav_Charitra_Mahakavyam/023200) (printed p. 63 / digital p. 78): Śrāvaṇa dark eighth, night and an extraordinary (unnamed) lagna at Kṛṣṇa's birth. Neither Rohiṇī nor exact midnight occurs in this clause. The printed apparatus reports alternate month readings; those and its explanatory note are not inputs. The Aṣṭamī gate is common to B2/B3, while the named month depends on month convention. No differential Y gate.
- [Pāṇḍavacarita 3.40–41](https://jainqq.org/explore/023200/105): Bhīma follows Duryodhana by three yāmas. No separately timed Duryodhana birth; the yāma convention is not specified. Do not treat this as an exact modern nine-hour clock or a Y birth age.
- [Pāṇḍavacarita 3.105–107](https://jainqq.org/explore/023200/110): Arjuna's birth muhūrta is auspicious but unnamed. The adjacent Rāhu reference is generic, not an observed natal eclipse; jyeṣṭha refers to an elder, not a lunar station.
- [Amaracandra Bālabhārata, fourth sarga (portal section 7.177–179, 185)](https://indike.org/pramana/in.lit.kavya.mahakavya.bharata.balabharata-2.7): narrative places births in the Śataśṛṅga setting, announces Yudhiṣṭhira and retains the same-day Bhīma–Duryodhana context. No independent natal tithi or weekday in these readings.
- [Śubhacandra Pāṇḍavapurāṇa 8.130–133](https://jainqq.org/explore/002721/214), [8.142,147](https://jainqq.org/explore/002721/215): gestation, birth celebration and childhood rites. The sunrise-like image is marked by yathā; the mother as night illuminated by the child-Moon and father as day illumined by child-Sun are similes, not a natal horizon or tithi. The scanned OCR in 8.130 is uncertain; no calendar month or numeric gestational count is promoted. Śubhacandra's work is from 1552 CE, not an earlier witness to Devaprabhasūri. For the dates of Jinasena and Śubhacandra, see [Winant 2025](https://doi.org/10.3390/rel16030314); this article is bibliographic support only.

The online transcriptions have OCR noise; the precise register uses selected normalized fragments, not a new diplomatic edition.

## Effect on the existing native engine

Read the preserved [royal-rite weekday results](../engine/derived/yudhisthira_royal_rite_weekday_audit/results.json) without changing or rerunning the kernels. No independent new discriminating natal constraint was authenticated in this round.

| Branch | Geographic cells | Y weekday | Jyeṣṭhā Moon | Vṛścika Moon | Tuesday passes |
| --- | ---: | --- | ---: | ---: | ---: |
| B2 | 96 | Monday | 96 | 96 | 0 |
| B3 | 96 | Sunday | 96 | 96 | 0 |

Both have Mars, Jupiter and Saturn in exaltation signs, per existing result (sign-level, not exaltation degrees). Both fail Tuesday if imposed. In the prior representative scan of eleven phase families, no Tuesday case survived the existing exact-A and later gates even with the late star gate removed. That is a scoped replay, not a proof that a global solution is impossible. Earlier sources' silence neither corroborates nor contradicts Tuesday. No new hard gate, no new year, no adjustment to constants, no asserted unique trajectory.

**Disposition:** preserve both branches and keep the late Tuesday clause as a separate sensitivity test. A genuinely independent natal month, pakṣa, tithi, weekday with independent corroboration, or quantitative natal age tied to a dated later event is needed to resolve the 27-day difference. Repeating events anchored identically in both branches adds no discrimination.
