# Independent hostile review of the physical two-jet equivalence

Review completed on 2026-09-08 UTC. Exact recording/replay timestamps and
all input hashes are in `RECORD_AND_REPLAY.json`; the final byte binding
is in `FREEZE_MANIFEST.json` and `CHECKSUMS.sha256`.

**Finding:** no material mathematical defect found in the complete
physical two-jet equivalence, with its specified base spheres and
canonical first derivative. The separate
`COLLAR_AND_STRONG_TAYLOR_SUPPLEMENT.md` supplies explicit details of
the spherical Poisson extension and strong Taylor estimates already
used in Sections 2–4. It is suitable to accompany the whole proof.
This is an independent mathematical review, not a native-verifier
verdict, Lean formalization, or certification of the original Goal.

## 1. Inputs, independence, and the statement actually reviewed

The original complete physical proof was read in full:

    PHYSICAL_TWO_JET_EQUIVALENCE.md
    a2d8bc8548107a40d7acb262ce265726aede51a8af89a207b5d71ab83fc439f4

The separate frozen proof was then read in full and compared:

    PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN.md
    f969875eef8d5cf245fc0098dffe93f307ec8688d60e47b22ae03c6edcb50a69

The canonical statement at review time has SHA-256
`b347891dc074bef86b5a6176f0eb63058f946cfc406c1b89f97beb63b6707293`.
The complete paired-block proof, its entire local certificate source,
and all saved certificate rows were reviewed. The complete first-order
construction and the exact full M36 submitted proof are bound in the
snapshot manifest. No prior correct/PASS label substitutes for their
mathematical content.

The reviewer did not author the physical PDE/shape proof under review.
The reviewer previously authored the first-order construction, which is
therefore an explicitly disclosed dependency rather than a newly
independent re-verification of that construction in this report.

The normalized original-to-frozen diff contains only the clarified
independent existence quantifier in (iii). Original LF versus frozen
CRLF explains the whole-file raw newline difference; no other
mathematical change was found. Both versions are preserved by snapshots.

All three clauses are read at the stated base radii R=a,b. To remove any
possible isolated reading of (iii), the author will explicitly state at
the submission boundary that its paths have radial expansions

    R+epsilon f_R+epsilon^2 g_R+o(epsilon^2), R=a,b,

in every fixed spatial C^m norm. This is the expansion used throughout
the proof. It does not change its first derivative, incidence or scope.
The audit does not require alteration of either preserved proof.

## 2. Exact exterior DtN and the Fredholm inverse

