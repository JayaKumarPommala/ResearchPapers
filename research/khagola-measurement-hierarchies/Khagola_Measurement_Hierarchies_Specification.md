# Khagola measurement hierarchies

## Status and scope

Design specification for the Khagola numeric core and measurement packages. The supplied Vedic Physical Metrology register and the user-supplied hierarchy summary are the baseline. This is a proposed implementation contract. No compiler changes or performance results are claimed.

Maintain the measurement type and the exact computational hierarchy for each applicable definition. Do not embed research essays, manuscript metadata or modern-unit conversions in the runtime. The names of alternative definitions below identify separate computational meanings. They may be assigned numeric IDs at build time.

Cosmological ages, yugas and kalpas are outside the physical measurement baseline. Calendar units are supported with their calendar context. General arithmetic remains available for arbitrary integers and ratios.

## Contents

1. Measurement model
2. Time hierarchies
3. Length and distance
4. Angle
5. Mass and volume
6. Derived measurements
7. Bit, byte and word storage
8. Exact arithmetic and conversion
9. Language examples
10. Compiler and C backend
11. Tests and acceptance criteria
12. Jīva and bodily comparisons
13. Type-first design

## 1. Measurement model

A quantity has a numeric value, dimension, unit and definition ID. A definition ID distinguishes incompatible interpretations of a shared name. It is required during type checking and can be erased from optimized values when the compiler proves it unnecessary. No textual provenance needs to accompany a runtime value.

A hierarchy is a directed set of exact conversion edges. Each edge states how many smaller units make one larger unit. A factor may be rational. An observational or procedural anchor is a distinct definition kind and has no fixed conversion unless an explicit calibration is supplied.

Use these kinds:

| Kind | Meaning | Conversion behavior |
|---|---|---|
| Exact | Fixed ratio in a selected hierarchy | Automatic, with exact arithmetic |
| Calendar | Depends on a calendar or epoch | Requires calendar context |
| Observational | Breath, blink or speech event | Requires a supplied calibration |
| Instrument | Procedure with adjustable conditions | Requires an explicit clock definition |
| Provisional | Unverified reported ratio | Opt-in package, never implicit |

A name such as Nimeṣa does not identify a duration by itself. For example, Manu and Viṣṇu give different factors to Kāṣṭhā. Same dimension does not imply interchangeable definitions. Conversion between disconnected hierarchies requires an explicit bridge or calibration.

## 2. Time hierarchies

All arrows below point from smaller to larger units. A number above an edge is the number of smaller units per larger unit. Use the full definition ID when selecting a hierarchy.

### 2.1 Manu and Medhātithi

`Nimeṣa --18--> Kāṣṭhā --30--> Kalā --30--> Muhūrta --30--> Ahorātra`

Manusmṛti 1.64 and surrounding verses provide the ladder. Medhātithi discusses eyelid movement as an explanation of Nimeṣa. The event is not a fixed duration of an observed blink. Preserve the alternative syllable explanation as a distinct calibration option if implemented.

Counts per day-night under this ladder are 486,000 Nimeṣas, 27,000 Kāṣṭhās, 900 Kalās and 30 Muhūrtas. A nominal day-night divided into 486,000 gives 1/486,000 of that day per Nimeṣa.

### 2.2 Vāyu Purāṇa

`Nimeṣa --15--> Kāṣṭhā --30--> Kalā --30--> Muhūrta --30--> Ahorātra`

Vāyu 57.6–7 and parallel 50.169 associate Nimeṣa with a light syllable of one mātrā. The syllable is a phonetic reference. The nominal day ladder gives 405,000 Nimeṣas per day-night. Keep the phonetic reference independent of a measured recitation rate. Hayashi notes an editorial correction in the Kalā reading.

### 2.3 Suśruta

`Akṣinimeṣa --15--> Kāṣṭhā --30--> Kalā --201/10--> Muhūrta --30--> Ahorātra`

Sūtrasthāna 1.6.4–9 gives a short-syllable pronunciation reference for Akṣinimeṣa. Dalhaṇa relates practical time determination to the Sun and a gnomon shadow. This ladder contains 603 Kalās and 271,350 Akṣinimeṣas per day-night. The 20⅒ ratio must remain the rational 201/10.

