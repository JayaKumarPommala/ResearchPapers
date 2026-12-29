#!/usr/bin/env python3
"""Normalized original-language witness extracts; no absolute dates or fitted values."""
import json
from pathlib import Path
S={
"A7":"https://beta.perseus.tufts.edu/urn:cts:greekLit:tlg0074.tlg002.perseus-grc2:7/",
"A8":"https://beta.perseus.tufts.edu/urn:cts:greekLit:tlg0074.tlg002.perseus-grc2:8/",
"A9":"https://beta.perseus.tufts.edu/urn:cts:greekLit:tlg0074.tlg002.perseus-grc2:9/",
"MB12":"https://ambuda.org/texts/mahabharatam/12.59",
"BP4.18":"https://www.wisdomlib.org/hinduism/book/bhagavata-purana-sanskrit/d/doc1243695.html",
"BP4.24":"https://indike.org/pramana/in.purana.bhagavata.4.24",
"BP9.24":"https://indike.org/pramana/in.purana.bhagavata.9.24",
"BP10.65":"https://indike.org/pramana/in.purana.bhagavata.10.65",
"BP4.2":"https://indike.org/pramana/in.purana.bhagavata.4.2",
"BP9.1":"https://indike.org/pramana/in.purana.bhagavata.9.1",
"VP4.14":"https://nithinpalal.com/granthalaya/purana/vishnu/4-14",
"VP4.13":"https://nithinpalal.com/granthalaya/purana/vishnu/4-13",
"VP5.3":"https://nithinpalal.com/granthalaya/purana/vishnu/5-3",
"Śrīdhara/Vīrarāghava":"https://indike.org/pramana/in.purana.bhagavata!bhavarthadipikaonbhagavata.38.32",
"Nepal archives":"https://repository.narchives.gov.np/items/bc716106-31b0-4799-b198-e691bc0cfbbd",
"Nepal edition":"https://download.bajracharya.org/books/gopalarajavamsavali-dhanabajra-bajracharya-kamal-malla.pdf#page=169",
"SBV Sanskrit":"https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_saGghabhedavastu.htm",
"T1450":"https://deerpark.app/cbeta/T1450/1",
"Xuanzang":"https://deerpark.app/cbeta/T2087/8",
"Blue Annals":"https://www.wisdomlib.org/buddhism/book/blue-annals/d/doc424890.html",
"Old Tibetan PT1286":"https://otdo.aa-ken.jp/archives?p=Pt_1286",
"Malay annals":"https://sites.google.com/site/yalaorg/malay-annals-a-companion-handbook/research-material-for-malay-annals/1-sejarahmelayu",
"Singapore NLB":"https://biblioasia.nlb.gov.sg/all-sections/vol-11-issue-4-jan-mar-2016-sejarah-malayu-malay-annals/",
"Singapore Stone":"https://www.nhb.gov.sg/nationalmuseum/-/media/nms2017/documents/support-us/nms-adopt-an-artefact.pdf#page=3"
}
def passage(region,source,locus,lang,raw,en,finding,status="Original-language published transcription"):
    return dict(region=region,source=source,locus=locus,lang=lang,raw=raw,en=en,finding=finding,status=status)