For h_l=j_l+i y_l the real Wronskian is
j_l y_l'-j_l' y_l=1/S^2. Dividing by |h_l|^2 gives the positive sign of
Im(h_l'/h_l). The positive Hankel-square polynomial gives the real
logarithmic-derivative bounds in (4), including the l=0 case and
0<Im lambda_l<=1. All h_l(S) are nonzero. The multiplier bound O(l+1)
is exactly the one needed for H^(1/2)->H^(-1/2).

The positive imaginary quadratic form is used only for injectivity.
There is no claim of an l-independent positive lower bound on its
eigenvalues. Such a claim would be false at large l; the proof does not
need it. Since the imaginary sum has nonnegative summands and converges
by the Sobolev bounds, a zero sum forces each trace coefficient to vanish.

Adding twice the mass term changes grad-grad minus mass to grad-grad
plus mass. Together with -Re T>=0, this gives real coercivity in H^1 on
X, so the complex Lax–Milgram argument is valid. The subtracted mass
operator X->X* is compact by Rellich compactness. Its index is therefore
zero. The zero trace and the variational equation give zero weak normal
data at S. Radial harmonic ODE uniqueness in an inner collar and unique
continuation give zero throughout the annulus. This avoids any mistaken
use of interior Dirichlet nonresonance. The exact outgoing boundary
condition is what ensures injectivity.

The incident right side has the correct sign: the total-field normal
condition is partial_r u=T(u-v)+partial_r v. The exterior extension of
u-v uses its actual trace, not arbitrary Cauchy data. In the supplement,
the extension is proved bounded H^(1/2)->H^1 in a fixed exterior collar
by full harmonic sums. Equal weak normal traces then make the gluing
distributionally Helmholtz across S. This is enough to justify the
claimed smoothness there; no unproved nonlocal boundary regularity
theorem is being substituted for it.

## 3. Actual moving domains and all Taylor terms

The real radial graph map keeps theta fixed. Positive radial derivative
and positive radius give a global diffeomorphism on each ray; the
angular dependence does not obstruct its injectivity. Its image is the
annulus bounded by the actual graph and the same outer sphere. The
pullback tensor J DF^(-1)DF^(-T) and the mass factor J are correct, real,
and uniformly elliptic/positive for small real epsilon.

The fixed space X has homogeneous inner trace for every epsilon. The
form and its inverse are smooth in operator norm by the displayed
Neumann inverse, with a uniformly bounded inverse on a small interval.
Consequently Taylor expansion in H^1 is justified for the actual
solutions, before making any formal boundary comparison. For polynomial
paths, three parameter derivatives give an O(epsilon^3) remainder after
degrees zero through two. For C^2 paths, the corresponding conclusion is
o(epsilon^2), which is exactly what necessity uses.

The recursive differentiated equations are elliptic equations with
smooth volume data, homogeneous inner Dirichlet trace, and exact fixed
outer conditions. Their volume perturbation terms vanish near S. The
supplement gives the induction: Dirichlet regularity at R, rough-trace
Poisson gluing and interior regularity at S. The resulting coefficient
functions are smooth on the closed annulus.

The remainder's strong equation has smooth residual O(epsilon^3) in
every fixed Sobolev norm, or o(epsilon^2) in the C^2 case. Applying local
boundary/interior estimates with uniformly elliptic smooth coefficients
and the already proved H^1 remainder gives the same order in every
fixed C^m norm. Constants may depend on m. The argument does not need
uniform control as m tends to infinity. Nor does it assume analytic
boundary deformations or inward analytic continuation of a smooth
outgoing formal field.

The degree-two chain rule is correct with the coefficient convention:

    U_2+f U_1,r+g U_0,r+(f^2/2)U_0,rr=0 on r=R.

There is no missing factor of two. No derivative of f along the sphere
belongs in this direct radial graph identity. On every compact subset
of the open base exterior, these are actual Eulerian derivatives and
solve Helmholtz. The material identities provide their smooth boundary
limits. The fixed outer sphere shows that U_2 is purely outgoing because
the incident path is linear. The proof never treats the imaginary part
of an outgoing field as an outgoing field.

## 4. Far-field topology and both substantive implications

The outgoing Green formula (9) has the correct orientation and signs
for the normal pointing out of the ball. Its two Cauchy data are linked
by T. All observation-direction derivatives of the kernels are smooth;
duality with H^(1/2) and H^(-1/2) gives a bounded linear map into every
fixed C^m(S^2). Hence the H^1 material remainder already yields the
claimed smooth far-field remainder. Strong boundary regularity is a
separate step, correctly used for the Taylor boundary equation.

For sufficiency, the complete formal theorem produces a common outgoing
Z and real smooth h_R, including full polar regularity. Since

    U_1=W_p-U_0,
    U_0,r=kappa_R Psi,
    U_0,rr=-2 kappa_R Psi/R,

the actual boundary equation reduces to

    Z+f_R W_p,r+kappa_R Psi(g_R-f_R-f_R^2/R)=0.

Thus g_R=h_R+f_R+f_R^2/R is precisely the required interpolation
change. It is real and smooth. Exterior Dirichlet uniqueness identifies
the actual first coefficient with W_p-U_0, then the actual second with
Z. Zero-order scattered fields vanish. Their first scattered
coefficients are the same V and their second are the same Z, so the
actual difference is O(epsilon^3). Positive radial graphs remain
strictly ordered because the fixed gap b-a is positive. Their exteriors
are connected, and the entire Dirichlet boundary is used.

For necessity, C^2 paths give actual smooth outgoing second coefficients
Z_a,Z_b. The o(epsilon^2) far-field difference forces equality of their
second far fields; first coefficients are already fixed by the given
velocities and incident direction. Full outgoing uniqueness gives
Z_a=Z_b outside b. The common smooth field Z_a consequently satisfies
both Taylor boundary equations, including the trace at b. The same
real h change supplies a formal solution to which the central necessity
applies. No claim about moduli-only data or a finite set of observation
directions is used.

## 5. Complete formal range dependency and its finite calculation

The paired load sectors are bar(Psi)A_R+Psi M_R+Psi^3 B_R, with entire
angular coefficients for the actual canonical Q_R. The m=-1/3 identity
and its tail substitution were checked, including the rows j=1,2
recovered by residual decay. The new finite blocks have indices
3,5,...,129 and 4,6,...,130 and
d_j=(j-1)(j-2)/(4(2j+1)); these are not the earlier first-order matrices.
All denominators in the finite range are enclosed away from zero by
the new certificate. The written tail estimates cover every remaining
index and both finite-to-tail entries. Combining them with the finite
inverse bound gives the stated bounded inverse on l-infinity. Entire
loads lead to supergeometric decay by the tail recurrence, allowing
full outgoing reconstruction and termwise smooth differentiation.

The polar quotient is checked globally, not merely by a phase equation
away from the poles. The paired boundary expression is

    bar(Psi)|Psi|^2 V# + Psi^3 V = 2 Psi Re(Psi^2 V),

so division by kappa_R Psi produces a real smooth function at both
poles as well. For the central sector, the P_l' series with rapidly
decreasing coefficients has all required real derivatives, since the
Legendre derivative bounds are polynomial in l at every fixed order.

For l>=2, Im tau_l cannot vanish: a putative annular Dirichlet radial
mode would contradict the positive ground-state comparison with the
l=1 mode between its successive zeros. The exceptional l=1 scalar
compatibility is supplied by the exact annular flux identity for W_p;
it is not an additional unsolved hypothesis. The central real
coefficient is therefore exactly C_l. Necessity and sufficiency concern
rapid decrease of the whole infinite sequence.

The original local certificate program was read in full and replayed
with its documented fresh `--output` path, entirely inside this audit
directory. Actual replay: 2026-09-08 20:12:04 UTC, 768-bit Arb/Acb,
exit code 0. The entire parsed JSON equals the original exactly. All
128 saved inverse-row enclosures were additionally parsed as exact
decimal rationals and checked below 1000 (each block's maximum is below
5). Both root boxes lie in their initial rational brackets and have
exactly the stated 320-bisection width. The finite program's formulas,
indices, normalizations and all-tail constants agree with the proof.
This replay is a local arithmetic check, not a native-verifier request.

## 6. Primary-source limits and original-goal limits

Kirsch's Theorem 2.1 and proof provide the first-derivative fixed-domain
method with an exact outer DtN condition. The actual source-access and
full relevant-page reading record from the first-order work is bound in
the snapshots. It is not a second-order theorem invoked without proof.
[Kirsch, 1993](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).

Theorems 3–4 of Escapil-Inchauspé and Jerez-Hanckes were checked in the
primary PDF for their distinction between material maps and Eulerian
maps with extension conventions. These are first-differentiability
statements; they are not asserted to imply the new strong second-order
remainder. [Primary preprint](https://arxiv.org/pdf/2011.10344).

Bao, Ma, Lai and Li's primary Section 3.1, Theorem 3.3, its fixed outer
transparent boundary setup and the displayed first/second-order proof
steps were inspected. It grounds recursive boundary calculus as a
method. The present review does not claim an independent full audit of
that paper, nor use it to supply an unproved existence or remainder
step here. [Primary version 2](https://arxiv.org/html/2501.03719v2).

The theorem under review is only a physical realization/necessity
equivalence for a prescribed two-jet at an auxiliary Herglotz base.
It does not establish rapid decrease of the actual C_l, exact equality
of data for any nonzero epsilon, an extension to epsilon=1, or an
obstacle pair for a coefficient-one plane incident field. The actual
large finite coefficients from a different packet neither refute
rapid decrease nor enter this proof as premises. Original unrestricted
fixed-plane obstacle uniqueness remains unresolved.

All new files from this review are confined to the authorized audit
directory. Author files and previous frozen versions were not changed.
No native verification, Git/GitHub, Goal, B, installation, account or
publication operation was performed.
