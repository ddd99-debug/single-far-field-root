# The exact next scalar arrow on the fixed cubic-repaired path

RH_MODE=RETHLAS_ONLY. This is an author derivation using PROOF.md and
GEOMETRY.md, not a separate verifier result. It does not decide the source's
tail condition or assert nonlinear existence.

# Definitions

Fix precisely

    I3(eps)=(1-eps)U0+eps p+eps² J/2+eps³ J/2-eps⁴ J,

and the complete H,K,M,W,Z,T constructed in the two preceding proof files.
This path has coefficient-one p at eps=1. At either root sphere write

    Q4=4H T'+6K Z'+6H² Z''+4M F'+12HK F''+4H³ F'''.      (Q4)

An azimuthal subscript denotes the amplitude multiplying exp(i m phi),
and all primes are dimensionless radial derivatives taken before restriction.
Define the real scalar source

    f_r(t)=24 Im J1(r,t)-Im (Q4)_1(r,t)
          =sum_{l>=1} f_(r,l) R_l(t).                   (F4)

The original r_l,s_l,J are those in PROOF Lemma 5; do not confuse them
with the new fourth-order coefficients below. Put, for l>=2,

    D_l=y_l(a)j_l(b)-y_l(b)j_l(a),
    u_l=[f_(a,l)j_l(b)-f_(b,l)j_l(a)]/D_l,
    v_l=[y_l(a)f_(b,l)-y_l(b)f_(a,l)]/D_l.              (UV4)

# Lemma 1: the actual fourth source is factorial and its resonance is automatic

## statement

The coefficients f_(r,l) are factorial and

    b² A_b f_(b,1)=a² A_a f_(a,1).                     (COMP4)

The assertion concerns the actual infinite H,K,M,W,Z,T, not finite
approximations of their products.

## proof

All outgoing fields through T have factorial traces and all fixed radial
derivatives share that property. Their azimuthal amplitudes divided by the
standard factor rho^|m| are entire functions of t of finite exponential type.
The height formulas for H,K,M have the same property: use the upper
partner in each real phase pairing to remove an apparent polar divisor.
Products, conjugation of Taylor coefficients, and multiplication by a
polynomial preserve this class. Each monomial in (Q4) with azimuthal order
1 has total power of rho at least 1 and odd, so division by rho leaves
a polynomial power of 1-t² times such an entire function. J1/rho also
belongs to this class. The antiderivative/Rodrigues argument in PROOF
Lemma 4 now gives factorial coefficients in (F4).

To prove the compatibility without numerical residuals, use the actual
approximate field and graphs of GEOMETRY Lemma 6:

    Uapp=U0+eps W+eps² Z/2+eps³ T/6-eps⁴ J,
    R_(eps,r)=r+eps H+eps² K/2+eps³ M/6.

They are defined on both sides of each graph and solve Helmholtz for
every sufficiently small eps. Their boundary trace vanishes through
order three in every C^s. Fourth differentiation of the trace gives

    Uapp(R_(eps,r),omega)
       =eps⁴ [ -24J+Q4+q L_r ]/24+O_(C^s)(eps⁵),

where L_r is a real smooth function collecting the real multiples of q
from the composition formula; no fourth wall height is included here.
There is an O(eps⁵) remainder because all fixed fields extend across the
walls and all parameter expressions are smooth.

For each eps, on the shell between the two graphs, the current
Im(conjugate(Uapp) grad Uapp) has zero divergence. Thus its oriented
boundary flux is zero. On a radial graph, the outward normal derivative
times surface element has leading term sigma_r r² partial_r U0 dOmega
=sigma_r r² A_r q dOmega; all corrections are O(eps). Because the
Dirichlet trace is O(eps⁴), they do not affect the order-four flux.
Consequently its coefficient gives

    sum_r sigma_r r² A_r
       integral_S² Im(conjugate(-24J+Q4+q L_r) q) dOmega=0.

The q L_r term contributes zero. The azimuthal integral is
2pi integral rho f_r(t) dt, by (F4). Orthogonality of R_l and R1=rho
gives integral rho f_r=4f_(r,1)/3. This proves (COMP4) with the required
orientation. No outgoing inversion, nonzero scalar determinant at l=1,
or unexplained compatibility hypothesis was used.

