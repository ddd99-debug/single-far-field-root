# R014 P002: a source-dependent ray excludes the complete symmetric two-source family

Terminal verdict for this finite author stage: **CHECKPOINT**.

RH_MODE=RETHLAS_ONLY. MODE=TERMINAL_DUAL_TRACK.
problem_id=`cb2d/CB2D-R001-20261016`.
Activation=`CB2D-R014-20261020T150352Z-e3558c10`.
Hard end=`2026-10-20T21:03:52Z`.
This is participating author mathematics after the permitted first-draft
exchange. It is not independent acceptance or termination of R014.
All P001 files remain byte-for-byte unchanged.

## 1. Outcome and exact scope

The new mechanism is a combination of the original optical theorem with
a zero-free escape ray for the *same exact source field*. It excludes a
whole first wall, anywhere, for C001's normalized symmetric two-monopole
family. C001 had excluded a local wall through its prescribed midpoint.
No midpoint, convexity, symmetry, star-shapedness, or analyticity condition
is imposed on the wall in the present result.

The full original inverse problem remains open here. The theorem below
does not cover arbitrary outgoing fields, arbitrary two-source strengths,
or arbitrary actual materials. It therefore receives conservative project
grade D, with a complete scoped author theorem, rather than general P/N2/X2/U.
Whole-project and literature novelty are UNKNOWN.

The key coupling is
\[
 \boxed{\quad
 \text{complete original zero wall}
 \ \Longrightarrow\
 2J_0(a)-1-J_0(2a)=0
 \ \Longrightarrow\
 7/4<a<2
 \ \Longrightarrow\
 V_a(0,y)\ne0\quad(y>a).
 \quad}                                                     \tag{1.1}
\]
The last implication contradicts an enclosing wall. The first equality
alone is *not* an obstruction: it has at least one positive root. This
failure and the separate ray calculation are both proved below.

## 2. Mandatory historical comparison and joint-control boundary

### 2.1 What R006 had already established

The complete restored `R006_C002_PHASE_ENERGY.md` was read, together with
the supplied recovery FIRST_REPORT section-8 excerpt and its binding.
For the actual nested annulus, R006 already proves
\[
 0<E_{\rm phase}=\int_{A\setminus Z}\frac{|j|^2}{|U|^2}
 \le\int_A|\nabla U|^2,\qquad
 \int_{\{|U|>\epsilon\}}\frac{|j|^2}{|U|^2}
       =\int_{\partial\{|U|>\epsilon\}}\psi\,\operatorname{Im}(dU/U),
                                                               \tag{2.1}
\]
retaining every contour. Its original-source argument excludes constant
phase on an open fluid set. It also supplies the circulating annular
eigenfield and both-sign local vortex diagnostic.

Its paid two-wall limiting formula
\[
 E_{\rm phase}=2\pi m(\psi_+-\psi_-)>0                         \tag{2.2}
\]
assumes both that U has no zeros in the open annulus and that both wall
normal derivatives are nowhere zero. The normal assumptions control
the tangential phase differential in the approaching collars. Neither
R006 nor its supplied recovery excerpt declares those assumptions automatic.

P001 §§3–4 instead uses the test
\[
 \eta_\epsilon^2\arctan\phi,\qquad
 \eta_\epsilon=\chi(|U|/\epsilon),
\]
on a nonzero component with an assumed single-valued phase. Its exact
identity and error bound are
\[
 \int \eta_\epsilon^2
       \frac{|U|^2|\nabla\phi|^2}{1+\phi^2}
 =-2\int\eta_\epsilon\arctan\phi\,j\cdot\nabla\eta_\epsilon,
 \quad
 |\mathrm{RHS}|\le 2\pi M
       \int_{\{\epsilon<|U|<2\epsilon\}}|\nabla U|^2\longrightarrow0.
                                                               \tag{2.3}
\]
This does not pass to individual wall contours or require a bounded phase
lift. Consequently it removes the nowhere-zero normal assumptions from
the zero-degree exclusion on a zero-free annulus. It also applies
componentwise with arbitrary interior zero sets. In the supplied complete
nonnested simply connected cells it forces at least one interior complex
zero, and a nonzero phase period in every nonzero component.

