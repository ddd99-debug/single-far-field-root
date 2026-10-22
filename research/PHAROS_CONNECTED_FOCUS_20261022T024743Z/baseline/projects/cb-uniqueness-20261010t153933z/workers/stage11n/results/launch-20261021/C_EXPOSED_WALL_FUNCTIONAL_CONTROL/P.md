# Complete author argument: exposed functional control, retained response, and range obstruction

**AUTHOR_UNVERIFIED.** No assertion below is a new fact-graph predecessor.
The full source argument needed here is reproduced, without promotion of
status, as sources/ROUND27_S.md and sources/ROUND27_P.md. The combined
manuscript consists of those two files, S.md and this proof. This text
reconstructs each additional functional-parameter estimate; the previous
source manuscript is not being cited as an accepted theorem. Its §§1--9
and 10A are internal supporting parts of the combined author argument.
In particular a future adverse review of its normalized source proof
would affect the finite-h assertions here. The explicit limiting-operator
obstruction in §§7--9 has a separate, self-contained calculation.

## 1. Whole-body transport and the permitted real control domain

Use the original explicit smoothed-min material and six positive radii
in the reproduced statement. The fixed inner map T_B is identity for
r>=R+1/(2k)=L-1/(2k). With rho=1/(16k), the support of Psi_f-I lies
in L-rho<r<L+rho and is disjoint from that inner support. Define Psi_f
to be the identity at and near the origin; there is no singular angular
coordinate at zero in the map. Its radial cutoff is C-infinity, not
analytic. The function f may be analytic on the sphere without the
ambient map being analytic in all three coordinates.

Let v_f^amb=chi_o(r) f(omega)omega be the ambient displacement.
Cauchy--Schwarz in the weighted harmonic
series and the finite-dimensional degree-l derivative bounds give

    ||v_f^amb||_(W^{j,infinity}) <= C_(sigma,j,chi_o,k) ||f||_(sigma,8)

for every fixed j. Indeed the squared sum of every polynomial in l times
exp(-2sigma l) is finite. Denote the j=0,1 constants by C_0,C_1. If
C_1||f||<1/4, then |Psi_f(x)-Psi_f(y)|>=(3/4)|x-y|. Surjectivity
follows by contraction of x -> y-v_f^amb(x). The inverse function theorem
then proves a global C-infinity diffeomorphism. Requiring also
C_0||f||<rho/4 keeps the deformed boundary within B_(L+rho/4).

All components of the material and fluid are images under this map;
the original six open passages remain open. The genus-five complete
boundary, connected material and connected own exterior therefore
remain as in the explicit topology proof in the source appendix.
The outer tube walls and lips do move: f need not vanish on their
positive-radius circles, even though it vanishes to finite order at
their limiting center directions. No disk of a missing aperture is
called material boundary. The sphere Gamma_f is used solely to describe
the outside of a filled comparison body.

In any fixed port chart, Taylor's formula and the six vanishing jets give

    |D_theta^j f(theta)| <= C||f|| |theta-a|^(6-j), 0<=j<=6. (1.1)

On the transported small-radius passage inside the outer collar,
|theta-a|<=Ch, so

    |v_f^amb|<=C||f||h^6,   |D v_f^amb|<=C||f||h^5.      (1.2)

Every derivative of a fixed order needed for coefficient elliptic
estimates is bounded on this analytic control ball. After rescaling by
h near an outer mouth, both its metric and its wall tend to the same
half-space/disk cell as at f=0. The centers y_p, their tangent planes,
normal directions and surface-area factors are fixed to first order.
The full radial collar has fixed positive thickness; it has not been
replaced by an h-dependent layer which might quietly change the problem.

The real space X_sigma is closed because each of its finitely many jet
functionals is continuous. It remains infinite dimensional: multiplying
any spherical polynomial by product_j(1-omega_j²)^3 gives examples.
This observation specifies a domain; it is not a surjectivity argument.
The corresponding smooth family without the jet restrictions is also
geometrically legal in the preceding C1 ball. The estimates below are
only for the stated restricted analytic domain.

## 2. Complete complementary equations and exact retuning

Work before the final fixed rotation, with the original physical plane
exp(ik e·x). Pull the entire problem to the same reference perforated
domain as in the source appendix, using Psi_f T_B. Keep the original
three real cavity moments ell_j and their full common kernel W_h.
The map is identity near the cavity except for T_B. Its transformed
bilinear form has coefficients

    J=det D(Psi_f T_B),
    A_met=J D(Psi_f T_B)^(-1)D(Psi_f T_B)^(-T),

