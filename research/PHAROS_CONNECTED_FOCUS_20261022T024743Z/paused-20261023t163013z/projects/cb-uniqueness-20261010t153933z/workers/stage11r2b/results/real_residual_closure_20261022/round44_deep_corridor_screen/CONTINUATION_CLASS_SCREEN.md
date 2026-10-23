# R44 continuation and operational-class screen

Status: bounded probe, INCOMPLETE_AT_ACTUAL_DEEP_CONTINUATION.
No new continuation domain, physical family, H instance or accepted theorem.
S/P contains a separate AUTHOR spectral screen; it is not a new predecessor.

## 1. What the existing certificate actually says

Native be009316fe50f7a8, proof section 1, supplies a qualitative complete
inward analytic collar of the actual U_B of width epsilon_B>0. It fixes
delta=min(epsilon_B/4,1/(2k)) and b_initial=8/k-delta. The number epsilon_B
has no certified numerical lower bound. Its existence does not imply
epsilon_B>13/(4k), or even a specified moderately sized fraction of 1/k.
The source norm/complex collar in be009 is built only after this choice.

The current R41/N54 interval has b_z=b_initial-z, with
0<=z<=z_f=(delta+r_V)/2<delta. Here the original fixed closed ball V has
center on Gamma_b_initial, radius r_V<delta and |W|>=m_V>0 there.
Consequently

 w_z=8/k-b_z=delta+z<2delta<=epsilon_B/2,
 w_z<1/k, b_z>7/k.                                      (C1)

Three distinct mechanisms occur:

* Geometry: on b_z<s<8/k the toroidal Jacobian is s(32/k+s cos(theta)).
  Its minimum/maximum ratio is at least 21/40. The full Rayleigh bound is
  lambda_1>= (21/40)pi²/w_z²>k². This holds for ALL shell modes; it concerns
  B\closure C_bz, not the resonant cavity/channel fluid of the actual D.
* Continuation: (C1) lies within the already paid epsilon_B collar, with
  reserve. This is the actual original U_B, not an arbitrary Helmholtz germ
  and not physical fluid for B on its interior side.
* Retained wall: the finite construction leaves an open exposed analytic
  torus patch. Equal far fields would identify U_D with W on G_Cbz, force
  g_z=W|Gamma_bz to vanish on that patch, then on the entire analytic torus.
  The shell bound excludes that. N54 P9 reconstructs this at AUTHOR scope.
  It also treats a small full-wall tube only with BOTH a trace margin and
  access to the correct fluid branch. It proves no numerical master-X floor.

Accepted be009 pays the shallow field and shell ingredients. R41/N54's
whole new class screens remain author arguments; they were read as such.
R44 reproduces the logical use of the ingredients rather than promoting
those author records. The printed range b>7/k is a sufficient geometric
range used there, not a claimed maximal nonresonant range. The whole
epsilon_B collar may be wider, but its usable numerical depth is unknown.

## 2. A concrete deep target and what would count as leaving the screen

Take b_deep=19/(4k), and the proposed full interval
[b_deep,b_initial]. The original K0 fits with clearance greater than 1/(28k).
All housings remain inside |x|<40/k; the master X/Y_plus and the 44/k motion
restriction are unchanged. Their gap to B is at least delta.

This target crosses an ACTUAL spectral barrier: the Rayleigh test in S/P
gives lambda_1(b_deep)<k². In fact lambda_1 already crosses at a unique
beta_res/k between 243/(50k) and 5/k. Thus this choice is stronger than
merely losing the old sufficient lower bound. No root follows.

It also moves the WHOLE housing, and every material contained in it,
off the original V: since S is 1-Lipschitz, for x in V
S(x)>=b_initial-r_V>7/k. For y in closure C_b_deep, S(y)<=19/(4k).
Hence dist(V,closure C_b_deep)>9/(4k). This is a full-material clearance,
not motion of a marked point. It uses the original V, not a thinned witness.

Neither comparison establishes departure from every root-excluded class.
The AUTHOR S/P screen shows why the distinction matters: even AFTER the
true first spectral crossing, the complete sealed tori remain separated
for b>=243/(50k). With independently paid continuation, their retained
open torus patches remain excluded too. At b_deep, no vanishing trace or
usable full-wall class has been established.

The exact operational test has two parts. A new path must carry its whole
wall outside the specified old witness region, with the correct common
fluid access; and its independently declared permitted continuation class
must not be only a union of retained-torus families on which the same
nonzero analytic-trace proof applies. Continuing to smaller parallel tori
does not itself satisfy the second test. A meaningful wider class can
move every obstructing housing patch through ordinary whole-wall motion,
with its own continuation/source budget. No exact root or universally
invariant infinite iteration is demanded before a finite component or
first H; the issue is not to declare an already excluded operational class
to be the complete permitted class.

## 3. The actual field extension that is missing

A concrete sufficient DOMAIN INPUT for reconsideration would be a
single-valued solution W of (Delta+k²)W=0 on

 G_C_(b_deep-1/(100k)),                                  (C2)

equal to U_B on G_B, with finite fixed-order bounds on a common neighborhood
of every Gamma_b, b in [b_deep,b_initial]. The extra 1/(100k) is a specified
positive common wall reserve; it remains below the printed cavity margin.
Any equivalent connected common domain covering the whole corridor and
the necessary neighborhoods would work. This is an unproved requested
input, not a theorem obtained by assuming the desired conclusion.

The boundary jet must be the actual one:

 W|Gamma_B=0, partial_nu W|Gamma_B=q_B,
 q_B=partial_nu p-Lambda_B(p|Gamma_B).                    (C3)

