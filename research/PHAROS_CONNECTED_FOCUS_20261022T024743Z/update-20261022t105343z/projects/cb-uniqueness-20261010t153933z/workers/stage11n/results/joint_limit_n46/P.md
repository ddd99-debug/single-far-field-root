# Proof attempt and exact stopping point

execution_backend: PHAROS. stage11n, round46. AUTHOR_UNVERIFIED.
This is one internal argument. None of its new statements is used as a
verified predecessor. Accepted inputs are cited by fact_id; A42 and
R2B33 are read as author methods and their used smooth steps are
reconstructed here. Their stronger analytic assertions are not silently
imported.

## 1. Freeze the actual design and retain the full response

Use accepted 0344a2af43a272ae, including its accepted be009316fe50f7a8
construction, at one final design. Write tau=tau_h=h³exp(-mu/h).
In the physical variables of that construction let w_h be the row of
three moment-normalized lifts, Z_h their symmetric outgoing Schur
matrix, v_h the complete complementary original-plane field, and
alpha_h the actual three coefficients. Then, on G_C,
U_h=v_h+w_h alpha_h,
H_h=tau^(-1)w_h, M_h=tau^(-2)Z_h, c_h=tau alpha_h,
U_h=v_h+H_hc_h.                                             (P1)
These are the full fields, including their complete outgoing extension.
The exact moment sources in the cavity cancel in the sum U_h.

The accepted same-root statements give
H_h -> H^+ in C³-to-Y operator norm,
v_h -> V in Y,
M_h -> M=A-ikG, c_h -> c=M^(-1)b,
b_j=4pi F_j(-d), G=F*F real symmetric positive definite.     (P2)
In particular M is invertible: for z in C³,
|z*Mz| >= |Im(z*Mz)|=k z*Gz >= k lambda_min(G)|z|²,
so ||M^(-1)|| <= 1/(k lambda_min(G)).
The same bound with twice the constant holds for M_h for small h.
This is a normalized matrix inverse, not a bound for the complete
physical Dirichlet inverse on arbitrary inputs.

The exact prescribed real A and all three columns remain fixed.
Even though c_3=0, an arbitrary response datum usually has a nonzero
third feedback coefficient. It may not be deleted.

Let a be a complex smooth trace supported in P. Extend it into a fixed
collar of P, disjoint from the cavity and all mouths. A chartwise
decaying Fourier extension, multiplied by a fixed partition of unity,
has H¹ norm at most C||a||_H^(1/2) and all three moments zero.
Subtract the zero-wall, zero-moment solution supplied by the complete
complement inverse in accepted be009, proof §4. Denote the result R_h a.
It has the required trace, zero moments, and zero form pairing with
every member of the complete complement. Its ambient extension has
H¹ norm at most C||a||_H^(1/2), with C independent of h at this design.
The finite moment volume source in R_h a is retained.

On Gamma its trace differs from a only at the actual apertures.
Their total physical area is O(h²). The fixed-Gamma trace estimate
H¹ -> H^(1/2)(Gamma) -> L⁴(Gamma), followed by Holder, gives
||Tr_Gamma R_h a-a||_L¹ <= C h^(3/2)||a||_H^(1/2).           (P3)
The accepted full Poisson kernel-to-Y bound therefore gives
||R_h a-P_C^+a||_Y <= C h^(3/2)||a||_H^(1/2).               (P4)
Here the field is homogeneous on G_C. There is no claim that the
complementary field alone is homogeneous in the hidden cavity.

Put kappa_h=partial_nu w_h|P and K_h=tau^(-1)kappa_h.
The actual full outgoing homogeneous solution E_(D_h)^+a has moment
vector eta satisfying
Z_h eta=integral_P kappa_h a dS.                            (P5)
To verify the sign, apply the bilinear Green identity to a lift w_h,j
and E_(D_h)^+a for -Delta-k². The fluid normal at the wall is -nu.
The wall term is -integral a kappa_h,j; the volume term is
-sum_i (Z_h)_ij eta_i. The outgoing/outgoing outer Wronskian is zero.
Symmetry of Z_h gives (P5). Subtracting w_h eta leaves precisely R_h a.
Consequently, on the entire fluid with the two component sources
canceling, and hence also on G_C,
E_(D_h)^+a=R_h a+H_h M_h^(-1) integral_P K_h a dS.            (P6)