and the same complete outgoing DtN on a fixed S_T outside all supports.
These coefficients are holomorphic in complex f and complex symmetric B
on a small ball; the denominator stays separated from zero by the C1
bound. No complex value is asserted to be a physical body.

The reference complementary inverse from the appendix is uniform in h.
A perturbation of its form by at most C(||f||+||B||) gives a uniform
inverse on a sufficiently small fixed complex ball by the Neumann series.
This also handles the limiting direct sum of the cavity complement and
the filled exterior. Thus all three moment lifts and the entire plane
complement are holomorphic functions of these parameters in H1.

The plane load on S_T is unchanged. The residual of the zero-extended
cavity eigenfunction is still exactly its inner-cap boundary functional:
the outer deformation is disjoint from its support. The fixed-sphere
H1 -> L4 trace inequality and cap area O(h²) give dual norm Ch^(3/2).
Consequently

    ||w_j-phi_j||_H1 <= C(h^(3/2)+||B||),
    ||Z_h(f,0)|| <= Ch³.                                 (2.1)

Differentiating the Schur form cancels the differentiated lift terms
because they have zero moments. The inner affine derivative is unchanged
on the cavity; replacing w_j by phi_j in it costs O(h^(3/2)+||B||).
Its leading map on real symmetric matrices is

    L(H)=-(2k²/5)(2H+tr(H)I),
    L^(-1)(Y)=-(5/(4k²))Y+(tr(Y)/(4k²))I.                 (2.2)

The second B derivative is uniformly bounded. This supplies the same
real contraction, uniformly in the whole f ball, for the target t_h² A.
It gives B_h(f)=O(h³) and retains all orders of the actual real shift.

For its holomorphic parameter extension use two outgoing forms: Z^+
and its coefficient-reflected Z^-(f,B)=overline(Z^+(bar f,bar B)).
Define Z^R=(Z^++Z^-)/2. This is holomorphic, and equals entrywise Re Z
on real parameters. The contraction with Z^R, whose derivative has the
same invertible leading L, is holomorphic in complex f and has the same
O(h³) bound. Its real branch is precisely the physically required root.
This avoids applying a complex holomorphic theorem directly to a Re
operation. No second cavity-eigenvalue equation is imposed.

For real f the source appendix's exact identities follow directly from
the same moment equations and Green flux, with all transformed volume
forces included:

    U_h=w_h^phys alpha_h+v_h,
    Z_h alpha_h=b_h, b_(h,j)=4pi F_(h,j)(-e),
    -Im_H Z_h=k F_h^*F_h.                                (2.3)

Each w_j has the transported, moment-determined cavity volume source;
it is not a homogeneous outgoing total field. The symmetry of Z_h
makes its radiation Gram real symmetric. The plane and all off-diagonal
Gram terms in (2.3) are fixed by the actual body.

Let r_big>0 be smaller than

    rho/(4C_0), 1/(4C_1),
    1/(4 C_form C_comp),                                 (2.4)

where C_comp is the complete complementary inverse bound at f=B=0
and C_form bounds the coefficient perturbation per unit parameter norm.
Also shrink it to retain the fixed small B-ball contraction. These are
constants of fixed specified operators, independent of h and of an
unknown second wall. Further source-matrix restrictions are given in
§4. The inequalities in (2.4) define an actual positive geometric radius;
they are not an assumed phase inverse or residual-dependent radius.

## 3. Uniform normalized columns on a complex function ball

This is the extra estimate needed before differentiating a singular
limit. Finite-h shape differentiability alone does not establish it.
We prove the relative source limit uniformly for complex ||f||<r_big
and ||B||<c h², reducing r_big and c by fixed factors when necessary.

### 3.1 Receiver estimate with the entire deformed exterior

Cut the reference tubes at axial distance Mh from each end, M>4 fixed.
The receiver consists of their outer stubs, all rounded outer mouths,
and the complete exterior up to S_T, pulled back by Psi_f. On its
homogeneous outgoing receiving solutions u with arbitrary cut-disk traces,

    Re a_(out,f)(u,u) >= c_out ||u||_H1².                  (3.1)

Here is the uniform argument, including complex f. Reflect each cut
trace through a length-h cylinder and cut off one more h inward.
Transverse Poincare controls the h^(-1) cutoff derivative. This gives
a fixed-ambient H1 extension with a uniform bound. Its positive
gradient plus complete Laplace outer-sphere form controls H1, as in
the source proof. The transformed principal coefficients differ from
identity by at most C r_big, so their real part retains that coercivity.

