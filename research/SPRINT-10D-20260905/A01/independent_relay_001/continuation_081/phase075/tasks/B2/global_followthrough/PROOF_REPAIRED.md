# Global flux follow-through after B4 — complete author derivation

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. Same original k,d and coefficient-one p=exp(ik x dot d). This is outside the accepted B4 packet and has not been submitted to a verifier. No B4 follow-through draft was read.

## 1. Exact antecedent and the question tested

Take ONE actual original smooth sound-soft obstacle D, connected exterior G, and actual total U=p+s. Suppose V is a bounded GLOBAL connected component of {x in G:U(x)!=0}. Use only B4's carrying conclusion U|V in H1_0(V), with the exact Dirichlet energy integral_V|grad U|^2=k^2 integral_V|U|^2. No smoothness or finite-perimeter hypothesis on boundary(V) is added. The question is whether including the whole outgoing exterior supplies a missing positive flux that excludes V.

Write h=partial_nu U on Gamma=boundary(D), where nu points from D into G. Define the real symmetric stress

 T_ab=Re(partial_a U partial_b conjugate(U))
       -(delta_ab/2)(|grad U|^2-k^2|U|^2).                         (1)

Direct differentiation gives div T=0 in G. At the actual sound-soft wall, tangential derivatives vanish and T nu=(1/2)nu|h|^2. Define T_D=1_G T, extended by zero into D. Thus

 div T_D=(1/2)nu |h|^2 delta_Gamma.                               (2)

The sign in (2) is positive because grad(1_G)=nu delta_Gamma.

## 2. Interface split valid even when the nodal boundary is rough

Set T_V=1_V T and T_rest=T_D-T_V. These are locally integrable tensors, T_V compactly supported. Define the distribution

 sigma_V=div T_V.

The COMPLETE distributional split is

 div T_V=sigma_V,
 div T_rest=(1/2)nu|h|^2 delta_Gamma-sigma_V.                       (3)

For every smooth compactly supported real vector field X,

 <sigma_V,X>=-integral_V T:grad X.                                (4)

No assertion that sigma_V is a surface measure, has a sign, or lives on finitely many regular walls is needed. Its support is contained in boundary(V), because the ordinary divergence is zero in V and the tensor is zero outside closure(V).

If a component of boundary(V) is smooth, its outward normal is n and q=partial_n U from V. On that piece the zero trace gives

 sigma_V=-(1/2)n|q|^2 delta_boundaryV.                            (5)

The exterior remainder has the OPPOSITE traction there. On a piece that is also a physical wall, n=-nu and q=-h; formula(3) handles the cancellation with the original physical term without duplicating or deleting it. At critical or irregular zero pieces (3)-(4), rather than (5), are the valid statements.

The linear Helmholtz sources have the same exact bookkeeping. Let U_D be U extended by zero inside D, f=U 1_V and g=U_D-f. Both are locally H1. With L=Delta+k^2,

 L U_D=h delta_Gamma,
 L f=zeta_V,
 L g=h delta_Gamma-zeta_V,                                       (6)

where zeta_V=Lf is a compact distribution supported on boundary(V). On a smooth nodal interface zeta_V=-q delta_boundaryV; there is no dipole because the trace is zero. Thus the two interface monopole layers in f and g are -q and +q. An argument treating g as homogeneous across this interface has deleted the required layer.

For a constant vector a, choose X=a near closure(V). Equation(4) yields <sigma_V,a>=0. For X=x near closure(V), use trace T=-(1/2)|grad U|^2+(3/2)k^2|U|^2 and the H1_0 energy to obtain

 <sigma_V,x>=-k^2 integral_V |U|^2.                               (7)

The exterior remainder carries the opposite +k^2 mass contribution in (3). This is an exact statement for the possibly rough GLOBAL component; it is not a smooth-shell surrogate.

## 3. Finite-radius exterior and the full incident contribution

For readability first suppose V has a smooth boundary disjoint from Gamma; equations(3)-(4) already give the general distributional version. Let R contain both D and V, W_R=(G intersect B_R) minus closure(V). For ANY smooth X,

 integral_S_R X dot T omega
  -(1/2)integral_Gamma (X dot nu)|h|^2
  -(1/2)integral_boundaryV (X dot n)|q|^2
       =integral_W_R T:grad X.                                  (8)

