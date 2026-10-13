# A1 continuation: where incoming regularity fails to follow

AUTHOR_UNVERIFIED; FRESH_NOT_SUBMITTED; NOT_FORMALIZED. This record follows FIRST_DERIVATION_001.md (SHA256 224b91cea6f3a3f4eb5e8c2cb2bfebd835d540b8897393433715dc74cf204eb6). It preserves all hypotheses of that record. No peer proof is used. The M steering requests a PDE test of finite-dimensional incoming regularity, not another dimension argument.

## 1. Exact anti-linear structure of the compatible incoming space

For a distribution alpha on S^2 let H alpha be its entire Helmholtz incident field. This field grows at most polynomially, because alpha has finite distribution order and differentiating exp(ik omega.x) in omega costs at most a fixed power of |x|. On each bounded smooth wall its values and derivatives are smooth. The usual exterior Dirichlet problem defines its outgoing scattered field and its smooth FF4 pattern F_{j,alpha}.

Let K consist of those alpha for which the actual U_{1,alpha} vanishes on the entire Gamma2, in addition to its own Gamma1. Thus its full shell restriction belongs to the Dirichlet eigenspace, with both actual normals, and its exterior equals U_{2,alpha}. Equivalently F_{1,alpha}=F_{2,alpha}. This definition fixes the actual scattering response and excludes arbitrary shell coefficients. We use the finite-dimensional injective shell embedding only as the supplied interface, not as an incoming regularity assertion.

Define kappa=k/(8pi^2) and C alpha(omega)=overline{alpha(-omega)} in the distributional sense. On K define

    T alpha = C alpha - i kappa C F_alpha.                         (3)

The layer calculation of record 001, applied to each alpha, proves that the actual total fields for T alpha are overline{U_{j,alpha}}, their complete normals are conjugated, and T alpha again belongs to K. Complex conjugation twice and injectivity of the incident-to-total map give

    T^2 alpha=alpha;        T is anti-linear.                       (4)

No L2 norm of a plane-wave density has been used. Since F_alpha is smooth, the induced operation on distributions modulo C-infinity is exactly

    [T alpha]=[C alpha].                                          (5)

For alpha=delta_d, (5) exchanges the nonzero classes [delta_d] and [delta_-d]. Consequently the actual two-dimensional span furnished by record 001 has zero intersection with L2(S^2), and also zero intersection with C-infinity(S^2). The existence of these classes is conditional on the original hypothetical pair. It is a precise necessary condition, not a proved counterexample to uniqueness or to a future genuinely geometric smoothing theorem.

The same conclusion holds on the quotient K/(K intersect C-infinity). T maps its smooth subspace to itself and induces the anti-linear antipodal operation. This quotient is finite dimensional but can have the forced two-dimensional atomic component. Reality, antipodal reversal, and the outgoing correction do not eliminate that component.

## 2. The actual two q/r source constraints at this step

Write q=q_R+i q_I and r=r_R+i r_I. With f_R=H alpha_R, f_I=H alpha_I as in record 001, the source representation gives

    S1 q_R=f_R in D1,        S2 r_R=f_R in D2,
    S1 q_I=f_I in D1,        S2 r_I=f_I in D2.                       (6)

Every source in (6) is real. Therefore Im f_R is the entire smooth Herglotz field I1 q_R=I2 r_R, and Im f_I is I1 q_I=I2 r_I. This is a genuine PDE-based partial smoothing statement. It smooths one real component of the incident germ associated to a real total field. It does NOT smooth its real component.

Indeed (2) yields explicitly

    Re f_R=cos(k d.x) + Re[-i kappa H(CF)/2],
    Re f_I=sin(k d.x) + Re[ kappa H(CF)/2].                          (7)

The cosine and sine terms retain their atomic angular spectra. They cannot be removed from (7) by the two actual source identities (6) without an additional argument. The fixed original coefficient one is visible here and has not been varied.

## 3. Exact single-obstacle PDE countertest of the continuation step

This subsection tests ONLY the implication

    smooth actual normal source + own-exterior outgoing response + analytic
    interior incident germ => L2 incoming angular profile.         (BAD)

It is not a two-obstacle example and is not a radius search or a proposed nonunique pair. Fix one sound-soft ball of radius a=1/k. It is a legal smooth CB object. Use the original unit incident p. For orthonormal spherical harmonics Y_lm, the full plane expansion and actual outgoing solution are

    p(r omega)=4pi sum_{l,m} i^l j_l(kr) Y_lm(omega) overline{Y_lm(d)},

    U(r omega)=4pi sum_{l,m} i^l [j_l(kr)
          - j_l(1) h_l^(1)(kr)/h_l^(1)(1)]
          Y_lm(omega) overline{Y_lm(d)},             r>=a.          (8)

Here j_l,y_l are the real spherical Bessel solutions and h_l^(1)=j_l+i y_l. On the positive real axis h_l^(1) has no zeros: j_l,y_l cannot vanish together because their Wronskian is 1/z^2. Thus (8) makes no nonresonance division by j_l, and retains every l,m. The radial Wronskian

    j_l h_l' - j_l' h_l = i/z^2

