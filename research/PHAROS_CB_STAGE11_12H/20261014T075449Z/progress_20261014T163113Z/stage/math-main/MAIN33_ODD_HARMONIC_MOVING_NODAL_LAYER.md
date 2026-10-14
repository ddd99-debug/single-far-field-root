# MAIN33 — the third odd phase harmonic and its moving actual nodal layer

PHAROS. Personal AUTHOR_UNVERIFIED derivation, same activation, 2026-10-14. This is an additional actual-source mechanism check, not part of the frozen A08 review and not a new assignment. I searched facts/global memory before deriving it. The general nested odd-harmonic law ALREADY appears in the unaccepted whole source5a85466b88feac45; I read its proof sections1 and3 and final physical-gap section12. It is overlap, not a new discovery or accepted premise. A08's full source formula and actual even-pair jets are author work, with accepted19b/e134/2c982 entrances; only their exact physical hypotheses are used conditionally below. No physical field is constructed.

## 1. Why the third harmonic is a distinct test but not automatically a new restriction

For z=R+iI define F3(z)=z³/|z|², F3(0)=0. This is globally Lipschitz and odd under z->-z. Direct algebra gives

    Re F3=R-4R I²/(R²+I²),
    Im F3=3I-4I³/(R²+I²).                              (33.1)

Unlike F2(z)=z²/|z|, its first imaginary approximation through a nonzero real field is 3I with no sign(R). Consequently it removes the leading even-harmonic sign jump; one must compute the narrower layer where the actual real phase vanishes before concluding that a nodal load has disappeared.

The real positive-part family used in A08 has angular kernel (cos theta)_+. Its Fourier coefficients at all odd integers except ±1 are zero: (cos theta)_+=(|cos theta|+cos theta)/2, with the first summand pi-periodic. Thus F3 is not obtained merely by taking another Fourier coefficient of that same family. The broader nested degree-one angular law already supplies this odd test, with every source retained. This distinction is algebraic, not a novelty or completeness claim.

On any open actual fluid where W!=0 and LW=0, write W=rho exp(i theta) and a=|Im(bar W grad W)|²/rho³. The phase/current equations give

    L[rho exp(ij theta)]=(1-j²)exp(ij theta)a,
    L F3(W)=-8 exp(3i theta)a.                         (33.2)

At a smooth interior common-zero sheet W=t A with A!=0, oddness makes F3(W)=t F3(A); the two first normal derivatives agree. There is no sheet delta there. This regular-sheet statement alone is NOT a complete global singular-source proof. At a zero wall trace with actual slopes a_+,a_- in the SAME normal coordinate, the candidate jump is F3(a_+)-F3(a_-). On nonzero traces it is

    D F3(W)[S]=omega³[Re(bar omega S)+3i Im(bar omega S)]. (33.3)

Critical/contact remainder control and all hidden-interface terms are required before using (33.2)--(33.3) globally; this note does not promote a local chain rule into that whole theorem. In particular complete Gamma1/Gamma2 sources cannot be replaced by a chosen phase density.

## 2. Exact physical jet entrance and the moving real zeros

Assume the SAME accepted exposed orthogonal, nowhere-zero-twist D0/Pzero loop entrance as A08/19b, and its actual two real phase origins n<m, both positive even. After its single constant phase rotation, alpha>0,beta!=0 and h_n,h_m are the complete actual positive transport factors. In a fixed compact s interval, with actual Fermi polar coordinates (r,theta), the occupied material-difference sectors tend to

    Qocc=(pi/2,pi) union (3pi/2,2pi).

The actual relative field is the first field in the first sector and minus the second in the second sector. Let sigma(theta)=+1 or -1 respectively. Its complete finite jets give

    R=Re W=sigma alpha h_n r^n sin(n theta)+O(r^(n+1)),
    I=Im W=sigma beta h_m r^m sin(m theta)+O(r^(m+1)).   (33.4)

These bounds hold with enough angular derivatives by the original smooth own-fluid jets. All forced higher sections, metric gauge and curved-wall effects remain in the remainders. There is no claim that actual nodal rays stay straight.

For an interior ray theta_l=l pi/n strictly inside Qocc, the leading real angular zero is simple. Applying the ordinary implicit-function theorem to R/r^n gives an ACTUAL root theta_l(r,s)=theta_l+O(r), uniformly in s. In its neighborhood

    R=r^n A_l(r,s,theta)[theta-theta_l(r,s)],
    A_l(r,s,theta_l(r,s))->sigma alpha h_n n(-1)^l.

The actual imaginary value at that root obeys

    I(r,s,theta_l(r,s))/r^m -> B_l(s)
                        =sigma beta h_m sin(m theta_l). (33.5)

The shift O(r) may be much larger than the layer width r^(m-n); it MUST be incorporated before scaling the layer. Expanding around the unshifted leading ray would generally be invalid. This is the purpose of the actual implicit root, not a new geometry assumption.

## 3. Full first nonlinear imaginary layer

