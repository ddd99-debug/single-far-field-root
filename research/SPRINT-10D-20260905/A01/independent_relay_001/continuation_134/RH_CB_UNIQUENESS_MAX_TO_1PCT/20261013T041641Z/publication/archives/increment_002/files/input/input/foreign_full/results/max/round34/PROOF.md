# Proof: complete geometric-current and source-budget comparison

The fact-graph predecessors are edce6d1507222d53 and
4cd51a75ed22d09d. The first supplies the actual compact-wall source
formula, smooth own-wall regularity, optical/force/strict-forward
identities, and its precisely conditional collar consumer. The second
supplies equality on E and the general filled H_0^1 entrance, at the
scope of arbitrary smooth original pairs with connected own exteriors.
No collar hypothesis is used to justify that general entrance.
No unpublished manuscript, MAIN17 or MAIN18 is used as a premise.

The signs in every own-exterior divergence theorem below are -nu_j on
the complete inner wall and +omega on S_R. All limits use the same
original-origin spheres and the original coefficient-one p.

## 1. Weak filled interface and current

For clarity, the mechanism of the accepted filled entrance in
4cd51a75ed22d09d is as follows. Away from the two original walls,
membership in a material or a component of common fluid is locally
constant. Thus boundary(O_j) is contained in Gamma_1 union Gamma_2.
The field vanishes on its own wall. A boundary point of O_j inside G_j
is on boundary(E) and the other original wall, so equality on E and
continuity up to that other wall force U_j=0 there. The zero extension
of U_j through its smooth own wall is Lipschitz on any fixed enclosing
ball, by the bounded smooth one-sided derivatives and zero trace.
Hence |u_j(x)|<=C dist(x,boundary O_j). If a distance cutoff removes
the strip of width epsilon, its derivative times u_j is bounded
uniformly and supported on a strip whose volume tends to zero.
The remaining cutoff errors in H^1 also tend to zero. Interior
mollification gives H_0^1(O_j), with its variational equation
integral_Oj grad u_j.grad conjugate(phi)
                 =k^2 integral_Oj u_j conjugate(phi).
This is the accepted construction, not an application of smooth
boundary regularity to O_j. All its components and all its eigenmodes
remain. Equality of the fields was only on E.

Fix any such O,u. Multiplication by a smooth function on its compact
closure preserves H_0^1, by the defining approximation. Test its weak
equation with chi u for a real compactly supported smooth chi. The
imaginary part is integral_O Im(conjugate u grad u).grad chi=0.
The zero-extended current is in L^1 by Cauchy--Schwarz and has bounded
support. This proves its distributional conservation on all R^3,
including the full interface.

Fubini gives an L^1, compactly supported function
J(t)=integral_(d-perp) j_u(td+y).d dy. Choose a transverse cutoff
identically one on the support of the current and test conservation
against that cutoff times an arbitrary compact smooth function of t.
Then integral J(t)chi'(t)dt=0. A one-dimensional distribution with
zero derivative is constant; an L^1 compactly supported constant is
zero. One can see the first assertion without regularity by convolving
J with an approximate identity: every resulting smooth function has
zero derivative, and passage to L^1 gives the assertion.

Thus integral_O h(t)j_u.d=0 for every smooth h on its t-range.
The algebraic identity
|(partial_t-ik)u|^2=|u_t|^2+k^2|u|^2-2k j_u.d
and the real part of the weak test h u give
integral h(|grad u|^2-k^2|u|^2)=(1/2)integral h''|u|^2.
Here integral h' Re(u_t conjugate u)=-(1/2)integral h''|u|^2
uses the H_0^1 zero extension; no filled boundary integral is introduced.
Subtract the transverse gradient energy to obtain part 1's weighted
identity. Approximation proves it also for the C^2 weights f' used
there.

