"""Exact integer/rational bounds for the fixed autocorrelation kernel.
Python 3.10+ with no external dependencies. No numerical zero data are used.
"""
if not __debug__:
    raise SystemExit("Run with assertions enabled, without -O.")

from fractions import Fraction as F
from math import isqrt

Q = 10**24
N = 1 << 15
steps = 36
A = [348, 327, 271, 192, 109, 38, -10, -32, -30, -16, -2, 10, 16]
A = A[:0:-1] + A
n = len(A) - 1
B = [sum(a*b for a,b in zip(A, A[j:])) for j in range(n+1)]
B = B[:0:-1] + B
lam = F(B[n], 10**6)
peak = F(sum(map(abs, A))**2, 20*10**6)
b2 = F(2*sum(x*x for x in B) + sum(x*y for x,y in zip(B,B[1:])), 60*10**12)
assert lam == F('0.587502') and peak == F('0.3011058')
assert max(map(abs,B)) == B[n] and 2*lam*20 < 24

def up(x,y):
    return -((-x)//y)

def transition(u,v):
    """Enclose Q*S(u/v). Use 1-x <= exp(-x) <= 1/(1+x) for x>=0."""
    if u <= 0: return 0,0
    if u >= v: return Q,Q
    if 2*u > v:
        lo,hi = transition(v-u,v)
        return Q-hi,Q-lo
    num,den = v*(v-2*u), (u*(v-u)) << steps
    lo,hi = max(0,Q-up(Q*num,den)),up(Q*den,den+num)
    for _ in range(steps):
        lo,hi = lo*lo//Q,up(hi*hi,Q)
    return Q*lo//(Q+lo),up(Q*hi,Q+hi)

def log2v(u,v):
    """Enclose Q*log(2u/v). The rational atanh argument has modulus <=1/7."""
    a,b = 2*u-v,2*u+v
    assert abs(a)*7 <= b and 2*Q*49 < 48*7**37
    z = sum(2*Q*a**j // (j*b**j) for j in range(1,37,2))
    # 18 floors, plus tail strictly below 1 in scaled units.
    return z-1,z+19

def knot_value(s):
    """Floor of Q*b(s/Q) for linear interpolation on the 1/20 mesh."""
    i,r = divmod(20*s,Q)
    i += n
    assert 0 <= i < 2*n
    return ((Q-r)*B[i]+r*B[i+1])//10**6

def bounds():
    lo_h = hi_h = norm_lo = norm_hi = cross_lo = 0
    den = 8*N
    last = None
    for j in range(N+1):
        u = 3*N+2*j
        a,b = transition(min(16*u-6*den,10*den-16*u),den)
        r = isqrt(Q**2*den//u)
        x,y = log2v(u,den)
        x += Q//100
        y += Q//100
        if last is not None:
            a0,b0,r0,x0 = last
            # Grid contains every window breakpoint. 1/sqrt(v) decreases.
            low,high = min(a,a0),max(b,b0)
            lh,uh = low*r, high*(r0+1)
            lo_h += lh
            hi_h += uh
            norm_lo += low**2
            norm_hi += high**2
            # Minimum of piecewise affine b on the entire log interval.
            m = min(knot_value(x0),knot_value(y))
            for k in range(up(20*x0,Q), 20*y//Q+1):
                m = min(m, B[n+k]*Q//10**6)
            cross_lo += m*(lh if m>=0 else uh)
        last = a,b,r,x
    scale = 4*N*Q**2
    return F(lo_h,scale),F(hi_h,scale),F(norm_lo,scale),F(norm_hi,scale),F(cross_lo,scale*Q)

def show(key,x):
    # Decimal approximations in this printout are for readability only.
    print(key, float(x), ' exact', x)

if __name__ == '__main__':
    hl,hh,g2lo,g2,j = bounds()
    show('g2 lower',g2lo)
    c = (g2+b2-2*j)/2
    for key,val in [('h lower',hl),('h upper',hh),('g2 upper',g2),
                    ('b2',b2),('cross lower',j),('residual upper',c),
                    ('lambda',lam),('peak upper',peak)]:
        show(key,val)
    C,T = F('.01025'), F('.05857')
    assert F('.26638') < hl <= hh < F('.26641') and T*64*hh < 1
    assert F('.175') < g2lo <= g2 < F('.175721') and 0 < c < F('.010218') < C
    for u,coef in [(F('.058'),F(1)),(F('.07'),F('.77'))]:
        diff = T-lam*u*coef
        assert diff>0 and diff**2>C*u
    # Uniform local zero density, with pi > 3.141. Both center strip
    # and neighbor strip have length 0.2.
    cost = peak/(10*F('3.141')*lam)
    assert cost < F('.01632')
    low = (F('.77')-cost)**2-cost
    assert low > F('.5517')
    show('loss per strip upper',cost)
    show('separated pair lower (liminf)',low)
    print('PASS: constants only, not a verification of analytic hypotheses or of Goldbach.')