Those are the precise retained extensions relative to the *read* R006
statement. Strict energy, circulation, zero winding at infinity, and the
annular rotating example are old and are not claimed new. Formula (2.3)
does not establish (2.2) without its hypotheses, does not make all phase
periods vanish, and does not remove the actual surviving circulation.
The recovery excerpt audits R006, not P001. P001's extension remains an
author result without independent acceptance. This comparison corrects
the evidence available at first freeze without changing any P001 bytes.

### 2.2 What the exchanged Cauchy calculations permit

C001, R001 and MAIN001 were read as mathematical drafts, not result labels.
C001 has no complete first wall or separated near-root. R001's fixed-outer
Euler obstruction is not a no-counterpair theorem.

In their actual notation, with outer trace T and normal b, the complete
outer material has
\[
 q_+=(\partial_\nu-\Lambda)p=b-\Lambda T.                    \tag{2.4}
\]
For real controls h,g, MAIN001's complete correction interface is
\[
 LV=0,\quad V|_{\Gamma_-}=-hq_-,\quad V|_\Sigma=-gb,\quad
 \partial_\nu V+\Lambda(gb)=q_+\quad\hbox{on all }\Sigma .    \tag{2.5}
\]
Every annular kernel and the pointwise normal equation are retained.
At an exact root, V=U on the annulus supplies the surviving nonzero source.
Thus q_+ is not an independent contradiction. R001 also retains the
joint outer-control term in its radiation compatibility condition.

The present proof neither replaces b by q_+ nor reuses the fixed-outer
obstruction as a universal sign. It does not use P001's compensated
single-wall tensor. It studies one exact outgoing representation before
either first wall exists. A complete zero wall would recover the actual
physical q by the original exterior problem, and the optical theorem
would then be compulsory.

## 3. Scoped theorem: exact hypotheses

Write H=H_0^{(1)}=J_0+iY_0 on positive real arguments.
For every a>0 put
\[
 r_\pm=\sqrt{x^2+(y\mp a)^2},\qquad
 V_a(x,y)=e^{ix}-\frac{H(r_+)+H(r_-)}{2H(a)}.                \tag{3.1}
\]

**Scoped theorem P002-S.** There is no bounded C-infinity Jordan material
D strictly containing both points (0,a),(0,-a) such that V_a=0 on its
entire boundary. This holds for every a>0. In particular this family
cannot realize two original legal materials, whether nested or nonnested.

The two poles are mathematical representations; the theorem makes no
claim that V_a is an obstacle field before the hypothetical wall is
assumed. The strict source containment is exactly the common-core
physical endpoint requirement, not an auxiliary restriction on an
already realized member of this family.

The statement holds at every original preassigned k>0,d in S^1 and
every center z. Set e=Jd, z_\pm=z\pm(a/k)e and
\[
 U_{a,z}(x)=e^{ikd\cdot x}
 -\frac{e^{ikd\cdot z}}{2H(a)}
       \{H(k|x-z_+|)+H(k|x-z_-|)\}.                        \tag{3.2}
\]
No bounded smooth Jordan material containing z_+,z_- strictly has
U_{a,z}=0 on its whole boundary. Indeed the coordinates
X=kd\cdot(x-z), Y=ke\cdot(x-z) give
U_{a,z}(x)=e^{ikd\cdot z}V_a(X,Y). This preserves coefficient-one
incidence, the fixed k,d, smoothness, source containment, and boundedness.

Dependencies are stated and reconstructed below:
the original optical identity from the full source formula; the real-axis
Bessel series/asymptotics; C001 §7's positive Hankel-modulus integral,
whose proof is reproduced in §4; exact rational polynomial inequalities
with full analytic tails; and the elementary exit of a ray from a bounded
open set. Neither R013 finiteness nor a geometric comparison theorem is
used in P002-S.

## 4. Positive Hankel modulus: complete carrying calculation

For t>0 define
\[
 K(t)=\int_0^\infty e^{-2t\cosh s}\,ds.
\]
Differentiation, followed by integration of
\(\partial_s(\sinh s\,e^{-2t\cosh s})\), gives
\[
 K''+t^{-1}K'-4K=0,\qquad
 \int_0^\infty K(t)\,dt=\tfrac12\int_0^\infty\operatorname{sech}s\,ds
 =\pi/4.                                                     \tag{4.1}
\]
For the endpoint estimates one may substitute u=cosh s:
\(K=\int_1^\infty e^{-2tu}(u^2-1)^{-1/2}du\).
Splitting at u=2 and u=1/t gives K=O(1+|log t|) at zero,
K'=O(1/t), and exponential decay at infinity. These bounds also justify
the following differentiations for a in any compact subset of (0,infinity).

