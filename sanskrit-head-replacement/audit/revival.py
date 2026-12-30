"""Rebuild a chapter register from the two pinned GRETIL XML transcriptions."""
import argparse
import csv
import hashlib
import re
import sys
import unicodedata
from pathlib import Path

BASE = "https://github.com/mmehner/gretil-corpus-tei/blob/bf1ec8ec247fe59ae4fa48388e4f7cab59353016/"
BOOKS = (
    ("Agni", "sa_agnipurANa.xml", "3cd8fc69e6665179b5062689e76aafdb49c35402",
     278, 291, r"% chapter \{(\d+)\}", r"AP_(\d+)\.(\d+)"),
    ("Garuda I", "sa_garuDapurANa.xml", "fe2d8caf08d9d4d24b10171d845fa35be12926f5",
     142, 204, r"śrīgaruḍamahāpurāṇam- *(\d+)", r"GarP_1,(\d+)\.(\d+(?:\*\d+)?)"),
)
COMPOUND = r"mṛtasa[ñṃn]jīv"
REVIVAL = r"sa[ñṃn]jīv|mṛtopam|mṛtavat|mṛtakalp|mṛtaprāy|punarjīv|pratyujjīv|jīvay|jīvahet|jīvitaṃdad"
HEAD = r"śir|śīr[ṣś]|siras|mastak|mūrdh|uttamāṅg|muṇḍ|kabandh|grīv|kaṇṭh|skandh|kapāl|siro|sīrṣ|moḷi|maul|cchir|cchīrṣ"
ACT = (r"sa[ṃn]dh|sandad|saṃhit|saṃyoj|yojay|saṃyuj|pratidh|pratyadh|pratisan|"
       r"pratisam|punardadh|ādadh|ārop|saṃghaṭ|saṅghaṭ|pratiṣṭhāp|sthāpay|saṃsthāp|saṃlagn|saṃyukt|anusaṃdh|saṃyoj|pratidha|sajjay|śliṣ|saṃlag|"
       r"ched|chind|chinn|chitt|chidy|kṛtt|kṛnt|nikṛt|vicch|viyoj|apahṛ|lu[nṇ]|pātit|bhinn|bhagn")
UNION = r"sa[ṃn]dhān|sandadh|sa[ṃn]dhīy|pratisa[ṃn]dh|sa[ṃn]dhat|sa[ṃn]dha[dt]"
FIELDS = ["Work","Chapter","Scope","Distinct base numbers","Compound","Revival stems",
          "Head or neck stems","Action stems","Union stems","Head near action or revival (+/-2)","Source lines"]

def scope(work, n):
    if work == "Agni":
        if n <= 285:
            return "Medical teaching"
        return {286:"Palakapya",287:"Dhanvantari resumes",291:"Dhanvantari and Agni"}.get(n,"Salihotra")
    if n < 146:
        return "Introduction"
    if n <= 167:
        return "Diagnosis"
    if n <= 174:
        return "Remedies"
    if n == 204:
        return "Suta looks back"
    if n in (197,201):
        return "Dhanvantari resumes"
    return "Other speakers"

def normalize(line):
    line = re.sub(r"<[^>]*>", "", line)
    return re.sub(r"[^a-zāīūṛṝḷṃḥñṅṇḍṭśṣ]", "", unicodedata.normalize("NFC", line.lower()))

def chapters(folder, book):
    work, name, expected, lo, hi, heading, ref = book
    data = (folder / name).read_bytes()
    digest = hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()
    if digest != expected:
        raise ValueError(f"Different source version for {name}. See README.md")
    lines = data.decode("utf-8").splitlines()
    first = {}
    for i, line in enumerate(lines):
        hit = re.search(heading, line)
        if hit:
            first.setdefault(int(hit[1]), i)
    for n in range(lo,hi+1):
        start, end = first[n], first[n+1]
        chunk = lines[start:end]
        # In Agni each half-line has an ID. In Garuda the ID follows the stanza.
        # Preserve the starred insertion and combine both copies of 160.1.
        parts, pending = {}, []
        for line in chunk:
            if "<l>" in line or re.search(ref, line):
                pending.append(line.split('<l>',1)[-1])
            hit = re.search(ref, line)
            if hit:
                assert int(hit[1]) == n, (work,n,hit[0])
                num = hit[2].lstrip('0') or "0"
                assert pending, (n,line)
                pending[-1] = pending[-1].split(hit[0])[0]
                parts.setdefault(num, []).extend(pending)
                pending = []
        base = {int(k.split('*')[0]) for k in parts}
        assert base and base == set(range(1, max(base)+1)), (work, n, base)
        text = {key:normalize(" ".join(v)) for key,v in parts.items()}
        # Cross-check the whole chapter, including titles and colophons.
        raw = normalize(" ".join(re.sub(ref+r"(?:ab|cd|ef)?", "", s) for s in chunk))
        if bool(re.search(COMPOUND, raw)) != any(re.search(COMPOUND,s) for s in text.values()):
            raise ValueError(f"Extra compound outside verse labels in {work} {n}")
        yield n, text, parts, len(base), f"{BASE}{name}#L{start+1}-L{end}"

def rows(folder, show=False):
    for book in BOOKS:
        work = book[0]
        units, sections = [], []
        for n, text, parts, count, link in chapters(folder,book):
            sections.append((n, count, link, list(text)))
            units.extend((n,k,t,parts[k]) for k,t in text.items())
        hits = [{i for i,(_,_,s,_) in enumerate(units) if re.search(pat,s)}
                for pat in [COMPOUND, REVIVAL, HEAD, ACT, UNION]]
        near = {i for i in hits[2] if any(j in hits[1] or j in hits[3] for j in range(i-2,i+3))}
        if show:
            for i in sorted(hits[0] | hits[1] | hits[4] | near):
                print(work, units[i][0], units[i][1], file=sys.stderr)
                for n, key, _, lines in units[max(0,i-2):i+3]:
                    print(f" {n}.{key}",re.sub('<[^>]*>', '', ' '.join(lines)),file=sys.stderr)
        pos = 0
        for n,count,link,keys in sections:
            matches = [" ".join(k for j,k in enumerate(keys,pos) if j in indices)
                       for indices in hits + [near]]
            yield [work,n,scope(work,n),count,*matches,link]
            pos += len(keys)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--context", action="store_true", help="Print candidates with two neighbors each way to stderr")
    args = parser.parse_args()
    writer = csv.writer(sys.stdout,lineterminator="\n")
    writer.writerow(FIELDS)
    writer.writerows(rows(args.folder, args.context))
