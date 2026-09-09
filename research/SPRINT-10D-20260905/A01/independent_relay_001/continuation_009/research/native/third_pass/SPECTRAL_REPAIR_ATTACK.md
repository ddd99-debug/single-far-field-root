# Flat spectral repair on actual shells, and the remaining global field condition

RH_MODE=RETHLAS_ONLY; problem_id=`relay001/continuation_009_third_pass`.
This is a scoped candidate proof, not a solution of original alternative A or B. Its purpose is to test and partly implement exact removal of the new Borel family's flat defect. No whole-original verifier has been called.

## 1. Precise setting and definitions

For the construction use frequency 1, the first two positive zeros a<b of j_1, and

`Omega_0={a<|x|<b}`, `U_0(x)=j_1(|x|)(theta_x+i theta_y)`.

A real parameter family is smooth in a local spatial topology if every fixed spatial seminorm, with every parameter derivative, is continuous on one common parameter interval. A family is flat at zero if every parameter derivative at zero vanishes in all those seminorms. Taylor's theorem then gives O(|t|^N) for every fixed derivative, seminorm and N. Flatness does not assert zero at a nonzero t.

Assume the following concrete output of a Borel construction, or any other construction, is given on a common interval around zero:

* Two real smooth radial graphs `r=r_a(t,theta)` and `r=r_b(t,theta)`, smooth in t and theta, with initial radii a,b. They remain positive and strictly separated. Let Omega_t be the shell between them.
* A complex Helmholtz family U(t,x), smooth jointly in t and x on a fixed real neighborhood of the closed base shell large enough to contain every Omega_t. Its base value is U_0.
* Both composed traces `U(t,r_R(t,theta)theta)` are flat at t=0 in every smooth sphere norm, R=a,b.

No convergence of its formal series is assumed. The separate `BOREL_FLAT_FAMILY.md` is intended to establish this input from explicitly compatible formal data; this proof does not revalidate an optional upstream seed. The global entire-plus-outgoing split is not needed for the spectral repair theorem, and crucially is not asserted for its repaired field.

Use the smooth reference maps

`T_t(r theta)=[r+(1-s(r))(r_a(t,theta)-a)+s(r)(r_b(t,theta)-b)]theta`,

where s(a)=0,s(b)=1 and s is fixed smooth. For small t these are diffeomorphisms from the closed reference annulus to the new closed shells. They extend smoothly a little beyond each boundary. Similar maps with additional inner displacements will be used below. Their Jacobians are positive. The two enclosed radial obstacles separately have connected exteriors; no claim about a connected exterior for the shell as an obstacle is made.

## 2. Dependencies and source interpretation

The elementary spectral facts used are these: on a bounded smooth domain the real Dirichlet Laplacian, with domain `H^2 intersect H^1_0` in L2, is self-adjoint with compact resolvent, has a discrete positive spectrum of finite multiplicities tending to infinity, and has smooth eigenfunctions. On such domains the Dirichlet elliptic estimate gives `||u||_(H^(s+2)) <= C_s(||(-Delta-z)u||_(H^s)+||u||_(L2))` for fixed z and integers s>=0. These follow from the Dirichlet variational inverse after a positive shift, Rellich compactness, the compact self-adjoint spectral theorem, and smooth boundary elliptic regularity. The statements require neither simple eigenvalues nor a connected boundary.

For the concentric base, the complete retained all-order proof, sections 3–4, proves that `j_l(a)y_l(b)-j_l(b)y_l(a)` vanishes only at l=1. Separation of variables then shows that eigenvalue 1 has exactly the three-dimensional real eigenspace

`span{j_1(r)theta_x,j_1(r)theta_y,j_1(r)theta_z}`.

In degree 1 the inner zero of j_1 and nonzero y_1 force the irregular coefficient to vanish. The normalized real basis is `phi_i=c j_1(r)theta_i`, where

`c=[(4pi/3) integral_a^b j_1(r)^2 r^2 dr]^(-1/2)>0`.

No finite-dimensional seed certificate is needed for this base eigenspace statement. The retained phase proof accounts for every angular degree.

Primary literature was consulted before using domain-variation ideas: J. Haddad and M. Montenegro, *The C^r dependence problem of eigenvalues of the Laplace operator on domains in the plane*, paper_id=`HaddadMontenegro2016`, arXiv_id=`1505.02453v4`, theorem_id=`Theorem 1; proof via Theorem 3`. The full relevant theorem says: if a bounded domain in R^n admits the divergence theorem, a C^(r+1) curve of C1 embeddings starts at the identity, lambda_0 is a multiple Dirichlet eigenvalue with C1-up-to-boundary basis u_i, and the polynomial det(A-mu B) has a simple real root mu, where `A_ij=integral_boundary (partial_nu u_i)(partial_nu u_j)(V dot nu)` and `B_ij=integral_domain u_i u_j`, then a C^r eigenpair branch exists with derivative lambda'(0)=-mu. [Source](https://arxiv.org/abs/1505.02453).