Put
\[
 M_*(a)=\frac8{\pi^2}\int_0^\infty
             \frac{K(t)}{\sqrt{a^2+t^2}}\,dt,\quad
 {\cal L}=\partial_a^3+\frac3a\partial_a^2+
                 (4+a^{-2})\partial_a+\frac4a.              \tag{4.2}
\]
For R=a^2+t^2 and g=R^{-1/2}, direct differentiation gives
\[
 {\cal L}g=\frac{18a}{R^{5/2}}-\frac{15a^3}{R^{7/2}}
             -\frac4{aR^{3/2}}+\frac{4t^2}{aR^{3/2}}.
\]
In the final term use 4K=K''+K'/t and integrate by parts twice with
\(v=t^2/(aR^{3/2})\). Its transferred kernel is
\[
 v''-(v/t)'=\frac1{aR^{3/2}}-\frac{12t^2}{aR^{5/2}}
                                      +\frac{15t^4}{aR^{7/2}}.
\]
Adding it to the preceding first three terms gives zero after taking
the common denominator. All endpoint terms vanish by v=O(t^2),
v'=O(t), the zero-end estimates above, and exponential decay.
Therefore \({\cal L}M_*=0\).

If w''+a^{-1}w'+w=0, its pairwise solution products solve this same
third-order equation. The products J_0^2,J_0Y_0,Y_0^2 are independent:
a relation would make a polynomial of degree at most two vanish on an
interval of values of J_0/Y_0. Its derivative cannot vanish identically,
by the Bessel Wronskian \(J_0Y_0'-J_0'Y_0=2/(\pi a)\).
The Wronskian follows from the ODE and the series at zero.
Thus these three products span the solution space.

Dominated convergence in (4.2) gives
\(M_*(a)=2/(\pi a)+o(1/a)\). The real-axis asymptotics give
\[
 J_0(a)=\sqrt{\frac2{\pi a}}\{\cos(a-\pi/4)+O(a^{-1})\},
 \quad
 Y_0(a)=\sqrt{\frac2{\pi a}}\{\sin(a-\pi/4)+O(a^{-1})\}.
                                                               \tag{4.3}
\]
A combination of the three products that is o(1/a) has all coefficients
zero, by evaluating on sequences with phases 0, pi/2, pi/4.
It follows that
\[
 \boxed{\quad |H(a)|^2=M_*(a),\qquad
  \frac{d}{da}|H(a)|^2<0,\qquad
  0<|H(a)|^2<\frac2{\pi a}\quad(a>0).\quad}                 \tag{4.4}
\]
The last strict inequality follows directly from
\((a^2+t^2)^{-1/2}<1/a\) for t>0 and (4.1).

