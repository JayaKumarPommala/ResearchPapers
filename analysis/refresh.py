from pathlib import Path
import pandas as pd
import re
page=Path(__file__).resolve().parents[1]/'docs/index.html'
rows=pd.read_csv(page.parent/'data/summary.csv').to_json(orient='records')
html,n=re.subn(r'^const data=.*?;$','const data='+rows+';',page.read_text(),flags=re.M)
assert n==1
page.write_text(html)
