# R2 bounded reconstruction of the root two-phase torus diagnostic

Terminal verdict: CHECKPOINT.

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE; gpt-6-astra/ultra; effective backend UNVERIFIED. This is a dependent author-side hostile reconstruction, not a fresh verifier acceptance. No verifier or other model role was called. The exact auxiliary construction survives the checks below. The original single-plane problem remains UNRESOLVED.

## Frozen sources and actual computations

The complete root markdown and Python source were read. The full JSON was parsed, copied without byte changes, and every one of its 25 interval cells plus both root and corner brackets was independently checked.

Source SHA256:
- ROOT_TWO_PHASE_TORUS_DIAGNOSTIC.md: a15d81608df075a8d10f1464ac253e9290173ca8620d8e32f543b725d64cd732.
- ROOT_BESSEL_SIGN_CERTIFICATE.py: c019fed895081b92c4795dba9961ad093c7a36ca0b936372a9130fa121c67c9b.
- ROOT_BESSEL_SIGN_CERTIFICATE.json: be467162a2b82be60936cef5cd7d7f6affa3c4e1e90e2d93d1485ba0193957ac.

The copied root script ran inside this review directory and passed. Its mathematical JSON content agrees exactly with the source JSON, with only the observation timestamp removed for comparison. An independently written script uses 91 directly computed factorial-series terms instead of the root's 65-term recurrence. It checks all 25 intervals are contiguous from 3.84 to 7.01 and computes a negative exact rational upper bound on every cell. Both whole root-bracket derivative intervals and both perturbation intervals passed. Source fractions were not replaced by their decimal displays.