Put D3(W)=Im F3(W)-3I=-4I³/(R²+I²). The pointwise bound |D3|<=4|I| holds even on R=0. For a smooth angular test f supported in a compact subarc of an occupied sector, the proposed exact limit is

    r^(-(2m-n)) integral f(theta)D3(W(r,s,theta))dtheta
      -> -4pi sum_l f(theta_l)
             B_l(s)|B_l(s)|/[alpha h_n(s)n].           (33.6)

The sum is over its interior simple real nodal rays. Equivalently the angular field, after this normalization, concentrates into point masses at those rays. This is a limit of a FUNCTION, not a claim that the unscaled field contains measures or that the unscaled source contains delta-primes.

Proof on a ray with B_l!=0: set delta_r=r^(m-n) and theta=theta_l(r,s)+delta_r t. Divide numerator/denominator in (33.1) by r^(2n); the normalized integrand times dtheta tends to

    -4 B_l³/[A_l(0,s,theta_l)² t²+B_l²] dt.

Its integral over the real t-line is -4pi B_l|B_l|/|A_l| by t=|B_l|u/|A_l|. Since |A_l|=alpha h_n n, this gives the coefficient. Actual smooth angular jets bound |I|<=Cr^m and |R|>=c r^n |theta-theta_l(r,s)| in a fixed neighborhood. Splitting the inner interval |theta-root|<=C delta_r and its complement gives an integrable C/(1+t²) majorant after enlarging the core constant. Hence the tails are uniformly small; moving f and the actual roots to their limits is legitimate. On the complement of all ray neighborhoods the normalized integral is O(r^(m-n)) and tends to zero.

If B_l=0, first restrict to a small fixed angular neighborhood of theta_l. The normalized imaginary amplitude there is bounded by C(|theta-theta_l|+r). The same two-region estimate bounds the total normalized mass by a constant times the square of its sup norm. First let r->0, then shrink that neighborhood. The contribution tends to zero, as (33.6) states; no division by B_l is made. Compactness gives uniform local bounds in s, so integration against a smooth compact s test follows as well.

One can extend the angular test to the axes without creating an additional mass at this order. On either true wall both phases have zero trace, so the actual wall normal coordinate t factors from R and I. The leading conormal ratio is O(r^(m-n)) with nonzero leading real coefficient, uniformly up to each signed collar. Thus D3=O(r^(3m-2n)) times the bounded angular distance from that true wall. Its integral, divided by r^(2m-n), tends to zero. The curved walls move O(r), and this factored bound controls their shrinking difference sectors. All internal rays have been covered; no unexamined leading wall mass remains at order2m-n in the angular FIELD limit.

## 4. The leading constant-plane pairing cancels; the next load is unpaid

For even n,m, the internal rays pair as theta_l and theta_l+pi, one in each occupied sector. Their sine values in (33.4) agree, while sigma reverses. Hence B_l changes sign and B_l|B_l| changes sign. The coefficients in (33.6) cancel in antipodal pairs. In particular the angular mean of this first concentrated nonlinear field is zero. The leading value of the actual fixed test bar p(gamma(s)) is independent of theta and has the same cancellation. This is a concrete parity computation, not a claim that the entire physical source integral vanishes term by term.

The next term of the actual plane test contains -ik r d.N(theta), which reverses under the antipodal map, and can pair with the opposite layer signs. But it is of one higher radial order and competes with the next actual jets, motion of the roots, frame/metric corrections and global cutoff/source terms. Their complete coefficient has not been computed here. No sign or lower bound is inferred from retaining only the incident-plane correction.

There is a second loss: near a true wall the nonlinear imaginary conormal correction is cubic in its small phase ratio,

    Im F3(q)-3 Im q=-4(Im q)³/|q|²,

of normal order3m-2n-1 for the original conormals. By contrast the interior FIELD layer above appears at radial order2m-n and its source after transverse differentiation is two orders lower. These are different mechanisms. Deleting the interior phase concentration because odd F3 has no regular nodal-sheet delta would miss the dominant term. Moving the full operator onto a test is required to compare sources and all derivatives of the layer.

## 5. What this changes

The odd harmonic is a reasonable alternative to the second-harmonic sign jump, but the first nonlinear actual layer is concentrated on MOVING real zeros and has signed antipodal cancellation. The nested odd-harmonic composition itself is old unaccepted source work and is not being rediscovered. The new calculation here tests its precise nonnested two-origin consumer, retaining actual shifted rays and both occupied sectors. It presently yields no contradiction to R_nm+p_nm=0 or either accepted third-period alternative.

A possible next calculation is the FULL next coefficient of the rescaled pairing, with original plane, every forced jet, moving-node geometry and complete source, not just one favorable term. That calculation is not assigned by this note and must be weighed against finishing the current mature objects and remaining clock. General N/X/CB/SC remain OPEN. No source realization, extra incident direction, physical construction, unverified predecessor or native submission was introduced.
