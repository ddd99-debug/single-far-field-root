# C087 SEMANTIC: prescribed delta density versus finite-codimensional monotonicity

Terminal verdict: **CHECKPOINT**.

Original target: **UNRESOLVED**. Status of the mathematics below: **AUTHOR_RESEARCH**, not independently verified. **NOT_FORMALIZED**. No verifier, Archon, Lean, new model session, installation, Git operation, or original-pair construction was performed.

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE NEW_CONTEXT; configured gpt-6-astra/ultra; effective backend UNVERIFIED. This worker owns only this SEMANTIC directory. The native memory id is `c018_original/C018_NATIVE_LEAD_001`.

## Exact task and exposure

The original obstacles are arbitrary bounded open smooth sound-soft obstacles in R3 with connected exterior. The original incident field is exactly p_d(x)=exp(ik x·d), k>0 fixed, d in S2 fixed, coefficient one. No extra incidence or physical geometric restriction is introduced below.

The assigned obligation is whether a full-operator inequality valid outside finitely many L2 angular directions can be passed to the prescribed delta_d density, particularly after orthogonal projection. The initial calculation was completed and saved in INITIAL_JUDGMENT.md before any current author's proof or monotonicity paper was read. Inputs already read at that point were the original problem, current common contract, BRIEF, BOUNDARY, USER_ATTACHMENT and ROOT_CONTROL. This is not pristine blindness.

After that calculation, I read the public Albicker–Griesmaier paper downloaded by D2, including its definitions, Theorem 3.2, the complete proof of Theorem 4.1, and Theorem 5.3 with its complete proof. I received D2's independently derived actual-ball test and the lead's same-pair follow-up. I did not import current author draft proofs as established premises.

## Conventions and external source boundary

Let X=L2(S2,ds), with inner product <f,g>=integral f conjugate(g) ds, linear in the first argument. Define

H g(x)=integral_(S2) exp(ik x·omega) g(omega) ds(omega).

The source normalization is u_g^s(r theta)=exp(ikr)(F_D g)(theta)/(4 pi r)+O(r^-2). Thus S_D=I+i c F_D, with c=k/(8 pi^2). Here S_D denotes the scattering operator, never the single-layer operator.

