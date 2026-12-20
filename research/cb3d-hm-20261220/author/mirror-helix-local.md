# Exact negative-power moments for a helical rim

HM author lemma. We work first with a **purely local finite matrix**, in the relative angular index $m=n-1$. There is no $J$ symmetry. The two actual signed tests must be used together for a real displacement. The assertion is uniform for angular orders up to any fixed power of $\log(1/s)$, with the finite upper corner index fixed before $s\downarrow0$. It does not assert a nonlinear inverse uniform in corner index. See mirror-helix-transfer.md for the relation to actual mixed test fields.

## 1. Normalization

Use the conjugated meridian variables of guide-primal.md and helix-start.md,
$$
  \varrho+i x_0=1+t e^{-i\theta}+t^2 e^{-2i\theta}/4,
  \quad 0<\theta<\alpha=3\pi/4,\quad t=\sqrt2(1-\varrho)
                         \quad\hbox{on the Dirichlet ray}.
$$
Set
$$
 \nu_i=(2i+1)2/3,\qquad \phi_i(\theta)=\sqrt{2/\alpha}\cos(\nu_i\theta),
 \quad c_i=\phi_i'(\alpha)\ne0,\quad
 v_n=k^2+1/4-n^2,\quad a_n(q)=-v_n/[4(1+q)] .
$$
We need $v_1\ne0$. For a zero-trace field use the flat pressure
$t^{-1}\partial_\theta(\sqrt{\varrho}\,U)$ on that ray. The reference physical pressure adds the real factor $(d\sqrt{\varrho})^{-1}$ where $d=|1+t e^{-i\theta}/2|$. Thus in a pair of such pressures against a vertical height the real common measure factor relative to $dt\,d\ell/(2\pi)$ is
$$
               w(t)=1/(\sqrt2\,d^2)>0 .
$$
Indeed the projected measure is $\varrho\,dt/\sqrt2$ after taking absolute values. The metric correction for a flat change of graph has zero Taylor jets here. A constant normalization of either field or the $1/(2\nu_i)$ of the Green formula is absorbed in the row constants below.

Suppose the local flat pressure has the helical form
$$
        c_1 e^{i\ell} t \big( R(t)+ i b t^4 I(t)\big)
                                                              \tag{HL1}
$$
where $b$ is real, bounded away from zero and bounded above in absolute value. The real analytic functions have
$$
  R(t)=1+a_1(2)t^2+O(t^3),\qquad I(t)=1+a_1(6)t^2+O(t^3).
                                                              \tag{HL2}
$$
In (Y1) of helix-start.md take $b=(c_4/c_1)\Im b_{\rm(Y1)}$ and absorb the real part of the coefficient of the order-six field into $R$. An overall phase or nonzero scalar may be divided out before taking real components. The calculation below only needs the indicated Taylor polynomials through finitely many orders with real coefficients. In particular the order-six coefficient may vary.

For signed test frequency $n$ and leading power $-\nu_i$ take the purely local negative branch with character $e^{-in\ell}$. For **every** less singular negative resonance take zero free coefficient. Write its flat pressure without character, through the required finite order, as
$$
        c_i t^{-\nu_i-1} P_{i,n}(t),\qquad
        P_{i,n}=1+a_n(-\nu_i)t^2+
                     \sum_{r=3}^{L} t^r p_{i,n,r}(\log t).
                                                              \tag{HL3}
$$
One can take $L>\nu_N+2$ for a given final index $N\ge10$. The convention on free positive powers is immaterial for negative moments. For definiteness set all free coefficients of subsequent resonant powers to zero in this formal branch. All $p_{i,n,r}$ are real polynomials in $\log t$, with coefficients even polynomials in $n$ of degree at most $r$. Their log degrees are bounded in terms of $N,L$.

For the verification, the conjugated meridian equation at character $n$ is the flat sector equation with analytic potential $V_n=d^2(k^2+(1/4-n^2)/\varrho^2)$, whose constant is $v_n$. In the equation multiplied by $t^2$ the potential starts at relative order two. At signed power $q+r$ invert
$$
          (\partial_{\log t}+q+r)^2+\partial_\theta^2
