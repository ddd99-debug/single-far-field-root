# C086 initial independent spectral/geometry diagnostic

RH_MODE=RETHLAS_ONLY. Role: nonauthor SPECTRAL_GEOMETRY reviewer.
Exposure: history-aware separate reviewer context; original input and current full attachment read before this calculation. C085 exact statement/proof and real verification return are historical author/dependency material, not inherited verdicts. Requested model: gpt-6-astra / ultra; effective backend identity remains UNVERIFIED.
Terminal verdict: CHECKPOINT.

This is a bounded diagnostic, not C086's principal research output and not an admissible same-data counterpair. The lead has explicitly reported related earlier sphere and auxiliary-wall diagnostics. No novelty claim is made. Since the calculation is reviewer-authored, it needs another independent reviewer before promotion into a selected carrying theorem.

## Exact diagnostic statement and hypotheses

Keep the ORIGINAL fixed k>0 and d in S^2. Put
F(t)=sin(t)-t cos(t), j_1(t)=F(t)/t^2.
Let x in (pi,3pi/2) and y in (2pi,5pi/2) be the first and second positive zeros of F. Define
a=x/k, b=y/k, D_1=B_a(0), D_2=B_b(0), C=empty,
and Omega={a<|X|<b}. These are actual smooth obstacles with connected exteriors, but no same-data assumption is made.

The COMPLETE complex Dirichlet k^2-eigenspace on Omega is exactly
span_C{j_1(kr) theta_1,j_1(kr) theta_2,j_1(kr) theta_3}.
Its complex dimension is 3, equal to the real dimension of its real eigenspace; it is not 6. It contains a complex function with independent real and imaginary parts and zero on both complete boundary spheres.

Nevertheless, the actual total field U_1 for incidence exp(ik X dot d) outside D_1 has normal derivative on r=a with nonzero spherical average, whereas every vector in this complete eigenspace has normal derivative with zero spherical average. Thus its actual Cauchy data cannot be supplied by the shell eigenspace. Moreover U_1 does not vanish on the whole sphere r=b, so D_1,D_2 do not have equal far fields.

## Dependencies and primary-source context

The computation uses the complete spherical-harmonic decomposition of L^2(S^2): for every integer ell>=0, degree-ell harmonics have dimension 2ell+1 and eigenvalue ell(ell+1) for -Delta_S^2; these spaces form a complete orthogonal direct sum. Expanding an arbitrary weak shell eigenfunction in that complete sum, not a finite truncation, gives every radial channel below. This elementary sphere foundation is also part of the supplied C085 carrying proof.

NIST DLMF, paper_id=DLMF, arXiv_id=not applicable, equations 10.47.1 and 10.49.3 give the exact elementary spherical Bessel equation
t^2 w''+2t w'+[t^2-ell(ell+1)]w=0
and the definitions j_0(t)=sin(t)/t, j_1(t)=sin(t)/t^2-cos(t)/t. Sources:
https://dlmf.nist.gov/10.47
https://dlmf.nist.gov/10.49
Only these explicitly stated identities are used, and their needed instances are checked by direct differentiation below and in the exact executable. No theorem-search hit is imported. The native arXiv theorem search was actually performed; its four irrelevant results are preserved in search_actual.json.

The only scattering foundations used are the original smooth-obstacle existence/uniqueness, the Sommerfeld condition on U-p, and Rellich exterior uniqueness. The actual mean calculation itself needs just spherical averaging and the scalar radial outgoing ODE.

## Complete proof

### Root geometry

F'(t)=t sin(t). F increases from 0 to F(pi)=pi on (0,pi), then strictly decreases on (pi,2pi), with F(3pi/2)=-1 and F(2pi)=-2pi. Thus there is exactly one positive zero before 2pi, namely x in (pi,3pi/2). F increases on (2pi,3pi), and F(5pi/2)=1; hence the next positive zero is the unique y in (2pi,5pi/2). There are no zeros between x and y. A positive zero has cos(t) nonzero and sin(t)=t cos(t).

Furthermore y-x is not an integer multiple of pi. Otherwise y=x+n pi for a positive integer n and
F(y)=(-1)^n[sin(x)-(x+n pi)cos(x)]
=(-1)^n(x-y)cos(x) is nonzero, a contradiction.

### Completeness and exact dimension of the shell eigenspace

Let f be ANY weak Dirichlet k^2-eigenfunction in H_0^1(Omega). Smooth boundary regularity makes its spherical coefficients regular up to a,b. Expansion into the complete harmonic basis and testing against each angular harmonic shows that v(r)=r R_ell(r) satisfies
[-d^2/dr^2+ell(ell+1)/r^2]v=k^2 v,
v(a)=v(b)=0.
All ell are retained in this argument.

