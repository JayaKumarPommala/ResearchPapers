#!/usr/bin/env python3
"""Generate the offline HTML research explorer from committed data; stdlib only."""
import csv
import hashlib
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def text(p):
    return (ROOT / p).read_text(encoding="utf-8-sig")
def read_json(p):
    return json.loads(text(p))
def rows(p):
    with (ROOT / p).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def inline(s):
    # Restricted, escaped Markdown subset used by the archived authored reports.
    # Only HTTP(S) and safe relative links are emitted.
    slots = []
    def put(v):
        slots.append(v)
        return f"\x00{len(slots)-1}\x00"
    s = re.sub(r"`([^`]+)`", lambda m: put("<code>"+html.escape(m[1])+"</code>"), s)
    def link(m):
        href = m[2]
        if not (href.startswith(("https://","http://")) or re.fullmatch(r"[\w./#-]+",href)):
            return m[1]
        # Reports in research/ have relative paths interpreted from root if any.
        return put('<a href="'+html.escape(href,quote=True)+'">'+html.escape(m[1])+"</a>")
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, s)
    s = html.escape(s)
    s = re.sub(r"\*\*([^*]+)\*\*",r"<strong>\1</strong>",s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)",r"<em>\1</em>",s)
    s = re.sub(r"(https?://[^\s<>]+)",lambda m:'<a href="'+m[0].rstrip(".,;")+'">'+m[0].rstrip(".,;")+"</a>"+m[0][len(m[0].rstrip(".,;")):],s)
    return re.sub(r"\x00(\d+)\x00",lambda m:slots[int(m[1])],s)

def render_md(source):
    lines=source.splitlines();out=[];i=0
    while i<len(lines):
        a=lines[i]
        if not a.strip():i+=1;continue
        marker=re.fullmatch(r"<!-- AUTHOR_CHART ([A-Za-z]+) -->",a)
        if marker:
            out.append('<section class="research-chart-block" id="author-chart-'+marker[1]+'"></section>');i+=1;continue
        if a=="<!-- AUTHOR_SUMMARY -->":
            out.append('<div id="author-summary-table"></div>');i+=1;continue
        if a.startswith("```"):
            i+=1;block=[]
            while i<len(lines) and not lines[i].startswith("```"):
                block.append(lines[i]);i+=1
            i+=1;out.append("<pre><code>"+html.escape("\n".join(block))+"</code></pre>");continue
        if a.startswith("|") and i+1<len(lines) and re.fullmatch(r"[| :\-]+",lines[i+1]):
            def cells(line):return [inline(x.strip()) for x in line.strip().strip("|").split("|")]
            labels=[x.strip().replace("**","").replace("`","") for x in a.strip().strip("|").split("|")]
            heads=cells(a);i+=2;body=[]
            while i<len(lines) and lines[i].startswith("|"):
                body.append("<tr>"+"".join('<td data-label="'+html.escape(labels[j] if j<len(labels) else "Value",quote=True)+'">'+x+"</td>" for j,x in enumerate(cells(lines[i])))+"</tr>");i+=1
            out.append('<div class="table-wrap"><table><thead><tr>'+"".join("<th>"+x+"</th>" for x in heads)+"</tr></thead><tbody>"+"".join(body)+"</tbody></table></div>");continue
        if a.startswith("> "):
            block=[]
            while i<len(lines) and lines[i].startswith("> "):
                block.append(html.escape(lines[i][2:]))
                i+=1
            lang="sa" if any(re.search(r"[\u0900-\u097f]", x) for x in block) else "sa-Latn"
            out.append('<blockquote class="sanskrit-lines" lang="'+lang+'">'+"\n".join(block)+"</blockquote>")
            continue
        h=re.match(r"^(#{1,6}) (.*)",a)
        if h:
            n=min(6,len(h[1])+2);out.append(f"<h{n}>"+inline(h[2])+f"</h{n}>");i+=1;continue
        if re.match(r"^(- |\d+\. )",a):
            ordered=bool(re.match(r"^\d+\. ",a));kind="ol" if ordered else "ul";items=[]
            pat=r"^\d+\. " if ordered else r"^- "
            while i<len(lines) and re.match(pat,lines[i]):
                items.append("<li>"+inline(re.sub(pat,"",lines[i]))+"</li>");i+=1
            out.append(f"<{kind}>"+"".join(items)+f"</{kind}>");continue
        out.append("<p>"+inline(a.lstrip("> ").strip())+"</p>");i+=1
    return "\n".join(out)

