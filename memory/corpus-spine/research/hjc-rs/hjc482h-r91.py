"""R91: analytic sixth-order coefficient with independent 90-digit roots."""
from pathlib import Path
import json
import sympy as s
import mpmath as mp

d,z,L=s.symbols("d z L",positive=True)
u=s.Rational(1,3)-d
v=s.Rational(1,3)+2*d
D=s.Rational(1,6)
R=(z-d)/(z*z*(z-3*d))
C0=v*s.log(3*v)+2*u*s.log(3*u)
C2=1/(3*u)+2*s.log(v/u)/(9*d)-3
C4=1/(54*u**3)+1/(27*d*u**2)+2/(81*d**2*v)-2*s.log(v/u)/(243*d**3)-s.Rational(9,2)
C6=(1/(405*u**5)+1/(162*d*u**4)+2/(729*d**2*u**3)
    -5/(2187*d**3*u**2)+2/(2187*d**4*u)
    -4/(2187*d**3*v**2)-4/(2187*d**4*v)
    +2*(s.log(v)-s.log(u))/(6561*d**5)-s.Rational(81,5))
H=lambda C:d*s.diff(C,d)-2*C
H0,H2,H4,H6=map(H,(C0,C2,C4,C6))
at=lambda f:s.expand(s.expand_log(f.subs(d,D),force=True,factor=True)).subs(s.log(2),L).expand()
a=-2
A=3-4*L
beta=(704*L-453)/(9*A)
gamma=2*(20032*L-14937)/(27*A)
checks=0
def check(ok):
    global checks
    assert bool(ok)
    checks+=1

# Validate the rational resolvent decomposition, then obtain the entropy
# coefficient by residues of f'(u+z)*R**3/3, f(x)=x log x.
terms0={6:1/s.Integer(81),5:-2/(81*d),4:2/(243*d**2),3:10/(2187*d**3),2:2/(2187*d**4),1:-2/(6561*d**5)}
termsv={3:8/(2187*d**3),2:-4/(2187*d**4),1:2/(6561*d**5)}
check(s.cancel(R**3/3-sum(c/z**m for m,c in terms0.items())-sum(c/(z-3*d)**m for m,c in termsv.items()))==0)
y=s.symbols("y",positive=True)
def residue_at(w,terms):
    return sum(c*s.diff(s.log(y)+1,y,m-1).subs(y,w)/s.factorial(m-1) for m,c in terms.items())
check(s.simplify(residue_at(u,terms0)+residue_at(v,termsv)-s.Rational(81,5)-C6)==0)
check(at(H0)==0)
check(at(s.diff(H0,d))==A)
check(at(H2)==2*A)
check(at(s.diff(H0,d,3))==216)
check(at(s.diff(H2,d,2))==864-576*L)
check(at(s.diff(H4,d))==552-320*L)
check(at(H6)==s.Rational(1498,9)-s.Rational(896,27)*L)
check(s.factor(A*beta+s.diff(H0,d,2).subs(d,D)*a*a/2+at(s.diff(H2,d))*a+at(H4))==0)
sixth=A*gamma+at(s.diff(H0,d,2))*a*beta+at(s.diff(H0,d,3))*a**3/6+at(s.diff(H2,d))*beta+at(s.diff(H2,d,2))*a*a/2+at(s.diff(H4,d))*a+at(H6)
check(s.factor(sixth)==0)

mp.mp.dps=90
third=mp.mpf(1)/3
d0=mp.mpf(1)/6
l=mp.log(2)
b=(704*l-453)/(9*(3-4*l))
g=2*(20032*l-14937)/(27*(3-4*l))
def measure(e,D):
    p=[third+e,third,third-e]
    rho=mp.matrix([[p[i] if i==j else D for j in range(3)] for i in range(3)])
    w,U=mp.eigsy(rho)
    logr=U*mp.diag([mp.log(x) for x in w])*U.T
    C=sum(x*mp.log(x) for x in w)-sum(x*mp.log(x) for x in p)
    H=sum(rho[i,j]*logr[j,i] for i in range(3) for j in range(3) if i!=j)-2*C
    return H,w
check(abs(measure(mp.mpf(0),d0)[0])<mp.mpf("1e-85"))
rows=[]
for estr in [".0001",".0002",".0005",".001",".002",".005",".01",".02",".04",".06",".08"]:
    e=mp.mpf(estr)
    q=d0-2*e**2+b*e**4
    h=q+g*e**6
    root=mp.findroot(lambda D:measure(e,D)[0],(h-mp.mpf(".00001"),h+mp.mpf(".00001")),tol=mp.mpf("1e-85"))
    residual,w=measure(e,root)
    check(min(w)>0)
    check(abs(sum(w)-1)<mp.mpf("1e-85"))
    check(abs(residual)<mp.mpf("1e-80"))
    check(abs(measure(-e,root)[0])<mp.mpf("1e-80"))
    check(abs(root-h)<abs(root-q))
    check(root>h) # observed residual sign, not a global inequality
    rows.append(dict(eta=estr,delta=mp.nstr(root,65),gamma_estimate=mp.nstr((root-q)/e**6,45),quartic_error=mp.nstr(abs(root-q),35),sixth_error=mp.nstr(abs(root-h),35),eighth_residual=mp.nstr((root-h)/e**8,40)))
for x,y in zip(rows,rows[1:]):
    check(abs(mp.mpf(x["gamma_estimate"])-g)<abs(mp.mpf(y["gamma_estimate"])-g))
check(abs(mp.mpf(rows[1]["sixth_error"])/mp.mpf(rows[0]["sixth_error"])-256)<mp.mpf(".01"))
out=dict(initial_diagnostics=["residue identity required separate real logarithms on positive-eigenvalue domain", "exact endpoint simplification required prime-factor expansion of log(6)"],assertions=checks,precision_decimal_digits=mp.mp.dps,gamma_exact="2*(20032*ln(2)-14937)/(27*(3-4*ln(2)))",gamma=mp.nstr(g,75),rows=rows)
Path(__file__).with_name("hjc482h-r91-results.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