The gauge equation is
Delta z+2ik partial_t z=0, so
Delta a=2k b_t, Delta b=-2k a_t.
Direct differentiation gives div T(U)=0 and div j_U=0 in own fluid.
Expanding grad U=p(grad z+ikdz) gives
j_U=Im(conjugate z grad z)+k|z|^2d
and, with exact cancellation of these current terms,
P(U)=2Re(grad z conjugate z_t)-|grad z|^2d.
Its d-component is |z_t|^2-|grad_perp z|^2, equal to
|v|^2-|grad_perp U|^2. At the whole own wall z=0 and
grad U=q_j nu_j, so P(U_j).nu_j=delta_j|q_j|^2.
Integrating div(fP)=f'P.d on the smooth own truncation gives the
displayed f identity. Splitting its volume into E and O_j is valid by
4cd51a75ed22d09d, without identifying any hidden-fluid values.
Apply the weak weighted identity with h=f' to evaluate A_j[f].

For f_lambda'=exp(lambda t), expand the square:
integral |partial_t(exp(lambda t/2)u)|^2
 =integral exp(lambda t)|u_t|^2
  +lambda integral exp(lambda t)Re(u_t conjugate u)
  +(lambda^2/4)integral exp(lambda t)|u|^2
 =integral exp(lambda t)|u_t|^2
                   -(lambda^2/4)integral exp(lambda t)|u|^2.
The weak zero-extension integration just proved justifies the second
equality even on the rough O. Twice this quantity is A_j[f_lambda].

## 2. Smooth actual far expansion and the forward exponential endpoint

Use the accepted source equation U_j=p-S_jq_j from edce6d1507222d53.
On a large sphere the source variable ranges over a fixed compact
smooth surface. Taylor expansion of
|r omega-z|=r sqrt(1-2omega.z/r+|z|^2/r^2)
and of its exponential and reciprocal is uniform, with any fixed
number of angular derivatives. Radial derivatives of the remainders
follow from the same expansion. It gives
s(r omega)=exp(ikr)[A(omega)/r+B(omega)/r^2+O(r^-3)].
Substitution in the Helmholtz equation shows
Delta_S2 A-2ik B=0, hence B=Delta_S2 A/(2ik).
This is not a hypothesis on an arbitrary uniform far remainder.

Write A_r=A+B/r+O(r^-2), so that
h=p^-1 s=exp(ik(r-t))A_r/r,
partial_r A_r=O(r^-2) with smooth uniform angular derivatives.
Put C_r=partial_r A_r-A_r/r. Computing the gradient and its d- and
radial components gives
grad h=exp(ik(r-t))/r
       [ik(omega-d)A_r+C_r omega+r^-1 grad_S2 A_r],
partial_t h=exp(ik(r-t))/r
       [-ik(1-mu)A_r+mu C_r+r^-1 D_S A_r],
partial_r h=exp(ik(r-t))/r[ik(1-mu)A_r+C_r].
Insert them in P. The resulting exact expression is
r^2 P.omega=
 -2k^2(1-mu)|A_r|^2+(2k/r)Im(conjugate(A_r)D_S A_r)
 -2k(1-mu)Im(conjugate(A_r)partial_r A_r)
 +mu|C_r|^2+(2/r)Re(C_r conjugate(D_S A_r))
                         -(mu/r^2)|grad_S2 A_r|^2.
In particular
r^2 P.omega=-2k^2(1-mu)|A_r|^2
 +(2k/r)Im(conjugate(A_r)D_S A_r)+O(r^-2)+O((1-mu)r^-2).
This explicit remainder is why the forward weighted limit is justified.

For the affine weight its leading term yields
integral_SR tP.omega=-2k^2 R integral_S2 mu(1-mu)|A|^2+O(1).
The definitions give
2E_D/k-Fwd=-2k^2 integral_S2 mu(1-mu)|A|^2.
The filled and wall terms for f=t are fixed finite constants, proving
the affine rate.