If (3.1) failed along h_n->0, take unit-norm receiving solutions with
real energy tending to zero or negative. A bounded analytic f ball is
relatively compact in every real C^j norm by its exponential harmonic
tail. After a subsequence f_n converges in these norms to f_*. A weak
ambient limit vanishes inside the reference S_L and has zero trace there.
The tests avoiding the six points are dense: a cutoff about a point in
three dimensions has gradient energy O(radius). The limit solves the
complete zero-wall filled-exterior problem with the f_* coefficients.
That operator is invertible by the fixed small perturbation in §2,
also when f_* is complex. The limit is zero. Compact mass and the
compact difference between outgoing and Laplace outer DtN then vanish,
leaving positive principal energy bounded below, a contradiction.
Uniformity on the parameter ball follows by the same sequential proof.
No real positive energy on the entire resonant body is being claimed.

### 3.2 Weight and the actual noncylindrical tube error

Use weight exp(b_h s), b_h=mu/h-C_*, between the cuts and its constant
terminal value on the whole receiver. Take C_* larger than every fixed
aperture-action offset mu beta_p plus a fixed positive margin.
In dimensionless coordinates the unperturbed transverse form satisfies

    mu²/a_p²-(1+b_h²) >= c/h.                             (3.2)

The inner complex B metric perturbation is O(h²), and costs O(1) after
multiplication by b_h². The exposed functional metric on a tube is
O(r_big h^5) by (1.2), and costs O(h³). Both are paid by (3.2).
The original complete inlet flux is O(h³): rescale by h, divide the
lift by h, use (2.1) and transverse Poincare, then the fixed-cylinder
interior H2 trace estimate. The unchanged source has no support on
this cut. Integrating the weighted equation over tubes and receiver,
all internal conormal terms cancel, including the true junctions.
Using (3.1) gives

    ||w_j||_(H1(receiver)) <= C h^(3/2) exp(-mu/h).         (3.3)

This holds throughout the complex parameter ball. The full pulled-back
S_L trace g_(h,j) is supported only on the original six caps; their area
is O(h²). The fixed L4 trace estimate applied to the receiver extension
therefore yields

    ||g_(h,j)||_L1(S_L) <= C h³ exp(-mu/h)=C t_h.           (3.4)

For identification of the leading mass at B=0, it is necessary to
handle the small but nonzero functional tube metric, not to use a
straight-cylinder ODE on a deformed tube. Keep the exact receiver and
the actual inlet traces, and replace the coefficient metric only on the
between-cut tube by identity. Let u be the actual field and u0 the
resulting transmission solution. The difference has zero inlet trace.
Write E(v) for the positive weighted energy supplied by (3.1)--(3.2).
It controls axial derivatives and h^(-1)||v||²; transverse Poincare
and the subtracted b_h² term give

    ||weighted grad v|| + b_h||weighted v||
                                               <= C h^(-1/2) E(v)^(1/2).

The coefficient difference is at most C r_big h^5. Its full weak
forcing, tested on the weighted difference, is consequently at most

    C r_big h^4 E(u)^(1/2) E(u-u0)^(1/2).

Thus E(u-u0)^(1/2)<=C r_big h^4 E(u)^(1/2). Since E(u)<=Ch³,
the receiver H1 error has (3.3) multiplied by O(h^4), and its L1
aperture-trace error is O(h^4 t_h). The comparison problem exists by
the same positive weighted estimate with prescribed inlet traces;
a length-h lift of those traces and Lax--Milgram on the zero-inlet
space give existence. This argument retains the full transverse space,
not only its first component. Coefficients on the interface may jump:
the auxiliary weak problem imposes their exact conormal matching.

### 3.3 Full cell limits, and uniformity over functions

At the inner pole the map Psi_f is identity. The H1 aperture bound (2.1),
rescaled by h and using the global L6 bound for the zero-extended
correction, identifies every limit with the same harmonic entrance cell.
Its sole growing half-space slope is q sigma delta_ij/k, because the
entire cavity moment eigenspace is unchanged. Its first decaying-mode
coefficient divided by h is -(q/k)sigma delta_ij A_in.

Use the exact modal ODE on the auxiliary straight tubes from §3.2.
All nonfirst incoming modes at the receiving cell have relative energy
bounded by a polynomial in h^(-1) times

    exp(-(sqrt(lambda_2)-mu)(1-2Mh)/a_p),

