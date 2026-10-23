# Proof and target-price audit

AUTHOR_UNVERIFIED. This is one integrated proof attempt. Internal steps below
are not separate facts. Its accepted predecessors are 0344a2af43a272ae,
be009316fe50f7a8 and 3079f11ab880c409. The physical interpretation of the
phase slot uses the exact fixed-body conclusion of 91c17995419db195,
without strengthening its amplitude or uniformity. No AUTHOR result
from N46, N47, N48, A42, R36 or R37 is a premise.

## 1. Fix the observer before the design and pay the comparison

B is contained in {|x|<40/k}, whereas the closure of A+ is separated
from {|x|<=44/k}. The complete outgoing exterior Dirichlet solver of B
maps H^(1/2)(Sigma) boundedly to H²(A+) and to H²(S²) in its FF4.
To see the derivative and full-angle assertions, use the complete
Dirichlet Green/Poisson kernel of the fixed smooth body B. Its receiver
variable and its boundary variable have positive separation on the
compact products in question. A fixed exterior inverse and interior
regularity bound its derivatives there. For the far field use the
complete Green representation on a fixed surrounding sphere; its
kernel exp(-ik theta·y) and each fixed angular derivative are bounded
on that sphere times the entire S². No spherical mode is suppressed.
Thus for a fixed constant C_E,
  ||E_B^+a||_Y+ <= C_E ||a||_H^(1/2)(Sigma).                 (P1)

The accepted seed norm Y_old controls a fixed complex neighborhood of
the whole Sigma. Cauchy estimates on its fixed positive margin control
the real H^(1/2) trace. Differences of the seed fields are outgoing
in G_B, so uniqueness and (P1) give
  ||w||_X <= ||w||_Y+ <= C_cmp ||w||_Y_old.                 (P2)
C_cmp is chosen using B and the original fixed complex collar before
any finite design or h. Only this forward comparison is used. We do
not recover an inward trace from the new exterior norm.

The physical outgoing sources and all observations remain complete.
The Hilbert closure defining X is a closed real subspace of the
product space. Restriction to an intermediate sphere inside A is
continuous in H². Outgoing trace representation then identifies the
far-field component of every limit with that of its exterior solution.
In particular no independent arbitrary far-field data are introduced
by taking the closure.

There is no claim about a physical update yet. The containing ball is
an a priori proposed corridor constraint compatible with the initial
seed; it is not a statement that a successful path has been found.

## 2. Radiation controls the scalar projection without inward recovery

Use the FF4 map F_B, and complex L² pairings linear in the first
argument. Accepted 3079f11ab880c409, proof §§7–8, gives bilinear
reciprocity, (Lambda_B^+)*=Lambda_B^-, and the outgoing flux identity.
Polarize the latter identity to obtain
  J_B=gamma F_B* F_B                                      (P3)
as a map H^(1/2)(Sigma) to H^(-1/2)(Sigma). This is an equality of
sesquilinear forms; it holds for complex, not just real, traces.
The smooth far-field source kernel also shows that F_B* maps L²(S²)
to C^j(Sigma) for every fixed j. This additional smoothing is not
an inverse estimate.

On G_B, U_D-U_B is outgoing with trace T. Complete exterior uniqueness
therefore gives
  U_D-U_B=E_B^+T, Q=q_B+Lambda_B^+T,
  lambda_D=i q_B-2 J_B T, F_B T=-F_R.                     (P4)
The original incident work is inside q_B, the actual same-plane
conormal of B. It is never replaced by a free density.

With chi=i q_B, equations (P3)–(P4) give
  |ell_D(chi)-m_B|
    =2|Re integral_Sigma chi overline(J_B T)|
    <=2 gamma ||F_B chi||_L² ||F_B T||_L²
    <=C_d e.                                             (P5)
The far-field part of X contains its L² norm. Thus (P5) needs no
bound on ||T||, no inverse continuation, and no assumption that T
is small on the physical wall.

