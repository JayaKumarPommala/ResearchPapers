"""Generate linked astronomy register from frozen original-text ledger, with explicit variants."""
import csv, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
R=ROOT/'research'
corpus=list(csv.DictReader((R/'Complete_Sanskrit_Verse_Ledger.csv').open()))
mb='https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/mbh_01_u.htm'
hv='https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/ext/hv_conpu.htm'
bp='https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_bhAgavatapurANa.htm'
vp='https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/3_purana/vipce_pu.htm'
ss='https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_sUryasiddhAnta.htm'
rv='https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_lagadha-RgvedavedAGgajyotiSa.htm'
yv='https://indike.org/pramana/in.vedanga.jyotisa.yajus'
rows=[]
def add(group, ref, layer, text, reading, gate, source):
    rows.append(dict(group=group,reference=ref,layer=layer,root_text=text,reading=reading,solver_role=gate,source=source))
def sel(group,pattern,layer,reading,gate,source):
    found=[r for r in corpus if re.fullmatch(pattern,r['source_id'])]
    assert found,(group,pattern)
    for r in found:add(group,r['source_id'],layer,r['root_text'],reading,gate,source)
def adi(group,ch,nums,reading,gate):
    sel(group,rf'01,{ch:03d}\.({ "|".join(f"{n:03d}" for n in nums) })[ac]?', 'CE',reading,gate,mb)
def bh(group,b,c,nums,reading,gate):
    sel(group,rf'BhP_{b:02d}\.{c:02d}\.({"|".join(f"{n:03d}" for n in nums)})\*?', 'root',reading,gate,bp)
def interval(a,b):return '|'.join(map(str,range(a,b+1)))
def other(group,prefix,a,b,layer,reading,gate,source):
    sel(group,re.escape(prefix)+rf'({interval(a,b)})(?:\|)?',layer,reading,gate,source)
