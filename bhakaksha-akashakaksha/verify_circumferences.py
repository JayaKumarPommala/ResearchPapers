#!/usr/bin/env python3
"""Exact native Siddhāntic circumference reconstruction; no external dependencies."""
from fractions import Fraction
from pathlib import Path
import csv

REGISTER = Path(__file__).with_name("circumference_register.csv")

def reconstruct(years, lunar_revolutions, lunar_circumference):
    sky = lunar_revolutions * lunar_circumference
    sun = Fraction(sky, years)
    bha = 60 * sun
    return sun, bha, sky, Fraction(sky, bha)

def main():
    with REGISTER.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 4
    for row in rows:
        sun, bha, sky, ratio = reconstruct(
            int(row["period_solar_years"]),
            int(row["lunar_revolutions"]),
            int(row["lunar_circumference_yojanas"]),
        )
        assert sun == Fraction(row["solar_circumference_yojanas"])
        assert bha == Fraction(row["bhakaksha_yojanas"])
        assert sky == int(row["akashakaksha_yojanas"])
        assert ratio == Fraction(row["sky_to_bha_ratio"])
        assert bha / sun == 60
        print(f'{row["system"]}: Sun={sun}, Bha={bha}, Sky={sky}, Sky/Bha={ratio}; PASS')
    ss = next(r for r in rows if r["system"] == "Surya Siddhanta")
    assert int(ss["bhakaksha_yojanas"]) - 60 * 4_331_500 == 12
    print("SS rounded solar circumference difference: 12 yojanas; PASS")
    print("All four records verified; Siddhanta Siromani count is reconstructed, not independently attested here.")

if __name__ == "__main__":
    main()
