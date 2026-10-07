# Two north zeros: exact continuous-source cancellation and physical sign constraints

AUTHOR_RESEARCH. This is an actual necessary source condition for A001/A002's selected sufficient construction, not a free-q or free-eigenfunction model, not general radial-class rigidity, and not independently accepted. No regular-pole assumption is used. Novelty comparison remains targeted/UNKNOWN.

## Full hypotheses

Use A's normalized k=1,d=e3 and the SAME coefficient-one p=exp(iz). Let L>0, h in L2(-L,L;C),

    U(rho,z)=exp(iz)+int_-L^L h(t) exp(i sqrt(rho^2+(z-t)^2))
                                      /sqrt(rho^2+(z-t)^2) dt.

The whole segment is strictly inside A, both real smooth positive radial walls are outside r0>L, A compactly contained in B, and U vanishes on ALL of both walls. Consequently this is the actual own-exterior plane response for both materials, with full outgoing remainder. This whole-wall hypothesis is needed for the optical theorem below. The moment algebra itself requires only the two north-axis zeros, which every such pair has at c1=a(e3), c2=b(e3), L<c1<c2.

Set mu(t)=exp(-it)h(t), beta(t)=Im mu(t), W(t)=1/[(c1-t)(c2-t)]>0, and H(s)=int h(t)exp(-ist)dt. Full convergence/radiation follows from A002; no finite angular/source truncation is made.

## 1. Two-pole algebra, including critical poles

On z>L, U(0,z)=exp(iz)[1+int mu(t)/(z-t)dt]. Thus both poles impose

    int mu/(c1-t)=-1,       int mu/(c2-t)=-1.

Taking their difference gives int mu W=0. Since 1/(c1-t)=(c2-t)W, either equation then gives

    int mu W=0,              int t mu W=1.                     (B6)

These are COMPLETE density moments, not imposed finite-mode field equations. Neither f'(ci) nor curvature is divided by; critical caps remain covered.

In particular, with H1=||h||L1,

    1=|int t mu W| <= L H1/[(c1-L)(c2-L)],
    H1 >= (c1-L)(c2-L)/L.                                    (B7)

The construction margin c_i>L is essential. This becomes a quadratic source-size cost when both north poles lie far outside a short segment. It does not prohibit arbitrarily large densities and is not a floating near-root or a source-norm upper bound. It directly affects A002's tail majorant, whose constant is H1.

## 2. Exact physical optical equality

For this full line source the complete farfield in the convention w=exp(ir)f(theta)/r+O(r^-2) is f(theta)=H(theta_3). If a complete zero wall encloses the source, integrate Im(conj(U)partial_r U) on a large enclosing sphere. The wall contributes zero. The plane alone has zero integrated flux. The scattered flux tends to int_S2|f|^2. The cross flux tends to -4pi Im f(e3). Therefore

    int beta(t)dt = Im H(1)
                  = (1/2) int_-1^1 |H(s)|^2 ds >0.           (B8)

The strict inequality follows because H vanishing on [-1,1] would vanish identically by analyticity, and uniqueness of the Fourier transform of the compactly supported L1 density would give h=0, contrary to either pole equation. The exact original unit incident coefficient supplies the RHS normalization.

For reproduction of the cross term, average f over azimuth and integrate exp(iR(1-s)) by parts at s=+1,-1. In the sum of the two cross terms the backward endpoint contributions are real and disappear after taking the imaginary part; the forward contribution is -4pi Im f(e3). The full analytic H makes the integration remainder valid. In project farfield convention f_project=4pi f, convert all appearances consistently.

## 3. A phase-changing measure with two vanishing moments

Take imaginary parts in (B6):

    int beta W=0,          int t beta W=0.

Since (c1-t)(c2-t)=t^2-(c1+c2)t+c1 c2, (B8) becomes

    int t^2 beta(t)W(t)dt
      = (1/2)int_-1^1 |H(s)|^2 ds >0.                         (B9)

Thus the REAL signed measure beta W dt has zero mass, zero first moment and strictly positive second moment. This has nonautomatic implications for A's density choices:

* beta cannot be one-signed or have only one sign transition. More precisely, there is no tau in [-L,L] and epsilon in {+1,-1} such that epsilon beta>=0 to the left of tau and epsilon beta<=0 to its right (a.e.), nor can beta have one fixed sign. If such a tau existed, a real polynomial of degree at most1 would have the same sign as beta on its support, making its integral against beta W strictly nonzero, contrary to the two vanishing moments.
* If beta has exactly two sign transitions at t1<t2 in the a.e. sense, its sign orientation MUST be +,-,+. Indeed (t-t1)(t-t2) is positive outside the middle interval and negative within. Its integral against beta W equals (B9). The opposite -,+,- orientation would make the integral strictly negative. No reality or sign restriction on the full complex h was assumed.
* The required positive forward flux is small relative to the absolute imaginary source when the two poles are distant:

      (1/2)int_-1^1 |H(s)|^2 ds
          <= L^2 int |beta| W
          <= L^2 ||beta||L1/[(c1-L)(c2-L)].                  (B10)

These are exact cancellations and inequalities, not evidence that no sign-changing L2 density exists. They hold at every scale in normalized coordinates and do not use equatorial reflection, regular cap jets, nonresonance, simple spectrum, or proximity to a prior seed.

## 4. Relation to the B001/B002 tensor

For A's genuinely nonzero compact density, H is nonzero on an open real interval. Hence the radiation quantities

    c=pi int_-1^1 (1-s^2)|H(s)|^2 ds,
    Mzz=2pi int_-1^1 (1-s)^2|H(s)|^2 ds

are strictly positive automatically. If complete walls close, their ACTUAL q inherits exactly these values by B001. Therefore the transverse-current inertia screen alone does NOT obstruct A's general continuous source ansatz: its farfield already pays that positivity. This is the physical-substitution tautology that B's independent test had to expose.

In contrast, (B8) is NOT automatic for an arbitrary h used as a construction unknown; a whole zero wall is required. Coupling this genuine physical equality to the two north zero equations yields the signed moment structure (B9). It rules out specific phase sectors and forces a density cost, rather than selecting freely assignable physical q.

## 5. Scope, first gap and reproduction

This is a selected-source diagnostic. General original-p fields need not have an L2 axial-source representation, and absence of such a density would not prove general nested SC/CB uniqueness. No actual density satisfying all four cap hierarchies and two complete real walls has been found. The first open arrow is whether one common general complex h can meet (B6)-(B10), ALL real north/south cap conditions and global closure of BOTH complete walls with controlled density and tail. The inequalities do not close that arrow.

Reproduce (B6)-(B10) by the displayed rational partial fractions, surface flux calculation, and the sign of quadratic polynomials. No executable approximation, finite harmonic replacement or imported paper theorem is involved. Boundary equality and radiation are actual physical hypotheses, not verdicts inherited from A or any prior stage.