adi('Y01 Yudhiṣṭhira natal',114,range(1,7),'aindre + candra: Indra-associated Jyeṣṭhā; aṣṭame modifies muhūrte; puṇye describes auspicious tithi, not a number.','Jyeṣṭhā and central daylight; tithi and pāda unknown in CE.')
add('Y01a Yudhiṣṭhira natal variant','Ādi 1.123.6 (Gita Press)','vulgate','aindre candrasamāyukte muhūrte ’bhijite ’ṣṭame / divāmadhyagate sūrye tithau pūrṇe ’tipūjite','pūrṇe is full/complete; no number or pakṣa.','Optional Pūrṇa-class or full-moon tests; not CE.', 'https://bharatkosha.org/hi/granth/mahabharat-by-gita-press-vol-1/873')
add('Y01a Yudhiṣṭhira natal variant','Ādi 1.129.22 (Kumbhakonam; alternate online numbering 129.21)','vulgate','aindre candramasā yukte muhūrte ’bhijite ’ṣṭame / divā madhyagate sūrye tithau pūrṇe hi pūjite','Same pūrṇe reading, not a proof of independent manuscripts.','Optional Pūrṇa-class or full-moon tests; both current branches fail.','https://book.yugala.org/mahabharata/1/129/22')
sel('Y01b mountain birthplace',r'01,114\.002b\*1200_0[4-7]','apparatus','Śataśṛṅga context, not numerical coordinates.','Geography sensitivity only.',mb)
adi('Y02 / N twins and order',115,range(15,22),'Birth order and divine associations.','No exact twin time, tithi, mansion or pāda.')
add('Y/H/A/N Purāṇic genealogy','Bhāgavata 9.22.27–28','root','śāpān maithuna-ruddhasya pāṇḍoḥ kuntyāṃ mahā-rathāḥ / jātā dharmānilendrebhyo yudhiṣṭhira-mukhās trayaḥ / nakulaḥ sahadevaś ca mādryāṃ nāsatya-dasrayoḥ / draupadyāṃ pañca pañcabhyaḥ putrās te pitaro ’bhavan','Genealogy and divine parentage, not natal timing.','No astro gate.','https://vedabase.io/en/library/sb/9/22/27-28/')
add('Y/H/A/N Purāṇic genealogy','Agni Purāṇa 274.48','root','dharmādyudhiṣṭhiraḥ pāṇḍorvāyoḥ kuntyāṃ vṛkodaraḥ / indrāddhanañjayo mādryāṃ nakulaḥ sahadevakaḥ','Genealogy, not a celestial timing reading.','No astro gate.','https://indike.org/pramana/in.purana.agni.274')
other('B02/K03 HV gestation and prediction','HV 47.',30,36,'CE','Seventh embryo transferred; eighth gestation month; goddess and Kṛṣṇa predicted.','Order, separate gestational/month/tithi terms.',hv)
other('B03/K04 HV transfer and shared night','HV 48.',1,15,'CE','Transfer, conception, shared night, Abhijit muhūrta; favorable sky.','Same night, not exact same instant or forced Abhijit longitude.',hv)
add('K05 HV natal apparatus','HV 48.13ab *597.1–2','apparatus','aṣṭamyāṃ śrāvaṇe māse kṛṣṇapakṣe mahātithau / rohiṇyām ardharātre ca sudhāṃśor udaye tathā','Śrāvaṇa dark Aṣṭamī, Rohiṇī, midnight, moonrise.','Conditional all five; not constituted text.',hv)
add('K06 HV Abhijit variant','HV 48.15 *598.1–4','apparatus','abhijin nāma nakṣatraṃ jayantī nāma śarvarī / muhūrto vijayo nāma yatra jāto janārdanaḥ / avyaktaḥ śāśvataḥ sūkṣmo harinārāyaṇaḥ prabhuḥ / jāyate bhagavāṃs tatra nayanair mohayañ jagat','Abhijit named nakṣatra, Vijaya muhūrta, Jayantī night.','Separate variant; no simultaneous Rohiṇī longitude lock.',hv)
bh('B01 transfer and naming',10,2,[7,8,9,13,15],'Rohiṇī is the mother; transfer to her womb.','No natal star assigned.')
bh('K01/K02 natal',10,3,range(1,9),'ajanajanmarkṣaṃ; niśīthe; indur iva puṣkalaḥ is a simile.','Conditional Rohiṇī identification and midnight; no full-moon phase or individual graha degrees.')
bh('K14 Mathurā/Vraja route',10,3,range(46,52),'Birth and subsequent transfer, different locations.','Separate local horizons.')
other('B04/K07 Viṣṇu prediction','ViP_5,1.',73,78,'root','Rainy Nabhas dark Aṣṭamī night; next tithi for goddess; transfer.','Conditional lunar phase/month; shared-night linkage.',vp)
other('B04/K09 Viṣṇu favorable sky','ViP_5,2.',1,4,'root','Grahas moving properly; no named signs.','Qualitative.',vp)
other('K14 Viṣṇu exchange','ViP_5,3.',15,23,'root','Mathurā and exchange in Vraja.','Event order.',vp)
other('B04/K08 Brahma prediction','BrP_181.',38,44,'root','Transfer, rainy-season Nabhas dark eighth; parallel witness.','Not independent duplicate weight.','https://library.livingbliss.org/puranas/brahma/181')
other('K09 Brahma favorable sky','BrP_182.',1,4,'root','Favorable seasons/grahas, no numeric longitude.','Qualitative.','https://library.livingbliss.org/puranas/brahma/182')
sel('K10 Agni narrative',r'AP_12\.00[5-7][a-z]+','root','Nabhas, dark eighth and night.','Narrative phase gate.','https://library.livingbliss.org/puranas/agni/12')
sel('K10 Agni observance',r'AP_183\.00[1-3][a-z]+','ritual','Janmāṣṭamī observance.','Ritual only, not independent historical observation.','https://library.livingbliss.org/puranas/agni/183')
other('B05 Garga birth cadence','GS 1.10.',2,2,'Garga','anuvarṣam (yearly narrative cadence).','No exact annual interval.','https://book.yugala.org/garga-samhita/1/10')
other('B06/B07 Garga natal and transfer','GS 1.10.',25,33,'Garga','Svātī, bright Ṣaṣṭhī, Bhādra, budhe, Tulā, central day; uccairgṛhaiḥ.','Separate witness: high houses vs five exalted grahas, not named planets.','https://book.yugala.org/garga-samhita/1/10')
add('B07 Garga natal variant','Garga 1.10.27–28 (Wisdomlib excerpt)','Garga variant','अथ व्रजे पञ्च-दिनेषु भाद्रे / तिथौ च षष्ठ्यां च सिते बुधे च / उच्चैर् ग्रहैह् पञ्चभिर् आवृते च / लग्ने तुलाख्ये दिन-मध्य-देशे','tithau vs svātau; grahaih vs gṛhaiḥ; literal five grahas not identified.','No Svātī gate in this reading; five exaltations conditional.','https://www.wisdomlib.org/hinduism/book/garga-samhita-english/d/doc1122961.html')
other('K11 Garga natal','GS 1.11.',23,24,'Garga','Bhādra, dark eighth, Dhātṛ mansion, Harṣaṇa, Vṛṣabha, budhe, midnight and rising Moon.','Conditional full natal gate; weekday interpretation explicit.','https://book.yugala.org/garga-samhita/1/11')
other('K14 Garga co-birth','GS 1.11.',43,49,'Garga','Vraja birth, exchange sequence.','Same-night linkage, no exact simultaneity.','https://book.yugala.org/garga-samhita/1/11')
other('K12 Garga repeated prediction','GS 4.5.',18,21,'Garga','Repeat of natal sky; bave variant.','Bava interpretation conflicts with dark eighth; no exact 115-y lifespan assumption.','https://book.yugala.org/garga-samhita/4/5')
add('K12 Garga variant','Garga 4.5.20 (Wisdomlib excerpt)','Garga variant',"vave 'ṣṭamyām ardha-rātre / nakṣatreśa-mahodaye",'vave vs bave.','Do not force Bava.','https://www.wisdomlib.org/hinduism/book/garga-samhita-english/d/doc1124744.html')
adi('H01 Bhīma natal',114,range(9,15),'Bhīma and Duryodhana shared day.','Same day, not instant.')
sel('H02 Bhīma apparatus',r'01,114\.013f\*1210_0[5-7]','apparatus','Maghā, Jupiter in Siṃha, midday, Trayodaśī, Maitra.','Both pakṣas; no imposed other graha positions.',mb)
adi('H03/A01 vrata and Arjuna',114,range(19,28),'Year-long vrata and later birth narrative.','Sequence; not exact anniversary.')
sel('A02 Arjuna apparatus',r'01,114\.027d\*1217_0[12]','apparatus','Both Phalgunīs and Phālguna month.','Daytime; optional exact cusp; month variant.',mb)
sel('A03 Arjuna self-identification',r'04,039\.014[ac]','CE','Himavat, Pūrva and Uttara Phalgunīs, day.','Mansion pair; exact boundary conditional.','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/mbh_04_u.htm')
sel('Y03/B08/K13/H04/A04 and later ages',r'01,115\.028d@067_00(?:4[5-9]|5[0-9]|6[0-2])','appendix','Arrival ages and reported periods, explicit three-month offsets.','Literal offsets separate; previous V371 trajectory conflicts.',mb)
adi('P1 Pāṇḍu death',116,[1,2],'Spring, Madhu/Mādhava flower setting.','Seasonal conditional gate.')
sel('P2 Arjuna birthday and death variants',r'01,116\.002b\*1245_0[1-5]|01,116\.[0-9]{3}[a-z]\*1255_0[12]','apparatus','Arjuna age, Uttara Phalgunī and birthday/age statements.','Later event, distinct from natal sky.',mb)
adi('P3 Hastināpura reception',117,[4,5,6,7,8,9,10,20,21,22,23,24,25,27],'Arrival/reception sequence; itaḥ saptadaśe ’hani, seventeenth day.','Local reception and elapsed-day alternatives.')
adi('P4 Vāraṇāvata departure',133,[30],'Phālguna eighth day, Rohiṇī.','Day wording, pakṣa/clock unspecified; night branch conditional, strict daylight fails both.')
adi('P5 svayaṃvara',177,[16],'Both Yādava brothers named.','Shared later event, no fixed birth offset.')
bh('V1 birth celebration',10,5,range(1,5),'Celebration after birth.','Ordinal only.')
bh('V2 natal mansion recurrence',10,7,[4],'janmarkṣa-yoge.','Birth mansion recurrence, no exact age.')
bh('V3 naming',10,8,range(12,16),'Both brothers named.','Ordinal only.')
bh('V4 one-year episode',10,13,[27,42],'Full year.','Relative duration, no epoch.')
bh('V5 paugaṇḍa',10,15,[1],'Both boys in paugaṇḍa.','No numeric age in verse.')
bh('V6 rainy to autumn',10,20,range(1,50),'Seasonal chapter; weather and similes included as context.','Only explicit season order admitted, not every line a constraint.')
bh('V7 hemanta vow',10,22,[1,27],'hemante prathame māsi; month-long vow.','Winter first month, no printed Mārgasīrṣa.')
bh('V8 Govardhana',10,25,[23],'Seven days.','Episode duration.')
bh('V8 Govardhana age',10,26,[3,14],'Seven-year-old Kṛṣṇa.','Age convention sensitivity.')
bh('V9 river fast',10,28,[1],'Ekādaśī and Dvādaśī.','Later tithi order, pakṣa not stated.')
bh('V10 rāsa moonrise',10,29,[1,2,3],'Śarad and rising complete lunar disk.','Later near-full appearance; not natal night.')
bh('V11 education',10,45,[35,36],'64 arts in 64 days/nights.','Relative only.')
bh('T1 duration',11,6,[25],'125 autumns have passed.','Not exact lifespan or epoch gate.')
bh('T2 departure',1,15,[36],'Same day as Kali entry.','No absolute year.')
bh('T2/T3 Kali and Saptarṣi',12,2,range(26,34),'Maghā, Pūrvāṣāḍhā, century scheme and departure day.','Dynastic/cosmological; not Moon position on departure.')
other('T3 Viṣṇu Kali and Saptarṣi','ViP_4,24.',24,34,'root','Same-day Kali and Saptarṣi; variant dynastic interval.','No natal or terminal planetary chart.',vp)
other('M1 RV VJ deity register','RV VJ ',25,28,'root method','Indra is in the ordered deity list.','Jyeṣṭhā association; no pāda.',rv)
other('M1 YV VJ deity register','YV VJ ',32,35,'root method','Parallel ordered deity list.','Jyeṣṭhā association; no pāda.',yv)
other('M2 RV VJ mean calendar','RV VJ ',1,24,'root method','Time and mean phase context.','Use frozen Lagadha rates; not natal observation.',rv)
other('M2 YV VJ mean calendar','YV VJ ',1,31,'root method','Time and mean phase context.','Use frozen Lagadha rates; not natal observation.',yv)
other('M2 RV VJ ritual 14th','RV VJ ',34,34,'root method','Caturdaśī in ritual context.','No blanket exclusion of auspicious 14th.',rv)
for ch,lo,hi,read in [(1,11,13,'Time units'),(1,29,62,'Revolutions, ahargaṇa, origin, meridian'),(2,15,51,'Trigonometry and manda/śīghra'),(2,67,69,'Calendar limbs'),(3,9,10,'Ayana'),(14,14,19,'Time/month/day conventions')]:
    sel(f'M3 SS {ch}.{lo}–{hi}',rf'{ch}\.({"|".join(f"{n:02d}" for n in range(lo,hi+1))})[ab]','root method',read,'Frozen native computation; not natal evidence.',ss)
