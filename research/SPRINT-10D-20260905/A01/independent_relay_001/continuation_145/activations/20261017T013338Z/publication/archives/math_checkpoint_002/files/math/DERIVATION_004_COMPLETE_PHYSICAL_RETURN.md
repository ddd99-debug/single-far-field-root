# C145 calculation 004: one completed return of the actual compensated cycle

AUTHOR_RESEARCH, not independently reviewed. RH_MODE=RETHLAS_ONLY;
HISTORY_VISIBILITY=V2_FULL_HISTORY. This completes a particular return
which was only conditional in003. It does NOT supply the forward Q path
required for T_QN. Its purpose is to separate that remaining obstruction
from a return which can actually be constructed. The ordinary Green and
Wronskian calibrations used here are not claimed as new results.

## 1. Statement and actual dependencies

Use exactly003's paid single-valued source domain A=A0 union A1, the same
apex Y=R+i B e on Q, and the actual complete cycle V_t of C144 review003.
Fix both full source fields U_sigma, with the original p_sigma and
s_sigma=U_sigma-p_sigma. The starting compensated Green system is
Z0=S_L+V_t, so I_Z0[U_sigma]=s_sigma near Y. The sphere S_L is enlarged
once, if necessary, with its physical outward orientation and positive
roots, so L>|R|+B+4 and it contains K. This change is the real exterior
Green identity; its complete annular side has no missing boundary.

There is a complete actual continuation of this system from Y to R, then
to the entire real exterior of K and a full large spherical collar. All
source germs used in this construction belong to A. On that collar the
returned total field equals U_phys^sigma, its wrong radiation coefficients
are all zero, and its value and normal trace equal the physical two traces.
Its return to every point of Gamma_K has zero Dirichlet trace. The original
plane contribution is retained throughout. No statement is made that the
target path used here stays on Q.

The carrying sources are the complete C144 review002 and003 proofs,
003 sections1-4 (the explicitly constructed A), and the complete C048
Appendix F physical foundation already read with C143 packet002. They
are not replaced by their verdicts. The proof below supplies the actual
source homotopies missing from a bare same-path Green assertion.

## 2. Shrink the double disk/annulus on its own paid cone

Write tau0=B-t and epsilon0=c tau0, with c>0 chosen sufficiently small.
If necessary first decrease the annular radius inside the already paid
source tube. This is a homotopy of the full cycle, not deletion of its rim.
For 0<tau<=tau0 put epsilon=c tau and use the same cycle at height B-tau:

    w=v-Y=rho e_theta-i tau e,
    D_+: 0<=rho<=sqrt(tau^2-epsilon^2),
         r=+i sqrt(tau^2-rho^2), orientation +dX1 wedge dX2,
    D_-: same projection, opposite orientation, opposite root,
    Ann: r=epsilon exp(i phi), pi/2<=phi<=3pi/2,
         rho=sqrt(tau^2+r^2), orientation dphi wedge dtheta.

The square root rho has positive real part. Every source is within
C c^2 tau of the closed positive cone, for an absolute C once c<=1/4.
Choose C c^2 tau0 smaller than the already constructed A1 tube width.
Thus every intermediate complete cycle, with both actual source traces,
is in A1. Every root is nonzero: on the disks |r|>=epsilon and on the
annulus |r|=epsilon. The form

    alpha_sigma^r[f]=iota_(f grad_v Phi_sigma-Phi_sigma grad_v f) Omega

is closed on the lifted nonincident source domain. Stokes on the full
three-chain therefore preserves its Green period. For sufficiently small
tau the whole cycle lies in an actual complex ball about Y contained in A1.
No limiting evaluation at tau=0 is used.

## 3. An explicit local root homotopy, including the two disk labels

Keep this small positive tau and epsilon. On the whole cycle set zeta=w/r;
then zeta.zeta=1. Its r values lie in the closed left half-plane, away
from zero, and |r|>=epsilon. First use

    r_s=(1-s)r-s epsilon,  w_s=r_s zeta,  0<=s<=1.