The contextual external theorem is Albicker–Griesmaier, *Monotonicity in inverse obstacle scattering on unbounded domains*, Inverse Problems 36 (2020) 085014, DOI [10.1088/1361-6420/ab98a3](https://doi.org/10.1088/1361-6420/ab98a3), paper_id `Albicker-Griesmaier-2020-IP-36-085014`, theorem_id `Theorem 5.3`, arXiv id not identified. Its full assertion: for open bounded Lipschitz B,D in R^n, n=2 or 3, with connected exterior of D and exclusively Dirichlet boundary conditions, B subset D implies Re(F_D) <=fin -H_B*H_B, while B not subset D implies this finite-eigenvalue order fails. H_B maps L2 angular densities to H^(1/2)(partial B). The order means the difference has finitely many negative eigenvalues, equivalently its quadratic form is nonnegative on a finite-codimensional orthogonal complement (Lemma 5.2).

For a smooth-kernel self-adjoint comparison operator one may choose the exceptional space to be exactly its finite negative spectral space. Its eigenfunctions are smooth because v=lambda^(-1)Mv for nonzero eigenvalues. Thus the smooth-V hypothesis below is legitimate for that canonical choice; it is not asserted for an arbitrary exceptional L2 subspace chosen without regularity.

For the physical test below B is strictly interior to D. The source's proof uses exterior continuation and a compact boundary factorization; its localized waves have freely chosen densities and do not converge to prescribed delta_d. The theorem concerns the full far-field operator. It gives no two-obstacle scattering-adjusted energy inequality. Such an inequality is not assumed in this packet. The source's H^(1/2) probing norm is distinguished from the L2 boundary norm H_B^0 used in the explicit ball calculation.

Primary source read locally: `../D2/albicker_griesmaier_2020.pdf` and `.txt`. Public author copy: https://ianm.math.kit.edu/downloads/rg-ip/griesmaier/monotonicityhelmholtzobstacle.pdf . Native search calls and all returned theorem text are preserved in NATIVE_SEARCH_RAW.json. Their results were not applicable; targeted public search did not supply a directly applicable adjusted two-sound-soft-obstacle theorem. This is a retrieval limitation, not a claim that no such theorem exists.

## Lemma 1: exact projected cap limit

### Statement and hypotheses

Let V be finite-dimensional and contained in C-infinity(S2), with X-orthonormal basis v_1,...,v_m. Let g_e be nonnegative smooth functions supported in the geodesic e-cap about d, of integral one. Set

q_e=(I-P_V)g_e,

h_d(omega)=sum_(j=1)^m conjugate(v_j(d)) v_j(omega).

Then P_V g_e tends to h_d in every C^r(S2), q_e tends distributionally to delta_d-h_d ds, and H q_e tends to p_d-H h_d locally with every spatial derivative. The correction vanishes identically if and only if v(d)=0 for every v in V.

### Proof

The coefficient <g_e,v_j> is the average of conjugate(v_j) against a probability density in an e-cap. Thus

|<g_e,v_j>-conjugate(v_j(d))| <= e ||grad_(S2) v_j||_infinity.

Multiplying by each fixed basis function proves every C^r estimate for the projection. Testing q_e against any smooth function proves distributional convergence. Differentiating the Herglotz kernel proves local C^r convergence, because all differentiated kernels are uniformly continuous on compact x-sets times S2.

By orthonormality,

||h_d||_X^2=sum_j |v_j(d)|^2.

The right side vanishes exactly when evaluation at d annihilates V. To see that H h_d cannot vanish identically unless h_d=0, differentiate H h_d at x=0. Every polynomial moment of h_d ds then vanishes. Restrictions of polynomials are dense in C(S2), so h_d ds=0. If H h_d vanishes on a nonempty open spatial set, analyticity first extends that identity to all R3. This also proves the stated equivalence for the physical correction. QED.

### Quantitative and normalization consequences

The projected correction is order one in the physical field even though it is relatively small in L2 angular norm. Indeed

||g_e||_X >= [2 pi(1-cos e)]^(-1/2),

||q_e||_X^2=||g_e||_X^2-||P_V g_e||_X^2,

and ||P_Vg_e||_X^2 tends to the finite number sum_j|v_j(d)|^2. Hence ||q_e||_X/||g_e||_X tends to one. Dividing q_e by its diverging norm instead gives a physical incident field tending to zero, not to the coefficient-one plane wave.

No alternative sequence in V-perp can converge distributionally to delta_d unless V vanishes at d: simply test that sequence against conjugate(v_j). Local physical convergence is a different topology; Lemma 4 and the ball test address that potential repair without assuming distributional convergence.

For V equal to the constant functions, h_d=1/(4 pi), Hh_d=j_0(k|x|)=sin(k|x|)/(k|x|), and the projected limiting incidence is exactly p_d-j_0(k|x|).

### Scope

This is an exact angular-to-physical incidence calculation, not a replacement of the original incident field. Standard continuous dependence of the exterior Dirichlet problem on its boundary data implies convergence of the actual scattered fields for q_e to those for p_d-Hh_d. The limiting scattered field is therefore generally the response to a different entire incident wave.

## Lemma 2: what one original column cancels

### Statement

For an actual hypothetical original same-data pair write A=F_2-F_1. Then A delta_d=0. For the projected densities of Lemma 1,

A q_e -> -A h_d.

This correction vanishes exactly if h_d belongs to the actual coincidence kernel of A; one original column does not assert that fact.

If C_raw=Re A, then its limiting projected quadratic form is

<C_raw(delta_d-h_d),delta_d-h_d>
= -Re[(A h_d)(d)] + Re<A h_d,h_d>.

### Proof

All far-field kernels are smooth in both angular variables. Apply their continuous extensions to the distributional limit in Lemma 1, or integrate their kernels directly. Since A delta_d=0, A(delta_d-h_d)=-Ah_d. Pairing with delta_d-h_d and taking real parts gives the formula. QED.

### Rejected intermediate implication

The exploratory implication

A delta_d=0 implies (-Re F_1-P)delta_d=(-Re F_2-P)delta_d

for a common probe operator P is unsupported: it forgets A*delta_d. The lead acknowledged and repaired this author-side inference. It was not a fresh verifier rejection. The exact valid unitary repair follows next.

## Lemma 3: actual same-pair scattering adjustment

### Statement

For actual sound-soft obstacles at the same real k, let S_j=I+i cF_j, c=k/(8 pi^2), and suppose A delta_d=0. Define

K=S_1* A,  C=Re K.

Then K delta_d=K*delta_d=0 and consequently C delta_d=0. Moreover

A*delta_d=-i c A*F_1delta_d.

For any smooth finite-dimensional V and h_d=P_Vdelta_d,

<C(delta_d-h_d),delta_d-h_d>=<C h_d,h_d>.

Every smooth eigenfunction v of C with nonzero eigenvalue has v(d)=0. This last assertion concerns the spectral space of C itself, not of C minus a positive energy operator.

### Physical unitarity and its normalization

For smooth angular g, spherical coordinates about theta and integration by parts in t=omega·theta give

Hg(r theta)=(2 pi/(ik r))[exp(ikr)g(theta)-exp(-ikr)g(-theta)]+O(r^-2).

The endpoint values of the azimuthal average are 2 pi g(theta) and 2 pi g(-theta); a second integration by parts gives the stated remainder. This also gives the radial derivative asymptotics. Adding u_g^s shows that the outgoing coefficient of the total field is (-2 pi i/k)S_Dg, while its incoming coefficient is (2 pi i/k)g(-theta).

Green's identity in the truncated physical exterior, using total Dirichlet data zero on the entire obstacle wall, says the imaginary flux across a large sphere is zero. Its limiting value is the positive constant 4 pi^2/k times (||S_Dg||_X^2-||g||_X^2). Hence S_D is an isometry. The smooth-kernel operator F_D is compact, so I+i cF_D is Fredholm of index zero. Its isometry implies injectivity, and index zero then gives surjectivity. Thus S_D is unitary. The argument retains all components of the physical wall and uses no incidence beyond a linear testing device to establish the scattering operator identity.

The identities S_D*S_D=S_DS_D*=I extend to distributions: after cancelling I, every term is a smooth-kernel operator; equality as L2 operators means equality of continuous kernels everywhere. Therefore no L2 norm is assigned to delta_d.

### Proof of the same-pair statements

The same original column implies S_2delta_d=S_1delta_d. Apply S_2* and use unitarity, then subtract S_1*S_1delta_d=delta_d. This yields

(S_2*-S_1*)S_1delta_d=0,

equivalently A*S_1delta_d=0. Since S_1delta_d=delta_d+i cF_1delta_d, the formula for A*delta_d follows. Also Kdelta_d=S_1*A delta_d=0 and K*delta_d=A*S_1delta_d=0. Thus Cdelta_d=0 and both cross terms in its projected quadratic form vanish.

If Cv=lambda v with real lambda nonzero, then

0=<Cdelta_d,v>=<delta_d,Cv>=lambda conjugate(v(d)),

so v(d)=0. QED.

### Common-probe comparison and its exact limitation

For any common self-adjoint probe P set

N_1=-Re(S_1*F_1)-P,  N_2=-Re(S_1*F_2)-P.

Then N_1delta_d=N_2delta_d. Also Re(S_1*F_1)=Re F_1 because S_1*F_1=F_1-i cF_1*F_1. Thus N_1 is the ordinary first-obstacle comparison operator, but N_2 is adjusted. Source Theorem 5.3 does not establish the required finite-codimensional order for N_2. It cannot simply be transferred through S_1*.

Even an equality N_1delta_d=N_2delta_d does not say either side is zero or that either negative spectral projection of delta_d is zero. For a normalized negative eigenfunction v of N_j with eigenvalue lambda,

<delta_d,v>=lambda^(-1)<N_jdelta_d,v>.

An additional orthogonality of the shared value to each negative spectral space is needed. The exact diagonal physical pair D_1=D_2=B_(3/k) already has same columns but nonzero canonical exceptional projection as shown below. This refutes an implication based only on equality of the column that also purports to cover diagonal pairs. It is not a counterexample to a statement additionally restricted to distinct same-data obstacles.

## Lemma 4: the positive energy term restores the correction

### Statement and exact conditional scope

Suppose an actual pair provides a smooth self-adjoint comparison C with Cdelta_d=0, and suppose a bounded incident-to-physical-data map T extends continuously to delta_d and to unit-mass cap limits. Assume a proposed monotonicity theorem has the exact form

<Cq,q> >= ||Tq||^2 for every q in V-perp,

where V is finite-dimensional and smooth. If Tdelta_d is nonzero, then evaluation at d cannot vanish on V. With h_d=P_Vdelta_d, its exact limiting content is only

<C h_d,h_d> >= ||T(delta_d-h_d)||^2.

### Proof

Insert q_e=(I-P_V)g_e. Lemma 1 and smooth-kernel continuity give the limit. Lemma 3, or the stated assumption Cdelta_d=0, removes both cross terms on the left. If V vanished at d, h_d would be zero and the limit would state 0>=||Tdelta_d||^2, a contradiction. QED.

### Consequence for a possible repair

The nonzero spectral modes of C vanish at d, but the exceptional space needed for C-T*T is not the exceptional space of C. Confusing them discards the energy term. A complete physical theorem producing T, its valid physical domains, and this inequality for arbitrary distinct original obstacles is not available in this packet. The lemma states what such a theorem would and would not yield; it is not itself that missing theorem.

## Lemma 5: local physical approximation is obstructed for canonical exceptions

### Statement

Let D be a fixed actual smooth sound-soft obstacle and B a fixed smooth probing domain. Write H_B^0g=Hg restricted to partial B, in L2(partial B), and

M=-Re F_D-beta (H_B^0)*H_B^0, beta>0.

Let v be a normalized smooth eigenfunction with Mv=lambda v, lambda nonzero. For every smooth density q orthogonal to v there exists a fixed finite constant C_v, depending on the displayed geometry and v, such that

|lambda| |v(d)| <= C_v ||p_d-Hq||_(C1(K)),

where K is a fixed compact neighborhood of partial D union partial B. Hence v(d) nonzero forbids any such sequence whose physical incident fields converge to p_d in C1(K), even if the angular norms diverge.

### Proof

Put r=delta_d-q and e=Hr=p_d-Hq. The eigenvalue relation and orthogonality give

lambda <r,v>=-one-half <F_Dr,v>-one-half <r,F_Dv>
                 -beta <H_B^0r,H_B^0v>.

The first term is bounded by continuity of the physical exterior Dirichlet solution operator applied to the incident trace e on partial D. The third is bounded by the trace of e on partial B. For the second term let w be the actual outgoing scattered field generated by Hv. Green representation gives its far field as a boundary integral of exp(-ik omega·y), its normal derivative, and the fixed Cauchy traces of w on partial D. Pairing this formula with r expresses <r,F_Dv> as a fixed bounded boundary functional of e and its normal derivative. This proves the displayed C1 bound. The identity uses complete physical boundary data; no field is evaluated through the other solid. Finally <r,v>=conjugate(v(d)) because q is orthogonal to v. QED.

The same proof works with the source's H^(1/2) probing norm after using its corresponding trace norm. The C1 statement above avoids choosing a particular fractional inner-product realization.

## Exact physical countertest: the constant channel of a ball

### Geometry and claimed scope

Take the actual admissible sound-soft ball D=B_a(0), a=3/k, and any concentric ball B_b(0) with 0<b<a. This is one unmatched physical geometry, or the diagonal pair D_1=D_2=D if a same-column check is desired. It is not a distinct same-data pair.

Use H_B^0 and M from Lemma 5. Let J:H^(1/2)(partial B)->L2(partial B) be the bounded inclusion, and choose any fixed 0<beta<=||J||^(-2). Then beta||H_B^0q||^2<=||H_Bq||_(H^(1/2))^2. The complete external Theorem 5.3(a) stated above therefore directly implies that M has finitely many negative eigenvalues. Let V_- be their complete spectral span. This norm comparison is the only use of the external theorem in the ball countertest; no two-obstacle theorem is transferred. The calculation below exhibits a negative eigenvector for every beta>0, but its finite-codimensional interpretation needs only the legitimate beta just chosen. All higher partial waves remain untruncated.

### Exact radial calculation

Let v_0=1/sqrt(4 pi). It has norm one in X and

Hv_0(r)=sqrt(4 pi) j_0(kr),  j_0(z)=sin z/z.

The physical scattered solution is exactly

w(r)=-sqrt(4 pi) j_0(3) h_0^(1)(kr)/h_0^(1)(3),

where h_0^(1)(z)=-i exp(iz)/z. It satisfies the exterior Helmholtz equation, the entire Dirichlet sphere boundary, and the outgoing condition. Its far-field eigenvalue in the stated normalization is

F_Dv_0=f_0v_0,  f_0=-(16 pi^2/k) sin(3) exp(-3i).

Indeed the ratio of the Hankel factors is (3/(kr))exp(ikr-3i); substitute it and compare the coefficient of exp(ikr)/(4 pi r).

Therefore Re f_0=-(16 pi^2/k) sin3 cos3>0, since pi/2<3<pi. This sign is independently certified using rational Taylor bounds by exact_sphere_check.py.

The concentric probe has

(H_B^0)*H_B^0 v_0=16 pi^2 b^2 j_0(kb)^2 v_0.

One may compute this directly by two spherical integrations, or use rotation invariance to see it is constant and then compute its norm. Consequently v_0 is a strictly negative eigenvector of M for every beta>0. Thus v_0 belongs to V_-.

### Exact nonrepair bound on the physical obstacle wall

For every q in V_-perp, integral q ds=0. Average Hq over the actual sphere partial D. Fubini and rotational invariance give

(1/(4 pi a^2)) integral_(partial D) Hq(x) ds_x
=j_0(ka) integral_(S2) q(omega) ds_omega=0.

The coefficient-one original p_d has spherical mean j_0(3)=sin3/3, independent of d. Cauchy–Schwarz on partial D therefore yields the exact bound

||Hq-p_d||_(L2(partial D)) >= sqrt(4 pi a^2) sin3/3
                          = 2 sqrt(pi) sin3/k > 0.

This applies to every q in V_-perp, with no angular norm bound. Thus arbitrary large-norm corrections cannot restore the original boundary illumination. It is stronger than observing that the elementary projected cap has the wrong limit, and does not invoke a finite-mode approximation. It does not exclude a distinct hypothetical same-data pair.

## Auxiliary angular check: L2 injectivity does not control delta_d

This section is an abstract angular countertest, never a physical obstacle model.

Set a(omega)=1-(omega·d)^2 and define the smooth real symmetric kernel

A(xi,omega)=a(xi) exp(xi·omega) a(omega).

It is invariant under (xi,omega) -> (-omega,-xi), so it has the usual formal reciprocity symmetry. It is positive and injective on L2(S2), yet A delta_d=0.

To prove positivity and injectivity, expand exp(xi·omega) into multi-index monomials. The quadratic form is

sum_(alpha>=0) (1/alpha!) |integral omega^alpha a(omega) f(omega) ds|^2.

Absolute convergence follows from compactness and L2 integrability. Zero quadratic form kills every polynomial moment of a f. Density of polynomials gives af=0; since a>0 except at two measure-zero points, f=0 almost everywhere. However the kernel column at d is identically zero because a(d)=0.

For the constant projection h=1/(4 pi), A(delta_d-h)=-Ah is nonzero. Its quadratic form is <Ah,h>, whose constant-series term is already (integral a h)^2=(2/3)^2=4/9. Thus even positivity, injectivity, smoothness, and formal reciprocity do not justify the rejected L2-to-Dirac implication. No scattering unitarity or sound-soft realization is asserted for this auxiliary kernel.

## First unsupported original arrow and terminal effect

Exactly one first open arrow is retained for the original route:

**Derive, from an arbitrary actual distinct original same-data pair alone, a physical comparison that controls a nonzero original defect response at delta_d while eliminating or explicitly controlling the finite-dimensional correction required by its energy inequality.**

The raw source theorem does not provide this arrow. The scattering adjustment repairs the adjoint-column error but does not supply the missing physical energy inequality or eliminate its exceptional modes. The actual sphere prevents a universal local-approximation repair. The original uniqueness alternative and the exact admissible-counterpair alternative both remain unresolved.

## Reproducibility and actual checks

Read Lemmas 1–5 and the radial calculation in this file; they contain the complete author proofs. Run the permitted installed interpreter on `exact_sphere_check.py`. It uses only Python's standard library, writes exact_sphere_check.json, and checks rational bounds for sin3, cos3, the positive normalized constant-channel real eigenvalue, and the auxiliary exact 4/9 lower bound. `exact_sphere_check.log` is the actual execution output, exit code zero. Decimal values in the JSON are explicitly display-only; all asserted signs use fractions.

The script does not compute an obstacle pair, solve the original inverse problem numerically, or certify a full scattering series. No independent verification or formalization is claimed. The dependency graph and state delta accompany this result. Checksums bind the produced files.