add('M4 optional tithi taxonomy','Bṛhatsaṃhitā 98.2cd','root method excerpt','nandā bhadrā vijayā riktā pūrṇā ca tās trividhāḥ','Names five recurring tithi classes; separate comparative classification.','Optional 5/10/15 in each fortnight or non-Rikta sensitivity only; no commentary-derived gate.','https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm')
# New independent Yudhiṣṭhira-linked source checks. Exact root segments only;
# no commentary-derived months, time or nakṣatra assignments.
def ylink(ref,text,reading,gate,source,layer='CE'):
    add('Y05–Y10 linked event · '+ref,ref,layer,text,reading,gate,source)
u107='https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b01/b01c107.htm'
ylink('Ādi 1.107.9','saṃvatsaradvayaṃ taṃ tu gāndhārī garbham āhitam / aprajā dhārayām āsa tatas tāṃ duḥkham āviśat','Two-year duration of Gāndhārī’s pregnancy.','Not a natal sky; links via 1.107.10,15,22.',u107)
ylink('Ādi 1.107.10','śrutvā kuntīsutaṃ jātaṃ bālārkasamatejasam / udarasyātmanaḥ sthairyam upalabhyānvacintayat','Hearing that Kuntī’s son was born.','News later than or contemporaneous with Y birth; no fixed travel duration.',u107)
ylink('Ādi 1.107.12','tato jajñe māṃsapeśī lohāṣṭhīleva saṃhatā / dvivarṣasaṃbhṛtāṃ kukṣau tām utsraṣṭuṃ pracakrame','Two-year pregnancy repeated.','Antecedent for etāvatā is plausible but not numerically restated in 1.107.22.',u107)
ylink('Ādi 1.107.15','jyeṣṭhaṃ kuntīsutaṃ jātaṃ śrutvā ravisamaprabham / duḥkhena parameṇedam udaraṃ pātitaṃ mayā','Explicit eldest Kuntī son.','Yudhiṣṭhira’s birth precedes subsequent episode; no longitude.',u107)
ylink('Ādi 1.107.22','śaśāsa caiva bhagavān kālenaitāvatā punaḥ / vighaṭṭanīyāny etāni kuṇḍānīti sma saubalīm','After this much time again; possible reference to previous two-year duration.','Literal two-year recurrence fails both branches even with broad same-day windows. Unspecified duration leaves both.',u107)
ylink('Ādi 1.107.22d *1139.1','ahnottarā kumārās te kuṇḍebhyas tu samutthitāḥ','Additional day-succession wording.','No numerical interval from Y to D; do not confuse successive births with fixed gestation.',mb,'apparatus')
ylink('Ādi 1.107.24','jajñe krameṇa caitena teṣāṃ duryodhano nṛpaḥ / janmatas tu pramāṇena jyeṣṭho rājā yudhiṣṭhiraḥ','Y older by birth than Duryodhana.','Order only.',u107)
ylink('Ādi 1.107.24d *1142.1–2','yasminn ahani durdharṣo jajñe duryodhanas tadā / tasminn eva mahābāhur jajñe bhīmo ’pi vīryavān','Same-day Bhīma and Duryodhana birth corroborates CE 1.114.14.','Local-day window, not identical instant.',mb,'apparatus')
ylink('Ādi 1.107.34','tataḥ putraśataṃ sarvaṃ dhṛtarāṣṭrasya pārthiva / māsamātreṇa saṃjajñe kanyā caikā śatādhikā','All sons born within a month, not Y–D age difference.','Do not turn māsa into a Y–D offset.',u107)
ylink('Kumbhakonam-type Ādi 1.129.41','uvāca caināṃ bhagavānkālenaitāvatā punaḥ / sphuṭamāneṣu kuṇḍeṣu jātāñjānīhi śobhane','Parallel etāvatā punaḥ.','Same ambiguous duration; no extra independent numeric observation.','https://book.yugala.org/mahabharata/1/129/41','vulgate')
ylink('Kumbhakonam-type Ādi 1.133.25','anusaṃvatsaraṃ jātā api te kurusattamāḥ / pāṇḍuputrā vyarājanta pañcasaṃvatsarā iva','Births in successive years; simile of five years.','No exact 365/366-day anniversary.','https://book.yugala.org/mahabharata/1/133/25','vulgate')
ylink('Kumbhakonam-type Ādi 1.134.9–10','rājye parīkṣitaṃ sthāpya diṣṭāṃ gatimavāpnuvan / evaṃ yudhiṣṭhirasyāsīdāyuraṣṭottaraṃ śatam / arjunātkeśavo jyeṣṭhastribhirmāsairmahādyutiḥ / kṛṣṇātsaṃkarṣaṇo jyeṣṭhastribhirmāsairmahābalaḥ','108-year lifespan and two three-month offsets; parallel to Appendix I 67.60–62.','Conflicts with current V371 literal offsets and literal duration closure; no forced year.','https://book.yugala.org/mahabharata/1/134/10','vulgate')
ylink('Ādi 1.134.11','daśarātroṣitānāṃ tu tatra teṣāṃ purocanaḥ / nivedayām āsa gṛhaṃ śivākhyam aśivaṃ tadā','Ten nights before the new residence.','Ten-night interval, departure vs arrival not identical.','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b01/b01c134.htm')
ylink('Ādi 1.135.4 (calendrical excerpt)','kṛṣṇapakṣe caturdaśyāṃ rātrau','Dark fortnight fourteenth, night; future-tense warning, not observed date of later event.','Conditional planned-date E ∈ [336°,348°); do not promote to actual-event tithi.','https://enjoylearningsanskrit.com/scriptures/mahabharata/book-1/chapter-135/verse-4/')
ylink('Ādi 1.136.1','tāṃs tu dṛṣṭvā sumanasaḥ parisaṃvatsaroṣitān / viśvastān iva saṃlakṣya harṣaṃ cakre purocanaḥ','Residence lasting a full year.','Full-year minimum sensitivity; exact origin of year uncertain.','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b01/b01c136.htm')
ylink('Ādi 1.137.18','vijñāya niśi panthānaṃ nakṣatrair dakṣiṇāmukhāḥ / yatamānā vanaṃ rājan gahanaṃ pratipedire','Stars used for navigation at night, no named star.','Not a precise stellar datum.','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b01/b01c137.htm')
ylink('Aśvamedhika 14.71.4','caitryāṃ hi paurṇamāsyāṃ ca tava dīkṣā bhaviṣyati / saṃbhārāḥ saṃbhriyantāṃ te yajñārthaṃ puruṣarṣabha','Caitra full moon for consecration.','Explicit later tithi/month; no measured age since Y birth.','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b14/b14c071.htm')
ylink('Aśvamedhika 14.72.1','dīkṣākāle tu saṃprāpte tatas te sumahartvijaḥ / vidhivad dīkṣayām āsur aśvamedhāya pārthivam','Consecration at appointed time.','Corroborates sequence; no additional month.','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b14/b14c072.htm')
ylink('Aśvamedhika 14.86.4','etasminn eva kāle tu dvādaśīṃ māghapākṣikīm / iṣṭaṃ gṛhītvā nakṣatraṃ dharmarājo yudhiṣṭhiraḥ','Māgha fortnight Dvādaśī, preferred constellation unnamed.','No Puṣya in root; preceding full moon context 14.86.8 supports bright fortnight reading.','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b14/b14c086.htm')
ylink('Aśvamedhika 14.86.8','upasthitaś ca kālo ’yam abhito vartate hayaḥ / māghī ca paurṇamāsīyaṃ māsaḥ śeṣo vṛkodara','Māgha full moon at hand; month remainder.','Later ritual sequence, no exact age or date of birth.','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b14/b14c086.htm')
ylink('Aśvamedhika 14.88.4','athābhyagacchad govindo vṛṣṇibhiḥ saha dharmajam / baladevaṃ puraskṛtya sarvaprāṇabhṛtāṃ varaḥ','Both Yādava brothers present at later rite.','Cross-link through shared event, no birth-age bridge.','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b14/b14c088.htm')
ylink('Mausala 16.1.1','ṣaṭtriṃśe tv atha saṃprāpte varṣe kauravanandanaḥ / dadarśa viparītāni nimittāni yudhiṣṭhiraḥ','Thirty-sixth year arrived (ordinal).','Test ordinal 35–36 completed years separately from Appendix’s literal 36-year reign.','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b16/b16c001.htm')
ylink('Mausala 16.1.5','pariveṣāś ca dṛśyante dāruṇāś candrasūryayoḥ / trivarṇāḥ śyāmarūkṣāntās tathā bhasmāruṇaprabhāḥ','Sun/Moon halos; qualitative.','No angular size or precise tithi; not evidence of a particular eclipse.','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b16/b16c001.htm')
ylink('Mahāprasthānika 17.1.1–2','evaṃ vṛṣṇyandhakakule śrutvā mausalam āhavam / pāṇḍavāḥ kim akurvanta tathā kṛṣṇe divaṃ gate / śrutvaiva kauravo rājā vṛṣṇīnāṃ kadanaṃ mahat / prasthāne matim ādhāya vākyam arjunam abravīt','Y decides on final departure after hearing of Kṛṣṇa’s passing.','Order K departure before Y final journey; no 125-year exact assumption.','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b17/b17c001.htm')