The definition of embeddings, the complete theorem and its proof's pulled-back form/boundary integration were read in the downloaded extraction. Its simple-root hypothesis is unsuitable for maintaining a double eigenvalue. Thus that eigenbranch theorem is not applied to our family. Instead the entire isolated cluster is represented by a smooth matrix; we prove the smoothness and the bilinear Hadamard identity required here. Individual ordered eigenvalues need not be selected differentiably. This distinction avoids adding an unproved spectral-simplicity assumption.

# lemma lem:smooth_cluster

## statement

For smooth finite-parameter perturbations of the base shell, the isolated cluster near eigenvalue 1 has a smooth real rank-three orthogonal spectral projection after unitary pullback to L2(Omega_0). It has local smooth real orthonormal frames, smooth in every fixed spatial Sobolev norm. In such a frame the compressed operator L-1 is a smooth real symmetric 3 by 3 matrix. At the base its derivative in an outward boundary normal displacement h is

`H_ij=-integral_(boundary Omega_0) h (partial_nu phi_i)(partial_nu phi_j) dS`.

## proof

For a perturbation map T with Jacobian J, use the unitary pullback `u -> J^(1/2)(u composed with T)`. The transformed Dirichlet operator L has common domain `H^2(Omega_0) intersect H^1_0(Omega_0)`. Its differential coefficients depend smoothly on the parameters, so L varies smoothly as a bounded map from that domain with H2 norm to L2. This is a finite-parameter assertion; no inverse function theorem on an unqualified Frechet space is used.

Choose a small circle in the complex plane around 1 containing no other base eigenvalue. The base resolvent maps L2 boundedly to the common H2 domain. The resolvent identity and its Neumann series give a smooth uniformly bounded perturbed resolvent all along this circle for parameters sufficiently small. Integrating it gives a smooth finite-rank spectral projection P. Since it is the projection of a self-adjoint real operator onto a real spectral cluster, P is orthogonal and preserves real functions. Its rank stays three, for projections within operator norm less than one have the same finite rank.

The elliptic estimate and the same resolvent identity in higher Sobolev spaces yield smoothness in each fixed Sobolev norm. Explicitly, for every positive integer N and any fixed scalar c_0, the same projection equals `(2pi i)^(-1) integral_contour (z-c_0)^(N-1)(z-L)^(-N) dz`. The scalar residue at every enclosed eigenvalue is one. Repeated resolvents and elliptic regularity therefore give arbitrary finite smoothing order and its parameter derivatives. Apply P to the initial basis and orthonormalize by a smooth positive Gram-matrix inverse square root. This gives the stated frame and smooth compressed matrix. This construction does not diagonalize that matrix.

For its derivative, let u_i(s) be the corresponding physical orthonormal frame. At s=0 every u_i is an eigenfunction at 1, and its Eulerian derivative has boundary value `u_i'=-h partial_nu phi_i`, obtained by differentiating the zero boundary trace. Differentiate the bilinear expression

`integral_(Omega_s) [grad u_i(s) dot grad u_j(s)-u_i(s)u_j(s)]`.

Integration by parts using `-Delta phi_i=phi_i` converts the two interior differentiated terms to boundary terms `u_i' partial_nu phi_j` and `u_j' partial_nu phi_i`. The moving-domain term is `h partial_nu phi_i partial_nu phi_j`, since both zero traces make the gradients normal at the boundary. Substitution gives `-2h product+h product=-h product`. Changes of frame within the eigenspace do not add a term: the undifferentiated compressed L-1 is zero. This proves the formula with the claimed sign. ∎

# lemma lem:flat_quasimodes

## statement

Under the input hypotheses, there is a smooth real orthonormal frame q_1(t),q_2(t),q_3(t) of the above cluster for Omega_t such that the first two columns of its compressed L_t-1 are flat. Its first two vectors span projections of two Dirichlet quasimodes that agree, to every parameter order, with the pulled-back real and imaginary parts of U(t).

## proof

