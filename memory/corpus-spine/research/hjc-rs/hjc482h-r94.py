"""R94: analytic twelfth-order coefficient with independent 120-digit roots."""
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


# Sixth resolvent power gives the eta^12 entropy coefficient.
# Exact pole decomposition, verified against the rational function.
terms012={12:1/s.Integer(4374),11:-2/(2187*d),10:8/(6561*d**2),9:-26/(59049*d**3),
          8:-4/(19683*d**4),7:2/(59049*d**5),6:32/(531441*d**6),5:14/(531441*d**7),
          4:4/(1594323*d**8),3:-214/(43046721*d**9),2:-200/(43046721*d**10),1:-334/(129140163*d**11)}
termsv12={6:32/(1594323*d**6),5:-32/(1594323*d**7),4:40/(4782969*d**8),
          3:16/(43046721*d**9),2:-134/(43046721*d**10),1:334/(129140163*d**11)}
check(s.cancel(R**6/6-sum(c/z**m for m,c in terms012.items())-
    sum(c/(z-3*d)**m for m,c in termsv12.items()))==0)
diag12=2*s.diff(y*s.log(y),y,12).subs(y,s.Rational(1,3))/s.factorial(12)
check(diag12==s.Rational(59049,22))
C12=residue_at(u,terms012)+residue_at(v,termsv12)-diag12
H12=H(C12)
Y=s.symbols("Y")
# Coefficients of shift^m via truncated convolution, avoiding high-degree expansion.
p=[0,a,beta,gamma,kappa,xi,Y]
powers=[[s.Integer(1)]+[s.Integer(0)]*6]
for m in range(1,7):
    powers.append([sum(p[j]*powers[-1][n-j] for j in range(1,n+1)) for n in range(7)])
Hvec=[H0,H2,H4,H6,H8,H10,H12]
derivs=[[at(s.diff(Hj,d,m)) for m in range(7-j)] for j,Hj in enumerate(Hvec)]
coef6=sum(derivs[j][m]*powers[m][6-j]/s.factorial(m) for j in range(7) for m in range(7-j))
check(s.factor(s.diff(coef6,Y)-A)==0)
zeta=s.factor(-coef6.subs(Y,0)/A)
check(s.factor(coef6.subs(Y,zeta))==0)

check(derivs[0][-1]==3376728)
check(derivs[1][-1]==7464960*L+12527136)
check(derivs[2][-1]==8294400*L+16450128)
check(derivs[3][-1]==1505280*L+13655232)
check(derivs[4][-1]==s.Rational(33927696,5)-344064*L)
check(derivs[5][-1]==s.Rational(242507456,105)-s.Rational(1396736,9)*L)
check(derivs[6][-1]==s.Rational(57490239617,93555)-s.Rational(17784832,729)*L)
exact12=4*(448439989043200*L**5-1680995861233344*L**4+2522333533438080*L**3-1892516173174674*L**2+709654593225519*L-106347727150128)/(280665*A**5)
check(s.factor(zeta-exact12)==0)
# Independent coefficient of each power from multinomial enumeration.
def compositions(n,m):
    if m==0:
        if n==0: yield ()
        return
    for i in range(1,n-m+2):
        for tail in compositions(n-i,m-1):
            yield (i,)+tail
coef_alt=sum(derivs[j][m]*sum(s.prod(p[i] for i in c) for c in compositions(6-j,m))/s.factorial(m)
    for j in range(7) for m in range(7-j))
check(s.factor(coef_alt-coef6)==0)

mp.mp.dps=120
third=mp.mpf(1)/3
d0=mp.mpf(1)/6
l=mp.log(2)
b=(704*l-453)/(9*(3-4*l))
g=2*(20032*l-14937)/(27*(3-4*l))
k=(174899200*l**3-398516728*l**2+299524692*l-74361897)/(315*(3-4*l)**3)
x=8*(15336796160*l**3-34697880024*l**2+26074043136*l-6512686281)/(8505*(3-4*l)**3)
zz=4*(448439989043200*l**5-1680995861233344*l**4+2522333533438080*l**3-1892516173174674*l**2+709654593225519*l-106347727150128)/(280665*(3-4*l)**5)
def measure(e,D):
    p=[third+e,third,third-e]
    rho=mp.matrix([[p[i] if i==j else D for j in range(3)] for i in range(3)])
    w,U=mp.eigsy(rho)
    logr=U*mp.diag([mp.log(x) for x in w])*U.T
    C=sum(x*mp.log(x) for x in w)-sum(x*mp.log(x) for x in p)
    H=sum(rho[i,j]*logr[j,i] for i in range(3) for j in range(3) if i!=j)-2*C
    return H,w
check(abs(measure(mp.mpf(0),d0)[0])<mp.mpf("1e-115"))


rows=[]
for estr in [".0001",".0002",".0005",".001",".002",".005",".01",".02",".04",".06",".08"]:
    e=mp.mpf(estr)
    q=d0-2*e**2+b*e**4+g*e**6+k*e**8+x*e**10
    h=q+zz*e**12
    root=mp.findroot(lambda D:measure(e,D)[0],(h-mp.mpf(".00001"),h+mp.mpf(".00001")),tol=mp.mpf("1e-115"))
    residual,w=measure(e,root)
    check(min(w)>0)
    check(abs(sum(w)-1)<mp.mpf("1e-115"))
    check(abs(residual)<mp.mpf("1e-110"))
    check(abs(measure(-e,root)[0])<mp.mpf("1e-110"))
    check(abs(root-h)<abs(root-q))
    check(root<h) # sampled sign, not global inequality
    rows.append(dict(eta=estr,delta=mp.nstr(root,85),zeta_estimate=mp.nstr((root-q)/e**12,65),tenth_error=mp.nstr(abs(root-q),55),twelfth_error=mp.nstr(abs(root-h),55),fourteenth_residual=mp.nstr((root-h)/e**14,55)))
for left,right in zip(rows,rows[1:]):
    check(abs(mp.mpf(left["zeta_estimate"])-zz)<abs(mp.mpf(right["zeta_estimate"])-zz))
check(abs(mp.mpf(rows[1]["twelfth_error"])/mp.mpf(rows[0]["twelfth_error"])-16384)<mp.mpf(".5"))
out=dict(assertions=checks,precision_decimal_digits=mp.mp.dps,zeta_exact="4*(448439989043200*ln(2)^5-1680995861233344*ln(2)^4+2522333533438080*ln(2)^3-1892516173174674*ln(2)^2+709654593225519*ln(2)-106347727150128)/(280665*(3-4*ln(2))^5)",zeta=mp.nstr(zz,100),rows=rows)
Path(__file__).with_name("hjc482h-r94-results.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
