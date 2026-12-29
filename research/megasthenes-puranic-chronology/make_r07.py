#!/usr/bin/env python3
"""R07 curated, source-local comparisons; no inference by matching numbers."""
import json
from pathlib import Path
P=Path(__file__).resolve().parent
S={
'Arrian 8':'https://beta.perseus.tufts.edu/urn:cts:greekLit:tlg0074.tlg002.perseus-grc2:8/',
'BP 9.14':'https://indike.org/pramana/in.purana.bhagavata.9.14',
'VP 4.6':'https://www.sanskritsahitya.org/vishnupuranam/4.6',
'Duncker 1879':'https://classic-literature.net/max-duncker-1811-1886/the-history-of-antiquity-vol-4-of-6/',
'Purana Bulletin':'https://www.wisdomlib.org/hinduism/compilation/purana-bulletin/d/doc1456739.html',
'Kosambi 1952':'https://wiswo.org/books/_resources/book-reference-pdfs/Kosambi-1952-Ancient%20Kosala%20and%20Magadha.pdf#page=22',
'MB 10.16':'https://ambuda.org/texts/mahabharatam/10.16',
'Matsya 273.23':'https://shastriyashraddha.su/scriptures/matsya_purana/matsya-purana/chapter/273/verse/0023',
'Mahavamsa Pali':'https://indike.org/pramana/in.bauddha.theravada_postcanon.vamsa.mahavamsa.2',
'Dipavamsa Pali':'https://indike.org/pramana/in.bauddha.theravada_postcanon.vamsa.dipavamsa.3',
'Herodotus 1.102':'https://folio2.furman.edu/dramaturg/Herodotus/pages/chunk_080.html',
'Hebrew 2 Kings 15':'https://www.sefaria.org/II_Kings.15?lang=bi',
'Shahnameh Hushang':'https://ganjoor.net/ferdousi/shahname/hushang/sh1',
'Shahnameh Tahmuras':'https://ganjoor.net/ferdousi/shahname/tahmoores/sh1',
'MB 5.19':'https://ambuda.org/texts/mahabharatam/5.19',
'MB 6.20':'https://ambuda.org/texts/mahabharatam/6.20',
'MB 7.6':'https://ambuda.org/texts/mahabharatam/7.6',
'MB 2.25':'https://ambuda.org/texts/mahabharatam/2.25',
'MB 6.8':'https://ambuda.org/texts/mahabharatam/6.8',
'Harivamsa':'https://sanskritdocuments.org/doc_purana/harivanshapurANam.html',
'DNa':'https://www.livius.org/sources/content/achaemenid-royal-inscriptions?level=4.2.1',
'RV 10.75 Sayana':'https://indike.org/pramana/in.veda.samhita.rg!sayana.10.75.6',
'Avesta Vd 1':'https://wikisource.org/wiki/Avesta/Vid%C4%93vd%C4%81d',
'Bundahishn':'https://avesta.org/pahlavi/grb1.htm',
'Ptolemy Geography':'https://www.wilbourhall.org/pdfs/ptolemy/Claudii_Ptolemaei_GeographiaVOL_II.pdf#page=103',
'Iranica Arang':'https://www.iranicaonline.org/articles/arang-river/',
'Witzel hydronyms':'https://michaelwitzel.org/wp-content/uploads/2014/06/Erdosy1995.pdf#page=135',
'IGNCA Russia hypothesis':'https://ignca.gov.in/Asi_data/4594.pdf#page=59',
'Primary Chronicle':'https://ru.wikisource.org/wiki/Повесть_временных_лет_(Нестор)/1997_(ДО)',
'BP 5.17':'https://indike.org/pramana/in.purana.bhagavata.5.17',
'Shiji 123':'https://toyoshi.lit.nagoya-u.ac.jp/maruha/siryo/shiji123.html',
'Sumerian King List':'https://etcsl.orinst.ox.ac.uk/cgi-bin/etcsl.cgi?text=t.2.1.1',
'Ashmolean prism':'https://ashmolean.org/sumerian-king-list',
'Visvanatha quotation':'https://en.bhaktivedantalibrary.com/books/sb/9/14/3/',
'Rajatarangini':'https://indike.org/pramana/in.lit.historical.kashmir.rajatarangini*durgaprasada.1.54'}
def pair(label,a,b,x,y,relationship,scope,source,note):
    return dict(label=label,first=a,second=b,first_years=x,second_years=y,relationship=relationship,scope=scope,source=source,note=note)
