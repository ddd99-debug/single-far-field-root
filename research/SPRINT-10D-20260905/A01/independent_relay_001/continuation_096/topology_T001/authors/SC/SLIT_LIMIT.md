# Removed-slot limit: full cap accounting, strong H1, and central holomorphic tails

This is part of the SC author's cut-ring candidate, not an independent review.
All notation and the complete physical operator are as in PROOF.md.

## 1. The changing geometry and the exact cap estimate

Keep A>h>h0>0 fixed. Let 0<epsilon<pi A/2 and now choose BOTH

    ell_epsilon=pi A-epsilon, sigma_epsilon=epsilon.

Write D_epsilon for the same rounded-rim, flat-cap material. It is a smooth
ball at every positive epsilon. Its full reference torus is

    T={ (rho,phi,z): (rho-A)²+z²<h² }.

The two flat cap disks keep the positive radius h0. The rounded transition
length shrinks with epsilon. This last requirement is necessary: sending the
gap to zero while keeping sigma fixed leaves a finite indentation and is not
the limit proved here.

In the straight coordinates of PROOF.md,

    psi_epsilon(s)=E(2-(pi A-|s|)/epsilon)/E(1).

For fixed |s|<pi A it decreases to zero as epsilon decreases. Therefore
D_epsilon increases as epsilon decreases, and its union is T minus the
meridional disk at azimuth pi. This disk has zero 3D Lebesgue measure.
It has positive capacity, but it is situated INSIDE the limiting material,
not added across an old fluid region.

For q=u²+v²<h² let
tau(q)=E^{-1}(E(1)[1-chi(q)]). Here 0<tau<=1, and tau=1 for q<=h0².
The material endpoint on that circular fiber is

    s_*(q)=pi A-epsilon[2-tau(q)].

Thus the fluid slit in T has angular length
2epsilon[2-tau(q)]/A, between 2epsilon/A and 4epsilon/A.
Its physical arc length is at most

    L_epsilon=4epsilon(A+h)/A.

Let U_epsilon be the ACTUAL total field for p=exp(ikz), zero-extended into
D_epsilon. On each such fluid interval its endpoint traces vanish, including
where the endpoints are on a rounded rim rather than the flat cap disk.
The one-dimensional Dirichlet Poincare inequality in physical arc length,
followed by integration over (u,v), gives the exact estimate

    ||U_epsilon||_{L²(T\D_epsilon)}
       <= [4epsilon(A+h)/(pi A)]
             ||grad U_epsilon||_{L²(T\D_epsilon)}.             (1.1)

The cylindrical volume factor rho is constant along each fiber, so it does
not change the inequality. The angular derivative term used in the right
side is |rho^{-1}partial_phi U|² and is at most the full gradient norm.
This is an all-mode estimate for the actual fluid slit. It uses both true
zero walls and does not replace them by a screen or ignore cap densities.

## 2. A fixed-domain variational formulation with the exact outgoing boundary

Choose B>A+h+1/k, and put H=H¹(B_B). Total fields are zero-extended into their
own material. Define the closed subspaces

    V_epsilon={v in H: v=0 a.e. on D_epsilon},
    V_T={v in H: v=0 a.e. on T}.

For the smooth domains these are exactly the zero-trace energy spaces on
the material boundary, with no condition imposed on the outer sphere.

Let Lambda_k be the outgoing Dirichlet-to-Neumann map at |x|=B, using the
radial outward normal. In an orthonormal spherical-harmonic basis it is

    Lambda_k Y_lm =
       k h_l^(1)'(kB)/h_l^(1)(kB) Y_lm, all l>=0, |m|<=l.
    Lambda_0 Y_lm=-(l+1)/B Y_lm.                               (2.1)

All positive real k are allowed: h_l^(1)=j_l+i y_l has no positive real
zero, by the Wronskian of j_l,y_l. The fixed-argument large-l formula is

    k h_l^(1)'(kB)/h_l^(1)(kB)
       =-(l+1)/B+O(1/(l+1)).

For example it follows by differentiating the dominant fixed-argument
expansion
h_l^(1)(z)=-i(2l-1)!! z^{-l-1}
[1+z²/(2(2l-1))+O(l^-2)], with the exponentially smaller j_l term included
in the error for fixed positive z. Thus Lambda_k-Lambda_0 is compact from
H^{1/2}(S_B) to H^{-1/2}(S_B): truncating its harmonic multiplier has operator
norm tending to zero. This exact spherical DtN formula and its compactness
argument are also in the proof of Kirsch 1993, Theorem 2.1, equation (2.7)
and its following paragraph (paper_id=Kirsch_1993_domain_derivative;
arXiv id not used). The paper was downloaded and the full proof read.
No shape-derivative conclusion is required here.

On the FIXED H define

    a(u,v)=integral_{B_B}(grad u.grad conjugate(v)-k²u conjugate(v))
                 -<Lambda_k gamma u,gamma v>,
    g(v)=<partial_n p-Lambda_k gamma p,gamma v>.                (2.2)