The nonvanishing of q_B follows from zero-Cauchy continuation:
if it vanished identically, U_B and its material normal derivative
would vanish on a nonempty wall patch, forcing U_B=0 in its connected
exterior, contrary to p plus an outgoing field. Hence m_B>0. If
F_B chi vanished, Rellich and uniqueness would force E_B^+chi=0
and chi=0, the same contradiction. Thus C_d and both observation
norms of Z_0 are positive and finite.

At e<=m_B/(2C_d), d_D>=m_B/2. Accepted A36 gives
  ell_D(R|Sigma)=ell_D(-T)=Pi_D
                   =gamma||F_R||_L²².                    (P6)
Consequently the actual real alpha_D in S2 satisfies
  0<=alpha_D<=2gamma e²/m_B,
  ell_D((-R+alpha_D Z_0)|Sigma)=0.                        (P7)
Multiplying the first bound by the fixed X or Y+ norm of Z_0 proves
  ||Z_D+R||_X<=C_X e²,
  ||Z_D+R||_Y+<=C_+ e².                                  (P8)
At e<=1/(8C_X), the two-sided X bounds in S3 follow from the triangle
inequality. If e=0, R=0 in the observed exterior; outgoing uniqueness
gives R=0 in G_B, T=0, alpha_D=0 and Z_D=0. The zero-target price is
then zero. We never divide by e on that branch.

This projection is an analysis of the original target -R. It does
not move either body and does not implement Z_0 as another incidence.
An eventual physical implementation is allowed to leave alpha_D Z_0
in its final error; it must count that error.

## 3. Move the flux functional, not the physical wall

For a smooth outgoing w on G_B, reciprocity rewrites ell_D as
  ell_D(w|Sigma)
   =Im integral_Sigma{w partial_N bar(U_D)
                         -bar(U_D) partial_N w}.           (P9)
The expression is the imaginary part of a full Green Wronskian.
Both fields solve Helmholtz between Sigma and S_o, so the two surface
integrals, with material-to-exterior normals, agree. On S_o, let
T_o=U_D|S_o, Q_o=partial_n U_D|S_o and let Lambda_o^- be the full
incoming exterior sphere DtN. Since w is outgoing outside S_o,
  ell_D(w|Sigma)
   =Re integral_S_o w overline{i(Q_o-Lambda_o^-T_o)}.       (P10)
Trace from H²(A), followed by this fixed smooth pairing, is continuous.
It therefore defines the promised real functional on X. The same
identity holds by density whenever the field is represented in X.
This avoids incorrectly calling inward recovery a bounded map.

The true outer-body contribution has the scalar sensitivity
  b_D=Re(q_B bar(lambda_D))
      =-2Re(q_B overline(J_B T)),
  ell_D(-E_B^+(q_B f_B)|Sigma)=-integral_Sigma f_B b_D.     (P11)
In particular ||b_D||_C^j<=C_j e for each fixed j, by (P3) and the
smooth full far-field kernel. It is not
Im(bar(Q)Lambda_B^-T), which belongs to motion of an observation
trace. The two physical conormals have not been conflated.

For fixed relative accuracy eta>0, the scalar defect Pi_D=O(e²)
alone does not give a positive lower bound of order e on the price.
Indeed its dual numerator is Pi_D-eta||Z|| ||ell_D||, which need not
be positive. This observation is not an upper inverse estimate; the
other small singular directions of the real response remain.

## 4. The actual finite-design residual has a nonzero limit

Freeze a final finite design m of 0344. Use physical-area point-trace
kernels P_y^+ on Gamma_C=partial C. Let
  H_j^+=sum_p r_pj P_yp^+, F=(H^+)^infty, G=F*F>0,
  b_j=4pi F_j(-d), M=A_m-ikG, c=M^-1 b=rho(1,i,0)^t.
The far fields in this display are ordinary far fields, as in the
accepted seed; the factor 4pi converts them to FF4. G is real symmetric,
with all cross terms. The whole third column and equation remain.

At the same accepted root u_h let w_h be the three moment-normalized
lifts, Zmat_h their outgoing Schur matrix, v_h the complementary
original-plane field, and a_h their coefficients. Set
  tau_h=h³exp(-mu/h), H_h=tau_h^-1 w_h,
  M_h=tau_h^-2 Zmat_h, c_h=tau_h a_h.