passages=[
passage("Greek","A8","Indica 8.1–3","grc","Σπατέμβαν · Βουδύαν · Κραδεύαν","Spatembas, Boudyas and Kradeuas; 52 and 20 years for the first two.","Dionysus appoints a companion, who is followed by his son and grandson; no Sanskrit match established."),
passage("Greek","A9","Indica 9.9","grc","πρεσβύτερόν τε Διόνυσον Ἡρακλέος δέκα καὶ πέντε γενεῇσιν","Dionysus was older than Heracles by fifteen generations.","Generation difference is not a statement of fifteen intervening reigns or proof of direct descent."),
passage("India","MB12","Śānti 12.59.126","sa","तेनेयं पृथिवी दुग्धा सस्यानि दश सप्त च ।","By him the earth was milked for seventeen kinds of crops.","Pṛthu is associated with agriculture and royal order."),
passage("India","BP4.18","4.18.32","sa","प्राक्पृथोरिह नैवैषा पुरग्रामादिकल्पना । यथासुखं वसन्ति स्म तत्र तत्राकुतोभयाः ॥","Before Pṛthu there was no such organization of cities and villages; people lived where they pleased, unafraid.","Direct thematic parallel with Arrian, not an identity."),
passage("India","BP4.24","4.24.1, 5","sa","vijitāśvo'dhirājāsītpṛthuputraḥ · antardhāno nabhasvatyāṃ havirdhānamavindata","Pṛthu’s son Vijitāśva became paramount ruler; Antardhāna fathered Havirdhāna with Nabhasvatī.","Son rather than companion; no attestation of 52/20 years."),
passage("India","BP10.65","10.65.19, 25","sa","varuṇapreṣitā devī vāruṇī vṛkṣakoṭarāt · anāgatāṃ halāgreṇa kupito vicakarṣa ha","Vāruṇī flows from a tree; Bala drags Yamunā with the tip of his plough.","Cultic drink and plough imagery, not evidence of agricultural invention or 15 generations."),
passage("India","BP9.24","9.24.26–28, 53–55","sa","devamīḍhaḥ śatadhanuḥ kṛtavarmeti tatsutāḥ","Devamīḍha, Śatadhanu and Kṛtavarman were his sons.","Śrīdhara clarifies Hṛdika as antecedent. A later Śūra fathers Vasudeva; distinguish him from Vidūratha’s son Śūra."),
passage("Nepal","Nepal edition","Gopālarājavaṃśāvalī, fols. 17–19","sa","एवमष्टौ गोपालराजा भवति · एते त्रय महिषपाल राजाः · एते द्वात्रिंश किराताराजाः","Eight Gopāla, three Mahiṣapāla, thirty-two Kirāta kings.","43 Nepal-local rulers; Yudhiṣṭhira/Kali context, no demonstrated Greek link.","Edition transcription/OCR; numeral-level folio collation outstanding"),
passage("Nepal","Nepal edition","Solar genealogy, early folios","sa","अनरमुण्यपुत्र पृथुः","Pṛthu, son of Anaraṇya (edition translation).","This Pṛthu is not automatically Vena’s son. OCR spelling retained, not silently emended.","Edition OCR + translation, uncertain spelling"),
passage("China","T1450","卷1, first king sequence","zh","大同意王 · 意樂 · 善德 · 最勝 · 長淨 · 持養","Six early names corresponding to Mahāsaṃmata through Māndhātṛ in the Buddhist tradition.","王 denotes kings; the names are not replacements for Greek names."),
passage("China","T1450","卷1, dynastic aggregates","zh","至於百代 · 乃至五萬四千代","One hundred generations; then fifty-four thousand generations.","Units are generations; non-matching literary dynastic totals retained."),
passage("India/Buddhist","SBV Sanskrit","Saṅghabhedavastu I pp. 14–16","sa","mahājanena saṃmato mahāsaṃmata","Approved by the people, hence Mahāsaṃmata.","Agricultural dispute and elected ruler; Chinese witness belongs to same Buddhist family. Sanskrit initial names include editorial restorations."),
passage("China","Xuanzang","Da Tang Xiyu Ji, 卷8","zh","無憂王","King Aśoka.","Later Magadha Buddhist geography; not the lost 153 list."),
passage("Tibet","Old Tibetan PT1286","Pelliot tibétain 1286, ll. 42–48","bo-Latn","lde nyag khri btsan po · mu khri btsan po · dIng khri · so khri · de khri · khri spe · drI gum","Early Tibetan royal names in published Wylie transcription.","A local Tibetan dynasty; no bridge to Dionysus or Sandrakottos.","Original-language romanized transcription, not manuscript image collation"),
passage("Tibet","Blue Annals","Book I, ch. 2","en","","Quotes Buddhist genealogical materials, including 100,000 and 54,000 generations in the translated account.","Potala value differs from the Chinese 100. Tibetan original not directly collated.","Roerich translation only; original Tibetan folios outstanding"),
passage("Singapore","Malay annals","Sejarah Melayu, opening genealogy","ms-Latn","Raja Iskandar, anak Raja Darab · Raja Kida Hindi","King Alexander, son of King Darab; an Indian king named Kida Hindi.","Later Malay Alexander romance; no 153 kings from Dionysus.","Romanized Malay edition; Jawi manuscript collation outstanding"),
passage("Singapore","Singapore Stone","National Museum artefact A-1571","und","","Script proposed as Kawi; the language remains unresolved.","Not evidence of a readable Sanskrit king list.","Institutional description, inscription not deciphered")]
def path(id,label,names,refs,note):
    assert len(refs)==len(names)-1,(id,len(names),len(refs))
    return dict(id=id,label=label,names=names,refs=refs,note=note)