The accepted aperture masses, their bounded total variation, and their
concentration at all y_p imply K_h -> K^+ in C¹(closure(P)).
Indeed the source and observation surface patches are separated.
The full kernel partial_nu,x P_y(x) and the needed derivatives are
smooth on their compact product. Pairing the normalized aperture
measures with these kernels gives this convergence directly.
The same argument applies to the complete background; alternatively
the exposed q convergence is explicitly supplied by accepted0344.
Thus q_h -> q in C¹(closure(P)), and the protected lower bound for
|q_h| is independent of h.

Combining (P2), (P4), (P6), and the finite-dimensional inverse bound
proves (1) in S and, for a in a fixed supported H^(1/2) space,
||E_(D_h)^+a-E_*a||_Y <= omega(h)||a||_H^(1/2),
omega(h)->0.                                               (P7)
One may enlarge omega to include the C¹ convergence of q_h and 1/q_h.
For fixed real f,r supported in P,
||E_(D_h)^+a_h(f,r)-E_*a_*(f,r)||_Y
 <= omega_1(h)(||f||_C²+||r||_C²), omega_1(h)->0.             (P8)
Products and division here use only the fixed positive margin on P.
This is an unretuned response. The complete effects of the induced
load, reaction matrix and radiation Gram are already encoded by (P6);
one may not add an arbitrary resonant coefficient or remove that term.

## 2. The complete endpoint algebra

For a smooth function u near all mouths define the real-row readout
R u=sum_p r_p u(y_p) in C³. For alpha in C³ define the boundary measure
D alpha=sum_p (r_p^t alpha) delta_(y_p).
The trace of H^+alpha is D alpha; this equality is distributional.
Put H^-=conjugate(H^+), M^-=conjugate(M)=A+ikG.

Accepted0344, proof (5.4), supplies the full radiative kernel identity
Im[partial_nu,x P_y^+(x)]
 =k integral_(S²) conjugate(P_x^infty(theta))P_y^infty(theta)dtheta.
It is smooth even when x=y, is real symmetric in x,y, and includes
every far-field direction. Thus H^+-H^- has zero distributional
Dirichlet trace and smooth conormal on the entire housing. Its local
singular source parts cancel. The corresponding homogeneous
zero-trace solution is smooth up to the wall, including the endpoints:
one can apply boundary regularity to the difference after the common
delta source has been canceled, or the same full Green-kernel
difference representation. In particular the following readout is
well-defined, without multiplying endpoint singularities:
R partial_nu(H^+-H^-)=2ikG.                                (P9)

The original coefficient-one reciprocity identity of accepted be009,
proof (2.2), gives, also at the point-trace kernels,
R partial_nu V=b.                                         (P10)
Equations (P9), (P10), and Mc=b imply
R partial_nu[V+(H^+-H^-)c]
 =b+2ikGc=M^-c.                                           (P11)
This is the endpoint cancellation that a filled-housing adjoint would
miss. It uses both the original load and the entire Gram. No endpoint
constant or resonant amplitude is freely chosen.

The map D is injective. If D alpha=0, then H^+alpha=P_C^+(D alpha)=0,
so alpha*G alpha=0 and alpha=0. This checks that all three coefficient
conditions are visible in the finite endpoint distributions.

## 3. Derive the limiting trace adjoint

Let lambda be any complex H^(-1/2) density on the complete Sigma_t.
Let v_0 be the incoming full Dirichlet surface-source solution for C:
(Delta+k²)v_0=-lambda delta_(Sigma_t), v_0|Gamma=0.
This solution is constructed by the incoming free single layer minus
its full incoming Dirichlet correction on Gamma. It is locally H¹,
homogeneous away from Sigma_t, smooth near all of Gamma, and has
jumps [v_0]=0, [partial_(N_t)v_0]=-lambda. The bounded fixed exterior
inverse used in accepted be009 applies here after complex conjugation.
Set a_0=partial_nu v_0|Gamma.

Define
beta_j=integral_(Sigma_t) H_j^- lambda,
alpha=(M^-)^(-1)beta,
v_lambda=v_0+H^-alpha, a_lambda=partial_nu v_lambda|P.         (P12)
The pairings with lambda are legitimate because Sigma_t and all mouths
are separated. Incoming Green reciprocity gives beta=R a_0:
the normal derivative of the incoming Dirichlet Green representation
at y_p is the incoming Poisson kernel P_(y_p)^- evaluated on Sigma_t.
This also fixes the sign of beta.

