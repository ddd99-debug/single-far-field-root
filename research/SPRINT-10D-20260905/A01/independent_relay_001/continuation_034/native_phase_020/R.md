# Actual deformed real projection and a physical Newton correction

This is a new downstream proof, not covered by req1. Its carrying inputs are the complete base construction/certificate in C, and the complete exact-width actual outgoing propagation proof N. No verdict is a premise. All conclusions below are local near the specified auxiliary incidence; none is an original plane counterpair.

## 1. Precise setting and the projection without individual normal division

Use the normalized k=1 base in C, fix one of its exact compatible u in (.08,.09),chi, and put zeta=u+i v, v=1/10, qbar=a/b. The fixed real constants are gamma=-1/a^2, alpha=-1/(ab), beta=-1/(b^2 E_3). At the base the phase-normalized normals are c_a0=gamma(1+zeta P3), c_b0=B=alpha+beta zeta P3. The complete W and its two first velocities are those of C.

Fix sigma>0 and p=1/4. Take a fixed strict meridian annulus as in N, with enough extra margin to increase sigma by some fixed delta>0. For real-conjugation-symmetric Phi close to bw there, and real Q close to qbar, take the two actual conformal walls. Let qinc lie close to q0 in the fixed finite-dimensional entire axisymmetric space span{q0,p,Q1,Q2}, with Q1,Q2 the exact regular controls in C. Let U=qinc+s be the ACTUAL outgoing inner-obstacle total field with whole inner zero trace. Write

F=e^(-i chi) U|_b,
c_a=e^(-i chi) partial_nu U|_a,
c_b=e^(-i chi) partial_nu U|_b,
F_j=e^(-i chi)[Q_j|_b-E Q_j|_a], j=1,2.                 (R1)

All traces use the respective conformal circle angular parameters and actual outward normals. E is the actual outgoing propagation of N. Put T=sigma+log(1/Q). All coefficient conjugations f# are analytic reflection f#(mu)=conjugate(f(conjugate(mu))), not conjugation of a complex argument inside a holomorphic identity.

