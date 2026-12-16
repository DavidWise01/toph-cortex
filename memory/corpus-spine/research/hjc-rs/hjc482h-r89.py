import json
from pathlib import Path
import numpy as np
from scipy.optimize import brentq

g=27/8
d0=1/6
checks=0
def check(ok):
    global checks
    assert ok
    checks+=1

def measure(eta,d):
    s=np.array([1/3+eta,1/3,1/3-eta])
    A=d*(np.ones((3,3))-np.eye(3))
    rho=np.diag(s)+A
    w,V=np.linalg.eigh(rho)
    L=(V*np.log(w))@V.T
    C=np.dot(w,np.log(w))-np.dot(s,np.log(s))
    sigma=g*np.trace(A@L)
    return float(sigma/C),float(C),float(sigma),float(min(w)),float(sum(w))

ratio,C,sigma,w,tr=measure(0,d0)
check(abs(ratio-2*g)<1e-12)
check(abs(C-np.log(2)/3)<1e-12)
check(abs(sigma-9*np.log(2)/4)<1e-12)
check(abs(w-1/6)<1e-12)
check(abs(tr-1)<1e-12)
for d in np.linspace(.005,.325,65):
    ratio,*_=measure(0,d)
    if abs(d-d0)>1e-10:
        check((ratio-2*g)*(d-d0)>0)

rows=[]
for eta in [.001,.002,.005,.01,.02,.04,.06,.08]:
    def F(d): return measure(eta,d)[0]-2*g
    check(F(.14)<0<F(.18))
    d=brentq(F,.14,.18,xtol=1e-14)
    ratio,C,sigma,w,tr=measure(eta,d)
    check(w>0)
    check(abs(tr-1)<1e-12)
    check(abs(ratio-2*g)<1e-10)
    check(abs(measure(-eta,d)[0]-ratio)<1e-10)
    check(d<d0)
    rows.append(dict(eta=eta,delta=d,curvature_coefficient=(d0-d)/eta**2,quartic_residual=(d-d0+2*eta**2)/eta**4,min_eigenvalue=w))
check(abs(rows[0]['curvature_coefficient']-2)<1e-4)
check(abs(rows[1]['curvature_coefficient']-2)<1e-3)
out=dict(assertions=checks,terminal_delta=d0,terminal_ratio=2*g,terminal_entropy=float(np.log(2)/3),predicted_quadratic_coefficient=2,rows=rows)
Path(__file__).with_name('hjc482h-r89-results.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