For the exponential limit, average over rotations about d. In polar
angle theta, D_S=-sin(theta)partial_theta. The averaged scalar
Im(conjugate(A_r)D_S A_r) is O(1-mu) near mu=1, uniformly in r:
the vector field D_S vanishes at the pole, and its first order tangent
Taylor terms have zero rotational average; every remaining term is
O(theta^2). The average of |A_r|^2 is
|A(d)|^2+O(1-mu)+O(r^-1). Away from a fixed cap the exponential is
smaller by exp(-c lambda R), which absorbs all fixed powers of R.

With eta=lambda R and v=1-mu, integration of
v exp(-eta v) on [0,2] gives
integral_S2 exp(eta mu)(1-mu)|A_r|^2
 =2pi exp(eta)|A(d)|^2/eta^2+O(exp(eta)/R^3).
The second term in the exact stress contributes
O(exp(eta)/(r eta^2))=O(exp(eta)/R^3).
The uniform O(r^-2) terms contribute O(exp(eta)/(r^2 eta)),
also O(exp(eta)/R^3); the w-weighted error is smaller.
Multiply by 1/lambda and the leading -2k^2, with r=R and
A(d)=F(d)/(4pi), to obtain
B_lambda(R)=-k^2|F(d)|^2 exp(lambda R)/(4pi lambda^3 R^2)
                                                    [1+O(R^-1)].
The accepted actual optical identity gives Im F(d)>0, so division by
this nonzero leading coefficient in the relative error is legitimate.
All constants here are for fixed lambda,k and actual source. The exact
weighted volume identity now gives the stated negative compensation.

## 3. Transverse stress with its actual cross term

Since Dy=Id-d tensor d and div y=2, contraction with the divergence-free
tensor T and differentiation of the scalar term give
div Q_perp(v)=2|grad_perp v|^2.
This computation holds for a Helmholtz solution v. As grad_perp p=0,
the divergence for U_j is 2|grad_perp s_j|^2.
The wall flux of Q_perp(U_j) is (y.nu_j)|q_j|^2. Therefore
2Y_E+2Y_j+W_perp,j=integral_SR Q_perp(U).omega.

The incident field satisfies Q_perp(p)=0 pointwise. The cross current
Q_cross=Q_perp(p+s)-Q_perp(s) has zero divergence. On the own wall,
s=-p and grad s=q_j nu_j-ikdp. Because d.y=0, expansion gives
(T(s)y).nu_j=(y.nu_j)|q_j|^2.
The scalar wall term is
2Re(conjugate(s)partial_nu_j s)=-2Re(conjugate(p)q_j).
Consequently Q_cross.nu_j=2Re(conjugate(p)q_j).
Integration on the own truncation gives exactly
integral_SR Q_cross.omega
 =2Re integral_Gamma_j conjugate(p)q_j=-2Re F(d).
The last equality is the complete accepted source representation at
the original origin. It holds at every enclosing R and is not replaced
by an outgoing norm.

Here is the full finite part of the remaining scattered stress.
For a sphere of radius R, set g=1-mu^2. The identities
y.grad s=Rg s_r-mu D_S s,
|grad s|^2=|s_r|^2+R^-2|grad_S2 s|^2
give exactly
Q_perp(s).omega
 =Rg(|s_r|^2+k^2|s|^2)-2mu Re(D_S s conjugate(s_r))
             -(g/R)|grad_S2 s|^2+2Re(conjugate(s)s_r).
Insert s=exp(ikR)(A/R+B/R^2+O(R^-3)) and its differentiated expansion,
then multiply by the sphere area R^2. The order R term is
2k^2 Rg|A|^2. The entire constant term is
4k^2 g Re(conjugate(A)B)-2k mu Im(conjugate(A)D_S A).
All remaining terms are O(R^-1), uniformly before angular integration:
the leading real part of ik|A|^2 is zero in the last scalar term.
Since B=Delta_S2 A/(2ik),
integral g Im(conjugate(A)Delta_S2 A)
 =-integral grad_S2 g.Im(conjugate(A)grad_S2 A)
 =2 integral mu Im(conjugate(A)D_S A).