For a complex function define the real-linear coefficient maps
R f=(zeta f#-conjugate(zeta) f)/(zeta-conjugate(zeta)),
S f=(f-f#)/(zeta-conjugate(zeta)).                         (R2)
They take real values on the real interval, are bounded on every stated analytic coefficient space, and f=R f+zeta S f. In ordinary real and imaginary parts, R f=Re f-(u/v)Im f, S f=Im f/v. Set b_R=R c_b, b_S=S c_b. At the base b_R=alpha, b_S=beta P3. Thus on a fixed larger ellipse b_R stays uniformly away from zero for sufficiently small perturbations. Define
J_b f=S f-(b_S/b_R)R f=Im(c_b# f)/(v b_R)                 (R3)
on the real interval, with its analytic extension given by (R2).

Here is an actual-field justification of the analytic normal estimates used in this argument. Apply N on the same strict annulus with sigma increased by a fixed smaller part of delta. Its true outgoing solution for the inner datum -qinc|_a gives the actual scattered field throughout the conformal shell and at both walls. Differentiating D,G,Z in N costs at most one angular order: the estimates in (17) there give y_s in A_(w(s))^(p-1), bounded by the inner datum in A_(sigma)^p and the corresponding source and boundary load norms. The derivative of G loses its (l+1)^-1, and the derivative of Z maps the boundary-load space A_T^(p-1) to the same polynomial order; the exact exponential factors still cancel. Thus with the increased width, y and y_s are analytic through both axes with a fixed spare width. The physical normal derivative is (r sqrt(J))^-1 partial_s U; all its factors are regular at the poles. The gauge, incidence traces and outgoing inverse are continuous in the small geometry and finite incidence parameters, by their explicit estimates and inverses. At a round inner radius bQ the q0 field is a finite l=0,3 field, continuously tending to U0 as Q tends qbar. Comparing with that field gives c_a->c_a0 and c_b->B on the fixed smaller ellipses, with every fixed derivative. This proves, for these ACTUAL fields, the small multiplier bounds needed below on A_sigma^p and A_T^p. No chosen source is substituted for their normals. In particular b_R has no complex zero on the required ellipse, even though c_b itself may have complex zeros.

## 2. Completing the carrying shifted inverse in the exact Hilbert spaces

C uses unnormalized Legendre coefficients h_n. Since Y_n0=sqrt((2n+1)/(4pi))P_n, the norm A_sigma^p is equivalent to
sum_n e^(2sigma n)(n+1)^(2s)|h_n|^2, s=p-1/2=-1/4.       (R4)
Keep this half-power conversion; it is not an l-infinity norm.

Let A be the exact base scalar matrix in C and let D_n be its actual normalized-row denominators there at the selected u. Bcal h has row (A h)_(n+3)/D_n. C proves that Bcal is invertible on l-infinity by its full finite-core certificate and analytic tail. We now prove its bounded invertibility on (R4), without asserting that an l-infinity estimate automatically is an l2 estimate.

The matrix has columns n-3 through n+9 in its n-th shifted row. Its diagonal is1 for n>=32. The one-M off-diagonal terms have only forward shifts2,4,6, and total row sum<.04. The backward terms have total sum<=20 rho_n with rho_n decreasing superfactorially, exactly as in C; all other terms are forward. Conjugate by weights w_n=e^(sigma n)(n+1)^s. For each of the finitely many shifts, the polynomial ratio tends to1. Forward exponential factors are at most1; backward factors are at most e^(3sigma). Therefore for all sufficiently large N the absolute row sum of the conjugated off-diagonal block on n,j>=N is <.1. Each column has at most12 off-diagonal entries, each <.1, so its column sum is <1.2. Schur's inequality bounds the l2 norm by sqrt(.12)<1/2. It follows directly from Cauchy-Schwarz with row weights and summation. The tail has a bounded Neumann inverse on (R4).

For a forcing g in (R4), positive sigma implies ||g||_infinity<=C_sigma||g||_(R4). First take the unique bounded solution h=Bcal^-1 g supplied by C. Its finite head is bounded by C||g||_(R4). Solve the tail equation with that fixed head using the just-proved weighted inverse. Its forcing is the weighted g tail plus a finitely supported head contribution because the original matrix is banded. The weighted solution is bounded. The unweighted tail has norm<.04 off diagonal, so uniqueness with that same head identifies it with h. This proves h belongs to (R4) and gives its bounded norm there. Conversely bounded injectivity from C proves injectivity on (R4). This establishes the Hilbert isomorphism, with ALL rows and backward terms retained. No old numeric certificate is replayed for its own sake; its finite core and the full carrying proof are supplied as the independent verifier's evidence boundary.

The denominators satisfy c qbar^(n+1)<=|D_n|<=C qbar^(n+1) for all sufficiently large n, and are nonzero in the finite head. The lower bound is explicit in C; the upper bound follows from its finite band formula and |E_l|<=C qbar^(l+1). Thus taking rows >=3 is an isomorphism between the corresponding normalized forcing and A_(sigma+log(1/qbar))^p. After adjoining the two exact controls, the map
(h,d1,d2) -> P_(>=1)[A h-d1 P1-d2 P2]                    (R5)
is a bounded isomorphism from real A_sigma^p x R2 onto the real nonconstant part of A_(sigma+log(1/qbar))^p. Indeed solve the normalized high rows for h, then set d_j=(A h-g)_j for j=1,2. Row0 is omitted, exactly as written.

## 3. Variable modulus and the ACTUAL deformed real operator

One cannot compare the multipliers Q^n with qbar^n in an unnormalized fixed norm when Q!=qbar. Define
D_n(Q)=(Q/qbar)^(n+1) D_n.                               (R6)
Use these denominators on rows n+3 and unchanged finite row coordinates1,2. This identifies each real target P_(>=1)A_T^p with a fixed Hilbert space (R4) plus R2; its norm and inverse norm are uniform for Q near qbar.

Set
A_t h=(v alpha/gamma) J_b E(c_a h),
G_j=(v alpha/gamma) J_b F_j.                             (R7)
The subscript t labels a nearby physical configuration, not necessarily only the trial curve. At the base A_t=A and G_j=P_j, by the exact algebra in C. The actual augmented operator is
L_t(h,d)=P_(>=1)[A_t h-sum_j d_j G_j].                    (R8)

After the identifications (R4),(R6), L_t is a small bounded-operator perturbation of (R5). Here are the full exponential-weight reasons. N gives
E=M_1^-1/2 Q^N K_Phi,Q Q^1/2 M_Q^1/2,
with K_Phi,Q close in A_sigma^p operator norm to the spherical K_0,Q. All input multipliers are controlled at width sigma. All output multipliers, including those in J_b and the regular gauges, are controlled at width T. Conjugating an output multiplier by Q^-N transports precisely the norm A_T^p to A_sigma^p and does not cost another angular width. Coefficient conjugation commutes with the real diagonal Q^N. Thus these compositions preserve the asserted small norm. The remaining comparison in Q at the sphere is also in operator norm: for m_l(Q)=Q^-l H_l(b)/H_l(bQ),
partial_Q log m_l(Q)=-l/Q-b H_l'(bQ)/H_l(bQ)=1/Q+O(1/l)
uniformly on the real positive compact interval, by N's full radial bounds. The finitely many low degrees are continuous with no Hankel zero. Hence m_l and its Q derivative are uniformly bounded, so m(Q) is norm-Lipschitz. The factors of Q introduced by a finite shift in (R6) are bounded and continuous. For output base multipliers P3 their degree bandwidth is finite. For their small deformed remainders the preceding conjugated-multiplier estimate applies directly; no band truncation is made. The finite incidence responses F_j are close in the same output norm by the exact propagation and the entire incidence traces. This verifies every part of the small perturbation claim, including varying Q.

Neumann perturbation of the full isomorphism (R5) now proves that (R8) is a bounded isomorphism for the ACTUAL nearby configurations. This is the deformed real projection, not merely the frozen base inverse. Individual complex zeros of c_a,c_b are not divided out: c_a only multiplies h, and the denominator b_R is the nonzero fixed-phase combination in (R2). Every h and d obtained from real data is real, because (R8) is a real-linear isomorphism of real spaces.

## 4. Complete projected shape derivative and its physical reconstruction

For the actual residual F of (R1) form g=(v alpha/gamma)J_b F. Solve
L_t(h_a,d)=P_(>=1)g,
h_b=-R[F+sum_j d_j F_j-E(c_a h_a)]/b_R.                  (R9)
The resulting h_a belongs to real A_sigma^p, h_b to real A_T^p, and d in R2, all with norm at most C||F||_(A_T^p). Let
V=F+sum_j d_j F_j-E(c_a h_a)+c_b h_b.                    (R10)
Then R V=0 exactly and P_(>=1)S V=0 exactly, so
V=zeta c                                                     (R11)
for a single real scalar c. These equations retain all boundary modes. In particular they do not assume the degree0 compatibility equation away from the base.

To identify the derivative, perturb the actual walls by real normal graphs epsilon h_a and epsilon h_b, and the incidence by epsilon sum_j d_j Q_j. The Eulerian derivative w of the actual outgoing inner-obstacle total field has incident derivative sum_j d_j Q_j and inner trace -partial_nu U h_a. Consequently its phase-normalized outer trace is sum_j d_j F_j-E(c_a h_a). Adding the actual outer normal evaluation term gives exactly (R10) minus F.

For completeness this shape identity follows directly from the variational construction, with no assumed wall solution: extend h_a nu_a by a smooth compactly supported vector field near the inner boundary, zero near the outer wall and infinity, and pull back the equation. The coefficient inverse of N section2 is differentiable by its norm-convergent resolvent series. Subtracting grad U dot the deformation from the material derivative gives the Eulerian derivative, which satisfies the unchanged Helmholtz equation on every fixed interior subset. Differentiating the exact inner zero trace gives w=-partial_nu U h_a there. Outside the compact deformation its scattered part is outgoing. Exterior uniqueness identifies it with the outgoing Dirichlet response just stated. On the outer wall differentiation of U(X_b+epsilon h_b nu_b) gives w+h_b partial_nu U; no tangential term is omitted because these are actual NORMAL graphs at this configuration. Their relation to a future conformal parametrization is not assumed.

This constructs the full outgoing derivative, the two real normal velocities and two actual entire incidence controls at the DEFORMED walls, with only the explicitly retained scalar (R11). It does not identify the linearized trace with a nonlinear zero trace.

## 5. One genuine nonlinear update and exact flux control of its remainder

Use (R9) with epsilon=1 to form the actual new walls X_a+h_a nu_a and X_b+h_b nu_b, and incidence qinc+sum_j d_j Q_j. For small residual their real C^m norms are small by positive sigma. They are nested real smooth axisymmetric spheres as embedded surfaces; each bounds an admissible obstacle with connected exterior. Their common incident field is globally entire. Solve the actual outgoing problem for the new inner obstacle and denote its total field by U_new. Pull its outer trace back by the NEW normal-graph parametrization but retain the original parameter mu. It has the form
e^(-i chi) U_new|_(b,new)=zeta c+R2,
||R2||_(C^m(S2))<=C_m ||F||_(A_T^p)^2                   (R12)
for every fixed m, provided the fixed-neighborhood smallness assumptions hold. No analytic norm at a new conformal wall is claimed in this estimate.

Here is a quantitative justification of the genuine nonlinear remainder. On a reference annulus for the inner obstacle, a normal-graph perturbation H changes the pullback coefficients by a convergent matrix power series, with linear bound C||H||_(C^1) and second remainder C||H||_(C^1)^2. Its variational inverse has the same first and second bounds by the resolvent identity, uniformly near the fixed actual configuration. The incident trace has the ordinary Taylor bounds; its mixed variation with the finite incidence coefficient d is bounded by C||H||_(C^1)|d|. These give a quadratic remainder in H1 on the fixed reference exterior annulus. Choose the inner deformation map to be the identity on a fixed neighborhood of the outer wall; this is possible because the two walls have a positive fixed separation. In that neighborhood all Eulerian remainders solve the constant-coefficient Helmholtz equation. Their H1 bounds control every C^m norm on a smaller neighborhood: multiply by nested smooth cutoffs, use the Fourier estimate ||v||_(H^(s+2))<=C(||Delta v||_(H^s)+||v||_(L2)), absorb cutoff first derivatives on a larger neighborhood by the interpolation inequality, and iterate. Sobolev embedding follows directly by Cauchy-Schwarz in the Fourier integral for s>m+3/2. Taylor expansion of the outer normal-graph evaluation therefore has a quadratic C^m remainder bounded by C_m times (||h_a||_(C^(m+2))+||h_b||_(C^(m+2))+|d|)^2. The positive exponential input widths bound each of these real C^(m+2) norms by C_(m,sigma)||F||_(A_T^p). This proves (R12) for each fixed m. The smallness needed for physical embeddings only uses a fixed finite C^2 norm, not all C^m norms simultaneously.

The actual field U_new vanishes on the WHOLE new inner wall. Green's identity on the actual connected shell therefore gives, with its actual outer surface element,
0=integral Im(conjugate(U_new)partial_nu U_new)dS.
Let c_b,new=e^(-i chi)partial_nu U_new. Substitute (R12):
0=c integral Im(conjugate(zeta)c_b,new)dS
     +integral Im(conjugate(R2)c_b,new)dS.                (R13)
At the base the first integral is -4pi b^2 v alpha!=0, since Im(conjugate(zeta)B)=-v alpha pointwise. It remains bounded away from zero for small real configurations and corrections. The actual normal derivatives and area remain uniformly bounded. Thus |c|<=C||R2||_(C^0), and (R12) improves to
||U_new|_(b,new)||_(C^m)<=C_m||F||_(A_T^p)^2.             (R14)
The normal-derivative sources were retained throughout; only the zero value on the inner wall removes its flux term. This is a physical nonlinear improvement, not a declaration that the new outer wall is zero.

For the phase019 trial family, F=O(t^2) in the chosen fixed output space, by its complete source proof. Hence (R9) is O(t^2), the actual new residual is O(t^4) in every fixed real C^m norm, both prescribed first wall velocities and the complete Eulerian first field W are unchanged, and the entire incidence still has derivative p-q0. The outgoing part remains nonzero by continuity of its original nonzero l0 coefficient on a fixed exterior sphere. A zero wall at the plane endpoint is not obtained. Multiplying local incidence corrections by an endpoint-preserving factor is algebraic and is not a physical endpoint theorem.

## 6. Exact boundary of this argument

The inverse (R8) uses a common conformal wall parameter and the two distinct angular widths sigma and T=sigma+log(1/Q). The physical update in section5 uses independent normal graphs. We have not proved a uniform quantitative reparametrization of every successive updated pair into the required common holomorphic annulus together with the analytic normal/source estimates and nonlinear remainders on a shrinking scale. The C^m estimate (R14) alone does not put the next ACTUAL residual in the next analytic inverse domain. A one-step all-mode Newton correction therefore does not prove convergence, a nonzero-parameter pair or the original fixed-plane target. This is the precise next iteration test, not an assertion that the actual updated residual fails it.

This proof differs from antecedent finite-order repairs: (R8) is an actual deformed-wall, all-mode real projected inverse with explicit domain and full outgoing reconstruction; (R12)--(R14) implement it on a fixed NONZERO-parameter actual residual. The O(t^4) order alone is not counted as new. All general geometric restrictions in this statement describe a local auxiliary construction and do not replace the original uniqueness class.