For ell=1, psi(r)=s r j_1(kr), with s=+1 or -1 chosen appropriately, is positive in (a,b), zero at a,b, and satisfies
-psi''+2psi/r^2=k^2 psi.
For every compactly supported smooth real f on (a,b), differentiation and integration by parts yield
integral (|f'|^2+(2/r^2-k^2)|f|^2) dr
=integral psi^2 |(f/psi)'|^2 dr >=0.
Apply this separately to real and imaginary parts for complex f. Density and boundedness of the potential extend the inequality to H_0^1(a,b). The function psi belongs to H_0^1 and realizes equality, so k^2 is the bottom of this radial quadratic form. Its Dirichlet eigenspace is one dimensional: at a, the initial value is fixed as zero and the initial derivative determines the solution of this regular second-order ODE.

For ell>=2 the quadratic form at k^2 is the ell=1 form plus
[ell(ell+1)-2] integral |v|^2/r^2 dr
>= [ell(ell+1)-2]/b^2 times ||v||_2^2 >0
for nonzero v. Consequently none of these infinitely many angular channels has a k^2-eigenfunction.

For ell=0, the equation is -v''=k^2 v with Dirichlet endpoints. A nonzero solution would require sin(k(b-a))=sin(y-x)=0, contradicted above. Thus exactly ell=1 survives, once radially and three times angularly. This proves the asserted COMPLETE eigenspace and m=3.

For example j_1(kr)(theta_1+i theta_2) has independent real and imaginary parts and vanishes on both complete spheres. Its entire extension is an auxiliary Helmholtz solution; it is not a unit plane plus an outgoing scattered field.

### The actual unchanged unit-plane response

The original incident direction d is retained. Define the normalized spherical average
M(r)=(1/(4pi)) integral_{S^2} U_1(r theta) dS_theta.
Direct integration of the fixed incident plane gives mean j_0(kr). The mean of the outgoing scattered field has the form A exp(ikr)/r. The inner Dirichlet wall gives M(a)=0. These facts uniquely yield
M(r)=exp(-ix) sin(kr-x)/(kr), r>=a.
One can check this identity from
M(r)=sin(kr)/(kr)-sin(x) exp(i(kr-x))/(kr)
and the elementary addition formula. It uses no new incidence, no change of k,d, and no continuation through D_1.

At r=b,
M(b)=exp(-ix) sin(y-x)/y !=0.
Therefore U_1 cannot vanish on the entire outer sphere. If the actual far fields of D_1,D_2 were equal, Rellich would give U_1=U_2 outside B_b and continuity would force U_1=0 on r=b. This contradiction establishes that this diagnostic is an unmatched pair.

Use the material normal of D_1, namely +partial_r at r=a. Differentiating the exact mean gives
(1/(4pi)) integral_{S^2} partial_r U_1(a theta) dS
=M'(a)=k exp(-ix)/x !=0.
For every shell mode, partial_r[j_1(kr)theta_i] at a equals k j_1'(x)theta_i=k cos(x)theta_i, since sin(x)=x cos(x). Its spherical average is zero, and so is the average for every complex linear combination in the complete shell eigenspace. The actual normal trace is therefore outside the entire eigenspace normal-trace range.

## Geometry and quantifier audit

The shell is exactly int(K) intersect G_1 for K=closed B_b; the other defect is empty. Both walls are complete smooth closed surfaces. No crossing, hidden branch, disconnected defect, or rough trace issue is hidden in this scoped construction. Conversely the calculation does not authorize replacing an arbitrary rough defect by a shell, discarding a hidden branch, choosing a connected defect, or removing retained C. Its role is to attack the sufficiency of eigenspace dimension or complete zero-Dirichlet walls ALONE.

The first false attempted implication tested here is:
"the true defect possesses enough complete real modes, with a genuinely two-phase combination zero on both complete walls, therefore the original physical plane-wave Cauchy data is realized."
The diagnostic satisfies those spectral properties with complete m=3 and disproves that conclusion by a specific nonzero normal-trace component.

The first still-open general arrow remains:
for an arbitrary hypothetical same-data smooth non-diagonal pair on the unchanged geometry, exclude the simultaneous complete boundary Cauchy compatibility of the actual two total fields with their true defect eigenspaces and their common exterior plane-plus-outgoing field.
This report supplies no solution of that arrow.

## Reproducibility and status

Run check_exact_identities.py with the existing installed interpreter. Its Laurent-polynomial arithmetic uses exact integer coefficients and verifies the radial ODE and the root derivative identity. It does not numerically truncate the spectrum or claim to check the handwritten completeness argument. Exact roots are specified by intervals and monotonicity, not guessed decimal values. Raw search output and real executable output are saved alongside this report.

No nonauthor proof service was called. This reviewer-authored bounded diagnostic awaits another independent review if it is used as a promoted claim. Original target remains UNRESOLVED. Terminal verdict: CHECKPOINT.

