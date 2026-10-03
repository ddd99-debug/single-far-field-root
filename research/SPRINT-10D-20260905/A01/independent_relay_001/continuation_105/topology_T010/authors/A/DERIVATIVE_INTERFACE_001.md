# C105 Author A: exact derivative interface and active estimate

AUTHOR_RESEARCH. RH_MODE=RETHLAS_ONLY. Same problem c018_topology/T010,
predecessor T009, native/Goal 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611.
Requested gpt-6-astra / ultra; backend UNKNOWN. No descendants, verification,
Goal, Git, account, configuration, installation, or numerical solve.

This is an early interface, not a completed regularity theorem. The exposed
tool inventory has no send_input function; this file and role-tagged native
memory are the actual lead-delivery channels available here.

## Actual state and existence domain

Use the SAME selected iteration of C095 central an:local-section and
analytic_foundations an:iteration. Let theta=(t,u,chi), v=1/10 and

    S_n=(Phi_n,Q_n,c_n),
    q_n=(1-t)q0(u,chi)+t p+sum_j c_n,j Q_j(u,chi), p=exp(i x3),
    w_n=P_A[-Tr_A q_n], U_n=q_n+w_n,
    F_n=exp(-i chi)(Tr_B q_n-E_(Phi_n,Q_n)Tr_A q_n).

P_A is the actual outgoing exterior Dirichlet solver; B is strictly outside A.
All traces are in their actual fluid domains. Q is annular modulus, distinct
from the two entire incident controls Q_j. Phi is the common meridian map.
The domain is |t| sufficiently small uniformly on [.08,.09] times the phase
circle, with the complete old inverse/certificate premises, fixed positive
H_infty>max_I log(1/Q)+sigma_* and finite X_L input compact. No root is presumed.

Set zeta=u+i v, c0=v alpha/gamma. For phase-normalized actual normals a,b,

    R f=(zeta f#-(u-i v)f)/(2 i v), S f=(f-f#)/(2 i v),
    b_R=R b, b_S=S b, J_b f=S f-(b_S/b_R)R f,
    A_*h=c0 J_b E(a h), G_j=c0 J_b F_j,
    L_*(h,d)=P_{>=1}(A_*h-sum_j d_j G_j),
    L_*(h,d)=P_{>=1} c0 J_b F,
    h_B=-R(F+sum d_j F_j-E(a h))/b_R.

Normalize every high row n+3 by D_n(Q,u)=(Q/qbar)^(n+1)D_n(u);
retain rows 1,2. Input is A_sigma^(1/4) x R^2 and output before normalization
is P_{>=1}A_(sigma+log(1/Q))^(1/4). The inverse includes all backward couplings.

## Derivative interface including inverse terms

For the normalized equation L y=b, on fixed normalized spaces,

    y_i=L^-1(b_i-L_i y),
    y_ij=L^-1(b_ij-L_ij y-L_i y_j-L_j y_i),
    (L^-1)_i=-L^-1 L_i L^-1,
    (L^-1)_ij=L^-1 L_j L^-1 L_i L^-1
               +L^-1 L_i L^-1 L_j L^-1-L^-1 L_ij L^-1.

The derivatives include D_n(Q,u), normals, both phase factors, R,S,J_b,
source Q_j, full outgoing propagation, meridian Jacobians and source traces.
They may be estimated by finite-step Cauchy bounds only AFTER the actual
complexified normalized inverse is bounded on its stated neighborhood.

## Active estimate, not yet claimed

Real increments satisfy a_n<=C delta_n^-15 e_n and
e_n<=A^-1 2^-40n eta^(2^n), eta<1/2. The target one-step estimate is a
holomorphic extension on a state ball of radius c delta_n^m, into geometry
width H_(n+1)=H_n-8delta_n, with size/Lipschitz bounds C delta_n^-M.
Composition would then give finite-step external radii exp(-C n^2), sufficient
for C4 crude bounds and real interpolation of small increments to summable
C1/C2 increments. No common complex disk or analytic limit is being assumed.

Legal doubling: outgoing E+ and incoming E- are continued with the SAME
complex geometry and Q. The minus incident/normal is obtained by conjugating
fixed coefficients on the real slice and then holomorphically continuing;
Q# means Q, u# means u, and exp(i chi)# becomes exp(-i chi). It does not mean
conjugating the moving parameter. The incoming family is an analytic device;
only E+ supplies the physical scattered field at real theta.

First nonautomatic calculation: prove the full complex projected normalized
operator has a polynomial-radius Neumann inverse, including the reflected
products. The spherical multiplier alone is insufficient. Root and branch
solvability remain Author B's independent obligation.