No r_s is zero, and |r_s|<=|r|. The sources stay in the same small ball.
At its end r=-epsilon. Write zeta=x+i y with real x,y. The quadric gives
x.y=0 and |x|^2=1+|y|^2. Retract it explicitly by

    zeta_s=sqrt(1+(1-s)^2|y|^2) x/|x|+i(1-s)y.

This preserves zeta_s.zeta_s=1 and decreases its Hermitian norm, so
w_s=-epsilon zeta_s stays in the same paid ball. Finally rotate
r=-epsilon exp(i theta), 0<=theta<=pi, and set w=r n, where n=x/|x|.
The endpoint has r=+epsilon and w=epsilon n. This last rotation also
stays in the ball and avoids every kernel incidence. The actual source
field remains the SAME single-valued f throughout all three homotopies.

The orientation and original disk labels can be seen directly. On D_+
the retraction has n=-e; on D_- it has n=+e. On the annulus, Re(rho/r)<0
in its interior and Re(-i tau/r)=-(tau/epsilon)sin(phi). Consequently
the half pi/2<=phi<=pi sweeps the southern hemisphere, and the other
half sweeps the northern hemisphere. Their orientations are the negatives
of the outward spherical orientations. One can also check their degree
from the sign of the polar coordinate as phi increases. The final cycle
is therefore the inward real sphere about the COMPLEX center Y, on the
positive root. The upper-root and lower-root disk pieces have NOT been
assigned fixed opposite far signs: their explicit root paths above end
on the same positive root, with the inherited hemispherical orientations.

All maps are finite piecewise smooth chain homotopies; the collapsed poles
are harmless chain maps. Equivalently one can perturb the polar caps and
take their smooth limit inside the same positive kernel gap. On the final
sphere ordinary Green identity gives I[f]=f(Y), as it must. In particular
the plane period is +p_sigma, not zero. This proves that its regeneration
charge has not been mistaken for an error to be removed.

## 4. Move the local cycle to real fluid, with its outer cap retained

Use the target path y_lambda=R+i lambda B e, 1>=lambda>=0. It belongs to
A by the actual contraction constructed in003. Its compact image has a
positive source-tube clearance. Choose one small a>0 so all translated
complex balls B_C(y_lambda,2a) lie in A and the real ball B_R(R,2a)
misses closure(D). At each target use the inward sphere

    C_lambda={v=y_lambda+a omega:omega in S2}, r=a,

with its SAME f label. A preliminary radius change in the paid ball joins
section3 to C_1. Both traces are holomorphic there. The complete germ
represented by C_lambda is f(y) near y_lambda; consecutive target balls
overlap and identify their full fields, not just scalar values.

Keep the outer S_L fixed. For v in S_L,

    Re (v-y_lambda)^2 >=(L-|R|)^2-B^2>0.

Its physical roots therefore remain on the same sheet throughout this
target path. Its complete period is -p_sigma for U_sigma and p_sigma,
and zero for s_sigma. These identities start in real fluid inside S_L
and extend holomorphically across the displayed common kernel-gap domain.
Thus S_L+C_lambda continues precisely s_sigma and retains total plane
charge -p_sigma+p_sigma=0. The corresponding total field is obtained by
adding the unchanged p_sigma.

## 5. A real filling pays the entire obstacle wall and hidden fluid

Take a sufficiently small fixed outward parallel body D_h, with smooth
boundary Gamma_Dh contained in K and disjoint from B_R(R,a). Its boundary
is in real fluid A0; no germ on or across the actual material wall is
assumed. In the real region

    W=B_L minus (closure(D_h) union closure(B_a(R)))

the actual f is defined, including every portion of the shell which might
be hidden from the common exterior. For target R the positive-root Green
form is nonsingular throughout W. Its oriented boundary identity is

    partial W=S_L-S_a(R)-Gamma_Dh,
    I_(S_L+C_0)[f]=I_Gamma_Dh[f].