One Muhūrta contains 9,045 Akṣinimeṣas under this chain. The name Akṣinimeṣa does not authorize substitution of a measured eyelid event.

### 2.4 Sūryasiddhānta

`Prāṇa --6--> Vināḍī --60--> Nāḍikā --60--> sidereal day-night`

Sūryasiddhānta 1.10–12 distinguishes mūrta and amūrta time. Its practical chain gives 360 Prāṇas per Nāḍikā and 21,600 Prāṇas per sidereal day-night. Keep the civil, lunar and solar month definitions distinct from the sidereal day.

The conventional Prāṇa is a time coordinate. Its name does not require a measured individual breath. An angular correspondence with a diurnal rotation is valid only under the specified uniform rotation model.

### 2.5 Āryabhaṭīya

`Gurvakṣara --10--> Prāṇa --6--> Vināḍikā --60--> Nāḍikā`

Kālakriyāpāda 1–2 gives 60 Gurvakṣaras = 6 Prāṇas = 1 Vināḍikā. Thus the first factor is 10. This chain gives 3,600 Gurvakṣaras per Nāḍikā and 216,000 per sidereal day of 60 Nāḍikās. Keep its phonetic term distinct from the Sūryasiddhānta practical chain.

### 2.6 Śatapatha Brāhmaṇa

`Prāṇa --15--> Idāni --15--> Etarhi --15--> Kṣipra --15--> Muhūrta --30--> Ahorātra`

Śatapatha 12.3.2 connects the ritual year and bodily correspondences. The hierarchy gives 50,625 Prāṇas per Muhūrta and 1,518,750 per nominal day-night. Ana and Nimeṣa occur in the correspondence. Separate respiratory counts in 12.3.2.7–8 are not this fine subdivision. Give this Prāṇa its own definition ID.

### 2.7 Viṣṇu Purāṇa

`Nimeṣa --15--> Kāṣṭhā --30--> Kalā --30--> Muhūrta --30--> Ahorātra`

Viṣṇu 1.3 gives 13,500 Nimeṣas per Muhūrta and 405,000 per day-night. This shares numerical factors with the Vāyu chain. Separate IDs allow their definitions and operational anchors to remain independent.

### 2.8 Arthaśāstra

`Truṭi --2--> Lava --2--> Nimeṣa --5--> Kāṣṭhā --30--> Kalā --40--> Nālikā --2--> Muhūrta --30--> Ahorātra`

Arthaśāstra 2.20 gives a water-clock procedure for Nālikā. There are 80 Kalās per Muhūrta, 360,000 Nimeṣas per day-night and 1,440,000 Truṭis per day-night. The procedure anchors Nālikā. Smaller units follow by arithmetic. Fifteen Muhūrtas describe each nominal day or night.

### 2.9 Bhāgavata Purāṇa

`Truṭi --100--> Vedha --3--> Lava --3--> Nimeṣa --3--> Kṣaṇa --5--> Kāṣṭhā --15--> Laghu --15--> Nāḍikā --2--> Muhūrta`

Bhāgavata 3.11.4–9 relates Truṭi to a span involving three Trasareṇus and gives a water-vessel procedure for Nāḍikā. The temporal chain yields 3,375 Nimeṣas per Nāḍikā and 6,750 per Muhūrta. Keep material aggregation and elapsed time in separate dimensions.

Verses 8 and 10 also describe six or seven Nāḍikās per Prahara and four Yāmas each for day and night. Do not automatically force these to 60 Nāḍikās per day. An explicitly chosen 30-Muhūrta normalization gives 202,500 Nimeṣas per day. Store that normalization as a separate assumption if requested.

### 2.10 Padma Purāṇa, provisional

Reported chain `Nimeṣa --15--> Kāṣṭhā --30--> Kalā --30--> Kṣaṇa --12--> Muhūrta`.

This is an unauthenticated report in the baseline. Keep disabled by default until the original passage and its context are verified. If enabled, its Kṣaṇa differs from Bhāgavata Kṣaṇa.

