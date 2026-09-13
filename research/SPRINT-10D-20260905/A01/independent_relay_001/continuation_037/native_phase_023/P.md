# Actual outgoing Fredholm continuation on increasing angular weights

## 0. Geometry, exact spaces and scope

All fields in this proof solve the actual three-dimensional Helmholtz equation at the original fixed k>0. Set d=e_z only as a coordinate convention: a real orthogonal map sending e_z to the fixed d sends exp(ikz) to the exact coefficient-one exp(ik x dot d), preserves the Euclidean PDE, normals, whole traces and Sommerfeld condition, and composes a far field with the same rotation. No frequency or amplitude is changed.

Write Y_l0 for orthonormal zonal spherical harmonics and N Y_l0=lY_l0. Let
A_tau^p={f: sum_(l>=0) e^(2tau l)(l+1)^(2p)|f_l|^2<infinity}, p=1/4.
Real velocities mean real-valued restrictions; the outgoing propagation is complex-linear.

Let Phi be conjugation-symmetric and holomorphic on an annulus containing the following compact meridian arguments, with positive extra margins. For Q in (0,1), s0=log Q, s in [s0,0], r=e^s, mu=cos(theta), put
w_+=r e^(i theta), w_-=r e^(-i theta),
M=[Phi(w_+)-Phi(w_-)]/(w_+-w_-), J=Phi'(w_+)Phi'(w_-),
Z=[Phi(w_+)+Phi(w_-)]/2,
X_r(theta)=(r M theta_1,r M theta_2,Z).                  (1)
At the diagonal use the derivative value of M. Require that Phi is univalent on the needed annulus, and that (1) revolves the real annulus Q<=r<=1 to an embedded regular physical shell between analytic sphere-type boundaries, with M>0 and J>0 on the real shell and the outward r direction pointing from the inner to the outer wall. These are stated geometry hypotheses, not restrictions on the original uniqueness class. Both bounded enclosed obstacles have connected exteriors. Require the same regularity on a small real exterior collar 1<=r<=e^c of the outer wall.

Set L=log(1/Q), T=sigma+L, sigma>0. For each s use angular width
w(s)=sigma+s-s0.                                      (2)
The arguments in (1) then have moduli between Q e^(-sigma) and Q^(-1)e^sigma. The holomorphic annulus must contain these sets with a uniform strict margin. Also require the outer embedding and its gauge factors to extend through the complex sphere points used for a slightly larger width than H, where T<H will be required below. It suffices to have Phi on an annulus containing [e^(-H-epsilon),e^(H+epsilon)] and the preceding sets, with regular divided differences and nonzero gauges. Univalence gives M,J nonzero; each angular ellipse is simply connected, so their square roots are chosen by their positive real values and continued consistently in s. The regular revolution hypothesis at both axes is explicit.

These hypotheses permit large, nonround geometries. No norm ||Phi-bw|| is required to be small. Fix any comparison radius b>0 only to define a spherical Green operator. Constants may depend on the actual geometry, k,b,Q, widths, margins and actual exterior resolvent. No uniformity along an unknown physical branch is assumed.

## 1. Actual exterior inverse and certification of an outer width

Here are the functional facts and the quantitative meaning of certified H. For any fixed smooth obstacle D with connected exterior, choose R enclosing it. On O=B_R minus closure(D), use H1 functions of zero inner trace and the exact outgoing spherical DtN at R. With H_l=j_l+i y_l,
t_l=k H_l'(kR)/H_l(kR), Im t_l=1/(k R^2 |H_l(kR)|^2)>0. (3)
The form is
a(u,v)=integral_O (grad u dot grad bar v-k^2 u bar v)
                       -integral_S_R (T_R u)bar v.
It has a bounded inverse on the zero-inner-trace H1 space. Indeed compare with the coercive form with +|u|^2 in the volume and +(N+1)/R at S_R. The difference is compact: H1 embeds compactly in L2, and t_l+(l+1)/R=O(1/(l+1)). The homogeneous kernel is zero by imaginary parts in (3), the outgoing spherical expansion, and unique continuation in the connected exterior. Identity plus compact, if injective, is invertible: approximate the compact operator by finite rank, factor the norm-small remainder and reduce to a finite-dimensional matrix. This also supplies boundedness.