Pull U(t) back to the fixed annulus, including the unitary Jacobian factor. Its two boundary traces remain flat, since multiplication by the smooth Jacobian preserves flatness. On the reference annulus, fix collar cutoffs and extend a pair of sphere functions inward as a function constant in the normal collar coordinate times the cutoff. This is a continuous linear extension `C^infinity(boundary Omega_0) -> C^infinity(closure Omega_0)` with the prescribed boundary values. Subtract this extension from each of the pulled-back real and imaginary parts. The results w_1,w_2 have zero Dirichlet trace, differ from the original fields by flat functions, and satisfy

`(L_t-1)w_i(t)=flat` in every fixed Sobolev norm.

The equation follows because the original U solves Helmholtz exactly and the subtracted function, together with every derivative, is flat. At zero, w_1,w_2 are `j_1(r)theta_x` and `j_1(r)theta_y`, hence linearly independent.

Let P_t be the cluster projection. The complement spectrum stays a positive distance from 1. The operator `L_t-1+P_t` is invertible for small t, including on the cluster where its eigenvalues are close to 1. Thus

`(1-P_t)w_i=(L_t-1+P_t)^(-1)(1-P_t)(L_t-1)w_i`.

The elliptic estimates show this is flat in every Sobolev norm. Therefore v_i=P_t w_i remain independent and have `(L_t-1)v_i` flat. Gram-Schmidt on v_1,v_2 gives q_1,q_2 with the same property, and completion using the projection of phi_z gives q_3. Smoothness and realness follow from smooth projection and ordinary nondegenerate Gram-Schmidt. At zero this is exactly the ordered normalized x,y,z basis. The matrix entries against q_1 or q_2 of L_t-1 are flat; symmetry gives both columns and rows. ∎

# lemma lem:five_controls

## statement

At the concentric shell, inner radial quadratic displacements can independently control the five entries `(11,22,12,13,23)` of the compressed L-1 matrix. Five fixed real quadratic functions give the identity as the derivative on these entries.

## proof

For an inner radial displacement h(theta), the outward normal displacement of the shell is -h. Also `partial_nu phi_i=-c kappa_a theta_i` there, with kappa_a=j_1'(a) nonzero. The preceding lemma gives

`H_ij=c^2 a^2 kappa_a^2 integral_(S2) h(theta) theta_i theta_j dOmega`.

For a real symmetric matrix M define

`h_M(theta)=theta^T [(5M-(tr M)I)/2] theta`.

The sphere fourth moment `integral theta_i theta_j theta_p theta_q=(4pi/15)(delta_ij delta_pq+delta_ip delta_jq+delta_iq delta_jp)` implies

`integral h_M theta_i theta_j=(4pi/3) M_ij`.

Consequently the derivative equals gamma M, where `gamma=(4pi/3)c^2 a^2 kappa_a^2>0`. Take M to be the five symmetric matrices with respectively sole diagonal entry 11 or 22, or the symmetric pair of entries 12,13,23 equal to one. The five displacements h_M/gamma have exactly the claimed independent derivatives. This calculation is exact; no approximate rank test is used. ∎

# theorem thm:flat_spectral_repair

## statement

For every family satisfying the hypotheses of Section 1, there are five smooth real scalar functions eta_j(t), all flat at zero, and five fixed real quadratic sphere functions h_j, such that replacing only the inner graph by

`r_a^*(t,theta)=r_a(t,theta)+sum_(j=1)^5 eta_j(t)h_j(theta)`

produces the following properties on one common small parameter interval:

1. The two radial obstacles remain smooth, bounded, positive, strictly nested, and individually have connected exteriors. Every original graph Taylor coefficient is unchanged.
2. The Dirichlet Laplacian on the corrected shell has an eigensubspace of real dimension two at eigenvalue 1. Its total multiplicity may be three; exact multiplicity two is not claimed.
3. A smooth complex field W(t) solves `(Delta+1)W=0` exactly on the corrected shell, has zero trace on both boundaries exactly, and agrees to every parameter order, after reference pullback, with the original U(t). Its real and imaginary parts remain independent for small t.

The statement does not assert a globally entire incident field plus outgoing extension for W(t).

## proof

Add the five inner controls of lem:five_controls to the given graphs and use the resulting unitary reference maps to form L_(t,eta) and its cluster projection P_(t,eta). Starting with the frame q_i(t) from lem:flat_quasimodes, project it into this new cluster and orthonormalize smoothly. Call the result e_i(t,eta). At eta=0 it is exactly q_i(t). For the compressed real symmetric matrix

`A_ij(t,eta)=<e_i(t,eta),(L_(t,eta)-1)e_j(t,eta)>`,

