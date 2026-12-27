"""Independent circular, coplanar approximation to Waltham 2015 eqs. 13-15.
It does not duplicate the unpublished interpolation grid or Berger eq. 10."""
import math
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
g=[4.257,7.457,17.910,17.367]
b=[.0189,.0163,.013,.0088]
s=sum(i*j for i,j in zip(g,b))/sum(b)
p=1296/10.9-s
print('climate, correction, axial, period kyr',1296/10.9,s,p,1296/p)
print('distance error km',.2577*321800*8.5/108.6)
G,M,m,Sun,AU,R=6.67430e-11,5.9722e24,7.342e22,1.98847e30,149597870700.,6371000.
C=.3307*M*R**2
a0=384400000.
x0=math.cos(math.radians(23.4393))
w0=2*math.pi/86164.09
mu=G*(M+m)
def h(a):return m*M/(m+M)*math.sqrt(mu*a)
L=C*x0*w0+h(a0)
def w(a,x):return (L-h(a))/(C*x)
def derivative(a,state):
 x=state[0];u=w(a,x);n=math.sqrt(mu/a**3)
 return [-h(a)*(1-x*x)*(u*x-2*n)/(4*a*C*x*u*(u*x-n))]
solution=solve_ivp(derivative,[a0,280e6],[x0],rtol=1e-11,atol=1e-13,dense_output=True)
def rate(a):return 50.476*(L-h(a))/(L-h(a0))*(m/a**3+Sun/AU**3)/(m/a0**3+Sun/AU**3)
for target in [108.6-8.5,108.6,108.6+8.5]:
 a=brentq(lambda a:rate(a)-target,280e6,a0)
 day=2*math.pi/(w(a,solution.sol(a)[0])-2*math.pi/(365.25636*86400))/3600
 print('p, km, mean solar hours',target,a/1000,day)