The exact physical field is
  U_h=v_h+H_h c_h.                                       (P12)
The complete moment volume sources cancel in this sum. Accepted be009,
proof §§4–8, and 0344, proof §§6–7, give
  H_h->H^+, M_h->M, c_h->c, v_h->V=U_C                  (P13)
in the old complete observation norm for fields, and in matrix norm
for the finite matrices. The same-root complete aperture measures have
bounded total variation and converge weakly to every actual row's
point masses. Their kernels, differentiated any fixed number of
times on A+, remain bounded because of separation. Thus (P13) also
holds in Y+, including the full H² far field. Alternatively (P2)
transfers the field convergence through the fixed B solver.

Let W be the accepted continuation of U_B to G_C and g=W|Gamma_C.
Then W=V+P_C^+g. Define
  U_*=V+H^+c, R_*=W-U_*.
The actual residuals R_h=U_B-U_h converge to R_* in Y+ and in fixed
Sobolev traces on Sigma. This proves existence of the limit in S4.

Here its nonzero nature is source specific. If R_*=0 in X, its outgoing
field is zero on the open annulus, and unique continuation makes
W=U_* throughout connected G_C. Away from the finitely many endpoints
U_* has zero trace on Gamma_C, so g=0 there and, by continuity, on
all Gamma_C. This is impossible for the actual W. For completeness,
in toroidal coordinates (theta,phi,t), 0<t<delta, the layer B\bar C
has volume factor (a-t)(R0+(a-t)cos theta), with ratio minimum/maximum
at least 21/40. The normal coordinate has unit speed. The one-dimensional
Dirichlet inequality and nonnegative tangential energy yield
  integral_layer |grad v|²
     >=(21/40)pi² delta^-2 integral_layer |v|²
     >k² integral_layer |v|²                             (P14)
for zero trace on both walls; delta<=1/(2k). If g=0, W has zero
trace on both walls and its Helmholtz energy contradicts (P14) unless
W=0. Continuation then contradicts its coefficient-one plane at
infinity. This also rechecks the accepted be009 §1 nonzero-target input.
No positivity of a discarded finite-mode tail is being imported.

Thus e_*>0. By (P2), accepted0344 allows the design to be chosen first
so that its complete error, for all sufficiently small h, is less than
e_bar/(2C_cmp) in Y_old. This ensures e_h<e_bar/2 and e_*<=e_bar/2.
Freeze that design. This is only scalar eligibility and does not
qualify it against its own future control costs.

The coefficients in (P5)–(P8) are continuous under this convergence,
so alpha_h->alpha_* and Z_h->Z_* in Y+. The two-sided bound gives
||Z_*||_X>=(7/8)e_*>0. There is no unresolved zero-limit branch here.
The generic e=0 branch was already treated in §2.

Take h small enough that ||R_h-R_*||_Y+<=e_*/2. Then e_h>=e_*/2 and
  ||R_h||_Y+ <= ||R_*||_Y++e_*/2
              <=(2||R_*||_Y+/e_*+1)e_h.
Combine with (P8) and e_h<=e_bar to obtain S5. The divisor e_* is
proved positive, but no favorable lower bound across designs is
proved. In particular S5 cannot be called a uniform relative analytic
extension bound on a moving input class.

## 5. Rebuild the complete limiting exposed response

This section rebuilds the new step internally; it does not cite N46.

Choose P and K_P in a fixed smaller q_* annulus about the exposed
limiting transverse zero. Convergence q_h->q_* in C¹ on larger fixed
patches is accepted0344 §7. Reduce h so the same supports lie strictly
inside the q_h image annuli and |q_h|>=q_min>0 there. All physical
walls and surface measures agree exactly with Gamma_C on these
supports. Smooth mean-zero r there is allowed by the native N37
annular class for each fixed h; its full realization constants may
depend on that h.

For a complex trace a supported in K_P, take a fixed trace lift near
P, away from every mouth, cavity and tuning support. It has zero
three moments and H¹ norm at most C||a||_H^(1/2). Solve in the full
zero-moment complement using the uniform fixed-design complement
inverse from be009 §4. Denote the resulting affine zero-moment
field by R_h^c a. It has boundary trace a on P, zero on the rest
of the actual material wall, and satisfies the weak equation against
the whole zero-moment space. The moment forcing is retained. Its
ambient H¹ extension has norm at most C||a||_H^(1/2).