tail=["Vidūratha","Śūra I","Bhajamāna II","Śini","Svayambhoja","Hṛdika","Devamīḍha","Śūra II","Vasudeva","Kṛṣṇa"]
tailrefs=["9.24.26"]*5+["9.24.27; Śrīdhara"]*2+["9.24.28","9.24.53–55"]
long=["Sātvata","Vṛṣṇi I","Yudhājit","Anamitra","Vṛṣṇi II","Citraratha"]+tail
lr=["9.24.6–7","9.24.12 (coordinate son reading)","9.24.12 (tasya referent)","9.24.14","9.24.15","9.24.18; Śrīdhara alternative"]+tailrefs
short=["Sātvata","Andhaka","Bhajamāna I"]+tail
sr=["9.24.6–7","9.24.19","9.24.26; Śrīdhara with VP"]+tailrefs
paths=[
path("BP_VRSNI","Bhāgavata: Vṛṣṇi branch",long,lr,"15 links only under the alternative antecedent of Vidūratha and reading Yudhājit/Anamitra as successive descendants; 9.24.12 pronoun and translation variants require care. Not 15 verified reigns."),
path("BP_ANDHAKA","Bhāgavata: Andhaka branch",short,sr,"12 links, the other antecedent explicitly preserved by Śrīdhara."),
path("BP_ANU","Bhāgavata: Anu + Andhaka branch",["Anu (Madhu-line)","Puruhotra","Āyu"]+short,["9.24.6","9.24.6","9.24.6"]+sr,"15 links from a different ancestor. Anu here is not Yayāti's son Anu. Shows non-uniqueness."),
path("VP_ANDHAKA","Viṣṇu: Andhaka branch",["Sātvata","Andhaka","Bhajamāna","Vidūratha","Śūra I","Śamin","Pratikṣatra","Svayambhoja","Hṛdika","Devamīḍhuṣa","Śūra II","Vasudeva","Kṛṣṇa"],["4.13–14"]*11+["5.3"],"12 links in a distinct name recension; the intervening names differ. Chapter 4.14 supports the main segment; endpoint 5.3 is conventional.")
]
candidates=[
dict(name="Pṛthu Vainya",theme="High: settlements, crops, royal law",generation="No verified 15-link chain",succession="Son Vijitāśva, not identified companion",reigns="Unknown 52/20",verdict="Strong civilizing-ruler analogue; identity open",sources=["MB12","BP4.18","BP4.24"]),
dict(name="Balarāma",theme="High: plough, Vāruṇī drink",generation="0 if Heracles = Kṛṣṇa",succession="No Greek three-name sequence",reigns="Unknown",verdict="Cultic analogue; same-generation mismatch",sources=["BP10.65","BP9.24"]),
dict(name="Śiva",theme="Partial: ascetic hair, retinue",generation="No historical genealogical distance",succession="No relevant succession",reigns="Unknown",verdict="Iconographic comparison, not a dynastic identification",sources=["BP4.2"]),
dict(name="Vaivasvata Manu",theme="Partial: progenitor and ruler",generation="No verified 15-link chain",succession="Ikṣvāku among sons, not a matched companion",reigns="Unknown",verdict="Ancestral analogue only",sources=["BP9.1"]),
dict(name="Sātvata",theme="No specific Arrian civilizing motifs established",generation="15 or 12 links if Heracles = Kṛṣṇa",succession="No Greek names matched",reigns="Unknown",verdict="Numerical candidate only; path is variant-dependent",sources=["BP9.24","Śrīdhara/Vīrarāghava"]),
dict(name="Anu (Madhu-line)",theme="No specific Arrian civilizing motifs established",generation="15 links on Andhaka route",succession="No Greek names matched",reigns="Unknown",verdict="Second numerical candidate; non-uniqueness",sources=["BP9.24","Śrīdhara/Vīrarāghava"]),
dict(name="Mahāsaṃmata",theme="Partial: agriculture, elected kingship",generation="No Greek bridge",succession="Roca and later Buddhist kings, not matched",reigns="Literary unbounded lifetimes, not 52/20",verdict="Independent literary motif; separate tradition",sources=["SBV Sanskrit","T1450"])]
comments=[
dict(author="Śrīdhara Svāmin",work="Bhāvārthadīpikā",locus="BP 9.24.26–28; digital 38.32",source="Śrīdhara/Vīrarāghava",sa="yadvā, pṛthurvidūrathādyāveti pūrvoktavicitrathātmajādvidūrathāt",en="Alternatively, take Vidūratha as the previously mentioned son of Citraratha.",finding="The earlier explanation uses Bhajamāna’s line and cites Viṣṇu Purāṇa. Both routes remain; 15 is conditional and 12 is equally an attested reading."),
dict(author="Vīrarāghava",work="Bhāgavatacandrikā",locus="BP 9.24.26–27; digital 38.32",source="Śrīdhara/Vīrarāghava",sa="ayaśca śūro vidūrathadharmajādanyaḥ",en="This Śūra is different from the one born of Vidūratha (digitized wording).",finding="Do not collapse the two Śūras, and retain his alternative phrasing about Vidūratha and Devamīḍha; that difficult reading is not converted into a new numerical edge without collation. Printed scan not yet collated against the transcription."),
dict(author="Research annotation (R06)",work="Cross-language evidence audit",locus="Pṛthu, Arrian 8–9",source="A8",sa="",en="A thematic identity is insufficient without successor names, order and reign durations.",finding="No Sanskrit commentary directly identifies Dionysus, Spatembas, Boudyas or Kradeuas. This is a modern annotation, not an ancient gloss.")
]
nepal=[]
for group,rows in [
("Gopāla",[("Bhūmigupta",86,0),("Jayagupta",73,3),("Dharmagupta",91,0),("Harṣagupta",67,0),("Bhīmagupta",34,0),("Maṇigupta",37,0),("Viṣṇugupta",46,0),("Jinagupta",71,0)]),
("Mahiṣapāla",[("Varasiṃha",49,0),("Jayasiṃha",71,2),("Bhuvanasiṃha",41,0)]),
("Kirāta",[("Elam",90,0),("Pelam",81,0),("Melam",89,0),("Cammim",42,0),("Dhaskam",37,0),("Valumca",31,6),("Humtim",40,8),("Hurmā",50,0),("Tuske",41,8),("Prasaphum",38,6),("Pava",46,0),("Dāsti",40,0),("Camba",71,0),("Kamkam",54,0),("Syananda",40,6),("Phukom",58,0),("Simghu",49,6),("Julam",73,3),("Lukam",40,0),("Thoram",71,0),("Thuko",83,0),("Varmma",73,6),("Gumjam",72,7),("Puska",81,0),("Tyapami",54,0),("Mugamam",58,0),("Śasaru",63,0),("Guṇṇam",74,0),("Khimbun",71,0),("Girijam",81,0),("Khuramja",78,0),("Khigu",85,0)])]:
    for name,y,m in rows: nepal.append(dict(position=len(nepal)+1,dynasty=group,name=name,years=y,months=m,source="Nepal edition",basis="Edition English translation; original numeral OCR conflicts; provisional"))
