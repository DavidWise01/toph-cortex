"""R93: analytic tenth-order coefficient with independent 110-digit roots."""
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

# Fourth resolvent power gives the eta^8 entropy coefficient.
# Stationary diagonal contribution: 2*f^(8)(1/3)/8! = 2187/28.
terms08={8:1/s.Integer(324),7:-2/(243*d),6:4/(729*d**2),
          5:2/(2187*d**3),4:-4/(6561*d**4),3:-10/(19683*d**5),
          2:-4/(19683*d**6),1:-2/(59049*d**7)}
termsv8={4:4/(6561*d**4),3:-8/(19683*d**5),
          2:2/(19683*d**6),1:2/(59049*d**7)}
check(s.cancel(R**4/4-sum(c/z**m for m,c in terms08.items())-
               sum(c/(z-3*d)**m for m,c in termsv8.items()))==0)
e=s.symbols("eta",real=True)
rho=s.Matrix([[s.Rational(1,3)+e,d,d],[d,s.Rational(1,3),d],
              [d,d,s.Rational(1,3)-e]])
check(s.expand(((u+z)*s.eye(3)-rho).det()-(z*z*(z-3*d)-e*e*(z-d)))==0)
check(s.diff(y*s.log(y),y,8).subs(y,s.Rational(1,3))*2/s.factorial(8)==s.Rational(2187,28))
C8=residue_at(u,terms08)+residue_at(v,termsv8)-s.Rational(2187,28)
H8=H(C8)
h04,h23,h42,h61,h80=[at(s.diff(H0,d,4)),at(s.diff(H2,d,3)),
    at(s.diff(H4,d,2)),at(s.diff(H6,d)),at(H8)]
check(h04==4374)
check(h23==10368*L+6804)
check(h42==7680*L+7164)
check(h61==s.Rational(8960,9)*L+s.Rational(17096,3))
check(h80==s.Rational(169999,70)-s.Rational(512,3)*L)
kappa=(174899200*L**3-398516728*L**2+299524692*L-74361897)/(315*A**3)
eighth=(A*kappa+at(s.diff(H0,d,2))*(a*gamma+beta**2/2)
    +at(s.diff(H0,d,3))*a*a*beta/2+h04*a**4/24
    +at(s.diff(H2,d))*gamma+at(s.diff(H2,d,2))*a*beta+h23*a**3/6
    +at(s.diff(H4,d))*beta+h42*a*a/2+h61*a+h80)
check(s.factor(eighth)==0)


# Fifth resolvent power gives the eta^10 entropy coefficient.
terms010={10:1/s.Integer(1215),9:-2/(729*d),8:2/(729*d**2),
          7:-2/(6561*d**3),6:-10/(19683*d**4),5:-14/(98415*d**5),
          4:2/(59049*d**6),3:10/(177147*d**7),2:2/(59049*d**8),1:62/(4782969*d**9)}
termsv10={5:32/(295245*d**5),4:-16/(177147*d**6),3:16/(531441*d**7),
          2:8/(1594323*d**8),1:-62/(4782969*d**9)}
check(s.cancel(R**5/5-sum(c/z**m for m,c in terms010.items())-
               sum(c/(z-3*d)**m for m,c in termsv10.items()))==0)
check(2*s.diff(y*s.log(y),y,10).subs(y,s.Rational(1,3))/s.factorial(10)==s.Rational(2187,5))
C10=residue_at(u,terms010)+residue_at(v,termsv10)-s.Rational(2187,5)
H10=H(C10)
h05,h24,h43,h62,h81,h100=[at(s.diff(H0,d,5)),at(s.diff(H2,d,4)),
    at(s.diff(H4,d,3)),at(s.diff(H6,d,2)),at(s.diff(H8,d)),at(H10)]
rest=(at(s.diff(H0,d,2))*(a*kappa+beta*gamma)
    +at(s.diff(H0,d,3))*(a*a*gamma+a*beta**2)/2+h04*a**3*beta/6+h05*a**5/120
    +at(s.diff(H2,d))*kappa+at(s.diff(H2,d,2))*(a*gamma+beta**2/2)
    +h23*a*a*beta/2+h24*a**4/24
    +at(s.diff(H4,d))*gamma+h42*a*beta+h43*a**3/6
    +h61*beta+h62*a*a/2+h81*a+h100)