There is no boundary on S^2 and grad_S2 g=-2mu(d-mu omega).
Thus the first constant integral is 4k integral mu Im(conjugate(A)D_S A),
leaving precisely C_F after the second one is subtracted.
Also k^2 integral g|A|^2=Fgap. This proves
B_perp^s(R)=2Fgap R+C_F+O(R^-1).
An exact volume-flux identity has furnished this expansion; no radial
integration of an uncontrolled r^-1 error is used. It therefore proves,
rather than assumes, the absence of a logarithmic term in Y_E.
Subtracting the two exact own-domain identities gives
W_perp,1+2Y_1=W_perp,2+2Y_2 with all filled terms present.

## 4. Gauge comparison and cancellation of the real forward term

On an own exterior write z=a+ib and define
K=b grad b-a grad a+2kab d.
The gauge equation gives
div K=|grad b|^2-|grad a|^2,
2|grad b|^2-|v|^2=|grad_perp U|^2+div K.
On the full own wall a=b=0, so K has zero trace. If h=p^-1s,
expanding a=1+Re h and b=Im h on a sphere gives the exact radial flux
K.omega=-Re[conjugate(p)(s_r+ikmu s)]
                         -Re[conjugate(p)^2 s s_r].
The first bracket is the radial Green current
conjugate(p)s_r-s partial_r conjugate(p), whose divergence is zero.
Its inner-wall integral is
integral_Gamma_j[conjugate(p)q_j-2ik delta_j]=-F(d),
because integral_Gamma_j nu_j=0 by the divergence theorem on the
bounded material. The outer K flux is consequently Re F(d)-H_R.

To bound H_R use the same smooth outgoing expansion:
R^2 conjugate(p)^2 s s_r
 =exp(2ikR(1-mu))[ik A^2+O(R^-1)]
with a uniformly smooth angular remainder and its first derivatives.
After rotational averaging its angular integral is an integral over
-1<=mu<=1 of a smooth coefficient with uniformly bounded derivative.
Integration by parts once in mu gives O(R^-1), retaining both endpoint
terms. The remainder contributes O(R^-1) even without cancellation.
Thus H_R=O(R^-1).

There is also an exact weak filled identity. The equation for
z=p^-1u on O and its zero trace allow the bilinear test z:
integral_O grad z.grad z=2ik integral_O z partial_t z=0.
Both equalities follow by H_0^1 approximation; the second is the
integral of partial_t(z^2)/2 for a compact zero extension.
The real part gives integral|grad a|^2=integral|grad b|^2.
Hence the filled integral of div K is zero and its full contribution
to integral[2|grad b|^2-|v|^2] is Y_j.

First integrate the K identity on the smooth own truncation, then
subtract this weak filled identity. It gives
S_E(R)=Y_E(R)+Re F(d)-H_R.
Combining it with the already evaluated transverse identity yields
2S_E=B_perp^s-2H_R-W_perp,j-2Y_j and its claimed finite part.
Thus the real forward term cancels only after its two exact
occurrences have both been computed. The decomposition of O_j into
M_j^fluid and H follows from the original material/fluid partition
apart from the two null walls; the field on H remains U_j separately.

## 5. Full variable-scalar stress and the meaning of the budget

For a real smooth vector V and scalar alpha, define
J_(V,alpha)(u)=T(u)V+alpha Re(conjugate(u)grad u)
                               -(1/2)|u|^2 grad alpha.
Expanding its divergence using Delta u=-k^2u gives exactly
div J=grad(conjugate u).[2sym(DV)+(alpha-div V)Id]grad u
                   +[k^2(div V-alpha)-(1/2)Delta alpha]|u|^2.
