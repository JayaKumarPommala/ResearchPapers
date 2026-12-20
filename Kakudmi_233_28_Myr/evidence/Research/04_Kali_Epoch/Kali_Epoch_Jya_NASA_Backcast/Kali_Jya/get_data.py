"""Retrieve missing JPL Horizons element records at the fixed modern instant.

Fieldbook chapters 07  |  Kali_Jya

The archive already contains the replies in NASA. The helper checks for the data
marker before invoking curl. A missing marker can trigger an internet request and
a replacement of that response. Inspect the saved frame and time in each reply
before using inverse.py.

Study packages: numpy pyerfa   curl is needed only for uncached requests.
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 get_data.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.
"""

from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess


def fetch(item):
    """Use the cached orbital elements when possible. Return the body label and exact
    query URL for the request log."""
    name, target, center = item
    url = f"https://ssd.jpl.nasa.gov/api/horizons.api?format=text&COMMAND={target}&CENTER=500%40{center}&EPHEM_TYPE=ELEMENTS&TLIST=2461390.0&OUT_UNITS=AU-D&CSV_FORMAT=YES"
    file = Path('NASA') / (name + '.txt')
    # Reuse archived replies with an element marker so an ordinary run requires no
    # download. Validate their frame when parsing.
    if not file.exists() or '$$SOE' not in file.read_text():
        subprocess.run(
            ['curl', '-sSL', '--max-time', '40', '--retry', '2', url, '-o', str(file)],
            check=True,
        )
    txt = file.read_text()
    print(
        name,
        txt[txt.find('JDTDB,') : txt.find('$$EOE')][:600] if '$$SOE' in txt else txt[:400],
        flush=True,
    )
    return name + ' ' + url


if __name__ == '__main__':
    jobs = [
        (n, i, 10)
        for i, n in enumerate(['Mercury', 'Venus', 'EMB', 'Mars', 'Jupiter', 'Saturn'], 1)
    ] + [('Moon', 301, 399), ('Earth', 399, 10)]
    with ThreadPoolExecutor(4) as pool:
        Path('NASA/requests.txt').write_text('\n'.join(pool.map(fetch, jobs)) + '\n')