$$
on polynomial data with angular Neumann and Dirichlet endpoints. On the angular kernel use $\partial_{\log t}^2+2(q+r)\partial_{\log t}$ and set the integration constant to zero. At $q+r=0$ the angular operator is invertible. This gives the degree bound by induction, since using a factor quadratic in $n$ costs at least two orders. There is no order-one correction. At order two a leading $\phi_i$ gives $-v_n\phi_i/[4(1+q)]$ since $q^2=\nu_i^2$ and no exponent $q=-1$ occurs. This gives (HL2) and (HL3), including their signs. The order-six imaginary field in (HL1) has no lower terms. In particular the common metric must not be built into just one of the two analytic correction formulas.


## 2. Simultaneous elimination of all negative low rows

Let $[\,\cdot\,]_{<0}$ retain **all** strictly negative powers and their logarithms in a finite polyhomogeneous expansion. Define
$$
     F_{i,n}(t)=\left[t^{-\nu_i}\big(R(t)+ i b t^4 I(t)\big)
                                      P_{i,n}(t)\right]_{<0}.     \tag{HL4}
$$
The normalized Green functional has the constants $c_1 c_i/(2\nu_i)$ removed. Its negative part at $n=1+m$ on a real height $h$ is the radial integral of $F_{i,1+m} w h_m$, with $h_m$ the coefficient at $e^{im\ell}$. The conjugate of the part at $n=1-m$ uses $\overline{F_{i,1-m}} w h_m$ by reality. In particular **one** complex input at positive $m$ must serve both complex rows. At zero the single input is real. We denote both radial kernels and their resulting scalar rows by the same letters for the following real-linear or complex-linear changes.

For $m>0$ put
$$
 \begin{split}
 S_{i,m}&=\tfrac12\big(F_{i,1+m}+\overline{F_{i,1-m}}\big),\\
 W_{i,m}&=\frac{1-\nu_i}{m}
                      \big(F_{i,1+m}-\overline{F_{i,1-m}}\big).
 \end{split}                                                     \tag{HL5}
$$
$S_{i,m}$ has leading power $t^{-\nu_i}$ and $W_{i,m}$ has leading power $t^{-\nu_i+2}$, both with coefficient one whenever retained. Indeed
$$
             a_{1+m}(-\nu_i)-a_{1-m}(-\nu_i)=m/(1-\nu_i).
$$
The imaginary term starts two orders later than this difference. The weak negative row is identically zero exactly for $i=0,1$. Thus use all $S$ and $W$ for $2\le i\le N$ together with the two $S$ for $i=0,1$. Their leading powers are mutually distinct: $2$ is not a multiple of $4/3$. The remaining powers in each row are at least one higher, with polynomial logarithms allowed.

For $m=0$ put $S_{i,0}=\Re F_{i,1}$. For $i\ge3$ form
$$
 \begin{split}
           V_i&=b^{-1}\Im F_{i,1}-S_{i-3,0},\\
           \mu_i&=v_1\left(\frac{1}{21}
                        -\frac{1}{(1-\nu_i)(5-\nu_i)}\right).
 \end{split}                                                     \tag{HL6}
$$
The two leading terms in the subtraction at power $-\nu_i+4=-\nu_{i-3}$ cancel. Neither factor has an order-one correction. At power $-\nu_i+6$ the coefficient before negative projection is exactly
$$
      a_1(6)+a_1(-\nu_i)-a_1(2)-a_1(4-\nu_i)=\mu_i .
$$
The relative order-two corrections here have no logarithms. The bracket can vanish only if $\nu_i=8$ or $-2$, neither allowed. For $i\ge5$ its absolute value is bounded below by
$\min(9/133-1/21,1/21-9/253)>0$, by the consecutive exponents $22/3,26/3$ and monotonicity for larger indices. This is the precise mismatch underlying (R11). Take
$$
                  W_{i,0}=\mu_i^{-1} V_i\qquad(5\le i\le N).
