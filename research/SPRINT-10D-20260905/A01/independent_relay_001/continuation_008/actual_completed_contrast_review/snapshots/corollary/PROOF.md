# No second-order far-field agreement for any smooth first velocity at this base

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
This is a separate corollary of the complete actual-defect proof and
the complete all-mode homogeneous-kernel proof. No frozen input is
changed, and no verifier verdict is a mathematical premise.

## 1. Exact statement and topology

Normalize k=1 and d=e_z. Let a<b be the first two positive zeros of
j_1 and put

    Psi(theta)=theta_x+i theta_y,
    U_0(x)=j_1(|x|)Psi(x/|x|), p(x)=exp(ix_z),
    v_epsilon=(1-epsilon)U_0+epsilon p.                    (1.1)

The value of U_0 at the origin is its smooth entire extension. The
incident field in (1.1) solves Helmholtz everywhere. Its plane-wave
coefficient is epsilon, not one except at the endpoint epsilon=1.

There do not exist two real radial graph paths rho_a,rho_b on an
interval about zero with the following properties:

* rho_R(0,theta)=R, and for every fixed nonnegative integer m the map
  epsilon -> rho_R(epsilon,.) is C^2 into the real Banach space C^m(S^2).
* D_R(epsilon)={rtheta:0<=r<rho_R(epsilon,theta)} carries the genuine
  sound-soft exterior total field for the common incidence (1.1), with
  the scattered field outgoing at wavenumber one.
* Their full complex scattered far-field difference is o(epsilon^2)
  in every fixed C^m(S^2) norm.

The first derivatives of both radial graphs are arbitrary real smooth
functions; they are not required to equal the canonical velocities.
Writing their Taylor coefficients as f_R and g_R, with g_R one half
the second derivative, the topology gives

    rho_R=R+epsilon f_R+epsilon^2 g_R+o_(C^m)(epsilon^2)   (1.2)

for every m. Positivity and the fixed gap b-a ensure that all sufficiently
small such graphs would be smooth, strictly nested, bounded deformed
balls with connected exteriors. Thus this statement has no additional
geometry exception for a graph that is small in the asserted topology.
The contradiction below already uses the far-field little-o in C^0;
the stated smooth topology is retained to match the complete physical
two-jet theorem exactly.

The theorem is local at this auxiliary Herglotz base. It asserts no
unrestricted fixed-plane uniqueness, no exact equality at epsilon!=0,
and no exclusion of paths without the stated two derivatives.

## 2. Genuine shape derivatives and a fixed radiation boundary

Here is the physical differentiation argument, including the topology
needed to extract outgoing fields from far-field agreement. It applies
to the arbitrary f_R,g_R in (1.2), not just the canonical pair.

Choose a fixed outer radius S>b+1 and work first for one R in {a,b}
on Omega_R={R<r<S}. Let X_R consist of H^1 functions with zero inner
trace. On r=S use the exact outgoing Dirichlet-to-Neumann map T with
spherical-harmonic multiplier lambda_l=h_l'(S)/h_l(S), h_l=j_l+i y_l.
The complete positive Hankel-square identity and Wronskian give

    -(l+1)/S <= Re lambda_l <= -1/S,
    Im lambda_l=1/[S^2|h_l(S)|^2] > 0,
    |lambda_l|<=C(1+l).                                  (2.1)

Thus T is bounded H^(1/2)->H^(-1/2), its real form is nonpositive,
and its imaginary form is strictly positive on a nonzero trace. The
form

    A_0(u,w)=int_(Omega_R)(grad u.grad bar(w)-u bar(w))
                            -<T trace u,trace w>         (2.2)

is Fredholm of index zero on X_R. Indeed adding twice the L2 mass
term makes its real part coercive, and the removed mass operator is
compact by the H^1-to-L2 embedding. Its kernel is zero: the imaginary
part forces zero outer trace; the variational equation then gives
zero outer normal derivative. Radial harmonic ODE uniqueness in a
collar and unique continuation in the connected annulus give u=0.
Consequently A_0:X_R->X_R* is a bounded isomorphism.

Choose a smooth radial cutoff chi equal to one near R and zero near S.
The map

    F_epsilon(rtheta)=[r+chi(r)(rho_R(epsilon,theta)-R)]theta (2.3)

