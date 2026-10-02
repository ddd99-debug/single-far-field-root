# SC author statement: a finite capped cut-ring obstruction

Author branch: author_SC_near_ball (retained native branch ID after the user's redirect).
RH_MODE=RETHLAS_ONLY. Requested/configured gpt-6-astra / ultra; fork none.
CB=UNRESOLVED. SC=UNRESOLVED. This is a scoped author candidate, not independent acceptance.

## The actual finite material

Fix the original k>0 and d in S². Choose orthonormal e1,e2,d and use coordinates
x=x1 e1+x2 e2+z d. The incident field is exactly p(x)=exp(ikz), coefficient one.

Put E(t)=0 for t<=0 and E(t)=exp(-1/t) for t>0. Choose
A>h>h0>0, sigma>0, and sigma<ell<pi A. Define

    psi_ell(s)=E((|s|-ell+sigma)/sigma)/E(1),
    chi(q)=E((q-h0²)/(h²-h0²))/E(1),
    K_ell={(s,u,v): psi_ell(s)+chi(u²+v²)<1},
    X(s,u,v)=(A+u)[cos(s/A)e1+sin(s/A)e2]+v d,
    D_ell=X(K_ell).

The absolute value in psi causes no loss of smoothness because psi vanishes in
a neighborhood of s=0. This is a C-shaped solid ring with two actual flat cap
disks, smoothly rounded cap rims, and a retained circular tube side wall.
Its whole boundary is C∞ and one-sided; no zero-thickness part is included.
The cap disks have radius h0; the tube radius is h.

One completely specified pair is

    A=10/k, h=sigma=1/(10k), h0=1/(20k),
    ell_long=5 pi A/6, ell_short=2 pi A/3.

Every length is finite and strictly positive. The materials are different:
A[cos(3pi/4)e1+sin(3pi/4)e2] belongs to the long one and not the closure
of the short one. Both are diffeomorphic to a ball and have connected exterior.

## Carrying theorem

For every fixed k,d and every fixed A,h,h0,sigma as above:

1. Each D_ell is a legitimate SC material (indeed a smooth embedded 3-ball),
   has connected whole boundary and connected exterior.

2. For the exact coefficient-one incident plane, let U_ell=p+s_ell be its
   unique sound-soft total field, with s_ell outgoing on its entire exterior,
   and normalize
   s_ell(r theta)=exp(ikr) f_ell(theta)/(4pi r)+O(r^-2).
   Then ell -> f_ell is injective on (sigma,pi A).
   This is an exact statement about the complete complex far field, with
   no smallness restriction on kA or on |ell1-ell2|.

3. For every such ell the far field has infinitely many nonzero azimuthal
   orders about d. More exactly, for every integer M>=0,

       || L A_M(L) f_ell ||_{L²(S²)} > 0,

   where L=partial_phi and
   A_M(L)=product_{n=1}^M (I+L²/n²), with A_0=I.
   Thus neither exact axisymmetric local illumination nor any exact finite
   azimuthal enlargement can represent this physical device.

4. The full response is the unprojected combined-layer inverse in PROOF.md,
   with the same prescribed p on the side wall, both cap disks, and both
   rounded rims. The formula there specifies every azimuthal coefficient and
   all interactions. No density, phase load, finite-mode truncation, interior
   nonresonance condition, or ordinary interior DtN inverse is prescribed.

## Separate completed limit addendum (not a cap-theorem dependency)

In the separate shrinking-slot family ell_epsilon=pi A-epsilon,
   sigma_epsilon=epsilon, with A,h,h0 fixed, the zero-extended total fields
   converge strongly in H1 on every fixed containing ball to the physical
   full-torus total field. The complete far fields converge in every fixed
   smooth norm. Central holomorphic fields and complete Cartesian Taylor
   tails converge under the explicit separation in SLIT_LIMIT.md. In the
   actual fluid slit,

       ||U_epsilon||_L2 <= [4epsilon(A+h)/(pi A)] ||grad U_epsilon||_L2.

   Every positive epsilon retains both genuine caps and all its nonzero
   angular tails. The complete proof, including the original-plane forcing,
   uniform fixed-domain inverse, and compact-load feedback extension, is in
   SLIT_LIMIT.md. This is not an exact finite-width same-data construction.
   The finite-cap theorem in items 1--4 and PROOF.md is independent of this
   addendum; it may be submitted for fresh verification without the addendum.

## Precise scope

The first two assertions constitute a strict physical obstruction for this
named finite genus-zero family. The third is a strict obstruction to migrating
an axisymmetric or finite-azimuth illumination/return mechanism to this device
without a new infinite-mode construction.

These statements are NOT uniqueness for all SC or CB materials. They do NOT
exclude two differently retuned devices with curved caps, additional shielding
material, different orientations or complete nonaxisymmetric common fields.
They give no uniform positive lower bound on far-field tails as a gap shrinks.
A small numerical tail is compatible with every exact assertion above.

## Dependencies and first open arrow

The argument uses elementary geometry, smooth boundary trace regularity,
the standard combined-potential jump identities, exterior Dirichlet
uniqueness, Rellich's lemma, and constant-coefficient Cauchy uniqueness.
The PDE implications used in the proof are spelled out, including their domains.

The reflection background is Hu–Liu, WIAS preprint 1952 (2014), Lemma 3.1;
the full relevant statement and the actual locally used proof are recorded
in PROOF.md. Its point-source uniqueness theorem is not imported.
No C095 theorem, verdict or degree calculation is a premise.

First open arrow for continuing the proposed SC matching route:
**construct a full infinite-azimuth central matching/return mechanism for the
actual capped device and the original unit plane.**

The original complete SC/CB targets remain unresolved.


# Additional complete scoped limit statement L

For the same explicit family, fix A>h>h0>0, choose 0<ε<πA/2, and set ℓε=πA−ε, σε=ε. Let T={(ρ−A)²+z²<h²} be the full solid torus. Under the same original coefficient-one axial plane, the actual zero-extended total fields converge strongly in H¹ on every fixed containing ball to the actual torus field as ε↓0. The entire far fields converge in every fixed C^j norm. In the physical fluid slot inside T, ||Uε||L²≤4ε(A+h)/(πA)||∇Uε||L². On a fixed central complex ball |z|≤L<b/4 with b<A−h, the holomorphic field difference tends uniformly to zero. For polydisc radii 0<r1<r2, sqrt(3)r2<L, writing q=r1/r2 and Mε=sup|zj|≤r2 |sε−sT|, its Cartesian Taylor coefficients satisfy Σα|cα,ε|r1^|α|≤Mε/(1−q)^3 and Σ|α|>N|cα,ε|r1^|α|≤Mε(q/q′)^(N+1)/(1−q′)^3 for q<q′<1. The full positive-width fields nevertheless have the strict infinite-azimuth property in the finite-cap theorem. The fixed-domain uniform-inverse proof also gives uniform convergence on compact sets of fixed load functionals and on the separated fixed-central-sphere bounded-data class described in the proof; it does not give uniformity over moving geometries or any connected multi-device material. No exact same-data pair or central matching theorem is asserted.
