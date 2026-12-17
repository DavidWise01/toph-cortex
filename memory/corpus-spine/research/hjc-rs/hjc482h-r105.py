"""R105: generalized exact recurrence for the even critical entropy branch."""
from pathlib import Path
import json
from collections import Counter
from functools import lru_cache
from math import comb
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
for m in range(1,35):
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
    @lru_cache(None)
    def comp_counts(n,m):
        counts=Counter(tuple(sorted(part)) for part in compositions(n,m))
        expected=1 if (n,m)==(0,0) else comb(n-1,m-1) if n>=m>=1 else 0
        check(sum(counts.values())==expected)
        return counts
    @lru_cache(None)
    def comp_product(part):
        return prod_field(c[i] for i in part)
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
        alt=sum((h[j][m]*sum((comp_product(part)*count for part,count in comp_counts(n-j,m).items()),K.zero)
                 for j in range(n+1) for m in range(n+1-j)),K.zero)
        check(alt==K.zero)

    return [s.factor(K.to_sympy(x)) for x in c[1:]]

def prod_field(items):
    out=1
    for item in items: out*=item
    return out

coeffs=generate(17)
# Validate original receipt before crediting its exact coefficient lineage.
import hashlib
raw=Path(__file__).with_name("hjc482h-r104-results.json").read_bytes()
check(hashlib.sha256(raw).hexdigest()=="765517d79aec52bbe481537c90fd5bc66742658356838fa677077e295c1266b4")
prior=[c["exact"].replace("ln(2)","L").replace("^","**") for c in json.loads(raw)["coefficients"]]
check(len(prior)==16)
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
    p=[d0+sum(cnum[i]*e**(2*i+2) for i in range(n)) for n in [15,16,17]]
    root=mp.findroot(lambda D:measure(e,D)[0],(p[-1]-mp.mpf(".00001"),p[-1]+mp.mpf(".00001")),tol=mp.mpf("1e-145"))
    residual,w=measure(e,root)
    check(min(w)>0)
    check(abs(sum(w)-1)<mp.mpf("1e-145"))
    check(abs(residual)<mp.mpf("1e-140"))
    check(abs(measure(-e,root)[0])<mp.mpf("1e-140"))
    errors=[abs(root-q) for q in p]
    check(errors[2]<errors[1]<errors[0])
    check(p[1]>root>p[2])
    rows.append(dict(eta=estr,delta=mp.nstr(root,115),errors=[mp.nstr(x,70) for x in errors],order36_residual=mp.nstr((root-p[-1])/e**36,70)))
# Negative real t=eta^2 continuation. Complex log uses the principal
# branch; verify the eigenvalue spectra avoid its branch cut at sampled points.
def spectral(d,t):
    e=mp.sqrt(t)
    p=[third+e,third,third-e]
    rho=mp.matrix([[p[i] if i==j else d for j in range(3)] for i in range(3)])
    w=mp.eig(rho,left=False,right=False)
    C=sum(x*mp.log(x) for x in w)-sum(x*mp.log(x) for x in p)
    dC=sum((6*d*x-2*d+6*d*d)/(3*x*x-2*x+third-3*d*d-t)*mp.log(x) for x in w)
    return C,d*dC-2*C,w