by the full cylinder two-end operator. This tends to zero. Reflected
modes are retained. The first action is
sqrt(mu²/a_p²-1)=mu/h-mu beta_p+O(h). The O(h^4) relative comparison
error just proved transfers this assertion to the actual tube.

The receiver field divided by h exp(-mu/h), blown up by a_p about its
mouth, has uniformly bounded local and half-space gradient energy by
(3.3). Its coefficients and its lip converge to the identity disk cell
by (1.1). The other ports go to infinity under this blowup; their full
interaction is still in (3.1). They cannot add a nonzero zero-trace
finite-energy harmonic solution to the limiting half-space. The
complete exit cell therefore has incident coefficient
-(q/k)sigma delta_ij A_in exp(mu beta_p), and trace f_out times this
coefficient, with

    f_out=(sqrt(-Delta_D)+Lambda_halfspace)^(-1)(2mu psi_1),
    integral f_out=2mu A_in.

Finite-energy uniqueness follows by testing the difference with itself
through cutoffs. Compact H1-to-L2 trace convergence on the scaled disk
identifies its full mass. The rounded rim has vanishing scaled area
and a uniform L4 bound. Restoring physical area gives

    t_h^(-1) integral_(E_p) g_(h,j) dS
                         -> gamma sigma delta_ij exp(mu beta_p). (3.5)

The boundary surface Jacobian at the fixed pole is one. Thus (3.5)
uses the same delta mass whether expressed in pulled-back area or
physical area on Gamma_f. All arguments hold for the complexified
equations: the limiting cells have real identity coefficients and
the complete exterior perturbation is invertible. For any sequence
of complex f in the ball, compactness in every needed real C^j norm
gives a convergent subsequence, and the unique local cell limit is
unchanged. This proves uniform convergence in (3.5), not just
convergence for each fixed f.

### 3.4 Full exterior transfer in the stated topology

The complete exterior-of-filled-sphere Dirichlet solution operator,
pulled back by Psi_f, has a smooth Poisson kernel in its boundary
variable when evaluated on a fixed sphere S_a, a=L+2rho, outside the
support. Its C^j kernel bounds are uniform on the small complex f ball.
One construction is to subtract a localized fundamental solution with
pole on S_a, solve its compactly supported forcing with the fixed
zero-wall inverse, and take its boundary conormal derivative. The
forcing and pole are separated from S_L. Fixed smooth-boundary elliptic
estimates then give the uniform boundary derivatives. Differentiating
the fixed inverse by its Neumann series shows holomorphy in f of this
kernel. The Green representation holds first for smooth boundary data
and extends to L1 by these separated smooth kernel bounds.

Consequently (3.4)--(3.5) give w_j/t_h -> H_(f,j), uniformly in each
fixed H^N(S_a). Replacing the boundary kernel on a cap by its center
value costs at most Ch ||g||_1/t_h=O(h). All far-field derivatives
converge too, using the complete outgoing sphere expansion at S_a.
For b>a its multiplier in degree l is

    E_l(a,b)=h_l^(1)(kb)/h_l^(1)(ka).

The explicit spherical Hankel formula in the source appendix gives
|E_l(a,b)|<=C(a/b)^(l+1), with all low modes included separately.
For tau<log(b/a), the factor exp(tau l)(1+l)^s E_l(a,b)
is bounded from any fixed Sobolev input to the target Hilbert sequence
space. Hence the convergence is in the full Y_tau^s norm, with a
uniform small error eta_h ->0. This pays a positive analytic output
width; it is not an assertion at or beyond the sharp sphere distance.

Finally the normalized column maps and aperture traces are holomorphic
on ||B||<c h², with uniform Ct_h bounds. Cauchy's formula gives their
B derivatives bounded by Ct_h/h², uniformly in complex f. Substitution
of the actual root B_h(f)=O(h³) changes normalized columns by O(h).
Thus the asserted convergence holds at that same exactly retuned root.
The old real-Schur constraint and the new functional limit have not
been imposed on different geometries.

## 4. Actual unit-plane field and operator-norm differentiation

Let Hhat_h=w_h^phys/t_h, Fhat_h=F_h/t_h, Ghat_h=Fhat_h^*Fhat_h and
bhat_h=4pi Fhat_h(-e) on the real parameter ball. By §3 these converge
uniformly to H_f,F_f,G_f,b_f in their complete collar, pointwise far-field
and L2 norms. Complexify the star products by reflecting the parameter
coefficients, so they are holomorphic on the complex ball. Uniform
column convergence gives uniform convergence of these complexifications
as well. Their real restrictions are the actual physical Grams.

