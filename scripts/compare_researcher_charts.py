#!/usr/bin/env python3
"""Reproduce published-vs-native charts from archived, unmodified native outputs.
Null denotes unpublished. No model fitting or epoch adjustment."""
from pathlib import Path
import json,csv,math
from researcher_witnesses import WITNESSES, CLAIM_KEYS
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'engine/derived'
def read(p):
    with p.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def arc(a,b):return (a-b+180)%360-180
bodies=['Sun','Moon','Mercury','Venus','Mars','Jupiter','Saturn','Rahu','Ketu','Lagna']
signs=['Meṣa','Vṛṣabha','Mithuna','Karkaṭa','Siṃha','Kanyā','Tulā','Vṛścika','Dhanus','Makara','Kumbha','Mīna']
naks=read(D/'nakshatra_sectors.csv')
audit=json.loads((ROOT/'audit/residual_audit.json').read_text())
reference={x['body']:float(x['longitude_deg']) for x in read(D/'reference_birth_chart_alignments.csv') if x['subject']=='Krishna'}
gates=read(D/'researcher_gate_diagnostics.csv')
dated=read(D/'dated_candidate_alignments.csv')
def exact(v):return {'lon':v,'sign':int(v//30),'status':'degree'}
def sign(v,status='sign'):return {'lon':None,'sign':v,'status':status}
raman={k:exact(v) for k,v in audit['published_raman'].items()};raman['Lagna']=exact(50)
rao={k:sign(v) for k,v in audit['reported_rao_signs'].items()};rao.update({'Ketu':sign(0,'inferred antipode'),'Lagna':sign(1)})
fagan={k:sign(v) for k,v in audit['reported_fagan_signs'].items()};fagan.update({'Ketu':sign(0,'inferred antipode'),'Lagna':sign(1,'reported Rao configuration')})
authors=[
('Raman','B.V. Raman','19/20 July 3228 BCE','3102 BCE',raman,'Published degree chart, transcribed from Notable Horoscopes pp. 1–5.','https://archive.org/download/NotableHoroscopesBVR/Notable%20Horoscopes.pdf'),
('Rao','B. Suryanarain Rao','Śrīmukha (cyclic year)','Traditional Kali context',rao,'Sign-only positions reported by Raman, not independently recovered from Royal Horoscopes. No absolute date or precise time.', 'https://archive.org/download/NotableHoroscopesBVR/Notable%20Horoscopes.pdf'),
('Fagan','Cyril Fagan','4 July 3251 BCE','February 3125 BCE',fagan,'Sign-only configuration reported in Raman pp. 4–5; Lagna follows Rao configuration, not independently documented.','https://archive.org/download/NotableHoroscopesBVR/Notable%20Horoscopes.pdf'),
('Bansal','Arun K. Bansal','21 July 3228 BCE','18 February 3102 BCE',{ 'Moon':sign(1,'Rohiṇī implies Taurus; not an observed degree')},'Press report specifies Rohiṇī, dark Aṣṭamī, Bhādrapada and midnight. No complete planetary chart, tilt or zodiac zero.','https://www.outlookindia.com/society/krishna-b-july-21-3228-bc-news-225095'),
('Gyananand','Swami Gyananand Saraswati','21 July 3227 BCE','18 February 3102 BCE',{},'Conference news report gives chronology but no numerical natal chart. Unpublished positions remain blank.','https://timesofindia.indiatimes.com/articleshow/844211.cms'),
('Rajaram','N.S. Rajaram','3200–3000 BCE (period, not a birth date)','Not fixed',{},'Historical period estimate, not a natal horoscope. Neither a specific birth date nor graha observations.','https://hinduperspective.com/2013/12/01/a-search-for-the-historical-krishna-n-s-rajaram/')]
# Published claims and separately tested textual gates. A missing claim is not a failure.
claims={
 'Raman':{
  'season_month':'Rainy season / Śrāvaṇa tradition; Śrīmukha cyclic year.',
  'rohiṇī':'Rohiṇī (identifies Bhāgavata 10.3.1); published Moon 47°42′.',
  'ashtami':'Dark Aṣṭamī, cited Viṣṇu Purāṇa and Harivaṃśa.',
  'time':'Midnight / rising Moon; Taurus lagna in published chart.',
  'chronology':'125-year duration and Kali epoch; traditional backward 126th-year count.',
  'other':'Matsya 271.51–52 citation not authenticated in retrieved chapter. No independently established Harṣaṇa or Wednesday claim.'},
 'Rao':{
  'season_month':'Śrāvaṇa; Śrīmukha cyclic year; elapsed Dvāpara 863,874 years 4 months 22 days (as reported by Raman).',
  'rohiṇī':'Rohiṇī described; Moon in Vṛṣabha by sign only.',
  'ashtami':'Dark Aṣṭamī described; sign ranges alone cannot establish it.',
  'time':'Midnight; Taurus lagna reported; actual clock unavailable.',
  'chronology':'Kali follows departure; no independently specified civil birth or departure date.',
  'other':'No exact Harṣaṇa, weekday, Moonrise or degree chart recovered.'},
 'Fagan':{
  'season_month':'Sun in Siṃha in the reported sign search; no independently recovered lunar-month rule.',
  'rohiṇī':'Moon in Vṛṣabha reported by Raman; nakṣatra not uniquely determined by sign.',
  'ashtami':'Rao-like natal configuration reported; no independently recovered exact tithi test.',
  'time':'Lagna follows Rao configuration as reported; birth clock and Moonrise not independently recovered.',
  'chronology':'Search 4000–2000 BCE; departure February 3125 BCE is 23 year-labels before 3102 BCE.',
  'other':'Slow-graha and node signs were search targets; precise source algorithm / yoga / weekday unavailable.'},
 'Bansal':{
  'season_month':'Bhādrapada reported; exact calendar convention unavailable.',
  'rohiṇī':'Rohiṇī reported; implies Taurus Moon but no published longitude.',
  'ashtami':'Dark Aṣṭamī reported.',
  'time':'Midnight / rising Moon; precise zodiac zero and clock convention unavailable.',
  'chronology':'Back-count from 18 February 3102 BCE at 14:00; report also mentions 3327 BCE, not 125 years before 3102 BCE.',
  'other':'No published degree chart, Harṣaṇa or Wednesday claim; software outputs unavailable.'},
 'Gyananand':{
  'season_month':'No auditable solar longitude or lunar-month convention in recovered report.',
  'rohiṇī':'No numerical lunar mansion or longitude supplied in recovered report.',
  'ashtami':'No numerical tithi computation supplied in recovered report.',
  'time':'No reproducible birth-clock, lagna or Moonrise calculation; midnight is our diagnostic assumption.',
  'chronology':'Scriptural age at war, 36-year post-war interval, Kali-year count; 18 February 3102 BCE 14:27:30 reported.',
  'other':'No precise planetary, yoga or weekday output; textual chronology chain not independent observations.'},
 'Rajaram':{
  'season_month':'Literary season / rainfall and precession argument (~70 days × 72 years/day); not a natal solar longitude.',
  'rohiṇī':'No natal nakṣatra position supplied.',
  'ashtami':'No natal tithi supplied.',
  'time':'No birth date or clock; no natal lagna or Moonrise observation.',
  'chronology':'Broad life period 3200–3000 BCE; generational estimate 138 × 20 + 330 ≈ 3090 BCE.',
  'other':'Not a natal horoscope; geological/archaeological and genealogical premises are contextual hypotheses.'}
}
gate_defs=[
 ('solar','Siṃha solar window','Viṣṇu 5.1.77–78 / Harivaṃśa variant; proxy, not lunar month','Sun',120,150),
 ('rohiṇī','Rohiṇī','Bhāgavata 10.3.1 identification / Harivaṃśa apparatus','Moon',40,160/3),
 ('ashtami','Kṛṣṇa Aṣṭamī','Viṣṇu 5.1.77–78; ritual witnesses distinct','Aṣṭamī',264,276),
 ('yoga','Harṣaṇa yoga','Garga 1.11.23–24 only','Harṣaṇa',520/3,560/3),
 ('lagna','Vṛṣabha lagna','Garga 1.11.23–24 only','Vṛṣabha lagna',30,60)]
def boundary_dist(v,si):
    if v is None or si is None:return None
    lo=30*si;hi=lo+30
    return 0.0 if lo<=v<hi else min(abs(arc(v,lo)),abs(arc(v,hi)))
def native_rows(g):
    return {b:float(g['Vṛṣabha lagna_mid_deg' if b=='Lagna' else b+'_mid_deg']) for b in bodies}
def cmp(src,native=None):
    rows=[]
    for b in bodies:
        s=src.get(b,{})
        v=native[b] if native else None; p=s.get('lon'); si=s.get('sign')
        c=reference[b]
        src_sun=src.get('Sun',{}).get('lon')
        rows.append({'body':b,'source_lon':p,'source_sign':si,'source_status':s.get('status','not published'),
            'native_lon':v,'native_sign':int(v//30) if v is not None else None,
            'signed_residual':arc(v,p) if p is not None and v is not None else None,
            'sign_match':int(v//30)==si if si is not None and v is not None else None,
            'sign_boundary_miss_deg':boundary_dist(v,si),
            'solar_relative_residual_deg':arc((v-native['Sun'])%360,(p-src_sun)%360) if v is not None and p is not None and src_sun is not None else None,
            'common_lon':c,'common_sign':int(c//30),
            'common_residual':arc(c,p) if p is not None else None,
            'source_minus_common_deg':arc(p,c) if p is not None else None,
            'common_sign_match':int(c//30)==si if si is not None else None,
            'common_sign_boundary_miss_deg':boundary_dist(c,si),
            'common_solar_relative_residual_deg':arc((c-reference['Sun'])%360,(p-src_sun)%360) if p is not None and src_sun is not None else None,
            'native_minus_common_deg':arc(v,c) if v is not None else None})
    return rows
def source_gate_values(src):
    x={k:v.get('lon') for k,v in src.items()}
    sun=x.get('Sun');moon=x.get('Moon')
    return {'solar':sun,'rohiṇī':moon,'ashtami':(moon-sun)%360 if sun is not None and moon is not None else None,
            'yoga':(moon+sun)%360 if sun is not None and moon is not None else None,'lagna':x.get('Lagna')}
def karana(e):
    k=int(e%360//6)
    return 'Kiṃstughna' if k==0 else ('Śakuni','Catuṣpada','Nāga')[k-57] if k>=57 else ('Bava','Bālava','Kaulava','Taitila','Gara','Vaṇija','Viṣṭi')[(k-1)%7]
# Calendar labels match the existing engine/reproduce.py equal 27-segment and tithi names.
yogas=("Vishkambha","Priti","Ayushman","Saubhagya","Shobhana","Atiganda","Sukarman","Dhriti","Shula","Ganda","Vriddhi","Dhruva","Vyaghata","Harshana","Vajra","Siddhi","Vyatipata","Variyana","Parigha","Shiva","Siddha","Sadhya","Shubha","Shukla","Brahma","Indra","Vaidhriti")
tithis=("Pratipada","Dvitiya","Tritiya","Chaturthi","Panchami","Shashthi","Saptami","Ashtami","Navami","Dashami","Ekadashi","Dvadashi","Trayodashi","Chaturdashi")
def classification(key,v):
    if v is None:return None
    if key in ('solar','lagna'):return signs[int(v//30)]
    if key=='rohiṇī':return naks[int(v*27/360)]['nakshatra']+' pāda '+str(int(v*108/360)%4+1)
    if key=='ashtami':
        i=int(v//12);p='Śukla' if i<15 else 'Kṛṣṇa'
        return p+' '+(tithis[i%15] if i%15<14 else 'Pūrṇimā' if i<15 else 'Amāvāsyā')
    if key=='yoga':return yogas[int(v*27/360)]
def gate_results(g,src):
    out=[]
    sv=source_gate_values(src)
    for key,label,witness,col,lo,hi in gate_defs:
        v=float(g[col+'_mid_deg']);p=sv[key]
        out.append(dict(key=key,label=label,witness=witness,lower_deg=lo,upper_deg=hi,native_deg=v,
                        native_pass=lo<=v<hi,native_classification=classification(key,v),source_chart_classification=classification(key,p),midnight_miss_deg=float(g[col+'_mid_miss_deg']),
                        best_individual_miss_deg=float(g[col+'_best_individual_miss_deg']),
                        source_chart_deg=p,source_chart_pass=lo<=p<hi if p is not None else None))
    return dict(angular=out,weekday=g['weekday'],wednesday=g['weekday']=='Wednesday',
                moonrise_geo_min=float(g['geo_rise_offset_min']) if g['geo_rise_offset_min'] else None,
                moonrise_center_min=float(g['center_rise_offset_min']) if g['center_rise_offset_min'] else None,
                moonrise_limb_min=float(g['limb_rise_offset_min']) if g['limb_rise_offset_min'] else None,
                limb_within_muhurta=abs(float(g['limb_rise_offset_min']))<=48 if g['limb_rise_offset_min'] else None,
                karana=karana(float(g['Aṣṭamī_mid_deg'])),joint_hits=int(g['joint_angular_hits_97']))
records=[];flat=[];summary=[];consolidated=[]
for key,name,birth,departure,src,note,url in authors:
    branches=[]
    for g in gates:
        if g['author']!=key:continue
        n=native_rows(g)
        rows=cmp(src,n)
        classical=[r['signed_residual'] for r in rows[:7] if r['signed_residual'] is not None]
        indep=[r for r in rows[:8] if r['sign_match'] is not None]
        branches.append({'label':g['calendar']+' · local apparent midnight','calendar':g['calendar'],'native':n,'rows':rows,'gate':g,
            'rms':math.sqrt(sum(x*x for x in classical)/len(classical)) if len(classical)==7 else None,
            'matches':sum(r['sign_match'] for r in indep),'total':len(indep),'text_gates':gate_results(g,src)})
        flat.extend({'author':key,'mode':g['calendar'],**r} for r in rows)
    common=cmp(src)
    if not branches:flat.extend({'author':key,'mode':'Undated reference; not same-date',**r} for r in common)
    record={'key':key,'name':name,'birth':birth,'departure':departure,'source':src,'note':note,'url':url,'branches':branches,'common':common,'claims':claims[key],'source_chart_gate_values':source_gate_values(src),'empty_source_layout':key in ('Bansal','Gyananand','Rajaram')}
    records.append(record)
    desc='; '.join(f"{b['calendar']}: "+(f"{b['rms']:.3f}° RMS, " if b['rms'] is not None else '')+(f"{b['matches']}/{b['total']} signs, " if b['total'] else '')+f"{b['gate']['joint_angular_hits_97']}/97 joint angular passes" for b in branches) or 'No dated native calculation'
    cr=[r for r in common[:8] if r['common_sign_match'] is not None]
    summary.append({'author':name,'birth':birth,'departure':departure,'source_coverage':f"{len(src)} of 10 positions (including any inferred points)",
                    'date_comparison':desc,'common_sign_agreement':f"{sum(r['common_sign_match'] for r in cr)}/{len(cr)} known independent signs (different/undated time)" if cr else 'Not scorable'})
    for b in (branches or [None]):
        row={'author':name,'birth':birth,'departure':departure,'calendar':b['calendar'] if b else 'Undated / no exact proposed date',
             **{'claim_'+k:v for k,v in claims[key].items()}}
        for r in (b['rows'] if b else common):
            for field,value in r.items():
                if field!='body':row[r['body']+'_'+field]=value
        for i,(k,label,witness,col,lo,hi) in enumerate(gate_defs):
            row[k+'_source_chart_deg']=source_gate_values(src)[k]
            for field in ('native_deg','native_pass','native_classification','midnight_miss_deg','best_individual_miss_deg','source_chart_classification','source_chart_pass'):
                row[k+'_'+field]=b['text_gates']['angular'][i][field] if b else None
        for field in ('weekday','wednesday','moonrise_geo_min','moonrise_center_min','moonrise_limb_min','limb_within_muhurta','karana','joint_hits'):
            row[field]=b['text_gates'][field] if b else None
        for wk,(label,refs,interpretation) in WITNESSES.items():
            row['witness_'+wk+'_refs']=refs
            row['witness_'+wk+'_interpretation']=interpretation
        row['lunar_month']='Not independently verified; solar proxy only'
        row['linked_chronology']='Not established by a single natal chart'
        consolidated.append(row)
out={'authors':records,'signs':signs,'common_native':reference,'summary':summary,
     'gate_definitions':gate_defs,'witnesses':WITNESSES,'claim_witness_keys':CLAIM_KEYS,'dated_references':{y:{r['body']:float(r['longitude_deg']) for r in dated if r['seed']==y} for y in ('3227','4533')}}
(D/'researcher_chart_comparison.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
with (D/'researcher_chart_comparison.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(flat[0]));w.writeheader();w.writerows(flat)
with (D/'researcher_comparison_summary.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
with (D/'researcher_consolidated_full.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(consolidated[0]));w.writeheader();w.writerows(consolidated)
print('Authors',len(records),'comparisons',len(flat),'dated branches',sum(len(x['branches']) for x in records))