$$
It starts at power $-\nu_i+6$ with coefficient one. These powers and all $-\nu_i$ are mutually distinct because $6$ is not a multiple of $4/3$. For $i=3,4$ the subtracted row $V_i$ has no strictly negative term. For $i=0,1,2$ the original imaginary row has no negative term. Retain **every** real row $S_{i,0}$ including $S_{4,0}$, even if the actual coefficient at that index is left free. Thus the omitted low imaginary negative rows are zero or exactly $b S_{i-3,0}$. In particular dropping the unsubtracted $i=3,4$ imaginary rows without retaining $S_{0,0},S_{1,0}$ would not justify their disappearance.

We have described the complete negative-power system, including $i=0,\ldots,9$, for the model (HL1). All real changes of rows and their reconstructions on the retained range have norms bounded by $C_N(1+m)$, uniformly for $b$ in the indicated set. Whenever the low negative rows are set to zero, no information about their nonnegative terms is being imposed by (HL5) or (HL6).

## 3. Uniform annular inverse

Let $0<s\ll1$, $M\le(1+|\log s|)^A$ for a fixed $A>0$, and use real heights
$$
       h(t,\ell)=s\, w(t)^{-1}H(t/s,\ell),\qquad
       H(u,\ell)=\sum_{|m|\le M} H_m(u)e^{im\ell},
       \qquad H_{-m}=\overline{H_m}.                              \tag{HL7}
$$
All profiles will be compactly supported in a fixed compact subinterval of $1<u<2$. The harmless factor $w^{-1}$ can be regarded as part of the profile. Equivalently keep the original height convention and include $w$ in the radial moments. For a retained row with leading power $-\rho<0$, the normalizing factor on its functional is $s^{\rho-2}$, because the height and $dt$ each supply one $s$. Thus the scaled row on the profiles is
$$
           \int_1^2 \big(u^{-\rho}+E_{s,m}(u)\big) H_m(u)\,du,
       \qquad \|E_{s,m}\|_{C^d[1,2]}
           \le C_{N,d} s(1+|m|+|\log s|)^{B_N}                  \tag{HL8}
$$
for every fixed $d$. The exponent $B_N$ can be chosen independent of $d$. Indeed (HL2)–(HL6) are finite sums after projection, with every nonleading surviving term of relative order at least one. On this compact rescaled interval derivatives of $(\log(su))^r$ do not increase its log degree. For the two lists one has
$$
  \rho=\nu_i\quad(S),\qquad \rho=\nu_i-2\quad(W,\ m>0),\qquad
                         \rho=\nu_i-6\quad(W,\ m=0).             \tag{HL9}
$$

In each list choose fixed real dual profiles to the functions $u^{-\rho}$. For example, multiply these functions by a smooth compactly supported nonnegative bump strictly positive on some interval and use the inverse of their weighted Gram matrix. It is positive definite by independence of the exponentials in $\log u$. There are two fixed lists, one for $m=0$ and one for all positive $m$. On these profiles the scaled matrices of (HL8) differ from the identity by $O_N(s(1+M+|\log s|)^{B_N})$ in operator norm. Choose $s$ sufficiently small at the fixed $N,A$. Their inverses have norm at most two, over the reals at $m=0$ and over the complex numbers for the two-row system at every positive $m$. Restoring negative input frequencies by conjugation gives a real height. The solution is exact for the negative-power matrix, not just for its limiting leading powers.

In particular all normalized original complex targets for $10\le i\le N$, $|n-1|\le M$ can be imposed, while every negative low row $0\le i<10$ is identically zero. In changing the targets use the **same** subtractions as (HL6), including across $i=9,10$. If the original requested array $y$ is zero below $J\ge10$, the coefficient norm of the resulting profiles satisfies
$$
             \|H\|_{\rm prof}\le C_N s^{\nu_J-8}\|y\|_{\ell^2}.
                                                               \tag{HL10}