The limiting Gram at f=0 is positive: a zero radiating combination of
the three columns is zero outside S_L by its outgoing spherical
coefficients, and its six distinct boundary atoms then have zero
coefficients. Let g_*>0 be its least eigenvalue. For fixed real A,
M_0=A-ikG_0 has inverse norm at most 1/(kg_*). Shrink r_big so that

    ||G_f-G_0|| < g_*/4

also on its complexification. The inverse Neumann criterion with M_0
then bounds (A-ikG_f)^(-1) uniformly there. For sufficiently small h
the same is true for Ghat_h. The exact real radiation identity (2.3)
and its holomorphic extension give

    chat_h=t_h alpha_h=(A-ikGhat_h)^(-1)bhat_h.             (4.1)

This is a consequence of the fixed original plane, not a choice of
complex resonant amplitudes.

The filled-body total field pulled back by Psi_f belongs to the
limiting complementary space, extended by zero inside S_L. Its defect
in the actual perforated problem is its smooth normal derivative paired
only with the six small caps. The same L4 trace estimate bounds it by
Ch^(3/2), uniformly on the complex parameter ball. Applying the complete
complement inverse yields ||v_h-V_f||_H1<=Ch^(3/2). The separated Poisson
kernel and fixed-sphere propagation of §3.4 give the same convergence
in Y_tau^s. Hence, for a fixed larger complex ball, there is epsilon_h->0
such that

    sup ||U_h[f]-W_f||_(Y_tau^s) <= epsilon_h,
    epsilon_h <= C(h^(3/2)+eta_h+h).                       (4.2)

One may choose r_*=r_big/4, with the supremum in (4.2) valid on
||f||<r_big. For unit g in the complexified X_sigma, the one-variable
circle f+z g, |z|=r_big/4, remains in that ball whenever ||f||<=r_*.
Cauchy's integral formula for the Y_tau^s-valued difference gives

    ||D U_h[f]-D W_f||_(X_sigma -> Y_tau^s)
                                      <=4epsilon_h/r_big. (4.3)

It gives analogous estimates for the separated columns and coefficients.
Thus differentiation is justified in the topology actually stated,
uniformly over all control directions. No exchange of a merely
pointwise limit and a derivative has occurred. The estimates provide
no rate for the compactness error eta_h and no inverse for the phase
operator; these are distinct issues.

For an independently specified real analytic wall Sigma in the exterior
collar, its holomorphic parametrization on a sufficiently small positive
complex neighborhood stays in the convergent complex region of a fixed
outgoing sphere expansion. Taking a smaller width if necessary is a
bounded evaluation map from the same fixed exterior field space.
The same derivative formulas and convergence therefore hold there,
with constants depending on this specified geometry and its chosen
complex neighborhood. This does not furnish a uniform neighborhood
for an unknown wall or a whole-wall inverse.

## 5. The derivative with every linked physical quantity retained

Differentiate the filled total field at f=0. Its incident plane is fixed,
so its outgoing Eulerian derivative has boundary data -f q_V,
q_V=partial_r V_0|S_L. Thus dV[f]=-P(f q_V).

The column H_(f,j) is the exterior field with a fixed signed sum of
Dirac boundary masses at the six fixed points. For a smooth approximation
to a boundary delta, differentiation of its transported boundary trace
gives -f Lambda_L times that trace, together with the trace-transport,
point-motion and surface-Jacobian terms. The latter terms tend to zero
here: f and its first jets vanish at each center. The product with
Lambda_L delta is unambiguous and integrable because f vanishes through
order five. To pass to the limit, pair Lambda_L delta with f times a
smooth test. This product vanishes to sufficient order that the
finite-part subtraction is zero; the off-center kernel is integrable
against it. Smooth approximating data therefore converge to the same
distributional product. Exterior Poisson evaluation is continuous on
these distributions on every separated collar. This proves

    dH_j[f]=-P(f Lambda_L Tr H_j).                         (5.1)

All column changes, including their far fields, are present. On real
parameter lines differentiate c_f=(A-ikG_f)^(-1)b_f. Since A is fixed,

    dc[f]=(A-ikG)^(-1)(db[f]+ik dG[f]c),
    db_j[f]=4pi (dH_j[f])^infinity(-e),
    dG[f]=(dF[f])^*F+F^*dF[f].                            (5.2)

Adding dV+(dH)c+H dc gives

    D W[0]f=-P(f q0)+H dc[f],
    q0=q_V+Lambda_L(sum_p m_p delta_(y_p)).                (5.3)