This reconstructs C001 §7 and uses its positive integral more strongly
than the logarithmic-derivative inequality used in C's midpoint test.
It is not an independent audit of C. The underlying primary asymptotics,
restricted here to nu=0 and a>0, are NIST-DLMF formulas 10.17.3–10.17.5;
paper_id=NIST-DLMF, arXiv_id=not applicable.
See [DLMF 10.17](https://dlmf.nist.gov/10.17).

## 5. Original source condition and its exact first obstruction

In the normalization
\[
 s(r\theta)=\frac{e^{i\pi/4}e^{ikr}}{\sqrt{8\pi kr}}F(\theta)
                  +O(r^{-3/2}),
\]
\(\Phi_k=(i/4)H_0^{(1)}(k|x-z|)\) has far field
\(e^{-ik\theta\cdot z}\).
In (3.1) each Phi coefficient is 2i/H(a), so the *complete*, untruncated
far field is
\[
 F_a(\theta)=\frac{4i}{H(a)}\cos(a\theta_2).                 \tag{5.1}
\]

Assume a wall from §3 exists. Both poles are strictly inside it, so V_a
solves the homogeneous equation on its entire physical exterior, has
the original plane and outgoing remainder, and has whole-wall zero
trace. It is therefore an actual original field. No assertion about
an arbitrary q is made: q is its actual normal derivative.

For completeness the read R001 full-source identity, in these exact
constants, is
\[
 \int_\Gamma f\,\overline q
   =F_v(d)-\frac{i}{4\pi}\int_{S^1}F_v\overline F,           \tag{5.2}
\]
for an outgoing Helmholtz test v with trace f in the same exterior.
It follows from Green's identity: the plane part of the exterior
Wronskian is -F_v(d), and the scattered part is
\(i(4\pi)^{-1}\int F_v\overline F\) under the displayed asymptotic.
With v=s, f=-p and
\(F(d)=-\int_\Gamma\overline p\,q\), the left side is
\(\overline{F(d)}\). Thus
\[
 \operatorname{Im}F(d)=\frac1{8\pi}\int_{S^1}|F|^2.         \tag{5.3}
\]
This is an old standard optical identity, not a claimed new theorem.
It keeps the full original plane contribution.

Let \(M=|H(a)|^2\). The angular integral of cos(x sin theta) is
2pi J_0(x): integrate its entire cosine series termwise and use
\(\int_0^{2\pi}\sin^{2m}\theta\,d\theta
   =2\pi(2m)!/[4^m(m!)^2]\).
Consequently (5.1) gives
\[
 \operatorname{Im}F_a(e_1)=\frac{4J_0(a)}M,\qquad
 \|F_a\|_{L^2(S^1)}^2=\frac{16\pi}M\{1+J_0(2a)\}.
\]
The actual optical condition is exactly
\[
 \boxed{\Delta(a):=2J_0(a)-1-J_0(2a)=0.}                    \tag{5.4}
\]

**First obstruction to optical-only exclusion.** The exact certificates
in §6 give \(\Delta(7/4)>0\) and \(\Delta(2)<0\). Continuity therefore
gives at least one \(a_*\in(7/4,2)\) satisfying (5.4) exactly.
The assertion "the optical identity cannot hold in this family" is false.
No uniqueness or decimal approximation of this root is needed.
The next attack is a spatial, global zero-set calculation on all these
surviving parameters, rather than another moment condition.

## 6. All positive optical roots lie strictly between 7/4 and 2

### 6.1 Small and large parameters, with no numerical truncation

For 0<a<=3/2, the integral representation just proved gives
\[
 \Delta(a)=\frac1{2\pi}\int_0^{2\pi}
       2\cos(a\sin\theta)\{1-\cos(a\sin\theta)\}\,d\theta>0.
                                                               \tag{6.1}
\]
Indeed a<pi/2, the first factor is positive, the second nonnegative,
and the integrand is positive on a set of positive measure.

For a>=5, (4.4) yields
\[
 \Delta(a)\le2|J_0(a)|+|J_0(2a)|-1
 <\frac{2\sqrt2+1}{\sqrt{\pi a}}-1<0.                       \tag{6.2}
\]
For the last strict inequality, pi>3 and
\((2\sqrt2+1)^2=9+4\sqrt2<15\) suffice.

### 6.2 Exact compact-interval certificate and complete tails

For \(S_N(t)=\sum_{m=0}^N(-1)^m t^m/(m!)^2\), the full Bessel series
implies, for 0<=x<=10,
\[
 S_{31}(x^2/4)\le J_0(x)\le S_{30}(x^2/4).                 \tag{6.3}
\]
This is a full-function inequality. The tail after the listed index
alternates with decreasing terms, since their successive ratio is at
most \(25/(m+1)^2<1\) there. Earlier terms need not be decreasing.
At x>0 both displayed inequalities are strict.
The series is NIST-DLMF 10.2.2 with nu=0; its absolute convergence also
follows immediately from the ratio test.

Put t=a^2/4 and define the rational polynomials
\[
 L(t)=2S_{31}(t)-1-S_{30}(4t),\qquad
 P(t)=2S_{30}(t)-1-S_{31}(4t).
                                                               \tag{6.4}
\]
Then \(L(t)\le\Delta(a)\le P(t)\). Both have degree 31.
Their coefficients at 1<=m<=30 are
\[
 (-1)^m(2-4^m)/(m!)^2;
\]
the constant is zero, and the degree-31 coefficients are respectively
\(-2/(31!)^2\) and \(4^{31}/(31!)^2\).

The executable `exact_certificate_002.cjs` uses reduced BigInt rational
arithmetic to prove
\[
 L>0\quad\hbox{on }[9/16,49/64],\qquad
 P<0\quad\hbox{on }[1,25/4].                               \tag{6.5}
\]
Here is the complete certificate rule. For any polynomial
\(p(t)=\sum_{m=0}^n p_m t^m\), write
\[
 c_j=(u-l)^j\sum_{m=j}^n p_m {m\choose j}l^{m-j},\qquad
 b_i=\sum_{j=0}^i c_j\,\frac{{i\choose j}}{{n\choose j}}.
                                                               \tag{6.6}
\]
Then
\[
 p(l+(u-l)x)=\sum_{i=0}^n b_i{n\choose i}x^i(1-x)^{n-i}.
                                                               \tag{6.7}
\]
This follows by expanding the right side, or using
\(x^j=\sum_{i=j}^n {i\choose j}{n\choose j}^{-1}
{n\choose i}x^i(1-x)^{n-i}\).
The Bernstein basis is nonnegative and sums to one on [0,1].
Thus the signs of every b_i prove the signs on the whole interval.

The run found all 32 lower coefficients strictly positive on the single
interval [9/16,49/64], and all 32 upper coefficients strictly negative
on the single interval [1,25/4]; no subdivision was needed.
`certificate_002.json` records every rational coefficient, minimum,
maximum and interval, not just sample values. The source and raw run
log are supplied. This is an exact finite arithmetic component with
analytic tails (6.3), not floating-point evidence or a sampled sign.

Equations (6.1), (6.2), and (6.5) cover every positive a outside
(7/4,2), proving the middle implication of (1.1).

## 7. A paid monotonicity and lower bound for Y_0

We need only
\[
 Y_0'(x)>0\ (0<x\le2),\qquad Y_0(7/4)>7/16.                \tag{7.1}
\]
No Bessel-zero table or decimal special-function evaluation is used.

For t=x^2/4 and \(H_m=\sum_{j=1}^m1/j\), the convergent series is
\[
 Y_0(x)=\frac2\pi\{(\log(x/2)+\gamma)J_0(x)+S(t)\},
 \quad S(t)=\sum_{m=1}^\infty
                      \frac{(-1)^{m+1}H_m t^m}{(m!)^2}.    \tag{7.2}
\]
This is NIST-DLMF 10.8.2, with positive real x and the real logarithm;
paper_id=NIST-DLMF, arXiv_id=not applicable.
The series and normalization, not a later theorem under other domains,
are used here. See [DLMF 10.8.2](https://dlmf.nist.gov/10.8#E2)
and [DLMF 10.2.2](https://dlmf.nist.gov/10.2#E2).

For clarity the small constant bounds are paid as well.
Integral comparison gives
\[
 H_n-\log n-\frac1n<\gamma<H_n-\log n.
 \]
One proof sums
\(0<\log(1+1/j)-1/(j+1)<1/j-1/(j+1)\) from j=n to infinity.
At n=32 use
\[
 \log2=2\sum_{j=0}^{9}\frac{3^{-(2j+1)}}{2j+1}+R,\quad
 0<R<
 \frac{2\,3^{-21}}{21(1-1/9)}.
 \]
Exact rational comparison, also recorded in the certificate, gives
\[
 1/2<\gamma<3/5.                                          \tag{7.3}
\]
We use the elementary 3<pi<22/7. For example the lower bound follows
from an inscribed regular hexagon, and the upper follows from
\(\int_0^1 x^4(1-x)^4/(1+x^2)\,dx=22/7-\pi>0\),
obtained by polynomial division and \(\int_0^1(1+x^2)^{-1}dx=\pi/4\).

For 0<t<=1, the alternating series and its differentiated version give
\[
 \begin{aligned}
 J_0(x)&\ge1-t+t^2/4-t^3/36,\\
 0<xJ_1(x)&\le2t-t^2+t^3/6,\\
 x\frac{d}{dx}S(x^2/4)&\ge
          2t-\frac32t^2+\frac{11}{36}t^3-\frac{25}{864}t^4 .
 \end{aligned}                                             \tag{7.4}
\]
All tails have the stated sign: for the S-derivative the ratio of
successive positive term magnitudes is
\(tH_{m+1}/[m(m+1)H_m]<1\); the other series are even simpler.
Also \(J_1(x)\ge(x/2)(1-t/2)>0\).
Differentiating (7.2), using J_0'=-J_1 and
\(\log(x/2)+\gamma\le\gamma<3/5\), therefore gives
\[
 \begin{aligned}
 \frac{\pi x}{2}Y_0'(x)
 & =J_0(x)-x(\log(x/2)+\gamma)J_1(x)
                  +x\frac{d}{dx}S(x^2/4)\\
 &\ge1-\frac15t-\frac{13}{20}t^2+\frac8{45}t^3
                                      -\frac{25}{864}t^4\\
 &\ge1-\frac15-\frac{13}{20}-\frac{25}{864}
   =\frac{523}{4320}>0 .
 \end{aligned}                                             \tag{7.5}
\]

At x=7/4, t=49/64,
\(\log(7/8)>-1/7\) by integrating 1/u on [7/8,1].
Together with (7.3), this makes \(\log(7/8)+\gamma>1/3\).
Put
\[
 j_{\rm lo}=1-t+t^2/4-t^3/36>0,\qquad
 s_{\rm lo}=t-\frac38t^2+\frac{11}{216}t^3
                                      -\frac{25}{6912}t^4.
\]
The alternating S-tail is again positive. Since pi<22/7,
\[
 Y_0(7/4)>
   \frac7{11}\left(\frac{j_{\rm lo}}3+s_{\rm lo}\right)
 =\frac7{16}+
        \frac{2222049809}{1275605286912}>\frac7{16}.         \tag{7.6}
\]
These rational operations are separately present in the executable.
This proves (7.1).

## 8. The zero-free ray and the completed scoped proof

Fix any a with Delta(a)=0. Section 6 gives 7/4<a<2.
For y>a, let r=y-a>0. Since the incident field equals one on x=0,
\[
 V_a(0,y)=0
 \quad\Longleftrightarrow\quad
 H(r)+H(r+2a)=2H(a).                                      \tag{8.1}
\]

If r>=a, the strict decreasing modulus in (4.4) gives
\[
 |H(r)+H(r+2a)|
 \le |H(r)|+|H(r+2a)|<2|H(a)|,
 \]
so (8.1) is impossible.

If 0<r<a, equations (7.1) and a<2 give \(Y_0(r)<Y_0(a)\).
Also (4.4), pi>3 and a>7/4 give
\[
 Y_0(r+2a)\le |H(r+2a)|
 <\sqrt{\frac2{\pi(r+2a)}}
 <\frac1{\sqrt{\pi a}}
 <\frac2{\sqrt{21}}<\frac7{16}<Y_0(a).                    \tag{8.2}
\]
The penultimate comparison is exact:
4/21<49/256 because 1024<1029.
Thus
\[
 \operatorname{Im}\{H(r)+H(r+2a)-2H(a)\}<0,                \tag{8.3}
\]
again excluding (8.1). The two cases cover every r>0.

Now assume the material D of §3 existed. The point (0,a) is strictly
inside it. Its upward ray starts in D and eventually leaves the bounded
set. If \(\tau=\inf\{t>0:(0,a+t)\notin D\}\), openness at the starting
point gives tau>0, boundedness gives tau<infinity, and continuity gives
(0,a+tau) in the boundary. Equation (8.1) is false there, contradicting
the complete zero trace. This proves P002-S for all a>0.

Only this elementary exit property of the bounded open material is
needed. The proof does not silently impose star-shapedness, choose a
circular smoothing, fill a hidden fluid region, or divide by q.
It actually excludes enclosing boundaries more general than the original
smooth Jordan boundaries, but no enlargement is needed for its stated use.

For (3.2) the ray is \(z_++te\), t>0. Translation multiplies the full
far field by \(e^{ik(d-\theta)\cdot z}\). Its modulus and its forward
value F(d) are unchanged, so the optical condition and the translated
ray argument are covariant. The common far field is allowed to vary
under simultaneous translations. There is no fixed-F generation argument.

## 9. Exact failure of the tempting unrestricted-source upgrade

For any finite source field
\[
 U=p+\sum_{j=1}^m\alpha_j\Phi_k(\,\cdot\,,z_j)
 \]
the far field is
\(F(\theta)=\sum_j\alpha_j e^{-ik\theta\cdot z_j}\).
If a complete physical zero wall encloses all poles, the necessary
original optical equation is exactly
\[
 \operatorname{Im}\sum_j\alpha_j e^{-ikd\cdot z_j}
   =\frac14\sum_{j,l}\alpha_j\overline{\alpha_l}
                         J_0(k|z_j-z_l|).                 \tag{9.1}
\]
This follows by the same full angular integration; it is not a new
independent condition beyond the optical theorem.

The restriction on a in §6 depends essentially on C's midpoint
normalization \(\alpha_+=\alpha_-=2i/H(a)\).
It cannot be inferred just from having two symmetric equal sources.
Indeed for every a>0 set
\[
 \alpha_+=\alpha_-=\frac{4i}{1+J_0(2a)}.                   \tag{9.2}
\]
The denominator is positive: the angular average of cos(2a sin theta)
is strictly greater than -1. With \(\alpha_\pm=ic\),
equation (9.1) becomes
\[
 2c=\frac{c^2}{2}\{1+J_0(2a)\},
\]
which is satisfied exactly by (9.2) for every positive a, including
a outside (7/4,2). Thus a universal version of the parameter confinement
is false for the unrestricted source class.

This is a mathematical counterconfiguration to that proposed upgrade,
not a physical obstacle or counterpair: no complete wall is supplied
for (9.2). It retains the original unit plane and an exact outgoing
field, but it does not pay the endpoint realization. Neither it nor
the original family permits arbitrary replacement of actual q.

**First unsupported implication toward the original terminal target:**
there is no argument that an arbitrary hypothetical original same-data
pair has the representation (3.2) with C's fixed source normalization.
The scoped exclusion supplies no such representation theorem. Inferring
general N2, X2 or U from P002-S would fail precisely there.

## 10. Relation to old failures, evidence and reproducibility

R009/R012 source compensation is not contradicted: no term in a p h
body source is dropped, no opposite field is inserted in hidden fluid,
and no same-source boundary identity is subtracted to manufacture a sign.
P001's two-wall tensor conservation and R006's surviving circulation
remain intact. R013 finite fibers are not used or re-proved. Its complete
zero-wall realization criterion is respected: the required first wall
for this particular representation is now excluded.

The new ingredient relative to the read drafts is the *complete spatial*
ray test after the exact optical compatibility survives. It does not add
two local Taylor coefficients, rename a kernel, or ask for all phase
periods to vanish. There is no assertion of a universal source sign.

Reproduction:

1. Reconstruct (5.1)–(5.4) from the original normalization, and check the
   root confinement using (4.4), (6.1)–(6.7).
2. Run `node results/R014_P/exact_certificate_002.cjs` from this isolated
   cwd. It writes only `certificate_002.json` beside the script.
   Recompute all rational Bernstein coefficients and the gamma/Y bounds.
3. Check the analytic series tails in (6.3), (7.4), rather than treating
   the polynomial certificate as a bound for Bessel functions by itself.
4. Verify the two exhaustive ray cases (8.1)–(8.3), and the exit argument.
5. Check the original k,d,z restoration and the exact counterconfiguration
   (9.2), which protects the scope boundary.

The first attempt to execute the analogous Python script returned exit
code 1 with no diagnostic. Command discovery exposed only WindowsApps
python aliases. No Python success is claimed; that script is preserved
as an unexecuted parallel specification. The Node implementation ran
successfully with BigInt rationals and no external packages. A separate
certificate checker and its log accompany the final freeze.
No floating-point special-function experiment supports this theorem.

The supplied dependency proofs, source reading scopes, exact arithmetic,
and author checks support a complete scoped candidate. They do not
constitute a fresh nonauthor review, native verifier result, or Lean
certificate. No whole-problem verifier was called.

**Next executable step:** a fresh nonauthor should reconstruct P002-S
from (3.1), rerun the exact certificate and its checker, and challenge
the ray coverage and the full optical normalization. This stage makes
that review concrete; the coordinator controls any later dispatch.

Missing costs for a terminal conclusion are the unrestricted actual
source/geometry mechanism and the complete original comparison classes.
No legal pair, separated near-root, nonlinear real inverse, all-tail
correction, or new C-infinity endpoint is constructed. N2/X2/X0/M remain
open in their original general forms.