The relevant primary definitions were actually opened:
[DLMF 10.2.2](https://dlmf.nist.gov/10.2#E2),
[DLMF 10.9.2](https://dlmf.nist.gov/10.9#E2), and
[DLMF 10.6](https://dlmf.nist.gov/10.6).
They provide the integer Bessel power series, integral identity, and derivative recurrence. Their roles are elementary and can also be derived as follows. Expand exp(it cos alpha) as the product of the absolutely convergent series in exp(i alpha) and exp(-i alpha); integration extracts its integer Fourier coefficient i^n J_n(t). Differentiation of this finite-interval integral gives |J_n'|<=1 and |J_n''|<=1 for real t. Differentiating the Fourier integrand also yields 2J_1'=J_0-J_2. The entire series and finite integral justify all differentiations here.

## 1. The analytic field and the certified signs

Set a=2k/3 and b=sqrt(5)k/3. Write

    V(rho,phi,z)=exp(i phi) F(rho,z),
    F=-J_1(a rho) cos(bz)+epsilon J_1(k rho).

There is no axis singularity. The series gives

    exp(i phi) J_1(c rho)
      =(x+iy) (c/2) sum_(m>=0)
        [(-c^2(x^2+y^2)/4)^m/(m!(m+1)!)],

an entire Cartesian function. The cylindrical Bessel equation, together with a^2+b^2=k^2, gives (Delta+k^2)V=0 on all of R3, including the axis by analyticity. Its z-period is T=2pi/b.

The exact certificate proves unique simple zeros j_1 in (3.83,3.84) and j_2 in (7.01,7.02). The derivative is strictly negative on the first full bracket and strictly positive on the second. Its 25-cell certificate proves J_1<0 on [3.84,7.01]; bracket monotonicity then proves J_1<0 throughout (j_1,j_2). No claim that these are the first two positive global zeros is necessary.

Since k/a=3/2, the arguments k(j_1/a) and k(j_2/a) lie in (5.745,5.760) and (10.515,10.530). On these ENTIRE intervals, the certified upper bounds for J_1 are respectively below -0.3101 and -0.0764. In particular both endpoint perturbation values are strictly negative.

The alternating-tail proof is valid despite initial terms increasing: after the retained term N, the ratio of successive magnitudes is x^2/[4(m+1)(m+n+1)], which is below one and decreases thereafter. The root and independent scripts both check this threshold. Therefore bracketing by two consecutive partial sums at that point is rigorous.

## 2. Independent scalar reconstruction of the meridian

Put r_1=j_1/a, r_2=j_2/a, A(rho)=-J_1(a rho)>0, h(rho)=J_1(k rho), and

    q(rho)=h(rho)/J_1(a rho),
    F(rho,z)=A(rho)[cos(bz)-epsilon q(rho)].

At the first endpoint,

    c_1=h(r_1)/(a J_1'(j_1))>0,
    q(rho)=c_1/(rho-r_1)+analytic remainder.

At the second endpoint,

    c_2=-h(r_2)/(a J_1'(j_2))>0,
    q(rho)=c_2/(r_2-rho)+analytic remainder.

Both residue signs are correct. Differentiating the analytic remainders is legitimate, so q'<0 sufficiently near r_1 and q'>0 sufficiently near r_2; q>0 in both endpoint neighborhoods.

Choose delta>0 with those properties and disjoint endpoint neighborhoods. Let

    M=max(1, max_[r_1+delta,r_2-delta] |q|),
    epsilon_0=1/(4M).

Then for every fixed 0<epsilon<epsilon_0, epsilon q is less than 1/4 in absolute value on the middle interval and diverges positively at each exterior endpoint. Strict endpoint monotonicity gives exactly one left point l in (r_1,r_1+delta) and one right point r in (r_2-delta,r_2) satisfying epsilon q=1. On the WHOLE interval (l,r),

    -1/4 < epsilon q <1.

This makes the root's weaker lower bound -1/2 valid. Define

    Z(rho)=b^-1 arccos(epsilon q(rho)),
    Q_epsilon={(rho,z): l<rho<r, |z|<Z(rho)}.

The graph function is positive and analytic on (l,r), continuous with value zero at the endpoints, and less than 2pi/(3b). Its upper and lower graphs are disjoint except at their two endpoints and together form an injective closed Jordan curve. Their interior is exactly the displayed Q_epsilon: every vertical slice is one interval containing z=0, and the center line is present for all l<rho<r. There are no unaccounted internal zeros because

    |bz|<arccos(epsilon q)<pi
       => cos(bz)>epsilon q
       => F>0.

At every nonendpoint graph point,

    partial_z F=-A b sin(bz) !=0.

At (l,0) and (r,0),

    partial_rho F=-A epsilon q' !=0.

This last identity is the essential repair: the apparent arccos graph singularity does NOT make a corner. The analytic implicit-function theorem gives analytic rho-as-a-function-of-z charts at both endpoints. For example at the left endpoint,

    rho-l = [A(l)b^2/(2 partial_rho F(l,0))] z^2 + O(z^4),

with positive leading coefficient; the two graph branches are precisely the two sides of one regular cap lying to the right of l. The analogous right cap lies to the left of r. Thus the whole closed boundary is a regular analytic level curve at each fixed positive epsilon, a positive distance from the axis. No limiting corner is used as a physical wall.

## 3. Whole torus, true exterior, and two actual phases

Rotate Q_epsilon about the z axis. Since rho>=l>r_1>0, the rotation is an analytic product embedding of the meridian disk with the azimuthal circle. The resulting D is a bounded open solid torus with a complete, one-sided analytic boundary. On the whole boundary F=0 and grad F is nonzero.

Its exterior is connected. In the meridian half-plane rho>=0, the closed Jordan disk lies a positive distance from the axis, and its complement connects to the axis and infinity. A path there lifts at fixed azimuth; paths ending on the axis connect the azimuths. This gives a path to infinity from every exterior point. Translation preserves these facts.

Let D'=D+T e_z. Since both half-heights are less than 2pi/(3b), the two vertical enclosures have a gap greater than 2pi/(3b), so their closures are disjoint. Periodicity gives V(x+T e_z)=V(x). For the SAME entire incident field I=V, both actual total fields are V and both scattered fields are zero: this directly solves the equation, every boundary condition, and the outgoing condition for the scattered part. The usual connected-exterior Dirichlet uniqueness identifies the actual solution. The actual physical density is partial_nu V on each WHOLE torus; no layer density is guessed.

Inside D, F>0. Therefore

    Re V=F cos(phi),   Im V=F sin(phi)

are real-linearly independent, both satisfy Helmholtz, and both vanish on the whole torus boundary. Their L2 inner product is zero and their L2 norms are positive by integration in phi. Neither is a formal derivative of the incident direction. They are the two phases of one actual physical total field.

For the pair D,D', the interior of D is a genuine fluid domain for the obstacle D', and vice versa. Thus these eigenfunctions are restrictions of actual exterior fields to true fluid defects, not fields improperly taken inside their own solids. The complete eigenspace E_k(D) is finite by compact H0^1(D)-to-L2 embedding and contains these two independent phases. The proof does not compute its entire multiplicity and does not need to: it claims finite full spectral dimension, not that m equals two. The same applies to D'.

## 4. Exact latitude measure and the regularity claim it defeats

For t in {-b/k,0,b/k}, define the latitude map

    omega_t(alpha)=(sqrt(1-t^2) cos(alpha),
                    sqrt(1-t^2) sin(alpha),t).

The integer Fourier identity gives

    I_t(x):=integral_0^(2pi) exp(i alpha) exp(ik omega_t(alpha) dot x)dalpha
       =2pi i exp(i phi)J_1(k sqrt(1-t^2)rho) exp(iktz).

Consequently

    V=-(I_(b/k)+I_(-b/k))/(4pi i)+epsilon I_0/(2pi i).

All constants and signs agree with the root formula. This defines one fixed finite complex measure, with azimuthal parameter densities -exp(i alpha)/(4pi i) on the two nonzero latitudes and epsilon exp(i alpha)/(2pi i) on the equator. The circles are disjoint. The measure is nonzero on any suitable open arc of each circle, has finite variation, and is supported on a set of surface measure zero. It has no L2(S2,dS) density. It is a singular NONATOMIC latitude measure, not a point delta.

The example therefore defeats the automatic bridge

    complete finite true-defect spectrum
    + TWO independent actual real phases
    + whole smooth physical walls and full Cauchy matching
    + legitimate global continuation
      => an L2 incoming angular density.

This is stronger than R2's previous single-real-phase finite-atomic example. It does not establish an atomic TWO-phase example, nor prove anything about the specific point measure delta_d required by the original problem.

## 5. Immediate retained-background/single-active version

No new construction is needed to make the common background nonempty. Set

    C=D',     O_1=D union C,     O_2=C.

The same fixed V vanishes on all walls of both obstacles and has zero scattered field for both. The meridian complement of two vertically separated closed Jordan disks is connected, giving connected true exteriors for the union as well. Thus O_1,O_2 are both nonempty legal smooth obstacles with an actual retained common C. Their only active filled component is K=closure(D), since the complement of a solid torus is connected and no extra hidden fluid is filled.

For O_2=C, the true individual fluid defect is exactly D and contains the two actual phase eigenfunctions above; for O_1 the corresponding defect is empty. The actual C-only response is V itself. This retains all physical Cauchy data and the same singular latitude incidence without free compensation. It also removes any objection that the diagnostic relies on an empty background or two active filled components. It remains an auxiliary-incidence example.

## 6. Exact limitation and first original arrow

The root's entire-germ return test is correct: V vanishes on the full z axis. If a physical total field for the ORIGINAL coefficient-one plane and any bounded admissible obstacle agreed with V on an exterior open set, analytic continuation on that connected true exterior would give equality on the far axis. There V=0 whereas p+s has |p|=1 and s=O(1/|z|), impossible. This is the old entire-germ far-line obstruction applied here; it is not a new original uniqueness theorem.

No mathematical failure was found in the repaired scalar torus construction or its stated auxiliary scattering interpretation. The first unproved implication relevant to the original target remains: realizing or excluding the prescribed delta_d input under complete all-wall compatibility for arbitrary physical geometry. TWO phases by themselves no longer rescue the angular-regularity shortcut; the particular original plane channel must carry genuinely additional information.

The exact germ constructed here cannot be realized by adding bounded common background under the original plane. Altering its higher-order field, its angular input or its whole walls would require a separate physical existence argument; none follows from this diagnostic.

## Reproduction and review status

Run copied_certificate.py only in a fresh copy/location because it opens its sibling JSON exclusively. The already executed output is retained as copied_certificate.json and rerun_stdout.json. Run independent_certificate_check.py with the allowed installed Python to reproduce the independent 91-term check; its output is independent_certificate_check.json. Both use only the standard library. DLMF_WEB_RAW.json preserves the actual primary-page read.

The reviewed root markdown is identified by its exact hash above. This report is a bounded author-side reconstruction with exact computational checks, not an independent-service accepted result and not an original terminal solution.