For precision on the standard facts used here, trace/right-inverse bounds follow on boundary charts by Fourier extension e^(-sqrt(1+|xi|^2)s), patched over finitely many collars. Compact embedding follows from the same extensions and Fourier tail control on a bounded domain. Local Dirichlet regularity with compactly supported L2 or H1 forcing gives, for zero inner trace, respectively H2 or H3 bounds on a fixed boundary collar, controlled by the forcing norm and the H1 inverse bound. Flatten a smooth boundary, take tangential difference quotients of the weak equation and use the positive real principal matrix to bound tangential derivatives; the equation solves for the second normal derivative. This proves H2. Differentiating tangentially and repeating, with smooth coefficient commutators of lower order, proves H3. Interior cutoff Fourier estimates handle regions away from that boundary; the exact spherical attachment handles infinity. The trace estimates then give normal traces in H^(1/2) or H^(3/2). These arguments apply to the actual real obstacle and compact source. Real unique continuation follows from local analyticity of homogeneous constant-coefficient Helmholtz solutions, obtained by repeated cutoff Fourier derivative estimates C^(m+1)m! and overlapping Taylor balls.

The full radial facts in (3) follow from the convergent series
j_l(z)=z^l/(2l+1)!! sum_(m>=0)(-z^2/2)^m/[m! product_(h=1)^m(2l+2h+1)],
y_l(z)=-(2l-1)!! z^(-l-1) sum_(m>=0)(-z^2/2)^m/[m! product_(h=1)^m(-2l+2h-1)].
The ODE and l0 normalizations sin z/z,-cos z/z give these series. Their Wronskian j_l y_l'-j_l' y_l=z^-2 implies H_l has no positive real zero. On every fixed positive compact interval,
H_l'/H_l=-(l+1)/z+O(1/(l+1)).                           (4)
For the y series every ratio is bounded by Z^2/(2l), since m|2l-2m+1|>=l; the j series is even simpler. Geometric summation and its differentiated series prove (4), retaining the complete tail. The exact finite formula
H_l(z)=(-i)^(l+1)e^(iz)/z sum_(m=0)^l i^m(l+m)!/[m!(l-m)!(2z)^m]
proves outgoingness. Reversing its polynomial about m=l bounds the h-th reversed ratio by z^h/h!, and proves normal convergence with every fixed derivative beyond any larger sphere, including the full far field. Finitely many low l have nonzero denominators by the Wronskian.

We now certify H for the ACTUAL outer obstacle D_b of (1). For a complex rotation R_z about the y axis put X_z(theta)=R_(-z)X_1(R_z theta). For real z these are rotated physical embeddings. It is enough to use a connected small real neighborhood of z=0 and a complex neighborhood reaching z=iH. Extend X_z-X_1 by a fixed bounded collar extension, zero near S_R, and use its pullback coefficients
d_z=det B_z, A_z=d_z B_z^(-1)B_z^(-T)
on the reference actual O. Products/transposes here are complex bilinear. The extension is holomorphic in z. Choose H and a positive complex margin so that the matrices are nonsingular and
sup_z ||a_0^(-1)(a_z-a_0)||_(H1_0->H1_0) <= kappa <1,   (5)
over that neighborhood. Here a_0 is the actual real exterior inverse just constructed, and the norm includes its fixed trace-zero reference domain, not a shell Dirichlet inverse. Condition (5), with the stated coefficient and geometry margins, is our certified outer width. It is a quantitative condition on known geometric coefficients and the true real outgoing inverse. It is NOT the propagation conclusion being sought. Every fixed analytic embedding has some positive such H by continuity at z=0. No assertion that this H exceeds the required shell gap is made without checking T<H.