On Gamma_C its trace differs from a only on all actual aperture caps.
Their area is O(h²). The fixed-Gamma_C H¹ trace bound to H^(1/2),
the H^(1/2)->L⁴ surface embedding, and Holder give
  ||Tr_Gamma_C R_h^c a-a||_L¹
                   <=C h^(3/2)||a||_H^(1/2).               (P15)
The full Poisson operator on G_C sends this L¹ trace to Y+ with a
bounded norm, because all receiver and angular kernels are separated.
Hence
  ||R_h^c a-P_C^+a||_Y+
                   <=C h^(3/2)||a||_H^(1/2).               (P16)

Let kappa_h,j=partial_nu w_h,j|P and K_h=tau_h^-1 kappa_h.
The bilinear Green identity for -Delta-k² between a lift and the
complete homogeneous field E_Dh^+a gives, for its three moments beta,
  Zmat_h beta=integral_P kappa_h a dS.                    (P17)
Here beta_j=integral_K0 phi_j(E_Dh^+a composed T_u_h); equivalently
it is the physical integral against
sigma_j=(phi_j/det DT_u_h) composed T_u_h^-1. These are precisely
the seed's full pulled moments, not unweighted physical moments
after a non-volume-preserving retuning.
The fluid normal is -nu on the material wall: its boundary term is
+ integral a partial_nu w_h,j, which fixes the sign in (P17).
The outer outgoing/outgoing bilinear Wronskian vanishes. Subtract
the resulting lift combination to obtain the exact identity
  E_Dh^+a=R_h^c a+
                H_h M_h^-1 integral_P K_h a dS.            (P18)
No moment coefficient has been declared free.

The full normalized aperture measures and the separated conormal
kernel imply K_h->K^+=partial_nu H^+|P in C¹. The same representation
gives q_h->q_*=partial_nu(V+H^+c) in C¹, and higher fixed derivatives
if needed; only C¹ is used for multiplication on H^(1/2).
Since G>0, ||M^-1||<=1/(k lambda_min G), and M_h^-1 stays bounded.
Equations (P13), (P16) and (P18) prove the operator-norm limit
  E_Dh^+a -> E_*a
        :=P_C^+a+H^+ M^-1 integral_P K^+a dS               (P19)
from supported H^(1/2) data to Y+.

In particular, for fixed real smooth (f,r) supported in K_P and
integral r=0, define
  a_h=q_h f+i r/(4bar q_h),
  a_*=q_* f+i r/(4bar q_*).
Then
  ||Obs(E_Dh^+a_h)-Obs(E_*a_*)||_X
            <=omega_m(h)(||f||_H^s+||r||_H^s),
  omega_m(h)->0.                                          (P20)
Constants and the modulus are fixed-design quantities. This is the
unretuned map. It includes all background, load, full radiation Gram
and induced Schur feedback. R35's retuned map is not being substituted.

## 6. The limiting adjoint retains every endpoint

Work first on Y_Sigma=H^(1/2)(Sigma;C)_R. Put H^-=bar(H^+),
M^-=bar M=A_m+ikG. Define the row evaluation
  R_end v=sum_p r_p v(y_p)
and the point-trace distribution
  D_end z=sum_p (r_p^t z)delta_yp.
D_end is injective: D_end z=0 makes H^+z=0, hence z*Gz=0.

The full radiation kernel from accepted0344 (5.4) gives
  R_end partial_nu(H^+-H^-)=2ikG.                         (P21)
The difference has zero distributional Dirichlet trace and a smooth
conormal, including at every endpoint, because its identical real
singular kernels cancel. Its full smooth imaginary kernel is k
times the ordinary far-field Gram kernel. The same-plane reciprocity
of be009 (2.2) gives R_end partial_nu V=b. Therefore
  R_end partial_nu[V+(H^+-H^-)c]
       =b+2ikGc=M^-c.                                    (P22)
This identity retains the original plane and all three columns.