The two terms containing grad alpha.Re(conjugate u grad u) cancel.
At the entire zero Dirichlet wall only the tensor contribution remains,
and J.nu_j=(V.nu_j)|q_j|^2.

For method provenance this is the beta=0, alpha_paper=alpha/2
specialization of Lemmas 2.1--2.2 in E. A. Spence, I. V. Kamotski and
V. P. Smyshlyaev, Coercivity of Combined Boundary Integral Equations in
High-Frequency Scattering, author manuscript dated 5 February 2014,
printed pp.14--15, URL https://people.bath.ac.uk/eas25/SpKaSm13.pdf
(source key SKS2014; no identified arXiv id). The precise specialized
result used for comparison is: for a C^2 complex Helmholtz solution,
a real C^1 vector field and a real C^2 scalar, the displayed current
has the displayed divergence; on a bounded Lipschitz domain the
integrated equality holds when the field is C^1 up to the boundary,
the vector is continuous up to it with integrable derivatives and
the scalar is C^1 up to it with integrable Laplacian.
Their Lemmas 2.5--2.6, printed p.17, justify that integration.
The identity has been proved directly here. Our own smooth
truncations and smooth fields satisfy these hypotheses. The rough
filled sets were handled only by the preceding H_0^1 arguments.
No convexity or high-frequency coercivity result from this paper is
applied. Matlas did not return a matching theorem; the exact primary
author PDF and proofs were read instead.

The pointwise real symmetric inequality M>=-M_- and W>=-W_- explains
the definition of N. It includes separately every negative gradient
direction, negative potential, and negative complete-wall term.
Its quadratic forms are real on a complex gradient because M is real
symmetric. It is not permissible to cancel a negative matrix
contribution against a positive potential when bounding N.

## 6. Compact transverse dilation: the exact signed shell and natural cost

On A_R the base is (d,0), zeta=1. The difference current on S_R is
(epsilon/R)Q_perp(U), since chi=1 there and all its positive
derivatives vanish. It is zero on S_(2R), including the scalar-gradient
term, since chi and all its derivatives vanish there. Divergence on
A_R gives
integral_AR B_(VR,alphaR)(U)
                     =-(epsilon/R)integral_SR Q_perp(U).omega.
Parts 3--4 give its limiting value -2epsilon Fgap with O(R^-1) error.
On 2R0<r<R the perturbation is (epsilon/R)(y,2), whose divergence
density is exactly (2epsilon/R)|grad_perp U|^2. Its integral is
2epsilon Fgap+O(R^-1). The fixed inner transition has bounded
derivatives times epsilon/R, so it contributes O(R^-1).
It touches no original wall. Integration of the complete compact
difference current is zero, which also establishes exact signed
cancellation and extension invariance in this family.