Equations (4.1)--(4.3) show that (5.3) is the actual finite-h limit
after exact retuning, including the B_h derivative. In particular
dB_h is not assigned independently or dropped on the ground that it
is finite dimensional. Its complete column contribution was controlled
before differentiation; its coefficient contribution is exactly in
the derivative of (4.1). The smooth complementary field derivative
is the term -P(f q_V) in (5.3).

For the obstruction fix the round27 physical orientation with Hc nonzero;
then at least one m_p is nonzero. This is chosen through its original
plane load, not by prescribing c. The quotient operator T f=-P(f q0) has infinite-dimensional range
modulo the three complex columns H. To see this without counting
parameters, choose infinitely many linearly independent real spherical
polynomials p_n and consider f_n=f_3 p_n. If a finite linear combination
of T f_n were a point-source field, its S_L distributional trace says
-q0 f_3 sum a_n p_n is supported at the six points. It is a function,
and is nonzero on an open wall patch unless the analytic polynomial
sum a_n p_n vanishes there: q0 has a nonzero active-port leading term
as computed next, and f_3 is nonzero on an adjacent punctured open set.
Analytic uniqueness for polynomials forces all coefficients to vanish.
This is an independence argument for the full function response, not
an assertion about the scalar phase-projected range.

At a prescribed wall Sigma put r=partial_nu W|Sigma. Adding its real
normal velocity g gives T f+H dc+r g. Multiplication by conjugate(r)
and taking the imaginary part yields the real operator (S8) and its
finite term. This formula does not divide by r. At an actual whole
zero wall its zeros require the additional full complex matching
conditions and smooth extension of the real velocity; these do not
follow merely from the projected equation. Native fact
ccec61f8b1a236b2, parts 1--3, already records these distinctions and
the forced mean-zero compatibility when there really is a matching
pair. Its pair hypotheses have not been supplied here. Its part 4
pointwise generic rank does not give an analytic inverse on a whole wall.

## 6. Why the exposed mechanism avoids the channel factor

The direct term in (5.3) is the ordinary exterior Poisson propagation
of a real multiplier times an actual, geometry-determined normal
distribution. It has no factor exp(-mu/h). The normalized coefficient
c is O(1), as is q_V on regular wall patches. A control supported away
from the mouths therefore acts by an order-one exterior response in
the limiting equation. High angular frequencies still suffer the
ordinary propagation decay between separated exterior surfaces.

In the analytic finite-jet family, the deformation of the positive
outer tube portions is O(h^6) and its metric perturbation O(h^5),
but their possibly very large unnormalized resonant fields have not
been estimated by an absolute smallness argument. The weighted
comparison in §3.2 and the exact root in §2 pay their effects. This is
the distinction from transporting an arbitrary cavity-wall function
through the full long passage. It does not say that changing f without
the jet restrictions preserves a common scale: a nonzero center value
can change a channel action by order f(y_p)/h. Those moving-center
families need their own normalization and are not excluded here.

## 7. Explicit local normal singularity and what finite jets remove

This calculation uses only complete spherical series, not the earlier
non-spherical-root card's complex-cone continuation argument.
Let lambda_l=k(h_l^(1))'(kL)/h_l^(1)(kL), so Lambda_L has that multiplier.
For z=kL fixed, the Hankel recurrence gives

    lambda_l=-(l+1)/L+k h_(l-1)^(1)(z)/h_l^(1)(z).

The complete fixed-z large-order estimate from the elementary finite
Hankel expression is h_(l-1)/h_l=O(1/l). Applying the recurrence once
more, in the form

    h_(l-1)/h_l = z/[2l-1-z h_(l-2)/h_(l-1)],

proves the sharper estimate

    lambda_l=-(l+1)/L+k²L/(2l-1)+O(l^(-3)).               (7.1)

Finitely many low degrees are separated; no Hankel denominator vanishes
at positive real z, by the j_l,y_l Wronskian. The remainder's boundary
kernel has an absolutely convergent series since its degree multiplicity
is 2l+1 and |P_l(t)|<=1 for real t in [-1,1]. It is bounded.

The leading Laplace exterior Poisson kernel, normalized with surface
area at y, is exactly

    P_Lap(r omega,L a)=(r²-L²)/(4pi L |r omega-L a|³).

This follows by summing its complete multipliers (L/r)^(l+1) with the
Legendre generating function. For omega!=a its outward radial derivative
at r=L is 1/(2pi |L omega-L a|³).