xi=s.factor(-rest/A)
check(s.factor(A*xi+rest)==0)

check(h05==107892)
check(h24==635688-248832*L)
check(h43==659880-230400*L)
check(h62==319728-35840*L)
check(h81==7168*L+s.Rational(572568,5))
check(h100==s.Rational(698368,243)*L+s.Rational(99471434,2835))
exact=8*(15336796160*L**3-34697880024*L**2+26074043136*L-6512686281)/(8505*A**3)
check(s.factor(xi-exact)==0)
# Formal power-series coefficient via separate polynomial convolution.
t=s.symbols("t")
X=s.symbols("X")
shift=a*t+beta*t**2+gamma*t**3+kappa*t**4+X*t**5
Hvec=[H0,H2,H4,H6,H8,H10]
# Expand only powers of shift needed for the t^5 coefficient.
coef=sum(at(s.diff(Hvec[j],d,m))*s.expand(shift**m).coeff(t,5-j)/s.factorial(m)
         for j in range(6) for m in range(6-j))
check(s.factor(coef-A*X-rest)==0)

mp.mp.dps=110
third=mp.mpf(1)/3
d0=mp.mpf(1)/6
l=mp.log(2)
b=(704*l-453)/(9*(3-4*l))
g=2*(20032*l-14937)/(27*(3-4*l))
k=(174899200*l**3-398516728*l**2+299524692*l-74361897)/(315*(3-4*l)**3)
x=8*(15336796160*l**3-34697880024*l**2+26074043136*l-6512686281)/(8505*(3-4*l)**3)
def measure(e,D):
    p=[third+e,third,third-e]
    rho=mp.matrix([[p[i] if i==j else D for j in range(3)] for i in range(3)])
    w,U=mp.eigsy(rho)
    logr=U*mp.diag([mp.log(x) for x in w])*U.T
    C=sum(x*mp.log(x) for x in w)-sum(x*mp.log(x) for x in p)
    H=sum(rho[i,j]*logr[j,i] for i in range(3) for j in range(3) if i!=j)-2*C
    return H,w
check(abs(measure(mp.mpf(0),d0)[0])<mp.mpf("1e-105"))

rows=[]
for estr in [".0001",".0002",".0005",".001",".002",".005",".01",".02",".04",".06",".08"]:
    e=mp.mpf(estr)
    q=d0-2*e**2+b*e**4+g*e**6+k*e**8
    h=q+x*e**10
    root=mp.findroot(lambda D:measure(e,D)[0],(h-mp.mpf(".00001"),h+mp.mpf(".00001")),tol=mp.mpf("1e-105"))
    residual,w=measure(e,root)
    check(min(w)>0)
    check(abs(sum(w)-1)<mp.mpf("1e-105"))
    check(abs(residual)<mp.mpf("1e-100"))
    check(abs(measure(-e,root)[0])<mp.mpf("1e-100"))
    check(abs(root-h)<abs(root-q))
    check(root>h) # observed sign only
    rows.append(dict(eta=estr,delta=mp.nstr(root,75),xi_estimate=mp.nstr((root-q)/e**10,55),eighth_error=mp.nstr(abs(root-q),45),tenth_error=mp.nstr(abs(root-h),45),twelfth_residual=mp.nstr((root-h)/e**12,45)))
for left,right in zip(rows,rows[1:]):
    check(abs(mp.mpf(left["xi_estimate"])-x)<abs(mp.mpf(right["xi_estimate"])-x))
check(abs(mp.mpf(rows[1]["tenth_error"])/mp.mpf(rows[0]["tenth_error"])-4096)<mp.mpf(".1"))
out=dict(assertions=checks,precision_decimal_digits=mp.mp.dps,xi_exact="8*(15336796160*ln(2)^3-34697880024*ln(2)^2+26074043136*ln(2)-6512686281)/(8505*(3-4*ln(2))^3)",xi=mp.nstr(x,90),rows=rows)
Path(__file__).with_name("hjc482h-r93-results.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
