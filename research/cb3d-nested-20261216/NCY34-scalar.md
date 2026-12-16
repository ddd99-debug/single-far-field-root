# NCY34-3. Return to physical angular order zero and a strictly positive scalar weight

NCY34-1 and NCY34-2 also work at $m=1$, with the following changes and a different proof of positivity. In particular, **both** the simultaneous transformed amplitude and its free companion then occur at physical angular order zero. The numerical-looking constants in this note are rational bounds for an auxiliary scalar function, not a finite-accuracy replacement for the Helmholtz matching problem.

## An explicit strictly positive weight for $m=1$

Put $r=ks$ in this subsection and
\[
   h_1(s)=\int_0^\infty \frac{t e^{-t}}{t-ir}\,dt,\quad
   \frac1{h_1(s)}=1+b(r)-ir(1+g(r)).
\]
The compression proof of NCY34-1 still gives a finite positive measure $\mu$ with
\[
  B(z)=z+2-\int\frac{d\mu(t)}{t+z},\qquad
  B(-ir)=1/h_1(s).
\]
Here $B(0+)=1$, so $\int t^{-1}d\mu=1$, but the $t^{-2}$ moment used there is no longer finite. Instead use
\[
    b(r)=\int\frac{r^2}{t(t^2+r^2)}\,d\mu(t),\qquad
    g(r)=\int\frac{1}{t^2+r^2}\,d\mu(t).
\]
They are respectively nonnegative increasing and nonnegative decreasing. By the formula preceding (4) in NCY34-1,
\[
                   \frac{a_1(s)}k=2b(r)-\frac32+(1+4b(r))g(r).
\]
We claim the uniform bound
\[
                              a_1(s)>\frac{2k}{25}\quad(s>0).         \tag{1}
\]

Here is a finite rational certificate with elementary error estimates. The list in the code below has triples $(j,B,G)$ giving lower bounds $b(j/100)>B/1000$ and $g(j/100)>G/1000$. Use the lower $b$ from the **preceding** node and the lower $g$ from the current node on each intervening interval. Start with $b\ge0$ and end with $g\ge0$. These inequalities imply (1) on the whole positive half-line by the monotonicities just proved.

To verify each triple use composite Simpson quadrature for the two real components of $f(t)=e^{-t}t/(t-ir)$ on $[0,24]$ with step $\delta=1/2048$. The discarded tail is bounded by $e^{-24}<10^{-9}$ (for example $e>5/2$ by its series). For the chosen $r\ge1/20$, differentiating $t/(t-ir)=1+ir/(t-ir)$ gives
\[
  |f^{(4)}(t)|\le1+4/r+12/r^2+24/r^3+24/r^4<5\cdot 10^6.
\]
Simpson is exact on cubics. On each two-step panel subtract the midpoint Taylor polynomial of degree three and integrate the absolute remainder bound $5\cdot10^6|t-t_{\rm mid}|^4/24$ both continuously and by the positive Simpson weights. The summed error is at most $24\cdot 5\cdot10^6\,\delta^4/45$. In the integer loop below $v/M$ approximates $e^{-\delta}$ to less than $2/M$ by the alternating series. Thus $e/M$ in that loop approximates $e^{-i\delta}$ at integer step index $i$ (a real exponential) to at most $3i/M$ by induction, including the integer rounding. The two additional divisions by floors contribute less than $1/M$ apiece before weighting. The quadrature weights sum to $24$ after their final normalization. The combined error in each real coordinate is therefore below $10^{-6}$. The final division uses the lower numerators and an upper denominator. Every check uses integers or exact rational numbers.

```python
from fractions import Fraction as F
M = 10**20
N = 24*2048
c = F(1)
t = F(1)
for i in range(1,9):
    t = -t/(2048*i)
    c += t
v = int(c*M)
table = [(5,54,1827),(10,95,1350),(15,130,1104),(20,161,946),
         (25,189,833),(30,214,747),(40,260,622),(50,299,534),
         (60,334,469),(75,381,395),(90,422,341),(110,470,287),
         (135,520,238),(165,572,196),(200,621,160),(250,679,124),
         (300,724,99),(400,791,68)]
last=F(0)
for j,B,G in table:
    e=M
    x=y=0
    b=2048*j
    for i in range(N+1):
        a=100*i
        w=1 if i in (0,N) else (4 if i%2 else 2)
        x+=w*(e*a*a//(a*a+b*b))
        y+=w*(e*a*b//(a*a+b*b))
        e=e*v//M
    x=F(x,6144*M)
    y=F(y,6144*M)
    err=F(1,10**6)
    den=(x+err)**2+(y+err)**2
    assert (x-err)/den-1>F(B,1000)
    assert (y-err)/den/F(j,100)-1>F(G,1000)
    assert 2*last-F(3,2)+(1+4*last)*F(G,1000)>F(2,25)
    last=F(B,1000)
assert 2*last-F(3,2)>F(2,25)
```