pairs=[
pair('Greek target','Spatembas','Boudyas',52,20,'father → son','target','Arrian 8','Also names Kradeuas as Boudyas’s son; his term is unspecified. Source report, not independently verified.'),
pair('Lunar dynasty candidate','Soma','Budha',None,None,'father → son','genealogy','BP 9.14','Brahmā appoints Soma over specified celestial/priestly domains; Budha fathers Purūravas. No term or serial royal succession asserted.'),
pair('Sri Lanka Pāli control','Bimbisāra','Ajātasattu',52,32,'father → son','individual','Mahavamsa Pali','52 matches; 32 differs by 12. Dīpavaṃsa parallel is related Buddhist transmission.'),
pair('Median control','Deioces','Phraortes',53,22,'father → son','individual','Herodotus 1.102','Both differ (+1,+2). Cyaxares succeeds Phraortes. Deioces was elected, not appointed by Dionysus.'),
pair('Hebrew actual succession','Azariah / Uzziah','Jotham',52,16,'father → son','individual','Hebrew 2 Kings 15','2 Kings 15:2,32–33: Judah, not India.'),
pair('Hebrew number coincidence','Azariah / Uzziah','Pekah',52,20,'separate overlapping kingdoms','parallel','Hebrew 2 Kings 15','2 Kings 15:2,27; Judah vs Israel. An exact pair of numbers does not imply succession.'),
pair('Persian epic control','Hūshang','Tahmuras',40,30,'father → son','individual','Shahnameh Hushang','Compare Tahmuras opening; Persian civilizing traditions do not supply the target reigns.'),
pair('Matsya scope control','Āndhra Śrīparvatīya group',None,52,None,'collective dynasty duration','aggregate','Matsya 273.23','52 as group duration in this reading, not an individual reign. Variant traditions must remain separate.'),
pair('Kashmir scope control','52 unrecorded rulers',None,None,None,'count of rulers','aggregate','Rajatarangini','1.54: 1266 years assigned to 52 missing kings; 52 is a count, not a reign.')]
identities=[
dict(candidate='Brahmā → Soma → Budha → Purūravas',basis='BP 9.14.3, 13–15; VP 4.6',structural='Appointment + two successive father–son edges',reigns='52 / 20 not attested',test='Appointment is over Brahmins, plants and stars; friend and Indian kingship not attested; names not independently equivalent.',status='STRUCTURAL LEAD ONLY',source='BP 9.14'),
dict(candidate='Boudyas = Budha; Kradeuas = Purūravas',basis='Max Duncker, History of Antiquity, vol. IV (1879 English ed.)',structural='Genealogical proposal independently pre-dates this study',reigns='No 52/20 proof',test='Kradeuas identification depends on conjectural Greek-name alteration; retain the transmitted form.',status='UNPROVEN; NO EMENDATION',source='Duncker 1879'),
dict(candidate='Indra / Aśvatthāman',basis='Kosambi (1952), Ancient Kosala and Magadha',structural='Historical interpretation, not a source-local succession',reigns='MB Aśvatthāman exile ≠ reign',test='No Budha son or exact reign pair. MB 10.16 is a punitive narrative.',status='NOT ESTABLISHED',source='Kosambi 1952'),
dict(candidate='Spatembas / Saptāmbhas',basis='Published Purana Bulletin discussion',structural='Conjectural Sanskrit compound; not an attested king',reigns='No individual terms',test='Neither spelling reconstruction nor seven/saptarṣi association establishes a ruler.',status='NOT ESTABLISHED',source='Purana Bulletin'),
dict(candidate='Pṛthu / Balarāma / Manu and remaining R06 candidates',basis='Retain all prior comparisons',structural='Civilizing or genealogical motifs',reigns='No exact pair established',test='No accepted four-node correspondence with exact source terms and 153 serial rulers.',status='OPEN',source='Arrian 8')]
def p(region,lang,source,locus,raw,en,finding):
    return dict(region=region,language=lang,source=source,locus=locus,raw=raw,en=en,finding=finding)