# Y11 additional accessible root witnesses — no natal month supplied by them.
def ymonth(ref,txt,meaning,role,url,layer='Purāṇic root'):
    add('Y11 birth month and age · '+ref,ref,layer,txt,meaning,role,url)
ymonth('HV 24.23','yasyāṃ sa dharmavid rājā dharmād jajñe yudhiṣṭhiraḥ','Y genealogy.','No month or age.','https://indike.org/pramana/in.lit.mahabharata.harivamsa%2Acrit.24.23','CE')
ymonth('BhP 9.22.27','jātā dharmānilendrebhyo yudhiṣṭhira-mukhās trayaḥ','Three sons headed by Y; parentage.','No month or age.','https://vedabase.io/en/library/sb/9/22/27-28/')
ymonth('ViP 4.20.40','dharmavāyuśakrair yudhiṣṭhirabhīmasenārjunāḥ','Parentage (normalized separation).','No month or age.','https://www.sanskritsahitya.org/vishnupuranam/4.20')
ymonth('BrP 14.23','yasyāṃ sa dharmavid rājā dharmo jajñe yudhiṣṭhiraḥ','Genealogy; dharmo vs HV dharmād.','No calendar restriction.','https://indike.org/pramana/in.purana.brahma.14')
ymonth('Matsya 50.49','dharmādyudhiṣṭhiro jajñe mārutācca vṛkodaraḥ','Genealogy.','No calendar restriction.','https://indike.org/pramana/in.purana.matsya.50')
ymonth('Agni 13.9','śataśṛṅgāśramapade ... ṛṣiśāpāttato dharmāt kuntyāṃ pāṇḍoryudhiṣṭhiraḥ','Śataśṛṅga hermitage corroboration, no coordinates.','Location class only.','https://indike.org/pramana/in.purana.agni.13')
ymonth('Agni 274.48','dharmādyudhiṣṭhiraḥ pāṇḍorvāyoḥ kuntyāṃ vṛkodaraḥ','Genealogy; following 274.49 Rohiṇī is Balarāma’s mother.','No natal mansion/age.','https://indike.org/pramana/in.purana.agni.274')
dby='https://www.satsangdhara.net/devi/devi02-06.htm'
ymonth('Devī Bhāgavata 2.6.53','saṅgamya suṣuve putraṃ prathamaṃ ca yudhiṣṭhiram','Y firstborn.','Order only.',dby)
ymonth('Devī Bhāgavata 2.6.54','varṣe varṣe trayaḥ putrāḥ kuntyā jātā mahābalāḥ','Distributive year by year.','Nominal year cadence passes both; no exact anniversary.',dby)
ymonth('Devī Bhāgavata 2.6.58','varṣavarṣāntare jātā','Annual spacing; no calendar month.','Corroboration only.',dby)
ymonth('Devī Bhāgavata 6.25.36','yudhiṣṭhiro bhīmasenas tathaivārjuna ity api','Genealogical order.','No natal month or age.','https://sa.wikisource.org/wiki/देवीभागवतपुराणम्/स्कन्धः_०६/अध्यायः_२५')
ymonth('Mudgala 3.41.9','tataḥ kuntyāṃ samudbhūto dharmād dharmabhṛtāṃ varaḥ / yudhiṣṭhiro mahābhāgo mantrasāmarthyakāraṇāt','Birth through Dharma and Kuntī.','No natal month or age.','https://vishvasa.github.io/purANam/mudgala-purANam/3_mahodara-charitam/41_yudhiShThirakRShNasamAgamaH/')
ymonth('Āśramavāsika 15.1.6','cakrus tenābhyanujñātā varṣāṇi daśa pañca ca','Fifteen years conducting affairs with authorization.','Conditional duration from postwar rule; no natal age.','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b15/b15c001.htm','CE')
ymonth('Āśramavāsika 15.19.15','manaś cakre mahādāne kārttikyāṃ janamejaya','Intended Kārttikī gift.','Planned not independently observed.','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b15/b15c019.htm','CE')
ymonth('Āśramavāsika 15.20.17','daśāham evaṃ dānāni dattvā','Ten days of gifts.','No forced ten-day gap from named full moon.','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b15/b15c020.htm','CE')
ymonth('Āśramavāsika 15.21.1–2','tataḥ prabhāte ... kārttikyāṃ kārayitveṣṭiṃ brāhmaṇair vedapāragaiḥ','Morning Kārttikī ritual before departure.','Conditional late-event full-moon test, no exact Y age.','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b15/b15c021.htm','CE')
ymonth('Devī Bhāgavata 2.7.15','aṣṭādaśaiva varṣāṇi sthitvā tatraiva duḥkhitaḥ / dhṛtarāṣṭro vane yānaṃ prārthayāmāsa dharmajam','Eighteen years before request for forest departure.','Not necessarily same endpoints as CE 15 years; no merging.','https://www.satsangdhara.net/devi/devi02-07.htm')
ymonth('Agni 15.1','yudhiṣṭhire tu rājyasthe āśramādāśramāntaram / dhṛtarāṣṭro vanamagād gāndhārī ca pṛthā dvija','Forest transition while Y ruled.','No independent elapsed age.','https://indike.org/pramana/in.purana.agni.15')
ymonth('Bṛhatsaṃhitā 13.3a,4a','āsan maghāsu munayaḥ śāsati pṛthvīṃ yudhiṣṭhire nṛpatau / ekaikasminn ṛkṣe śataṃ śataṃ te caranti varṣāṇām','Saptarṣi Maghā during reign; 100 years per mansion in tradition.','No Y natal month or age; era offset excluded.','https://sanskritvidya.com/library/brhatsamhita/5','astronomical root')