is a diffeomorphism of the fixed annulus to the moving annulus for
small epsilon, because the radius and radial derivative stay positive.
It is C^2 in every fixed spatial C^m norm and equals the identity in
an outer collar. Let J_epsilon=det DF_epsilon and
C_epsilon=J_epsilon DF_epsilon^(-1)DF_epsilon^(-T). The pulled-back
physical total field satisfies

    A_epsilon(u,w)=int_[C_epsilon grad u.grad bar(w)
                                 -J_epsilon u bar(w)]
                  -<T trace u,trace w>
       =<partial_r v_epsilon-Tv_epsilon,trace w>.        (2.4)

The coefficients are uniformly elliptic and C^2 in epsilon in the
operator norm X_R->X_R*. A Neumann series around the bounded inverse
of (2.2) proves that the inverse and the pulled-back solution are C^2
into H^1. This gives a Taylor remainder o(epsilon^2) in H^1.

The coefficients of this Taylor expansion are smooth up to the inner
sphere. To justify both that assertion and the stronger topology,
differentiate (2.4) at zero. The resulting fixed-domain equations have
smooth volume coefficients and data, with zero material Dirichlet
trace. The transformation is the identity near S, so they glue there
to their outgoing exterior continuations plus their entire incident
coefficients. Smooth Dirichlet regularity on an inner boundary patch
and ordinary interior regularity across S apply. The local estimate

    ||u||_(H^(j+2)(K))
       <=C_j(||L u||_(H^j(K'))+||u||_(H^1(K')))           (2.5)

holds on nested smooth boundary patches with zero trace, or on nested
interior patches. The constants are uniform for small epsilon because
ellipticity and each fixed number of coefficient derivatives are
uniformly bounded. Subtract the three Taylor coefficients in (2.4).
The resulting remainder forcing is o(epsilon^2) in each fixed Sobolev
norm, by the C^2-in-each-C^m assumption. Equation (2.5), iteration, and
Sobolev embedding upgrade the remainder to o(epsilon^2) in every fixed
spatial C^m norm on the closed inner collar and fixed outer collar.

The chain rule therefore defines smooth Eulerian coefficients

    U_R(epsilon)=U_0+epsilon W_R+epsilon^2 Z_R+o(epsilon^2) (2.6)

on compact subsets of the base exterior, extending smoothly to r=R.
They satisfy Helmholtz there. The first has incident p-U_0 and the
second is purely outgoing, since (1.1) is linear and the exact fixed
T in (2.4) does not vary. No inward continuation of a merely smooth
outgoing series is assumed: these are actual material/Eulerian
derivatives constructed by (2.4).

At epsilon=0 the physical total field is U_0 and its scattered field
is zero for both balls, by exterior Dirichlet uniqueness. Evaluating
the material trace at the moving inner sphere and using
partial_r U_0=kappa_R Psi and partial_r^2 U_0=-2kappa_R Psi/R gives

    W_R(Rtheta)+kappa_R Psi f_R=0,
    Z_R(Rtheta)+f_R partial_r W_R(Rtheta)
                         +kappa_R Psi(g_R-f_R^2/R)=0,     (2.7)

where kappa_R=j_1'(R) is nonzero and real. These are whole-boundary
identities, including the two zeros of Psi.

## 3. Far-field little-o supplies common outgoing derivatives

On the fixed outer collar the pullback is the identity. The exterior
Green representation maps its scattered Dirichlet trace phi to far
field by

    (1/(4pi)) int_(r=S)
       [phi(y) partial_(nu_y)e^(-i xhat.y)
                            -(T phi)(y)e^(-i xhat.y)]dS_y. (3.1)

This is bounded from H^(1/2)(S_S) to C^m(S^2) for every m: observation-
direction derivatives of both kernels are smooth on the compact
product of spheres, and T is bounded as in (2.1). The second integral
is understood by Sobolev duality. The actual scattered far fields
therefore have the complete expansion

    u_R^infinity(epsilon)
       =epsilon V_R^infinity+epsilon^2 Z_R^infinity
                                      +o_(C^m)(epsilon^2), (3.2)

where W_R=p-U_0+V_R and V_R is outgoing. The assumed difference
o(epsilon^2), first divided by epsilon and then by epsilon^2,
forces V_a^infinity=V_b^infinity and Z_a^infinity=Z_b^infinity.