For lambda in H^(-1/2)(Sigma), let v_0 be the complete incoming
surface-source field for C with source -lambda delta_Sigma and
zero Dirichlet trace on Gamma_C. Let a_0=partial_nu v_0. Define
  beta_j=integral_Sigma H_j^- lambda= (R_end a_0)_j,
  z=(M^-)^-1 beta,
  v_lambda=v_0+H^-z, a_lambda=partial_nu v_lambda|P.        (P23)
The first equality is the incoming Dirichlet Green formula; source
and endpoint are separated. The field v_lambda has jumps
[v]=0, [partial_N v]=-lambda at Sigma and boundary trace D_end z.
It is singular at endpoints and is not asserted H¹ there.

Symmetry of M and the outgoing/incoming Green formula give
  Re integral_Sigma (E_*a)bar lambda
                  =Re integral_P a bar(a_lambda).         (P24)
Indeed the feedback term pairs as
(integral K^+a)^t M^-1 bar(beta), which is exactly the second term
on the right of (P24) after conjugating z. Thus the real transpose
for (f,r) is
  integral_P f Re(q_*bar a_lambda)
          +(1/4)integral_P r Im(a_lambda/q_*).             (P25)

If this vanishes for every smooth real f and every smooth mean-zero
r supported in K_P, the first coefficient is zero and the second
is a single real constant on its interior. To check the latter,
fix psi of integral one with that support and test
r=varphi-(integral varphi)psi. Hence a_lambda=i c_lambda q_*
on a nonempty patch. Both v_lambda and i c_lambda U_* have zero
Dirichlet trace there. Zero-Cauchy extension across that source-free
patch, followed by continuation inside connected B\bar C, gives
  v_lambda=i c_lambda U_* in B\bar C.                     (P26)
This does not cross any endpoint. Equality of their distributional
boundary traces and injectivity of D_end imply z=i c_lambda c.
The same trace on Sigma and incoming exterior uniqueness imply
  lambda=c_lambda lambda_*,
  lambda_*=i(Q_*-Lambda_B^-T_*),                          (P27)
where T_*=U_*|Sigma and Q_*=partial_N U_*|Sigma.

For the converse, form v=iU_* inside Sigma and iE_B^-T_* outside.
It has jump -lambda_*. Subtract iH^-c. By (P21) the result is
smooth up to the whole Gamma_C, with zero trace and only source
-lambda_*delta_Sigma. It is incoming outside and therefore equals
the actual filled-housing v_0. Equation (P22) then yields
beta=iM^-c and z=ic in (P23). Thus v is exactly the correct adjoint,
and (P25) vanishes because integral r=0. This checks all endpoint
conditions instead of replacing the adjoint by v_0 alone.

If lambda_*=0, U_* has the same Cauchy data at Sigma as the incoming
field E_B^-T_*. Continuation to infinity would equate a field
p+O(|x|^-1) with O(|x|^-1), a contradiction. Therefore the complete
trace annihilator is exactly R lambda_*.
Real Hilbert separation proves that the closure of these smooth
supported responses is ker ell_*, where ell_*(a)=Re integral a bar lambda_*.

Passing the finite-h identity (P6) to the limit gives
ell_*(R_*|Sigma)=gamma||F_R*||². Thus ell_*(Z_*|Sigma)=0.
There is no singular-boundary energy calculation at a mouth in this
passage. All limiting fields and derivatives are smooth on Sigma.

Approximate Z_*|Sigma in H^(1/2) by the stated real responses, then
apply (P1). Both approximant and target are outgoing in G_B.
This proves Z_* belongs to their closure in the FULL fixed X.
No inward continuation from Sigma is needed for this observer.
This is a new exterior consumer, not a repair of N46's old larger
complex-collar conclusion.

## 7. A full-field finite Gram certificate and its actual limit

Choose any countable H^s-dense family u_j=(f_j,0,r_j) of smooth
real supported controls of the above class; each r_j has its exact
physical-area mean removed with the same fixed psi. Let
  v_j=Obs E_*[q_* f_j+i r_j/(4bar q_*)].