# Lemma 2: every noncentral fourth-order pair is solvable

## statement

There are factorial-trace outgoing amplitudes z_-m,z_(m+2), for m=0,1,2,3,
satisfying the noncentral real-wall conditions for Y=-24J+s4:

    z_(m+2)-conjugate(z_-m)
                =conjugate((Q4)_(-m))-(Q4)_(m+2)       (C4m)

at both walls. They are unique in each paired sector with rapid traces.
All poles and low-degree equations in these paired blocks are included.

## proof

J has only azimuthal order 1, so it does not enter (C4m). Each right side
is rho^m times an entire finite-exponential-type function of t, by the
same product reasoning as Lemma 1. Its coefficients in R_l^(m) are
factorial. Apply PROOF Lemma 2 for m=0,1,2,3. The new m=3 block has
head degrees 5..129, exact inverse bound below 1.173 and the same uniform
tail estimate; its raw proof artifact is block_35_certificate.json.
The existing blocks cover m=0,1,2. Pairing makes the lower component
gain the rho^(m+2) factor of the upper one, so division by q has the
correct smooth factor rho^(m+1). This is the pole condition, not an
additional unchecked assertion. The reconstruction from infinity in
PROOF Lemma 2 also includes j=m,m+1 in each block.

# Proposition 3: a single scalar criterion for the fourth trace jet

## statement

There is a smooth outgoing s4 on r>=a for which the fourth-order trace
equations and smooth real fourth heights of GEOMETRY Lemma 7 hold if
and only if

    sum_{l>=2}(1+l)^N |h_l(a)|
       *|y_l(a)f_(b,l)-y_l(b)f_(a,l)|/|D_l|<infinity
                      for every integer N>=0.          (QTAIL4)

This is an equivalence for the fourth boundary Taylor equations with
smooth exterior coefficients. It does not by itself give an inward
Helmholtz extension of a merely rapid fourth trace, a nonlinear family,
or an eps=1 physical obstacle pair.

## proof

The central fourth-order equation is Im(s4)_1=f_r, because the entire
incident derivative is exactly -24J. The l>=2 coefficients of (s4)_1
are therefore u_l+i v_l by the same real two-by-two inversion as in
PROOF Lemma 5. The determinant is nonzero there. At degree one (COMP4)
is the exact compatibility, fixing Re coefficient=-a² A_a f_(a,1), with
free imaginary part, which may be set to zero.

The determinant estimate from PROOF Lemma 5 and factorial f imply
u_l h_l(a) is factorial and |v_l|<=C K^l. Since both u_l and v_l are real,
the coefficient norm has no cancellation; smooth outgoing scalar trace
is equivalent to rapid v_l h_l(a). This is precisely (QTAIL4).
Necessity follows by projecting any smooth fourth derivative onto m=1
and then onto R_l; adding other azimuthal sectors cannot change it.
If (QTAIL4) holds, the outgoing central series converges smoothly down
to a, and the four noncentral pairs supplied by Lemma 2 solve the full
phase equation. The explicit fourth-height formula and polar argument
in GEOMETRY Lemma 7 then give smooth real fourth heights. This proves
the stated trace-jet sufficiency and no more.

# Scope and the one active open arrow

The selected continued route now has exactly this first unresolved arrow:

    The actual source (F4), on the fixed path I3 and fixed cubic jet,
    satisfies (QTAIL4).

It has not been proved or refuted. The old QTAIL on the original affine
path, and on I2 at cubic order, is a different retained branch question.
No finite fourth-order computation is represented as deciding (QTAIL4).
An additional entire correction could again change the incident path;
that is not a solution of the equation on this fixed I3 and is not
claimed here. The original alternatives A and B remain unresolved.

Reproducibility: build the sources by (Q4),(F4) from the exact fields in
the previous two proof files, not from a truncated diagnostic. Reproduce
the four exact operator certificates with `certify_blocks.py 02`, `13`,
`24`, `35`. The flux proof is independent of those computations. No
external theorem is imported by this file and no verifier was invoked.