exclude={".nojekyll","index.html","MANIFEST.json","engine/constraint_rerun_witnesses.jsonl.gz","engine/libdbm.so","engine/inverse.log","engine/pin.log"}
files=[]
for f in sorted(ROOT.rglob("*")):
    rel=f.relative_to(ROOT).as_posix()
    if not f.is_file() or rel in exclude or rel.startswith("qa/") or any(x in (".git",".venv","__pycache__","audit_output") for x in f.relative_to(ROOT).parts) or f.suffix in (".so",".pyc",".dylib",".dll"):
        continue
    files.append({"path":rel,"bytes":f.stat().st_size,"sha256":hashlib.sha256(f.read_bytes()).hexdigest()})
(ROOT/"MANIFEST.json").write_text(json.dumps({"files":files},indent=2)+"\n")
data={
    "twins":rows("engine/derived/illustrative_twin_alignments.csv"),
    "twin_births":rows("engine/derived/illustrative_twin_summaries.csv"),
    "researcher_charts":read_json("engine/derived/researcher_chart_comparison.json"),
    "researcher_dates":rows("engine/derived/researcher_date_diagnostics.csv"),
    "births":rows("engine/derived/reference_birth_timing_and_lunar_details.csv"),
    "reference":rows("engine/derived/reference_birth_chart_alignments.csv"),
    "nominal":rows("engine/derived/all_nominal_seed_alignments.csv"),
    "nominal_births":rows("engine/derived/all_nominal_seed_birth_summaries.csv"),
    "dated":rows("engine/derived/dated_candidate_alignments.csv"),
    "dated_constraints":rows("engine/derived/dated_candidate_constraints.csv"),
    "dated_rms":rows("engine/derived/dated_candidate_RMS.csv"),
    "angular":rows("engine/derived/angular_residuals.csv"),
    "constraints":rows("engine/derived/constraint_register.csv"),
    "nakshatras":rows("engine/derived/nakshatra_sectors.csv"),
    "audit":read_json("audit/residual_audit.json"),
    "summary":read_json("engine/derived/comparison_summary.json"),
    "files":files,
    "archive":read_json("engine/archive_parts/manifest.json"),
}
group=read_json("engine/constraint_rerun_results.json")
data["run"]={k:v for k,v in group.items() if k!="groups"}
data["groups"]=[{"count":g["count"],"min":g["min"],"max":g["max"],**{k:g["example"][k] for k in ["source","seed","tier","mode","month","paksha","gap_sunrises","midnight_delta_min","relative"]}} for g in group["groups"]]
verify=read_json("engine/constraint_rerun_verification.json")
data["verification"]={k:v for k,v in verify.items() if k!="checks"}
# Escape script-closing and HTML-significant sequences in serialized data.
payload=json.dumps(data,ensure_ascii=False,separators=(",",":"),allow_nan=False).replace("<","\\u003c").replace(">","\\u003e").replace("&","\\u0026")
template=text("scripts/dashboard_template.html")
for key,path in [
 ("REGISTER","research/Birth_Text_Constraint_Register.md"),
 ("VERSES","research/Selected_Sanskrit_Verses.md"),
 ("CORPUS","research/Sanskrit_Verse_Corpus.md"),
 ("COMPLETE_CORPUS","research/Complete_Sanskrit_Research_Corpus.md"),
 ("RESEARCHERS","research/Comparative_Chronology.md"),
 ("TWINS","research/Twin_Chart_Sensitivity.md"),
 ("AUDIT","research/Planetary_Residual_Audit.md"),
 ("ENGINE","engine/README.md"),
 ("RERUN","engine/CONSTRAINT_RERUN_README.md"),
 ("DATES","engine/archived_date_scan/README.md"),
 ("OPT","archive/optimization/ENGINE_OPTIMIZATION_REPORT.md")
]:
    template=template.replace("<!-- "+key+" -->",render_md(text(path)))
template=template.replace("/* EMBEDDED DATA */",payload)
(ROOT/"index.html").write_text(template,encoding="utf-8")
print(f"Dashboard: {len(template.encode('utf-8')):,} bytes, {len(files)} inventoried files.")