For the correction k²L/(2l-1), its degree coefficient is proportional to
(2l+1)/(2l-1)=1+2/(2l-1). The Abel sum of sum_(l>=0)P_l(t) is
[2(1-t)]^(-1/2). The second summand has at most logarithmic growth
at t=1: use 1/(2l-1)=integral_0^1 s^(2l-2)ds for l>=1 and the
generating function. After subtracting its l=0 term the s=0 integrand
is bounded; near s=1 it is bounded by a constant times
[(1-s)²+(1-t)]^(-1/2). Its integral is O(1+|log(1-t)|).
The representation agrees with the smooth off-diagonal DtN kernel by
Abel convergence and its distributional spherical expansion.
Therefore near a specified port, away from its center,

    Lambda_L delta_(y_p)(y)
      =1/(2pi |y-y_p|³)+O(|y-y_p|^(-1)+|log |y-y_p||+1). (7.2)

The other five port terms and q_V are smooth near this point. The filled
ball total field has full superexponential angular coefficients, so q_V
is analytic there. From (S5), at an active port m_p!=0,

    q0(y)=m_p/(2pi |y-y_p|³)+O(|y-y_p|^(-1)+|log |y-y_p||+1). (7.3)

Distributionally the order-one DtN singularity may be expressed by a
finite-part integral and contact terms of order at most one. If a smooth
f vanishes to order at least two, f(y)|y-y_p|^(-3) is locally integrable
in the two-dimensional surface measure, and these subtractions vanish
when paired with f times a test. Our order-six restriction more than
pays this. It removes nonintegrable products and point-motion/contact
terms; it does not erase the full off-point conormal singularity.

At a=+e_1 use z=(omega_2,omega_3) and omega_1=sqrt(1-|z|²). For (S9),

    f_M=|z|^(2M)(1-z_1²)^M(1-z_2²)^M,
    |L omega-L e_1|=L|z|(1+O(|z|²)).

Hence

    f_M q0=C_p |z|^(2M-3)+O(|z|^(2M-1)(1+|log |z||))
                          + a smooth term vanishing to order 2M,
    C_p=m_p/(2pi L³) !=0.                                (7.4)

The same formula holds in the other five rotated charts. Restrict to
z=(t,0). The exponent n=2M-3 is a positive odd integer. A C^n function
with (7.4) would have all Taylor coefficients below order n zero and
would have the same limiting coefficient of t^n from both sides; here
the two limits are C_p and -C_p. Thus it is not C^n, in particular not
real analytic. The error in (7.4) is o(|t|^n), so it cannot change this
contradiction. No numerical calculation is involved.

For any other fixed finite vanishing order, raising M gives an example
which meets that restriction but still has a finite differentiability
cusp. Requiring an analytic f flat to every order at one point would
force f=0 on the connected sphere. We do not infer that no other analytic
weighted formulation or phase cancellation can work.

## 8. Exact-width obstruction for the complete first operator

On S_b the exterior sphere Poisson map has the exact multipliers

    E_l=h_l^(1)(kb)/h_l^(1)(kL).

The full fixed-argument expansion gives, with delta_b=log(b/L),

    E_l=(L/b)^(l+1)(1+O(1/l)).                            (8.1)