# Y12 original departure-duration variants and independent narrative checks.
def yvar(ref,txt,reading,role,url,layer='Purāṇic root'):
    add('Y12 Vāraṇāvata age · '+ref,ref,layer,txt,reading,role,url)
yvar('Kumbhakonam-type Ādi 1.134.5','tatra trayodaśābdāni dhārtarāṣṭraiḥ sahoṣitāḥ / ṣaṇmāsāñjātuṣagṛhānmuktā jāto ghaṭotkacaḥ','Parallel to App I 67.51–52, no ca before six months.','Test 13y and 13y+6m separately; neither exact interval passes either branch.','https://book.yugala.org/mahabharata/1/134/4','vulgate')
yvar('Ādi CE 1.129.7','te vayaṃ pāṇḍavaṃ jyeṣṭhaṃ taruṇaṃ vṛddhaśīlinam / abhiṣiñcāma sādhv adya satyaṃ karuṇavedinam','Young and mature in conduct; proposal of consecration.','No numeric age or observed coronation date.','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b01/b01c129.htm','CE')
yvar('Ādi CE 1.131.3','ayaṃ samājaḥ sumahān ramaṇīyatamo bhuvi / upasthitaḥ paśupater nagare vāraṇāvate','Festival of Paśupati.','No named Śivarātri, fortnight or tithi; cannot add later ritual prescription.','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b01/b01c131.htm','CE')
yvar('Agni 13.12–13','dagdhāgārādviniṣkrāntā mātṛpṛṣṭāstu pāṇḍavāḥ / tatastu ekacakrāyāṃ brāhmaṇasya niveśane','Escape and subsequent Ekacakrā residence.','Sequence, no quantified age.','https://indike.org/pramana/in.purana.agni.13')
yvar('Devī Bhāgavata 6.25.47','nivāsaṃ kalpayāmāsa pāṇḍavānāṃ mahātmanām / virodhaśamanāyaiva nagare vāraṇāvate','Residence in Vāraṇāvata to pacify hostility.','No time since reception or natal age.','https://sa.wikisource.org/wiki/देवीभागवतपुराणम्/स्कन्धः_०६/अध्यायः_२५')
yvar('Devī Bhāgavata 6.25.50','dṛṣṭā mayaikacakrāyāṃ pāṇḍavā duḥkhakarśitāḥ','Later sighting at Ekacakrā.','Sequence only.','https://sa.wikisource.org/wiki/देवीभागवतपुराणम्/स्कन्धः_०६/अध्यायः_२५')
yvar('Mudgala 3.41.15–16','tato bahau gate kāle ... dagdhuṃ tenaikadā lākṣāgṛhe saṃsthāpitāḥ kila','Much time had elapsed; lac-house episode.','Locative absolute is qualitative, cannot set precise time.','https://vishvasa.github.io/purANam/mudgala-purANam/3_mahodara-charitam/41_yudhiShThirakRShNasamAgamaH/')
yvar('BhP 1.8.24','viṣān mahāgneḥ ... vana-vāsa-kṛcchrataḥ','Retrospective hardships including great fire.','No calibrated elapsed age.','https://vedabase.io/en/library/sb/1/8/24/')

