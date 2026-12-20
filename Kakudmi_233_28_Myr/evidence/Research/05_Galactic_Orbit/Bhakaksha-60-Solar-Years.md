# Bhakakṣā and the sixty solar years

**How the Indian astronomical texts connect mean planetary motion, stellar circumference and the measure of the sky**

Research note · 17 December 2026 · Planetory Software

> **The central result.** Āryabhaṭa and Brahmagupta say that in sixty solar years each planet travels a distance equal to the stellar circumference. The *Sūrya Siddhānta* (SS) sets that circumference at sixty solar circuits. These statements agree under the shared assumption of equal linear travel. The assumption alone leaves the number 60 undetermined.

Raṅganātha offers a specific explanation. He gives the fixed stars a nominal motion of **1 arcminute** for a proportional calculation and simplifies the Sun’s motion to **60 arcminutes**. Their inverse speed ratio yields exactly 60. The precise solar rate in the same astronomical system is **59.136159 arcminutes per civil day**. That difference lets us distinguish a commentator’s explanation of a rule from an independent determination of a distance.

> **What changes when the hub moves?** The Purāṇic wheel turns about Dhruva. The actual pole star depends on epoch. For Polaris, holding today’s Galactic angular speed constant gives 230.81 million years per turn. Letting the radius vary gives 204.38 million years for the next turn in one illustrative model. The proposed 233.28 million years remains conditional on assigning a half-turn to Kakudmī’s 27 mahāyugas.

