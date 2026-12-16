"""HJC-482H-R90: exact quartic curvature and independent high-precision checks."""
import json
from pathlib import Path
import sympy as s
import mpmath as mp

d=s.symbols("delta",positive=True)
u=s.Rational(1,3)-d
v=s.Rational(1,3)+2*d
D=s.Rational(1,6)
L=s.log(2)
C0=v*s.log(3*v)+2*u*s.log(3*u)
C2=1/(3*u)+2*s.log(v/u)/(9*d)-3
C4=1/(54*u**3)+1/(27*d*u**2)+2/(81*d**2*v)-2*s.log(v/u)/(243*d**3)-s.Rational(9,2)
H=lambda C:d*s.diff(C,d)-2*C
H0,H2,H4=map(H,(C0,C2,C4))
at=lambda f:s.simplify(s.expand_log(f.subs(d,D),force=True))
A=3-4*L
beta=(704*L-453)/(9*A)
checks=0
def check(value):
    global checks
    assert bool(value)
    checks+=1

check(at(H0)==0)
check(s.simplify(at(s.diff(H0,d))-A)==0)
check(s.simplify(at(H2)-2*A)==0)
check(at(s.diff(H0,d,2))==9)
check(s.simplify(at(s.diff(H2,d))-(-18+48*L))==0)
check(s.simplify(at(H4)-(-s.Rational(11,3)+160*L/9))==0)
check(s.simplify(A*beta+2*at(s.diff(H0,d,2))-2*at(s.diff(H2,d))+at(H4))==0)

mp.mp.dps=70
third=mp.mpf(1)/3
d0=mp.mpf(1)/6
g=mp.mpf(27)/8
b=(704*mp.log(2)-453)/(9*(3-4*mp.log(2)))
def measure(e,D):
    p=[third+e,third,third-e]
    R=mp.matrix([[p[i] if i==j else D for j in range(3)] for i in range(3)])
    w,V=mp.eigsy(R)
    logr=V*mp.diag([mp.log(x) for x in w])*V.T
    C=sum(x*mp.log(x) for x in w)-sum(x*mp.log(x) for x in p)
    sig=g*sum((R[i,j] if i!=j else 0)*logr[j,i] for i in range(3) for j in range(3))
    return sig/g-2*C,w
check(abs(measure(mp.mpf(0),d0)[0])<mp.mpf("1e-65"))
rows=[]
for estr in [".0001",".0002",".0005",".001",".002",".005",".01",".02",".04",".06",".08"]:
    e=mp.mpf(estr)
    quad=d0-2*e**2
    quart=quad+b*e**4
    root=mp.findroot(lambda D:measure(e,D)[0],(quart-mp.mpf(".00001"),quart+mp.mpf(".00001")),tol=mp.mpf("1e-65"))
    residual,w=measure(e,root)
    check(min(w)>0)
    check(abs(sum(w)-1)<mp.mpf("1e-65"))
    check(abs(residual)<mp.mpf("1e-60"))
    check(abs(measure(-e,root)[0])<mp.mpf("1e-60"))
    check(abs(root-quart)<abs(root-quad))
    check(root<quart) # observed direction, not a universal remainder bound
    rows.append(dict(eta=estr,delta=mp.nstr(root,52),beta_estimate=mp.nstr((root-quad)/e**4,40),quadratic_error=mp.nstr(abs(root-quad),24),quartic_error=mp.nstr(abs(root-quart),24),sixth_residual=mp.nstr((root-quart)/e**6,30)))
for left,right in zip(rows,rows[1:]):
    check(abs(mp.mpf(left["beta_estimate"])-b)<abs(mp.mpf(right["beta_estimate"])-b))
check(abs(mp.mpf(rows[0]["beta_estimate"])-b)<mp.mpf("1e-5"))
check(abs(mp.mpf(rows[1]["quartic_error"])/mp.mpf(rows[0]["quartic_error"])-64)<mp.mpf(".001"))
out=dict(initial_failed_trial="provisional 300*eta^2 bound on beta-estimate error was too tight; removed after diagnostic, not a theorem",assertions=checks,precision_decimal_digits=mp.mp.dps,beta_exact="(704*ln(2)-453)/(9*(3-4*ln(2)))",beta=mp.nstr(b,60),rows=rows)
Path(__file__).with_name("hjc482h-r90-results.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