v_lambda has the SAME surface-source jumps at Sigma_t, is incoming
outside, and has boundary trace D alpha. It is not an H¹ field at a
mouth, and no such assertion is needed. This singular field is the
adjoint of E_*, not the zero-trace filled-housing field v_0 alone.

For a smooth complex trace a supported in P, the outgoing/incoming
pairing for P_C^+ gives
integral_(Sigma_t) (P_C^+a) conjugate(lambda)
 =integral_P a conjugate(a_0).
The feedback in (1) contributes
[integral_P K^+a]^t M^(-1) conjugate(beta).
M is symmetric. Conjugating the coefficient in (P12) consequently
gives the exact real transpose
[E_*a|Sigma_t,lambda]_R
 =Re integral_P a conjugate(a_lambda).                     (P13)
For a=a_*(f,r),
[K_*(f,r),lambda]_R
 =-integral_P f Re(q conjugate(a_lambda))
   +(1/4)integral_P r Im(a_lambda/q).                       (P14)
All surface areas in this formula are physical areas.

If lambda annihilates the joint range, arbitrary real f imply
Re(a_lambda/q)=0 on P. Real compact tests r with zero total integral
imply Im(a_lambda/q) is one real constant, say c_lambda.
For the latter assertion choose a fixed real psi supported in P with
integral one and test r=varphi-(integral varphi)psi.
This works for a disconnected P as well; only one mean condition was
imposed. Therefore a_lambda=i c_lambda q on P.

Both v_lambda and i c_lambda U_* have zero Dirichlet trace on P.
Their difference has zero Cauchy data there and solves homogeneous
Helmholtz in the connected shell B_t\closure(C). Zero extension across
a smaller source-free patch has no distributional jump. Interior
unique continuation, entirely inside that shell, gives
v_lambda=i c_lambda U_* on B_t\closure(C).                  (P15)
This argument never crosses or deletes a mouth. The endpoints are on
Gamma, not inside the shell. It implies, in particular, the equality
D alpha=i c_lambda D c of all boundary distributions, and injectivity
of D yields alpha=i c_lambda c.

The common trace at Sigma_t is i c_lambda T_*.
Incoming exterior uniqueness makes the outside field
i c_lambda E_t^-T_*. The derivative jump is therefore
-lambda=i c_lambda(Lambda_t^-T_*-Q_*).
Thus every annihilator is c_lambda lambda_*.

For the converse, define v by iU_* in the shell and iE_t^-T_* outside
Sigma_t. Its trace is continuous and its derivative jump is -lambda_*.
Subtract iH^-c. On the shell this difference is
i[V+(H^+-H^-)c]; it is smooth up to the WHOLE housing and has zero
Dirichlet trace there, with no surviving endpoint distribution.
Outside it is incoming. It is therefore exactly the filled-housing
source solution v_0 for lambda_*. By (P11),
beta=R a_0=i M^-c, so the feedback in (P12) is alpha=ic.
Thus this piecewise v is the ACTUAL limiting adjoint, and
a_(lambda_*)=iq on P. Formula (P14) vanishes precisely because
integral r=0. This proves the converse with every endpoint condition.

If lambda_*=0, the actual U_* and the incoming E_t^-T_* have equal
Cauchy data at Sigma_t. They agree in the connected outer exterior.
But the latter is O(1/|x|), while U_*=p+O(1/|x|). Along an unbounded
ray this contradicts |p|=1. Hence lambda_* is nonzero. We have proved
the exact trace annihilator (3), including the complete point-source
feedback and the original nonoutgoing background.

## 4. Reconstruct the needed outer preparation in smooth norms

This section proves only the smooth outer-wall statements used below.
It does not borrow R2B33's stronger analytic-domain conclusion.

Choose a complete normal collar C_(8a_o) about Sigma contained in the
accepted real K, with 8a_o<delta/8, and choose t_pre<a_o.
The graph x=y+tN(y) is a complete embedded wall for these t. A compact
ambient extension supported in this fixed collar is a diffeomorphism,
identity near every D_h and a fixed large exterior sphere. It preserves
the material, boundary, exterior and shell connectedness, and the
positive gap from D_h. No condition t<<h² occurs.