The complete interior identity is

 (1/2)integral_boundaryV (X dot n)|q|^2
       =integral_V T:grad X.                                    (9)

Adding (8) and (9) is precisely the global identity on G intersect B_R. Thus the nodal-interface term is not an extra force furnished by infinity; it is an internal traction, with equal opposite contribution on the two sides. For X=a constant, (9) has zero right side. For X=x, (9) is k^2 integral_V|U|^2, which is canceled by its occurrence in (8). Keeping the outside integral, neither case contradicts V.

The infinity input is the ACTUAL plane plus outgoing field. Normalize

 s(r omega)=exp(ikr)F(omega)/r+O(r^-2).

The translation flux limit, with all interference retained, is

 lim_R integral_S_R T[U]omega
   = k^2 integral_S2 omega |F|^2 -4pi k d Im F(d)
   = k^2 integral_S2 (omega-d)|F|^2.                              (10)

Here the full imaginary-flux identity supplies

 4pi Im F(d)=k integral_S2 |F|^2.                                (11)

For completeness, the pure-plane stress is k^2 d tensor d and its vector sphere flux integrates to zero. The pure outgoing stress contributes k^2 integral omega|F|^2. The leading cross flux is k^2 R Re integral_S2(d+omega)conjugate(F(omega))exp(ikR(omega dot d-1)). Integrating over latitudes twice by parts gives its limit -4pi k d Im F(d): the -d endpoint vanishes because d+omega=0 there, and the +d endpoint remains. More explicitly, for smooth a on S2, latitude averaging and two integrations by parts give integral a(omega)exp(it omega dot d)=2pi/(it)[exp(it)a(d)-exp(-it)a(-d)]+O(t^-2). Apply this to a=(d+omega)conjugate(F) after extracting exp(-it). The next outgoing terms have uniformly smooth angular amplitudes and their integrated errors are O(R^-1) by the same identity. The corresponding current cross flux is -4pi Im F(d), canceling the positive outgoing k integral|F|^2. These are the exact phase051 Section3 derivations and normalization; no new optical theorem is asserted.

Equations(8)-(10) give

 (1/2)integral_Gamma nu|h|^2
     =k^2 integral_S2(omega-d)|F|^2,                              (12)

because the vector nodal traction in (9) integrates to zero. The strictly positive longitudinal drag -d dot the right side is supplied by the ACTUAL obstacle source h. It does not force a positive separate drag for the interior nodal source q: q is not the response of V alone to the unit plane.

Dilation must be kept at finite R. The pure incident plane alone gives

 integral_S_R x dot T[p]omega=(4pi/3)k^2 R^3,
 integral_B_R trace T[p]=(4pi/3)k^2 R^3.                          (13)

Discarding the infinity term as if U were outgoing is therefore false. After any legitimate subtraction, (8)-(9) still retain the equal opposite nodal mass. Equality of exterior data does not identify or erase the separate interior dilation moment.

## 4. Exact phase-cut term, tested on a toroidal angular eigenfield

This is an AUXILIARY bounded Dirichlet model, not a physical exterior field. Let Q be a smooth disk in the (rho,z) half-plane with rho bounded away from zero, and let V_Q be its rotation around the z axis. For integer m!=0, take the positive first Dirichlet eigenfunction f on Q for the weighted operator

 -partial_rhorho f-rho^-1 partial_rho f-partial_zz f+(m^2/rho^2)f
       =lambda f,  f|boundaryQ=0.                               (14)

This elementary eigenfunction exists by minimizing integral_Q rho(|grad f|^2+m^2 f^2/rho^2) at fixed integral_Q rho f^2. The weights are smooth and bounded above/below on Q; compactness on a bounded smooth disk gives a minimizer. Replacing it by its absolute value does not increase the energy. The Euler equation, interior regularity and the strong maximum principle give f>0 in Q. Rescale all coordinates by sqrt(lambda)/k to obtain eigenvalue k^2. This scaling is only a local-model construction; no scattering normalization is claimed.

