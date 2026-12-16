"""R99: generalized exact recurrence for the even critical entropy branch."""
from pathlib import Path
import json
import sympy as s
import mpmath as mp

d,z,L=s.symbols("d z L",positive=True)
u=s.Rational(1,3)-d
v=s.Rational(1,3)+2*d
D=s.Rational(1,6)
A=3-4*L
R=(z-d)/(z*z*(z-3*d))
H=lambda C:d*s.diff(C,d)-2*C
at=lambda f:s.expand(s.expand_log(f.subs(d,D),force=True,factor=True)).subs(s.log(2),L).expand()
checks=0
def check(ok):
    global checks
    assert bool(ok)
    checks+=1

# Generic expansion of the two poles of the n-th resolvent power.
def pole_u(n,j):
    return s.Rational(1,n*3**n)/d**j*sum((-1)**i*s.binomial(n,i)*s.binomial(n+j-i-1,j-i)/3**(j-i)
        for i in range(min(n,j)+1))
def pole_v(n,j):
    return s.Rational(2**n,n*3**(2*n))/d**(n+j)*sum(s.binomial(n,i)*(-1)**(j-i)*s.binomial(2*n+j-i-1,j-i)/(2**i*3**(j-i))
        for i in range(min(n,j)+1))
def residue_term(w,m):
    return s.log(w)+1 if m==1 else s.Rational((-1)**(m-2),m-1)/w**(m-1)

y=s.symbols("y",positive=True)
for m in range(1,23):
    check(s.simplify(residue_term(y,m)-s.diff(s.log(y)+1,y,m-1)/s.factorial(m-1))==0)
e=s.symbols("eta",real=True)
rho=s.Matrix([[s.Rational(1,3)+e,d,d],[d,s.Rational(1,3),d],
              [d,d,s.Rational(1,3)-e]])
check(s.expand(((u+z)*s.eye(3)-rho).det()-(z*z*(z-3*d)-e*e*(z-d)))==0)
check(rho.trace()==1)
check(rho.subs({d:D,e:0}).eigenvals()=={s.Rational(1,6):2,s.Rational(2,3):1})

def build_entropy(n):
    print("entropy",n,flush=True)
    pu={2*n-j:pole_u(n,j) for j in range(2*n)}
    pv={n-j:pole_v(n,j) for j in range(n)}
    check(s.cancel(R**n/n-sum(c/z**m for m,c in pu.items())-
                    sum(c/(z-3*d)**m for m,c in pv.items()))==0)
    # Compare every generated pole coefficient with an independent symbolic apart.
    au,av={},{}
    for term in s.Add.make_args(s.apart(R**n/n,z)):
        den=term.as_numer_denom()[1]
        m=s.degree(den,z)
        pole=0 if den.subs(z,0)==0 else 3*d
        dest=au if pole==0 else av
        dest[m]=s.cancel(term*(z-pole)**m)
    for m,value in pu.items(): check(s.cancel(au.get(m,0)-value)==0)
    for m,value in pv.items(): check(s.cancel(av.get(m,0)-value)==0)
    diag=s.Rational(2*3**(2*n-1),2*n*(2*n-1))
    check(diag==2*s.diff(y*s.log(y),y,2*n).subs(y,s.Rational(1,3))/s.factorial(2*n))
    return sum(c*residue_term(u,m) for m,c in pu.items())+sum(c*residue_term(v,m) for m,c in pv.items())-diag

# All previously known coefficients are regenerated, not input to the recurrence.
def compositions(n,m):
    if m==0:
        if n==0: yield ()
        return
    for i in range(1,n-m+2):
        for tail in compositions(n-i,m-1):
            yield (i,)+tail

def generate(max_n):
    C=[v*s.log(3*v)+2*u*s.log(3*u)]+[build_entropy(n) for n in range(1,max_n+1)]
    Hvec=list(map(H,C))
    check(at(Hvec[0])==0)
    check(at(s.diff(Hvec[0],d))==A)
    # Taylor coefficients of H_j in deviation from D. Work in Q(L).
    K=s.QQ.frac_field(L)
    h=[[K.from_sympy(at(s.diff(f,d,m))/s.factorial(m)) for m in range(max_n+1-j)] for j,f in enumerate(Hvec)]
    c=[K.zero]
    for n in range(1,max_n+1):
        p=c+[K.zero]
        powers=[[K.one]+[K.zero]*n]
        for m in range(1,n+1):
            powers.append([sum((p[j]*powers[-1][k-j] for j in range(1,k+1)),K.zero) for k in range(n+1)])
        total=sum((h[j][m]*powers[m][n-j] for j in range(n+1) for m in range(n+1-j)),K.zero)
        candidate=-total/h[0][1]
        c.append(candidate)
        print("coefficient",n,flush=True)
        # Independent finite composition enumeration, with the candidate included.
        alt=sum((h[j][m]*sum((prod_field(c[i] for i in comp) for comp in compositions(n-j,m)),K.zero)
                 for j in range(n+1) for m in range(n+1-j)),K.zero)
        check(alt==K.zero)

    return [s.factor(K.to_sympy(x)) for x in c[1:]]

def prod_field(items):
    out=1
    for item in items: out*=item
    return out

