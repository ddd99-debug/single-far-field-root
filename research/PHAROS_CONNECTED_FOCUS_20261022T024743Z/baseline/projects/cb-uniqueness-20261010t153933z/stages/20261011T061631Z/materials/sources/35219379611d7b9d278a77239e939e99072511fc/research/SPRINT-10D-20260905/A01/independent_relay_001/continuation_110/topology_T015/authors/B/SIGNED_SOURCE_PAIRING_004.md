# B004 — exact source-normalized full-feedback test

AUTHOR_RESEARCH. New bounded calculation on the frozen ACTUAL C095 seed, following the original T010 B records. No new scattering solve, parameter scan, sampled derivative, finite-tail deletion, or fictional matrix. This is not a proof of a simple root or a rank-one root. The low-source calculation below is a successful finite exact bound; the attempted inference to actual core rank fails at the precisely identified signed full-inverse entry.

## Statement and dependencies

Use B003's complete real operators T,V,L and C=L T^-1 V-R, where R=P12[r0,r1] is the TWO actual low source rows, not the old finite preconditioner (which is denoted P throughout this record). I=[.08,.09], v=.1. Let J=L T^-1 V be the complete source-to-low feedback. Every infinite row and both directions of feedback remain in J.

The exact calculation establishes on the WHOLE interval I:

    .020132 < det R(u) < .023582,
    .324888 < (det R)'(u) < .364843,
    ||R(u)^-1||_infinity < 13.

Consequently the actual source normalization Z=R^-1 J is defined throughout I, and

    C=R(Z-I_2),   F=det C=det R det(Z-I_2).

At a root, rank C=1 if and only if Z!=I_2. In particular, showing Z12!=0 at one odd-order root suffices. The raw source itself is uniformly nonsingular; it contributes neither a zero nor a change of determinant sign. The unresolved rank test is a signed entry of the WHOLE inverse, not source-column degeneracy.

Dependencies: full frozen C095 infinite_inverse.tex, certificate.tex; original T010 B COMPLETE_SEED_AND_DERIVATIVE.md and SHARP_CHORD_COMPARISON_002.md, read in full; old complete CERT.json at inputs/c107/corpus_text/edeab0b345048d2121f72d57f61c235d389b51f7.txt. The small computation imports the directed a,b,alpha,beta,gamma intervals and the two full endpoint C intervals. No historical verdict is a premise. The full high inverse is used as previously proved; it is not recomputed.

## Exact low-source algebra

Write H_l(r)=(-i)^(l+1)e^(ir)S_l(r)/r, with

    S_l(r)=sum_(m=0)^l (l+m)!/[m!(l-m)!] (i/(2r))^m.

Since b-a=2pi,

    E_l=(a/b)S_l(b)/S_l(a),
    ei_l=-phi_l(b)/|H_l(a)|^2,
    f_l^star=e^(ia)f_l=(2l+1)(-1)^l ei_l conjugate(S_l(a))/a.

The last identity follows from j_l(b)-E_l j_l(a)=i phi_l(b)/H_l(a), so its phase and sign are fixed by the actual plane. Recover f=e^(-ia) fstar. This phase factor is only an evaluation identity, not a change of the incident plane or a new physical parameter.

For rows r=1,2, only f_l with l<=5 are needed; f0=f3=0 exactly. With M the true P3 multiplier,

    R_r0=gamma^-1[alpha Im f_r+u beta (M Im f)_r-v beta(M Re f)_r],
    R_r1=gamma^-1[-alpha Re f_r-u beta(M Re f)_r-v beta(M Im f)_r].

Thus R=R0+u R1 EXACTLY. No truncation of the plane in the high equations is implied by the finite support of these particular low-row functionals. The returned strict outward six-place enclosures are

    R11 in (.139012,.139038), R12 in (.139041,.156093),
    R21 in (-.110899,-.099181), R22 in (.045102,.045625),
    R11' in (.002493,.002494), R12' in (1.705044,1.705045),
    R21' in (-1.171706,-1.171705), R22' in (-.052150,-.052149).

The determinant is a quadratic polynomial. Its coefficients are enclosed by exact rational operations, and its value and affine derivative are bounded on I in one expression, without subdivision. The inverse bound follows from the adjugate row sums: the larger possible numerator is <.110899+.139038=.249937, and .249937/.020132<13.