The exact toroidal field

 u(rho,phi,z)=f(rho,z)exp(i m phi)                               (15)

is zero-free inside V_Q, Dirichlet on its whole boundary, and solves Helmholtz. Its phase kinetic energy is strictly positive:

 E_phase=integral_V_Q |u|^2 |grad(m phi)|^2
         =2pi m^2 integral_Q f^2/rho >0.                         (16)

Yet the full Dirichlet energy identity is exactly

 2pi integral_Q rho |grad f|^2 + E_phase
       =2pi k^2 integral_Q rho f^2.                              (17)

The positive term (16) does not violate (17). Dilation and translation identities (9) also hold. For the angular Killing field X=(-y,x,0), grad X is antisymmetric, T is symmetric, and T:grad X=0. The toroidal wall normal has no angular component, so its boundary torque integrand is zero too. Nonzero phase circulation creates no positive stress torque of this type. A further repair uses the globally defined vector X=grad(theta)=m e_phi/rho instead of the multivalued scalar theta. This also fails to produce a positive integrand on the exact toroidal mode: in the orthonormal cylindrical frame, Hess(theta) has only H_rho,phi=H_phi,rho=-m/rho^2, while T_rho,phi=T_z,phi=0 because amplitude derivatives are real multiples of exp(im phi) and the angular derivative is an imaginary multiple. Consequently T:grad X=0, and X dot n=0 on the axisymmetric wall, although E_phase>0. This test does not assume a global scalar lift.

More sharply, cut the solid torus at phi=0 and use theta=m phi on 0<phi<2pi. Put J=Im(conjugate(u)grad u)=m f^2 e_phi/rho. Integration of div(theta J)=|u|^2|grad theta|^2 gives

 E_phase=(theta(2pi)-theta(0)) integral_Q J dot e_phi d rho dz
         =(2pi m)(m integral_Q f^2/rho).                         (18)

The physical zero wall contributes zero current; the two CUT faces contribute the entire strictly positive phase energy. Deleting these faces would incorrectly prove E_phase=0. An arctangent test has the corresponding nonzero jump [atan(theta)] times J dot n; making the test bounded does not make it single-valued across the cut.

This is a concrete failure of the proposed phase-energy sign proof. It is not a physical construction and does not show that such a torus is a bounded GLOBAL component of an actual plane-wave scattering field.

## 5. Hostile test against the actual physical vortex history

I read the exact phase013 SV.md statement, PV.md carrying derivation (including the previously truncated Section7 separately), the executable-certificate text/output, and actual respv.json. The scoped historical theorem is for ONE actual obstacle

 D=B_(5/k)(-8d/k) union B_(5/k)(8d/k),

with the original unit plane and both full zero walls. Its certified meridian zero lies in the square of radius10^-8 about

 rho*=4.089043275649315229992524701965789895189393151275747134924055223770830455631288570485508031094398297,
 z*=-2.330427025184323687983878041570900722182407298696230832991261862931525703328989511104505196598260526,

in coordinates x=(rho e+z d)/k. The complete-field winding is+1, the meridian real Jacobian determinant is positive, and the zero is regular and unique there. The full infinite operator complement was bounded; the actual response reported no errors or gaps. This is not a new verification, nor a bounded nodal-domain claim.

There is also a direct sign consequence relevant to the present flux attack. At the actual regular meridian zero (rho0,z0), in dimensionless coordinates,

 partial_rho J_z
   =Im(conjugate(partial_rho U)partial_z U)
   =det D_(rho,z)(Re U,Im U)>0.                                 (19)

The terms containing U vanish at the zero. Hence J dot d has opposite signs at sufficiently small positive and negative rho displacements from that zero (scaling contributes only positive factors). This is an ACTUAL fixed-plane/outgoing backflow test, not arbitrary choice of an eigenfield phase. Thus radiation and the coefficient-one plane do not restore pointwise positivity of J dot d, and they do not justify omitting phase cuts. The same certificate says the local zero set is a regular circle, not a two-dimensional wall; it does not itself separate off a bounded GLOBAL nonzero component.

## 6. REPAIRED complete-boundary compatibility and the first remaining arrow