gives the exact actual normal coefficients

    q_lm = -4pi i k i^l overline{Y_lm(d)}/h_l^(1)(1).              (9)

For fixed z=1, h_l^(1)(1) has factorial growth in l. Thus (9) decays faster than any negative power, consistently with smooth (in fact analytic) q. One can avoid using that asymptotic as a premise: boundary elliptic regularity of the exact smooth-ball Dirichlet problem already gives q smooth. The asymptotic only exhibits the frequency loss of the inverse map.

The imaginary-kernel addition identity, or the full outgoing addition theorem, gives inside the ball

    S q(x)= i k a^2 sum_{l,m} j_l(k|x|) h_l^(1)(1)
                       Y_lm(x/|x|) q_lm
           =p(x),                                  |x|<a,        (10)

because a=1/k. The entire continuation of this interior germ is precisely p, whose unique incoming profile is delta_d. The outgoing scattered field is exactly the Hankel part of (8); no incoming tail has been discarded. Thus (BAD) is false even for an actual original-plane source on a smooth connected wall, with all angular modes and the actual own exterior retained.

For reproducibility, the constants in (10) follow from

    Phi(x,y)=ik sum_{l,m} j_l(k|x|)h_l^(1)(k|y|)
                         Y_lm(xhat)overline{Y_lm(yhat)}, |x|<|y|.

This identity can be derived by angular separation of (Delta+k^2)Phi=-delta and the displayed Wronskian; the r=0,l=0 term equals exp(ik|y|)/(4pi|y|), fixing its normalization. Formula (8) then follows by matching every Dirichlet harmonic at r=a. No numerical computation or finite truncation is part of the claim.

The extra two-wall shell relation is absent from this countertest. Therefore it does not refute (G1) in record 001. It pinpoints where that relation must do new work: it would have to prevent the factorially unstable entire continuation seen in (9)-(10), not merely supply smooth normal data or a finite list of shell eigenfunctions.

## 4. Minimal spectral/positivity countertest with the correct singular quotient

This is an abstract logical test, explicitly NOT an obstacle/scattering construction. It tests whether finite-dimensional distributional kernel, analytic angular kernel, positivity, and antipodal reality suffice to remove the atomic quotient. They do not.

On S^2 choose the same d and the analytic functions

    f_+(omega)=(1+omega.d)/2,    f_-(omega)=(1-omega.d)/2.

For distributions set

    P mu = mu(f_+) delta_d + mu(f_-) delta_-d.

Then P^2=P and its range is span{delta_d,delta_-d}. Let E_t be the spherical heat operator for any fixed t>0, defined on all distributions by multiplying the l-th spherical-harmonic coefficients by exp(-t l(l+1)). It is injective, and its kernel is real analytic. Set A=E_t(I-P). As an operator acting on densities it has analytic kernel

    A(x,y)=h_t(x,y)-h_t(x,d)f_+(y)-h_t(x,-d)f_-(y).               (11)

This same kernel defines A on distributions. Since E_t is injective,

    ker_{D'} A = span{delta_d,delta_-d}.                           (12)

Set B=A* A, with the adjoint taken on L2. Its kernel is analytic, B is self-adjoint and nonnegative on L2, and its extension to distributions satisfies the same kernel identity (12). To verify the last point, if B mu=0, the distribution/smooth pairing with mu is legitimate and, by the smooth-kernel Fubini identity, equals ||A mu||_L2^2. Hence A mu=0. The reverse implication is immediate. In particular B is injective on L2, but has exactly the stated two-dimensional kernel on distributions.

The heat operator commutes with C; P commutes with C because f_+(-omega)=f_-(omega) and the f's are real. Therefore A and B commute with C. Thus the precise antipodal conjugation of the singular quotient in (5) coexists with positivity and a finite-dimensional distributional kernel in this minimal model.

This refutes the abstract regularity inference, not a claim involving the missing obstacle geometry. Any proposed spectral/monotonicity proof using only the properties just verified must add a physical range or coercivity estimate that rules out this example. In particular positivity of a smoothing operator on L2 cannot be applied as strict positivity on delta_d merely because its L2 kernel is zero.

## First unsupported implication and next deduction

The first unsupported implication remains (G1): full nested compatibility => no atomic incoming quotient. We now know exactly which weaker premises do NOT pay for it: smooth actual wall normals, the entire interior incident germ, the own-exterior radiation condition, finite-dimensional shell embedding, anti-linear time reversal, analytic angular kernels, and abstract positivity.

A concrete remaining target would be an estimate on the compatible space of the form

    ||alpha||_L2(S^2) <= C_{D1,D2,k} ||U_{1,alpha}||_L2(Omega),   (13)

with a rigorous argument that the left side is finite for all compatible distributional alpha. Writing (13) only for alpha already in L2 is insufficient: the actual delta_d lies outside that domain. Alternatively one could prove a distributional-shell compatibility identity whose elliptic principal symbol in incoming angle forces the atomic residues in (2) to vanish. The known operators here are smoothing in that angle, so no such elliptic symbol has been identified. Neither proposed statement is asserted.

Terminal verdict: CHECKPOINT.
