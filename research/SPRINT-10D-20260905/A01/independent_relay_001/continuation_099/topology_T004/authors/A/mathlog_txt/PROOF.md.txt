# Supporting exact arguments for the bounded family

This file proves geometry and the standard source interface only. It is not a blueprint for the original CB/SC terminal theorem, and no verifier has accepted it. Every numerical field result remains UNCERTIFIED.

# Lemma A-G1: positive analytic radial walls and genuine nonsphericity

## Statement and hypotheses

Use the entire compact parameter box and definitions in REAL_PAIR_AND_FIELDS.md. In scaled coordinates, .825<=R_-<=12.3, 2.3<=H<=5.5, 3.125<=R_+<=17.8, and |R_-'(t)|<=29.7 for every t in[-1,1]. Both materials are SC with connected own exteriors and nonspherical boundaries.

## Proof

P2(t)>==-1/2, |P_l(t)|<=1 for l<=4. As alpha>=0,

    1+alpha P2+beta P3+delta P4
      >=1-.65/2-.25-.15=.275.

Multiplication by a>=3 yields.825. The upper bound is6(1+.65+.25+.15)=12.3. Summing the four nonconstant gap coefficients yields3.3-1=2.3<=H<=4.5+1=5.5. The explicit polynomials give |P2'|<=3, |P3'|<=6, |P4'|<=10, hence |R_-'|<=6(.65*3+.25*6+.15*10)=29.7.

The radial walls are polynomial functions of t and strictly positive, so their maps from S2 are smooth embeddings. Each bounded interior contains a neighborhood of0 and contracts along rays to0. Each exterior point can escape along its own ray to a common large sphere, proving connected exterior. The boundary itself is an embedded sphere and connected. A smooth radial isotopy through positive radial functions gives the embedded-ball certificate without imposing a spherical or convex target class.

The P2 coefficient of R_- is a alpha>=.75; that of R_+ is a alpha+g2>=.5. Both radial functions are nonconstant polynomials of degree at least2. Any spherical boundary invariant under rotations about d must have center c d. Its radial function would satisfy R(t)^2-2ctR(t)+c^2-b^2=0 for some b>0. If R has degree n>=2, the first term has degree2n and the second degree at most n+1, an impossibility. Thus neither wall is a sphere, including a displaced sphere.

No external scattering result is used in this lemma. Scope: the selected radial family only.

# Lemma A-G2: exact Euclidean positive gap

## Statement

For every parameter in this box, dist(Gamma_-,Gamma_+)>.12/k. It follows that closure(D_-) is compactly contained in D_+ throughout every path in the box.

## Proof

Work with scaled radii. Put m=.825, h=2.3, L=29.7. Let x=R_-(omega)omega and y=R_+(eta)eta, a=|x|,b=|y| and s=|omega-eta|. Since |d.omega-d.eta|<=s, the preceding derivative bound gives

    h<=R_+(eta)-R_-(eta)
       <=|b-a|+L s.

Also |x-y|^2=(b-a)^2+ab s^2 and ab>=m(m+h). Cauchy-Schwarz applied to (|b-a|,sqrt(ab)s) yields

    |x-y| >= h/sqrt(1+L^2/[m(m+h)]).

The squared right side is exactly43642500/2830938000, which is greater than(3/25)^2 by positive integer cross multiplication. Rescaling gives the claim. Along every ray H>0 already gives inclusion, and the distance supplies a strict uniform margin. No shared wall or hidden component is introduced.

## Reproducibility

code/exact_geometry_cost.js performs the final rational comparison using BigInt; logs/exact_geometry_cost_v1.json retains its exact integers. The inequality above, not a mesh distance computation, handles every surface point.

# Lemma A-G3: cumulative real control cost

## Statement

Interpret all saved geometry-node decimals in optimization_v1.json as exact real parameters. Their piecewise-linear interpolation has integrated maximum normal speeds less than6.989/k and8.233/k on the inner and outer walls respectively, and preserves Lemmas A-G1/A-G2.