This section supersedes Section6 of the preserved PROOF.md. The old phrase "a smooth closed nodal interface Sigma wholly in G" was insufficient for its Sigma-only representation: a closed OUTER interface can surround the original solid D, leaving physical-wall sources in the region. Independent review identified this author-side scope error. No verifier-service rejection occurred, and accepted B4/native A-C statements are unaffected.

### 6.1 Sigma-only formula: its exact additional assumptions

For the following surface formula assume ALL of:

- V is bounded with smooth ENTIRE boundary Sigma=boundary(V);
- closure(V) is a compact subset of the actual exterior G;
- U solves Helmholtz on a neighborhood of closure(V) and has zero trace on Sigma;
- n is the outward normal of V and q=partial_n U on ALL of Sigma.

The complete Green representation, with L Phi_k=-delta, is then

 f=U 1_V = integral_Sigma Phi_k(x,y)q(y)dS_y.                    (20a)

Its distributional source is Lf=-q delta_Sigma. Since f is zero outside closure(V), the complete Sigma layer is nonradiating:

 integral_Sigma q(y)exp(-ik hatx dot y)dS_y=0 for every hatx.     (21a)

No physical wall is present in boundary(V) under closure(V) subset G. Requiring only Sigma subset G would NOT guarantee this. If the boundary has several components, Sigma here means their COMPLETE union, not just an outer component.

### 6.2 Full formula when V abuts or surrounds the original obstacle

For this second surface display assume the ENTIRE boundary of V consists of smooth boundary components partitioned as

 boundary(V)=Sigma union Gamma_V,
 Sigma subset G, Gamma_V subset Gamma=boundary(D),

with no omitted nodal or physical-wall pieces. Let n be the outward normal of V on every component. Write q=partial_n U on Sigma, and retain h=partial_nu U on Gamma_V, with nu pointing out of D into G. Since V is on the exterior side of the physical wall,

 n=-nu and partial_n U=-h on Gamma_V.

Green's formula on the COMPLETE boundary therefore gives

 f=U 1_V
   = integral_Sigma Phi_k q - integral_Gamma_V Phi_k h,           (20b)
 Lf=-q delta_Sigma+h delta_Gamma_V.                              (20c)

The MINUS sign before the physical-wall layer in (20b) is essential; applying L Phi_k=-delta gives the PLUS physical-wall source in (20c). At infinity compact support of f yields only the full signed cancellation

 integral_Sigma q(y)exp(-ik hatx dot y)dS_y
   -integral_Gamma_V h(y)exp(-ik hatx dot y)dS_y=0                (21b)

for every observation direction. Neither summand is separately asserted to vanish. If an outer Sigma encloses the original D and V is the complete region between these walls, Gamma_V is the whole relevant original wall and MUST remain. Any additional inner nodal boundary belongs in Sigma as well. An outer-surface formula alone cannot represent this region.

The surface decomposition above is explicitly scoped to the stated complete smooth boundary. For the arbitrary B4 component, including partial wall contacts, irregular nodal boundaries or unproved surface-trace regularity, use only the already valid compact distribution zeta_V=Lf and equation(6):

 Lg=h delta_Gamma-zeta_V.

That formula already retains every old-wall contribution and requires no Sigma-only shortcut. The rough stress split (3)-(4) and its mass identity (7) are unchanged.

### 6.3 Acceptance limits after repair

The needed compatibility is the ENTIRE interior Cauchy data matching the outside actual field for the SAME plane and original obstacle. In the separated case6.1, the complete nodal normal layer is individually nonradiating. In the wall-contact/surrounding case6.2, only the complete signed combination in (20b) is nonradiating. This does not identify either density with the scattering density of the isolated new component under the plane. All original walls and their outgoing responses remain in the problem.

The unchanged stress and phase tests establish the exact missing terms in the tested contradictions; they do not show that every future stress or PDE argument must fail. No bounded physical component, second admissible wall, or original same-data pair has been constructed.

One first open arrow: exclude or realize the COMPLETE interior/exterior Cauchy matching, retaining every original physical-wall source, for a bounded GLOBAL zero-free Dirichlet eigencomponent of an actual fixed-plane total field. Original alternatives A/B remain unresolved.