Rellich uniqueness, or directly the outgoing spherical harmonic
expansion outside S, gives equality of the respective outgoing
fields on r>b. Thus V=V_a and Z=Z_a are common outgoing fields on
r>=a, smooth up to a, with the outer traces and derivatives in (2.7)
at b. Equality at b follows by the limits from r>b, where both
derivatives are smooth. In particular define

    W^+=p+V,
    Q_R^+=f_R partial_r W^+(Rtheta),
    h_R=g_R-f_R-f_R^2/R.                                (3.3)

Adding U_0 to W leaves its trace on both spheres unchanged. Substituting
partial_r W=partial_r W^+-kappa_R Psi in (2.7) gives exactly

    W^+(Rtheta)=-kappa_R Psi f_R,
    Z(Rtheta)+Q_R^++kappa_R Psi h_R=0, R=a,b,             (3.4)

where h_a,h_b are real smooth functions. This is the common outgoing
two-sphere second-order problem with the correct interpolation shift.
The proof has only used the connected base exterior r>b for equality;
it has not inferred equality in hidden components of an arbitrary
common exterior.

## 4. Every first velocity reduces to the same exact nonresonant defect

Let W_p=p+V_p and f_p,R be the canonical smooth first-order solution
constructed by the complete first-order proof. Its modes are m=0,2,
and f_p,R has modes -1,1. The complete all-mode kernel theorem says
that a smooth outgoing H on r>=a with H(Rtheta)/Psi real smooth at
both spheres must be

    H=c i h_1(r)Psi, c in R.                              (4.1)

We recall all its load-bearing ingredients so the classification is
not silently extended from the canonical ansatz. The exact positive
Hankel polynomial and Wronskian prove

    Im tau_0<0, Im tau_1=0, Im tau_l>0 for every l>=2,
    tau_l=h_l(b)/h_l(a).                                  (4.2)

Reality of H/Psi pairs the azimuthal sectors m and 2-m. For the
paired 0,2 sectors, the Legendre multiplication matrix B gives the
homogeneous equation

    [B diag(tau)-diag(bar(tau)) B]Y=0.                    (4.3)

For rapidly decreasing Y its parity tail sums satisfy HS=0, where
H is precisely the infinite tridiagonal operator of the full
first-order construction. That proof supplies two 64-by-64 Arb
inverse certificates with norm below 1000 and the complete analytic
tail norm ||H-H_0||<10^-200. The Neumann argument gives ||H^-1||<2000,
so (4.3) has only Y=0. The code and original complete certificate
are carrying dependencies, not a historical PASS premise.

After removing the 0,2 pair, the remaining inner harmonic coefficients
c_lm satisfy

    0=Im int bar(H(a))H(b)dOmega
                 =sum_(l,m) Im(tau_l)|c_lm|^2.           (4.4)

There is no l=0 term, since m=0 was removed. Smoothness ensures
absolute convergence; (4.2) removes every l>=2 coefficient. At l=1
the m=-1 coefficient would need an m=3 phase partner, which does not
exist at that degree. Only the real multiple of Psi remains. Since
h_1(R)=i y_1(R) at both roots, this is exactly (4.1). The full kernel
proof also proves (4.2) for all degrees by its continuous Hankel
argument increment, with no finite-degree sampling. This establishes
the classification used here once its complete supplied certificate
and analytic proof are included.

Apply it to H=W^+-W_p. Its incident parts cancel, so H is outgoing
and smooth on r>=a. By (3.4) its trace is
-kappa_R Psi(f_R-f_p,R), with the required real smooth quotient.
Thus

    W^+=W_p+c i h_1(r)Psi,
    f_R=f_p,R+c f_0,R, f_0,R=y_1(R)/kappa_R.              (4.5)

Equality of the velocities first follows away from the poles and
then at the poles by continuity; no division by Psi at its zeros is
made. The parameter c is the same at both spheres because it belongs
to the single common outgoing field.