passages=[
p('Greek','Greek','Arrian 8','8.1–3','πεντήκοντα καὶ δύο ἔτεα … τὸν πατέρα … τὸν δὲ παῖδα εἴκοσιν ἔτεα','Spatembas ruled 52 years; his son Boudyas 20; Boudyas’s son Kradeuas followed.','72 years for the two reigns only. No generational constant, founder epoch or reign for Kradeuas.'),
p('India','Sanskrit','BP 9.14','9.14.3, 14–15','viprauṣadhyuḍugaṇānāṃ brahmaṇā kalpitaḥ patiḥ … tasyātmayonirakṛta budha ityabhidhāṃ nṛpa … tataḥ purūravā jajñe ilāyāṃ ya udāhṛtaḥ','Brahmā appoints Soma lord over Brahmins, plants and stars; the boy is named Budha; Purūravas is born to Budha and Ilā.','Structural succession candidate, not explicitly the three successive kings or reign years in Arrian.'),
p('India','Sanskrit','Matsya 273.23','273.23','आन्ध्राः श्रीपार्व्वतीयाश्च ते द्विपञ्चाशतं समाः','The Āndhras / Śrīparvatīyas are assigned fifty-two years in this reading.','Collective interval, not the individual term of Spatembas.'),
p('Sri Lanka','Pāli','Mahavamsa Pali','2.28–31','Dvāpaññāseva vassāni … Rajjaṃ dvattiṃsavassāni','Bimbisāra reigned 52 years; his son Ajātasattu ruled 32.','Fails exact pair by 12 years.'),
p('Iran / Media','Greek','Herodotus 1.102','1.102–103','τρία καὶ πεντήκοντα ἔτεα … δύο καὶ εἴκοσι ἔτεα','Deioces 53 years; Phraortes 22; Cyaxares succeeds.','Same succession shape, different durations; no evidence of Indian identity.'),
p('West Asia','Hebrew','Hebrew 2 Kings 15','15:2,27,32–33','חמשים ושתים שנה … עשרים שנה … שש עשרה שנה','52 years for Uzziah; 20 for Pekah of Israel; 16 for Jotham of Judah.','52 and 20 belong to different kingdoms; no serial match.'),
p('Iran & Central Asia','Sanskrit','MB 5.19','5.19.21','सुदक्षिणश्च काम्बोजो यवनैश्च शकैस्तथा । उपाजगाम कौरव्यमक्षौहिण्या विशां पते ॥','Kamboja Sudakṣiṇa arrived with Yavanas and Śakas to join the Kaurava side.','A named Kamboja ruler and named ethnonyms, not modern nationality.'),
p('East / Himalayan Asia','Sanskrit','MB 5.19','5.19.14–15','तस्य चीनैः किरातैश्च','Bhagadatta is described with Cīnas and Kirātas.','Epic participation, not a Chinese-annal confirmation of the war.'),
p('Iran & Central Asia','Sanskrit','MB 6.20','6.20.13','शकैः किरातैर्यवनैः पह्लवैश्च','Śakas, Kirātas, Yavanas and Pahlavas are associated with Kṛpa’s contingent.','Explicit Pahlava ethnonym; does not name an Iranian king.'),
p('Northwest','Sanskrit','MB 6.20','6.20.10','बाह्लीकानामेकदेशः','A portion of the Bāhlīkas is named.','Bāhlīka people/place and the epic royal personal name must not be conflated.'),
p('Iran & Central Asia','Sanskrit','Harivamsa','14.3–4','शका यवनकाम्बोजाः पह्लवाः पारदैः सह','Śakas, Yavanas, Kambojas, Pahlavas and Pāradas.','Sagara narrative, not the Mahābhārata battle roster.'),
p('Iran','Old Persian (transliteration)','DNa','22–29','Parthava · Bāxtriš · Gadāra · Sakā · Yaunā · Suguda · Hiduš','Darius’s inscription lists Parthia, Bactria, Gandhāra, Saka, Ionians, Sogdia, India.','External ethnonym corroboration only; no Kamboja name and no war or 153 list.'),
p('China / Central Asia','Classical Chinese','Shiji 123','Dayuan account','大夏在大宛西南二千餘里媯水南','Daxia (Bactria) lies southwest of Dayuan, south of the Gui river.','A geographical witness to Central Asian regions; not a king list or war record.'),
p('Northern Eurasia','Vedic Sanskrit','RV 10.75 Sayana','10.75.6','susártvā rasáyā śvetyā́ tyā́','Rasā appears with other rivers in the Sindhu hymn.','An actual river name. Specific identification with the Volga is not established by the hymn.'),
p('Iran / Eurasia','Avestan','Avesta Vd 1','1.19','upa. aoδaēṣ̌u. raŋhaiiā̊.','By the waters of Raŋhā.','Compare cognate Rasā; a linguistic relation is not a fixed common ancient river.'),
p('European / Eurasian geography','Greek','Ptolemy Geography','6.14.1–4','Ῥᾶ ποταμοῦ','The Rha river in Caspian geography (conventionally identified with Volga).','Actual geographical witness, not evidence of a Kurukṣetra war link.'),
p('Northern Eurasia proposal','Sanskrit','MB 6.8','6.8.23 (CE)','तस्या जम्ब्वाः फलरसो नदी भूत्वा जनाधिप । मेरुं प्रदक्षिणं कृत्वा संप्रयात्युत्तरान्कुरून् ॥','The fruit juice of that Jambū tree becomes a river, circles Meru and travels to the northern Kurus.','phalarasaḥ = fruit juice; not the feminine proper name Rasā, nor an explicit Russia/Volga toponym.'),
p('Northern Eurasia proposal','Sanskrit','MB 2.25','2.25.11–15','उत्तराः कुरवो ह्येते नात्र युद्धं प्रवर्तते … न प्रवेक्ष्यामि वो देशं','These are the northern Kurus; no battle is conducted here. Arjuna says he will not enter their country.','Separate conquest narrative: no combat here; no modern Russia identification or war attendance.'),
p('Purāṇic geography','Sanskrit','BP 5.17','5.17.4–8','sītā … alakanandā … cakṣuḥ … bhadrā','Four branches in Purāṇic cosmography.','Cakṣus/Oxus and other proposed real-world mappings need distinct philological and geographic proof.'),
p('Russia / East Europe','Old East Slavic','Primary Chronicle','Geographic introduction','на верхъ Волгы, и на вѣрхъ Двины и на вѣрхъ Днѣпра','The upper Volga, Dvina and Dnieper.','Local geographic witness, not an independent witness to the epic or the Greek king list.')]
def e(people,locus,role,external,status,source):return dict(people=people,locus=locus,role=role,external=external,status=status,source=source)
ethnonyms=[
e('Kamboja / Sudakṣiṇa','MB 5.19.21; 7.6','Named king with Śakas and Yavanas; Kauravas','Iranian-language frontier association; exact territory disputed','Textual participation, modern boundary not inferred','MB 5.19'),
e('Śaka','MB 5.19.21; 6.20.13','Named people in Kaurava contingents','Old Persian Sakā','Ethnonym correspondence, not national identity','DNa'),
e('Yavana','MB 5.19.21; 6.20.13','Named people in Kaurava contingents','Old Persian Yaunā (Ionians)','Semantic history wider than one Greek polity','DNa'),
e('Pahlava','MB 6.20.13','Named with Kṛpa’s contingent','Old Persian Parthava, compare Middle Persian Pahlaw','Iranian-linked ethnonym; no named Parthian sovereign in this verse','MB 6.20'),
e('Bāhlīka','MB 6.20.10','Portion of Bāhlīka people; also distinct epic name','Old Persian Bāxtriš, Bactria','Plausible geographic/ethnonym comparison; not personal identity','DNa'),
e('Gāndhāra / Śakuni','MB 7.6','Named Gandhāra contingent / king','DNa Gadāra','Northwest frontier; not automatically modern Iran','MB 7.6'),
e('Cīna / Kirāta / Bhagadatta','MB 5.19.14–15','Contingent described with Bhagadatta','Chinese/Himalayan associations debated','Textual groups; no independent Chinese chronicle confirmation','MB 5.19'),
e('Sindhu-Sauvīra / Jayadratha','MB 5.19.19','Named ruler and force','Indus region','Not automatically Iranian','MB 5.19'),
e('Pārada','Harivaṃśa 14.3–4','Sagara episode (not war)','Iranian frontier associations possible','Do not introduce as war participant from another event','Harivamsa')]
rivers=[
dict(form='Rasā',language='Vedic Sanskrit',locus='RV 10.75.6',source='RV 10.75 Sayana',referent='River in Sindhu hymn',status='Named river; location unresolved'),
dict(form='Raŋhā',language='Avestan',locus='Vd 1.19',source='Avesta Vd 1',referent='Waters of Raŋhā',status='Cognate comparison; geography unresolved'),
dict(form='Arang',language='Middle Persian (translated witness)',locus='Bundahišn ch. 1',source='Bundahishn',referent='Cosmological river',status='Related name tradition; translation only here'),
dict(form='Ῥᾶ / Rha',language='Greek',locus='Ptolemy Geog. 6.14',source='Ptolemy Geography',referent='Conventionally Volga, Caspian geography',status='Geographic identification; no proof of same Vedic referent'),
dict(form='phalarasaḥ (फलरसः)',language='Sanskrit',locus='MB CE 6.8.23',source='MB 6.8',referent='Jambū fruit juice becomes a river',status='Not the proper noun Rasā; do not equate with Rha'),
dict(form='Uttarakuru',language='Sanskrit',locus='MB 2.25.11–15',source='MB 2.25',referent='Northern Kurus, no entry or battle',status='Not a demonstrated Russian polity'),
dict(form='Волга / Двина / Днѣпръ',language='Old East Slavic',locus='Primary Chronicle, introduction',source='Primary Chronicle',referent='Volga, Dvina, Dnieper',status='Independent regional geographic text; not an epic synchronism'),
dict(form='媯水 (Gui)',language='Classical Chinese',locus='Shiji 123',source='Shiji 123',referent='River north of Daxia; conventionally Oxus/Amu Darya',status='Geographical comparison; not a demonstrated link to Cakṣus'),
dict(form='Cakṣus / Sītā / Bhadrā / Alakanandā',language='Sanskrit',locus='BP 5.17.4–8',source='BP 5.17',referent='Four cosmographic branches',status='Exact modern river mapping open')]
coverage=[
('India: 18 Purāṇas + Vāyu, Narasiṃha; epic','R01–R06 corpus, R07 targeted Sanskrit additions','Selected verses/registers; manuscript and commentary collation not exhaustive'),
('Sri Lanka','Pāli Mahāvaṃsa and Dīpavaṃsa comparison','52/32 rejection; related traditions, not independent witnesses'),
('Iran, Afghanistan, Central Asia','Avesta; Old Persian DNa; Greek Median history; Persian epic; Chinese Shiji','Ethnonym/river controls; no 153 sequence'),
('China','Shiji 123; R06 T1450 register','Chinese-language geographical and genealogical witnesses, not war confirmation'),
('Nepal, Tibet, Singapore','R06 source-local registers and catalogue leads','43 Nepal reign entries (translation/provisional); Tibetan/Singapore limited'),
('Greece and Latin Europe','Arrian; R05 classical textual witnesses; Herodotus; Ptolemy','153 classical report; no full surviving list'),
('Russia / East Europe','Old East Slavic Primary Chronicle; Greek Rha; Avestan cognates','Actual regional names, no war identification'),
('West Asia','Hebrew Kings; Sumerian King List Oxford translation and prism catalogue','Parallel monarchies and independent dynasties; no matching sequence established'),
('Other European and Asian corpora','Not exhaustively accessible / not independently collated','Japan, Korea, Southeast Asia beyond R06, Caucasus, Baltic, Norse, other Slavic and European archives remain open')]
commentaries=[
dict(author='Sāyaṇa',work='Ṛgveda Bhāṣya',locus='10.75.6',source='RV 10.75 Sayana',sa='paścāt susartvā rasayā śvetyā tyā kubhayā mehatnvā ca saha sajūrbhava',en='Be united with Susartu, Rasā, Śvetyā, Tyā, Kubhā and Mehatnu.',finding='Places the named Rasā in the river hymn; does not name the Volga. Do not confuse with epic phalarasaḥ.'),
dict(author='Viśvanātha Cakravartin (quotation in later purport)',work='BP 9.14.3 gloss, quoted witness only',locus='9.14.3',source='Visvanatha quotation',sa='dṛgbhya ānandāśrubhya ata evāmṛtamayaḥ',en='From the eyes, from tears of joy; hence filled with nectar.',finding='Birth of Soma interpretation; not a reign-length gloss. Full original commentary edition not collated.'),
dict(author='R07 research note (not traditional commentary)',work='Succession and chronology',locus='Arrian 8; BP 9.14; VP 4.6',source='BP 9.14',sa='Soma → Budha → Purūravas',en='Compare appointment and descent, never replace the transmitted Greek names.',finding='Duncker proposed a partial reconciliation; the candidate lacks both reign terms and proof of royal succession. 72 years applies to two rulers, not 153 generations.'),
dict(author='R07 research note (not traditional commentary)',work='War and textual geography',locus='MB 5.19; 6.20; 6.8; 2.25',source='MB 6.20',sa='शकैः किरातैर्यवनैः पह्लवैश्च',en='The epic names Pahlavas, Śakas, Kirātas and Yavanas.',finding='External ethnonyms do not independently establish the historical event; phalarasaḥ is not Rasā.'),
dict(author='R07 research note (not traditional commentary)',work='Exact and rejected matches',locus='Matsya 273.23; Mahāvaṃsa 2; Herodotus 1.102; 2 Kings 15',source='Arrian 8',sa='52 + 20 = 72',en='Only adjacent individual rulers, with the same relationship and documentary scope, qualify.',finding='The Matsya aggregate, 52/32 Buddhist pair, 53/22 Median pair and 52/20 separate Hebrew kingdoms are not valid matches.')]
issues=['No verified exact 52 → 20 father–son pair in scanned independent registers; neither Soma nor Budha has the required term in the cited passages.','Dionysus, Spatembas, Boudyas and Kradeuas remain unidentified in Sanskrit; no emendation or phonetic resemblance treated as proof.','153 is a classical reported total, not a reconstructed, individually documented Sanskrit sequence. Conditional R06 slots and 154 textual/translation variant remain frozen.','Iranian-linked and Central Asian ethnonyms are attested in epic and foreign texts; no dated independent foreign confirmation of the war is established.','Rasā–Raŋhā–Rha cognacy is a lead, not identity of all rivers or proof of Russia in the epic. Cakṣus/Oxus unresolved.','Full manuscript-by-manuscript collation, additional Asian/European scripts and unexamined reigns are outstanding; do not convert missing values to zero.']
data=dict(version='R07',policy=dict(epoch=None,constants_changed=False,count_target_fitting=False,unknown_reigns=None,criterion='Exact adjacent individually attested reigns, source-local succession, father–son, no skipped unknowns; unknown is not rejection by invented duration.'),sources=S,pairs=pairs,identities=identities,passages=passages,ethnonyms=ethnonyms,rivers=rivers,coverage=[dict(region=a,review=b,limit=c) for a,b,c in coverage],commentaries=commentaries,issues=issues)
(P/'v07_evidence.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