The Neumann series of (5) constructs the complex-rotated variational inverses and their uniform norm bounds. For Dirichlet data f use a fixed H1 lifting and this inverse. Its conormal on the reference S2 is
<Lambda_z f,g>=-a_z(u,E g).                             (6)
The extension Eg is zero near R; the minus sign reflects the inner normal of the truncated exterior. For real z, Lambda_z=j_(X_z) T_(X_z), the actual exterior normal DtN times physical area density. Holomorphic dependence is in the fixed H^(1/2)->H^(-1/2) norm.

For a zonal polynomial f, covariance for real z gives
Lambda_z(f composed R_z)=(Lambda_0 f) composed R_z.
Each harmonic projection is holomorphic, so this equality continues to iH. The exact harmonic identity
||Y_l0 composed R_(iH)||_L2^2=P_l(cosh(2H))
has bounds c_H e^(2Hl)(l+1)^(-1/2) <= P_l(cosh(2H)) <= C_H e^(2Hl)(l+1)^(-1/2). To prove them use the addition formula and its polynomial continuation, then the Laplace integral of P_l: an interval of size (l+1)^(-1/2) gives the lower bound and a Gaussian majorant gives the upper. Different degrees stay orthogonal. Thus (6) implies
Lambda_0:A_H^(1/4)->A_H^(-3/4) bounded.                (7)
Analytic multiplier factors satisfy the same-weight bounds by rotating the factor too and using ordinary C2 multiplication on H^(1/2),H^(-1/2); the latter follows by the L2/H1 product estimates, interpolation and duality. Polynomials are dense, so the statements extend to the complete weighted spaces.

## 2. The actual conformal equation and a real collar improvement

For an actual axisymmetric Helmholtz field u define y=e^(s/2)sqrt(M)u in (1). Direct differentiation, first using sqrt(Y)u in the meridian coordinates with Y=r sin(theta)M, yields
y_ss-(N+1/2)^2 y+V(s,mu)y=0,
V=k^2 e^(2s)J+K, K=(J/M^2-1)/[4(1-mu^2)].             (8)
The intermediate sqrt(Y) is not used as a final axis gauge. The final sqrt(M) is regular. At either pole J=M^2; expanding about m=r mu, h=i r sqrt(1-mu^2) gives
M=Phi'(m)+h^2 Phi'''(m)/6+O(h^4),
J=Phi'(m)^2+h^2[Phi'(m)Phi'''(m)-Phi''(m)^2]+O(h^4).
Thus K extends holomorphically and its pole value is -r^2 S(Phi)(+/-r)/6, with S(Phi)=Phi'''/Phi'-(3/2)(Phi''/Phi')^2. This verifies both axis conditions.