For every epsilon, and for T, the actual total field satisfies

    a(U_epsilon,v)=g(v) for every v in V_epsilon.               (2.3)

There is no artificial port across material. The outer sphere is wholly fluid
and its exact outgoing map is available at every k. The original plane appears
in g, rather than being replaced by zero. Equation (2.3) is equivalent to the
full PDE and radiation condition by exterior spherical continuation.

## 3. Exact convergence of the energy spaces

If epsilon_n->0 and v_n in V_epsilon_n converges weakly in H to v, then for
each delta>0, eventually D_epsilon_n contains D_delta. Hence v=0 a.e. in every
D_delta, and therefore v=0 a.e. in their union. The missing disk is null in
volume, so v=0 a.e. in all of T. Thus v belongs to V_T.

Conversely every v in V_T belongs to every V_epsilon, so the constant
sequence is an exact strong recovery sequence.

These two statements prove the required Mosco convergence directly in the
zero-extended Dirichlet energy space. No result about varying Neumann spaces
is substituted for it. In particular the omitted meridional disk cannot
support a surviving H¹ fluid mode: an H¹ function that is zero a.e. throughout
the open torus is the zero H¹ class there, including its interior traces.

## 4. Uniform solvability and STRONG H1 convergence

Decompose a=a_0+b where

    a_0(u,v)=integral(grad u.grad conjugate(v)+u conjugate(v))
                   -<Lambda_0 gamma u,gamma v>,
    b(u,v)=-(k²+1)integral u conjugate(v)
                   -<(Lambda_k-Lambda_0)gamma u,gamma v>.

a_0 is Hermitian and coercive on H, with a_0(u,u)>=||u||_{H¹}².
b defines a compact operator H->H*: the volume term uses Rellich compact
embedding on the fixed ball, and the boundary term uses the compact
multiplier just established. These constants do NOT use uniform curvature
or uniform Lipschitz charts at the shrinking cap rims.

The restricted form on V_T has zero kernel: its homogeneous solution extends
by Lambda_k to an outgoing exterior solution with zero torus trace; exterior
Dirichlet uniqueness makes it zero. The same holds at every positive epsilon.
Each restriction is coercive plus compact, hence Fredholm of index zero.

We prove uniform inverse bounds as epsilon->0. Otherwise there would be
epsilon_n->0 and v_n in V_epsilon_n with ||v_n||_H=1 but

    sup_{w in V_epsilon_n, ||w||_H=1}|a(v_n,w)| -> 0.

Take a weakly convergent subsequence v_n->v. Section 3 gives v in V_T.
Every w in V_T belongs to V_epsilon_n, so a(v,w)=0 for every such w.
Torus uniqueness yields v=0. Compactness of b gives b(v_n,v_n)->0, and the
displayed small residual gives a(v_n,v_n)->0. Consequently a_0(v_n,v_n)->0,
contradicting ||v_n||=1. This proves the uniform bound.

Therefore the physical U_epsilon in (2.3) are uniformly bounded in H.
Every weak limit is U_T by Section 3, testing with V_T, and uniqueness.
For strong convergence put w_epsilon=U_epsilon-U_T. Since V_T is contained
in V_epsilon, w_epsilon belongs to V_epsilon. It converges weakly to zero, and

    a(w_epsilon,w_epsilon)
       =g(w_epsilon)-a(U_T,w_epsilon) -> 0.

Also b(w_epsilon,w_epsilon)->0 by compactness. Coercivity of a_0 then proves

    || zero_extension(U_epsilon)-zero_extension(U_T) ||
                                     _{H¹(B_B)} -> 0.         (4.1)

This includes the slit-gradient energy: the zero extension of U_T vanishes
inside T, so the energy of U_epsilon in the entire slit tends to zero.
Equation (1.1) additionally gives an O(epsilon) bound for its L² norm from
the uniform H¹ bound. No quantitative H¹ convergence rate is asserted.

The proof works on any larger containing ball; outgoing continuation outside
it gives the usual H¹_local convergence on all bounded regions.
On a fixed exterior sphere, the scattered-field difference has Dirichlet
coefficients g_lm tending to zero in H^{1/2}. Its far-field coefficients are

    (f_epsilon-f_T)_lm =
       (4pi/k)(-i)^{l+1} g_lm/h_l^(1)(kB).

The factorial fixed-argument decay of 1/h_l^(1)(kB) shows convergence of the
complete far fields in every fixed C^j(S²) norm. All l,m are included.

## 5. Central holomorphic convergence and complete Taylor tails

Fix b<A-h and take a thin fixed annulus around the real sphere S_b that is
still disjoint from T. Let v_epsilon=s_epsilon-s_T. Equation (4.1) and
interior elliptic estimates give convergence to zero of both Cauchy traces
of v_epsilon on S_b, in particular in L².

For a complex vector z with Hermitian norm |z|<=L<b/4 and real |y|=b,

    |(z-y).(z-y)-b²| <= 2bL+L² < b².