### 2.11 Instrument and event anchors

A water clock, blink, breath, syllable and solar shadow are separate anchor kinds. A fixed conversion ladder can be evaluated without simulating the apparatus. To predict a physical duration, require a calibration for the specific apparatus or event protocol. For a clock, record the selected filling or draining procedure, vessel, opening and volume in configuration if the simulation needs them.

No fixed heartbeat unit is established by the baseline. A heartbeat duration can be supplied as input for a simulation without being declared a classical unit.

### 2.12 Calendar time

Use separate calendar types for civil day, sidereal day, lunar tithi, lunar month and solar month. A tithi is a 12-degree increment of lunar elongation in the usual astronomical convention. Its elapsed duration varies. Pakṣa, Māsa, Ṛtu, Ayana and Varṣa require an identified calendar and its aggregation rules. A 30-day ideal month is a selectable arithmetic convention. Intercalation and actual solar ingresses require astronomical calculation.

## 3. Length and distance

### 3.1 Arthaśāstra 2.20

`Paramāṇu --8--> Rathacakravipruṭ --8--> Likṣā --8--> Yūkā --8--> Yava --8--> Aṅgula`

`Aṅgula --96--> Dhanus --1000--> Goruta --4--> Yojana`

The first chain gives 32,768 Paramāṇus per Aṅgula. The second gives 4,000 Dhanus and 384,000 Aṅgulas per Yojana under this specified length convention. The intermediate Hasta or Aratni may be exposed where the selected convention defines it. Other purpose-specific Dhanus measures require separate IDs.

Preserve exact native ratios. Aṅgula is not assigned a universal physical length. The chain describes metrological divisions. A Paramāṇu here does not automatically correspond to a modern atom.

### 3.2 Mānasāra chapter 2

Reported chain `Paramāṇu --8--> Rathadhūli --8--> Vālāgra --8--> Likṣā --8--> Yūkā --8--> Yava`.

Small, intermediate and large Aṅgulas are reported as 6, 7 and 8 Yavas respectively. The large Aṅgula then contains 262,144 Paramāṇus. Keep all three variants and mark the source reading provisional pending contextual collation. Do not equate Vālāgra with an assumed modern hair diameter.

### 3.3 Yojana variants

A Yojana from another work may use a different definition. Expose explicit conversion functions between selected definitions when an independently chosen bridge exists. A solar distance statement requires identification of the path, reference frame and distance convention before it can be used as a physical velocity.

### 3.4 Length and area

Area and volume derived from a length use powers of its scale. If one Aṅgula is (a) base length units, one square Aṅgula is (a^2) base area units. Unit conversion must apply the dimensional exponent. A length multiplied by another length yields area. A square of a Yojana is not a Yojana.

## 4. Angular measurement

Use exact full-circle fractions where the selected astronomical definition supports them.

| Unit | Relation |
|---|---|
| Bhagaṇa | One full revolution |
| Rāśi | 1/12 revolution |
| Aṃśa | 1/360 revolution |
| Kalā or Liptā | 1/60 Aṃśa |
| Vikalā | 1/60 Kalā or Liptā |

Names vary by text. Select the angular definition of Kalā explicitly because the same name also denotes time. A full revolution contains 21,600 arcminutes and 1,296,000 arcseconds.

Represent integer arcseconds in 21 bits for a position in one circle. Permit fractional arcseconds or a finer fixed-point format when needed. Store accumulated turns separately for unwrapped motion. A longitude wraps at one revolution; an angular displacement can retain sign and multiple turns.

For 27 equal nakṣatras, each spans 13 degrees 20 arcminutes. For schemes with 28 or unequal boundaries, use the specified boundary table. Keep index, longitude and duration distinct.

### Time and angle

Under the Sūryasiddhānta sidereal day definition and uniform diurnal rotation, one Prāṇa corresponds to one arcminute of rotation. The correspondence requires the rotation model. It is not a universal equivalence of angle and time. A conversion must supply the angular rate and reference frame.

## 5. Mass and volume

### Mass