Native edce6d1507222d53 gives the exact complete representation
U_B=p-S_B q_B in G_B and S_B q_B=p in B. Thus simply evaluating that SAME
real-surface layer inside B gives ZERO, with the conormal jump at Gamma_B;
it is not the analytic continuation. The missing cancellation/continuation
cannot be supplied by an arbitrary density, a finite truncation, or a
formal Taylor series at one wall point.

No actual interior singularity of this original U_B was located. The
negative assessment is failure to obtain (C2), not a claim it is false.

## 4. The exact representation and reflection attempts

Weston 1958/1960 supplies ring-radiating Helmholtz wave-function machinery.
The retrieved introduction and conclusion distinguish completeness from
the nonorthogonal boundary matching problem. The full Weston PDFs were
not accessible in this session, so no unread convergence result is being
ruled out or invoked. A proposed expansion still needs actual coefficients
linked to (C3), and convergence of the WHOLE matched series and derivatives
through (C2). Individual basis singularities do not locate the singularities
of that sum. The focal ring for B has radius 8sqrt(15)/k; constant toroidal
coordinate leaves keep major²-minus-minor² fixed. The C_b here keep major
radius 32/k fixed, so they are not that confocal coordinate family.

The KIT 2023 skeleton construction is an exterior representation. Its
branch condition is |x-center|>|source-center| for each surface source.
Placing centers on the core circle of this torus gives source distance
8/k, whereas a point on a deeper parallel housing can have distance b<8/k.
The construction therefore does not certify this interior corridor. It
does not claim the physical field's singularities all lie on the skeleton.

There is a more focused possible route, but it was not completed. Write
the actual axisymmetric field in dimensionless meridian variables as u.
With v=sqrt(rho)u, X=rho-32, Y=z, the exact reduced equation is

 v_XX+v_YY+[1+1/(4(32+X)²)]v=0, X²+Y²>64.              (C4)

This is NOT the two-dimensional constant-coefficient Helmholtz equation.
In characteristic variables zeta=X+iY, eta=X-iY its lower coefficient is
1/4+1/[4(64+zeta+eta)²], and the circle Schwarz map is 64/zeta.

Savina's arXiv:1009.1262v1, Theorem 3.1 and proof sections 4.2/4.4, provides
a nonlocal reflection formula using Riemann and reflected Cauchy–Goursat
kernels. Lemma 4.1 proves local convergence; the later proof discusses its
continuation in the large through those kernels. It must be applied on the
actual common complex coefficient/kernel domain, including their branches.
One cannot omit its integral term or replace (C4) with the planar equation.

For a very concrete next calculation, the inversion-invariant meridian
annulus 32/7<s<14 covers b_deep and an exterior annulus 8<s<14 already in
the physical domain. Its complex product |zeta|,|eta|<14 misses the pole
64+zeta+eta=0. This is useful geometry, NOT a global kernel estimate.
What has not been proved is solvability and finite bounds for the reflected
kernels on a common covering of the needed characteristic integration
domains, followed by single-valued gluing around the entire circle and
identification with the original q_B germ. Local Cauchy convergence does
not supply that step. The published planar circle/ellipse calculation of
Lin–Hu does not include the variable coefficient in (C4).

This focused global-kernel input, or a complete matched-series certificate
for (C2), is the ONE new analytic input that would justify reopening the
domain question. A larger formal Cauchy series alone would not.

## 5. What accepted428 would require AFTER that input

If (C2) were established, use the actual trace g_b=W|Gamma_b and the exact
identity W=U_Cb+P_b g_b on G_Cb. Keep the complete three profiles
f_b=(Re g_b,Im g_b,cos(phi)), columns H_b^0=P_b f_b, their ordinary far fields
F_b^0, original load ell_b=4pi F_b^0(-d), and full Gram G_b^0=(F_b^0)*F_b^0.
For c0=(1,i,0)^t, the shell flux gives

 Im(c0*ell_b)+k c0*G_b^0 c0=0.                           (C5)

This identity does not give a positive full Gram. In the shallow range the
first two profiles are independent by shell nonresonance. Across spectral
thresholds, nonzero g_b alone does not prove independence of Re g_b and
Im g_b; that actual-source issue must be checked. No third column is dropped.
For any finite real-row approximation H, retain F, ell=4pi F(-d), G=F*F,
the passive scalar rho_pass=-Im(c0*ell)/(k c0*G c0), the full real symmetric
A compatibility, and all three finite-h coefficients. Their smoothness and
positive common Gram must be supplied before invoking accepted428.

The compact smooth housing geometry alone would give finite sealed-exterior
kernel/conormal bounds in the fixed master observer. But actual real rows,
entry directions, every normal-ended route, a common protected control patch,
clearances, actual lengths/circular radii/rounding, same-start equality and
source/controller budgets over the WHOLE deep interval are not supplied
by the shallow N54 object or by (C2) alone. They remain separate inputs.

Only after these inputs and a fixed positive physical tolerance have been
fixed can fact428d11a65fe08077 supply E_plus(h)->0 and a joint INITIAL positive
h. Its one-path scope is sufficient for a single chosen smooth corridor;
no rectangle theorem is demanded. It does not certify an arbitrary old h,
an h-dependent shrinking allowance, the whole permitted class, first H or
an exact root. No copy of N54's row construction is claimed here.

## 6. Bounded decision

The task's requested NEW useful actual domain/geometry corridor has not
been certified. Existing paid explicit short intervals remain in the old
excluded retained-patch class. The deep target is geometrically feasible
and genuinely beyond the first spectral threshold, but actual continuation
and the wider operational class remain unpaid. The AUTHOR spectral screen
demonstrates that crossing that threshold alone would still not settle the
class issue. Stop this bounded probe; do not refine shallow Taylor constants,
repeat the accepted transfer theorem, or assert all fixed-B routes impossible.
