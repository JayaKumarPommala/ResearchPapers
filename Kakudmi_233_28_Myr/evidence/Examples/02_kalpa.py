r"""Chapter 02 • The kalpa and its junctions

Build the full duration from the smallest weighted share and account for every
junction.

Run from any directory with Python 3.10 or newer.
    python -X utf8 02_kalpa.py

No files, network access or third-party packages are required. Inputs are fixed
so the printed output can be compared with the chapter. Change one value at a
time in a copy. The assertions check the original benchmark and may need to
change with your inputs.

Reading the calculation
-----------------------
Below are the chapter equations in TeX and their derivations. The code demonstrates
selected steps. For the rendered equations and the complete research scripts, open
Book/02_kalpa.html in the extracted folder.

02.01  A weighted cycle
    M=12{,}000\cdot360,\qquad Y_i=M\frac{w_i}{4+3+2+1}

    The convention assigns 360 human years to each divine year. Multiplication
    converts the four-age total to 4,320,000 years.

    The weights sum to ten, so a unit share is 432,000 years. Multiply by 4, 3, 2 and
    1. Running totals are 1,728,000, 3,024,000, 3,888,000 and 4,320,000.

    The dawns and twilights are included in these weights. Adding them again would
    break the final sum.


02.02  Why fifteen junctions make six cycles
    S=\frac{4}{10}M,\quad 15S=6M=60Y_{\mathrm{Kali}}

    Fourteen consecutive intervals leave thirteen interior gaps. Counting one opening
    and one closing junction gives fifteen.

    Each junction has Kṛta length, or four Kali shares. Fifteen times four gives
    sixty shares. Ten such shares make one mahāyuga.

    Convert the answer both ways. Six mahāyugas and sixty Kali durations each give
    25,920,000 years. Sixty mahāyugas would be ten times as long.


02.03  Day, night and longer narratives
    K=(14\cdot71+15\cdot0.4)M=1000M,\qquad K_{\mathrm{day+night}}=2K

    Each of fourteen Manus contributes 71 cycles, giving 994. Add six from the
    junctions to complete 1,000.

    Multiply by M to obtain 4.32 billion solar years for the day. An equal night
    gives 8.64 billion years per complete day and night.

    Nine and ten kalpas contain 9,000 and 10,000 mahāyugas. Counting only the
    junctions across nine gives 54 M by arithmetic. A textual rule selecting only
    those junctions has not been established.

Reference output with the supplied inputs
-----------------------------------------
    Krta      1,728,000 years   through 1,728,000
    Treta     1,296,000 years   through 3,024,000
    Dvapara     864,000 years   through 3,888,000
    Kali        432,000 years   through 4,320,000
    Day 4,320,000,000 years   Day and night 8,640,000,000 years
"""


def main():
    """Evaluate the worked example and print intermediate quantities in their stated units."""
    # The ten shares already include twilight. No extra dawn is added here.
    M = 12_000 * 360
    ages = [M * w // 10 for w in (4, 3, 2, 1)]
    assert sum(ages) == M
    total = 0
    for name, duration in zip(("Krta", "Treta", "Dvapara", "Kali"), ages):
        total += duration
        print(f"{name:8} {duration:10,} years   through {total:,}")
    # Fourteen intervals have thirteen inner junctions and two outer ones.
    junctions = 15 * ages[0]
    assert junctions == 60 * ages[-1] == 6 * M
    day = 14 * 71 * M + junctions
    print(f"Day {day:,} years   Day and night {2*day:,} years")
    assert day == 1000 * M


if __name__ == "__main__":
    main()