Support Māṣa, Ratti, Pala and other named weights through selected definitions. The baseline notes the commercial mass context of Manusmṛti 8.132–135, including Trasareṇu, Likṣā, seed and metal units. A mass named Yava or Likṣā must remain dimensionally distinct from a length of the same name.

The supplied baseline does not authenticate a complete universal mass ladder. Do not invent factors. A package may expose a unit name while leaving conversion unavailable until a complete local definition is supplied.

### Volume

Support Prastha, Āḍhaka and Droṇa as volume definitions where the chosen text supplies their relations. Arthaśāstra 2.20 and Bhāgavata 3.11.9 use vessel quantities in clock procedures. A water quantity is a volume and a clock interval is time. Their connection requires an apparatus model.

The baseline does not establish a universal volume factor or a mass-to-volume conversion. Such a conversion requires a density and relevant conditions.

## 6. Derived measurements

| Operation | Result |
|---|---|
| Length / time | Speed or signed velocity |
| Velocity × time | Displacement |
| Velocity / time | Acceleration |
| Angle / time | Angular velocity |
| Angular velocity / time | Angular acceleration |
| Length × length | Area |
| Area × length | Volume |
| Mass / volume | Density |
| Count / time | Frequency |
| Quantity / same dimension | Dimensionless ratio |

Direction and coordinate frame are additional information for vectors. A speed is nonnegative, while a signed velocity can be negative. Angle can be treated as its own dimension in Khagola’s type system to prevent accidental mixing with scalar ratios.

Example with explicitly selected definitions

    distance = 5 yojana[artha_length]
    duration = 2 nadika[surya_time]
    speed = distance / duration
          = 5/2 yojana/nadika
          = 1/144 yojana/prana

This is an algebraic example using the specified units. It makes no claim about a measured speed. Conversion to another length or time standard requires a bridge.

## 7. Bit, byte and word storage

### Compact value

Use a 64-bit word for common small integral quantities. This proposed format is one option.

| Bits | Field |
|---|---|
| 0–39 | Unsigned magnitude |
| 40–47 | Unit index within a compiled table |
| 48–55 | Measurement type index |
| 56–62 | Definition index |
| 63 | Sign |

The unit, type and definition indices have bounded ranges. Zero has a canonical positive sign. Reserve a designated tag for extended storage. Values exceeding the magnitude or index limits must use a wider form or report overflow. A separate validity bitmap can represent missing values in arrays. Unknown values never silently become zero.

### Extended value

Use a signed numerator and positive denominator in separate words for rational values. Reduce by gcd and canonicalize zero as 0/1. Larger products may require double-width intermediates or arbitrary precision. Define the wire format and byte order before persistence. The in-memory C struct layout is not a portable file format.

### Arrays

For large collections, store homogeneous unit and definition information once per array. Store values in 16-, 32- or 64-bit words according to proven bounds. Store validity bits separately when missing data is possible. A packed field can save memory while increasing extraction cost. Benchmark both layouts.

## 8. Exact arithmetic and conversion

### Conversion algorithm

1. Resolve both units and check dimension compatibility.
2. Find a conversion within the selected definition graph.
3. Reject missing bridges and conflicting paths.
4. Reduce numerator and denominator factors before multiplication.
5. Compute with checked integers or a wide intermediate.
6. Return an exact rational result, or apply the explicitly requested rounding rule.

For a chain of factors (f_1,...,f_k), conversion from a larger unit to a smaller unit multiplies by their product. The reverse conversion divides. Fractions must survive the reverse conversion.

Example

    2 nadika[surya] -> 2 * 60 * 6 = 720 prana[surya]
    1 prana[surya] -> 1/360 nadika[surya]
    1 kalā[suśruta] -> 10/201 muhurta[suśruta]

### Rounding

Support exact, toward zero, floor, ceiling and nearest ties to even. Exact conversion to an integer fails if a remainder remains. Define signed division and remainder consistently. An arithmetic right shift is not a general substitute for signed division with a specified rounding mode.

### Overflow

Check additions, products, shifts and narrowing conversions. A left shift can discard high bits. For C11, use unsigned operations for packed fields and avoid signed overflow. Use compiler intrinsics only with a portable fallback. Reject a zero denominator.

### Scaling