let F(t,eta) list entries `(11,22,12,13,23)`. Then F(0,0)=0, F(t,0) is flat, and its eta derivative at (0,0) is the identity by lem:five_controls. Derivatives of the chosen frame introduce no additional base term because A(0,0)=0.

The ordinary finite-dimensional smooth implicit-function theorem gives a unique small smooth eta(t) with eta(0)=0 and F(t,eta(t))=0. This use of the theorem has a proved invertible Jacobian, not merely a dense infinite-dimensional range. To verify flatness without assuming analyticity, write

`0=F(t,0)+B(t)eta(t)`,

`B(t)=integral_0^1 D_eta F(t,s eta(t)) ds`.

B(t) is smooth and invertible near zero. Hence `eta(t)=-B(t)^(-1)F(t,0)` is flat in every parameter derivative.

After this correction the compressed matrix has the form diag(0,0,A_33). The cluster is an invariant subspace of L, so e_1 and e_2 are exact eigenfunctions with eigenvalue 1, not just vectors with two zero Rayleigh quotients. Positivity/separation of the radial graphs follow by continuity and smallness; the extra correction is real and quadratic spatially. It is flat in t, so all graph jets are preserved.

For the field statement, the two projected quasimodes v_i=P_t w_i can be written `v_i=sum_(j=1)^2 q_j(t) C_ji(t)` with a smooth real invertible 2 by 2 matrix C(t). Replace q_j by e_j(t,eta(t)) in this formula and undo the corrected unitary pullback. Each result is an exact real Dirichlet eigenfunction on the corrected shell. Since eta is flat, e_j(t,eta(t))-q_j(t) is flat in every fixed Sobolev norm. Since v_i-w_i and the boundary lifting are flat, these exact fields agree to every parameter order with Re U and Im U under their respective reference maps. Combine them as real part plus i times imaginary part to obtain W. Independence persists from the base and invertibility of C. ∎

## 3. Why the theorem does not remove the physical far-field defect

This corrects the bounded-shell equation and its two zero traces exactly, including all the original formal jets. It gives no prescribed Cauchy data at infinity. Even with real-analytic spatial graphs at each nonzero t, a local continuation across a boundary need not continue globally as an entire incident field plus an outgoing field. The Dirichlet eigenfunction was obtained from a bounded-domain spectral projection, not from a global Helmholtz function space.

The retained `LINEAR_SCALE_DIAGNOSTIC.md` supplies an explicit relevant distinction: fully analytic, resonance-compatible two-sphere traces can have normalized regular coefficients with only geometric decay. At a sufficiently large real radius their forced incident coefficients fail even to tend to zero. Hence analytic shell solvability alone does not imply global entire incidence. That retained example is about prescribed nonzero traces; it is not a counterexample to global realization of the particular repaired zero-boundary eigenfield above. The latter remains an unproved implication, not a falsified claim.

Nor has the original fixed coefficient-one plane been recovered. The variable incident family before this spectral repair was auxiliary, and this repair has not even supplied a global incident for W(t). The exact original problem is unchanged.

# lemma lem:incidence_kernel

## statement

Let D_- and D_+ be smooth admissible obstacles with closure(D_-) contained in D_+. Assume their shell Omega=D_+\closure(D_-) is connected. At a fixed k>0, the vector space of globally entire Helmholtz incidences whose scattered far fields agree for these two obstacles embeds linearly into the complex Dirichlet eigenspace of the shell at k^2. In particular its dimension is finite and no nonzero incidence works when k^2 is not a shell eigenvalue.

## proof

For such an incidence v, let U_- be the inner-obstacle total field. Rellich's lemma and exterior unique continuation make U_-=U_+ on the connected exterior of D_+. Thus U_- vanishes on both shell boundaries, solves Helmholtz in the shell, and belongs to H^1_0 there by ordinary smooth boundary regularity. It gives the stated eigenfunction.

If that eigenfunction is zero, unique continuation in the connected inner exterior gives U_-=0 throughout. Thus v equals the negative of an outgoing scattered field outside a ball. A globally regular Helmholtz field cannot also be outgoing unless it is zero: apply Green's imaginary flux identity in a large ball, the outgoing far-field identity, Rellich, and then global unique continuation. Equivalently each global regular j_l mode contains an incoming part, so an outgoing regular expansion is zero. Therefore the restriction map is injective. Compact-resolvent Dirichlet spectral theory proves the dimension and nonresonance conclusions. ∎

# theorem thm:flat_nonresonant_realizations

## statement