**Reading guide.** Start with [the derivation of 60](#sixty) for the main finding. For the evidence behind it, see [the Sanskrit passages](#texts) and [the comparison of the three traditions](#traditions). For the newer results, jump to [Earth’s age](#age), [Dhruva and the 28 positions](#dhruva), [Galactic orbit tests](#orbits) or [the findings](#findings). All four [Python calculations](#code) use the standard library.

**How do the two proposed periods differ?** An exact 19 turns per kalpa gives **227.368421 million years**. Assigning a half-turn to Kakudmī’s 27 mahāyugas gives **233.28 million years**, or **18.518519 turns per kalpa**. The tests below keep those assumptions separate.

| Reader’s question | Where to find the evidence |
|---|---|
| What do *bha*, *ākāśa*, *kakṣā*, *Chāyāpatha* and *Tripathagā* mean? | [Text and variant readings](#terms) · [Solar motion across the band](#crossing) |
| Why does one scaled second represent 100,000 years? | [Clock derivation](#clock) · [Light-travel comparison and 68,310 ly radius](#lakh) |
| Does 19 follow from the proposed Galactic period? | [Exact ratio test](#ratio19) · [Five trial periods](#choices) · [Year definitions](#years) |
| Do the half-turn and full-turn occur from the same starting point? | [Shared-start orbit test](#shared) · [Reproduction](#phasecode) |

## Contents

1. [Quantities, units and frames of reference](#units)
2. [What the texts and commentators actually say](#texts)
3. [Why assume equal linear travel?](#speed)
4. [Deriving the solar and planetary circuits](#circuits)
5. [Why exactly sixty? Raṅganātha’s construction](#sixty)
6. [Āryabhaṭa, Sūrya Siddhānta and Brahmagupta compared](#traditions)
7. [Vedic calendars and the Jupiter–Saturn tests](#calendar)
8. [Could an observer have measured the multiplier?](#parallax)
9. [From sixty to 72 million and 4.32 billion](#kalpa)
10. [Testing the Milky Way interpretation](#galaxy)
11. [Dhruva, Śiśumāra and the meaning of a moving hub](#dhruva)
12. [How fast do the Sun and the two pole-star candidates move?](#orbits)
13. [Findings and remaining historical questions](#findings)
14. [Reproducible Python calculations](#code)
15. [Sources and textual notes](#sources)

<a id="units"></a>

## 1. Quantities, units and frames of reference

In these compounds *bha* refers to the stars or asterisms and *ākāśa* to sky or space. Read *bhakakṣā* as the stellar circuit, *ākāśakakṣā* as the sky circuit and *ākāśagaṅgā* as the heavenly Gaṅgā associated with the visible Milky Way. The shared word for sky does not identify a numerical circumference with a band of light. [S2](#s2) · [D4](#d4)

A *kakṣā* can refer to an orbital path or to its measured circumference. In the calculations below it means **the length of one circuit**. In particular, a quoted circumference must be divided by a circumference-to-diameter ratio before it can be compared with a physical diameter.

| Symbol | Meaning | Unit |
|---|---|---|
| $C_i$ | Circumference assigned to body $i$ in the mean-motion model | yojanas |
| $C_M,\ C_S$ | Lunar and solar circumferences | yojanas |
| $C_\star$ | Bhakakṣā, the circuit assigned to the asterisms | yojanas |
| $K$ | Common distance covered during the period selected for a calculation | yojanas |
| $C_{\rm sky}$ | Outer circuit, with the time basis specified by each tradition | yojanas |
| $Y,\ D$ | Solar years and civil days in the selected period | years, days |
| $N_i$ | Number of revolutions of body $i$ in that period | turns |
| $T_i$ | Mean time for one revolution | civil days |
| $v$ | Common mean linear travel per civil day | yojanas/day |
| $m_i$ | Mean angular progress along the zodiac | arcminutes/day |

One *bhagaṇa* is a full revolution. One *kalā* in the angular calculation is one arcminute, written $1'$. One *vikalā* is one arcsecond, written $1''$. Thus

$$
1\text{ turn}=12\times30^\circ=360^\circ=21{,}600'=1{,}296{,}000''.
$$

Three motions have to be kept distinct.

- **Daily rotation** carries the visible sky around the poles in the classical description.
- **Mean zodiacal motion** describes how the planets progress relative to the stellar background. This is the motion used in the equal-travel calculation.
- **The nominal stellar rate** is a device used in the commentary on 12.80. Giving it a role in an equation supplies no evidence for a measured drift of the stars.

The texts also employ corrections for nonuniform planetary motion. The present reconstruction concerns mean circuits. It does not assert equal instantaneous speeds along the corrected paths. Each tradition keeps its own yojana scale. [S1](#s1) · [S2](#s2) · [A1](#a1) · [H1](#h1)

<a id="terms"></a>

### 1.1 How the Sanskrit terms change with context

The quickest way to identify a quantity is to look at what the author does with it. A path can be described by its location. Multiplying a circuit by a count of turns yields a length. A passage about something seen at night can describe its appearance without giving either length or period.

| Form | Reading in this study | How to check it |
|---|---|---|
| भ · *bha* | Star, asterism or lunar mansion in this context | The [lexical entry](https://kosha.sanskrit.today/word/sa/bha) includes *bhakakṣā* as the path of the asterisms. Compare *bhānām*, “of the stars”, in SS 12.89. The long vowel in this inflected form does not make the compound a reference to the Sun. |
| आकाश · *ākāśa* | Sky or space. Other contexts include the element ether. | [Lexical senses](https://kosha.sanskrit.today/word/sa/आकाश) include a horizon or girdle sense for the compound. SS 12.81 supplies its own numerical definition. |
| कक्षा · *kakṣā* | Circuit, path or orbit. In a distance table, the length around that circuit. | [Dictionary entry](https://kosha.sanskrit.today/word/sa/कक्षा) and the terrestrial diameter conversion in SS 12.84. A radius, diameter and circumference have the same dimensions but different values. |
| भकक्षा · *bhakakṣā* | Stellar circuit | SS 12.80 takes 60 solar circuits. Āryabhaṭa’s *bhapariṇāha* also describes the measure around the stars. |
| आकाशकक्षा · *ākāśakakṣā* | Sky circuit | SS 12.81 multiplies the lunar circuit by the Moon’s turns in a kalpa. SS 12.82 divides it by revolution counts. Compare Bhāskara II’s *khakakṣā* in [section 2.4](#texts). |
| ब्रह्माण्ड · *brahmāṇḍa* | Brahmā’s egg, the enclosed cosmos | The [lexicon](https://kosha.sanskrit.today/word/sa/ब्रह्माण्ड) and SS 12.90, where *sampuṭa* concerns the enclosure. The text associates the outer circuit with the Sun’s reach inside it. |
| आकाशगङ्गा · *ākāśagaṅgā* | Heavenly Gaṅgā, associated in sky descriptions with the visible Milky Way | The final member is *Gaṅgā*, a river name. In the Bhāgavata figure it lies along the belly. |
| छायापथ · *chāyāpatha* | A path or band across the starry sky | Although *chāyā* can mean shadow, Vāyu 47.28 explicitly describes a luminous appearance at night. |
| त्रिपथगा · *tripathagā* | “She who goes by three paths”, a name of Gaṅgā | The name is explicitly applied to the shining path in Vāyu. It supplies no count of Galactic arms or stellar orbits. |

### 1.2 What does the observer actually see?

> दिविच्छायापथो यस्तु अनुनक्षत्रमण्डलम् ।
> दृश्यते भास्वरो रात्रौ देवी त्रिपथगा तु सा ॥

Working translation of [Vāyu Purāṇa 47.28](https://sa.wikisource.org/wiki/वायुपुराणम्/पूर्वार्धम्/अध्यायः_४७) — “The Chāyāpatha in heaven, seen shining at night along the region of the asterisms, is the goddess Tripathagā.” The surrounding verses concern Gaṅgā’s descent. *Anunakṣatramaṇḍalam* places the feature relative to the stars without fixing its angle to the ecliptic.

| Passage or commentary | Reading and consequence |
|---|---|
| [Matsya 121.27–31](https://sa.wikisource.org/wiki/मत्स्यपुराणम्/अध्यायः_१२१) | The parallel wording spans verses 29–30 in this edition. The descent narrative continues immediately afterward. The parallel does not supply a second timed observation. |
| Brahmāṇḍa, Anuṣaṅgapāda 18.29 | [One transcription](https://sanskritdocuments.org/doc_z_misc_general/jambUdvIpavarNanam.html) has *bhāsvaro*, shining. [Another edition, PDF p. 119](https://vedicreserve.miu.edu/puranas/brahmanda_purana.pdf#page=119), prints *bhāskaro*, which can designate the Sun. Vāyu supports the former sense. Both readings are retained. Neither gives a solar arc and elapsed time. A manuscript collation would be needed to settle priority. |
| [Raghuvaṃśa 13.2](https://sa.wikisource.org/wiki/रघुवंशम्/त्रयोदशः_सर्गः) and [Mallinātha’s Sañjīvinī, p. 271](https://sa.wikisource.org/wiki/पृष्ठम्:रघुवंशम्_(सञ्जीविनीव्याख्यासमेतम्).djvu/२७१) | Kālidāsa compares a bridge dividing foaming water with a band dividing a clear autumn sky. Mallinātha describes a transverse region amid the stars. The simile helps identify a visible band. It gives no inclination or width. |
| [Bhāgavata 5.23.5](https://vedabase.io/en/library/sb/5/23/5/) and [5.23.7](https://vedabase.io/en/library/sb/5/23/7/) | The belly carries Ākāśagaṅgā and the chest carries the Sun. The translation’s Milky Way identification explains the Sanskrit name. The verse supplies no common orbital centre. See the [full map](#bodymap). |
| [Viṣṇu Purāṇa 2.9.12–17](https://sa.wikisource.org/wiki/विष्णुपुराणम्/द्वितीयांशः/अध्यायः_९) | *Ākāśagaṅgāsalila* is the water of the celestial Gaṅgā. The subject is the Sun’s rays and rain. The odd and even asterism references classify rainfall. |
| [Ṛgveda 1.24.8 with Sāyaṇa](https://rigveda.sanatana.in/describe/rikMandala/1.24.8) | Varuṇa makes a broad route for the Sun. Sāyaṇa discusses northern and southern courses and rising and setting. Identifying the route with Chāyāpatha would add a premise. |
| [SS 12.16–22, 29–32, 73 and 80–90](#s2) | The annual wheel and the phrase *svayaṃ paryeti* in 12.21 describe circulation after placing Brahmā in the egg’s middle. Verse 73 ties the stellar wheel to the two poles. The later verses give lengths. The passage does not name Ākāśagaṅgā as the centre of that circulation. |

**Three readings of the evidence.** The computational reading can be tested by recovering the tabulated numbers. The cosmological reading describes a hierarchy of supports and an enclosure. A literal physical identification with the Galaxy additionally requires a common distance scale, a centre, an orientation and a rate. [Section 10](#galaxy) tests the scale and [section 12](#orbits) tests the motions.

<a id="texts"></a>

## 2. What the texts and commentators actually say

The short Sanskrit selections below use normalized spacing. The English explanations are working readings. The linked digital editions have occasional transcription errors, especially in numerals. The arithmetic below makes the choices explicit.

### 2.1 Sūrya Siddhānta 1.25–26 and 12.75–83

The operative phrase in 1.25 is **लम्बन्ते तुल्यमेव स्वमार्गगाः**, describing an equal lag as the planets proceed along their own paths. Verse 1.26 uses **परिणाहवशाद्भिन्ना**, explaining the difference in their angular progress through the sizes of the circuits. [S1](#s1)

Verses 12.75–77 compare the short time the Moon takes to cover a small orbit with Saturn’s long passage around a much larger orbit. The numerical prescription appears in 12.80.

> भवेद्भकक्षा तीक्ष्णांशोर्भ्रमणं षष्टिताडितम् ।

The stellar circuit is obtained by multiplying the Sun’s circuit by sixty. The expression *ṣaṣṭitāḍitam* supplies the multiplier directly. Verses 12.81–83 then construct the sky circuit, the planetary circuits and the daily travel. The order matters. The text states the stellar multiplier before presenting the general division rule. [S2](#s2)

### 2.2 Āryabhaṭa and Bhāskara I

The *Gītikāpāda* encodes the solar circuit as one sixtieth of the stellar circle. The *Kālakriyāpāda* 3.12 expresses the same relation through elapsed time.

> षष्ट्या सूर्याब्दानां प्रपूरयन्ति ग्रहाः भपरिणाहम् ।
> दिव्येन नभःपरिधिं समं भ्रमन्तः स्वकक्ष्यासु ॥

In sixty solar years the planets, each travelling on its own circuit, cover a length equal to the circumference of the asterisms. The second half gives a larger travel measure. Bhāskara I reads *divyena* here in relation to a yuga. Clark and the Indian source book follow this interpretation. [A1](#a1) · [A2](#a2)

Bhāskara I makes the comparison concrete by pairing the Moon with Saturn. Each covers the same number of yojanas over the same interval. His numerical result for sixty years is **173,260,008 yojanas**. When addressing where the stellar measure comes from, he refers back to Āryabhaṭa’s earlier rule. This is evidence of how the calculation was taught. The passage supplies no separately measured stellar distance. [A2](#a2)

### 2.3 Brahmagupta and the commentary on chapter 21

The *Brāhmasphuṭasiddhānta*, Golādhyāya 21.11–14, connects four propositions. [B1](#b1)

1. Multiply the lunar circuit by the lunar revolution count in a kalpa.
2. Divide the resulting sky circuit by the revolution count of a planet to obtain its own orbit.
3. Take the Sun’s circuit as one sixtieth of the stellar circuit.
4. In sixty solar years the common travel equals the stellar circumference. In a kalpa it equals the sky circumference.

The explanatory material printed with these verses also uses *āgamaprāmāṇya*, authority of received teaching, for the stellar proportion. That wording belongs to the explanation in the edition. It should not be attributed directly to Brahmagupta’s verse. [B2](#b2)

### 2.4 Nīlakaṇṭha and Bhāskara II

Nīlakaṇṭha distinguishes a fixed linear measure from a fractional division of a circle. A yojana remains a unit of length. An arcminute always represents $1/21{,}600$ of a turn, so its length grows with the size of the circle. His later treatment of planetary distances also requires care about which circle supplies the relevant radius, particularly for Mercury and Venus. [A3](#a3) · [H1](#h1)

Bhāskara II explicitly leaves open whether the physical Brahmāṇḍa has the size assigned by the numerical calculation. In *Bhuvanakośa* 69 he retains a useful interpretation of *khakakṣā* as the distance a planet covers during a kalpa. This distinction is already present within the historical tradition. [B3](#b3)

<a id="speed"></a>

## 3. Why assume equal linear travel?

### 3.1 The physical account in the commentary

Raṅganātha’s explanation of SS 1.25–26 describes a stellar sphere driven westward by *pravaha vāyu*. The planets participate in the daily motion and lag behind the stars. He relates the lag to the planets’ heaviness and the action of the driving winds, with both varying according to the orbit. The equal amount of lag is part of this account. It gives the planets their apparent eastward progression against the stars. [R1](#r1)

This answers how the commentator pictured the mechanism. He supplies no measurements of force or planetary mass that would determine a universal speed. The geometry explains what follows **if** equal travel is assumed.

### 3.2 The potter’s wheel construction

Imagine a rotating wheel with several concentric tracks. Every ant walks one unit along its track relative to the wheel during the same interval. For radius $R$ and walked distance $s$,

$$
\Delta\theta_{\rm rad}=\frac{s}{R},
\qquad
\Delta\theta_{\rm deg}=\frac{180s}{\pi R}.
$$

| Radius | Walked length | Angle gained relative to the wheel |
|---:|---:|---:|
| 1 | 1 | 57.295780° |
| 2 | 1 | 28.647890° |
| 5 | 1 | 11.459156° |
| 10 | 1 | 5.729578° |
| 60 | 1 | 0.954930° |

If westward motion is positive and the ant walks against it, an observer outside the wheel sees angular speed $\Omega-v/R$. Subtracting the wheel’s common motion leaves the ant’s relative angular speed with magnitude $v/R$.

The potter’s wheel illustrates two motions simultaneously. Giving every ant the same walking speed is an extra assumption in this demonstration. The historical wheel analogy alone does not require it. [P1](#p1)

### 3.3 The mathematical advantage and its limit

A full turn contains 21,600 arcminutes. An arcminute on orbit $i$ spans $C_i/21{,}600$ yojanas. Therefore,

$$
v=\frac{C_i m_i}{21{,}600},
\qquad C_i=\frac{21{,}600v}{m_i},
\qquad \frac{C_i}{C_j}=\frac{m_j}{m_i}.
$$

This rule converts observed angular rates into relative orbit sizes once one common speed is assumed. A single calibrated orbit then fixes all the others.

There is an important limitation. Angular observations determine the quotient $v_i/C_i$. Multiplying a planet’s speed and circumference by the same positive factor leaves its angular rate unchanged. The observed angles therefore cannot uniquely establish equal speeds. Choosing a common speed removes that freedom by assumption. [H1](#h1)

<a id="circuits"></a>

## 4. Deriving the solar and planetary circuits

### 4.1 The lunar starting point

For the received SS values in 1.29–37 and 12.85, select a mahāyuga as the calculation interval. [S1](#s1) · [S2](#s2) · [S3](#s3)

| Input | Value |
|---|---:|
| Solar revolutions $Y$ | 4,320,000 |
| Lunar revolutions $N_M$ | 57,753,336 |
| Civil days $D$ | 1,577,917,828 |
| Lunar circuit $C_M$ | 324,000 yojanas |
| Length of one lunar arcminute | 324,000 ÷ 21,600 = 15 yojanas |

The lunar mean period is

$$
T_M=\frac{1{,}577{,}917{,}828}{57{,}753{,}336}
=27.321674163\ \text{days}.
$$

The Moon’s accumulated travel in a mahāyuga is

$$
K=N_M C_M=57{,}753{,}336\times324{,}000
=18{,}712{,}080{,}864{,}000\ \text{yojanas}.
$$

The common daily travel assumed by the model is

$$
v=\frac{K}{D}=11{,}858.716931868\ \text{yojanas/day}.
$$

This is the distance along a model circuit per civil day. The daily westward sweep of the sky has already been separated out.

### 4.2 General planetary rule

For $N_i$ mean revolutions in the same interval,

$$
T_i=\frac{D}{N_i},\quad
C_i=vT_i=\frac{K}{N_i},\quad
m_i=\frac{21{,}600 N_i}{D}.
$$

The resulting SS circumferences are shown to three decimals. The final column is in degrees per civil day.

| Body | Revolutions per mahāyuga | Period in days | Circuit in yojanas | Degrees/day |
|---|---:|---:|---:|---:|
| Moon | 57,753,336 | 27.321674 | 324,000.000 | 13.176352 |
| Sun | 4,320,000 | 365.258756 | 4,331,500.200 | 0.985603 |
| Mars | 2,296,832 | 686.997494 | 8,146,908.814 | 0.524019 |
| Jupiter | 364,220 | 4,332.320652 | 51,375,764.274 | 0.083096 |
| Saturn | 146,568 | 10,765.773075 | 127,668,255.445 | 0.033439 |

The direct check is $C_i/T_i=(K/N_i)/(D/N_i)=K/D$. Every row returns the same speed by construction. Mercury and Venus require a distinction between mean longitudes and *śīghrocca* counts. Treating the latter as ordinary geocentric mean circuits would obscure that distinction. [S3](#s3) · [H2](#h2)

### 4.3 Mercury, Venus and the lunar reference points

SS 1.29 assigns the mean Sun, Mercury and Venus the same 4,320,000 turns. Their assigned mean circumference is therefore the same 4,331,500.2 yojanas. The text tabulates the following additional motions separately in 1.31–33 and 12.85–88. Applying $K/|N_i|$ gives the following results. [S1](#s1) · [S2](#s2)

| Auxiliary motion | Turns per mahāyuga | Period in days | Calculated circuit in yojanas |
|---|---:|---:|---:|
| Mercury’s śīghrocca | 17,937,060 | 87.969702 | 1,043,207.798 |
| Venus’s śīghrocca | 7,022,376 | 224.698568 | 2,664,636.708 |
| Lunar apsis | 488,203 | 3,232.093674 | 38,328,483.979 |
| Lunar node, retrograde | −232,238 | 6,794.399831 | 80,572,864.320 |

Use the signed count for angular progression and its magnitude for length. The lunar node is a useful check on interpretation. Assigning a circuit to a geometric intersection does not make that intersection a material body moving through space. The commentary discusses this distinction explicitly. [B4](#b4)

One small discrepancy remains visible. The parenthetical Mercury figure in the linked Sanskrit transcription of 12.85 is 1,043,209. The quotient above rounds to 1,043,208. This calculation retains the count in 1.31 and leaves the one-unit difference open.

### 4.4 Recovering mean position

For $d$ elapsed civil days after a specified epoch with initial longitude $\lambda_{i,0}$,

$$
\lambda_i(d)=
\left(\lambda_{i,0}+360^\circ\frac{dv}{C_i}\right)\bmod 360^\circ
=\left(\lambda_{i,0}+360^\circ\frac{dN_i}{D}\right)\bmod 360^\circ.
$$

The common distance $K$ cancels. Mean longitude can therefore be calculated from revolution counts even if the physical scale of the orbits is unknown. This algebra explains the computational usefulness of the rule and why agreement in longitude cannot validate the assumed distances.

<a id="sixty"></a>

## 5. Why exactly sixty? Raṅganātha’s construction

### 5.1 The difficulty with fixed stars

A fixed zodiacal reference has zero motion relative to itself. Directly inserting $m_\star=0$ into the inverse relation $C_\star=21{,}600v/m_\star$ causes division by zero. The shared-speed model by itself gives no finite stellar circumference in this limit.

In his *Gūḍhārthaprakāśikā* on SS 12.80, Raṅganātha addresses this problem. Two short phrases are especially informative. [R2](#r2)

| Sanskrit expression | Working interpretation |
|---|---|
| एककला गतिकल्पनया | By supposing a motion of one kalā |
| लाघवात् सूर्यगतिः षष्टिकलामिता | For ease of calculation, the Sun’s motion is taken as sixty kalās |

The passage acknowledges the absence of the ordinary motion in question for the stars. The word *kalpanā* matters because the denominator has been assigned. In the numerical test below I interpret both rates per civil day, following the daily-motion context of SS 12.82–83. The ratio itself requires only a common interval. Raṅganātha’s commentary dates to 1603 CE, many centuries after Āryabhaṭa. It records an explicit rationale, while the origin of the older convention remains open. [R3](#r3)

### 5.2 Derivation from inverse proportion

Use the same time interval for both rates. With the simplified Sun moving $60'$ and the nominal stellar rate set to $1'$,

$$
C_S m_S=C_\star m_\star,
\qquad
\frac{C_\star}{C_S}=\frac{60'}{1'}=60.
$$

Because the Sun completes one mean circuit per solar year, the common speed covers $60C_S$ in sixty solar years. This is a distance equivalence. The stellar sphere’s actual daily rotation remains a separate motion.

### 5.3 Test against the exact day counts

The nominal rates describe an idealized year of $21{,}600/60=360$ days. At $1'$ per day, a complete turn requires 21,600 days. Dividing by 360 gives 60 idealized years.

Now retain the SS civil-day count.

$$
T_S=\frac{1{,}577{,}917{,}828}{4{,}320{,}000}
=365.2587564815\ \text{days}.
$$

$$
m_S=\frac{21{,}600}{T_S}=59.1361592753'\text{/day}.
$$

| Assumptions held fixed | Implied ratio or rate |
|---|---:|
| Simplified Sun at 60′/day and nominal stars at 1′/day | 60 solar circuits |
| Exact SS Sun and nominal stars at 1′/day | 59.1361592753 solar circuits |
| Exact SS Sun and prescribed ratio of 60 | 0.9856026546′/day for the equivalent stellar rate |

The difference between the ideal and exact time measures is

$$
60T_S-21{,}600=315.525388889\ \text{days}.
$$

Relative to the exact SS solar rate, the simplified rate is higher by

$$
100\left(\frac{60}{59.1361592753}-1\right)=1.460765689\%.
$$

The nominal one-arcminute rate, combined with the precise SS common speed, would imply a circuit of $21{,}600v=256{,}148{,}285.728$ yojanas. The prescribed stellar circuit is larger by about 3,741,726.272 yojanas. This is why the two conventions should stay separate.

### 5.4 Why the planetary equations cannot select 60

Let $q$ be any positive trial multiplier. Assign $C_\star=qC_S$ and $m_\star=m_S/q$. Their product is constant. All planetary mean longitudes in section 4 remain unchanged.

| Trial multiplier | Assigned stellar circuit in SS yojanas | Change to planetary mean longitudes |
|---:|---:|---:|
| 30 | 129,945,006 | 0° |
| 45 | 194,917,509 | 0° |
| 60 | 259,890,012 | 0° |
| 90 | 389,835,018 | 0° |

This test varies only the stellar scale. The texts choose 60. The remaining planetary equations permit the other values too. An independent determination would require an additional observation or a separately justified constraint on the stellar circuit.

### 5.5 The twelve-yojana discrepancy

SS 12.86 gives the solar circumference to whole yojanas. Keep the fraction obtained from SS 12.82 until the last step.

$$
C_S=\frac{18{,}712{,}080{,}864{,}000}{4{,}320{,}000}
=4{,}331{,}500.2.
$$

| Calculation | Result in yojanas |
|---|---:|
| Whole-number solar circuit × 60 | 259,890,000 |
| Full solar circuit × 60 | 259,890,012 |
| Difference | 12 |

The missing amount is exactly $60\times0.2$. Raṅganātha’s comment on 12.89 discusses the retention of the fraction in this calculation. The numerical result also matches Burgess’s translation of 12.89. This resolves an internal rounding issue without introducing a *bīja*. [R4](#r4) · [S3](#s3)

<a id="traditions"></a>

## 6. Āryabhaṭa, Sūrya Siddhānta and Brahmagupta compared

### 6.1 Inputs used in the calculation

The three columns use their own period lengths. The SS uses a mahāyuga for its revolution table and a kalpa for the outer circuit. The Brahmagupta column uses the full kalpa counts. Sources are [A1](#a1), [A2](#a2), [S1](#s1), [S3](#s3), [B1](#b1) and [H2](#h2).

| Input | Āryabhaṭa | SS | Brāhmasphuṭasiddhānta |
|---|---:|---:|---:|
| Solar years in calculation period | 4,320,000 | 4,320,000 | 4,320,000,000 |
| Civil days | 1,577,917,500 | 1,577,917,828 | 1,577,916,450,000 |
| Moon turns | 57,753,336 | 57,753,336 | 57,753,300,000 |
| Jupiter turns | 364,224 | 364,220 | 364,226,455 |
| Saturn turns | 146,564 | 146,568 | 146,567,298 |
| Lunar yojanas per arcminute | 10 | 15 | 15 |
| Lunar circumference | 216,000 | 324,000 | 324,000 |

### 6.2 Results from the same arithmetic

For each column, calculate $K=N_MC_M$, $C_S=K/Y$, $v=K/D$ and $C_\star=60C_S$ using the corresponding inputs.

| Result | Āryabhaṭa | SS | Brahmagupta |
|---|---:|---:|---:|
| Civil days per solar year | 365.258680556 | 365.258756481 | 365.258437500 |
| Yojanas per civil day | 7,905.812931 | 11,858.716932 | 11,858.719896 |
| Solar circumference | 2,887,666.8 | 4,331,500.2 | 4,331,497.5 |
| Stellar circumference | 173,260,008 | 259,890,012 | 259,889,850 |
| Outer circuit time basis | Mahāyuga | Kalpa | Kalpa |
| Outer circuit in local yojanas | 12,474,720,576,000 | 18,712,080,864,000,000 | 18,712,069,200,000,000 |
| Outer ÷ stellar circumference | 72,000 | 72,000,000 | 72,000,000 |

For example, Brahmagupta’s stellar result follows directly from his own lunar count.

$$
60\times\frac{57{,}753{,}300{,}000\times324{,}000}{4{,}320{,}000{,}000}
=259{,}889{,}850.
$$

The SS lunar count exceeds Brahmagupta’s by 36 revolutions per mahāyuga. The corresponding difference in the solar circuits is $36\times324{,}000/4{,}320{,}000=2.7$ yojanas. Multiplying by 60 explains the entire 162-yojana difference between the two stellar figures.

The factor of 1,000 in the last row comes from choosing different time intervals. The absolute outer circumferences also reflect the different lunar scales. Recovering 60 in each column checks the implementation of a shared rule. It is not three independent measurements.

<a id="calendar"></a>

## 7. Vedic calendars and the Jupiter–Saturn tests

### 7.1 What the calendar sources support

| Source | Relevant evidence | Limit of the evidence |
|---|---|---|
| Ṛgveda 1.164.11, 48 | Wheel imagery involving twelve divisions, 720 paired constituents and 360 elements | Supports calendrical readings. Gives no stellar-to-solar distance ratio. [V1](#v1) |
| Ṛgveda 7.103.7–8 | Year terminology identified by K. S. Shukla | Two year names alone do not establish a 60-year stellar circuit. [V2](#v2) |
| Taittirīya Saṃhitā 5.5.7, Vājasaneyi Saṃhitā 27.45 and 30.16, Taittirīya Brāhmaṇa 3.4.11 and 3.10.4 | Five named years with variants, as surveyed by Shukla | Evidence for grouping years. The link to Bhakakṣā would be an additional hypothesis. [V2](#v2) |
| Śatapatha Brāhmaṇa 13.6.2 | Named years in the ritual enumeration | Illustrates the five-year vocabulary. [V3](#v3) |
| Vedāṅga Jyotiṣa | Five-year calendar with solar and lunar counts | The Jupiter passage in one recension needs separate treatment. [V4](#v4) |
| Varāhamihira, Bṛhat Saṃhitā 8.23–27, 52 | Twelve five-year groups in the Jovian cycle | Supports a 60-year calendar. No derivation of stellar distance appears in these passages. [V5](#v5) |

The five-year Vedāṅga framework gives $5\times366=1{,}830$ civil days, $5\times12=60$ solar months, 62 synodic months and 67 sidereal lunar turns. Two consistency checks are $67-5=62$ and $1{,}830+5=1{,}835$ stellar rotations. The unit of the first 60 is **months**.

The INSA edition identifies the unnumbered verse after verse 4 of the Yājuṣa recension that uses Jupiter’s zodiacal sign as a later interpolation. That is the editor’s textual judgment. It limits how confidently this verse can be used to reconstruct the early calendar. [V4](#v4)

### 7.2 Idealized calendar construction

R. N. Iyengar discusses an arithmetic origin of the sixty-year calendrical cycle from the Vedic five-year unit and an approximate twelve-year Jupiter cycle. [V6](#v6)

$$
\operatorname{lcm}(5,12)=60.
$$

Adding an ideal Saturn period of thirty years preserves the same result.

$$
\operatorname{lcm}(5,12,30)=60.
$$

The Saturn extension is a modern test in this note. The calendar construction depends on integer periods. SS 1.55 counts Jupiter’s successive signs modulo 60. Sixty such signs span five Jupiter revolutions because a turn has twelve signs. Their duration in **solar** years is determined by the revolution counts. [S1](#s1)

### 7.3 Precise recurrence test

Write $J$ and $S$ for the Jupiter and Saturn revolution counts over $Y$ solar years. Their relative rate in turns per year is $(J-S)/Y$. The three candidate durations are

$$
T_{5J}=\frac{5Y}{J},\qquad
T_{2S}=\frac{2Y}{S},\qquad
T_{3\rm syn}=\frac{3Y}{J-S}.
$$

| Duration in solar years | Āryabhaṭa | SS | Brahmagupta |
|---|---:|---:|---:|
| Five Jupiter revolutions | 59.304164 | 59.304816 | 59.303765 |
| Two Saturn revolutions | 58.950356 | 58.948747 | 58.949030 |
| Three Jupiter–Saturn synodic periods | 59.542406 | 59.544594 | 59.542636 |

The third duration rounds to sixty years in every column. Relative configurations repeat in a synodic cycle even when the two planets have moved on from their original longitudes.

To test actual mean-longitude return, compute the signed angle beyond five Jupiter turns and two Saturn turns at elapsed time $t$.

$$
e_J(t)=360^\circ\left(\frac{tJ}{Y}-5\right),\qquad
e_S(t)=360^\circ\left(\frac{tS}{Y}-2\right).
$$

| Model | Years | Jupiter residual | Saturn residual | Change in Jupiter minus Saturn |
|---|---:|---:|---:|---:|
| Āryabhaṭa | 60 | +21.1200° | +12.8200° | +8.3000° |
| SS | 60 | +21.1000° | +12.8400° | +8.2600° |
| Brahmagupta | 60 | +21.1323° | +12.8365° | +8.2958° |
| SS, comparison year | 59 | −9.2517° | +0.6260° | −9.8777° |

For SS, $60\times364{,}220/4{,}320{,}000=5.0586111$ turns of Jupiter. Multiplying the excess by 360 gives $21.10^\circ$. Saturn similarly gives $12.84^\circ$. These residuals are changes from the starting configuration. An absolute separation at a dated epoch would require the two starting longitudes.

**Result.** The ideal calendar produces 60 exactly. The three historical revolution tables give approximate recurrences. None of the Vedic or calendar passages examined supplies the missing step from a calendrical cycle to the stellar circumference.

<a id="parallax"></a>

## 8. Could an observer have measured the multiplier?

### 8.1 A proposed observation with reflected starlight

Nṛsiṃha Daivajña’s *Vāsanāvārttika* on Bhāskara II’s *Kakṣādhyāya* describes a specific way to approach the problem. The passage introduces the observation with **पश्येज्जलादौ प्रतिबिम्बितं भम्**, directing the observer to see the reflected star in water or a similar surface. The commentator then compares a surface observation with a calculation referred to Earth’s centre. [B4](#b4)

1. Measure the observer’s eye height above a level reflecting surface.
2. Find the horizontal distance from the foot of that vertical to the reflection point.
3. Reduce the observation to the equivalent shadow of a standard gnomon and obtain the surface *śaṅku*, a measure of altitude.
4. Calculate the corresponding geocentric *śaṅku*. Use the difference and half the diameter of Earth to estimate the circuit.

The same passage states that the stellar circumference comes out sixty times the Sun’s. It also describes the determination as impracticable for human observers and invokes received authority for the measure. It supplies no recorded series of eye heights, distances, times or angular differences from which to recover 60 independently.

### 8.2 Modern geometric reconstruction

The following trigonometry tests the principle of that proposal. It is a reconstruction in modern notation. Assume a level reflecting plane, a spherical Earth and straight rays. Let $h$ be eye height, $x$ the horizontal offset to the reflection and $g$ the gnomon height. Equal angles of incidence and reflection give a surface altitude $a_t$ and equivalent shadow length $s$.

$$
\tan a_t=\frac{h}{x},\qquad s=g\cot a_t=\frac{gx}{h}.
$$

At latitude $\phi$, given an independently established geocentric declination $\delta$ and hour angle $H$, the geocentric altitude $a_g$ obeys

$$
\sin a_g=\sin\phi\sin\delta+\cos\phi\cos\delta\cos H.
$$

Let $r$ be the distance from Earth’s centre to the star and $R_E$ the observer’s distance from Earth’s centre. In the triangle formed by the centre, observer and star, the angle at the observer is $90^\circ+a_t$. The angle at the star is $p=a_g-a_t$. The sine rule gives

$$
\frac{\sin p}{R_E}=\frac{\sin(90^\circ+a_t)}{r}
=\frac{\cos a_t}{r}.
$$

The largest geometric signal occurs at the horizon. There $\sin p_0=R_E/r$. Expressing $r=C/(2\pi)$ and using the small-angle approximation gives

$$
p_0('')\simeq \frac{R_E}{r}\frac{1{,}296{,}000}{2\pi}
=\frac{1{,}296{,}000R_E}{C}.
$$

This uses ordinary circular geometry. The SS diameter of Earth is 1,600 yojanas, so take $R_E=800$ yojanas and neglect the observer’s elevation. [S1](#s1)

| Assigned circuit | Approximate horizontal parallax |
|---|---:|
| Moon | 3,200.000″ |
| Sun | 239.3628″ |
| Stellar circuit at 59 solar circumferences | 4.0570″ |
| Stellar circuit at 60 solar circumferences | 3.9894″ |
| Stellar circuit at 61 solar circumferences | 3.9240″ |

### 8.3 How demanding is the test?

For any proposed multiplier $q$, $p_0(q)\simeq239.3627963''/q$. The predicted gaps between adjacent models are

$$
p_0(59)-p_0(60)\simeq0.06762'',\qquad
p_0(60)-p_0(61)\simeq0.06540''.
$$

At a surface altitude of 60° these already small gaps are approximately halved by the cosine factor. Near the horizon, refraction and uncertainty in the local level are major complications. A nominal difference of four arcseconds and a discrimination of about seven hundredths of an arcsecond are very different observational goals.

The calculation runs in both directions. Starting with the prescribed stellar circuit and computing the expected parallax will always reproduce the input circuit on inversion. Only an independently measured parallax and a separately established solar distance could turn this into a measurement of the ratio.

<a id="kalpa"></a>

## 9. From sixty to 72 million and 4.32 billion

### 9.1 Constructing the time scale

SS 1.13–20 supplies the time hierarchy. A divine year has 360 human solar years. A mahāyuga spans 12,000 divine years including the transitions. [S1](#s1)

$$
M=12{,}000\times360=4{,}320{,}000\ \text{solar years}.
$$

The four shares sum to ten. Each share is $M/10=432{,}000$ solar years.

| Yuga including its transitions | Shares | Solar years | 60-year intervals |
|---|---:|---:|---:|
| Kṛta | 4 | 1,728,000 | 28,800 |
| Tretā | 3 | 1,296,000 | 21,600 |
| Dvāpara | 2 | 864,000 | 14,400 |
| Kali | 1 | 432,000 | 7,200 |
| **Mahāyuga** | **10** | **4,320,000** | **72,000** |

The fourteen reigns of Manu have 71 mahāyugas each. There is an initial transition and one after each reign, giving fifteen transitions of Kṛta length. These are additional intervals at the manvantara scale.

$$
14\times71M=994M=4{,}294{,}080{,}000.
$$

$$
15\times\frac{4M}{10}=6M=25{,}920{,}000.
$$

$$
Y_{\rm kalpa}=(994+6)M=1{,}000M=4{,}320{,}000{,}000.
$$

This is one day of Brahmā. Including a night of equal duration doubles the time. The outer-circuit calculation uses one kalpa.

A separate internal check uses the SS rotation counts. The stellar day count exceeds the civil day count by one turn per solar revolution over the same interval. [S1](#s1)

$$
1{,}582{,}237{,}828-1{,}577{,}917{,}828=4{,}320{,}000.
$$

### 9.2 Constructing the outer circuit in yojanas

SS 12.81–84 applies the common-travel rule over the whole kalpa. Use the Moon’s count over 1,000 mahāyugas. [S2](#s2) · [S3](#s3)

$$
C_{\rm sky}=324{,}000\times57{,}753{,}336\times1{,}000
=18{,}712{,}080{,}864{,}000{,}000.
$$

The solar calculation retains the fractional yojana.

$$
C_{\rm sky}=4{,}331{,}500.2\times4{,}320{,}000{,}000
=18{,}712{,}080{,}864{,}000{,}000.
$$

### 9.3 Three numerical routes to 72 million

| Route | Calculation | Result |
|---|---|---:|
| Circumferences | 18,712,080,864,000,000 ÷ 259,890,012 | 72,000,000 |
| Time | 4,320,000,000 ÷ 60 | 72,000,000 |
| Manvantaras and transitions | 14 × 71 × 72,000 + 15 × 28,800 | 71,568,000 + 432,000 |

The reason they agree is visible before any numbers are inserted.

$$
\frac{C_{\rm sky}}{C_\star}
=\frac{Y_{\rm kalpa} C_S}{q C_S}
=\frac{Y_{\rm kalpa}}{q}.
$$

The time hierarchy fixes 4.32 billion independently of the stellar multiplier. With $q=60$ it implies 72 million stellar-circumference lengths. With $q=45$ it would imply 96 million. The three numerical routes check the same relationship. Counting 72 million lengths does not imply that the stars actually revolve 72 million times in a kalpa.

### 9.4 Where the proposed 233.28 million years would enter

The separate Kakudmī hypothesis assigns a half-turn to 27 mahāyugas. Under that additional assumption,

$$
27M=116{,}640{,}000,\qquad 2\times27M=54M=233{,}280{,}000\ \text{years}.
$$

That interval contains $233{,}280{,}000/60=3{,}888{,}000$ sixty-year blocks and spans $54/1{,}000=5.4\%$ of a kalpa. No equation above assigns 180° to 27 mahāyugas. The proposed Galactic interpretation depends on that additional angular premise. It has not been used to derive any of the historical constants.

### 9.5 What follows if one turn takes 54 mahāyugas?

The *Bhāgavata Purāṇa* [9.3.32](https://vedabase.io/en/library/sb/9/3/32/) describes the elapsed time in Kakudmī’s story as three nines of four-yuga cycles. The verse gives 27 cycles. The half-turn is a research assumption. A time interval alone cannot fix the angle swept during it.

With the proposed period $T=54M$, one turn takes 233,280,000 years. Division by 21,600 arcminutes gives 10,800 years per arcminute and 180 years per arcsecond. The equivalent angular rate is 5.55556 milliarcseconds per year. On this scale the four yugas occupy 40′, 80′, 120′ and 160′ in increasing order of duration. Their sum is 400′ or 6°40′ per mahāyuga.

| Elapsed interval | Turns under this hypothesis | Residual angle after complete turns |
|---|---:|---:|
| 27 mahāyugas | 1/2 | 180° |
| 71 mahāyugas, excluding a transition | 71/54 | 113°20′ |
| 71 mahāyugas plus one Kṛta-length transition | 71.4/54 | 116° |
| One kalpa | 500/27 | 186°40′ |
| Two kalpas | 1,000/27 | 13°20′ |
| 27 kalpas | 500 | 0° |

The two-kalpa remainder equals one of 27 equal zodiacal sectors. The algebra explains the match. Doubling $1{,}000/54$ gives $1{,}000/27=37+1/27$. The denominator 27 already entered through the premise. The result adds no independent evidence for a Galactic period or a choice of Meṣādi. The [28 named positions of Śiśumāra](#bodymap) serve a different purpose.

<a id="age"></a>

### 9.6 A complete kalpa, elapsed creation time and Earth’s age

The distinction between a duration and an age matters here. The SS gives both a full cycle and a separate elapsed count. Using SS 1.18–24 and 1.45–47, count six completed Manus, seven transitions including the initial one, 27 further mahāyugas and the Kṛta of the 28th. Subtract the creation interval of 47,400 divine years. [S1](#s1)

$$
\begin{aligned}
t_{\rm gross}&=(6\times71+27)M+8\times1{,}728{,}000\\
&=1{,}970{,}784{,}000,\\
t_{\rm creation}&=47{,}400\times360=17{,}064{,}000,\\
t_{\rm elapsed}&=1{,}953{,}720{,}000\ \text{solar years}.
\end{aligned}
$$

This last figure belongs to the text’s reference epoch at the end of Kṛta. It cannot be used as today’s geological age.

| Quantity | Years | What it measures |
|---|---:|---|
| One SS kalpa | 4,320,000,000 | Day of Brahmā and duration used to construct the outer travel distance |
| Geological estimate | Approximately 4,540,000,000 | Age inferred from radiometric evidence including meteorites |
| Difference | 220,000,000 | 4.85% of the geological estimate |

The difference exceeds the uncertainty of less than 1% described by the [USGS age-of-Earth account](https://pubs.usgs.gov/gip/geotime/age.html). Adding the proposed 233,280,000 years to one kalpa gives 4,553,280,000 years, 13,280,000 years above the geological estimate. This addition was tried after seeing the difference. None of the cited passages directs that addition. Even a closer numerical match would need a reason for equating the start and end events of both time spans.

<a id="clock"></a>

### 9.7 Where one lakh years per Brahmā second comes from

The [Bhāgavata Purāṇa 3.11.22](https://vedabase.io/en/library/sb/3/11/22/) gives 1,000 four-yuga cycles for the day and an equal duration for the night. SS 1.20–21 supplies the same day and night scale. To compare durations we assign **12 clock hours to the day and 12 to the night**. Hours, minutes and seconds here are modern display units. Let $B=4{,}320{,}000{,}000$ years denote one kalpa and $s_B$ the number of Earth years represented by a displayed second.

$$
s_B=\frac{2B}{24\times60\times60}
=\frac{B}{12\times60\times60}
=100{,}000\ \text{Earth years}.
$$

A useful error check is $B/86{,}400=50{,}000$. That result would follow from assigning the whole clock to daylight alone. Quoting the convention is essential.

| Display interval | Earth years | Calculation |
|---|---:|---|
| Millisecond | 100 | $s_B/1{,}000$ |
| Second | 100,000 | $s_B$ |
| Minute | 6,000,000 | $60s_B$ |
| Hour | 360,000,000 | $3{,}600s_B$ |
| Daylight or night | 4,320,000,000 | $43{,}200s_B$ |
| Full day and night | 8,640,000,000 | $86{,}400s_B$ |
| Month of 30 complete days | 259,200,000,000 | $30(2B)$ |
| Year of 12 such months | 3,110,400,000,000 | $360(2B)$ |
| Parārdha, 50 such years | 155,520,000,000,000 | $50\times360(2B)$ |
| Lifetime, 100 such years | 311,040,000,000,000 | $100\times360(2B)$ |

For the last four rows the 30-day, 12-month convention is applied to Brahmā’s calendar. Compare [Viṣṇu Purāṇa 6.3.9–11](https://alb-lang.org/library/read/66208), [Bhāgavata 3.11.33](https://vedabase.io/en/library/sb/3/11/33/) and [3.11.34](https://vedabase.io/en/library/sb/3/11/34/). These calendar conventions are distinct from the evidence for a physical Galactic orbit.

To display any duration, divide its year count by 100,000, then divide successively by 60. For instance, Kakudmī’s 27 cycles occupy $116{,}640{,}000/100{,}000=1{,}166.4$ seconds, or **19 min 26.4 s**. The seconds remaining after the 19 whole minutes matter.

| Duration | Clock reading |
|---|---:|
| Kṛta, Tretā, Dvāpara, Kali | 17.28 s, 12.96 s, 8.64 s, 4.32 s |
| Their sum, one mahāyuga | 43.2 s |
| 27 mahāyugas | 19 min 26.4 s |
| 54 mahāyugas | 38 min 52.8 s |
| Approximate age of Earth, 4.54 billion years | 12 h 36 min 40 s |
| [Approximate age of the universe](https://science.nasa.gov/exoplanets/what-is-the-universe/), 13.8 billion years | 38 h 20 min, or one full day plus 14 h 20 min |

The displayed precision follows from arithmetic on the adopted values. These duration comparisons do not synchronize a historical event with the formation of Earth or the beginning of cosmic expansion.

<a id="ratio19"></a>

### 9.8 Does a kalpa contain exactly 19 Galactic years?

Define $T$ as the trial duration of one revolution and $n=B/T$ as the number of revolutions in **one daylight kalpa**. Three different appearances of 19 have to be tested separately.

1. **A clock reading.** Kakudmī’s visit takes 19.44 scaled minutes. Dropping the 0.44 minute loses 26.4 clock seconds or 2,640,000 Earth years. Minutes do not count revolutions.
2. **Rounding a quotient.** Under the half-turn premise $T=54M$, $n=1{,}000/54=500/27=18.518518\ldots$. That is 18 complete turns plus $14/27$ of another. Rounding to the nearest integer gives 19. The approximate 230 Myr comparison also rounds to 19.
3. **An exact orbital constraint.** Requiring exactly 19 gives a different period by division. The two hypotheses can be compared without rounding.

$$
T_{19}=\frac{B}{19}=227{,}368{,}421.052632\ldots\ \text{years}
=\frac{1{,}000}{19}M,\qquad T_{54}=233{,}280{,}000\ \text{years}.
$$

| Independent check | Exact 19 turns per kalpa | One turn in 54 mahāyugas |
|---|---:|---:|
| Mahāyugas per turn | 52.631579 | 54 |
| Time per turn on clock | 37 min 53.684 s | 38 min 52.800 s |
| Half-turn in Myr | 113.684211 | 116.640000 |
| Sweep in 27 mahāyugas | 184.68° | 180° |
| Sweep in 54 mahāyugas | 369.36° | 360° |
| Unfinished angle after one kalpa | 0° | 186°40′ |
| Turns per full day and night | 38 | 37.037037 |

The difference is $T_{54}-T_{19}=26M/19=5{,}911{,}578.947\ldots$ years or 59.115789 scaled seconds. The proposed period is 2.6% longer than the exact 19-turn value. Conversely, the latter is 2.5341% shorter than the proposal. Multiplication checks the discrepancy directly.

$$
19\times54M=1{,}026M=B+26M=B+112{,}320{,}000\ \text{years}.
$$

The two exact requirements cannot hold together under uniform motion. The half-turn would occur 2.955789 Myr too early under the 19-turn rule. If someone instead assigns 19 turns to the full day **and night**, the period doubles to 454.736842 Myr.

#### The separate ten-plus-nine reading

[Padma Purāṇa, Pātālakhaṇḍa 72](https://vishvasa.github.io/purANam_vaiShNavam/padma-purANam/sarva-prastutiH/05/072/) places the ten kalpas of Satyatapas in verse 12 and nine of Jābāli in 43–44. In narrative order the first four intervals are 100, 10, 3 and 9 kalpas. Other numbered intervals occur later. Multiplying the first pairs as bare coefficients gives $100\times10=1{,}000$ and $3\times9=27$. The grouping is exploratory. The verses do not instruct the reader to multiply these coefficients.

Adding the two selected durations yields $19B=82.08$ billion years. That measures nineteen kalpas, a different quantity from nineteen turns within one kalpa. Under $T_{54}$ it spans $9{,}500/27=351.851852$ turns. A second numerical coincidence uses the fifteen junctions in [section 9.1](#kalpa). One set totals 6 mahāyugas or 60 Kali-length units. Nine sets total 54 mahāyugas. Counting just these junctions over nine kalpas, or taking ten sets and removing one, requires an extra selection rule. The cited narrative prescribes neither operation.

<a id="choices"></a>

### 9.9 What changes under alternative Galactic periods?

[NASA’s overview](https://science.nasa.gov/solar-system/solar-system-facts/) uses about 230 million years. The 225 and 250 Myr rows are sensitivity examples from the evening comparison. The other two rows deliberately enforce the competing exact rules. These five inputs do not constitute five measurements. Here the years are compared on the same nominal scale. [Section 9.10](#years) checks the effect of preserving the SS day count.

Let $H=27M=116.64$ Myr. For uniform motion, $\theta_H=360^\circ H/T$, $n=B/T$ and the arc per lakh years is $21{,}600'\times100{,}000/T$ with $T$ in years. Since $H/B=0.027$, the angle and turn-count tests are algebraically linked by $\theta_H=9.72^\circ n$.

| Trial period (Myr) | Scaled min and s | Sweep during $H$ | Error from 180° | Turns per kalpa | Turns per day + night | Arc per lakh |
|---:|---:|---:|---:|---:|---:|---:|
| 225 | 37m 30s | 186.624° | +6.624° | 19.200000 | 38.400000 | 9.6000′ |
| 227.368421… | 37m 53.684s | 184.680° | +4.680° | 19.000000 | 38.000000 | 9.5000′ |
| 230 | 38m 20s | 182.567° | +2.567° | 18.782609 | 37.565217 | 9.3913′ |
| 233.28 | 38m 52.8s | 180.000° | 0.000° | 18.518519 | 37.037037 | 9.2593′ |
| 250 | 41m 40s | 167.962° | −12.038° | 17.280000 | 34.560000 | 8.6400′ |

The original three rounded angles of 187°, 183° and 168° come from the 225, 230 and 250 Myr rows. The 230 Myr and 233.28 Myr settings differ by 3.28 million years, or 32.8 seconds on the display. For a fixed circle, time per degree is $T/360$ and time per radian is $T/(2\pi)$.

| Uniform-circle conversion | 230 Myr | 233.28 Myr |
|---|---:|---:|
| Quarter-turn | 57.5 Myr | 58.32 Myr |
| Half-turn | 115 Myr | 116.64 Myr |
| One radian | 36.605637 Myr | 37.127665 Myr |
| One degree | 638,888.889 years | 648,000 years |
| One lakh years as a fraction of a circle | $1/2{,}300$ | $5/11{,}664$ |
| Same arc as percent of one turn | 0.043478% | 0.042867% |
| Same arc in radians | $\pi/1{,}150$ | $5\pi/5{,}832$ |
| Same arc in degrees | 0.156522° | 0.154321° |

At 230 Myr the angular rate is 5.634783 mas/year. At exactly 19 turns per kalpa it is 5.700000 mas/year. Under the 54-mahāyuga premise it is 5.555556 mas/year. These uniform rates follow from dividing 1,296,000,000 mas by the corresponding nominal year counts.

The first angular fraction describes how far a mark moves around an ideal circle in one scaled second. Predicting a sky position also needs a starting direction, epoch and trajectory.

<a id="years"></a>

### 9.10 Which year is being counted?

The conventional year counts in the clock tables keep the comparison transparent. For simulations expressed in Julian years, an alternative is to preserve the SS civil-day count. Under the same 86,400-second day normalization as section 11.5,

$$
Y_{\rm SS}=\frac{1{,}577{,}917{,}828}{4{,}320{,}000}
=365.2587564815\ \text{days},\qquad
\frac{Y_{\rm SS}}{365.25}=1.00002397394.
$$

Thus 100,000 SS solar years correspond to about 100,002.3974 Julian years. The proposed 54 mahāyugas span 233.285593 million Julian years, giving 5.55542 mas per Julian year instead of 5.55556 mas per nominal year. Internal ratios such as $500/27$ are invariant if all intervals use the same year. The nominal duration remains **233.28 million SS solar years**.

<a id="galaxy"></a>

## 10. Testing the Milky Way interpretation

SS 12.29–32 places Earth centrally in the enclosure. Verses 12.81 and 12.90 associate the outer measure with the reach of sunlight and the interior of the Brahmāṇḍa. A proposed identification with the Milky Way has to account for the geometry and the distance units as well as a numerical resemblance. Bhāskara II’s caution about the physical extent of the enclosure is relevant here. [S2](#s2) · [B3](#b3)

### 10.1 Fix the unit using Earth

SS 1.59 uses a terrestrial diameter $D_E=1{,}600$ yojanas and circumference $C_E=\sqrt{10D_E^2}$. SS 12.84 converts a given circumference $C$ into a diameter $D_C$ by terrestrial proportion. [S1](#s1) · [S2](#s2)

$$
D_C=C\frac{D_E}{C_E}=\frac{C}{\sqrt{10}}.
$$

For this test, use a rounded modern terrestrial equatorial diameter of 12,756 km. This choice calibrates the SS yojana locally for this comparison. The astronomical unit and the Julian light-year provide the other conversions. [M1](#m1)

$$
u=\frac{12{,}756}{1{,}600}=7.9725\ \text{km per yojana}.
$$

$$
1\ \text{AU}=149{,}597{,}870.7\ \text{km}.
$$

$$
1\ \text{ly}=299{,}792.458\times86{,}400\times365.25
=9{,}460{,}730{,}472{,}580.8\ \text{km}.
$$

With the historical circumference rule, the outer diameter becomes

$$
D_{\rm sky}=\frac{18{,}712{,}080{,}864{,}000{,}000\times7.9725}
{\sqrt{10}\times9{,}460{,}730{,}472{,}580.8}
\simeq4{,}986.46\ \text{ly}.
$$

Replacing $\sqrt{10}$ with $\pi$ changes the result to 5,019.29 ly. Neither choice gets close to a representative 100,000-light-year diameter for the Milky Way stellar disk. That benchmark is approximate because the Galaxy has no single sharp edge. [M2](#m2)

### 10.2 Fix the unit using the Sun

Suppose instead that the assigned mean solar orbit radius is one astronomical unit. Ratios of radii equal ratios of circumferences for geometrically similar circles. The circumference-to-diameter constant cancels.

$$
R_{\rm sky}=\frac{C_{\rm sky}}{C_S}\times1\ \text{AU}
=4{,}320{,}000{,}000\ \text{AU}.
$$

$$
D_{\rm sky}=\frac{2\times4{,}320{,}000{,}000\times149{,}597{,}870.7}
{9{,}460{,}730{,}472{,}580.8}
\simeq136{,}620.06\ \text{ly}.
$$

Why does the number change so much? The terrestrial calibration in section 10.1 puts the Sun at

$$
R_S=\frac{4{,}331{,}500.2\times7.9725}{2\sqrt{10}}
\simeq5{,}460{,}129\ \text{km}.
$$

Assigning it one AU increases every length by a factor of $149{,}597{,}870.7/5{,}460{,}128.59\simeq27.3982$. The change in scale explains the apparent resemblance to a Galactic diameter.

### 10.3 Test the stellar circuit at the same time

| Scale chosen | Predicted outer diameter | Consequence |
|---|---:|---|
| Earth diameter with SS geometry | 4,986 ly | Solar distance about 5.46 million km |
| Earth diameter with modern circular geometry | 5,019 ly | Changing the circle constant makes little difference |
| Solar distance of one AU | 136,620 ly | Stellar radius becomes exactly 60 AU |
| Outer diameter of 100,000 ly | 100,000 ly by assumption | Stellar radius becomes about 43.92 AU |

For the last row, force the outer radius to 50,000 ly and divide by the SS ratio.

$$
R_\star=\frac{50{,}000}{72{,}000{,}000}\ \text{ly}
\simeq0.00069444\ \text{ly}\simeq43.92\ \text{AU}.
$$

Even Proxima Centauri, the nearest star beyond the Sun, is about 4.24 ly away. That distance is approximately $4.24\times72{,}000{,}000/50{,}000=6{,}105.6$ times the implied stellar radius. The discrepancy arises in a **dimensionless ratio** and survives any change to the yojana. [M2](#m2)

There is also a geometry problem. The Sun lies roughly 26,000 light-years from the Galactic centre. The Milky Way’s stellar disk contains stars spread across many distances. A single Earth-centred stellar surface inside a concentric outer enclosure cannot reproduce this arrangement. The comparison tests a literal identification. A symbolic analogy is a different question.

<a id="lakh"></a>

### 10.4 Why 100,000 years and 100,000 light-years look alike

One number comes from a clock division. The other is an approximate diameter for a chosen part of a galaxy. To connect them requires a speed. In vacuum one Julian light-year is by definition the distance light travels in a Julian year. For $t$ in Julian years and constant speed $v$ in km/s,

$$
d_{\rm ly}=\frac{v}{299{,}792.458}\,t.
$$

| Test over 100,000 Julian years | Distance travelled |
|---|---:|
| Light in vacuum | 100,000 ly |
| Body moving at 220 km/s | 73.38 ly |
| Body moving at 230 km/s | 76.72 ly |
| Present solar azimuthal speed of 250.763 km/s held constant | 83.65 ly |

The last three entries are path lengths at fixed speeds. They do not describe a journey across the disk. Traversing a benchmark 100,000 ly at the speed of light would take one scaled second on the nominal clock. An 80,000 or 120,000 ly boundary would give 0.8 or 1.2 seconds. The observed disk fades gradually, so there is no uniquely timed edge. If the SS year conversion is applied, light travels about 100,002.4 ly in one scaled second. The extra decimals serve only to check units.

### 10.5 How the 68,310-light-year radius was obtained

Under the one-AU solar-radius calibration, the ratio $C_{\rm sky}/C_S$ applies to radii as well. The [IAU astronomical unit and Julian light-year](#m1) give $1\ \mathrm{ly}=63{,}241.0771\ \mathrm{AU}$.

$$
R_{\rm sky}=\frac{4{,}320{,}000{,}000}{63{,}241.0771}
=68{,}310.032\ \mathrm{ly},\qquad
D_{\rm sky}=2R_{\rm sky}=136{,}620.064\ \mathrm{ly}.
$$

Compare like quantities. A 100,000 ly disk has a 50,000 ly radius. Both the calculated radius and the calculated diameter exceed their corresponding benchmarks by **36.62%**. Comparing 68,310 directly with 100,000 would mix a radius with a diameter.

| Line crossed at light speed | Travel time in Julian years | Nominal scaled seconds |
|---|---:|---:|
| Benchmark disk radius | 50,000 | 0.5000 |
| Solar-calibrated outer radius | 68,310 | 0.6831 |
| Benchmark disk diameter | 100,000 | 1.0000 |
| Solar-calibrated outer diameter | 136,620 | 1.3662 |

Covering that last diameter in exactly 100,000 years would require an average speed of $1.3662c$. At the other extreme, spreading a 100,000 ly straight crossing over a whole kalpa gives only $c/43{,}200\approx6.94$ km/s. Neither speed follows from the SS common-travel rule. Its length is a circuit, while the light-crossing example uses a diameter.

**Simultaneous scale check.** Matching the 100,000 ly diameter requires scaling every radius by $100{,}000/136{,}620.064=0.731957$. That puts the solar radius at 0.731957 AU and the stars at 43.9174 AU. Keeping the Sun at 1 AU instead puts them at 60 AU. [Proxima Centauri](#m2) at the adopted 4.24 ly is approximately 268,142 AU, about 4,469 times 60 AU. The earlier rough figure of 268,770 AU corresponds to about 4.25 ly. Using the same 4.24 ly input throughout keeps the comparison consistent. [ESA’s Gaia distance discussion](https://www.esa.int/articles/about-us/directorates/science/gaia/cosmic-distances) explains how parallax distinguishes stars at different depths. A single stellar surface cannot reproduce those distances.

<a id="dhruva"></a>

## 11. Dhruva, Śiśumāra and the meaning of a moving hub

There are three distinct questions. Can the hub turn in place? Can the star nearest the pole change over time? Can the whole arrangement travel around a second centre? The texts give a clear account of the first, a possible clue to the second and no measured rate for the third. The modern tests in [section 12](#orbits) use Polaris and Thuban as separate examples.

### 11.1 Reading the sources in their own terms

| Source | What the passage contributes | Limit of the inference |
|---|---|---|
| Ṛgveda 10.173.4 | Firmness of sky, earth and mountains in a prayer for the ruler’s stability | The adjective *dhruva* alone cannot identify a pole star. |
| Taittirīya Āraṇyaka 2.19.1 | A stellar Śiśumāra with Viṣṇu at the heart. The tail sequence ends with Abhaya. The address includes beings turning around the figure. | Iyengar reads Abhaya as Dhruva and discusses the commentaries. This fourteen-star figure must be kept distinct from the later 28 nakṣatra placements. |
| Maitrāyaṇīya Upaniṣad, opening discourse | *Dhruvasya pracalanam*, displacement of Dhruva, appears alongside drying seas and collapsing mountains. | Iyengar proposes precession. The larger passage also permits a reading about impermanence and cosmic dissolution. It supplies no angle, observation dates or rate. |
| Vāyu Purāṇa 50.148–150 and 51.6–9 | The hub turns where it is. The passage mentions 30 muhūrtas and describes Dhruva setting other bodies in motion. | The day-and-night context establishes a daily scale. Its precision does not resolve solar versus sidereal time. |
| Brahmāṇḍa Purāṇa 21.94–96 and Matsya Purāṇa 124.74–75 | Parallel presentations of the wheel and daily cycle | Shared textual traditions cannot be counted as independent timing measurements. |
| Viṣṇu Purāṇa 2.8.39–40, 2.9.1–6 and 2.12.24–29 | A turning hub, a chain of support, bonds of wind and an oil press | A mechanism for interconnected turning. No radius for the hub’s journey about a second centre is given. |
| Brahma Purāṇa 22.6, 24–26 | Viṣṇu supports Śiśumāra, which supports Dhruva, which supports the Sun. Viṣṇu resides in the heart. | *Ādhāra* describes support. The passage supplies no Galactocentric coordinates. |
| Bhāgavata Purāṇa 5.22.1–2 and 5.23.1–7 | The potter’s wheel carries moving ants. Celestial bodies turn around Dhruva and Meru and also change their place among stars. | These are motions seen on the sky. The description gives no revolution count of the entire figure about another object. |
| SS 12.43–44, 12.72–73, 13.4 and 14.15 | Two celestial poles, the stellar circle, the instrument axis and a stellar day | The polar direction and any individual star near it must be distinguished. |

Sources and edition notes are grouped under [D1–D4](#d1). These are working readings. The surviving figures belong to different textual settings.

### 11.2 How can the hub turn and remain fixed?

> कुलालचक्रनाभिस्तु यथा तत्रैव वर्त्तते।
> ध्रुवस्तथा हि विज्ञेयस्तत्रैव परिवर्त्तते ॥

In [Vāyu Purāṇa 50.150](https://sa.wikisource.org/wiki/वायुपुराणम्/पूर्वार्धम्/अध्यायः_५०), the wheel’s hub turns *tatraiva*, in that very place. Viṣṇucitta’s gloss on [Viṣṇu Purāṇa 2.8.40](https://vishvasa.github.io/purANam_vaiShNavam/viShNu-purANam/viShNu-chitta-TIkA/mUlam_me/02/08/) makes the point directly. *Dhruvo bhramann api na nābhiṃ tyajati* means that even while turning, Dhruva does not leave the hub.

The direction of action changes between two passages. In 2.9.2 Dhruva turns and sets the luminaries in motion. In 2.12.26 the wind-cords bound to Dhruva turn and cause him to turn, *bhramanto bhrāmayanti tam*. The next verses use an oil press and describe the carrying wind, *pravaha*. This supports a reading of reciprocal motion in the imagery. A physical law of gravity cannot be recovered from these words alone.

A mark at the exact centre of a rotating wheel stays in place. A mark slightly off centre travels a small circle on every turn. Both belong to the same wheel. Seen from Earth, a star at angular distance $\rho$ from the pole completes the same daily turn as a star nearer the equator, but its path on the unit celestial sphere has length $2\pi\sin\rho$. At $\rho=0$ the path shrinks to a point. This explains the observational geometry without assigning a physical spin period to the star.

<a id="bodymap"></a>

### 11.3 Where does Ākāśagaṅgā belong?

The [Bhāgavata 5.23.5](https://vedabase.io/en/library/sb/5/23/5/) places Dhruva at the tip of the coiled figure’s tail, the Seven Sages at its waist, Ajavīthī on its back and Ākāśagaṅgā on its belly. Its phrase *ākāśagaṅgā codarataḥ* is a location within the figure. In 5.23.7 the Sun is on the chest, Nārāyaṇa in the heart, the Moon in the mind and Venus at the navel. Treating the heart, navel, belly and polar hub as one point would erase distinctions in the passage.

The body map below follows [5.23.6](https://vedabase.io/en/library/sb/5/23/6/). Right and left refer to the figure’s own sides. The six named pairs are explicit. The eight rib positions expand the opposing sequences from Mṛgaśīrṣa in reverse order and Maghā in forward order. These are placements of named groups. They do not establish individual modern star identifications.

| Position | Right, northern course | Left, southern course |
|---|---|---|
| Hip | Punarvasu | Puṣya |
| Hind foot | Ārdrā | Āśleṣā |
| Rib 1 | Mṛgaśīrṣa | Maghā |
| Rib 2 | Rohiṇī | Pūrva Phalgunī |
| Rib 3 | Kṛttikā | Uttara Phalgunī |
| Rib 4 | Bharaṇī | Hasta |
| Rib 5 | Aśvinī | Citrā |
| Rib 6 | Revatī | Svātī |
| Rib 7 | Uttara Bhādrapadā | Viśākhā |
| Rib 8 | Pūrva Bhādrapadā | Anurādhā |
| Shoulder | Śatabhiṣaj | Jyeṣṭhā |
| Ear | Dhaniṣṭhā | Mūla |
| Eye | Śravaṇa | Pūrvāṣāḍhā |
| Nostril | Abhijit | Uttarāṣāḍhā |

The figure has 14 positions per side, including Abhijit. Equal 13°20′ sectors divide a circle into 27 parts. Neither construction automatically locates a Galactic centre. The visible Milky Way is an irregular band, so testing signs of mathematical Galactic latitude alone cannot establish what a naked-eye observer saw.

### 11.4 Kāla and the duration of turning

The statement *ākalpāntaṃ paricaṅkramanti* in [Bhāgavata 5.23.3](https://vedabase.io/en/library/sb/5/23/3/) says the bodies keep circulating until the end of the kalpa. The passage describes how long motion continues. Finding the duration of **one** revolution needs a count $n$ of turns over a known interval $\Delta t$, or an angular displacement and elapsed time.

$$
T=\frac{\Delta t}{n}=\frac{360^\circ\,\Delta t}{\Delta\theta}.
$$

For a nonuniform orbit, the angle formula gives a full period only if the average rate is representative of a complete circuit. SS 12.81 gives a travel distance over a kalpa. SS 12.90 concerns the enclosure and the reach of sunlight. None of these passages specifies $n$ for a journey of the hub around Ākāśagaṅgā. Nārāyaṇa’s role as *ādhāra* supplies no missing angle.

### 11.5 Two independent ways to describe a day

In the conventional civil division, $30\times48$ minutes gives 1,440 minutes, or 24 hours. That makes a nominal 15° per hour. For a more precise stellar calculation, use the SS stellar turns $N$ and civil days $D$ from [section 9.1](#kalpa) with a normalized 86,400-second civil day.

$$
T_{\rm SS}=86{,}400\frac{D}{N}
=86{,}400\frac{1{,}577{,}917{,}828}{1{,}582{,}237{,}828}
=86{,}164.101203\ \mathrm{s}.
$$

This gives **23 h 56 min 04.101 s** and $360N/D=360.985603^\circ$ per civil day, or 15.041067° per hour. The conventional modern mean sidereal day is about 86,164.0905 s. The numerical difference is about 0.011 s. The modern mean sidereal day refers to the moving equinox. Rotation relative to an inertial stellar frame has a slightly different definition. The comparison checks numerical scale and does not imply ancient timing accuracy to a hundredth of a second. [D4](#d4) · [M3](#m3)

### 11.6 Precession and the changing pole star

The classical oscillation reading of SS 3.9–10 gives an ayana correction cycle of $4{,}320{,}000/600=7{,}200$ years. The modern P03 general precession rate in longitude at J2000 is 5,028.796195 arcseconds per century. Extending that rate gives

$$
\frac{1{,}296{,}000''}{50.28796195''/\mathrm{yr}}
=25{,}771.575\ \mathrm{yr}.
$$

The latter is a local rate extrapolation. Earth’s axis changes direction approximately around the ecliptic pole, and the precession rate itself changes. No individual star has to trace that path. The two numbers describe different models. [M3](#m3)

For each epoch I computed the mean celestial pole vector $\hat p(t)$ in J2000 axes and propagated each catalogue direction $\hat s(t)$ using linear proper motion in the tangent plane followed by normalization. Angular separation $\rho=\arccos(\hat p\cdot\hat s)$ is the radius of the star’s apparent daily circle.

| Julian epoch | Thuban, α Draconis | Polaris, α Ursae Minoris |
|---|---:|---:|
| 2800 BCE | **0.10°** | 26.42° |
| 2000 BCE | 4.49° | 22.42° |
| 1500 BCE | 7.29° | 19.83° |
| J499, Āryabhaṭa comparison | 18.11° | 9.00° |
| J1423 | 22.82° | 3.85° |
| J2026 | 25.75° | **0.63°** |

The calculation uses astronomical year −2799 for 2800 BCE. The J2026 Polaris circle has a diameter of about 1.26°. Thuban was a much closer polar marker near 2800 BCE. The comparison cannot date a text, uniquely identify its Dhruva or establish continuous use of a single star. It omits nutation, perspective acceleration and binary orbital displacements. The quoted decimals make the calculation auditable. [M3–M5](#m3)

<a id="crossing"></a>

### 11.7 Can solar motion across Chāyāpatha be determined?

There are three separate observables. A terrestrial observer measures a change in solar longitude among the stars, or a change in the Sun’s angular distance from a chosen band. A Galactocentric calculation instead measures the Solar System’s azimuth about the Galactic centre.

**Mean longitude.** Use eastward longitude as positive. The SS counts in [section 9.1](#kalpa) yield the same rate by two routes.

$$
\omega_\lambda=360^\circ\frac{N-D}{D}
=360^\circ\frac{4{,}320{,}000}{1{,}577{,}917{,}828}
=\frac{388{,}800{,}000}{394{,}479{,}457}^\circ
\quad\text{per mean civil day}.
$$

| Quantity | Mean result |
|---|---:|
| Longitude per civil day | 0.985602654589° = 0°59′08.16956″ |
| Longitude per civil hour | 147.840398″ |
| Longitude per stellar day | 0.982911654° |
| Days to cross one equal sector | 13.528102 |
| Days to complete 360° | 365.258756 |

[Bhāgavata 5.22.5](https://vedabase.io/en/library/sb/5/22/5/) gives 2¼ asterism units per solar month. With the 800′ sector of [SS 2.64](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_२), $12\times(9/4)\times800'=21{,}600'=360^\circ$. This cross-check supplies a full angle. The length of the year in days still comes from the SS counts.

If the comparison mark has fixed longitude $\lambda_0$, subtracting it from two unwrapped solar longitudes leaves their difference unchanged. The code checks four origins (0°, 10°, 120°, 270°) at five times (0, 1, 35, 365 and 10,000 days). All twenty differences recover the same mean rate. No particular mark or zero point is established.

**Crossing a band.** Model a thin great circle inclined by $i$ to the ecliptic, with node at longitude $\Omega$. For an ideal mean Sun on the ecliptic choose the sign of the band latitude $b$ so that

$$
\sin b=\sin i\sin(\lambda-\Omega),\qquad
\left|\frac{db}{dt}\right|_{\rm node}=|\omega_\lambda\sin i|.
$$

| Trial inclination | Transverse speed at node, degrees per civil day |
|---:|---:|
| 0° | 0.000000 |
| 30° | 0.492801 |
| 60° | 0.853557 |
| 90° | 0.985603 |

A centred difference at ±0.0001 day reproduces every entry within $10^{-10}$ degree per day. At zero inclination the two circles coincide, so there is no isolated crossing. These inclinations are synthetic controls. The result explains why even an exact longitude rate cannot determine a crossing date without a node, a starting longitude and an epoch. A visible band additionally requires an observational definition of its edges. None of these rates gives the Solar System’s Galactic revolution period.

### 11.8 Other proposed clocks and numerical coincidences

| Proposed connection | Calculation | Interpretation |
|---|---|---|
| Solar apsis | [SS 1.41](#s1) gives 387 turns per kalpa. $B/387=11.162791$ million years. | The moving reference is the solar *mandocca*, an apsidal parameter. |
| Seven Sages | [Bṛhat Saṃhitā 13](https://sa.wikisource.org/wiki/बृहत्संहिता/अध्यायः_१३) gives 100 years per station. Using 27 stations gives 2,700 years and a uniform interpolation of 8′ per year. | A counting scheme. No measured motion of the whole Śiśumāra follows. |
| Joint return of the Saptarṣi and ayana counts | $\operatorname{lcm}(2{,}700,7{,}200)=21{,}600$ years if they share a year unit. | Eight of the former and three of the latter. The same number of arcminutes per circle does not convert years into angles. |
| Traditional ayana oscillation | For ±27° the total absolute travel is 108° per return. $600\times108^\circ=64{,}800^\circ=3{,}888{,}000'=233{,}280{,}000''$. | The last number counts **arcseconds of accumulated travel**. The signed displacement after complete oscillations is zero. An identification with the same number of years needs an independent conversion. |
| Ideal precession | At 50″/year one turn takes 25,920 years. $233{,}280{,}000/25{,}920=9{,}000$. | Using 26,000 gives 8,972.31 turns. Holding the J2000 longitude rate fixed gives 9,051.83. These are numerical sensitivity tests over nominal years. No constant rate is valid over this entire interval. |

Even under the ideal 25,920-year assumption, $3M/25{,}920=500$. Any multiple of three mahāyugas therefore gives an integer count. The match cannot select 54 uniquely. Similarly $54M/7{,}200=32{,}400$ follows from the choice of 600 oscillations per mahāyuga.

<a id="orbits"></a>

## 12. How fast do the Sun and the two pole-star candidates move?

**The closest numerical match changes when the orbit is allowed to change radius.** Polaris’s present rate would give 230.81 million years if held constant. In the representative model below, the same initial position and velocity give about 204.38 million years for the next 360° of Galactic azimuth. Neither value comes from a yuga count.

### 12.1 Which clock is being measured?

| Phenomenon | Period or timescale | Evidence |
|---|---:|---|
| Apparent daily circle about the pole | 23 h 56 min 04.101 s | SS count ratio under the adopted civil-day normalization |
| Physical axial rotation of Polaris Aa | 100.29 ± 0.19 days | Magnetic modulation inferred from five years of monitoring by Barron, Wade and Folsom (2026) |
| Orbit of Polaris Aa and Ab about their shared centre of mass | About 29.4 years | Astrometric and spectroscopic orbit, Evans et al. (2024) |
| Earth’s axial precession | About 25,772 years | J2000 general precession rate extrapolation |
| Galactic travel of each stellar system | Hundreds of millions of years | Depends on position, velocity and gravitational model |

The magnetic study also gives an equatorial rotation speed of 23.3 ± 0.2 km/s. The 100-day spin and the 29-year orbit describe the modern stellar system. They cannot be transferred to the Vedic figure by name alone. [M4](#m4)

### 12.2 Inputs and coordinate transformation

In this section one Myr is a million Julian years, kpc means kiloparsec and mas means milliarcsecond. The VERA and VLBA analysis gives an apparent angular motion along Galactic longitude of $-6.391\pm0.005$ mas/year for Sagittarius A*. Assuming the source is stationary at the Galactic centre, its reflex motion gives the magnitude of the Sun’s present angular speed. The negative sign describes the apparent direction of the source. [M6](#m6)

$$
T_{\rm rate,\odot}=\frac{1{,}296{,}000{,}000\ \mathrm{mas}}{6.391\ \mathrm{mas/yr}}
\simeq202.79\ \mathrm{Myr}.
$$

The proper motion already contains the Sun’s tangential motion relative to the local circular orbit. Adding that velocity again would double-count it.

| Quantity | Adopted value | Use |
|---|---:|---|
| Sun’s distance from the Galactic centre $R_0$ | 8.277 kpc | GRAVITY stellar-orbit fit |
| Solar velocity toward the centre $U_0$ | 11.1 km/s | Planar initial state |
| Solar azimuthal speed $V_0$ | $4.74047\times6.391\times8.277=250.763$ km/s | Total azimuthal motion |
| Solar peculiar azimuthal speed | 12.24 km/s | One estimate of the local circular speed, $250.763-12.24=238.523$ km/s |

| Input | Polaris | Thuban |
|---|---:|---:|
| Distance from the Sun, pc | 136.90 | 87.07 |
| Proper motion in right ascension including $\cos\delta$, mas/yr | +40.81 | −56.351 |
| Proper motion in declination, mas/yr | −15.23 | +12.329 |
| Heliocentric radial velocity, km/s | −16.42 | −6.10 |

For Polaris the pole table uses the earlier long-baseline proper motion (+41.50, −16.73) mas/yr. The Galactic calculation uses Wielen et al.’s preferred centre-of-mass solution for the close pair and the later distance anchored to Polaris B. This combination is a reconstruction across published datasets. For Thuban I adopted the binary’s dynamical distance and catalogue motion. The systemic radial velocity and astrometry are less secure. The code lists the coordinates and both proper-motion conventions. [M4](#m4) · [M5](#m5) · [M6](#m6)

The calculation converts the two angular proper motions into transverse velocities with $v=4.74047\,d_{\rm kpc}\mu_{\rm mas/yr}$. It rotates the positions and velocities into Galactic axes. In the plane, let $x$ point from the Sun toward the Galactic centre and $y$ along Galactic rotation. The Sun-centred velocity components are $U,V$. Set

$$
X=R_0-x,\quad Y=y,\quad v_X=-U_0-U,\quad v_Y=V_0+V.
$$

$$
R=\sqrt{X^2+Y^2},\quad v_R=\frac{Xv_X+Yv_Y}{R},\quad
v_\phi=\frac{Xv_Y-Yv_X}{R}.
$$

This treats the conventional Galactic axes as aligned with the adopted centre and neglects the Sun’s vertical offset. Positive $v_R$ means outward. With $R$ in kpc and $v_\phi$ in km/s the present-rate equivalent is $2\pi R(977.79222)/v_\phi$ Myr.

| Object | $R$ (kpc) | $v_R$ (km/s) | $v_\phi$ (km/s) | Present-rate equivalent (Myr) |
|---|---:|---:|---:|---:|
| Sun | 8.277 | −11.10 | 250.76 | 202.79 |
| Polaris | 8.345 | +6.58 | 222.12 | **230.81** |
| Thuban | 8.296 | +9.09 | 234.85 | 217.03 |

Polaris gives $2\pi(8.344881)(977.79222)/222.12393=230.8082$ Myr. This is 2.4718 Myr or 1.06% below 233.28 Myr. That comparison was made after the kinematic calculation. Different angular speeds for the Sun and these two stars rule out using them as points of a single rigidly rotating Galactic wheel.

### 12.3 Letting the orbit change radius

I tested a simple planar, axisymmetric potential with constant circular speed $v_c$ at all radii. Its potential per unit mass is $\Phi(R)=v_c^2\ln(R/R_0)$. Each particle conserves its specific angular momentum $L_z=Rv_\phi$.

$$
\ddot R=\frac{L_z^2}{R^3}-\frac{v_c^2}{R},\qquad
\dot\phi=\frac{L_z}{R^2}.
$$

I measured the first crossing of $2\pi$ in accumulated azimuth and the time to $20\pi$ divided by ten. A 360° advance can leave a star at a different radius. The ten-turn run tests the mathematical model over a long interval. It makes no assumption that a star remains in its present evolutionary phase for that long.

**Model results in millions of years.** Each cell gives the first 360° time followed by the mean per turn over ten turns. Values are shown to one decimal place so the comparison stays readable.

| Assumed $v_c$ (km/s) | Sun, first / mean | Polaris, first / mean | Thuban, first / mean |
|---|---:|---:|---:|
| 230 | 237.2 / 242.8 | 218.3 / 215.8 | 228.7 / 226.5 |
| 235 | 227.1 / 231.8 | 209.9 / 207.2 | 219.4 / 217.0 |
| 238.523 | **220.5 / 224.7** | **204.4 / 201.5** | **213.4 / 210.7** |
| 240 | 217.9 / 221.8 | 202.2 / 199.2 | 210.9 / 208.2 |

The 238.523 km/s row follows from the selected solar inputs. The others vary only the assumed force law while holding the initial state fixed. Published estimates of the circular speed give context for this sensitivity test [M6](#m6). The rows form a set of scenarios. They carry no probability weights or statistical confidence level.

In the representative model, Polaris moves between about 7.24 and 8.37 kpc. It starts near the outer part of its path. As $R$ decreases, $L_z/R^2$ increases. That explains why the first turn takes less time than the constant-rate estimate. The Sun spans 8.20–9.26 kpc in this model and shows the opposite effect.

### 12.4 Numerical controls and interpretation

- **Time step.** I repeated all twelve integrations with 20,000-year and 5,000-year steps. The first crossing times agreed within 0.021 Myr and the ten-turn averages within 0.0021 Myr. Each crossing is recorded at the end of its time step. The extra digits in the code check the arithmetic.
- **Thuban.** In a separate test at 238.53 km/s, distances of 79.9, 87.07 and 93 pc combined with radial velocities of −6.1 and −13 km/s gave first turns between 209.6 and 213.6 Myr. These six combinations test input sensitivity. The alternate velocity is a trial value.
- **Physical scope.** The planar calculation omits vertical coupling, the Galactic bar, spiral structure, perturbations and changes to the potential. It cannot supply a precise historical orbit. Neither 238.523 nor any other test speed was selected to reproduce a yuga number.
- **What would support a fixed period?** A text would need an identifiable centre, a body or figure moving about it and an angular displacement over a specified time, or a count of full turns. A modern determination would need an orbit model with uncertainty propagation. Present-rate extrapolation alone gives a different answer for each star.

The 233.28 Myr hypothesis remains an arithmetic proposal. The Sun’s sensitivity range happens to contain the proposed value, while the two pole-star examples have different rates. The texts place Ākāśagaṅgā within the image of Śiśumāra. The calculations do not justify treating Brahmāṇḍa as a measured Milky Way disk or using 54 mahāyugas to set a Kali epoch, longitude zero or correction constant.

<a id="shared"></a>

### 12.5 Can the same orbit satisfy both the half-turn and full-turn tests?

A mean period near 233.28 Myr can hide a mismatch halfway around the orbit. This test asks whether a **single starting instant** produces both 180° after 27 mahāyugas and 360° after 54. The interval is imposed as a hypothesis. The force law and initial velocities are independent inputs.

The earlier fieldbook used the circular speeds in [Feng et al., Table 1](https://arxiv.org/pdf/2512.21780#page=5), linearly interpolated in radius. To reproduce that test I retained its starting radius 8.2759 kpc, azimuthal velocity 250.73 km/s and radial velocity −11.1 km/s. These inputs differ slightly from section 12.2. Section 12.3 uses a constant circular speed and reports a ten-turn average. Here the curve changes with radius, and the mean period comes from the azimuthal advance between successive pericentres.

Use $H_J=27D/(365.25\times10^6)=116.642796$ million Julian years and $2H_J=233.285593$ million Julian years from [section 9.10](#years). The trial durations define when to read the angle. Angles accumulate beyond 360° so an overshoot is visible.

| Direction from the adopted present state | Angle at $H_J$ | Angle at $2H_J$ | Time to 180° (Myr) | Time to 360° (Myr) |
|---|---:|---:|---:|---:|
| Past, positive distance swept | 171.266° | 362.550° | 122.408 | 231.444 |
| Future | 180.512° | 370.975° | 116.266 | 226.279 |

The forward half-turn misses by only 0.512°, but the full-turn error reaches 10.975°. To check whether a different starting phase resolves both, sample 4,096 evenly spaced starting times over one radial cycle. Define $\Delta\phi(t,h)=\phi(t+h)-\phi(t)$ in degrees. Minimize the larger absolute error, refining the best grid point locally.

$$
E(t)=\max\bigl(|\Delta\phi(t,H_J)-180^\circ|,\
|\Delta\phi(t,2H_J)-360^\circ|\bigr).
$$

| Trial | Mean azimuthal period (Myr) | Best offset (Myr) | Error at 27 | Error at 54 |
|---|---:|---:|---:|---:|
| Interpolated curve, adopted initial state | 232.405 | 98.684 | +5.611° | −5.611° |
| Same curve, 8.275 kpc and 250.2 km/s | 231.618 | 95.466 | +4.949° | −4.949° |
| Constant 236.8 km/s, adopted initial state | 228.369 | 67.389 | +1.919° | −1.919° |

In the first run the radial cycle lasts 177.803 Myr. The half-turn sweeps span 168.543°–191.812° and the full-turn sweeps 350.961°–372.894°. Each range contains its target, yet the two targets require different starting phases. The 232.405 Myr mean is about 0.38% below the converted period. The best common starting time still leaves about 5.61° of error.

[The independent implementation](#phasecode) repeats the three forward tests at steps of 0.010 and 0.005 Myr and checks the earlier numerical results within 0.001 Myr and 0.001°. The offset is a position in a model’s radial cycle. It has no calendar significance. Uncertainty in the Galaxy’s history is much larger than the numerical step error. Neither a rounded ratio of 19 nor the 54-mahāyuga hypothesis has been independently established by these comparisons.

<a id="findings"></a>

## 13. Findings and remaining historical questions

| Question | Finding | Strength of support |
|---|---|---|
| Is equal mean travel a historical rule? | Yes. The texts tie different angular rates to the sizes of the circuits. | Direct textual evidence |
| Why adopt it? | It explains angular differences through path lengths and permits distances to be tabulated from revolution counts. The wind-and-lag account supplies one historical mechanism. | Demonstrable consequence and documented commentary |
| Is the factor 60 explicit? | Yes. It is stated as a circumference ratio and as a travel time. | Direct textual evidence |
| Can the common-speed rule alone yield 60? | No. Every positive trial ratio leaves the planetary mean longitudes unchanged. | Algebraic result |
| Does a commentary explain the choice? | Yes. Raṅganātha supplies a nominal 1′ rate and simplifies the solar rate to 60′. | Explicit later rationale |
| Does a 1′ daily rate yield exactly sixty precise SS years? | It gives 59.136159 SS solar years. | Numerical result |
| Does a Vedic or Jovian cycle explain its historical origin? | The calendar offers a plausible numerical parallel. The passages examined supply no bridge to the orbital ratio. | Open historical question |
| Was the ratio observed? | A reflection method is described, but the reviewed passage supplies no measured data from which to recover 60. | Proposed observation only |
| Is 72 million an independent astronomical period? | Here it counts stellar-circumference lengths in one kalpa of common travel. | Derived dimensionless ratio |
| Does the literal Milky Way identification survive a common distance calibration? | No. The Earth, Sun and stellar scales fail to agree simultaneously. | Quantitative inconsistency |
| Does a kalpa give Earth’s geological age? | The estimates differ by 220 million years and measure different things. | Textual and geological comparison |
| What turns with Dhruva? | The luminaries and their wind-cords participate in a turning system. Viṣṇucitta keeps Dhruva at the hub. | Text and commentary |
| Does Śiśumāra contain Ākāśagaṅgā? | The Bhāgavata locates it on the belly. No orbital centre or speed follows from that placement. | Explicit location, limited interpretation |
| Does one star define Dhruva across epochs? | Thuban and Polaris occupy the polar region at different times. | Computed positions, historical identity open |
| Does the 230.81 Myr result establish a period? | It extrapolates Polaris’s current angular velocity. The integrated first turn changes to 202–218 Myr across the tested scenarios. | Model-dependent |
| Can 54 mahāyugas be derived independently here? | The elapsed 27 cycles are textual. The angle of 180° remains an added premise. | Unconfirmed hypothesis |

The six additions can be checked independently of the proposed identification.

| Test | Result | Where the result comes from |
|---|---|---|
| Heavenly river | The textual parallels describe a luminous path and its place on the figure. No measured Galactic radius or rate follows. | [Textual evidence](#terms) |
| One scaled second | 100,000 nominal years when the day and night occupy 24 hours. | [Clock convention](#clock) |
| One lakh light-years | Light in vacuum covers that distance in one lakh Julian years. The chosen 100,000 ly diameter is approximate. | [Unit test](#lakh) |
| Outer radius | 68,310.03 ly only on the one-AU scale. This gives a diameter 36.62% above the benchmark. | [Distance comparison](#lakh) |
| Exactly 19 turns | The implied period falls 5.911579 Myr short of 54 mahāyugas. | [Ratio test](#ratio19) |
| 225, 230 and 250 Myr | The 27-mahāyuga arc runs from 167.962° to 186.624°. A half-turn falls inside that range. | [Trial periods](#choices) · [Nonuniform check](#shared) |

The most useful new historical evidence would be an early explanation predating Raṅganātha that specifies the stellar rate or connects the astronomical rule to a calendar cycle. A surviving observation record would need a named star, a baseline, observing conditions, measured angles and an independent solar scale. Neither kind of evidence is supplied by the numerical identities themselves.

<a id="code"></a>

## 14. Reproducible Python calculations

### 14.1 Classical circuits and distance calibrations

Copy the block into `bhakaksha.py` and run `python3 bhakaksha.py` using Python 3.9 or later. No packages or downloads are required. Integer and rational arithmetic preserve the astronomical counts and fractional yojanas. The trigonometric and modern distance comparisons use floating point. The many displayed decimals are useful for checking arithmetic and do not indicate the precision of historical observations.

The script prints the three traditions separately. Its assertions check the common travel, stellar values, twelve-yojana rounding difference, time hierarchy, calendar identities and outer-scale calculation. A failed assertion stops the run.

```python
from fractions import Fraction as F
from math import pi, sqrt, lcm, isclose, asin, degrees
from decimal import Decimal

# Years, civil days, lunar turns, lunar circuit, Jupiter turns, Saturn turns.
systems = {
    "Aryabhata": (4320000, 1577917500, 57753336, 216000, 364224, 146564),
    "SS": (4320000, 1577917828, 57753336, 324000, 364220, 146568),
    "BSS": (4320000000, 1577916450000, 57753300000, 324000, 364226455, 146567298)
}
def show(*items):
    def fmt(x):
        if isinstance(x, F):
            x = Decimal(x.numerator) / Decimal(x.denominator)
        return f"{x:,.10f}" if isinstance(x, (Decimal, float)) else x
    print(*(fmt(x) for x in items))

for name, (Y, D, M, L, J, S) in systems.items():
    K = M * L
    sun, v = F(K, Y), F(K, D)
    star = 60 * sun
    show(name, "period travel K, Sun, stars, daily travel", K, sun, star, v)
    show("year, solar arcmin/day, implied stellar arcmin/day",
         F(D,Y), F(21600*Y,D), F(360*Y,D))
    show("5 Jupiter, 2 Saturn, 3 synodic", F(5*Y,J), F(2*Y,S), F(3*Y,J-S))
    for t in (59, 60):
        j = 360*(F(t*J,Y)-5)
        s = 360*(F(t*S,Y)-2)
        show(t, "years, residuals in degrees", j, s, j-s)
    outer = K*1000 if name == "SS" else K
    show("outer circuit, outer/star", outer, outer/star)
    assert K / star == F(Y,60)
    assert star == {"Aryabhata":173260008, "SS":259890012, "BSS":259889850}[name]
    if name == "SS":
        CS = sun
        B = K * 1000
        for body, n in [("Moon",M), ("Sun",Y), ("Mars",2296832),
                        ("Jupiter",J), ("Saturn",S)]:
            C, T = F(K,n), F(D,n)
            assert C/T == v
            show(body, "days, circuit, degrees/day", T, C, F(360*n,D))
        for n in (17937060, 7022376, 488203, -232238):
            show("auxiliary turns, days, circuit", n, F(D,abs(n)), F(K,abs(n)))
        for k in (30,45,59,60,61,90):
            show(k, "stellar circuit, parallax in arcsec", k*CS, 800*1296000/(k*CS))
        p = F(800*1296000,1)/CS
        show("parallax gaps", p/59-p/60, p/60-p/61)
        show("exact stellar parallax in arcsec", degrees(asin(2*pi*800/star))*3600)
        for C in (L,CS,star):
            show("horizontal parallax in arcsec", F(800*1296000,1)/C)
        show("1 arcmin/day circuit in years", F(21600*Y,D))
        show("rounding excess percent", 100*(F(D,360*Y)-1))
        show("60 years in days", F(60*D,Y))
        show("circuit for 1 arcmin/day", v*21600)
        show("extra days, extra yojanas", 60*F(D,Y)-21600, star-v*21600)
        assert star == 259890012 and CS == F(43315002,10)
        assert star - 60*4331500 == 12
        assert B == 18712080864000000 and B/star == 72000000

maha = 12000 * 360
kalpa = 14*71*maha + 15*maha*4//10
assert kalpa == 1000*maha == 4320000000
assert 1582237828 - 1577917828 == maha
assert B == kalpa*CS
for share in (4,3,2,1):
    show("yuga years, blocks", share*maha//10, share*maha//600)
show("reigns, transitions",14*71*maha,15*maha*4//10)
assert 14*71*72000+15*28800 == 72000000
assert lcm(5,12) == lcm(5,12,30) == 60
assert 5*366 == 1830 and 67-5 == 62 and 1830+5 == 1835
show("wheel angles", *(180/(pi*r) for r in (1,2,5,10,60)))
au = 149597870.7
ly = F(299792458, 1000) * 86400 * F(36525,100)
yojana = 12756 / 1600
show("km per yojana, km per light-year", yojana, ly)
show("Earth calibration, solar orbit radius in km, AU scale factor",
     CS*yojana/(2*sqrt(10)), au/(CS*yojana/(2*sqrt(10))))
show("diameters in ly, Earth with sqrt(10), Earth with pi, solar with AU",
     B*yojana/sqrt(10)/ly, B*yojana/pi/ly, 2*kalpa*au/ly)
show("assumed 100000 ly disk, stellar radius in AU", 50000/72000000*ly/au)
show("Proxima ratio", 4.24*72000000/50000)
show("54 mahayugas, in 60-year blocks, fraction of kalpa",
     54*maha,54*maha//60,F(54*maha,kalpa))
assert isclose(2*kalpa*au/ly, 136620.064, abs_tol=0.001)
```

<a id="orbit-code"></a>

### 14.2 Pole positions and Galactic motion

Run this second Python 3.9+ block independently. It checks the elapsed creation count, reproduces the pole and orbit tables, repeats the time-step tests and calculates the conditional kalpa remainders. The pole vectors are computed from [M3](#m3). The three-dimensional velocities are projected onto the Galactic plane before integration. The final 54-mahāyuga comparison cannot influence the preceding dynamics.

```python
from math import sin, cos, acos, atan2, hypot, pi, radians, degrees, sqrt
from fractions import Fraction as F

N, D = 1582237828, 1577917828
M = N-D
assert M == 4320000
print("SS seconds, degrees per civil day", 86400*D/N, 360*N/D)
print("J2000 rate-equivalent years", 1296000/50.28796195)
age = (6*71+27)*M + 8*1728000 - 17064000
assert age == 1953720000
print("Earth minus kalpa, fraction of Earth age",4540000000-1000*M,1-1000*M/4540000000)

# Long-term mean north pole in the J2000 frame. Each row can be
# regenerated with erfa.ltpequ(year) using the optional pyerfa package.
poles = {
    -2799: (-0.37147599168, -0.22403928815, 0.90100609597),
    -1999: (-0.33306878955, -0.16102264605, 0.92905160723),
    -1499: (-0.30269838941, -0.12554047365, 0.94478213072),
    499: (-0.14307941557, -0.02423257994, 0.9894145051),
    1423: (-0.05594933598, -0.00361176903, 0.99842707642),
    2026: (0.00252615729, -0.00000737615, 0.99999680923),
}
def basis(ra,dec):
    a,b = radians(ra),radians(dec)
    return ((cos(a)*cos(b),sin(a)*cos(b),sin(b)),
            (-sin(a),cos(a),0),(-cos(a)*sin(b),-sin(a)*sin(b),cos(b)))

def angle(year,ra,dec,pmra,pmdec):
    dt = (year-2000)*pi/648000000  # years times radians per mas
    star = [x+dt*(pmra*y+pmdec*z) for x,y,z in zip(*basis(ra,dec))]
    pole = poles[year]
    dot = sum(x*y for x,y in zip(star,pole))/(hypot(*star)*hypot(*pole))
    return degrees(acos(max(-1,min(1,dot))))

for year in poles:
    print(year,angle(year,211.097323,64.375869,-56.351,12.329),
          angle(year,37.954561,89.264109,41.50,-16.73))

# RA, Dec (deg), distance (pc), mu_alpha*, mu_delta (mas/yr), RV (km/s)
stars = {"Sun":(0,0,0,0,0,0),
         "Polaris":(37.953525,89.26410,136.90,40.81,-15.23,-16.42),
         "Thuban":(211.0973,64.37587,87.07,-56.351,12.329,-6.1)}
G = ((-.0548755604,-.8734370902,-.4838350155),
     ( .4941094279,-.4448296300, .7469822445),
     (-.8676661490,-.1980763734, .4559837762))
def gal(v):
    return [sum(a*b for a,b in zip(row,v)) for row in G]

R0, mu, U0 = 8.277, 6.391, 11.1
V0 = 4.74047*mu*R0
K = 977.79222168  # Myr per kpc/(km/s)
def state(ra,dec,d,p,q,rv):
    r,e,n = basis(ra,dec)
    x,y,z = gal([d*a/1000 for a in r])
    U,V,W = gal([rv*a+4.74047*d/1000*(p*b+q*c)
                 for a,b,c in zip(r,e,n)])
    X,Y = R0-x,y
    vx,vy = -U0-U,V0+V
    R = hypot(X,Y)
    return R,(X*vx+Y*vy)/R,(X*vy-Y*vx)/R

def orbit(initial,vc,dt):
    # Half kick, radial drift with angle update, half kick.
    R,vr,vt = initial
    L = R*vt
    def accel(r):
        return ((L/r)**2-vc**2)/r
    phi = t = 0.0
    h = dt/K
    first = None
    lo = hi = R
    while phi < 20*pi:
        last = R
        vr += h*accel(R)/2
        R += h*vr
        vr += h*accel(R)/2
        t += dt
        phi += h*L/(R*last)
        if first is None and phi >= 2*pi:
            first = t
        lo,hi = min(lo,R),max(hi,R)
    return first,t/10,lo,hi

# No yuga duration or proposed period enters the orbital calculation.
for name,args in stars.items():
    R,vr,vt = initial = state(*args)
    equiv = 2*pi*K*R/vt
    print(name,"R, radial speed, azimuthal speed, rate-equivalent",*initial,equiv)
    for vc in (230,235,238.52284,240):
        coarse = orbit(initial,vc,0.020)
        fine = orbit(initial,vc,0.005)
        assert abs(coarse[0]-fine[0]) < 0.021
        assert abs(coarse[1]-fine[1]) < 0.0021
        print(vc,"first, mean of ten, Rmin, Rmax",*fine)
for d in (79.9,87.07,93.0):
    for rv in (-6.1,-13.0):
        test = state(211.0973,64.37587,d,-56.351,12.329,rv)
        print("Thuban sensitivity",d,rv,orbit(test,238.53,0.020)[0])

# Only now impose the candidate angle to test its consequences.
T = 54*M
print("years per arcminute and arcsecond", T//21600,T//1296000)
for days in (1,2,27):
    turns = F(days*1000*M,T)
    print(days,turns,360*(turns%1))
assert F(2000,54)%1 == F(1,27)
assert 27*1000*M == 500*T
```

<a id="clockcode"></a>

### 14.3 Clock, 19-turn, length and solar crossing tests

Run this block independently. Its variable B is a **time** in years, local to this block. The body of section 9 uses the same convention. In section 14.1 the local variable B instead stores a distance in yojanas. Exact fractions are retained until printing or trigonometric evaluation.

```python
from fractions import Fraction as F
from math import radians, degrees, sin, asin, pi, isclose, lcm

M, D = 4_320_000, 1_577_917_828
B = 1000*M  # years per kalpa, not a length
H = 27*M
clock = F(2*B,86400)
assert clock == 100000 and H/B == 0.027
def stamp(t):
    minutes,seconds = divmod(t/clock,60)
    hours,minutes = divmod(minutes,60)
    return f"{hours:02}:{minutes:02}:{float(seconds):06.3f}"

for y in [M, H, 2*H, B, 2*B, 4540000000, 13800000000]:
    print(y,stamp(y))
print("month, year, half-lifespan and life",*[2*B*i for i in (30,360,18000,36000)])
exact19 = F(B,19)
for t in [225000000,exact19,230000000,2*H,250000000]:
    n,ang,arc = F(B,t),F(360*H,t),21600*clock/t
    assert ang == n*F(360*27,1000)
    print(stamp(t), "Myr, H angle, error, turns/day, turns/day+night, arcmin/lakh, yr/deg, yr/radian")
    print(*(round(float(x),9) for x in (F(t,10**6),ang,ang-180,n,2*n,arc,F(t,360),t/(2*pi))))
    print("remaining angle, mas/year",float(360*(n%1)),float(F(1296000000,t)))
assert F(360*H,230000000) == F(360*11664,23000)
assert 19*(2*H)-B == 112320000 and F(2*H,exact19)==F(1026,1000)
assert (2*H-230000000)/clock==F(164,5)
for t in (230000000,2*H):
    print("fraction, percent, rad, degrees per scaled second",clock/t,
          float(100*clock/t),float(2*pi*clock/t),float(360*clock/t))
print("durations and angles",[(M*j//10,(M*j//10)/clock,40*j) for j in (4,3,2,1)])
assert F(B,2*H)==F(500,27) and F(360*H,exact19)==F(4617,25)
assert 19*2*H-B == 26*M == 112320000
assert F(B,86400)==50000 and (2*B)/clock==86400
assert F(2*H,exact19)-1==F(26,1000)
assert F(54*M,360*60*60)==180
print("difference, seconds, percent relative to 54",float(2*H-exact19),
      float((2*H-exact19)/clock),float(100*(2*H-exact19)/(2*H)))
print("19 turns over daylight and night, Myr",float(2*exact19/10**6))
print("54 M in Julian years, mas/year",54*D/365.25,1296000000/(54*D/365.25))
assert 2*H-exact19 == F(26*M,19)
assert 15*1728000==6*M and 9*6*M==54*M
assert 10*B+9*B==19*B and F(19*B,2*H)==F(9500,27)
print("half turn minus H at 19",float(exact19/2-H))
print("angle difference at 54M under 19 turns",float(360*(F(2*H,exact19)-1)))
assert F(2*H,360)==648000 and 2*H//7200==32400
print("precession turns",*[2*H/t for t in (25920,26000,1296000/50.28796195)])
print("SS year in Julian years, 54 M in Julian Myr",D/M/365.25,54*D/365.25/1e6)
print("100k model years in Julian years",clock*D/M/F(1461,4))
assert lcm(2700,7200)==21600

au,ly = 149597870.7,299792.458*86400*365.25
r = B*au/ly
print("outer radius, diameter, percent excess",r,2*r,100*(2*r/100000-1))
print("light crossing times in scaled seconds",r/clock,2*r/clock)
assert F(100000,1)/clock == 1
for disk in (80000,100000,120000):
    print("diameter, scaled light-travel seconds",disk,float(disk/clock))
print("light speed fraction to cover disk or outer diameter in 100k yr",1,2*r/100000)
print("solar, stellar and outer radii for a forced 100k ly diameter",50000/r,60*50000/r,50000)
for pc_ly in (4.24,4.25):
    print("Proxima example in AU and multiples of 60 AU",pc_ly*ly/au,pc_ly*ly/au/60)
for v in (299792.458,220,230,250.76284):
    print(v,"km/s for a lakh of Julian years -> ly",v/299792.458*100000)
assert isclose(ly/au,63241.077,abs_tol=0.001)
print("mean speed needed for a 100k ly diameter in one kalpa, km/s",100000/B*299792.458)

omega = F(360*M,D)
assert omega == 360*(F(D+M,D)-1)
assert F(9,4)*12*F(800,60)==360
print("degrees/day, arcsec/day, arcsec/hour, degrees/stellar day, days/sector",
      *map(float,(omega,omega*3600,omega*150,F(360*M,D+M),F(800,60)/omega)))
for zero in (0,10,120,270):
    for t in (0,1,35,365,10000):
        assert ((t+1)*omega-zero)-(t*omega-zero)==omega
for inc in (0,30,60,90):
    h=0.0001
    s=sin(radians(inc))
    def lat(t):
        return degrees(asin(s*sin(radians(t*float(omega)))))
    approx=(lat(h)-lat(-h))/(2*h)
    assert abs(approx-s*float(omega))<1e-10
    print("inclination, analytic and numerical rates",inc,s*float(omega),approx)
assert 600*108*3600 == 233280000
assert 3*M/25920 == 500
assert 27*100==2700 and 21600/2700==8
assert 1_296_000/F(50)==25920
assert 19*2*H == 1026*M
assert 9*6*M == 233280000
print("SS solar apsidal period in years",B/387)
```

<a id="phasecode"></a>

### 14.4 Shared starting phase for a nonuniform Galactic orbit

This independent standard-library implementation uses a radial leapfrog update, linearly interpolated event times and unwrapped azimuth. The speed knots and model choices are listed in [section 12.5](#shared) and the code below. The present-day backwards run reverses the radial speed and reports the magnitude of the angle travelled. Assertions test numerical reproduction of the prior fieldbook results. They cannot validate the underlying gravitational model.

```python
from math import pi,degrees
from bisect import bisect_right

# Table 1, Feng et al. Distances in kpc and circular speeds in km/s.
rs = [6.58,7.49,8.48,9.50,10.52,11.42,12.50,13.50,14.46,15.21,15.88,17.58]
vs = [242.92,239.31,236.54,232.36,229.97,233.57,233.38,237.05,237.11,237,231.03,224.03]
k = 31557600e6/3.0856775814913673e16
H = 27*1577917828/365.25/1e6

def interp(xs,ys,x):
    assert xs[0] <= x <= xs[-1]
    j = min(bisect_right(xs,x),len(xs)-1)
    i = j-1
    return ys[i]+(x-xs[i])*(ys[j]-ys[i])/(xs[j]-xs[i])

def run(r0,vt,flat=False,past=False,h=.005):
    L = r0*vt*k
    r,v = r0, (11.1 if past else -11.1)*k
    times,angles,mins = [0.],[0.],[]
    def acc(r):
        vc = 236.8 if flat else interp(rs,vs,r)
        return (L*L/r**2-(vc*k)**2)/r
    for j in range(round(550/h)):
        old,oldv = r,v
        v += h*acc(r)/2
        r += h*v
        v += h*acc(r)/2
        if oldv < 0 <= v:
            mins.append(j*h-h*oldv/(v-oldv))
        times.append((j+1)*h)
        angles.append(angles[-1]+degrees(h*L/(old*r)))
    def phi(t):
        return interp(times,angles,t)
    a,b = mins[:2]
    radial = b-a
    mean = 360*radial/(phi(b)-phi(a))
    print("past" if past else "future",phi(H),phi(2*H),
          *(interp(angles,times,x) for x in (180,360)),mean)
    if past:
        return
    def err(t):
        return phi(t+H)-phi(t)-180,phi(t+2*H)-phi(t)-360
    def score(t):
        return max(map(abs,err(t)))
    step = radial/4096
    samples = [i*step for i in range(4096)]
    e1,e2 = zip(*(err(t) for t in samples))
    print("ranges",180+min(e1),180+max(e1),360+min(e2),360+max(e2))
    best = min(samples,key=score)
    lo,hi = max(0,best-step),best+step
    for _ in range(60):
        u,v = (2*lo+hi)/3,(lo+2*hi)/3
        if score(u)<score(v):
            hi=v
        else:
            lo=u
    print("offset and errors",lo,*err(lo))
    return mean,score(lo)

for r,v,flat,target,bound in [(8.2759,250.73,False,232.405,5.611),
                              (8.275,250.2,False,231.618,4.949),
                              (8.2759,250.73,True,228.369,1.919)]:
    for h in (.01,.005):
        m,e = run(r,v,flat,h=h)
        assert abs(m-target)<.001 and abs(e-bound)<.001
run(8.2759,250.73,past=True)
```

<a id="sources"></a>

## 15. Sources and textual notes

The references distinguish base verses, commentary, translations and modern interpretation. Section and verse numbers are the primary locators because PDF viewers sometimes count covers differently. The Sanskrit readings are drawn from published editions and accessible transcriptions. This note does not claim a fresh collation of manuscripts.

### Sūrya Siddhānta and Raṅganātha

<a id="s1"></a>

**S1.** [Sūrya Siddhānta, chapter 1, Sanskrit](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१). See 1.13–24 for the time units and creation interval, 1.45–47 for the elapsed count, 1.25–28 for equal lag and angular division, 1.29–40 for revolution and day counts, 1.55 for Jupiter and 1.59 for Earth.

<a id="s2"></a>

**S2.** [Sūrya Siddhānta, chapter 12, Sanskrit](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१२). See 12.29–32 and 12.75–90. Read the Sanskrit number words beside the printed figures. In particular, the parenthetical digits in the web transcription at 12.85 and 12.89 are unreliable. The lunar and stellar values used here follow the numerical rules and the translation in S3.

<a id="s3"></a>

**S3.** Ebenezer Burgess, [*Translation of the Sûrya-Siddhânta*, chapter 12 with notes](https://classicalastrologer.com/wp-content/uploads/2018/04/surya_siddhanta_english.pdf#page=346). See 12.80–90 for the circuits, especially 324,000 for the Moon and 259,890,012 for the stars. The notes are distinct from the translated verses.

<a id="r1"></a>

**R1.** Raṅganātha, [*Gūḍhārthaprakāśikā* on SS 1.25–26](https://www.sanskrit.nic.in/DigitalBook/S/suryasiddhanta.pdf#page=15), printed pp. 14–15. Read the discussion of *pravaha*, orbital size and lag.

<a id="r2"></a>

**R2.** Raṅganātha, [commentary on SS 12.80](https://sanskrit.nic.in/DigitalBook/S/suryasiddhanta.pdf#page=177), printed p. 176. The important expressions are *ekakalā* and *ṣaṣṭikalā*. The search index preserved the wording when the university PDF was intermittently unavailable. The numbered Sanskrit verse quoted in section 2.1 follows S2. The commentary explicitly glosses the operation as multiplication by sixty. See also the [Hindi edition](https://www.scribd.com/document/923725214/Surya-Siddhanta-in-Hindi), printed p. 323. Access to the latter may be limited.

<a id="r3"></a>

**R3.** Burgess, [discussion of Raṅganātha and the date of the commentary](https://classicalastrologer.com/wp-content/uploads/2018/04/surya_siddhanta_english.pdf#page=379). The 1603 CE date applies to the commentary.

<a id="r4"></a>

**R4.** Raṅganātha, [commentary on SS 12.89](https://sanskrit.nic.in/DigitalBook/S/suryasiddhanta.pdf#page=179). See also the Hindi edition in R2, printed p. 328. The numerical check in section 5.5 can be repeated from 12.81–82 alone once the multiplier has been specified.

### Āryabhaṭa and commentators

<a id="a1"></a>

**A1.** W. E. Clark, [*The Āryabhaṭīya of Āryabhaṭa* (1930), Kālakriyā 12–14](https://energyenhancement.org/Holy-Books/www.holybooks.com/wp-content/uploads/The-Aryabhatiya-of-Aryabhata.pdf#page=84). For the compact circuit rule see [Gītikā 6, numbered I.4 in Clark’s arrangement](https://energyenhancement.org/Holy-Books/www.holybooks.com/wp-content/uploads/The-Aryabhatiya-of-Aryabhata.pdf#page=42). Compare [*Indian Astronomy, A Source Book*, p. 207](https://www.wisdomlib.org/hinduism/book/indian-astronomy-a-source-book/ocr/1621529/207).

<a id="a2"></a>

**A2.** Bhāskara I, [*Āryabhaṭīyabhāṣya*, Sanskrit text with commentary](https://vishvasa.github.io/jyotiSham/observation/history/hindu/AryabhaTaH/AryabhaTIyam_saTIkam/), Kālakriyā 12–14. Search for **नक्षत्रकक्ष्यातुल्यानि**. See also the [Wikisource edition](https://sa.wikisource.org/wiki/आर्यभटीयम्_भास्कर-विरचित-भाष्योपेतम्).

<a id="a3"></a>

**A3.** Nīlakaṇṭha Somayājī, [*Āryabhaṭīyabhāṣya*, part 2](https://sa.wikisource.org/wiki/आर्यभटीयम्-भागः_२_%28व्याख्या-नीलकण्ठसोमसुत्वन्%29), Kālakriyā 12–15. See the discussion of linear units and angular divisions.

### Brahmagupta, Bhāskara II and later commentary

<a id="b1"></a>

**B1.** Brahmagupta, *Brāhmasphuṭasiddhānta*, Golādhyāya 21.11–14, [volume 4, scan 534](https://sa.wikisource.org/wiki/पृष्ठम्:ब्राह्मस्फुटसिद्धान्तः_%28भागः_४%29.djvu/५३४) and [scan 535](https://sa.wikisource.org/wiki/पृष्ठम्:ब्राह्मस्फुटसिद्धान्तः_%28भागः_४%29.djvu/५३५). Read the numbered verses separately from the explanations.

<a id="b2"></a>

**B2.** [Printed Sanskrit commentary accompanying the Brāhmasphuṭasiddhānta, volume 4](https://sa.wikisource.org/wiki/ब्रह्मस्फुटसिद्धान्तः_भागः_४), around printed p. 1340, on 21.11–12. Search for **आगमप्रामाण्यात्**.

<a id="b3"></a>

**B3.** Bhāskara II, [*Siddhāntaśiromaṇi*, Bhuvanakośa 67–69](https://sa.wikisource.org/wiki/पृष्ठम्:सिद्धान्तशिरोमणिः.djvu/410). Verse 69 is especially relevant to the distinction between the enclosure and a kalpa’s travel.

<a id="b4"></a>

**B4.** Nṛsiṃha Daivajña, *Vāsanāvārttika* on the *Siddhāntaśiromaṇi*, Kakṣādhyāya, [scan 109, printed p. 64](https://sa.wikisource.org/wiki/पृष्ठम्:सिद्धान्तशिरोमणिः.djvu/109) and [continuation and attribution](https://sa.wikisource.org/wiki/पृष्ठम्:सिद्धान्तशिरोमणिः.djvu/110). Look for **पश्येज्जलादौ**. The reflection proposal and discussion of practical impossibility belong together.

### Historical analysis and astronomical constants

<a id="h1"></a>

**H1.** K. Ramasubramanian, M. D. Srinivas and M. S. Sriram, [*The Traditional Indian Planetary Model and Its Revision by Nīlakaṇṭha Somayājī* (2011)](https://iks.iitgn.ac.in/wp-content/uploads/2016/02/The-Traditional-Indian-Planetary-Model-and-its-Revision-by-Nilakantha-Somayaji-K-Ramasubramanian-MD-Srinivas-MS-Sriram-2011.pdf#page=42), especially printed p. 528.

<a id="h2"></a>

**H2.** Cidambi, Montelle and Plofker, [*Journal for the History of Astronomy* 55 (2024), table 1](https://doi.org/10.1177/00218286241241812). The table’s Brāhma column uses Bhāskara II’s tradition. For Brahmagupta’s own revolution values consult the [introduction to the Brāhmasphuṭasiddhānta](https://www.wisdomlib.org/uploads/ocr/essays/brahmasphutasiddhanta/introduction.pdf#page=83). Compare the [Brāhmapakṣa civil-day parameters](https://ir.canterbury.ac.nz/server/api/core/bitstreams/6d4403fe-69ba-4946-8fcc-d1d93b7702e9/content#page=15).

### Vedic, Purāṇic and calendrical parallels

<a id="p1"></a>

**P1.** [Bhāgavata Purāṇa 5.22.2](https://vedabase.io/en/library/sb/5/22/2/). The potter’s wheel and small creatures illustrate superposed motions. The equal walking speeds in section 3 are an explicit modeling choice.

<a id="v1"></a>

**V1.** Ṛgveda [1.164.11](https://www.wisdomlib.org/hinduism/book/rig-veda-english-translation/d/doc830754.html) and [1.164.48](https://www.wisdomlib.org/hinduism/book/rig-veda-english-translation/d/doc830791.html). Read the wheel imagery in the context of the hymn.

<a id="v2"></a>

**V2.** K. S. Shukla, [*Main Characteristics and Achievements of Ancient Indian Astronomy in Historical Perspective*](https://doi.org/10.1017/S0252921100105809), [discussion of Vedic year names](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D38A1C4013A70D04FF55963CD0D14FF7/S0252921100105809a.pdf/div-class-title-main-characteristics-and-achievements-of-ancient-indian-astronomy-in-historical-perspective-div.pdf#page=7). The Saṃhitā and Brāhmaṇa list in section 7 follows this scholarly survey.

<a id="v3"></a>

**V3.** [Śatapatha Brāhmaṇa 13.6.2, English translation](https://www.wisdomlib.org/hinduism/book/satapatha-brahmana-english/d/doc63525.html). Consult the enumeration of the named years.

<a id="v4"></a>

**V4.** [*Vedāṅga Jyotiṣa of Lagadha*, INSA edition](https://insa.nic.in/writereaddata/UpLoadedFiles/IJHS/Vol19_3_10_SupplementVedangjyotishaofLagdha.pdf), textual discussion p. 24, note 2 following Yājuṣa verse 4, and the five-year calendar counts.

<a id="v5"></a>

**V5.** Varāhamihira, [*Bṛhat Saṃhitā*, chapter 8](https://www.wisdomlib.org/hinduism/book/brihat-samhita/d/doc226724.html), especially 23–27 and 52 on the Jovian cycle.

<a id="v6"></a>

**V6.** R. N. Iyengar, [study of rainfall cycles in ancient Sanskrit texts](https://cahc.jainuniversity.ac.in/assets/cached_papers/rni/Rainfall_cycles_in_Ancient_Sanskrit_Text.pdf#page=2), discussion of five-year and twelve-year cycles. The connection to the stellar multiplier is tested here as a hypothesis.

### Modern comparison data

<a id="m1"></a>

**M1.** NASA, [planet sizes and distances](https://science.nasa.gov/solar-system/planet-sizes-and-locations-in-our-solar-system/) and [the light-year](https://science.nasa.gov/exoplanets/what-is-a-light-year/). IAU, [2012 Resolution B2 on the astronomical unit](https://www.iau.org/static/publications/IB110.pdf#page=28). These values enter only the modern comparison.

<a id="m2"></a>

**M2.** NASA, [Milky Way centre](https://science.nasa.gov/svs/milky-way-center-in-multiple-wavelengths/), [the size of the Milky Way](https://science.nasa.gov/universe/stories/quick-reads/how-big-is-our-galaxy-the-milky-way/) and [Proxima Centauri](https://science.nasa.gov/image-article/apod-2016-january-18-proxima-centauri-the-closest-star/). Rounded values are sufficient for the scale test.

### Dhruva, the polar axis and Śiśumāra

<a id="d1"></a>

**D1.** R. N. Iyengar, [*Dhruva the Ancient Indian Pole Star: Fixity, Rotation and Movement*](https://cahc.jainuniversity.ac.in/assets/ijhs/Vol46_1_2_RNIyenger.pdf), *Indian Journal of History of Science* 46.1 (2011), 23–39, especially pp. 32–35 for the Vedic hymn, the commentators and the drift argument. Compare the [Maitrāyaṇīya Upaniṣad, opening discourse](https://indike.org/pramana/in.veda.upanisad.mukhya.maitri.1.7). Subdivision numbers vary across editions. The precession reading is Iyengar’s interpretation.

<a id="d2"></a>

**D2.** [Vāyu Purāṇa 50](https://sa.wikisource.org/wiki/वायुपुराणम्/पूर्वार्धम्/अध्यायः_५०), 148–150 and [51](https://sa.wikisource.org/wiki/वायुपुराणम्/पूर्वार्धम्/अध्यायः_५१), 6–9. Compare [Matsya Purāṇa 124](https://sa.wikisource.org/wiki/मत्स्यपुराणम्/अध्यायः_१२४), 68–75, and [Brahmāṇḍa Purāṇa, part I](https://www.scribd.com/document/357094019/Brahmanda-Purana-1-AITM), 21.94–96 in the English translation. Access to the latter may be limited. See also [Brahmāṇḍa 23.92–107](https://vedicpeople.com/puranas/maha-puranas/brahmanda-purana/read/as-is-translation/chapter-023) on wind-cords and the stellar figure.

<a id="d3"></a>

**D3.** Viṣṇu Purāṇa [2.9.1–6, 23](https://www.sanskritsahitya.org/vishnupuranam/2.9) and [2.12.24–29](https://www.sanskritsahitya.org/vishnupuranam/2.12), Sanskrit text. Compare [Viṣṇucitta on 2.8](https://vishvasa.github.io/purANam_vaiShNavam/viShNu-purANam/viShNu-chitta-TIkA/mUlam_me/02/08/) and [2.12](https://vishvasa.github.io/purANam_vaiShNavam/viShNu-purANam/viShNu-chitta-TIkA/mUlam_me/02/12/), [McComas Taylor’s translation of Book II](https://press-files.anu.edu.au/downloads/press/n8264/html/book02.xhtml?page=7) and [Brahma Purāṇa 22](https://www.wisdomlib.org/hinduism/book/brahma-purana-english/d/doc216092.html).

<a id="d4"></a>

**D4.** Bhāgavata Purāṇa [5.22.1](https://vedabase.io/en/library/sb/5/22/1/), [5.22.2](https://vedabase.io/en/library/sb/5/22/2/), [5.23.3](https://vedabase.io/en/library/sb/5/23/3/), [5.23.5](https://vedabase.io/en/library/sb/5/23/5/), [5.23.6](https://vedabase.io/en/library/sb/5/23/6/) and [5.23.7](https://vedabase.io/en/library/sb/5/23/7/). For the SS, see [3.9–10](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_३), [12.43–44 and 72–73](#s2), [13.3–4](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१३) and [14.15](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१४).

### Measurements and model inputs for sections 11 and 12

<a id="m3"></a>

**M3.** [US Naval Observatory Circular 179](https://aa.usno.navy.mil/downloads/Circular_179.pdf#page=53), P03 general precession in longitude. [ERFA long-term pole routine](https://github.com/liberfa/erfa/blob/master/src/ltpequ.c) implements the Vondrák, Capitaine and Wallace series. The code above includes six computed unit vectors to avoid requiring a special library. [UNLV sidereal time reference](https://www.physics.unlv.edu/~jeffery/astro/celestial_sphere/sidereal_solar_time.html) gives the rounded day comparison.

<a id="m4"></a>

**M4.** Polaris. Wielen et al. (2000), [astrometric orbit and proper motion](https://arxiv.org/pdf/astro-ph/0002406), tables 6 and 9 and the discussion of centre-of-mass velocity. Evans et al. (2024), [CHARA orbit and dynamical mass](https://arxiv.org/abs/2407.09641). Barron, Wade and Folsom (2026), [rotation and magnetic monitoring](https://arxiv.org/abs/2603.09876), especially [the distance discussion and rotation fit](https://arxiv.org/html/2603.09876v1). The pole test and orbit test use different stated motion estimates.

<a id="m5"></a>

**M5.** Thuban. [SIMBAD object record](https://simbad.u-strasbg.fr/simbad/sim-basic?Ident=Thuban) and [catalogue values as displayed by Asteria](https://asteriastar.com/stars/thuban). Pavlovski et al. (2022), [*Dynamical parallax, physical parameters, and evolutionary status of the components of the bright eclipsing binary α Draconis*](https://www.aanda.org/articles/aa/pdf/2022/02/aa42292-21.pdf), for the 87.07 ± 1.03 pc dynamical distance and discussion of the Gaia distance.

<a id="m6"></a>

**M6.** GRAVITY Collaboration, [Galactic centre orbital fit](https://arxiv.org/pdf/2112.07478), section 4. [VERA and VLBA combined proper motion of Sagittarius A*](https://academic.oup.com/pasj/article/76/2/163/7590550), section 6. Compare [Reid and Brunthaler (2020)](https://arxiv.org/abs/2001.04386). [Schönrich, Binney and Dehnen (2010)](https://arxiv.org/abs/0912.3693) for the solar peculiar velocity. [Eilers et al.](https://arxiv.org/abs/1810.09466) and [Mróz et al.](https://arxiv.org/abs/1810.02131) give independent context for circular speeds. The integrations in section 12.3 use the stated flat rotation curves. Section 12.5 adopts the separate curve in M8.

### Reading and calculation notes for the additional tests

**T1.** [Vāyu 47.26–29](https://sa.wikisource.org/wiki/वायुपुराणम्/पूर्वार्धम्/अध्यायः_४७), [Matsya 121.27–31](https://sa.wikisource.org/wiki/मत्स्यपुराणम्/अध्यायः_१२१) and [Brahmāṇḍa 18.29](https://sanskritdocuments.org/doc_z_misc_general/jambUdvIpavarNanam.html) are parallel witnesses. The second Brahmāṇḍa reading was checked on [the printed page 119](https://vedicreserve.miu.edu/puranas/brahmanda_purana.pdf#page=119). See [section 1.2](#terms) for the literary, commentary and Vedic comparisons. Compare only the brief quoted readings across witnesses. Web transcriptions can vary in spelling and numbering.

**T2.** For the clock’s source intervals see [Bhāgavata 3.11.22](https://vedabase.io/en/library/sb/3/11/22/) and [9.3.27–32, ending with the elapsed count](https://vedabase.io/en/library/sb/9/3/32/). The clock, 19-turn test and other trial periods are calculations performed here. The clock conversion uses no premise about light speed. The link to a light-year enters in [section 10.4](#lakh).

**M7.** [NASA Solar System Facts](https://science.nasa.gov/solar-system/solar-system-facts/) supplies the rounded 230 Myr example. [NASA’s summary of cosmic age](https://science.nasa.gov/exoplanets/what-is-the-universe/) supplies the 13.8 billion year comparison. See M1 and M2 for the length conversions and disk benchmark. The values 225 and 250 Myr bracket the rounded example for sensitivity testing.

**M8.** Qikang Feng et al., [*The rotation curve of the Milky Way measured by Classical Cepheids from Gaia DR3*](https://arxiv.org/abs/2512.21780), [Table 1](https://arxiv.org/pdf/2512.21780#page=5). The sampled speeds constrain the model. The 27- and 54-mahāyuga angle tests, starting-phase search and 19-turn calculation are this research project’s tests.

**Calculation provenance.** The scaled clock and original three uniform-circle examples were cross-checked against the project’s *Brahmā’s Time in the Purāṇas*, sections 1, 3 and 4. The Chāyāpatha crossing and the shared-phase results were checked against the *Kakudmī and Kalpa Research Index*, sections 4 and 15, and its accompanying calculations. The code in sections 14.3 and 14.4 can be run without the fieldbook. The companion notes document prior calculations. The astronomical evidence comes from the cited measurements.