For Q_p,R=f_p,R partial_r W_p, direct multiplication yields

    Q_R^+-Q_p,R
       =c[f_p,R i h_1'(R)Psi+f_0,R partial_r W_p(R)]
                          +c^2 f_0,R i h_1'(R)Psi.       (4.6)

The bracket has only azimuthal modes 0,2: f_p,R has -1,1, Psi has
mode 1, and partial_r W_p has 0,2. The last term is a constant
multiple of Psi, entirely in (l,m)=(1,1). Consequently, in the
positive m=1 basis Psi P_l'(theta_z), the imaginary coefficients
obey exactly

    q_R,l(Q_R^+)=q_R,l(Q_p,R) for every l>=2.             (4.7)

This is equality of the entire nonresonant sequence, not just its
leading asymptotic. The interpolation shift was already absorbed by
the real h_R in (3.3). Equivalently its contribution -kappa_R f_R Psi
has only real m=1 coefficients, because the m=0 part of the real
function f_R is real; it changes none of (4.7).

## 5. Central necessity and contradiction

For completeness, central necessity can be read directly from (3.4).
Write the inner m=1 coefficients of the common outgoing Z as z_l
in Psi P_l'. The outer ones are tau_l z_l. The m=1 coefficients
of Psi h_R are real, because h_R is real. Taking imaginary parts
of (3.4) at both spheres gives

    Im z_l=-q_a,l,
    Im(tau_l z_l)=-q_b,l,
    Im(tau_l) Re z_l=Re(tau_l)q_a,l-q_b,l=:n_l.          (5.1)

Smoothness of the inner trace of Z makes z_l rapidly decreasing in
every polynomially weighted norm; the unnormalized harmonic norms
only contribute polynomial factors. Thus (5.1) and the all-order
Hankel/Wronskian bound in the complete range proof give

    |Im tau_l| <= C (ab)^l/[(2l-1)!!(2l+1)!!], l>=2.    (5.2)

The constant absorbs the bounded fixed-radius exponential factors
in the exact Hankel estimates. Since both factorials dominate the
corresponding ordinary factorials, the entire nonresonant defect

    N_f(t)=sum_(l>=2)n_l P_l'(t)                          (5.3)

satisfies

    |N_f(t)|<=C_0 exp(C_1 sqrt(1+|t|)) on C.              (5.4)

One direct verification is to use |P_l'(t)|<=l 3^l(1+|t|)^l,
boundedness of l|Re z_l|, and the series
sum x^l/(l!)^2<=exp(2sqrt(x)). This proves the complete E2 bound,
with no inversion at l=1 and no additional paired-block sufficiency
assumption.

By (4.7), N_f is exactly the canonical actual N in the frozen
ACTUAL_COMPLETED_CONTRAST.md, for every allowed c. That complete
proof, including all its full carrying dependencies, establishes
on a closed sector t=T exp(i(pi/2+theta)), 0<theta_1<=theta<=theta_2<pi/2,

    Ev N(t)=K_b^0(t)(W_b^0)#(t)/w [B_*+O(1/w)],
    w=(i b^3 t/4)^(1/3), arg(i b^3 t/4)=-pi+theta,
    B_*=1/(kappa_a a xi^4)-1/(kappa_b b xi^2)<0,
    log|Ev N(t)|=bT cos(theta)+3Re w+O(log T).             (5.5)

Equation (5.5) is incompatible with (5.4), since Ev preserves E2
and cos(theta)>0. This contradiction proves the nonexistence in
Section 1 for every smooth first velocity.

The argument does not merely substitute arbitrary velocities into a
canonical-velocity equivalence theorem. It derives common actual
Eulerian fields from the assumed far-field agreement, classifies
their whole outgoing first-order difference using (4.1), and invokes
the exact nonresonant invariance (4.7) before applying central
necessity. These are the required bridges from the physical paths
to the already calculated defect.

## 6. Carrying sources and exact scope

The complete physical differentiability and far-field argument is
also in PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN.md, Sections 2--4; its
first-order smooth-topology companion is FAR_FIELD_TOPOLOGY_ADDENDUM.md.
Their proofs were read in full, not only their equivalence statements.
The present argument uses their shape calculus for arbitrary smooth
f_R,g_R. It does not need the paired-block sufficiency or its new
outer inverse, because only the direct central necessity (5.1) is used.

The full HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md supplies (4.1)--(4.7),
with its injectivity premise discharged by the complete first-order
construction, its actual finite certificate and its infinite tail.
The complete SECOND_ORDER_RANGE_AUDIT.md supplies the exact N
normalization and (5.2), and the actual completed-contrast packet
supplies (5.5) with all angular, Mellin, sector and error proofs.
The source manifest binds their exact bytes and the contrast packet's
complete dependency manifest. No prior verifier status replaces them.

This corollary concerns the fixed linear incident interpolation (1.1),
whose plane coefficient is epsilon. It excludes second-order tangency
of the two scattering far fields along the stated C^2 smooth radial
paths near this auxiliary base, including all allowed first velocities.
It is not an assertion of exact original coefficient-one plane data,
a global classification of shape paths, or completion of the original
inverse-obstacle Goal. No original assumptions have been replaced.
