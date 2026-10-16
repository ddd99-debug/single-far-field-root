# Exact sectorial common-zero branches and their legal domain

Round R002, role X1, RH_MODE=RETHLAS_ONLY. A nonlinear necessary system for the actual pair; no analytic endpoint germ is assumed.

## Hypotheses

Use the exact legal representation in draft 011. Normalize the tangent of the first complete wall to angle 0, and the second to angle alpha in (0,pi), with their internal half-arcs pointing at angles 0 and alpha. The common fluid sector is 0<arg z<alpha, and the tangent union is alpha-pi<arg z<pi. Choose the two independent real phases with actual orders m<n, normalized to leading terms Im z^m and Im z^n. The R001 two-phase contact lemma gives m alpha,n alpha in pi Z.

Their holomorphic data satisfy f(z)=z^m+O(z^(m+1)) and g(z)=z^n+O(z^(n+1)). Define on G times bar G

    F(z,w)=T_w f(z)-T_z bar f(w),
    Gfun(z,w)=T_w g(z)-T_z bar g(w),

where T_w f=sum_l (-c)^l w^l I^l f/l!, and the barred data live on the conjugate true-fluid domain. These functions satisfy F_zw=-cF and Gfun_zw=-cGfun. On the real section they equal 2iu and 2iv.

## Local nonlinear branch lemma

Put sigma_1=1 and sigma_2=exp(-2i alpha). For either j, consider a closed angular subsector on which z stays in the true union with an angular margin and sigma_j z stays in its conjugate with an angular margin. Near the internal half-arc of wall j this condition holds.

On every such sufficiently small sector, there is a unique holomorphic branch

    S_j(z)=sigma_j z+O(z^2),  F(z,S_j(z))=0.               (12.1)

It agrees with bar z on the actual internal zero half-arc. Moreover,

    Gfun(z,S_j(z))=0                                    (12.2)

on the connected branch sector containing that half-arc.

### Proof

The leading term of F is z^m-w^m. Since sigma_j^m=1, its w-derivative at w=sigma_j z is -m sigma_j^(m-1)z^(m-1), which is nonzero for z!=0. The higher Taylor and transmutation terms contribute O(z^(m+1)) to F. A circle |w-sigma_j z|=C|z|^2, with C fixed sufficiently large, lies inside bar G because of the angular margin. Rouche's theorem, or the rescaled implicit-function theorem, produces a unique simple root there. Local holomorphic roots agree on overlaps by uniqueness. The actual zero arc gives the same root w=bar z. Since v also vanishes on that arc, the holomorphic function in (12.2) vanishes on a real curve segment inside its domain, and hence identically.

This argument obtains only a sectorial branch. The vertex is excluded; no assertion that S_j has a convergent Taylor series at 0 follows from its smooth asymptotics.

## Exact quotient identities on a branch

Where F_z and F_w are nonzero, differentiation of F=Gfun=0 gives

    Q_j(z)=Gfun_z(z,S_j(z))/F_z(z,S_j(z))
          =Gfun_w(z,S_j(z))/F_w(z,S_j(z)),
    S_j'=-F_z/F_w.

Because both mixed derivatives vanish on the common zero curve, the quotient Q(z,w)=Gfun_z/F_z satisfies Q_w=0 there. A second differentiation and the equality of the two gradient quotients also give Q_ww=0 there. Thus

    Q(z,w)=Q_j(z)+O((w-S_j(z))^3)

locally at each nonzero branch point. These identities are exact nonlinear consequences, but they do not by themselves regularize S_j at the vertex.

## A geometric obstruction to comparing both branches

The two legal branch sectors need not overlap. This cannot be suppressed when alpha is arbitrary.

For the admissible example alpha=3pi/4, m=4, n=8, the tangent true union is

    -pi/4<arg z<pi,
    bar G: -pi<arg w<pi/4.

The branch with sigma_1=1 can be constructed by the preceding argument in

    -pi/4<arg z<pi/4,

whereas sigma_2=i gives the sector

    pi/2<arg z<pi.

These sectors are disjoint. Curvature changes the edges by O(r), so fixed angular sub-sectors remain disjoint. Even though the explicit Bessel reference pair continues everywhere, the original actual fields are supplied only on the true union. Their unknown continuations cannot be inserted into F(z,S_j(z)) outside the displayed legal product domain.

This is an exact obstruction to the proposed common-domain elimination method, not a counterexample to continuation: another argument could continue the branches. It shows that constructing both sectorial roots is insufficient to justify a two-equation comparison on one domain for every permitted angle.

## First unpaid line and scope

The first unpaid line is a legal extension or replacement of the sectorial nonlinear identities that compares both complete wall germs and yields endpoint continuation. The complete outer half-arcs still provide boundary data, but (12.1)--(12.2) alone use their internal halves and do not encode the remaining data as a common-domain analytic identity.

No physical counterexample is constructed. No independent cell eigenfunctions are assigned. The actual pair and both actual phase orders are retained throughout. The only dependencies are draft 011, the explicitly read R001 finite-order/contact proof, the elementary implicit-function argument above, and holomorphic identity uniqueness.