## Actual complete inverse pairings from the frozen data

At each frozen endpoint J=C+R, an identity that uses the certified COMPLETE C. In particular, this evaluates actual whole-inverse pairings without generating a new high solution. The endpoint Z matrices have the following outward enclosures (each displayed center below has error less than .000002):

    Z(.08) = [[ 6567.846172, 5633.995327],
              [-4836.797167,-3745.055836]],
    Z(.09) = [[ 3079.034879, 6182.054063],
              [-1446.321000,-3471.232270]].

The JSON contains the literal lower and upper bounds, not just these readable centers. The raw source determinant increases, while the complete F has its known opposite endpoint signs. Hence positivity and monotonicity of the actual raw source do not control the complete determinant. The feedback is not a perturbation small relative to R: for example, |J21(.08)|>872 while every entry of R has magnitude <.157. Any estimate that discards this pairing or treats it as a small correction fails on the actual frozen data.

There is also a concrete failed rank shortcut. At the endpoints,

    tr Z(.08)>2822,   tr Z(.09)<-392.

Continuity therefore forces tr Z=2 somewhere in I. Thus the global sufficient condition tr Z!=2 cannot certify rank one throughout I. This does NOT locate the trace crossing at a determinant root, does NOT prove Z=I there, and does NOT exclude rank-one roots. In contrast Z12 is positive at both endpoints, but its interior sign has not been proved. Endpoint positivity cannot substitute for that proof.

## Exact remaining signed entry and derivative

For the second actual phase load V1, let

    ell(u)=(R22 L_row1-R12 L_row2)/det R,
    z12(u)=ell(u) T(u)^-1 V1(u).

This is exactly Z12; no arbitrary load appears. A root with z12!=0 is rank one. Its derivative is

    z12'=ell' h1+ell T^-1(V1'-T'h1),  h1=T^-1 V1.

Thus even the weaker rank-one test needs the signed whole-inverse pairing of the ACTUAL derivative forcing V1'-T'h1. The old high-source tail bounds do not bound the signed head part of this expression. A sufficient quantitative target, using the endpoint chord of z12, is

    sup_I |z12-z12_chord| < 5633.995327,

or, more strongly, sup_I |z12''| < 450719626.16, since a C2 scalar chord error is at most (.01)^2 sup|z12''|/8. These are actual thresholds derived from the source-normalized data, not proved estimates. Their first required inputs are ell T^-1 applied to the true first and second derivative sources; the old aggregate norm and endpoint C matrices do not encode their values or signs.

The original signed determinant correction -2xG+rG'-4xrD+r^2D' remains unbounded. This new source normalization locates its difficulty entirely in J (and its interaction with the nonsingular R); it does not establish a new root-order bound. In particular no odd-order seed root has yet been proved rank one, and no non-Lipschitz correction for the actual positive arc is asserted.

## Reproducibility and scope

Executable source: seed_source_pairing_exact_003.js in this B directory, with the exact old CERT object as its argument to runSeedPairing. All mathematical arithmetic is BigInt rational interval arithmetic, rounded OUTWARD to 30 decimal places after each interval operation. Integer scaling, not binary floating point, gives the output enclosures. The low Hankel expressions have degree at most five. sin(a),cos(a) use 12 Taylor terms each with remainder <1/24! since 0<a<1. This is a single tiny exact source calculation, not a new radial scan or certificate solve.

The first unrounded rational implementation suffered denominator growth and was explicitly terminated with no result. It is retained as seed_source_pairing_exact.js. Version002 introduced outward fixed-denominator rounding and returned successfully. Version003 added the Z entries and trace and returned successfully. The raw successful JSONs and exact command receipt are saved alongside this record. No native memory calls, verifier calls, or independent acceptance occurred.

Scope limitations: all conclusions here concern the exact auxiliary spherical seed t=0. The actual positive-t source remains g=(1-t)q_z+t p, with its true center, full normal/area/mean conditions, and no Q controls. Transferring any future seed rank result to D_lambda d along the existing ramified positive arc requires control of the actual analytic remainder d(t,lambda)-C(u)e(chi) relative to the vanishing singular value; a rank-one value or odd root order at t=0 alone supplies no such domination. Width changes and source-coordinate changes add no control.