For completeness, the exterior inverse for B_t can be controlled in
fixed Sobolev spaces independently of h. On the bounded region up to
that sphere, impose its COMPLETE outgoing or incoming DtN. At t=0
the weak form is Fredholm: the positive gradient-plus-Laplace-DtN
form controls H¹ and the Helmholtz mass and DtN corrections are compact,
as in accepted be009 §4. A homogeneous zero-wall solution has zero
far field by imaginary energy, hence vanishes by the full exterior
radiation uniqueness and continuation. The inverse therefore exists.
After pulling back by the fixed collar diffeomorphism, the coefficients
are twice differentiable in t in every fixed smooth norm. Their form
difference is O(t), so a Neumann series yields a fixed interval with
bounded inverses and two t derivatives. Difference quotients satisfy
the differentiated equations on that same fixed space. Local boundary
and interior derivative estimates on the fixed smooth wall charts
then give the needed fixed Sobolev trace estimates. This concerns the
outer body B_t only, not any inverse of D_h.

Let q_B=partial_N U_B, beta_B=Im(conjugate(q_B)Lambda_B^-q_B), and
p_q=k||F_(E_B^+q_B)||²/(16pi²).
q_B is not identically zero: otherwise U_B has zero Cauchy data on a
wall patch, contradicting its coefficient-one plane at infinity.
Exterior uniqueness then gives p_q>0.

Here is the moving-DtN derivative calculation. For a fixed physical
field U, write T=U|Sigma, Q=partial_N U, v=E^-T and R=partial_N v.
Under constant normal speed one, the Eulerian derivative of v has
boundary value Q-R, because the transported trace must remain that
of the same fixed U. Hence v'=E^-(Q-R).
With H the mean curvature and L_Sigma=Delta_Sigma+k², Helmholtz in
normal coordinates gives
dot T=Q, dot Q=-HQ-L_Sigma T,
dot R=Lambda^-(Q-R)-HR-L_Sigma T.
At U=U_B, T=R=0, so
dot T=q_B, dot R=Lambda_B^-q_B,
dot[Im(conjugate(Q)R)]=beta_B.                              (P16)
The actual area Jacobian J_t=det(I+t D_Sigma N) contributes nothing
to the derivative of the mean at this zero-trace base.

Full outgoing reciprocity and the radiation identity give
integral_Sigma beta_B=-p_q<0.                              (P17)
For the sign, conjugation changes Lambda^+ to Lambda^-;
bilinear transpose symmetry changes the conjugated datum back to
q_B. Thus the integral is the negative of
Im integral conjugate(q_B)Lambda_B^+q_B, equal to -p_q.

The actual fields U_h and U_* differ from U_B on C_(8a_o) by the
frozen seed error. The accepted Y bound, with Cauchy derivatives in
its fixed complex neighborhood, supplies a bound e in the finitely
many smooth norms used in this calculation. It is an upper bound for
these ACTUAL fields, not an independent parameter that can subsequently
be made arbitrarily small. With all outer constants fixed, (P16),
continuity of the complete moving solves, and two t derivatives yield
Delta_j pulled back=t beta_B+O(e+t²),
integral_(Sigma_t)Delta_j=-t p_q+O(e+t²),
Pi_j<=C(e+t)²,                                             (P18)
for j=h,* and small h. The estimates hold in any stated fixed finite
smooth norm after using the corresponding finite number of derivatives
of the accepted field error.

Choose t>0 small enough that the t² term in the mean is at most
p_q t/4. Then require the actual e term to be at most p_q t/4.
These constants depend only on the fixed outer data. They can be
fixed before asking accepted0344 for a sufficiently accurate design.
Once the design has been chosen, no further improvement of its bias
is inferred by sending h to zero.
For such an eligible frozen design,
integral Delta_j<=-p_q t/2,
integral Delta_j²>=p_q²t²/(8 area(Sigma)).                       (P19)
The second follows from Cauchy-Schwarz and area(Sigma_t)<=2area(Sigma).
This proves the actual nonvanishing needed to define sigma_j. It also
gives ||sigma_j||_C^m<=C_(m,B)(e+t)³/t²=O(t) for fixed m when e<=ct.
Shrinking the fixed t interval makes its actual real graph over
Sigma_t legal and separated from D_h. This is a permissible observation
motion, not a zero boundary.

The given family U_h -> U_* in Y yields convergence of T_h,Q_h and
their fixed derivatives on Sigma_t. Its complete outer DtN and
far-field maps are fixed. Therefore Delta_h -> Delta_*, Pi_h -> Pi_*,
sigma_h -> sigma_* and z_h -> z_* in H^(1/2), in fact in every fixed
finite smooth norm. It also yields exterior convergence of Z_h to Z_*
on fixed compact subsets of G_(B_t), by its fixed full inverse.
No assertion about the inward edge of the original K follows from
this exterior conclusion.