## Endpoint checks for the two actions

At this order $h_1(s)=1+ir\int_0^\infty e^{-t}/(t-ir)\,dt$ gives
\[
 h_1(s)=1+O(s(1+|\log s|)),\qquad
 h_1'(s)=O(1+|\log s|)\qquad(0<s\le1).
\]
For the derivative one can use the same integral and split at $t=r,1$ (for small $r$), or use (1) of NCY34-1. The same estimates hold for $A=1/h_1$, with constant term one. In particular $v(s)=O(s(1+|\log s|))$, $w(s)=O(1)$, and $a_1(s)=O(1+|\log s|)$ there. At infinity $a_1(s)-k/2=O(s^{-2})$ still holds by the finite mass of the measure in (5) of NCY34-1; this formula at each $s>0$ does not require its inverse-square moment. Moreover $g(r)\to\infty$ as $r\downarrow0$, by the displayed integral for $h_1$: its imaginary part divided by $r$ is $\int_0^\infty e^{-t}t/(t^2+r^2)dt$. Thus $a_1(s)\to\infty$ there.

The single transforms $P,Q$ and their first derivatives are bounded on compact pieces up to the axes (use the factor $s$ preceding $h_1$). The normal component of the relevant current in (6) of NCY34-1 tends to zero there, also in the transformed coordinate where the weight no longer has a positive vanishing power, because the normal terms have factors $s$ and $v(s)$. All the compact current sources are integrable. At infinity the estimates of NCY34-1 §Why the true outgoing sign matters still hold with $m=1$; the derivative of $s h_1$ is bounded down to zero. In particular the individual absolute $Q$ work is strictly positive and finite in the pure experiment and the weighted mass grows linearly for every nonzero smooth added incident amplitude.

For the simultaneous transform $R$ in NCY34-2 the first derivatives may now grow logarithmically at the axes, and the coefficient $a_1(x)-a_1(y)$ is locally logarithmic. The extra factor $x$ or $y$ in the normal current still kills it. The estimates at infinity for the **scaled radial** derivatives in (4)–(6) of NCY34-2 use boundedness of $sA'(s)$ near zero, not boundedness of $A'(s)$ itself. The tail of the signed volume term in (7) there is absolutely integrable since $a_1(s)-k/2$ is integrable in $ds$ over the whole half-line and $|R|^2=O((x+y)^{-2})$ at large distance. In the focus continuity argument on a bounded set one may use $xy=\rho^2$, so the possible logarithms of the small variables are bounded by $C(1+|\log\rho|)$, which is integrable in the physical meridian. In particular the complete focus reversal and the two opposite signed wall identities hold without an omitted endpoint term.

## The free companion in the original scalar equation

Here $\rho^{m-1}e^{i(m-1)\varphi}=1$. With the focus as origin let
\[
             \mathcal B=z\Delta-(X\cdot\nabla)\partial_z-\partial_z
\]
be the axial parabolic generator of 71-CPR3. For an axial Helmholtz solution $U$,
\[
 (\partial_x x\partial_x+k^2x/4)U=-\mathcal B U/2,\qquad
             p\,L_{0,x}(U/p)=-(\mathcal B+ik)U/2 .
\]
The first identity follows by the change of variables and the equation: $\partial_x=(y/(2\rho))\partial_\rho+\partial_z/2$, and the cylindrical term $U_\rho/\rho$ must be retained. The second is direct conjugation. Applying twice is valid because the two separated operators commute, so $pL_{0,x}(U/p)$ again solves the axial Helmholtz equation. Thus for the companion $T$ in NCY34-2,
\[
                      pT=\tfrac14(\mathcal B+ik)(\mathcal B+3ik)U .
\]
This is an outgoing field on the pure experiment since the generator acts on the incident plane by $-ik$ and on the outgoing solution by an outgoing derivative as checked in 71-CPR3. Equivalently, its two terminal coefficients have been computed explicitly in NCY34-2. The physical scalar field $-pR$ has **both** of these leading coefficients while its equation has the additional potential in (2) of that note. They have equal signed fluxes at infinity, without an assertion of equal values in the fluid.

The simultaneous action consequently returns to the original azimuthal sector and retains all poles. Its free companion still prevents treating the coincident remote coefficient as two independent scattering measurements. Nothing here proves that the given sign inequalities for the two actual walls are inconsistent.