fold={}
with mp.workdps(90):
    reH=lambda d,t:mp.re(spectral(d,t)[1])
    d=mp.mpf(1)/6
    continuation=[]
    for j in range(1,27):
        t=-mp.mpf(j)/1000
        d=mp.findroot(lambda x:reH(x,t),(d,d+mp.mpf(".001")),tol=mp.mpf("1e-82"))
        C,h,w=spectral(d,t)
        hd=mp.diff(lambda x:reH(x,t),d)
        check(abs(h)<mp.mpf("1e-80"))
        check(min(mp.re(x) for x in w)>0)
        check(hd>0)
        continuation.append(dict(t=str(t),delta=mp.nstr(d,45),H_delta=mp.nstr(hd,45)))
    d,t=mp.findroot(lambda d,t:(reH(d,t),mp.diff(lambda x:reH(x,t),d)),(d,t),tol=mp.mpf("1e-82"))
    C,h,w=spectral(d,t)
    hd=mp.diff(lambda x:reH(x,t),d)
    hdd=mp.diff(lambda x:reH(x,t),d,2)
    ht=mp.diff(lambda x:reH(d,x),t)
    independent=d*mp.diff(lambda x: spectral(x,t)[0],d)-2*C
    check(abs(h)<mp.mpf("1e-80"))
    check(abs(hd)<mp.mpf("1e-80"))
    check(abs(independent-h)<mp.mpf("1e-80"))
    check(min(mp.re(x) for x in w)>0)
    check(hdd<0 and ht>0)
    # Nearby distinct branches predicted by the quadratic normal form.
    eps=mp.mpf("1e-8")
    width=mp.sqrt(-2*ht*eps/hdd)
    a=mp.findroot(lambda x:reH(x,t+eps),(d-width,d-width*mp.mpf(".99")))
    b=mp.findroot(lambda x:reH(x,t+eps),(d+width,d+width*mp.mpf("1.01")))
    check(a<d<b)
    check(abs(spectral(a,t+eps)[1])<mp.mpf("1e-80"))
    check(abs(spectral(b,t+eps)[1])<mp.mpf("1e-80"))
    check(abs((b-a)/(2*width)-1)<mp.mpf(".001"))
    fold=dict(t=mp.nstr(t,60),delta=mp.nstr(d,60),candidate_eta_radius=mp.nstr(mp.sqrt(-t),60),H_abs=mp.nstr(abs(h),8),H_delta_abs=mp.nstr(abs(hd),8),H_delta_delta=mp.nstr(hdd,45),H_t=mp.nstr(ht,45),spectrum=[str(x) for x in w],nearby_delta_roots=[str(a),str(b)],normal_form_width_ratio=mp.nstr((b-a)/(2*width),30),continuation=continuation,certified=False)