cn="大同意王 意樂 善德 最勝 長淨 持養 端嚴 近端嚴 有端嚴 極端嚴 愛樂 善樂 能捨 極捨 支車 嚴車 小海 中海 大海 瑞鳥 大瑞鳥 香草 近香草 大香草 善見 大善見 極愛 大愛 妙聲 大妙聲 作光 有威 廣大 大彌樓 有彌樓 廣慧 艷光 有艷 有大艷".split()
sa=["Mahāsaṃmata","Roca","Kalyāṇa","Varakalyāṇa","Upoṣadha","Māndhātṛ"]
chinese=[dict(position=i+1,name=n,sanskrit=sa[i] if i<len(sa) else None,source="T1450",basis="Chinese summary genealogy; first six compared to Sanskrit SBV only") for i,n in enumerate(cn)]
greek=[dict(name=n,role=r,years=y,source=s) for n,r,y,s in [
("Dionysus","Founder; counting boundary ambiguous",None,"A7/A9"),("Spatembas","Companion, appointed ruler",52,"A8"),("Boudyas","Son of Spatembas",20,"A8"),("Kradeuas","Son of Boudyas",None,"A8"),("Sandrakottos","Terminal ruler; conventional Candragupta Maurya identification",None,"A9")]]
witnesses=[
dict(region="Nepal",text="Gopālarājavaṃśāvalī",finding="8 + 3 + 32 = 43 named local rulers; Yudhiṣṭhira-era context. Local Pṛthu has a different father.",limit="Do not append overlapping local dynasties. Original numeral and manuscript collation unresolved.",sources=["Nepal archives","Nepal edition"]),
dict(region="China",text="Yijing T1450 + Xuanzang T2087",finding=f"{len(chinese)} names in the first continuous Chinese summary chain; much larger anonymous dynastic counts follow. Xuanzang records Aśoka.",limit="Chinese Buddhist translation shares transmission with Sanskrit and Tibetan Vinaya; no independent 153 list.",sources=["T1450","SBV Sanskrit","Xuanzang"]),
dict(region="Tibet",text="Blue Annals and Old Tibetan PT1286",finding="Buddhist lineage counts vary; PT1286 names local Tibetan rulers.",limit="Translation and Wylie transcription only; Tibetan manuscript folios not collated.",sources=["Blue Annals","Old Tibetan PT1286"]),
dict(region="Singapore",text="Sejarah Melayu and Singapore Stone",finding="Malay Alexander romance follows a much later tradition; inscription remains undeciphered.",limit="No Jawi collation or deciphered indigenous king list. No pre-Mauryan bridge.",sources=["Malay annals","Singapore NLB","Singapore Stone"])]
data=dict(version="R06",policy={"epoch":None,"constants_changed":False,"count_target_fitting":False,"rule":"Only source-local relationships; no candidate identity by count alone. Greek 153 is a reported quantity not the length of a verified Sanskrit register."},
sources=S,passages=passages,commentaries=comments,paths=paths,candidates=candidates,greek=greek,nepal=nepal,chinese=chinese,witnesses=witnesses,
issues=["Identify Dionysus by independent matching of traits, three successor names, and the 52/20-year reigns.","Establish whether Heracles is Kṛṣṇa and whether fifteen generations signifies a direct lineage.","Recover 148 or 149 unknown positions under alternative endpoint conventions; neither ledger is a historical reconstruction.","Collate Nepalese numeral variants and original Tibetan/Jawi manuscripts; preserve differing Buddhist counts.","Exhaustive manuscript and commentary coverage across all Purāṇas remains incomplete; prior R05 count variants stay frozen."])
Path(__file__).with_name("v06_evidence.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
print("Evidence",len(chinese),"Chinese names",len(nepal),"Nepalese names",[(p["id"],len(p["names"])-1) for p in paths])
