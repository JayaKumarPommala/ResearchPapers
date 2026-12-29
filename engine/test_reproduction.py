"""Regression against archived native comparison (after reproduce.py)."""
import csv
import hashlib
import json
from pathlib import Path
from math import isclose
P=Path(__file__).resolve().parent
D=P/'derived'
assert hashlib.sha256((P/'native_model.py').read_bytes()).hexdigest()=='15d6b80027a5f5c0de2b6ba830eb7350899dea329e2fbf1c4955508eccfbb637'
j=json.loads((D/'comparison_summary.json').read_text())
assert j['distinct_nominal_seeds']==17
assert j['date_difference_years']==1306
assert j['reference_day_difference']==477037
for x,want in zip(j['dated_comparison'],(32.04723370530693,9.542289796885385)):
    assert isclose(x['closest_nominal_RMS_deg'],want,abs_tol=1e-4)
for filename,n in [('reference_birth_chart_alignments.csv',50),
                   ('all_nominal_seed_alignments.csv',850),('dated_candidate_alignments.csv',20),
                   ('nakshatra_sectors.csv',27)]:
    rows=list(csv.DictReader((D/filename).open(encoding='utf-8-sig')))
    assert len(rows)==n,(filename,len(rows))
    if 'longitude_deg' in rows[0]:
        assert all(0<=float(r['longitude_deg'])<360 and 1<=int(r['pada'])<=4 for r in rows)
print('PASS: unchanged kernel; date difference; both RMS values; 50/850/20 chart alignments; 27 nakshatra sectors.')