Optimize constants where safe. Five times x can be written as (x << 2) + x for an unsigned word with adequate range. Multiplication by 60 can be expressed as (x << 6) - (x << 2). The compiler may choose ordinary multiplication. Division by 15, 30 or 60 requires exact quotient and remainder or a proven constant-divisor transformation.

The Ārya folding hypothesis uses divisors 5n for n = 1 to 5. It is an optional numerical model. It does not determine the factors in any other hierarchy.

## 9. Language examples

The following syntax is illustrative and requires implementation.

    let t = 2 nadika[surya]
    let p = convert(t, prana[surya])
    assert p == 720 prana[surya]

    let k = convert(1 muhurta[suśruta], kala[suśruta])
    assert k == 201 / 10 kala[suśruta]

    let n = convert(1 kastha[manu], nimesa[manu])
    assert n == 18 nimesa[manu]

    let a = 359 degree[astronomical]
    let b = rotate(a, 2 degree[astronomical])
    assert b == 1 degree[astronomical]

    let v = 5 yojana[artha] / 2 nadika[surya]
    assert v == (5 / 2) yojana[artha] / nadika[surya]

These examples use explicit division and quantity types. Mixed definitions require an explicit bridge.

    1 nimesa[manu] + 1 nimesa[vishnu]

The compiler reports an incompatible definition unless the user supplies a conversion. Adding a length to a time is a dimension error.

## 10. Compiler and C backend

Keep exact numeric types in the shared intermediate representation. The front end resolves unit identifiers, checks dimensions and folds constants. The optimizer cancels factors and selects a bounded representation. The C11 backend emits fixed-width unsigned arithmetic with checked boundaries and a portable wide arithmetic path.

For a value known to fit, conversion of Nāḍikās to Prāṇas can lower to multiplication by 360. For a constant input of two Nāḍikās, the compiler can emit 720 directly. For unknown input, check the maximum before multiplying.

    #include <stdint.h>
    #include <stdbool.h>

    bool nadika_to_prana(uint64_t n, uint64_t *out) {
        if (!out || n > UINT64_MAX / 360) return false;
        *out = n * 360;
        return true;
    }

The generated representation can omit tags for statically known types. Retain tags at dynamic interfaces and in serialized data. Runtime allocation is unnecessary for bounded scalar operations. Wide rational operations may need an explicit workspace.

## 11. Tests and acceptance criteria
12. Jīva and bodily comparisons
13. Type-first design

| Test | Expected result |
|---|---|
| 1 Nāḍikā, Sūryasiddhānta | 360 Prāṇas |
| 1 day-night, Śatapatha | 1,518,750 fine Prāṇas |
| 1 Kāṣṭhā, Manu | 18 Nimeṣas |
| 1 Kāṣṭhā, Viṣṇu | 15 Nimeṣas |
| 1 Muhūrta, Suśruta | 201/10 Kalās |
| 1 day-night, Suśruta | 603 Kalās |
| 1 Muhūrta, Arthaśāstra | 80 Kalās |
| 1 Nāḍikā, Bhāgavata | 3,375 Nimeṣas |
| 1 Yojana, Arthaśāstra length | 4,000 Dhanus |
| 1 full circle | 1,296,000 integer arcseconds |
| 359° + 2° position | 1° |
| 1 Nimeṣa in two incompatible definitions | Explicit bridge required |
| Length + time | Type error |
| Division by zero | Defined error |
| Maximum word × 360 | Overflow detected |
| Exact 1/360 to integer | Inexact conversion error |
| Provisional Padma hierarchy | Explicit opt-in required |

Add round-trip tests for every exact edge and compare packed and unpacked arithmetic against a wide-integer reference. Test negative values, zero, boundary indices, malformed serialized values and missing calibrations. Verify that calendar conversions require the relevant context.

Benchmark isolated latency and batch throughput separately. Compare equivalent checked and unchecked operations, include conversion and unpacking costs, and report allocations. Measure the generated C backend on the same machine and inputs as the Java baseline. No speedup is assumed.

## Implementation boundary