For the first n controls define the REAL matrices and vector
  G_n,ij=(v_i,v_j)_X,R, b_n,i=(Z_*,v_i)_X,R,
  H_n,ij=(u_i,u_j)_𝒰_h,R.
All field and FF4 integrals are complete. These are a finite
dictionary of actual control responses, not finitely sampled data.

Let G_n dagger be the real Moore-Penrose inverse, c_n=G_n dagger b_n.
Since b_n is orthogonal to ker G_n,
  Delta_n²=||Z_*||_X²-b_n^t G_n dagger b_n
          =||Z_*-sum_j c_n,j v_j||_X².                   (P28)
The closure result in §6 and density of the family imply Delta_n->0.
Choose a finite n with Delta_n<=eta e_*/16 and set
  u_m=sum_j c_n,j u_j,
  B_m,eta,s=(c_n^t H_n c_n)^(1/2).                        (P29)
This defines a finite real price from the complete response and target.
It does not estimate n, small Gram eigenvalues, or B_m across designs.

The support geometry and covariant metric on P do not vary with h,
so ||u_m||_𝒰_h is exactly the same number B_m. For small positive h
demand the explicit simultaneous inequalities
  ||R_h-R_*||_Y+<=e_*/2,
  ||Z_h-Z_*||_X<=eta e_*/16,
  omega_m(h) B_m<=eta e_*/16.                             (P30)
Every quantity other than h has now been fixed; each error tends to
zero at this fixed design, so their common interval is positive.
Combining (P20), (P28) and (P30),
  ||L_h u_m-Z_h||_X<=3eta e_*/16.
On that interval ||Z_h||_X>=7e_*/16, so the error is strictly less
than eta||Z_h||_X. This proves S6 with genuine relative slack.
It does not choose a physical amplitude or change the seed.

One could rewrite B_m<= (2B_m/e_*)e_h. Such a rewriting has no
changing-design force: its coefficient contains the unestimated
ratio B_m/e_*. We do not present it as an almost-linear price law
usable in an iteration.

## 8. The true double-wall adjoint and the exact price diagnostic

The upper-bound witness in §7 sets f_B=0, but the feasible class and
price still allow all ordinary controls on both complete walls.

For any continuous real functional lambda on X, complexify by
lambda_C(w)=lambda(w)-i lambda(iw). Let K_E(y)=Obs(P_E,y) be the full
outgoing Dirichlet Poisson observation kernel of the current body E.
Define the smooth wall function
  a_E(y)=overline{lambda_C(K_E(y))}.
Separation between all sources and A, together with the complete
far-field kernel, justifies every wall derivative. For complex g,
  <Obs E_E^+g,lambda>_R=Re integral_Gamma_E g bar(a_E).
Consequently the full restricted adjoint is the functional
  <L_h u,lambda>_R
   =integral_Gamma_Dh f_D Re(q_h bar a_D)
    -integral_Sigma f_B Re(q_B bar a_B)
    +(1/4)integral_K_P r Im(a_D/q_h).                     (P31)
In the last slot the density is taken modulo constants because the
actual area mean is zero. The 𝒰_h* norm is the norm on the stated
Sobolev dual spaces, not the L² norm of these densities. There is
no freely chosen complex-wall test in (P31).

For a nonzero target, Cauchy-Schwarz gives the requested lower test
  P_eta,h(Z)>=
 [<Z,lambda>_R-eta||Z||_X||lambda||_X*]/||L_h*lambda||_𝒰_h* (P32)
when its numerator is positive and denominator nonzero. If the
denominator is zero and numerator positive, that accuracy is
unattainable.

There is also an exact Hilbert price formula at this fixed physical
state. L_h is compact: bounded controls give bounded arbitrarily
high observer and angle Sobolev norms through the separated kernels,
and the embeddings into H²(A) and H²(S²) are compact. Use the real
singular system (sigma_j,e_j,v_j) on the complements of its kernels.
For a nonzero compatible target Z in closure(Ran L_h), write
Z=sum z_j v_j, z_j real. For 0<eta<1 there is a unique a>0 with
  sum_j [a/(sigma_j²+a)]² z_j²=eta²||Z||_X².              (P33)