Suppose one has any smooth nested radial family and a smooth nonzero entire incident family near t=0 with actual flat far-field difference. The full collection of its graph and incident Taylor jets does not force incidence-only exact solvability of those realized graphs. There is a flat common dilation of the two graphs preserving every jet and the flat far-field difference, and a sequence t_n decreasing to zero, such that at each t_n no nonzero entire incident field produces equal scattered far fields for the dilated obstacles.

## proof

Take t_n=2^(-n) for n>=n_0, with n_0 sufficiently large that all bump intervals below lie inside the common parameter interval, and radii delta_n=t_n/8 so their positive bump intervals are disjoint. Let beta be a fixed real smooth compactly supported function in (-1,1), equal to one at zero. Write lambda_j(t_n), j>=1, for the positive Dirichlet eigenvalues of the actual undilated shell at t_n, repeated with multiplicity. Under common spatial dilation by c>0 its eigenvalues become c^(-2)lambda_j(t_n). The forbidden scale factors for retaining k^2 in the spectrum are the countable set `{sqrt(lambda_j(t_n))/k:j>=1}`. This set cannot fill any nonempty open interval.

Choose real a_n, as small as necessary, with `1+a_n>0`, `1+a_n` outside that set, and

`0<|a_n|<=2^(-n^2) delta_n^n t_n^n`.

Define `c(t)=1+sum_n a_n beta((t-t_n)/delta_n)` for positive t and c(t)=1 on t<=0, with c=1 also off the bump supports. For each fixed derivative order q and power N, on the n-th support

`|partial_t^q(c-1)|/|t|^N <= C_q |a_n| delta_n^(-q) t_n^(-N)`.

The right side tends to zero faster than a geometric sequence. Disjointness gives smooth extension and flatness at zero. Multiplying both graph radii by c(t) preserves all their jets, positivity, nesting and connected exteriors. Keep the incident family unchanged.

The direct exterior solution operator and its far-field map depend smoothly on the graph and incident traces in fixed local norms, by `lem:actual_smooth_scattering_transfer` in the Borel packet (the primary analytic direct-solution theorem followed by the outer Green representation). Composition with a flat perturbation changes every parameter jet by zero. The actual far-field difference therefore remains flat. At t_n, however, the corrected shell has no eigenvalue k^2 by construction. Lemma incidence_kernel shows that no nonzero entire incidence can give exact equality there. The original incident remains nonzero for small t because its value at zero is nonzero on some fixed compact. ∎

This is an exact countertest involving genuine obstacles and the Helmholtz scattering problem, not a floating-point residual. It refutes a universal inference from the formal jets, or a universal incidence-only repair for arbitrary smooth Borel realizations. It does not rule out specially chosen flat graph corrections, as the preceding spectral-repair theorem itself demonstrates on the shell. It does not assert that the particular Borel construction supplied by another worker has the deliberately inserted nonresonances.

## 4. Exact transformation to the original fixed k,d

Let Q be an orthogonal matrix with Q e_z=d and use y=k Q^T x. If the normalized auxiliary graphs enclose D, the physical graphs enclose `(1/k)QD`. Smoothness, boundedness, nesting, and connected exterior are preserved. A normalized Helmholtz field V gives `V_phys(x)=V(k Q^T x)`, solving `(Delta_x+k^2)V_phys=0`. The normalized plane exp(i y_z) becomes exactly exp(i k x dot d), with coefficient one. If a normalized outgoing field has convention `s(y)=e^(i|y|)s^infinity(yhat)/|y|+O(|y|^(-2))`, then

`s_phys^infinity(xhat)=(1/k)s^infinity(Q^T xhat)`.

Thus exact equality and flatness transform with the same fixed factor for both obstacles. This normalizes only the auxiliary constructions; no nonexistent terminal pair is being claimed.

## 5. Verification and first open arrow

The positive result is a complete candidate proof of flat spectral repair on bounded shells under its stated Borel-family hypotheses. The negative result is an exact countertest to incidence-only repair from arbitrary realized jets. No approximate eigenvalue computation, numerical rank determination, or native proof-verifier run is claimed. The finite-dimensional control rank was derived from the exact fourth moment; the spectral projection and implicit function theorem were applied with their hypotheses stated and checked.

The first unresolved implication after the positive spectral repair is:

**The repaired exact complex Dirichlet shell field, with all retained formal jets, admits a globally entire incident plus outgoing exterior realization compatible with the required incidence class.**

Even that would not establish an admissible exact endpoint for the coefficient-one plane, nor alternative A for all arbitrary nonnested obstacles. Those original requirements remain unproved. All results here are scoped author-side work for a separate controller fresh check.

Terminal verdict: **CHECKPOINT**.