All E_l are nonzero. Consequently, for every sigma'>0 and every fixed
polynomial Sobolev order s,

    P g in Y_(delta_b+sigma')^s
                    if and only if g in A_(sigma')^s(S_L), (8.2)

including distributions g when either side is first defined by its
spherical coefficients. The factors exp(delta_b l)E_l and their
inverses are bounded after the finite head is included. Exponentially
weighted spherical coefficients imply real analyticity: derivative
series on each chart converge with factorial bounds by their polynomial
degree estimates, or equivalently by complex rotation of each harmonic.

Apply (8.2) to g=-f_M q0. Formula (7.4) shows g is not analytic,
so it cannot belong to any A_(sigma')^s with sigma'>0. Adding any
finite combination of boundary delta derivatives cannot make it
analytic: off the port points it is still the same function; the
purported analytic boundary function would extend this punctured cusp,
contradicting the two one-sided Taylor limits in (7.4). Inverting the
Poisson multipliers therefore proves (S10), including its allowance for
finite point-source corrections. The retained H dc is one such term.

This is failure of a specified scaled analytic mapping bound, not
failure of the unscaled complete outgoing Dirichlet solution map.
For each tau<log(b/(L+2rho)), §4 has already supplied a bounded real
operator X_sigma -> Y_tau^s and its same-geometry limit. Increasing
the target width to delta_b+sigma' is the false step. In particular
one cannot use the exact propagation gain delta_b to transport a
positive input analytic width through multiplication by q0 as if q0
were an analytic multiplier on the complete sphere.

## 9. Finite-h scaled obstruction and its precise strength

At f=0 define T_h as in the statement by subtracting only the derivative
of the three resonant coefficients, while keeping the column derivative
times chat_h and the full complement derivative. From §4,

    T_h -> T in L(X_sigma,Y_tau^s),
    Hhat_h -> H in Y_tau^s,                              (9.1)

for the positive lower widths just proved. The three limiting columns
are independent on S_b: zero trace would yield zero outgoing exterior
field and then zero distinct point-source traces on S_L. Therefore
there is c_b>0 with ||Hhat_h z||_(Y_tau^s)>=c_b|z| for small h.

Suppose (S11) failed. Then along a subsequence h_n->0 there are z_n
such that T_(h_n)f_M+Hhat_(h_n)z_n has bounded norm in the stronger
Hilbert space Y_(delta_b+sigma')^s. It is consequently bounded in
Y_tau^s. The bounded T_h f_M and the just-proved finite-dimensional
lower bound force z_n bounded. Select a subsequence z_n->z.
The strong lower-width limit is T f_M+H z by (9.1). Weak compactness
in the stronger Hilbert space puts the same limit in
Y_(delta_b+sigma')^s. This contradicts §8. Thus the infimum diverges,
with the extended-norm convention if some traces do not belong to the
stronger space individually.

The coefficients z_n were allowed to be arbitrary for this obstruction;
the physical derivative is the particular linked choice from (5.2).
Allowing those extra finite coefficients cannot weaken the contradiction.
This argument is a concrete range/topology test, not a claim that an
abstract right inverse of the whole wall map exists or fails in every
possible space.

## 10. The unpaid phase estimate and the original-pair boundary

For a hypothetical analytic whole outer zero wall the actual required
operator is (S8), together with its finite term, all critical-zero
conditions and the real outer displacement. On any noncritical patch,
its kernel is explicitly

    -Im[conjugate(r(x)) P(x,y) q0(y)].                    (10.1)

This displays three distinct issues. First, exterior propagation over
a geometric gap has an angular exponential cost even though there is
no long-channel factor. Second, q0 has the port conormal singularities
just computed; finite jets regularize them only to a finite order.
Third, the two physical phases in (10.1) can align or vanish. More
precisely, at a particular active port define the actual function

    C_p(x)=Im[conjugate(r(x)) m_p P(x,y_p)].

Taylor expansion of the separated smooth P kernel and (7.3) give

    kernel_(10.1)(x,y)=-C_p(x)/(2pi |y-y_p|³)
                                      +O(|y-y_p|^(-2)),

uniformly for x on a fixed compact wall. A zero of C_p removes this
leading port-phase coefficient at x; a zero of r removes the entire
projected row. Neither C_p nor r is an independent source control, and
no lower bound for the complete projected operator follows from their
nonvanishing at some points. Other port and distributed directions may
still contribute where one C_p vanishes. These are specific features
to be resolved by a full phase estimate, not a no-range theorem.

Attempts to apply R019's exact analytic normalization fail at a definite
earlier bound: its full normal multipliers were analytic on the required
complex neighborhoods, whereas (7.4)--(8.2) disprove that bound here.
R019 also had a certified all-mode projected inverse and finite
compatibility mechanism at a special nonconstant-phase auxiliary base.
No such full operator estimate has been supplied for (10.1), and the
functional family alone does not create a root. The full response
obstruction is not automatically an obstruction after a specially
chosen phase projection; cancellations must be proved, with its own
independently specified domain, range, geometric complex radius and
nonlinear estimates. They are not assumed here.

The first still-unpaid construction input is an independent phase-range
estimate at a genuine whole-wall candidate, in a space accommodating
the actual port singular coefficients, together with a positive
nonlinear radius and control of the complete physical residual in that
range. The weaker error (4.3) cannot substitute for it. Nor is there
currently a model root or arbitrary-residual approximation to consume
such an estimate. The absence of these inputs is not a no-root theorem.

The assignment's bounded outcome is therefore the actual functional
family, its full operator and weaker analytic same-geometry limit,
and the explicit stronger-scale obstruction (S10)--(S11). The current
source-plus-exposed-control route is **uncertain** beyond this boundary.
There is no complete original-pair residual payment, no exact second
whole zero wall, and no two-body equality of the full original FF4 in
this manuscript. The original CB counterexample/uniqueness problem
remains open in this branch. No new direction, gate or actor is started.