coeffs=generate(11)
prior=["-2","-(704*L - 453)/(9*(4*L - 3))","-2*(20032*L - 14937)/(27*(4*L - 3))","-(174899200*L**3 - 398516728*L**2 + 299524692*L - 74361897)/(315*(4*L - 3)**3)","-8*(15336796160*L**3 - 34697880024*L**2 + 26074043136*L - 6512686281)/(8505*(4*L - 3)**3)","-4*(448439989043200*L**5 - 1680995861233344*L**4 + 2522333533438080*L**3 - 1892516173174674*L**2 + 709654593225519*L - 106347727150128)/(280665*(4*L - 3)**5)","-8*(2552372081459200*L**5 - 9555229724602816*L**4 + 14315739962525568*L**3 - 10725164105575266*L**2 + 4016820367840005*L - 601510191710634)/(110565*(4*L - 3)**5)","-8*(4216073180953758924800*L**7 - 22099580424232534392960*L**6 + 49643830020244638717504*L**5 - 61954246991083011224076*L**4 + 46389997783600515436068*L**3 - 20840693620479918060879*L**2 + 5201024146983616540482*L - 556188291176996217114)/(383107725*(4*L - 3)**7)","-8*(19667618844256127628083200*L**7 - 103057828794287604600599040*L**6 + 231405815104219325454681600*L**5 - 288639924691409349020403408*L**4 + 216001858457474794880498304*L**3 - 96978060786937804883213832*L**2 + 24186296864452224675561066*L - 2584787402395975196710323)/(58615481925*(4*L - 3)**7)"]
for found,expected in zip(coeffs,prior):
    check(s.cancel(found-s.sympify(expected,locals={"L":L}))==0)

N=90
Llo=2*sum(s.Rational(1,3)**(2*j+1)/(2*j+1) for j in range(N))
Lhi=Llo+2*s.Rational(1,3)**(2*N+1)/((2*N+1)*(1-s.Rational(1,9)))
check(Lhi-Llo<s.Rational(1,10**85))
def imul(x,y):
    v=[a*b for a in x for b in y]
    return min(v),max(v)
def ipoly(expr):
    b=(s.Integer(0),s.Integer(0))
    for c in s.Poly(expr,L).all_coeffs():
        q=imul(b,(Llo,Lhi))
        b=q[0]+c,q[1]+c
    return b
def irat(expr):
    num,den=s.fraction(s.cancel(expr))
    nb,db=ipoly(num),ipoly(den)
    check(db[0]*db[1]>0)
    return imul(nb,(1/db[1],1/db[0]))

signs=[]
for i,expr in enumerate(coeffs,1):
    lo,hi=irat(expr)
    expected=(-1)**i
    check(hi<0 if expected<0 else lo>0)
    signs.append(expected)
mp.mp.dps=150
third=mp.mpf(1)/3
d0=mp.mpf(1)/6
l=mp.log(2)
cnum=[s.lambdify(L,x,"mpmath")(l) for x in coeffs]
cert=[]
for i,x in enumerate(coeffs):
    lo,hi=irat(x)
    scale=10**40
    lower=s.floor(lo*scale)/s.Integer(scale)
    upper=s.ceiling(hi*scale)/s.Integer(scale)
    check(lower<=lo<=hi<=upper)
    cert.append(dict(order=2*i+2,exact=str(x).replace("**","^").replace("L","ln(2)"),value=mp.nstr(cnum[i],90),lower=str(lower),upper=str(upper)))
ratios=[]
for i in range(1,len(coeffs)):
    lo,hi=irat(-coeffs[i]/coeffs[i-1])
    check(lo>0)
    ratios.append(dict(order=2*i+2,ratio=mp.nstr(-cnum[i]/cnum[i-1],40),radius_estimate=mp.nstr(mp.sqrt(abs(cnum[i-1]/cnum[i])),40)))
def measure(e,D):
    p=[third+e,third,third-e]
    rho=mp.matrix([[p[i] if i==j else D for j in range(3)] for i in range(3)])
    w,U=mp.eigsy(rho)
    logr=U*mp.diag([mp.log(x) for x in w])*U.T
    C=sum(x*mp.log(x) for x in w)-sum(x*mp.log(x) for x in p)
    H=sum(rho[i,j]*logr[j,i] for i in range(3) for j in range(3) if i!=j)-2*C
    return H,w
check(abs(measure(mp.mpf(0),d0)[0])<mp.mpf("1e-145"))
rows=[]
for estr in [".0001",".0002",".0005",".001",".002",".005",".01",".02",".04",".06",".08"]:
    e=mp.mpf(estr)
    p=[d0+sum(cnum[i]*e**(2*i+2) for i in range(n)) for n in [9,10,11]]
    root=mp.findroot(lambda D:measure(e,D)[0],(p[-1]-mp.mpf(".00001"),p[-1]+mp.mpf(".00001")),tol=mp.mpf("1e-145"))
    residual,w=measure(e,root)
    check(min(w)>0)
    check(abs(sum(w)-1)<mp.mpf("1e-145"))
    check(abs(residual)<mp.mpf("1e-140"))
    check(abs(measure(-e,root)[0])<mp.mpf("1e-140"))
    errors=[abs(root-q) for q in p]
    check(errors[2]<errors[1]<errors[0])
    check(p[1]>root>p[2])
    rows.append(dict(eta=estr,delta=mp.nstr(root,115),errors=[mp.nstr(x,70) for x in errors],order24_residual=mp.nstr((root-p[-1])/e**24,70)))
out=dict(revision="R99",predecessor_receipt_sha256="17034c836d48df6aa3ef8dd4544f3e57ccc6f8d8745e901de81ca8dde56489c1",assertions=checks,precision_decimal_digits=mp.mp.dps,log_interval_terms=N,predecessor_matches=9,pole_coefficients_checked=198,coefficients=cert,signs=signs,ratios=ratios,rows=rows,numerical_roots_interval_certified=False,convergence_radius_certified=False)
Path(__file__).with_name("hjc482h-r99-results.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))

