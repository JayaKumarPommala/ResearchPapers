"""Reproduce arithmetic from published summary values; no fitted geological dates."""
import math
from decimal import Decimal as D

A = D("1972.949127")
B = A - D("17.064")
assert B == D("1955.885127")
W = A-B
print("Frozen windows, older to younger (Ma)")
for name, low, high in [("older control", A, A+W), ("target", B,A), ("younger control",B-W,B)]:
    print(name,low,high)
print("\nPublished age limits, not probability distributions")
for name,age,error in [("Pudozhgora",1984,8),("Suna River Canyon",1976,9),("Unoi",1970,3),("Konchezero (age only)",1963,6)]:
    lo,hi = D(age-error), D(age+error)
    print(name,lo,hi,"A included",lo<=A<=hi,"B included",lo<=B<=hi,"target overlap",max(D(0),min(hi,A)-max(lo,B)))
print("\nRate-equivalent precession periods (years)")
for name,k,e in [("Joffre",108.6,8.5),("Dagushi obliquity",98.12,1.07),("Dagushi TimeOptMCMC",95.20,1.68),("Xiamaling",85.79,2.72)]:
    print(name,*(f"{1296000/x:.1f}" for x in (k,k+e,k-e)))
def sep(phi1,lon1,phi2,lon2):
    a,b,c,d=map(math.radians,(phi1,lon1,phi2,lon2))
    return math.degrees(math.acos(max(-1,min(1,math.sin(a)*math.sin(c)+math.cos(a)*math.cos(c)*math.cos(b-d)))))
theta=sep(60.9,144.8,44.4,101.5)
assert 30.20<theta<30.21
print("\nKarelia apparent pole separation (deg)",f"{theta:.6f}")
print("Geometric confidence-cap endpoint span, not a formal confidence interval:",f"{theta-6.8-6.3:.3f}",f"{theta+6.8+6.3:.3f}")
print("Nominal separation / 10 Myr, not a measured rate:",f"{theta/10:.3f}")
print("Equivalent surface arc / 10 Myr (cm/yr), not the plate or TPW velocity:",f"{6371000*math.radians(theta)/1e7*100:.3f}")
print("Huronian last-unit lower age bound minus A (Myr):", D(2220)-A)
print("Joffre before A (Myr):", D(2460)-A)
print("Dagushi 1787 after A (Myr):", A-D(1787))
print("Surumu GAD paleolatitude magnitude from I=39.4 deg:",f"{math.degrees(math.atan(math.tan(math.radians(39.4))/2)):.3f}")
