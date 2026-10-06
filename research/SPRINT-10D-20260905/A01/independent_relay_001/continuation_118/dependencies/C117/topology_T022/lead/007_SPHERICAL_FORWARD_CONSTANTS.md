# Fixed spherical forward constants for the actual scalar guard

This completes one explicitly requested component test. It is ordinary forward
perturbation plus the actual-source mean calculation of C002/C004. It is NOT a
new real matching inverse, a new attained family, a boundary-control sign, or a
principal C117 result. C095/C105 supply the complete spherical outgoing
variational isomorphism used below; their verdicts are not premises.

## Fixed problem and one positive forward radius

Choose a fixed outer sphere r=R_ext>b and a fixed smooth radial cutoff supported
away from it and from the center. For a real C2 boundary displacement rho of the
round sphere b, its cutoff extension Theta_rho=Id+V_rho satisfies
||D V_rho||_infinity<=C_cut ||rho||_C2. The extension is the identity at R_ext.
Restrict also to a fixed radius eta_geom that ensures injectivity and keeps the
fixed source compact K and both boundary collars legal. This construction is
only for the own exterior of B; it does not construct an inner matched wall.

On Omega0={b<r<R_ext}, let V be H1 functions with zero inner trace, retaining the
exact full outgoing DtN on the outer sphere in the form a_0. Let A0:V->V* be its
variational operator. Define M0=||A0^{-1}|| and K0=||a_0|| on H1 x H1. Both are
finite for this fixed outgoing problem by the complete variational proof, not
by a positive Helmholtz energy or a shell spectral assumption. Take a fixed
bounded lifting E of inner H1/2 data to H1(Omega0), with zero outer trace; write
C_E=||E||. No angular mode or resonance relation is deleted.

Put eta=||rho||_C2 and e=C_cut eta. For e<=1/4, the pulled metric coefficient is
G=det(DTheta) DTheta^{-1} DTheta^{-T}, and the mass is m=det(DTheta). Direct
matrix Neumann bounds give |m-1|<=5e, |m|<2,
||DTheta^{-1}DTheta^{-T}-I||<=4e, hence ||G-I||<=13e.
Consequently one safe form perturbation constant is C_A=18 C_cut:

    ||a_rho-a_0||_(H1 x H1)<=C_A eta.

The exterior DtN term is unchanged, since the cutoff is the identity there.
Set

    eta_f=min(eta_geom,1/(4 C_cut),1/(2 M0 C_A)).

For eta<=eta_f, the actual inverse satisfies ||A_rho^{-1}||<=2M0. This follows
from A_rho=A0[Id+A0^{-1}(A_rho-A0)]; it does not presume the desired inverse
at a new matching state. The extension/pullback constants are all fixed here.

## Conormal estimate with actual area

For inner datum f, the pulled outgoing field u_rho has the same trace f as u0.
Let U0=C_E(1+M0 K0). Then

    ||u0||_H1<=U0 ||f||_H1/2,
    ||u_rho-u0||_H1<=2M0 C_A eta U0 ||f||_H1/2.

The second inequality is the exact difference equation with homogeneous inner
trace, A_rho(u_rho-u0)=-(A_rho-A0)u0. The physical material-outward conormal,
pulled with its surface area density, is characterized by
<Lambda_rho f,g>=-a_rho(u_rho,E g); the minus sign is the inner-boundary
orientation of the exterior annulus. Thus

    ||Lambda_rho-Lambda0||_(H1/2 -> H-1/2)<=C_Lambda eta,
    C_Lambda=C_E C_A U0(2+2M0 K0).

Indeed ||a_rho||<=K0+1/(2M0), and subtracting the two variational conormals
gives exactly the stated bound. This Lambda includes the actual pulled area;
it is not the unweighted physical normal operator with a reference measure.

## Actual source and an explicit sufficient scalar tube

For the exact entire templates and fixed original plane, define on the fixed K

    Nq=sup_Vbar ||q0||_C2(K), Np=||p||_C2(K),
    NQ=max_j sup_Vbar ||Qj||_C2(K), M*=Nq+Np+C_* NQ,

where |c|_1<=C_* is a specified finite budget, not a prescribed control law.
The spherical signed bound uses the old real label bounds |u|<=9/100,v=1/10;
it is not extended to a label disk lacking those bounds. C105's larger complex
domain is not replaced by this real scalar statement.

Let C_V,C_T,C_D be the fixed cutoff volume/trace constants constructed in C004
(P4), n1=||1||_H1/2, N0=||Lambda0 1||_H-1/2, and

    C_Phi=C_V+C_Lambda n1 C_T+N0 C_D,
    zeta_*=27/200, beta_*=17181/71000,
    N_*=N0+C_Lambda eta_f n1.

Choose

    eta_*=min(eta_f,beta_*/[4 zeta_* C_Phi M*]),
    eps_R=beta_*/[4 zeta_* N_*].

Zero denominators in these sufficient expressions may be replaced by omission
of the corresponding restriction; in the present sphere N_*>0. All constants
are defined from fixed forward data, fixed maps, norms, and exact entire sources.
No numerical value or optimal radius is asserted. If eta<=eta_* and the actual
inner-solved residual obeys ||R_X||_H1/2<=eps_R, C004(P6) yields

    beta_A>beta_*/2, for 0<=t<=1/2 and |c|_1<=C_*.

This retains both deformed Q contributions and the full original plane.
The residual identity uses U_A-U_B=P_B[R] solely in the actual B exterior.
Only entire sources are evaluated in material when using the volume formula.
All centered versions must transport the phase weight with the true synchronized
translation; this estimate is stated in the shared uncentered coordinates.

## What has and has not been paid

This is a positive source-independent forward radius and a source-resolved
scalar protection tube, with finite control budget. It is not circular in a
two-wall real inverse. It may be much smaller than other old sufficient forward
radii and gives no comparison beating the WHOLE old C105 domains. No assertion
is made that the unchanged t_b anchor satisfies this optional conservative
radius; its established old guard remains valid. In particular the tube does
not imply a matched state at t=1/2. C010's actual degree-seven matching condition
must also hold, along with all infinite real rows and geometry conditions.

The first outstanding central arrow remains the complete source-specific
geometry/control solve and nonlinear budget beyond old coverage. This scalar
guard protects only one obligation if that arrow is independently proved.