## Proof

The box is convex and every stored node is inside it, so every interpolation segment remains in the box. At any differentiable time on a segment,

    ||d_t R_-||_infinity
       <=2.05 |a_dot|+6(|alpha_dot|+|beta_dot|+|delta_dot|).

The outer bound adds sum_(j=0)^4 |g_j_dot|. A radial parametrization has velocity R_dot omega/k. Its normal component is real, with absolute value at most|R_dot|/k, because |omega.nu|<=1. Integrating the inequalities along all segments replaces coefficient derivatives by their total variations. Exact decimal-rational arithmetic in code/exact_geometry_cost.js gives numerator698893191344822695500000000 and823207008814166206500000000 over denominator100000000000000000000000000 for the two dimensionless upper bounds. These are strictly below6.989 and8.233, respectively. This is geometry bookkeeping, not certification of the floating-point field.

The endpoint is a finite legal distinct pair because of the uniform gap. No limit of infinitely many controls or zero residual is established.

# Lemma A-P1: full actual source and nested matching interface

## Statement and dependencies

Let the materials satisfy Lemma A-G1/A-G2. The exact complete exterior sound-soft PDE and combined potential in REAL_PAIR_AND_FIELDS.md define the actual coefficient-one response. Its F vanishes identically if and only if the two full complex far fields agree.

Dependencies are smooth-boundary layer jump relations, compactness of the order-minus-one surface operators on smooth closed surfaces, constant-coefficient Helmholtz regularity/unique continuation, and the full outgoing spherical expansion. The complete source/operator conventions are those of Galkowski--Mueller--Spence, paper_id=GMS-hBEM, arXiv:1608.01035, Definition1.7 and equations(1.3)--(1.8). No high-frequency BEM error theorem from that paper is imported.

## Proof

For real k>0 an outgoing homogeneous zero-Dirichlet exterior field has zero imaginary Green flux at infinity. Its full far-field norm therefore vanishes. The complete outgoing spherical-harmonic expansion outside an enclosing sphere then has every coefficient zero, so the field vanishes there; constant-coefficient unique continuation propagates this throughout the connected exterior. This proves uniqueness without an interior-eigenvalue exception.

For the exact indirect combined potential s=(D-iS)phi at scaled k=1, its exterior trace is (I/2+K-iS)phi. This is Fredholm of index zero because S,K have order minus one on the smooth compact wall. If its trace is zero, exterior uniqueness makes its exterior potential zero. The jumps give interior trace s^-=-phi and interior normal derivative partial_nu s^-=-i phi=i s^-. The imaginary part of the interior Green identity forces the boundary norm of s^- to vanish. The jumps then give phi=0. Thus the complete boundary operator is injective and invertible. The right side is the actual -p, so s is its physical outgoing response. No freely specified density or auxiliary illumination enters. Smoothness follows from standard smooth-wall elliptic regularity. The same argument applies to the outer obstacle separately.

If F=0, restricting U_- to G_+ supplies zero data on every outer wall, the same p and an outgoing scattered remainder. Exterior uniqueness therefore gives U_-=U_+ in G_+ and hence equal full far fields. Conversely equal full complex far fields make s_--s_+ zero outside a large sphere by the same all-mode argument. Connectedness of G_+ and unique continuation give equality throughout G_+, so its trace implies F=0. U_- is evaluated only in its own fluid; U_+ is not continued into material. This equivalence gives no uniform estimate for small F.

## Limitations and first unsupported continuation

These lemmas do not prove the residuals in the numerical files are exact true-field bounds. The unsupported continuation would be to replace a whole-boundary/tail/solution-operator estimate by sampled MFS agreement. Consequently no controlled elimination of the whole actual second-phase residual or exact same-data endpoint follows.

Reproduce the algebra directly and use the source equations above; numerical reproduction is described in RESUME.md. The main target is not proved and no blueprint_verified.md is produced.