## 5. Prove compatibility for the ACTUAL corrected target

For each h>0 integrate the real Helmholtz energy of the actual U_h
over the WHOLE shell B_t\closure(D_h). Its imaginary part is
Im integral_(Sigma_t) conjugate(T_h)Q_h=0.                  (P20)
The inner contribution vanishes because U_h has zero trace on its
entire actual boundary. All hidden fluid and all mouths are retained.
Passing to the limit uses the strong traces just established and gives
the same identity for T_*,Q_*. It does not integrate through the
singular endpoint field U_* at Gamma.

Both U_(B_t)-U_j and E_t^+(-T_j) are outgoing for the same fixed
coefficient-one incident plane and have the same boundary trace.
Exterior uniqueness proves the exact identities (2).
For j=* the limiting source work is still
Q_*=j_(p,t)+Lambda_t^+T_*,
j_(p,t)=partial_(N_t)p-Lambda_t^+(p|Sigma_t)
       =partial_(N_t)U_(B_t).                             (P21)
The term j_(p,t) cannot be removed.

Using (P20), transpose reciprocity, and the entire FF4 radiation
identity gives
ell_*(T_*)=-Pi_*,
ell_*(Q_*sigma)=integral_(Sigma_t)sigma Delta_*.
For example conjugate(lambda_*)=-i conjugate(Q_*)
+i Lambda_t^+conjugate(T_*); substituting this expression verifies both
signs directly. Equivalently
Im integral conjugate(T_*)j_(p,t)=-Pi_*.
The canonical sigma_* satisfies integral sigma_*Delta_*=Pi_* by its
definition with the actual area. Thus
ell_*(z_*)=Pi_*-Pi_*=0.                                   (P22)
This proves compatibility of the actual finite-design target; the
unremoved residual H^+c-P_C^+g has not been set to zero.

## 6. What follows uniformly in h, and in which norm

Hahn-Banach separation in the real Hilbert trace space H_t says that
a vector belongs to the closure of the joint smooth-control range
exactly when it annihilates the annihilator. Equations (3) and (P22)
therefore give z_* in that trace closure.

Suppose d_*=||z_*||_H_t>0. Choose one smooth real supported pair f,r,
integral r=0, for which
||K_*(f,r)-z_*||_H_t<kappa d_*/4.
The chosen pair has a finite C^s norm for every fixed s. This bound
depends on the actual frozen target and the frozen operator, but not
on h. Formula (P8), restriction from the original Y to the real
Sigma_t, and z_h -> z_* make
||E_(D_h)^+a_h(f,r)|Sigma_t-z_h||_H_t<kappa d_*/2
and ||z_h||_H_t>d_*/2 for all sufficiently small h. Taking slightly
strict inequalities gives the desired relative bound kappa.
No exchange of a fixed-h dense-range assertion with a singular limit
has occurred: the limiting operator was proved and its own annihilator
classified before selecting the single pair.

No moment correction is needed in physical coordinates. On P,
partial D_h=Gamma exactly and dS_h=dS exactly, so integral r remains
zero. If one reexpresses the same density in a moving chart with area
J_h dx, its coordinate representative must carry the actual J_h factor;
a prescribed reference density is transported by J_0/J_h. In the
current fixed housing chart J_h=J_0. The factor 1/4 in a_h is unchanged.
There is no estimate for an oscillatory graph or its nonlinear
realization here; accepted N37 retains its fixed-body sequence scope.

If d_*=0, exterior uniqueness makes Z_*=0 on G_(B_t).
The convergence proved here gives z_h=o(1) absolutely, but no relation
between the error of zero profiles and kappa||z_h|| when z_h is nonzero.
This case is not an exact pair and is not silently converted to the
nonzero branch.

## 7. Test the attempted promotion to the frozen full Y

There are two direct attempts.

Attempt A is to invoke the R2B33 continuation and then control the
original Y by a smaller inner trace. Its actual supplied domains do
not fit. In the reconciliation card, 8a_o<delta/8, b<a_o/16,
and t<=b/4. R2B33's stated field extends through the full C_(2b) and a
complex neighborhood of C_b; its stronger displayed norm is on those
new domains. Because 2b<delta/512, this is far shallower than the
inner edge of K at depth delta/4. The unchanged symbol “full collar”
in two papers does not identify their domains. The card explicitly
chooses a NEW common X_out on a smaller collar. That is useful for
its own stated interface, but does not prove the frozen-Y claim here.