For the natural scalar put tau=r/R, g=1-mu^2. Differentiation gives
d.M_R d=-(epsilon/R)tau chi' g,
W_R=(epsilon k^2/R)tau chi'g
                 -(epsilon/R^3)(chi''+2chi'/tau).
On the full shell the actual field and gradient are
U=p+O(R^-1), grad U=ikdp+O(R^-1).
For epsilon>0 keep the potential negative part, using (W_R)_- >=-W_R.
For epsilon<0 keep the matrix negative part, using (M_R)_- >=-M_R.
In the latter case the leading quadratic form is
-k^2 d.M_Rd; all mixed and scattered errors are O(R^-2) in density.
In both cases its integral is bounded below by
k^2|epsilon|R^2 integral_1^2(-chi')tau^3 d tau integral_S2 g-O(R).
The angular integral is 8pi/3. The scalar Laplacian costs only O(1).
This proves the stated natural-scalar lower bound on the full budget.
It does not contradict the finite signed shell limit, since the
opposite leading matrix/potential plane contributions cancel only
in the signed sum.

## 7. Scalar minimization and all mixed strain

For any real symmetric A, unit d and real c, diagonalize A. If its
eigenvalues are lambda_l and the squared d-projections are w_l,
then w_l>=0 and sum w_l=1. For c<=0,
max(-lambda_l-c,0)>=max(-lambda_l,0).
For c>=0,
max(-lambda_l-c,0)+c>=max(-lambda_l,0).
After multiplication by w_l and summation,
d.(A+c Id)_-d+c_+>=d.A_-d.
At c=0 there is equality, so zero is a pointwise minimizer of this
sum for fixed A. This uses every spectral component.

On the remote shell for the general scalar profile put
A_R^mat=2sym(DV_R), c_R=alpha_R-div V_R.
Then M_R=A_R^mat+c_R Id and W_R=-k^2c_R+O(R^-3).
The actual-field estimates above and M_R,c_R=O(R^-1) give
grad conjugate(U).(M_R)_-grad U+(W_R)_-|U|^2
                         >=k^2 d.(A_R^mat)_-d-O(R^-2).
Scalar negative part is a 1-Lipschitz function, which controls the
O(R^-3) potential error. No estimate of an outgoing-only field replaces
the incident plane in this inequality.

Away from y=0 use the orthonormal basis (d,e_rho,e_phi),
where e_rho=y/|y|. Define
A0=chi+tau chi'(1-mu^2),
C0=tau chi' mu sqrt(1-mu^2).
The d,e_rho block of A_R^mat is
(epsilon/R)[[0,C0],[C0,2A0]];
the remaining eigenvalue is 2epsilon chi/R and its eigenvector has
zero d-projection. The block eigenvalues before scaling are
A0 plus or minus sqrt(A0^2+C0^2).
Its absolute value has d,d entry C0^2/sqrt(A0^2+C0^2).
Since the d,d entry of the block itself is zero, its positive and
negative spectral expectations are equal. Thus for either sign of
epsilon
d.(A_R^mat)_-d
 =(|epsilon|/R)C0^2/[2sqrt(A0^2+C0^2)].
The value at A0=C0=0 extends continuously by zero.
No mixed strain entry is omitted.

Integrating gives the lower bound with I_chi. This integral is finite
because its integrand is continuous and bounded on a compact set.
It is strictly positive: chi' is negative on some open interval, and
mu can be restricted to (1/4,1/2), where C0 is nonzero on that interval.
The argument has constants depending on the fixed h but has a leading
coefficient independent of h. At the two endpoint spheres h=2 and 0
respectively with all derivatives constant, so the exact signed shell
identity is also unchanged. For a varying epsilon(R) the same shell
calculation has error at most C|epsilon(R)|R plus an O(|epsilon(R)|)
potential error. For large R the positive R^2 coefficient dominates.
Since all other contributions to N are nonnegative, bounded N implies
|epsilon(R)|<=C'/R^2. Its signed transverse effect therefore vanishes.

## 8. All nonzero fixed compact profiles and strict positivity

For the general Z,beta profiles, outside the fixed transition r<=2R0,
M_R=(epsilon/R)M_prof(x/R),
W_R=-(epsilon k^2/R)c(x/R)
                  -(epsilon/(2R^3))Delta_xi beta(x/R).
All profile derivatives and support radii are fixed. Write sigma for
sign(epsilon). Spectral homogeneity gives exactly
(M_R)_-=(|epsilon|/R)(sigma M_prof(x/R))_-.
Since U=p+O(r^-1) and grad U=ikdp+O(r^-1) there, the gradient density
differs from its plane value by at most
C R^-1(r^-1+r^-2). The potential has the same field error, and
replacing its negative part by (|epsilon|k^2/R)(sigma c)_+
adds at most C R^-3. Integration from 2R0 to C_0 R gives O(R)
for the field error and O(1) for the scalar Laplacian error.
The profiles vanish beyond that radius; the base coefficients already
vanish outside a fixed ball.

Inside the fixed transition all coefficient derivatives are uniformly
bounded as R grows, even if Z(0) is nonzero, so the actual-field budget
there is O(1). The fixed omitted Omega and every unchanged wall also
contribute O(1). This does not discard them: it bounds their complete
contribution at the order claimed. Changing variables x=R xi in the
plane term gives k^2|epsilon|R^2 I_sigma. The omitted fixed ball has
profile volume O(R^-3), affecting this leading expression by O(R^-1).
Together these estimates prove the full asymptotic with O(R) error.

It remains to prove strict positivity for every nontrivial profile,
not just a transverse subclass. Negating both profiles handles
sigma=-1, so suppose I_+=0. Its integrand is continuous and
nonnegative. Therefore everywhere c<=0 and d.(M_prof)_-d=0.
In particular d.M_prof d>=0. The identity
d.M_prof d-c=2partial_d(Z.d)
has a nonnegative left side. Its integral is zero by compact support
of Z. A continuous nonnegative function with integral zero vanishes,
so c=0, d.M_prof d=0 and partial_d(Z.d)=0 pointwise.
The positive and negative spectral expectations on d both vanish;
each spectral part is positive semidefinite, hence annihilates d.
Thus M_prof d=0. Compact support along each d-line and
partial_d(Z.d)=0 give Z.d=0. Now
M_prof d=partial_d Z+grad(Z.d)=partial_d Z=0,
so compact support along each d-line gives Z=0. Finally
c=beta-div Z=0 gives beta=0, contrary to the hypothesis.
This proves I_sigma>0 without an assumption about the direction of Z,
its divergence, or scalar adjustment.

## 9. Conditional consumer, original walls and exact limitations

Only now invoke the exact collar part of edce6d1507222d53. The local
parameters in this statement simply rename its parameters: c_i are
its a_i, epsilon_geo its epsilon, r_geo its r, and a_axis its rotation
axis. Every angle, side, lower actual jet, strict slope, no-extra-wall
and common-fluid hypothesis has been retained. Its accepted statements
give precisely C(s)>=P_s+E_s/2>0 and C(s)+L_j=-Fwd for the full
extension and complete own wall. They do not apply to an arbitrary
smooth crossing without this entrance.

Pointwise M>=-M_- and W>=-W_- yield the volume lower bound, and
V.nu_j>=-(-V.nu_j)_+ yields the complete-wall lower bound. Therefore
L_j>=-N_j-P_s and C+L_j>=E_s/2-N_j.
Inserting the accepted -Fwd equality gives
N_j>=E_s/2+Fwd. An independently obtained upper bound by E_s/2+E_D/k
would contradict the strictly positive Fgap. Neither the weighted
filled identities nor the remote profile test has proved such an
upper bound. The proposed complete L lower bound is equivalent,
using the same equality, to Fwd<=E_D/k, and part 3 identifies its
same-state rate as lim S_E/R<=0. These are conditional contrary
targets, not derived conclusions.

The complete wall phase-current equality is part 3 of
edce6d1507222d53 with its material-outward normals:
integral delta_j Im(conjugate(q_j)d_T,j.grad_Gamma_j q_j)=-kFgap.
The zero-filled plane current is instead the current of u_j itself;
its weak zero trace does not turn the phase of its normal derivative
into a nonnegative wall quantity. None of those derivatives or any
hidden-fluid component was deleted.

Parts 1--4 evaluate the exact compensation of the weighted comparisons;
parts 5--8 show why every fixed compact rescaled implementation pays
a positive quadratic negative-part budget on the unchanged incident
source. These conclusions concern the specified family and budget.
They give no sign for a different comparison in the fixed interaction
region, no assertion for changing profiles or noncompact cylindrical
ones, and no consequence of CB connectedness that would complete A2
or the original uniqueness theorem. This completes the integrated
comparison at its stated scope.