$$
Here the profile norm is the square sum of the coefficients in the fixed dual-profile bases. Indeed the worst factor is $s^{\nu_J-8}$ for the weak zero-mode row. If a target at index $j$ also enters the subtracted row at $j+3$ the latter factor is $s^{\nu_j-4}$, which is smaller. The weak nonzero-mode rows have the similarly smaller factor $s^{\nu_i-4}$ times a bounded multiple of $1/m$. The estimate holds in angular Sobolev weights, or with a common $e^{\sigma |m|}$ on both real components of each relative order, since the system is block diagonal there. In physical coordinates for each fixed $d$ this gives, for example,
$$
             \|h\|_{C^d}\le C_{N,d}(1+M)^{d+1}
                                s^{\nu_J-7-d}\|y\|_{\ell^2}.
$$
If a different polynomially bounded triangular normalization of the free coefficients is used, include the corresponding finite power of $1+M$ in the estimate. The condition of zero negative low rows includes the particularly useful exact moment
$$
                    \int_1^2 H_m(u) u^{-2/3}\,du=0
                           \qquad(|m|\le M),                     \tag{HL11}
$$
because the negative part of the first strong kernel consists only of that power.

One can optionally adjoin zero moments against $u^\gamma(\log u)^q$ with $\gamma=0,1/3,2/3$ and any bounded list of nonnegative integers $q$. Use dual profiles of the enlarged system. The additional functions are independent of the negative list and each other, as is seen by continuing in $\log u$ and successively separating the largest exponential times its polynomial at $+\infty$. This does not change (HL8)–(HL11). The extra moments are unnecessary for an $O(s^{2-\epsilon})$ low error when the height is as in (HL7). If the height is instead of order one, simply omitting all nonnegative powers would not give such an estimate.

### Scope

These are local linear moment statements with the prescribed signed-power convention. In particular $s$ can be chosen after $N$, and no uniform bound as $N\to\infty$ is implicit. Neither the finite rank assertion alone nor the small scale of the height proves convergence to an infinite-order zero or matching on any other physical wall.

## 4. Leaving the actual order-six row free

One useful freedom in the model is that the **character-one** free coefficients at integer corner orders $2,6,10,\ldots$ can be prescribed independently through any fixed order, setting every noninteger coefficient to zero. In particular, if the constant relative mode of the order-six coefficient is allowed to change while the order-ten coefficient is held fixed, these prescriptions still have an analytic helical model. It suffices for (HL2) that the leading coefficient is normalized to one and that the imaginary part at order six stays nonzero.

Indeed take the ODE and real analytic solution $F_c$ of helix-start.md §1, and consider
$$
        \tfrac12\big(F_c(\xi)F_{-c}(\eta)+F_{-c}(\xi)F_c(\eta)\big).
$$
After multiplication by $e^{i\ell}$ this solves the fixed Helmholtz equation, is even across the mirror, and vanishes on both parabolic faces. All Taylor coefficients in $c$ have the same properties. The coefficient of $c^j$ in $F_c(1+X)$ starts at $(-1)^j X^{2j+1}/(2j+1)!$ by the ODE with the fixed initial data. Thus the coefficient of $c^{2r}$ in the symmetrized product starts at homogeneous degree $4r+2$ with the nonzero monomial $(\xi-1)^{4r+1}(\eta-1)/(4r+1)!$ for $r\ge1$. At $r=0$ it starts at $(\xi-1)(\eta-1)$. The cylindrical conjugation has value one at the edge, so the leading mode of that coefficient in the sector is a nonzero multiple of $\phi_{1+3r}$ by the equation and the mixed endpoints. All the fields are analytic there, so no logarithmic or noninteger terms occur. Finite triangular elimination now gives the assertion. Higher regular coefficients may depend on the model chosen. This argument only prescribes a finite list and gives no convergence statement for arbitrary infinite coefficient sequences.
