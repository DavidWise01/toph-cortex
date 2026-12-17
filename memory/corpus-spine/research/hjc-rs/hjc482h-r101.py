"""R101: generalized exact recurrence for the even critical entropy branch."""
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
for m in range(1,27):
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

coeffs=generate(13)
# Validate original receipt before crediting its exact coefficient lineage.
import hashlib
raw=Path(__file__).with_name("hjc482h-r100-results.json").read_bytes()
check(hashlib.sha256(raw).hexdigest()=="52d0c9cf000cd88ad35633b68ae4f31926214fc498ae028086f42f1a298b7666")
prior=[c["exact"].replace("ln(2)","L").replace("^","**") for c in json.loads(raw)["coefficients"]]
check(len(prior)==12)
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
    p=[d0+sum(cnum[i]*e**(2*i+2) for i in range(n)) for n in [11,12,13]]
    root=mp.findroot(lambda D:measure(e,D)[0],(p[-1]-mp.mpf(".00001"),p[-1]+mp.mpf(".00001")),tol=mp.mpf("1e-145"))
    residual,w=measure(e,root)
    check(min(w)>0)
    check(abs(sum(w)-1)<mp.mpf("1e-145"))
    check(abs(residual)<mp.mpf("1e-140"))
    check(abs(measure(-e,root)[0])<mp.mpf("1e-140"))
    errors=[abs(root-q) for q in p]
    check(errors[2]<errors[1]<errors[0])
    check(p[1]>root>p[2])
    rows.append(dict(eta=estr,delta=mp.nstr(root,115),errors=[mp.nstr(x,70) for x in errors],order28_residual=mp.nstr((root-p[-1])/e**28,70)))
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
with mp.workdps(70):
    reH=lambda d,t:mp.re(spectral(d,t)[1])
    d=mp.mpf(1)/6
    continuation=[]
    for j in range(1,27):
        t=-mp.mpf(j)/1000
        d=mp.findroot(lambda x:reH(x,t),(d,d+mp.mpf(".001")),tol=mp.mpf("1e-62"))
        C,h,w=spectral(d,t)
        hd=mp.diff(lambda x:reH(x,t),d)
        check(abs(h)<mp.mpf("1e-60"))
        check(min(mp.re(x) for x in w)>0)
        check(hd>0)
        continuation.append(dict(t=str(t),delta=mp.nstr(d,45),H_delta=mp.nstr(hd,45)))
    d,t=mp.findroot(lambda d,t:(reH(d,t),mp.diff(lambda x:reH(x,t),d)),(d,t),tol=mp.mpf("1e-62"))
    C,h,w=spectral(d,t)
    hd=mp.diff(lambda x:reH(x,t),d)
    hdd=mp.diff(lambda x:reH(x,t),d,2)
    ht=mp.diff(lambda x:reH(d,x),t)
    independent=d*mp.diff(lambda x: spectral(x,t)[0],d)-2*C
    check(abs(h)<mp.mpf("1e-60"))
    check(abs(hd)<mp.mpf("1e-60"))
    check(abs(independent-h)<mp.mpf("1e-60"))
    check(min(mp.re(x) for x in w)>0)
    check(hdd<0 and ht>0)
    # Nearby distinct branches predicted by the quadratic normal form.
    eps=mp.mpf("1e-8")
    width=mp.sqrt(-2*ht*eps/hdd)
    a=mp.findroot(lambda x:reH(x,t+eps),(d-width,d-width*mp.mpf(".99")))
    b=mp.findroot(lambda x:reH(x,t+eps),(d+width,d+width*mp.mpf("1.01")))
    check(a<d<b)
    check(abs(spectral(a,t+eps)[1])<mp.mpf("1e-60"))
    check(abs(spectral(b,t+eps)[1])<mp.mpf("1e-60"))
    check(abs((b-a)/(2*width)-1)<mp.mpf(".001"))
    fold=dict(t=mp.nstr(t,60),delta=mp.nstr(d,60),candidate_eta_radius=mp.nstr(mp.sqrt(-t),60),H_abs=mp.nstr(abs(h),8),H_delta_abs=mp.nstr(abs(hd),8),H_delta_delta=mp.nstr(hdd,45),H_t=mp.nstr(ht,45),spectrum=[str(x) for x in w],nearby_delta_roots=[str(a),str(b)],normal_form_width_ratio=mp.nstr((b-a)/(2*width),30),continuation=continuation,certified=False)