This specification defines the baseline and the proposed compiler behavior. Complete mass and volume ladders, additional Siddhānta variants and disputed readings require further source-specific definitions. They can be added without changing the arithmetic core. Runtime metadata stays compact while the selected hierarchy remains unambiguous.

## 12. Jīva, thumb, hair tip and seed comparisons

The Upaniṣads also use size language in philosophical passages. Khagola can preserve and manipulate the stated comparisons without treating them as physical calibration standards.

| Passage | Reference | Computational representation |
|---|---|---|
| Śvetāśvatara 5.8 | Thumb-sized description, aṅguṣṭhamātra | Qualitative size comparison to a thumb |
| Śvetāśvatara 5.9 | Jīva compared to a hair tip imagined in hundredfold subdivisions | Nested comparison with factor 1/10000 |
| Kaṭha 2.1.12 | Thumb-sized Puruṣa in the interior | Qualitative size comparison |
| Kaṭha 2.3.17 | Thumb-sized inner Self in the heart | Qualitative size comparison |
| Chāndogya 3.14.3 | Self described as smaller than rice, barley, mustard, śyāmāka and its kernel | Qualitative inequalities with named comparators |

### Exact ratio and physical meaning

Śvetāśvatara 5.9 describes a hundredth of a hundredth of the tip of a hair. Its formal ratio is (1/100) × (1/100) = 1/10000. The verse also speaks of infinitude. This is a philosophical description of Jīva, and supplies no measured hair-tip length, diameter, area or volume.

Aṅguṣṭha denotes a thumb. Aṅguṣṭhamātra invokes thumb size or measure in context. It is not automatically the standardized Aṅgula of a length ladder. The text gives no universal thumb length. The hair-tip comparison also does not establish a bridge to the Arthaśāstra or Mānasāra Paramāṇu chains.

The seed sequence in Chāndogya expresses relative smallness. It does not state numerical ratios between the seeds or between the Self and a seed. Do not fabricate these factors.

### Proposed computational behavior

Represent a comparison with a reference kind, an optional exact fraction and a relation. Keep physical calibration optional and explicit. A comparison without a fraction is qualitative. A comparison without a defined geometric dimension cannot be converted into length, area or volume.

    reference = hair_tip
    relation = imagined_fraction
    fraction = 1/10000
    subject = jiva
    physical_calibration = absent

    reference = thumb
    relation = size_comparison
    fraction = unspecified
    subject = purusha

The ratio 1/10000 can be computed with integer numerator and denominator. If a user supplies an explicit measured reference and chooses a geometric interpretation, the engine may calculate a conditional model. It must retain that choice and must not present the output as the physical size of Jīva.

### Tests

- Two successive hundredth factors reduce to 1/10000.
- Thumb comparison does not implicitly convert to Aṅgula.
- A hair-tip comparison without calibration cannot produce a physical length.
- Seed comparisons remain qualitative unless independent values are supplied.
- A philosophical comparison never creates a conversion edge in a physical unit ladder.

Sources for checking the passages