The sum is continuous and strictly increasing from zero to ||Z||²:
dominated convergence uses sum z_j²<infinity, and at least one z_j
is nonzero. The exact price is
  P_eta,h(Z)²=sum_j sigma_j² z_j²/(sigma_j²+a)².           (P34)
Indeed
u_a=sum_j sigma_j z_j/(sigma_j²+a)e_j
minimizes ||L_hu-Z||²+a||u||² by completing squares in each coordinate.
It has precisely the residual in (P33). If any feasible u had smaller
norm, its penalized objective would be smaller, a contradiction.
The sum in (P34) is finite since sigma/(sigma²+a)<=1/(2sqrt a).

Every projected Z_h is compatible, by A36 on Sigma and (P1).
For smooth feasible controls, first use an eta'<eta, approximate the
Hilbert minimizer in 𝒰_h by its defining dense smooth subspace, and
spend the strict eta-eta' residual slack. Let eta' increase to eta.
The corresponding positive a values and costs in (P33)–(P34) vary
continuously. This proves equality of the two infima for these targets.
No nonsmooth graph is thereby declared physically admissible.

For an arbitrary target, split Z=Z_perp+sum z_j v_j. Its perpendicular
component contributes the fixed error ||Z_perp||². If it exceeds
eta²||Z||², the price is infinity. If it is smaller, add it to the left
of (P33) and use the same proof. At equality, feasibility requires
the exact preimage sum sum z_j²/sigma_j² to be finite. The zero target
has price zero. These cases preserve the full original kernel.

Equations (P31)–(P34) specify an actual target test, including every
ordinary channel and the balanced phase restriction. The unevaluated
spectral data are exactly the missing quantitative input, not a
solution obtained by naming a bound.

## 9. Test the two prospective routes to H

First route: use the scalar projection and qualitative strong closure.
It now removes the need for the O(t) outer preparation. It gives S6
at one design uniformly for small h. It does not bound the chosen
profile in the Gevrey norm needed by R18, nor bound its amplitude
against the physical safe neighborhood. N37 only gives an unspecified
positive response sequence. Scaling a fixed control and allowing
an arbitrarily small response is not a proof of a half-step.

Second route: use S5 as the larger-domain input for quantitative
restricted-adjoint propagation. S5 is a true relative estimate, but
its constant depends on e_* and the full finite design. More
importantly, a bound on the target alone does not estimate the
small real singular values in (P34). A quantitative estimate for
the exact constrained adjoint (P31), with its physical norm and
constants tied to this design, is still required. No bounded-domain
complex-control Runge theorem has been transferred into that slot.

Here is a direct falsification test of the tempting abstract inference.
Let X=Y+=R and U=R, take e_n=2^-n,
Z_n=e_n and L_n u=exp(-1/e_n²)u. The target has the best possible
relative larger-domain bound ||Z_n||_Y+=e_n and every L_n has full
range. Nevertheless
  P_eta,n(Z_n)=(1-eta)e_n exp(1/e_n²).
Thus relative target size and density alone give no affordable
family price. This model is not a CB counterexample and does not
exclude the actual source family. It identifies the missing
operator-sensitive input.

For eta=1/8, (P8) and S6 imply the exact linear accounting
  ||R_h+L_hu_m||_X
     <=C_X e_h²+(1/8)||Z_h||_X
     <=(8/64+9/64)e_h=(17/64)e_h.                         (P35)
To infer a half-step one still needs a real physical path whose
difference from this full intended response is <=15e_h/64,
with every ordinary/carrier mixed term, actual full DtN compensation,
geometry/regraph cost and first reentry paid. RESULT.md spells out
the joint inequalities instead of assuming this path.

The positivity of e_* also prevents making this obligation disappear
by taking h to zero at a fixed design: e_h tends to e_*>0, while
some whole-wall graph scales can shrink like h². The selected exposed
certificate may have better local safety than that minimum reach;
one must use the actual corridor bounds, not impose h² gratuitously.
Neither possibility supplies the missing comparison automatically.

This ends the integrated candidate at the authorized consumer boundary.
No new theorem is promoted to the fact graph, no sibling candidate is
used as a fact, and no exact-endpoint impossibility is concluded.