This is a full three-chain replacement in A, with no unpaid contact face.
It can be used at the fixed positive h; sending h down to zero merely
recovers the known smooth one-sided traces. For the total field they give

    I_GammaD[U_sigma]=-S_sigma q_D^sigma.

For s_sigma BOTH traces are (-p_sigma,q_D^sigma-partial_nu p_sigma).
Their plane double/single-layer combination is zero in the exterior,
so the same expression follows. For p_sigma the complete exterior
period is zero. Thus this actual return yields

    U_return^sigma=p_sigma-S_sigma q_D^sigma=U_phys^sigma.

No material interior or unobservable fluid component has supplied a
surrogate field. The limiting density is the actual q_D from the same
shell e. The real shell Green identity with outward shell normals
nu_K and -nu_D supplies the full relation to the actual q_K.

## 6. Full collar, all modes, both traces, and the actual defect

Continue the fixed real Gamma_Dh representation through G_Dh, in
particular through the COMPLETE exterior of K. There it is the actual
physical field by the preceding open identity. Choose L1>4M+4, where
M bounds the real support Gamma_Dh. The entire collar around S_L1,
including all angular modes and both traces, is therefore paid.

With the normalization of001-003 and
mu_lm^sigma=integral_GammaD psi_lm q_D^sigma, its coefficients are

    s_return^sigma=sum_lm (-sigma i kappa mu_lm^sigma)
                         h_l^sigma(kappa r) Y_lm(theta),
    b_bad,lm^sigma=0,   eta_lm^sigma=0.

The complete physical expansion and differentiated convergence are the
same calibrated C048 foundation, with no interior spectral restriction.
On the whole exterior of K the ACTUAL branch difference is

    U_return^sigma-U_phys^sigma=0.

It follows in particular that the returned branch has both physical
traces and zero Dirichlet trace on every point of Gamma_K. This zero
difference was proved by an explicit completed return. It was not inferred
by deleting V_t or setting an unspecified remainder to zero.

The formal opposite-sign cut coefficient in001 is a DIFFERENT operation.
It cannot be assigned to the transported halves in section3: their root
paths have been calculated and both end positive. Thus one must not call
sigma i kappa M a measured remaining incoming coefficient of this return.
It is the compensation required if one compares with that formal cut
allocation, not the radiation of an already arrived open source piece.

For a regular test beta_psi, the open pieces retain their side integrals.
After the local deformation and target descent, the southern inward
hemisphere has period +M_real(a;f,psi), the northern one its negative,
by Stokes on the two real half-balls. Their initial periods were +M_t
and -M_t. Hence their actual swept side periods are respectively
M_real-M_t and its negative. This records the exact nonzero side obligation
instead of inferring it away from the zero period of their closed sum.

## 7. What this pays, and the first remaining arrow

This constructs ONE full physical return of the already paid local
system. It supplies the far collar, both traces, radiation identity and
complete real K-wall return for that path. It does not construct a useful
forward zero-preserving path. The contraction y_lambda is generally off Q;
zero Dirichlet values on Q are not transported as zero along it.

The remaining arrow is to connect the initial Q-zero germ to a NEW
distant common Q-zero target on the SAME branch as this returned physical
field, by an actual Q continuation with all source changes paid. A direct
physical path from a far real point to a safe far Q point defines the
physical value there, but does not establish that it is zero. No new
constraint on the hypothetical pair follows from this return alone.

Correctness status: author derivation only. Novelty: explicit completion
and root-label accounting for this particular C145 source system, using
standard local Green topology; no global novelty claim. State increment:
003's return can now be instantiated, but its useful Q-arrival premise
remains open. Contribution to T_QN: organization/payment of one arrow,
not a new original-pair exclusion. This is not a review-ready bearing
packet and does not justify stopping the C145 research.

Reproduce by tracking (w,r) in section3, taking the three real boundary
orientations in section5, and retaining both wall traces before reducing
the plane terms. The calculations are exact; no numerical scattering,
parameter search, model test or independent verifier was used.