- [Śvetāśvatara 5.8](https://indike.org/pramana/in.veda.upanisad.mukhya.svetasvatara.5.8) and [5.9](https://indike.org/pramana/in.veda.upanisad.mukhya.svetasvatara.5.9)
- [Kaṭha 2.1.12](https://heritage.iitk.ac.in/KTU/2.1.12) and [2.3.17](https://heritage.iitk.ac.in/KTU/2.3.17)
- [Chāndogya 3.14.3](https://heritage.iitk.ac.in/CHU/3.14.3)

## 13. Type-first design

The primary entry point is the measurement purpose. A type selects a family of operations. A hierarchy selects a particular set of unit definitions within that family. A unit name alone never selects a ratio.

| Type | Subtypes or contexts | Values and operations |
|---|---|---|
| Time | Fine duration, astronomical duration, instrument interval | Add, subtract, scale, convert within a hierarchy |
| Calendar | Tithi, pakṣa, māsa, ṛtu, ayana, varṣa | Advance a calendar, locate boundaries, compute elapsed duration with context |
| Length | Fine linear measure, body-based measure, architectural measure, route distance | Convert along selected linear edges, add lengths |
| Angle | Circle position, angular displacement, angular subdivision | Rotate, wrap positions, retain signed displacements |
| Mass | Material or commercial weight | Convert selected weight definitions, add and scale |
| Volume | Capacity, vessel measure | Convert selected capacity definitions, calculate volume |
| Area | Land or geometric area | Multiply length scales, retain squared units |
| Derived | Speed, angular rate, acceleration, density | Combine dimensions and selected scales |
| Comparison | Thumb, hair tip, seed, Jīva | Preserve qualitative relations or explicit fractions |
| Event | Breath, blink, syllable | Count events or use an explicitly calibrated duration |

Instrument procedures relate quantities without equating their dimensions. A vessel volume can help determine a clock interval under a chosen procedure. An observed breath count is not automatically the conventional astronomical Prāṇa.

### 13.1 Definition graph

Each compiled hierarchy has a measurement type, a local hierarchy ID and unit IDs. Edges contain reduced positive rational factors. For an edge from small to large with factor f, one large unit equals f small units. Multiple branches are allowed only when their products agree. Keep the source names as selectable labels in the compiler; numeric IDs are sufficient in generated code.

    type: time
    hierarchy: manu
    edge: nimesa -> kastha
    factor: 18/1

    type: time
    hierarchy: vishnu
    edge: nimesa -> kastha
    factor: 15/1

The two Kāṣṭhās cannot be compared as physical durations until a bridge establishes their common time basis. If both are normalized to the same nominal day-night, their Nimeṣas have the ratio 5/6, since the respective day counts are 405,000 and 486,000. This is a conditional bridge, not an implicit global conversion.

### 13.2 Selection and conversion

1. Parse the measurement type and hierarchy name.
2. Resolve the unit within that hierarchy.
3. Check that source and target belong to a connected exact graph.
4. Multiply or divide by the reduced factor product using checked arithmetic.
5. Preserve the rational result. Round only when requested.
6. Require an explicit bridge for separate definitions, including two definitions with the same name.

A bridge specifies the two endpoints and their rational relationship or an external calibration procedure. A bridge based on a common day must identify the day basis. Reject inconsistent cycles at compile time. A provisional hierarchy is available only by explicit selection.

### 13.3 Worked time example

    convert(1 kastha[manu], nimesa[manu]) = 18 nimesa[manu]
    convert(1 kastha[vishnu], nimesa[vishnu]) = 15 nimesa[vishnu]
    convert(1 kastha[manu], nimesa[vishnu]) = error: bridge required

    convert(2 nadika[surya], prana[surya]) = 720 prana[surya]

The last conversion follows 2 × 60 × 6. It requires no measured respiration rate. A calendar tithi is an elongation interval of 12 degrees under the usual convention. Computing its elapsed duration requires an ephemeris or a specified motion model.

### 13.4 Worked length example

| Selected definition | Exact relationship |
|---|---|
| Arthaśāstra | 1 Aṅgula = 32,768 Paramāṇus |
| Arthaśāstra | 1 Yojana = 4,000 Dhanus = 384,000 Aṅgulas |
| Mānasāra, reported variants | 1 Aṅgula = 6, 7 or 8 Yavas, depending on selection |
| Mānasāra, large reported Aṅgula | 1 Aṅgula = 262,144 Paramāṇus |

The Mānasāra variants remain provisional pending collation. The larger Aṅgula gives 8⁶ Paramāṇus when the five preceding transitions are all ×8. The Arthaśāstra chain has five ×8 transitions. A common label does not create a bridge.

Additional length definitions from Bṛhat Saṃhitā, Brahmāṇḍa, Vāyu and Mayamata should be entered independently after checking each passage and its variant readings. Their names must not be aliases for Arthaśāstra or Mānasāra by default.

### 13.5 Jīva and thumb comparisons

| Reference | Representation | Allowed computation |
|---|---|---|
| Thumb-sized Puruṣa | Subject, thumb comparator, size relation | Preserve the comparison; no numeric length follows |
| Jīva and hair tip, Śvetāśvatara 5.9 | Subject, hair-tip comparator, imagined fraction 1/10,000 | Multiply the two stated hundredth factors |
| Chāndogya seed comparisons | Subject, ordered named comparators | Preserve the stated inequalities without invented factors |

The philosophical comparison has no automatic physical dimension. If a chosen length hierarchy independently identifies a hair-tip measure and its relationship to Aṅgula, a conditional calculation can be made. For example, assuming four ×8 steps from that hair-tip measure to Aṅgula gives J = Aṅgula / 40,960,000. This combines an explicit modeling assumption with the comparison. It is not a textual measurement of Jīva.

### 13.6 Angular positions and elapsed time

Store a wrapped position separately from an unwrapped displacement. A full circle contains 360 Aṃśas, 21,600 angular minutes and 1,296,000 angular seconds under the selected sexagesimal scheme. The symbols ′ and ″ denote angular subdivisions in this context.

    rotate(359 degree, 2 degree) = 1 degree
    displacement(359 degree, 2 degree) = 361 degree

The second expression means adding a displacement to an unwrapped coordinate. For a uniform full-circle rotation in period T, angle = 360° × t/T. Under a nominal 24-hour rotation, 1′ corresponds to 4 time seconds and 1″ to 1/15 time second. Under the Sūryasiddhānta sidereal chain, one Prāṇa corresponds to one angular minute of uniform diurnal rotation. These are explicit model relationships.

### 13.7 Runtime representation

| Form | Layout | Use |
|---|---|---|
| Small scalar | 64-bit word with 40 magnitude bits, 8 unit bits, 8 type bits, 7 definition bits and 1 sign bit | Dynamic values within assigned bounds |
| Static scalar | Signed or unsigned 32- or 64-bit integer | Compiler proves type, hierarchy and range |
| Rational | Signed numerator and positive denominator in separate words | Exact fractional results |
| Array | One type and hierarchy header, packed values, optional validity bitmap | Repeated calculations |
| Wide scalar | Explicit multiword numerator and denominator | Values beyond checked word bounds |

Reserve a tag for extended values and reject out-of-range IDs. The proposed small layout supports only 128 definition indices and 256 unit indices per relevant table. If a compiled program exceeds these bounds, choose a wider representation or static encoding. Define serialization separately with a version, byte order and hierarchy table identity. Never serialize a process-local ID without its table mapping.

### 13.8 Compiler lowering

    let x = 2 nadika[surya]
    let y = convert(x, prana[surya])

The compiler resolves the time type and hierarchy, folds the factor 360 and can emit the constant 720. For a variable input, emit a checked multiplication. A batch with known bounds can use a single range check followed by word arithmetic. If the bound cannot be proved, use checked operations or the wide path.

    bool convert_nadika_to_prana(uint64_t x, uint64_t *out) {
        if (!out || x > UINT64_MAX / 360) return false;
        *out = x * 360;
        return true;
    }

This C example assumes the standard integer and boolean headers. No allocation is needed for this bounded operation. Measure checked and proven-bounded variants separately.

### 13.9 Acceptance tests

| Input | Expected |
|---|---|
| Manu Kāṣṭhā to Nimeṣa | 18 |
| Viṣṇu Kāṣṭhā to Nimeṣa | 15 |
| Suśruta Muhūrta to Kalā | 201/10 |
| Sūryasiddhānta 2 Nāḍikās to Prāṇa | 720 |
| Arthaśāstra Yojana to Aṅgula | 384,000 |
| Time plus length | Type error |
| Thumb comparison to Aṅgula | Explicit calibration required |
| Angular second to time second | Rotation model required |
| Unauthenticated Padma definition | Explicit opt-in required |
| Overflow or zero denominator | Defined error |

### 13.10 Implementation sequence

1. Implement exact integer and rational arithmetic with checked operations.
2. Compile the time and length graphs already listed in this specification.
3. Add angle positions, displacements and explicit rotation models.
4. Add calendar and instrument interfaces with required context.
5. Add qualitative comparisons and derived dimensions.
6. Generate C11 and compare outputs against a wide-integer reference.
7. Extend mass, capacity and additional textual hierarchies after their local ratios are established.

The design is a specification. No compiler, runtime or performance benchmark is implemented by this document.