Attempt B is to use only (P22) and the trace closure, then upgrade the
approximation analytically. An outgoing error estimate on Sigma_t
controls its exterior, not an arbitrary inward continuation through
the whole K. Neither the error field nor its target has a paid
continuation to an enclosing surface lying INSIDE all of K with the
required complex separation. Thus the bounded exterior solution map
cannot provide that upgrade.

A direct diagnostic shows that this missing hypothesis is substantive.
Choose a real point x_0 in the inner part of K, at normal depth
delta/8 from Sigma. With the card's choices it lies strictly deeper
than C_(2b), but strictly outside closure(C). Let
Phi_(x_0)(x)=exp(ik|x-x_0|)/(4pi|x-x_0|).
It is outgoing and homogeneous on G_(B_t) and on the supplied small
collar, with finite norms there, but is singular at x_0 in K.

Choose nonnegative smooth psi supported in P, not zero, and set
a=i q psi. By the already derived adjoint formula,
ell_*(E_*a|Sigma_t)=integral_P |q|²psi>0.
The field V_0=E_*a is smooth at x_0, homogeneous on G_C, and belongs
to the original Y by (1) and the accepted kernel bounds. Define
Z_test=Phi_(x_0)
 -[ell_*(Phi_(x_0)|Sigma_t)/ell_*(V_0|Sigma_t)] V_0.           (P23)
The ratio is real. Hence ell_*(Z_test|Sigma_t)=0 exactly.
The singularity at x_0 remains, because V_0 is smooth there.
Multiplying (P23) by any positive small real number makes every norm
on the supplied smaller collar and its full FF4 as small as desired,
while it still has no homogeneous continuation across x_0.
This proves that small-collar smallness, outgoingness and the exact
real flux compatibility cannot alone imply membership in the
original full Y.

Z_test is only a logical test of Attempt B. It is NOT asserted to
equal (2), to arise from the accepted original plane, or to be a legal
physical perturbation. It supplies no counterexample to the actual
target's stronger continuation. That actual question remains unpaid.

For clarity, even the exact full-Y annihilator cannot be replaced by
(3) without an additional argument. In the real Banach ambient
H^infty(O_eta) x C(S²), take a continuous real functional L and its
complex-linear extension L_C(v)=L(v)-iL(iv). With the actual kernel
J_y=P_y^++H^+M^(-1)K^+(y), all three columns included, define
k_L(y)=L_C(J_y).
A direct test of f and mean-zero r says EXACTLY
L annihilates the joint full-Y response
 iff k_L(y)=-i c_L conjugate(q(y)) on P
 for some single real constant c_L.                       (P24)
This follows by the same two real tests as (P14).
Equation (P24) is an exact kernel characterization, not a proof that
the full-Y dual reduces to the surface densities of §3. Functionals
on the boundary of the complex observation domain require their own
representation or a valid stronger-domain reduction. In particular
we have not proved L(Z_*)=0 for every such L, because Z_* has not yet
been placed in that domain. Presenting (P24) alone as target
compatibility would be only a reformulation; this packet does not
claim otherwise.

## 8. Bounded outcome and remaining arrow

The unretuned complete limiting operator, its exact trace annihilator,
all endpoint constraints, the true scalar equation, the original
source work, and the actual trace target compatibility have an
integrated author proof above. They explain why the buried-cap
transmission argument is not transferable to this exposed class.

The first unproved SAME-TARGET arrow for the requested frozen Y is:
the actual expression (2), with its fixed nonzero design bias and
canonical scalar, has a common continuation to the whole original
observation domain (with sufficient margin for the desired norm),
and converges there as h tends to zero. Alternatively one would need
a direct full-Y dual/approximation proof for that actual target which
does not require such a stronger continuation. Neither is supplied
here. The cited smaller-collar results do not state it.

This is a precise failure of the present proof probe, not a theorem
that the actual control task is impossible. No new Gevrey estimate,
physical prescribed-amplitude step, retuned nonlinear estimate,
changing-design comparison, convergent zero-wall process or exact
original pair is claimed. The bounded task ends here without a gate
or an automatic successor.