# Puiseux expansion around the numerical candidate fold.
# x = sqrt(1-t/t_c), t=t_c+q x^2, q=-t_c>0.
# Solve successive x^2, x^3, x^4 coefficients of H(delta,t)=0.
with mp.workdps(70):
    q=-t
    D=lambda i,j:mp.diff(reH,(d,t),(i,j))
    hdt,hddd,htt,hddt,hdddd=[D(i,j) for i,j in [(1,1),(3,0),(0,2),(2,1),(4,0)]]
    b1=-mp.sqrt(-2*ht*q/hdd)
    b2=-(hdt*q+hddd*b1*b1/6)/hdd
    b3=-(hdd*b2*b2/2+hdt*b2*q+htt*q*q/2+hddd*b1*b1*b2/2+hddt*b1*b1*q/2+hdddd*b1**4/24)/(hdd*b1)
    check(b1<0)
    check(abs(ht*q+hdd*b1*b1/2)<mp.mpf("1e-60"))
    check(abs(hdd*b1*b2+hdt*b1*q+hddd*b1**3/6)<mp.mpf("1e-60"))
    check(abs(hdd*b1*b3+hdd*b2*b2/2+hdt*b2*q+htt*q*q/2+hddd*b1*b1*b2/2+hddt*b1*b1*q/2+hdddd*b1**4/24)<mp.mpf("1e-60"))
    amplitude=-b1/(2*mp.sqrt(mp.pi))
    ar=[]
    for n in range(6,14):
        exact=cnum[n-1]
        p1=b1*mp.binomial(mp.mpf(".5"),n)*(-1/t)**n
        p3=p1+b3*mp.binomial(mp.mpf("1.5"),n)*(-1/t)**n
        err1=abs(p1/exact-1)
        err3=abs(p3/exact-1)
        normalized=exact*t**n*n**mp.mpf("1.5")
        check(normalized>0)
        check(err3<err1)
        check(err3<mp.mpf(".001"))
        ar.append(dict(n=n,order=2*n,normalized_amplitude=mp.nstr(normalized,45),leading_prediction=mp.nstr(p1,60),corrected_prediction=mp.nstr(p3,60),leading_relative_error=mp.nstr(err1,40),corrected_relative_error=mp.nstr(err3,40)))
    check(mp.mpf(ar[-1]["leading_relative_error"])<mp.mpf(ar[0]["leading_relative_error"]))
    check(mp.mpf(ar[-1]["corrected_relative_error"])<mp.mpf(ar[0]["corrected_relative_error"]))
    local=[]
    for xs in [".01",".001",".0001",".00001"]:
        x=mp.mpf(xs);tt=t+q*x*x
        p1=d+b1*x
        p2=p1+b2*x*x
        p3=p2+b3*x**3
        sol=mp.findroot(lambda z:reH(z,tt),(p3,p3+abs(b1*x)*mp.mpf(".001")),tol=mp.mpf("1e-62"))
        e1,e2,e3=[abs(sol-z) for z in [p1,p2,p3]]
        check(sol<d)
        check(abs(spectral(sol,tt)[1])<mp.mpf("1e-60"))
        check(e3<e2<e1)
        local.append(dict(x=xs,delta=mp.nstr(sol,60),errors=[mp.nstr(z,35) for z in [e1,e2,e3]]))
    asymptotic=dict(b1=mp.nstr(b1,60),b2=mp.nstr(b2,60),b3=mp.nstr(b3,60),leading_amplitude=mp.nstr(amplitude,60),coefficient_tests=ar,local_tests=local,conditional_on_dominant_fold=True)
out=dict(revision="R101",predecessor_receipt_sha256="52d0c9cf000cd88ad35633b68ae4f31926214fc498ae028086f42f1a298b7666",assertions=checks,precision_decimal_digits=mp.mp.dps,fold_precision_decimal_digits=70,log_interval_terms=N,predecessor_matches=12,pole_coefficients_checked=273,coefficients=cert,signs=signs,ratios=ratios,rows=rows,fold=fold,asymptotic=asymptotic,numerical_roots_interval_certified=False,convergence_radius_certified=False)
Path(__file__).with_name("hjc482h-r101-results.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))