# Y13 independent natal weekday and royal-rite controls.
def yrite(ref,txt,reading,role,url,layer):
    add('Y13 independent natal weekday · '+ref,ref,layer,txt,reading,role,url)
sabh='https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/mbh_02_u.htm'
yrite('Sabhā CE 2.30.43','tatas te tu yathākālaṃ kuntīputraṃ yudhiṣṭhiram / dīkṣayāṃ cakrire viprā rājasūyāya bhārata','Initiation at appropriate time.','No natal date.',sabh,'CE')
yrite('Sabhā apparatus 2.30.43d *0337_01–02','jyeṣṭhāmūle amāvasyāṃ mahājanasamāvṛtaḥ / rauravājinasaṃvīto navanītāktadehavān','New-moon ritual reading; compound jyeṣṭhāmūle requires interpretation.','Not a natal link.',sabh,'apparatus')
yrite('Śānti CE 12.40.15','abhyaṣiñcat patiṃ pṛthvyāḥ kuntīputraṃ yudhiṣṭhiram','Consecration.','No natal month, tithi, mansion or age.','https://ambuda.org/texts/mahabharatam/12.40','CE')
yrite('Aśvamedha apparatus IV at 14.96.15d 2129–31','ārdrāyāṃ janmanakṣatre viṣuve śravaṇe tathā','Generic observance list.','Not Y personal natal mansion.','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/mbh_14_u.htm','apparatus')
yrite('Bhāgavata 10.74.16','rājasūyena vidhivat','Ritual performance according to rule.','No natal link.','https://vedabase.io/en/library/sb/10/74/16/','Purāṇic root')
yrite('Bhāgavata 10.74.51','rājasūyāvabhṛthyena snāto rājā yudhiṣṭhiraḥ','Concluding bath.','No natal link.','https://vedabase.io/en/library/sb/10/74/51/','Purāṇic root')
pc='https://jainqq.org/explore/023200/66'
yrite('Pāṇḍavacarita 2.26','अथ ज्येष्ठायुते चन्द्रे वारे मङ्गलनामनि । वृश्चिकाख्ये शुभे राशावुच्चस्थेषु ग्रहेष्वपि ॥','Jyeṣṭhā Moon; explicit Tuesday; Vṛścika; plural exalted grahas without identities.','Conditional later Jaina natal weekday; no explicit lagna or exact exaltation.',pc,'later Jaina root')
yrite('Pāṇḍavacarita 2.27','अजायत सुतस्तस्या मुहूर्ते तत्र कुत्रचित् । आक्रान्तचतुराशान्ता जायन्ते यत्र चक्रिणः ॥','Birth at an unspecified auspicious muhūrta.','No exact muhūrta, tithi or birth month.',pc,'later Jaina root')
yrite('Pāṇḍavacarita 2.35,37','स्वयमेव पुरे पौरैरुत्सवो निर्मितस्तदा । ... युधिष्ठिर इति श्लाघ्यमन्वर्थं नाम निर्ममे','Birth celebration then naming.','Identifies person; not recurring birthday.',pc,'later Jaina root')
yrite('Pāṇḍavacarita 5.492–493','पार्थिवस्तीर्थपाथोभिरभ्यषिञ्चत् तपःसुतम्','Royal consecration.','No birth date link.','https://www.jainqq.org/booktext/Pandav_Charitra_Mahakavyam/023200','later Jaina root')