The dot product here is BILINEAR. Thus one common square-root branch,
positive on the real sphere-center value, defines the holomorphic kernels
Phi_k(z,y) and partial_{n_y}Phi_k(z,y) throughout this complex ball,
uniformly in y. Green's formula gives

    v_epsilon(z)=integral_{S_b}
       [Phi_k(z,y) partial_n v_epsilon(y)
          -partial_{n_y}Phi_k(z,y) v_epsilon(y)]dS_y.

Consequently, with a fixed constant independent of epsilon,

    sup_{|z|<=L}|v_epsilon(z)|
       <= C_{k,b,L}(||v_epsilon||_{L²(S_b)}
                       +||partial_n v_epsilon||_{L²(S_b)})
       ->0.                                                   (5.1)

Cauchy estimates give every fixed derivative on a smaller complex compact.
This is actual holomorphic central control, not only real-axis or finite-mode
agreement.

For a fully explicit coefficient norm, choose 0<r1<r2 with sqrt(3)r2<L,
and write v_epsilon(z)=sum_{alpha in N³} c_{alpha,epsilon} z^alpha.
Put M_epsilon=sup_{|z_j|<=r2}|v_epsilon(z)| and q=r1/r2. Then

    |c_{alpha,epsilon}| <= M_epsilon r2^{-|alpha|},
    sum_alpha |c_{alpha,epsilon}| r1^{|alpha|}
                    <= M_epsilon/(1-q)^3 ->0.                 (5.2)

For any q<q'<1, the COMPLETE tail obeys

    sum_{|alpha|>N}|c_{alpha,epsilon}|r1^{|alpha|}
       <= M_epsilon (q/q')^{N+1}/(1-q')^3.                    (5.3)

The multinomial count at total degree n is binomial(n+2,2); summing its
generating series proves these inequalities. Cartesian coefficients include
every azimuthal and polar mode; no m=0 restriction is hidden in this norm.

Because the full torus is axisymmetric and the incidence is axial, its
physical field is axisymmetric by exterior uniqueness. Thus (5.1)--(5.3)
also show that all nonaxisymmetric response tends to zero in these norms.
They do NOT make it exactly zero at any finite epsilon, as PROOF.md proves.

## 6. Fixed finite devices and genuine local-load feedback

The space proof applies unchanged to any fixed finite disjoint union of
such tori with simultaneous cuts, because the cut materials increase to the
torus union except for finitely many null-volume meridional disks.
All multiple scattering interactions remain in the one physical variational
problem. Each cut component is a ball; their disjoint union is NOT claimed
to be a connected SC material. Adding connections is a separate obligation.

There is also a useful fixed-geometry load extension. Let q solve Helmholtz
in a fixed open neighborhood of the reference torus (or the torus union).
Choose a smooth compactly supported cutoff chi_0 equal to one near that
material and supported inside that neighborhood. If s_epsilon[q] is the
outgoing correction with trace -q on all cut walls, then

    Z_epsilon=s_epsilon[q]+chi_0 q

has zero trace on all walls and satisfies on the fixed ball

    (Delta+k²)Z_epsilon=(Delta+k²)(chi_0 q),

with exact homogeneous outgoing condition at the outer sphere. The volume
forcing is supported away from all materials and is fixed for each q.
The same variational proof therefore yields strong H¹ and central holomorphic
convergence of s_epsilon[q] to s_T[q].

The inverse operators are uniformly bounded and converge strongly for every
fixed forcing in H*. Hence convergence is uniform on COMPACT subsets of H*
(by a finite-net argument). For example, a bounded set of actual outgoing
Cauchy data on a fixed central sphere, strictly separated from the remote
tori, maps by its smooth Green kernels to a relatively compact set of local
q and cutoff forcings near the tori. This supplies uniform cut-versus-torus
feedback convergence for that explicitly bounded fixed-sphere data class,
including all its nonaxisymmetric modes. It is a comparison with the actual
torus feedback, not a claim that feedback is small in absolute size.

No uniformity over changing obstacle geometry is inferred from this
fixed-geometry result. Parameter-dependent torus positions or junctions
would need an additional uniform argument.

## 7. Scoped limit theorem and what it does not deliver

For the actual D_epsilon above, under the original coefficient-one plane:

- both cap disks and both shrinking rounded rims are present at every
  positive epsilon, and (1.1) holds;
- the zero-extended total fields converge strongly in H¹ on every fixed
  containing ball to the actual full-torus solution;
- the entire far fields converge in every fixed smooth norm;
- on a fixed central complex ball satisfying the stated separation, the
  holomorphic fields, fixed derivatives, and all Taylor tails converge;
- every positive epsilon still has infinitely many nonzero azimuthal orders.

This removes a proposed "persistent added screen" obstruction for this
REMOVED FLUID SLOT geometry. It does not remove the true cap conditions at
finite width. It also does not construct an exact same-data pair or connect
the illumination components to a central material.

First open arrow remains the finite-positive-geometry full nonaxisymmetric
matching/return construction. Convergence alone cannot supply that arrow.