# Generalized Puiseux recurrence at the numerical fold.
# t=t_c+q*x^2 and delta=delta_c+sum B_m*x^m.
# H=H_delta=0 imposed as the formal fold conditions, not interval certified.
with mp.workdps(90):
    q=-t
    T={(i,j):mp.diff(reH,(d,t),(i,j))/mp.factorial(i)/mp.factorial(j)*q**j
       for j in range(7) for i in range(13-2*j) if (i,j) not in [(0,0),(1,0)]}
    B=[mp.mpf(0),-mp.sqrt(-T[0,1]/T[2,0])]
    check(B[1]<0)
    # Finite polynomial convolution, truncated at degree k.
    def residual(k):
        p=B+[mp.mpf(0)]*max(0,k+1-len(B))
        powers=[[mp.mpf(1)]+[mp.mpf(0)]*k]
        for i in range(1,k+1):
            powers.append([sum(p[l]*powers[-1][m-l] for l in range(1,m+1)) for m in range(k+1)])
        return sum(v*powers[i][k-2*j] for (i,j),v in T.items() if i+2*j<=k)
    # Independent ordered-composition census for each vanishing coefficient.
    def independent_residual(k):
        return sum(v*sum((mp.fprod(B[index] if index<len(B) else 0 for index in part)
                     for part in compositions(k-2*j,i)),mp.mpf(0))
                   for (i,j),v in T.items() if i+2*j<=k)
    check(abs(residual(2))<mp.mpf("1e-80"))
    check(abs(independent_residual(2))<mp.mpf("1e-80"))
    for m in range(2,12):
        # Adding B_m changes [x^(m+1)]H by H_delta_delta*B_1*B_m.
        B.append(-residual(m+1)/(2*T[2,0]*B[1]))
        check(abs(residual(m+1))<mp.mpf("1e-80"))
        check(abs(independent_residual(m+1))<mp.mpf("1e-80"))
    prior_puiseux=json.loads(raw)["asymptotic"]
    for m in range(1,10):
        check(abs(B[m]-mp.mpf(prior_puiseux["b"+str(m)]))<mp.mpf("1e-59"))
    amplitude=-B[1]/(2*mp.sqrt(mp.pi))
    ar=[]
    for n in range(6,18):
        exact=cnum[n-1]
        p1=B[1]*mp.binomial(mp.mpf(".5"),n)*(-1/t)**n
        p3=p1+B[3]*mp.binomial(mp.mpf("1.5"),n)*(-1/t)**n
        p5=p3+B[5]*mp.binomial(mp.mpf("2.5"),n)*(-1/t)**n
        p7=p5+B[7]*mp.binomial(mp.mpf("3.5"),n)*(-1/t)**n
        p9=p7+B[9]*mp.binomial(mp.mpf("4.5"),n)*(-1/t)**n
        p11=p9+B[11]*mp.binomial(mp.mpf("5.5"),n)*(-1/t)**n
        err1,err3,err5,err7,err9,err11=[abs(p/exact-1) for p in [p1,p3,p5,p7,p9,p11]]
        check(err3<err1)
        check(err5<err1)
        check(err5<mp.mpf(".001"))
        check(err7<err1)
        check(err7<mp.mpf(".001"))
        check(err9<err1)
        check(err9<mp.mpf(".002"))
        check(mp.isfinite(err11))
        # Early nonmonotonic comparisons are observations, not discarded.
        ar.append(dict(n=n,order=2*n,leading_relative_error=mp.nstr(err1,45),cubic_relative_error=mp.nstr(err3,45),quintic_relative_error=mp.nstr(err5,45),quintic_improves_cubic=bool(err5<err3),seventh_relative_error=mp.nstr(err7,45),seventh_improves_quintic=bool(err7<err5),ninth_relative_error=mp.nstr(err9,45),ninth_improves_seventh=bool(err9<err7),eleventh_relative_error=mp.nstr(err11,45),eleventh_improves_ninth=bool(err11<err9),predictions=[mp.nstr(p,60) for p in [p1,p3,p5,p7,p9,p11]]))
    check(all(row["quintic_improves_cubic"] for row in ar if row["n"]>=8))
    check(not next(row for row in ar if row["n"]==7)["quintic_improves_cubic"])
    check(all(row["seventh_improves_quintic"] for row in ar if row["n"]>=7))
    check(not next(row for row in ar if row["n"]==6)["seventh_improves_quintic"])
    check(all(row["ninth_improves_seventh"] for row in ar if row["n"]>=10))
    check(all(not row["ninth_improves_seventh"] for row in ar if row["n"]<10))
    local=[]
    for xs in [".01",".001",".0001",".00001"]:
        x=mp.mpf(xs);tt=t+q*x*x
        pp=[d+sum(B[m]*x**m for m in range(1,n+1)) for n in range(1,12)]
        sol=mp.findroot(lambda z:reH(z,tt),(pp[-1],pp[-1]+abs(B[1]*x)*mp.mpf(".001")),tol=mp.mpf("1e-82"))
        errs=[abs(sol-p) for p in pp]
        check(sol<d)
        check(abs(spectral(sol,tt)[1])<mp.mpf("1e-80"))
        check(all(errs[i+1]<errs[i] for i in range(10)))
        local.append(dict(x=xs,delta=mp.nstr(sol,60),errors=[mp.nstr(z,35) for z in errs]))
    asymptotic=dict(**{"b"+str(m):mp.nstr(B[m],60) for m in range(1,12)},leading_amplitude=mp.nstr(amplitude,60),coefficient_tests=ar,local_tests=local,conditional_on_dominant_fold=True)
out=dict(revision="R105",predecessor_receipt_sha256="765517d79aec52bbe481537c90fd5bc66742658356838fa677077e295c1266b4",assertions=checks,precision_decimal_digits=mp.mp.dps,fold_precision_decimal_digits=90,log_interval_terms=N,predecessor_matches=16,pole_coefficients_checked=459,coefficients=cert,signs=signs,ratios=ratios,rows=rows,fold=fold,asymptotic=asymptotic,numerical_roots_interval_certified=False,convergence_radius_certified=False)
Path(__file__).with_name("hjc482h-r105-results.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))






