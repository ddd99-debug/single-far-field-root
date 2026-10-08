# 002. Exact all-degree range obstruction for rational phase ratios

Author derivation. This is a scoped sphere result, not a solution of the full smooth-source kernel question. No common zero is asserted to exist. No independent acceptance is claimed.

## Statement and hypotheses

Let D=B_R(0), k>0, z=kR, and p=exp(ik x_3) with coefficient one. Let q be the actual exterior normal of its complete sound-soft response. In the axially symmetric sector write t=n_3 and q^*(t)=overline(q(overline(t))). Let

    beta(t)=P(t)/S(t),

where P,S are nonzero coprime real polynomials, and set a=i beta q^*. Require a to be entire in t; poles are not accepted as wall data. Set s=deg P-deg S and C=leading(P)/leading(S).

Then:

1. Entirety holds exactly when S divides q^* with multiplicity; since S is real this also means S divides q. Real wall zeros are handled by analytic cancellation, without division there.
2. The unique formal zonal source coefficients G_l defined by

       g(theta)=sum_l (2l+1)/(4pi) G_l P_l(theta_3)

   satisfy the exact asymptotic

       G_l=i C (i/z)^s l^s (1+O(1/l)).                  (A)

3. Consequently this a is produced by an actual L2 Herglotz density if and only if s<-1. It is never produced by a nonzero smooth density. More precisely its unique source belongs to H^sigma(S^2) exactly for sigma<-s-1 (using the usual harmonic Sobolev definition).

Thus every rational-phase exact annihilator with smooth source is zero. This is not a finite-harmonic response theorem: q,a and, in the L2 case, g use all degrees, and (A) decides their infinite tails.

## Dependencies

Only the complete radial response (001), the elementary Legendre recurrence, the displayed finite outgoing-Hankel formula below, and harmonic orthogonality are used. They are expanded here. No external paper result or previous verdict is used.

## Fixed-radius radial asymptotics, including the full tail

The outgoing radial function has the finite identity

    h_l(z)=(-i)^(l+1) e^(iz)/z
       sum_{j=0}^l [(l+j)!/(j!(l-j)!)] (i/(2z))^j.

It follows directly by substitution into the radial Helmholtz equation, with outgoing leading term (-i)^(l+1)e^(iz)/z. Divide the summand with j=l-r by the j=l summand. The ratio is

    [(l)_r/(2l)_r] (-2iz)^r/r!, 0<=r<=l,

where (l)_r=l(l-1)...(l-r+1). For each fixed r its prefactor tends to 2^(-r). Moreover

    0 <= 2^(-r)-(l)_r/(2l)_r
      <= 2^(-r) r(r-1)/(2l).

The inequality follows by writing the ratio to 2^(-r) as the product of 1-h/(2l-h), h=0,...,r-1, and bounding one minus that product by the sum of h/(2l-h). The factorial tail beyond r=l is negligible. Summing gives

    h_l(z)=-i (2l-1)!! z^(-l-1) [1+O(1/l)],
    Q_l=k z^(l-1)/(2l-1)!! [1+O(1/l)],
    Q_l^*/Q_l=1+O(1/l).

Here star on Q_l means ordinary conjugation and z is fixed positive real. Every error constant may depend on z, not on l. In particular for

    f_l=(2l+1)(-i)^l conjugate(Q_l),

the complete series q^*=sum f_l P_l obeys

    f_{l+1}/f_l=(-iz)/(2l) [1+O(1/l)].             (B)

The ratios also give |f_{l+r}/f_l| <= (C_z/l)^r for all r>=0 and sufficiently large l. This bound pays the infinite remainder in polynomial division below.

## Multiplication and exact division lemmas

Suppose F=sum f_l P_l is entire, eventually f_l!=0, and has the ratio (B). Write A=-iz/2.

The recurrence

    t P_l=[(l+1)/(2l+1)]P_{l+1}+[l/(2l+1)]P_{l-1}

shows that multiplication by t-c changes its degree-l coefficient to

    [l/(2l-1)]f_{l-1}-c f_l+[(l+1)/(2l+3)]f_{l+1}.