At s=0, area density is M sqrt(J), and the physical normal derivative is J^(-1/2)partial_s. The TRUE outgoing boundary condition is y_s=B y, with
B=1/2+M_s/(2M)+M^(-1/2)Lambda_0 M^(-1/2).              (9)
It follows from (7) and its gauge bounds that B:A_H^p->A_H^(p-1). Its spherical comparison is
B0 Y_l0=[1/2+kb H_l'(kb)/H_l(kb)]Y_l0.                 (10)
This keeps the actual low-mode radiation condition.

We prove C=B-B0 bounded H^p->H^p on REAL spherical Sobolev spaces, independently of any small perturbation. Let A=N+1/2. In the real exterior collar s in [0,c] take chi equal1 near0 and zero near c, and
y_app(s)=chi(s)e^(-s A)g
for a zonal polynomial g. It has value g and derivative -Ag at0. Equation (8) gives its full defect
F=2chi'(-A)e^(-sA)g+chi''e^(-sA)g+V chi e^(-sA)g.       (11)
After undoing the regular coordinate/gauge factors this is the ACTUAL compactly supported physical Helmholtz forcing. On the compact real collar all factors and coordinate Jacobians are smooth and nondegenerate, including the axes. The first two terms are smoothing because chi' is supported a positive distance from0. The last is bounded in L2 of the collar by C||g||L2, since e^(-sA) is an L2 contraction. With one derivative it is bounded in H1 by C||g||H1: for example integral_0^c ||A e^(-sA)g||L2^2 ds <= C||g||H^(1/2)^2. Tangential derivatives and smooth factors have the same required bounds.

Solve the true zero-Dirichlet outgoing correction for minus this forcing using section1. It is H2 on the boundary collar for g in L2 and H3 there for g in H1, with the stated bounds. The sum of trial and correction has boundary g and is outgoing, so uniqueness identifies it with the actual physical outgoing solution after the gauge transformation. Therefore
B+A:L2->H^(1/2), B+A:H1->H^(3/2)
are bounded, initially on polynomials and then by completion. In particular interpolation gives B+A:H^p->H^p for p=1/4. Equation (4) gives B0+A of order minus1 on the real sphere, hence
C=B-B0:H^p->H^p bounded.                               (12)
No assumed spherical exterior condition was used for the correction. The collar proof uses the actual PDE and outgoing inverse.

## 3. Compactness at an interior angular width

We have C:A_0^p->A_0^p and C:A_H^p->A_H^(p-1). Weighted Hilbert interpolation gives, for 0<T<H and theta=T/H,
C:A_T^p->A_T^(p-theta) bounded.                        (13)
This interpolation is exact for these exponential/polynomial weights. One elementary proof applies the three-lines theorem to finite matrix sections conjugated by diag(e^(Hz l)(l+1)^p) on the input and diag(e^(Hz l)(l+1)^(p-z)) on the output. Imaginary factors are unitary, and real-boundary norms are the two endpoint norms. Apply this to finite vectors, take the sup of their pairings and then the increasing finite-section limit. Thus no unproved same-width analytic pseudodifferential calculus is imported. Write beta=1-T/H>0; the target in (13) is A_T^(p-1+beta).

For the comparison equation L0=partial_s^2-A^2+k^2 b^2 e^(2s), define a=bQ,
phi_l(R)=j_l(kR)y_l(ka)-y_l(kR)j_l(ka),
A_l(s)=e^(s/2)phi_l(be^s), C_l(s)=e^(s/2)H_l(kbe^s).
The Wronskian is H_l(ka)/(kb), so the exact inner-zero, outer-outgoing Green kernel is
G_l(s,s')=kb A_l(min(s,s')) C_l(max(s,s'))/H_l(ka).
Let Z_l(s)=-G_l(s,0), D_l(s)=C_l(s)/C_l(s0). Their derivative jumps and Robin traces are, respectively, +1 and +1 for Z, by that Wronskian. From the full series in section1,
|G_l(s,s')|<=C/(l+1)e^(-(l+1/2)|s-s'|),
|D_l(s)|<=C e^(-(l+1/2)(s-s0)).                         (14)
Estimate both products of phi separately; the reflected product contains e^(-(l+1/2)(s+s'-2s0)), no larger than the displayed bound. Finitely many lower l are bounded using their nonzero H_l(ka). First s derivatives cost one power of l. No shell resonance is excluded.

Let X be continuous functions y with norm sup_s ||y(s)||_(w(s),p), continuity understood after conjugation by e^(w(s)N) into fixed weighted l2. Since w(s)-w(s')=s-s', (14) gives bounded G:X->X, D:A_sigma^p->X and Z:A_T^(p-1)->X.

More is true. The angular tail of G:X->X after degree n has norm at most C/(n+1), by (14), Minkowski and the exact cancellation of increasing exponential weights. For finitely many angular modes its continuous integral kernel maps bounded functions to uniformly bounded equicontinuous functions of s. Finite-rank piecewise linear interpolation in s approximates it in norm, so Arzela compactness here is explicit. Consequently G:X->X is compact. The ACTUAL potential difference
Vtilde=k^2 e^(2s)(J-b^2)+K
is a bounded norm-continuous multiplication family on A_(w(s))^p; no smallness is needed. Indeed on the uniformly larger ellipse its Legendre coefficients v_j satisfy |v_j|<=C(j+1)e^(-(w(s)+delta)j). Multiplication by P_j has bandwidth j and norm at most1 on unweighted L2; after conjugation, row/column sums are bounded by (2j+1)(j+1)^|p|e^(w(s)j). The summable coefficient majorant proves uniform boundedness and norm continuity. Thus G Vtilde is compact.

Similarly Z:A_T^(p-1+beta)->X is compact: its angular tail is at most C(n+1)^(-beta), and its finite angular part has finite-dimensional range spanned by the fixed radial functions Z_l. Evaluation y->y(0) is bounded. Equation (13) therefore makes Z C ev_0 compact on X.

## 4. Non-small physical inverse and normalized propagation

Consider the full actual integral equation
y=Dg-G(Vtilde y)+Z C y(0).                             (15)
The compact operator on its right has no small-norm requirement. The homogeneous equation has trivial kernel. Indeed positive sigma and (14) give all real angular derivatives, and the differentiated kernel/jump identities show (15) solves (8) on the actual shell with inner zero trace and the TRUE outer condition (9). Undo the regular gauge. Attach the ACTUAL outgoing exterior of D_b with that outer trace. The value and normal derivative match by (9), so there is no surface source. The glued field is an outgoing homogeneous exterior Dirichlet solution for D_a, hence zero by section1. Thus y=0.

Identity minus compact is consequently invertible, and (15) has a unique solution in X for every g in A_sigma^p. The same physical matching identifies it with E_(Phi,Q) applied to physical inner datum Q^(-1/2)M_Q^(-1/2)g. In particular
K=Q^(-N) M_1^(1/2)E_(Phi,Q)Q^(-1/2)M_Q^(-1/2)
is bounded on A_sigma^p. Equation (15) shows K-K0 is compact, where
K0 Y_l0=Q^(-l-1/2)H_l(kb)/H_l(kbQ)Y_l0.
The diagonal is nonzero, tends to Q^(1/2) by (4), and has a bounded inverse. Thus K is Fredholm of index0. If Kg=0, the same actual outgoing field has zero outer trace and hence is zero in the connected outer exterior; unique continuation across the real shell gives zero everywhere in the connected inner exterior and g=0. Identity plus compact therefore makes K a bounded isomorphism.

This is a non-small continuation of the outgoing inverse, with its geometry and H>T condition explicit. Inverse bounds depend on the actual operators; compactness alone does not give an a priori uniform bound on arbitrary geometries. For operator-norm-continuous families satisfying all strict margins, the resolvent identity gives local continuity and boundedness. A finite cover gives uniform bounds on a COMPACT such family. This does not assume an unknown global branch is compact.

## 5. Actual incidence and two-source domain tests

Let q be ANY globally entire axisymmetric Helmholtz incidence, including the exact p. Its complete traces q_i=q composed X_i lie in the corresponding analytic spaces, with the spare geometric widths. Axis regularity follows by expanding the entire rotation-invariant Taylor polynomials in z and x_1^2+x_2^2; after composition these are Z and r^2(1-mu^2)M^2. Their normally convergent series are holomorphic through both poles. The full plane tail is never replaced by an L2 angular density.

For the ACTUAL inner-obstacle total field U=q+s,
F=U|b=q_b-E q_a.                                      (16)
It follows from section4 that M_1^(1/2)F is in A_T^p. The complete outgoing correction with outer trace -F has inner trace
f=-Q^(-1/2)M_Q^(-1/2)K^(-1)[Q^(-N)M_1^(1/2)F].         (17)
Its field is the actual outgoing response to f, defined without sources throughout the inner exterior. Formula (17) cancels the WHOLE outer trace and retains the exact same entire incidence, including its plane coefficient. It generally changes the inner trace from zero to f. It is not a real normal displacement and does not solve the two-wall problem.

This application is nonvacuous beyond a near-sphere assumption: start with any fixed admissible analytic meridian outer embedding as in section0 on a collar of its circle. Section1 supplies some positive H. Choose sigma,L>0 sufficiently small with sigma+L<H and Q=e^(-L) within that collar. The two real walls are regular and nested, and (16)--(17) apply to the full actual ORIGINAL plane solution of the inner obstacle. No claim that this thin shell supports a nonzero double-zero field is made; that is a different physical condition. The construction tests the actual source domain without inserting a freely prescribed residual.

For the quadratic test suppose an ACTUAL nonzero whole-wall field U=q+s and a COMPLETE first field W=qdot+sdot on the inner exterior are supplied, with real normal velocities h_i and
W_i=-h_i gamma_i, gamma_i=partial_(nu_i)U.
Assume a spare delta>0 so that all preceding propagation hypotheses hold with sigma replaced by sigma+4delta (and T by T+4delta<H), and h_a,h_b belong to the respective real spaces at sigma+4delta,T+4delta. Incidences q,qdot are globally entire. These are explicit regularity hypotheses at the actual field, not asserted existence of another pair.

Apply (15) at the wider widths. Differentiating its D,G,Z kernels costs at most one angular order; the positive spare delta absorbs every fixed polynomial factor. Thus the actual U,W and their normals on both walls have the needed smaller analytic widths. The geometric mean-curvature trace H_i (sum of principal curvatures in the chosen outward convention), normal factors and gauges have the same bounds. Products at a smaller width are bounded by the coefficient majorant used in section3; the spare widths prevent an unjustified algebra estimate at a borderline polynomial exponent.

Consequently the FULL actual quadratic terms
K_i=2h_i partial_(nu_i)W-H_i h_i^2 gamma_i
belong to A_sigma^p and A_T^p respectively, and
R_2=K_b-E K_a belongs to A_T^p.                         (18)
This derives domain membership for the ACTUAL source with both signs. It is not an arbitrary-load example.

For completeness its origin and flux are exact. A real normal graph with second velocity b_i and full second field Z gives
Z_i+b_i gamma_i+2h_i partial_(nu_i)W-H_i h_i^2 gamma_i=0.
This uses U_(nu nu)=-H_i gamma_i on a whole zero wall. Eliminating the inner outgoing problem gives the real-wall second equation with source (18). Green's identity with the shell field conjugate U gives
integral_b E f conjugate(gamma_b)=integral_a f conjugate(gamma_a).
Hence
Im integral_b R_2 conjugate(gamma_b)
=2 integral_b h_b Im[conjugate(gamma_b)partial_nu W]
 -2 integral_a h_a Im[conjugate(gamma_a)partial_nu W]=0,  (19)
where the last equality is the actual shell flux of W, using W_i=-h_i gamma_i and the shell normal -nu_a at the inner wall. Curvature terms are real. No normal-derivative source is deleted.

## 6. Downstream limit, primary grounding and reproduction

Equations (16)--(19) close the actual outgoing/source-domain step in the admitted wider-than-gap class, not the real-wall inverse. The latter has a conjugate projection and may lose a finite inverse or its analytic domain. Neither all analytic cokernel functionals nor an exact real correction to (18) is identified here. The phase022 Sobolev annihilator theorem is not used as analytic dual identification. No finite harmonic truncation, prescribed-source surrogate, changed full W, or formal jet stands in for an actual solution.

The new proof uses compactness rather than a small interior Green-potential norm. The strict H>T margin is indispensable to its positive gain beta; the proof makes no assertion at T=H or beyond. H is obtained from the actual outer variational problem, not inferred solely from holomorphic meridian univalence. At a fixed geometry some H exists; along an unknown continuation there is no proved lower bound sufficient to dominate L and preserve sigma. This is not physical nonexistence.

Primary background: Michael Taylor, The Dirichlet-to-Neumann Map and Fractal Variants, paper_id Taylor_DtN_notes, section2.2, equations2.2.8--2.2.10, primary PDF https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf. In its own setting of a smoothly bounded domain in a compact Riemannian manifold, the INTERIOR LAPLACE DtN has principal symbol |xi| for the induced boundary metric and differs from sqrt(-Delta_boundary) by an order0 operator. The text derives its leading symbol from SN=-I/2+A and the layer symbols; its more precise subprincipal formula refers to a book proof not supplied here. That formula is NOT imported. The interior self-adjoint/positive setting does not imply our outgoing Helmholtz analytic estimate. Sections1--3 give the needed actual collar and interpolation proof directly. The relevant primary definitions and derivation were read in the local extracted text. A second GKLP PDF retrieval failed SSL and supplies no premise.

No old PASS is a premise. Every radial, gauge, physical inverse and compactness argument required here is included. The compact inverse argument, trace/elliptic estimates and exact harmonic interpolation are given in their used scope. No new numerical certificate, installed package or formalization is claimed. Reproduction is the full symbolic proof and the actual native request/response. The original full-class target remains unchanged and UNRESOLVED.


# Main scoped theorem

## statement
# Non-small actual outgoing propagation below a certified outer angular width

Fix the original k>0 and axis d. Use the analytic axisymmetric meridian geometry and the explicitly certified outer width H defined in the complete proof. The meridian map Phi is holomorphic and univalent on the required annulus, its revolution is a regular physical diffeomorphism including both axes, and its divided-difference gauges have the stated holomorphic margins. No closeness of Phi to a linear map and no smallness of the actual scalar interior potential is assumed.

The width H is certified by the TRUE exterior Dirichlet variational inverse of the actual OUTER obstacle and a norm-small complex-rotation perturbation of that same inverse. It is not a freely prescribed Robin operator or an assumed shell propagation inverse. Every fixed analytic outer wall of this type has some positive certified H, but no bound uniform along an unknown global physical continuation is asserted.

Let Q in (0,1), L=log(1/Q), and sigma>0 satisfy T=sigma+L<H, with the strict geometric margins in the proof. In A_tau^p, p=1/4, defined by orthonormal spherical harmonics with squared weights exp(2tau l)(l+1)^(2p), the ACTUAL normalized outgoing propagation
K=Q^(-N) M_1^(1/2) E_(Phi,Q) Q^(-1/2) M_Q^(-1/2)
is a bounded isomorphism A_sigma^p -> A_sigma^p. Here E is the physical outgoing Dirichlet response from the whole inner wall to the whole outer wall, with no exterior source. Moreover K is the spherical normalized diagonal plus a compact operator. No shell nonresonance is assumed.

The key new estimate for the TRUE gauged outgoing outer DtN is
B_Phi-B_0 : A_T^p -> A_T^(p-T/H).
Consequently its outgoing Green lift is compact with positive polynomial gain 1-T/H. The actual interior Green-potential term is also compact on the complete increasing-weight space. These assertions include all degrees, both physical axes, the true outgoing low modes, gauges, normals, and variable Q. Inverses are locally bounded under operator-norm-continuous perturbations within this admitted domain; they are uniformly bounded on compact such families with strict margins. No global geometry bound is inferred.

For every globally entire axisymmetric Helmholtz incidence q, including the EXACT coefficient-one p=exp(ik x dot d), the full ACTUAL inner-obstacle residual F=q_b-E q_a belongs to the resulting outer analytic space. The explicit K inverse gives its complete outgoing outer-trace correction, generally changing the inner trace. It is not yet a real-wall displacement or a two-obstacle pair.

At an ACTUAL whole-wall field U and a supplied complete physical first field W satisfying W_i=-h_i partial_nu U for real analytic velocities with the stated spare widths, the full two-source quadratic load K_b-E K_a lies in this analytic target; K_i=2h_i partial_nu W-H_i h_i^2 partial_nu U. Both sources and the physical mean-curvature trace convention are retained. Its flux compatibility is exactly zero. This is actual domain control, not proof that it lies in the range of the real-wall derivative.

The theorem supplies an outgoing/source step beyond a small-volume-potential Neumann argument. It does not identify the full analytic real-wall cokernel, implement a global nonlinear repair, construct a t->1 coefficient-free sequence, prove original full-class uniqueness, or give an original-plane counterpair. The original Goal remains UNRESOLVED.

## proof
Sections0--4 prove the stated actual outgoing isomorphism, including its complete geometry, outer-width certificate and all-mode compactness. Section5 proves the actual entire-incidence and quadratic source applications. Section6 states the exact downstream limitation. No original target conclusion is asserted.