# Y14: later Jaina comparative witness chronology (no new hard gates)
add("Y14 Jaina witness chronology · Jinasena Harivaṃśapurāṇa 45.37–38","Jinasena Harivaṃśapurāṇa 45.37–38","Jaina genealogy","ūḍhāyām abhavaṃs trayaḥ","Names the three sons of Kuntī after marriage, and the two sons of Mādrī. Enumeration Y–A–Bh is not an explicit sequence of births.","No natal weekday, month, tithi, nakṣatra or numerical interval.","https://jainqq.org/explore/001271/578")
add("Y14 Jaina witness chronology · Jinasena Harivaṃśapurāṇa 64.137–138","Jinasena Harivaṃśapurāṇa 64.137–138","Jaina genealogy","kuntyāṃ yudhiṣṭhiro bhīmaḥ pārthaś cety abhavan sutāḥ","Names Yudhiṣṭhira, Bhīma and Pārtha in a different enumeration order from 45.37.","No astronomical clock or interval; cannot distinguish B2/B3.","https://jainqq.org/pagetext/Harivanshpuran/001271/834")
add("Y14 Jaina witness chronology · Guṇabhadra Uttarapurāṇa 70.115–116","Guṇabhadra Uttarapurāṇa 70.115–116","Jaina genealogy","bhīmaseno 'nu pārthaś ca / mādryāṃ ca nakulo jyeṣṭhaḥ sahadevas tato 'nvabhūt","Bhīma and then Pārtha; Sanskrit explicitly makes Nakula elder than Sahadeva. The Hindi rendering differs on the twins; use Sanskrit only.","Ordinal corroboration only, twins still excluded; no fixed natal calendar detail.","https://jainqq.org/booktext/Uttara_Purana/002728")
add("Y14 Jaina witness chronology · Hemacandra Triṣaṣṭiśalākāpuruṣacaritra 8.6.271–274","Hemacandra Triṣaṣṭiśalākāpuruṣacaritra 8.6.271–274","Jaina genealogy","pāṇḍor yudhiṣṭhirabhīmārjunāḥ kuntyās tu nandanāḥ / anujyeṣṭhaṃ","Identifies Kuntī's three sons and describes respect in order of seniority.","No weekday, lunar month, tithi or nakṣatra.","https://jainqq.org/explore/009658/280")
add("Y14 Jaina witness chronology · Devaprabhasūri Pāṇḍavacarita 2.188–189","Devaprabhasūri Pāṇḍavacarita 2.188–189","Later Jaina root","śrāvaṇasyāsitāṣṭamyāṃ lagne lokottare niśi","Root line gives Śrāvaṇa dark eighth, auspicious/extraordinary lagna and night; not a named lagna, Rohiṇī or exact midnight. Printed note lists variant month readings separately.","Aṣṭamī shared by both retained branches; month convention conditional, no Y discriminator.","https://jainqq.org/booktext/Pandav_Charitra_Mahakavyam/023200")
add("Y14 Jaina witness chronology · Devaprabhasūri Pāṇḍavacarita 3.40–41","Devaprabhasūri Pāṇḍavacarita 3.40–41","Later Jaina root","yāmais tribhiḥ paścāt","Narrative places Bhīma after Duryodhana by three yāmas.","No independently timed Duryodhana birth or Y age; yāma convention unspecified. Do not impose fixed nine-hour difference.","https://jainqq.org/explore/023200/105")
add("Y14 Jaina witness chronology · Devaprabhasūri Pāṇḍavacarita 3.105–107","Devaprabhasūri Pāṇḍavacarita 3.105–107","Later Jaina root","tanayaṃ janayām āsa sā muhūrte manohare","Arjuna birth in an unspecified auspicious muhūrta; nearby Rāhu reference is general and jyeṣṭha refers to an elder.","No natal eclipse, mansion, or numbered muhūrta.","https://jainqq.org/explore/023200/110")
add("Y14 Jaina witness chronology · Amaracandra Bālabhārata sarga 4, portal 7.177–179","Amaracandra Bālabhārata sarga 4, portal 7.177–179","Jaina literary retelling","dharmo 'yaṃ mūrtimān bhāvī nṛpo nāmnā yudhiṣṭhiraḥ","Birth announcement of Yudhiṣṭhira in Śataśṛṅga setting.","Narrative location only; no independently stated birthday.","https://indike.org/pramana/in.lit.kavya.mahakavya.bharata.balabharata-2.7")
add("Y14 Jaina witness chronology · Śubhacandra Pāṇḍavapurāṇa 8.130–133","Śubhacandra Pāṇḍavapurāṇa 8.130–133","Later Jaina root","yathā sūryodgame / sā śarvarīva saumyena sutasomena","Gestation passage without named birth month; sunrise and lunar imagery introduced with comparisons. OCR of the month expression unclear.","No literal sunrise, lunar phase, calendar month or weekday gate.","https://jainqq.org/explore/002721/214")

with (R/'Precise_Astronomical_Reading_Register.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
with (R/'Precise_Astronomical_Reading_Register.md').open('w',encoding='utf-8') as f:
    f.write('# Precise astronomical reading register\n\nRoot Sanskrit by source segment; editorial notes and computational gates are separate. Includes all operative and linked readings in the birth research register, contextual verses and native method excerpts. It is not a claim to have collated every scriptural manuscript. Full original ranges: [4,179-record corpus](Complete_Sanskrit_Verse_Ledger.csv); all Bhāgavata 10.1–33 lexical candidates: [index](Bhagavata_10_1_33_lexical_candidates.csv). Calendar and pāda values are computed, not quoted unless explicitly stated. No commentary used.\n\n')
    current=None
    for r in rows:
        if r['group']!=current:
            current=r['group'];f.write(f"\n## {current}\n\n**Layer:** {r['layer']} · [Original witness]({r['source']})\n\n**Reading:** {r['reading']}\n\n**Solver:** {r['solver_role']}\n\n")
        f.write(f"- **{r['reference']}** — {r['root_text']}\n")
    f.write(f'\nTotal records: {len(rows)}.\n')
print(len(rows))