The first term dominates, so the new coefficient divided by f_l is

    l/(2A) [1+O(1/l)]=(i l/z)[1+O(1/l)].         (C)

Its adjacent coefficient ratio still has form (B).

For division assume F(c)=0. Define

    D_c P_n(t)=[P_n(t)-P_n(c)]/(t-c)
             =sum_{j=0}^{n-1} d_{n,j}P_j(t).

The coefficient at j=n-1 is d_{n,n-1}=(2n-1)/n. Descending the preceding Legendre recurrence gives, for j>=1,

    d_{n,j-1}=[c d_{n,j}-((j+1)/(2j+3))d_{n,j+1}]
                 /[j/(2j-1)],

with d_{n,n}=0. Hence |d_{n,j}| <= K_c^(n-j) for some fixed K_c>=2(1+|c|)+2. This estimate is uniform in n,j.

Since F(c)=0, exact division is

    F(t)/(t-c)=sum_n f_n D_c P_n(t).

The factorial coefficient tail makes this series and every polynomial coefficient sum absolutely convergent on complex compact sets. The degree-l coefficient b_l is thus

    b_l=sum_{n>=l+1} f_n d_{n,l}
       =[(2l+1)/(l+1)] f_{l+1}[1+O(1/l)],

because the sum n>=l+2 relative to f_{l+1} is O(1/l), by K_c^(n-l) and the ratio bound after (B). Consequently

    b_l/f_l=(2A/l)[1+O(1/l)]
           =(-iz/l)[1+O(1/l)].                    (D)

Again the adjacent ratio (B) persists. Repeated roots are treated by repeated division, justified by their actual multiplicities. No unproved inverse map appears in this step.

## Source asymptotic and realization

Apply (D) to the roots of S and then (C) to the roots of P, including their leading coefficients. The Legendre coefficient a_l of a=i(P/S)q^* is

    a_l=i C (i l/z)^s f_l [1+O(1/l)].

The exact source relation from 001, now in moment normalization, is

    a_l=(2l+1)(-i)^l Q_l G_l.

This proves (A). Orthogonality gives the exact norms

    ||g||_L2^2=sum_l (2l+1)/(4pi) |G_l|^2,
    ||g||_Hsigma^2=sum_l (2l+1)/(4pi)
                         [1+l(l+1)]^sigma |G_l|^2.

The nonzero leading constant in (A) makes convergence equivalent to

    2s+2sigma+1 < -1,

and the borderline diverges harmonically. This proves all the regularity assertions. For s<-1 the series defines a genuine L2 density. Its complete incident Herglotz field and the exact radial exterior response in 001 are well-defined; the latter has normal a, every wall value zero, and an outgoing scattered part. Thus this is a sufficient actual-source construction whenever the assumed common divisor exists, not just a necessary formal sequence test.

For real t away from any cancelled pole,

    q(t)a(t)=i [P(t)/S(t)] |q(t)|^2

is imaginary. The undivided identity extends across every zero by continuity. This verifies the whole-wall annihilator condition without removing any point from the physical wall.

## Scope and first unsupported implication

No assertion is made that any positive real z gives q and q^* a nonconstant common divisor. If a real common divisor S of degree J>=2 exists, P=1 would give a nonzero exact L2 annihilator with H^sigma regularity precisely sigma<J-1, but not a smooth one. A single simple real common zero yields only J=1 and fails L2 logarithmically. One nonreal conjugate pair would give J=2.

The first unsupported implication in a proposed unrestricted zero-kernel proof is: the meromorphic real phase ratio a/(i q^*) of an arbitrary smooth-source solution is rational (or otherwise subject to a proved equally strong growth obstruction). Nothing above proves it. Infinite common zero factors and genuinely transcendental quotients remain untreated.

## Reproducibility

Use the finite h_l formula, the radial Wronskian, and the Legendre recurrence displayed here. All remainder estimates are analytic at an arbitrary fixed z>0. No numerical scattering, truncation, scan, downloaded source, or service call is needed or was used.
