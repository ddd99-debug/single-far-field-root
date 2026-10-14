# C136 — fixed-plane source separation, working proof

Verdict: CHECKPOINT. RH_MODE=RETHLAS_ONLY. HISTORY_VISIBILITY=V2_FULL_HISTORY.
This is the sole author's consolidated manuscript. Independent native acceptance covers only the immutable packet001 (A)–(C), corresponding to the confocal argument in Sections 3–7A. Sections 8A–8D are subsequent AUTHOR_RESEARCH. The general target is not proved.

## 1. Frozen statement, hypotheses, and physical bridge

The exact target is Section 3 of `data/c136.md`: for every stated smooth strictly nested pair, with fixed k>0, d in S² and p(x)=exp(ik d·x), exclude an e in the **whole** complex space E=ker(Delta+k²) intersect H¹_0(D_+\closure(D_-)) for which S_+r_e=p throughout D_+. Normals nu_± point from each material into its own fluid. Both q_e and r_e are conormals of this same e. All multiplicities, kernels, both complete walls, hidden fluid and outgoing responses are retained. No analyticity, convexity, simple-spectrum or small-frequency assumption is added.

C135/PROOF.md Sections 1–4 were read in full. Its physical bridge has the correct signs: e=S_+r_e-S_-q_e in the whole shell and the difference is zero off its closure. If S_+r_e=p in D_+, then U_±=p-S_±(q_e or r_e) in the **own** exteriors are the physical Dirichlet solutions, equal on G_+, with U_-=e in the shell. Conversely, equal full far fields give equality on connected G_+ by Rellich and continuation, and restriction of U_- to the shell supplies e and its actual correlated conormals. For a single obstacle, the piecewise function p in the material and -u^s in its exterior has source -(partial_nu U)delta_Gamma and equals the outgoing single layer. This proves the converse interior reproduction. It does not continue a physical homogeneous field through material.

The checked C135 packet001 establishes only the stated first-order Dirac-derivative construction. Its native `correct` is bound to three immutable files and is not inherited by C135's other calculations or this manuscript. No derivative countertest is repeated here.

## 2. Selected implementation and explicit predecessor correction

The coordinator supplied three exact C134/B1 antecedents, bound by `data/c136.refs/SOURCE_BINDINGS_002.json`; all three were read completely. FIRST_DERIVATION_001 already contains (2.1) below, DERIVATION_002 contains the complete 3-by-3 source/radiation matrix and its strict positive definiteness, and PRIOR_DELTA_004 identifies these as B29 REUSE. Accordingly **all first-order annihilator, full-wall source, phase-current, force-sign and radiation-matrix calculations in this section are reused preparation and contribute zero new coverage**. The earlier selection of this route was made before that targeted source delivery. It is not an assertion that the mechanism is false; any continued use must supply a genuinely new elimination or nonzero pairing.

Put A_d=d·grad-ik. The intended new constraint will be sought from the **actual outgoing fields** A_d U_±=A_d u^s_±, keeping their full wall sources. A_d p=0 is specific to the original fixed plane. This is an exact operator on the original fields, not a change of incidence or an additional observation.

For a general complete smooth wall Gamma bounding material D, let nu be material outward, H=div_Gamma(nu), a=d·nu, d_T=d-a nu, and t=partial_nu U. On a zero Dirichlet wall, the exact Cauchy traces are

    V:=A_d U,   V|Gamma=a t,
    partial_nu V=div_Gamma(d_T t)-ik t.                 (2.1)

Indeed grad U=nu t; the boundary Helmholtz equation gives partial_nu²U=-H t, and Hess U(nu,tau)=partial_tau t for tangential tau. Consequently partial_nu(d·grad U)=d_T·grad_Gamma t-aHt. Since div_Gamma d_T=-aH, (2.1) follows. These derivatives are taken in the actual fluid collar; no wall portion or grazing set a=0 is removed.

For the full shell apply the same formula to q_e on Gamma_- and r_e on Gamma_+, with the displayed material normals (the shell integration normal on Gamma_- is their negative). The standard Green pairings are already fully paid in B1. In its FF4 convention, with J_t=Im(conjugate(t) grad_Gamma t),

    integral_Gamma [sym(nu tensor J_t)-k|t|² sym(nu tensor d)]
      = k³/(16pi²) integral_S² (omega-d) tensor (omega-d)|F(omega)|² >0. (2.2)

The matrix equality holds on both complete walls with the same F. Subtracting it gives zero. Its joint two-wall radiation matrix has the diagonal kernel (a,a), so separate positive definiteness supplies no injectivity for the actual matched pair. The exact exterior DtN equation Lambda(at)=div_Gamma(d_Tt)-ikt is likewise an existing necessary condition. None of these reused identities is being prepared for a new review packet.

## 2A. Source distribution retained by the selected operator

For any actual obstacle, let U^0 be U in its own fluid and zero in its material. Then L U^0=t delta_Gamma. Since U has zero trace, A_d U^0 is exactly the zero extension of V=A_d U, without a first-derivative delta. Its full source is

    L(A_d U^0)=A_d(t delta_Gamma).                       (2.3)

In weak form, for a compactly supported smooth test phi,

    <A_d(t delta_Gamma),phi>
      = integral_Gamma t[-d·grad phi-ik phi]
      = integral_Gamma [div_Gamma(d_Tt)-ik t]phi
          - integral_Gamma a t partial_nu phi.          (2.4)

Thus (2.4) retains the monopole and normal dipole, including all curvature in the surface divergence; omitting either does not give the actual outgoing V. For the compact shell extension e^0, the source is the exact difference A_d(q_e delta_Gamma- -r_e delta_Gamma+). This distributional rewriting is also preparation, not a new independent constraint.

## 3. A different, explicitly restricted source elimination: confocal ellipsoids

The exact frozen version of the following subclass theorem was independently reviewed in packet001 and returned correct with no critical errors or gaps. It is a **subclass theorem**, not a silent restriction of T_N. C012 already supplies the operator K and zero-Dirichlet ellipsoid boundary preservation, including unequal and repeated axes. Those tools are REUSE. The increment relative to the delivered sources is their application to the complete two-wall shell, the correlated source/layer intertwining in Section 4, and the explicitly nonzero plane separation in Sections 5–7. No singular incident distribution is constructed. All operators act on the original fields and their exact whole-wall sources.

Fix an orthonormal coordinate system y=x-c and real constants a_1,a_2,a_3. For s with s+a_i>0 for every i, put

    rho_s(y)=sum_i y_i²/(s+a_i)-1,
    D_s={rho_s<0}, Gamma_s={rho_s=0}.

In Sections 3–7 only, assume D_-=D_(s_-), D_+=D_(s_+), where s_-<s_+. These are nonempty bounded strictly nested smooth convex materials, with the complete connected walls and connected own exteriors required by the original task. No restriction is imposed on k>0, d, the complete shell eigenspace E or its multiplicity. Pairwise different a_i give triaxial examples without a continuous rotational symmetry.

Define the real differential operator

    K=sum_(i<j)(y_i partial_j-y_j partial_i)²
        +sum_i a_i partial_i²
      =div(C grad),
    C=|y|² I-y tensor y+diag(a_1,a_2,a_3).

Its expanded first-order term is -2y·grad. Rotations commute with Delta, as do constant partial derivatives; hence [K,L]=0. Put

    lambda_s=|y|²-s, B_s=C-lambda_s I
                        =sI+diag(a_i)-y tensor y.

Direct differentiation, everywhere rather than merely on the wall, gives

    B_s grad rho_s=-2rho_s y,
    (K-lambda_s Delta)rho_s=-6rho_s.                    (3.1)

For every smooth f, the product rule therefore gives the exact identity

    (K-lambda_s L)(rho_s f)
      =rho_s[(K-lambda_s L)f-4y·grad f-6f].             (3.2)

Here lambda_s L means multiplication by lambda_s after applying L; no commutation with lambda_s is assumed.

Every e in E is smooth up to both walls by smooth Dirichlet elliptic regularity. Since grad rho_s does not vanish on Gamma_s, a smooth function vanishing there has the form rho_s f in a collar (the integral form of division in a normal coordinate). Apply (3.2) to e and use Le=0. It follows that Ke=0 on each complete wall. Together with [K,L]=0, this proves

    K(E) subset E.                                     (3.3)

This is a genuine extra geometric input. It is not asserted for a general smooth nested pair.

## 4. Exact whole-wall source operator, including its contact term

Write nu_s=grad rho_s/|grad rho_s|, y_T=y-(y·nu_s)nu_s. On Gamma_s, (3.1) says B_s nu_s=0, so B_s is a symmetric tangential tensor. Its intrinsic tangential divergence is

    div_Gamma B_s=-3y_T.                               (4.1)

To check (4.1), choose an orthonormal geodesic tangent frame tau_1,tau_2 at a point. The tangential projection of sum_a (partial_(tau_a)B_s)tau_a is -sum_a tau_a(y·tau_a)-2y_T=-3y_T. The omitted normal connection terms are killed by B_s nu_s=0.

Equation (3.2) shows that (K-lambda_s L)u restricted to the wall depends only on h=u|Gamma_s: changing u by rho_s f changes that trace by zero. Choose an extension of h constant in the normal coordinate. Its tangential Hessian is the intrinsic Hessian and its normal derivative is zero. Thus the exact trace operator is

    [(K-lambda_s L)u]|Gamma_s = T_s h,
    T_s h = div_Gamma(B_s grad_Gamma h)
                +y_T·grad_Gamma h-k² lambda_s h.        (4.2)

In particular, for Lu=0 on either side, (Ku)|Gamma_s=T_s(u|Gamma_s). All coefficients in this formula are real. The surface is closed. The formal surface adjoint is consequently

    D_s t = div_Gamma(B_s grad_Gamma t)
                -div_Gamma(y_T t)-k² lambda_s t.        (4.3)

The source identity for every smooth complex density t on the **whole** wall is

    K(t delta_Gamma_s)
       = (D_s t)delta_Gamma_s + L(lambda_s t delta_Gamma_s). (4.4)

Indeed K=div(C grad) and L are formally self-adjoint as distribution operators. Testing the difference of the two sides against a compactly supported smooth phi reduces it, by (4.2) and surface integration by parts, to

    integral_Gamma t[(K-lambda_s L)phi]
       =integral_Gamma (D_s t)phi.

This proves (4.4) without discarding the normal derivatives of the surface distribution. The term L(lambda_s t delta_Gamma_s) is essential. A bare claim K(t delta)=D_s t delta would be false in general.

### 4.1 Layer equivariance with the contact term cancelled exactly

Let u=S_s t. The layer is continuous, solves Lu=0 off the wall, and has normal jump partial_nu u_ext-partial_nu u_int=-t. Therefore its **distributional** K derivative is the piecewise classical Ku minus lambda_s t delta_Gamma_s. The corrected distribution

    V=K(S_s t)+lambda_s t delta_Gamma_s

is exactly the piecewise classical Ku. Its two wall traces agree by (4.2), because the traces of u agree. It is a continuous piecewise smooth function, and (4.4) gives

    LV=-(D_s t)delta_Gamma_s.

K preserves outgoing fields: each rotation differentiates only angles in the outgoing expansion about c, and each constant second derivative also preserves the differentiated Sommerfeld expansion. For a layer with smooth compact-wall density these expansions, with any fixed number of derivatives, follow by differentiating its exact kernel outside a containing ball. Thus V is outgoing outside a ball. Its difference from S_s(D_s t) is globally homogeneous and outgoing; the entire outgoing uniqueness argument makes it zero. Consequently, as classical functions off the wall,

    K(S_s t)=S_s(D_s t).                               (4.5)

The distributional contact term and the classical identity (4.5) are different statements and have been kept distinct.

### 4.2 Both correlated sources of the same complete e

Let e^0 be the zero extension of e from the whole shell. The material-normal convention gives

    L e^0=q_e delta_Gamma_- -r_e delta_Gamma_+,
    K e^0=(Ke)^0+lambda_- q_e delta_Gamma_-
                       -lambda_+ r_e delta_Gamma_+.     (4.6)

The second formula is the conormal jump for div(C grad), using C nu_s=lambda_s nu_s on each wall. Commute K with L in (4.6), apply (4.4) separately to the two disjoint walls, and cancel the two displayed contact terms. Because Ke belongs to E by (3.3), its zero extension also has the first form of (4.6). Equality of the remaining disjoint surface sources proves

    q_(Ke)=D_(s_-)q_e,   r_(Ke)=D_(s_+)r_e.             (4.7)

In particular the normal densities have not been chosen independently. With g_e=(S_+r_e)|D_+, (4.5) and (4.7) now give the load-bearing elimination

    K g_e=g_(Ke) throughout D_+.                        (4.8)

The inner-wall counterpart and the whole shell Green representation are preserved as well. No physical field has been continued through material: e^0 and the layers in (4.4)–(4.8) are explicitly mathematical source distributions.

An independent internal check of (4.8) is available without the contact calculation: K g_e-g_(Ke) on D_+ agrees on the full shell with K(S_-q_e)-S_-q_(Ke) on G_- by the two Green representations. These domains cover all of R³. The two functions glue to an entire homogeneous outgoing solution and hence to zero. This check uses (3.3), commutation and preservation of outgoingness, not an arbitrary-input Cauchy stability estimate.

## 5. A finite annihilator produced from the whole E

The Dirichlet eigenspace E is finite dimensional. Put m=dim_C E and let M be the matrix of K|E in any basis of the **whole** E. Set

    P(z)=det(z I_m-M),

with P=1 when m=0. This is a monic polynomial of degree m. Cayley–Hamilton gives P(K)e=0 for every e in E. Repeatedly use (4.8), which is valid for each K^j e in E, to obtain

    P(K)g_e=0 throughout D_+, for every e in E.          (5.1)

No injectivity of e↦g_e, no simple eigenvalue, no omitted eigenspace or trace kernel, and no modal truncation is used. P is determined solely by the original full shell and K, before testing whether p lies in the image.

## 6. Exact nonzero action on the prescribed unit plane

Let p(x)=exp(ik d·x), with |d|=1. If R(y) is a polynomial, then

    p^(-1)K(pR)=K R+2ik(Cd)·grad R
                 +[-k² d·C d-2ik y·d]R.                (6.1)

Since d·C d=|y|²-(d·y)²+sum_i a_i d_i², the only term of degree deg R+2 in (6.1) is multiplication by

    -k²[|y|²-(d·y)²].

Induction shows that p^(-1)K^j p is a polynomial of degree 2j with leading homogeneous part

    (-k²)^j[|y|²-(d·y)²]^j.                            (6.2)

It follows for the monic P of Section 5 that p^(-1)P(K)p has degree 2m and the same leading part with j=m. Choose any real unit vector v perpendicular to d. Since partial_v p=0, taking 2m directional derivatives kills all lower degree terms and evaluates the top homogeneous polynomial on v. Thus the explicit operator

    Q=partial_v^(2m) P(K),    order Q <=4m,
    gamma_m=(2m)!(-k²)^m

satisfies exactly

    Qg_e=0 for all e in E,       Qp=gamma_m p.           (6.3)

Here gamma_m is nonzero, also for m=0 where it equals 1. The nonzero right side is calculated, not inferred from a separation assumption.

## 7. Concrete finite-source witnesses and strict separation in this subclass

Let B be any nonempty ball compactly contained in D_-, and let x0 be **any** point of B. Expanding the finite differential operator Q at x0 gives complex constants c_beta, |beta|<=4m, such that

    (Qf)(x0)=sum_beta c_beta partial^beta f(x0).

By (6.3), these constants satisfy the task's actual finite witness equations

    sum_beta c_beta partial^beta g_e(x0)=0 for every e in E,
    sum_beta c_beta (ikd)^beta=gamma_m !=0.              (7.1)

The corresponding entire-wall source kernel is

    K_c(y)=sum_beta c_beta partial_x^beta Phi_k(x0-y),
    integral_Gamma_+ K_c(y)r_e(y)dS_y=0 for every e in E. (7.2)

Differentiation under this integral is legitimate because x0 is separated from the compact original outer wall. Equation (7.2) is not imposed on free densities: it follows from (4.7)–(5.1) for the correlated normal of the same e. The degree bound 4m is special to the proved confocal symmetry and is not a general finite-jet claim.

There is also an explicit smooth compact test. Choose a nonnegative nonzero chi in C_c^infinity(B), and let Q^dagger be the formal L² adjoint of Q. Put

    phi=Q^dagger(p chi).

This is a smooth function compactly supported in B. Integration by parts and (6.3) give

    integral_B g_e conjugate(phi)=0 for every e in E,
    integral_B p conjugate(phi)=gamma_m integral_B chi !=0. (7.3)

In particular phi is not zero, and Cauchy–Schwarz gives the genuinely positive, geometry-dependent lower bound

    eta_B >= |gamma_m| integral_B chi / ||phi||_(L²(B)) >0. (7.4)

This proves exclusion of S_+r_e=p on all D_+ for the confocal subclass. The strict positivity in (7.4) is paid by the explicit differential action on p, not by positivity of a Gram matrix or by assuming the desired projection is nonzero.

## 7A. Direct check on the actual physical field, with every outgoing mode retained

This supplies a second derivation of the exclusion and also treats an arbitrary common exterior obstacle. It uses the actual field in its own fluid only; it does not use C012's extension through an ellipsoidal solid.

First we make the outgoing preservation used above explicit. For any outgoing smooth Helmholtz field w outside a containing sphere, Green representation on that sphere expresses w as a sum of single and double layers with smooth fixed-sphere densities. Expanding the exact kernel at y=r omega, r large, gives, for every finite N,

    w(c+r omega)=exp(ikr)/r [sum_(j=0)^N r^(-j) f_j(omega)
                                  + O(r^(-N-1))].       (7A.1)

The remainder has the corresponding bounds after any fixed number of radial and angular derivatives. Indeed the kernel uses sqrt(1-2 omega·z/r+|z|²/r²); for z on a fixed compact sphere its Taylor series and every fixed derivative converge uniformly for sufficiently large r. Integration preserves these estimates, including normal differentiation in the double layer. No angular expansion is truncated: the f_j are complete smooth angular functions. Rotations about c act solely on omega, and partial_i=omega_i partial_r+r^(-1)(grad_S)_i. Consequently any finite word in these rotations and constant partial derivatives maps (7A.1) to an expansion of the same kind. In particular K^j w=O(r^(-1)) and (partial_r-ik)K^j w=O(r^(-2)) for every fixed j. This proves outgoing preservation for the full field, not for a selected mode or finite angular cutoff.

Let C_ext be any bounded smooth common obstacle with closure disjoint from closure(D_+), or empty; suppose the actual exterior of D_- union C_ext is connected. Write its physical solution U=p+u^s. If U vanished on the whole Gamma_+, then e=U|Omega belongs to the complete E. Hence P(K)e=0 by Section 5. Commutation gives L(P(K)U)=0 on that actual connected exterior. It vanishes on the open shell and therefore throughout that exterior by Helmholtz unique continuation. In particular,

    P(K)p=-P(K)u^s outside a containing ball.            (7A.2)

The right side is O(r^(-1)) by (7A.1). For any unit v perpendicular to d, along x=c+r v the left side is p(c) times a polynomial in r whose leading term is (-k²)^m r^(2m), by (6.2); for m=0 it is the nonzero constant p(c). Neither can be O(r^(-1)). This is a contradiction. Every wall of C_ext remains in the physical domain definition; no continuation through C_ext is taken.

If D_- union C_ext and D_+ union C_ext have connected exteriors and equal full far fields for p, Rellich gives equality on the latter exterior. Smooth continuation of the first field to Gamma_+ then forces its zero whole trace there, just excluded. Thus these two actual far fields differ. In the aligned prolate range this consequence is C048 REUSE; the present candidate includes arbitrary d and triaxial confocal pairs without a separated-mode hypothesis.

## 8. Coverage, dependencies, and first open arrow for general N

Sections 3–7 supply a complete candidate source-separation theorem for two confocal ellipsoids, including triaxial shells, arbitrary k,d and every shell resonance/multiplicity. Section 7A checks it directly on the actual field and includes arbitrary disjoint common outside obstacles. The seven files in SOURCE_BINDINGS_003.json have been fully read and their bytes/hashes checked. C012 §§3–6 already contain K, solid-eigenspace invariance and global regular extension for all ellipsoids. Its physical §7 requires the entire solid ellipsoid to lie in fluid and therefore does not apply to a wall surrounding D_-. C048 S/P(A) already exclude aligned prolate confocal walls with arbitrary common outside C, using all angular modes. C106 repeats that aligned prolate coverage and computes its source response. None of these exact supplied statements contains the correlated shell-layer witness (4.7)–(7.4) or the arbitrary-direction triaxial conclusion. This is a comparison of supplied exact statements, not a claim about the full archive or worldwide novelty. SOURCE_BINDINGS_004 subsequently locates literal C020: its RESULT and DEPENDENCIES, read only for scope, concern six-control two-wall families, full source moments and specified flat/dipole obstructions, rather than a confocal ellipsoid theorem. Its unread proofs are not dependencies. Stronger unsupplied antecedents and worldwide novelty remain UNKNOWN. A common shift of the a_i and opposite shift of s changes no geometry and only adds a constant multiple of Delta to K; no extra sign assumption on the a_i is needed.

The attempted extension to the general original class must retain the full boundary defect below on both original walls. Sections 8A–8C compute its exact remainder; the single first open arrow is stated in (8A.9). Concretely, for a smooth zero-Dirichlet Helmholtz function u and its material-normal derivative t on a general wall, the displayed K gives

    (Ku)|Gamma = 2(Cnu)_T·grad_Gamma t
         +[tr_T(C II)-(nu·Cnu)H-2y·nu]t.              (8.1)

Here II(v,w)=v·D_w nu and H=tr_T II. Formula (8.1) follows from Hess u(tau,sigma)=t II(tau,sigma), Hess u(nu,tau)=partial_tau t, and u_nunu=-Ht. The confocal wall makes both coefficients zero. On arbitrary original walls they need not vanish, and neither their cancellation on the full E nor a compensating source construction has been proved. Thus (3.3) and (4.7) are not available there. General T_N and CB remain OPEN.

Dependencies used in the subclass proof: smooth Dirichlet elliptic regularity; finite dimensionality of a Dirichlet Laplacian eigenspace on a bounded smooth shell; elementary distributional jump formulas and Green identity; entire homogeneous outgoing uniqueness; Cayley–Hamilton; the product rule, surface integration by parts and finite polynomial algebra. Exact assumptions and use locations are in DEPENDENCIES.md. No external paper theorem, Pharos positive cost, C135 singular countertest, floating-point computation, or Lean theorem is a premise.

Reproduction: compute (3.1) from rho_s; expand the product rule (3.2); derive (4.2) using an extension constant in the normal coordinate; dualize it to (4.4); retain and cancel the contact terms in (4.6); form the characteristic polynomial of the full K|E; check the leading term (6.2); apply the transverse derivative and integrate by parts to obtain (7.1)–(7.4). Exact small symbolic checks are auxiliary and do not replace these all-parameter proofs.

## 8A. General-wall calculation: skew boundary defect and its actual double-layer source

This is a new continuing author calculation, outside immutable packet001. All of Section 8A concerns an arbitrary original smooth complete wall, and does not assume confocal geometry. Keep exactly the same polynomial K=div(C grad), C=A+|y|²I-y tensor y, and b=div C=-2y. At a wall let P_T=I-nu tensor nu, W=D_Gamma nu (the shape operator), H=tr W, and define

    lambda=nu·Cnu, w=P_T Cnu, y_T=P_T y,
    B=P_T C P_T-lambda P_T,
    z=y_T+Ww+Hw.

B is a symmetric tangential tensor. All definitions are smooth everywhere on the complete wall, including zeros of w or of any density. The direct geometric derivatives are

    div_Gamma w=tr_T(C II)-lambda H-2y·nu,
    grad_Gamma lambda=2y_T+2Ww,
    div_Gamma B=-3y_T-3Ww-Hw.                          (8A.1)

For the first formula differentiate P_T Cnu in a geodesic tangent frame. Differentiating the left P_T gives -lambda H; differentiating nu gives tr_T(C II); and sum_a tau_a·(partial_(tau_a)C)nu=-2y·nu. For the second formula differentiate nu·Cnu: the two normal derivatives give 2Ww, and (partial_tau C)(nu,nu)=2y·tau. For the third, the three terms in div_Gamma(P_T C P_T) are respectively -Ww, -y_T, -Hw; then subtract grad_Gamma lambda. These computations use only the displayed polynomial C, not an unknown boundary equation.

For an arbitrary smooth ambient test u, write h=u|Gamma and t=partial_nu u. The exact Hessian identities are

    Hess u(tau,sigma)=Hess_Gamma h(tau,sigma)+t II(tau,sigma),
    Hess u(nu,tau)=partial_tau t-II(tau,grad_Gamma h),
    Delta u=u_nunu+Ht+Delta_Gamma h.

Substitution and (8A.1) give the full trace decomposition

    [(K-lambda L)u]|Gamma=T_Gamma h+F_Gamma t,         (8A.2)
    T_Gamma h=div_Gamma(B grad_Gamma h)
                          +z·grad_Gamma h-k²lambda h,
    F_Gamma t=2w·grad_Gamma t+(div_Gamma w)t.

This verifies (8.1), including its signs, since h=0 and Lu=0 leave only F_Gamma t. In the L² whole-wall pairing F_Gamma^dagger=-F_Gamma. Put

    D_Gamma t=T_Gamma^dagger t
       =div_Gamma(B grad_Gamma t)-div_Gamma(zt)-k²lambda t.

For the normal vector distribution, div(nu f delta_Gamma) means the distribution phi↦-integral_Gamma f partial_nu phi. Dualizing (8A.2) gives the exact general-wall source identity

    K(t delta_Gamma)= (D_Gamma t)delta_Gamma
       +div(nu F_Gamma t delta_Gamma)+L(lambda t delta_Gamma). (8A.3)

The middle term is not zero in general. It comes from the skew adjoint of F, not from replacing a density by its average.

Let scriptD_Gamma h=integral_Gamma partial_(nu_y)Phi(x-y)h(y)dS_y be the complete double layer. With this sign convention L scriptD_Gamma h=div(nu h delta_Gamma), and its exterior-minus-interior trace jump is h. As before, the distributional K derivative of S t is its piecewise classical derivative minus lambda t delta. Formula (8A.3) and entire outgoing uniqueness therefore give, as classical fields off the complete wall,

    K(S_Gamma t)=S_Gamma(D_Gamma t)
                          -scriptD_Gamma(F_Gamma t).   (8A.4)

The trace jump on the right is -F_Gamma t, exactly as obtained by applying (8A.2) to the derivative jump -t of the continuous single layer. This is a sign check independent of the distributional calculation. The two terms in (8A.4) are retained with their actual densities. Outgoing preservation is still Section 7A and does not depend on wall geometry.

For e in the original whole E, Ke need not have zero wall traces. Nevertheless the full zero-extension calculation gives

    (Ke)|Gamma_-=F_-q_e, (Ke)|Gamma_+=F_+r_e,
    partial_nu_- Ke=D_-q_e, partial_nu_+ Ke=D_+r_e.     (8A.5)

To see the conormals without dividing by e or its derivatives, use K e^0=(Ke)^0+lambda_-q_e delta_- -lambda_+r_e delta_+. Commute L,K and use (8A.3). The nonzero trace of Ke contributes div(nu_- F_-q_e delta_-)-div(nu_+ F_+r_e delta_+) to L(Ke)^0. These are precisely the double-layer source terms in (8A.3), leaving the displayed conormal equalities on the two disjoint walls. Thus the same e and both sources are preserved, even when K(E) is not contained in E.

### 8A.1 The exact error in compressing K to E

Let Pi_E be the L²(Omega) orthogonal projection onto the **entire** E and define the finite endomorphism M=Pi_E K|E. Set

    h_e=Ke-Me.

Then Lh_e=0, h_e is orthogonal to E, and its whole-wall Dirichlet traces are F_-q_e and F_+r_e. It is a genuine inhomogeneous boundary field, not zero or a member of E in general. Its existence here comes from this explicit difference; no potentially unbounded arbitrary-data Cauchy map is used. Define the actual entire-interior correction

    H_e=S_+(partial_nu_+ h_e)-scriptD_+(F_+r_e)
                                                    on D_+. (8A.6)

Combining (8A.4) and (8A.5) gives

    K g_e=g_(Me)+H_e.                                 (8A.7)

The shell Green formula for h_e, including its nonzero trace, shows that on D_- the same H_e equals S_-(partial_nu_- h_e)-scriptD_-(F_-q_e). Hence (8A.6) is tied to the actual inner source as well. It cannot be prescribed independently at the outer wall.

Write the monic characteristic polynomial of M as P_M(z)=sum_(ell=0)^m p_ell z^ell, p_m=1. Repeated application of (8A.7), without replacing K by M, yields the exact formula

    P_M(K)g_e=R_e,
    R_e=sum_(ell=1)^m p_ell sum_(j=0)^(ell-1)
                                    K^(ell-1-j)H_(M^j e). (8A.8)

For m=0 the sums are empty. Every M^j e remains in E, but H_(M^j e) remains present. If g_e=p, the computed polynomial action of Section 6 therefore demands

    partial_v^(2m)R_e=(2m)!(-k²)^m p on D_+,           (8A.9)

not the false equation 0=(2m)!(-k²)^m p. Equations (8A.6)–(8A.9) are an exact paid remainder, not a contradiction. No nonzero lower bound for the discrepancy in (8A.9) has been proved.

### 8A.2 What is automatic and what remains missing

The tempting flux sign supplies no new separation: for every smooth density t, without any field hypothesis,

    Re integral_Gamma conjugate(t) F_Gamma t
      =integral_Gamma div_Gamma(w |t|²)=0.             (8A.10)

This is identically zero on the closed wall, including its zero set. Combining the two walls does not make it a positive quantity. Likewise Green pairing of Ke with any f in E gives

    integral_Gamma_+ conjugate(r_f) F_+r_e
       -integral_Gamma_- conjugate(q_f) F_-q_e=0,       (8A.11)

because both LKe and Lf vanish and f has zero traces. It is a necessary compatibility identity already implied by the same source equation, not an additional free constraint on r_e. The corrected general source identity (8A.8) therefore avoids a false proof but has not yet separated the pure plane.

The precise first open arrow is now: prove that the actual correlated remainder R_e in (8A.8), under the fixed relation g_e=p, cannot have the explicit nonzero transverse action in (8A.9), by a source estimate or elimination that does not assume separation. Arbitrary-wall F is neither set to zero nor called impossible. General N and CB remain OPEN.

## 8B. Exact limit of universal geometric cancellation in this K family

Here is a concrete diagnostic theorem, not a general-N no-go statement. Fix the same c and real symmetric constant A (an orthogonal diagonalization reduces to the previous notation). Let Gamma be a connected compact smooth complete boundary of a nonempty bounded material. If the **geometric differential operator** F_Gamma in (8A.2) vanishes on every smooth density, then Gamma is one confocal ellipsoid of this K. Conversely every such ellipsoid has F_Gamma=0. This does not assume or conclude that annihilating just the finite actual trace space forces F_Gamma=0.

The coefficient of grad t in F_Gamma is 2w, so vanishing on every smooth density is equivalent to w=0; then div w=0 also. By (8A.1), when w=0 the function

    s=|y|²-lambda

has zero tangential gradient. Connectedness makes s constant. The identity Cnu=lambda nu becomes

    (A+sI)nu=(y·nu)y on Gamma.                         (8B.1)

Put B0=A+sI, a constant symmetric matrix. Every eigenvalue b of B0 is positive. Indeed choose a unit eigenvector n, and maximize y·n on the compact material closure. At a maximizing boundary point the outward normal is n, so (8B.1) gives b n=h y with h=max y·n. Taking its n component yields b=h². Thus b cannot be negative. If b=0, then h=0; applying the same argument to the minimum (normal -n) gives min y·n=0 as well. This would put the nonempty open material in a plane, impossible. Hence B0 is positive definite.

Now (8B.1) and invertibility show y·nu cannot vanish. Multiplication by B0^-1 and contraction with y give

    y^T B0^-1 y=1 on Gamma.                            (8B.2)

The compact embedded Gamma is locally open in this connected ellipsoid (both are regular two-dimensional surfaces), and is closed there. It is nonempty, hence is the whole ellipsoid. The converse follows from (3.1). Thus if a single K geometrically cancels its full defect on both connected original walls, the two walls necessarily belong to this common confocal family. Choosing another center or A cannot extend **universal-density** cancellation to an arbitrary prescribed pair.

This identifies the limitation of one proposed implementation, not impossibility of the target. In particular K(E) subset E only requires F_-q_e=F_+r_e=0 on the actual finite trace spaces, which is weaker. No assertion that such finite-space cancellation is impossible on another geometry is made.

For a direct sign and non-automaticity test, take a spherical shell centered at c0, radii R_- and R_+=R_-+pi/k. The radial eigenfunction e(r)=sin(k(r-R_-))/r belongs to its complete E. Let K be the rotation-square operator centered at a different c, A=0, and put b=c0-c. On a radius-R wall the normal density t=e'(R) is a nonzero constant, whereas

    w=-(R+b·nu)P_T b,
    F_Gamma t=[2b·nu+(3(b·nu)²-|b|²)/R]t.             (8B.3)

For b nonzero the coefficient is not identically zero: its degree-one spherical harmonic part is 2b·nu. Hence Ke fails the zero Dirichlet condition. This tests only the false implication 'commutation plus two original zero walls automatically preserves E.' It uses no altered physical incidence and is not a counterexample to N. Centering K correctly would recover the already covered spherical case.

After (8B), the remaining object is the paid remainder (8A.8) and its required nonzero pairing (8A.9), rather than a universally defect-free member of this K family fitted to arbitrary walls. Section 8C computes a conditional estimate, but no estimate ruling out (8A.9) for all original pairs has been obtained.

## 8C. A paid source estimate for the remainder, and the missing strict inequality

This conditional certificate is AUTHOR_ONLY and is not an additional native-accepted theorem. It tests a concrete next step for general N. Fix the original geometry, k,d, one choice of A,c in K, one x0 in D_-, and a real unit v perpendicular to d. Let m, M and P_M be exactly as in (8A.8). All norms below refer to the fixed smooth geometry; no uniform Cauchy propagation is assumed.

Write mathcalB=H^(1/2)(Gamma_-) direct-sum H^(1/2)(Gamma_+), with material-normal signs incorporated when necessary. For compatible whole-wall values b, let h_b be the solution Lh_b=0 in Omega, trace b, h_b orthogonal to the entire E. This solution is unique: the difference belongs to E and is orthogonal to E. In our application it exists because h_(b_e)=h_e=Ke-Me, with

    b_e=(F_-q_e,F_+r_e).                               (8C.1)

There is a finite Dirichlet-response bound

    ||h_b||_H1 <= C_H ||b||_mathcalB,
    ||partial_n h_b||_H^(-1/2)(boundary Omega)
                                      <= C_N ||b||_mathcalB. (8C.2)

Here is a construction paying the resonance. Let J be a bounded right inverse for the whole Dirichlet trace, with norm C_J into H1(Omega). Let lambda_n be every Dirichlet eigenvalue of -Delta, including multiplicities, and put

    C_A=sup_(lambda_n != k²) (1+lambda_n)/|lambda_n-k²| < infinity.

The inverse of -Delta-k² on the orthogonal complement of the full E has norm at most C_A from H^-1 to H1_0, by its complete spectral expansion. Finiteness uses discreteness and lambda_n tending to infinity, not an assumed uniform spectral gap. Compatibility is precisely that the forcing of Jb annihilates E; Green's identity expresses it as integral_(boundary Omega) b partial_n conjugate(e)=0 for every e in E. Subtract the orthogonal-complement inverse applied to the form of Jb and then subtract Pi_E Jb. This constructs h_b with, for example,

    C_H=C_J[1+sqrt(1+k²)+(1+k²)C_A].

The weak normal trace is defined by the full Green form against J of a boundary test; therefore C_N=(1+k²)C_J C_H is valid. These are estimates for compatible Dirichlet data, not arbitrary two-sided Cauchy inputs. The kernel E has not been inverted or discarded.

Fix finite smooth atlases and their Sobolev norms. Put delta_K=max_(Gamma_-,Gamma_+) ||w||_C2. The first-order formula F=2w·grad+div w gives

    ||b_e||_mathcalB <= C_F delta_K C_reg ||e||_L2(Omega). (8C.3)

C_F is the fixed-chart multiplication/differentiation constant H^(3/2)->H^(1/2); this follows from the fractional difference-quotient norm and the C1 coefficient bound, applied to w and div w. C_reg bounds the two normal traces in H^(3/2) by ||e||_L2, by the fixed-domain H3 Dirichlet estimate with Le=0. These constants depend only on the fixed domain and k, not on e or a hypothetical matching assertion.

Define the explicit complete outer-wall kernels, for n=0,...,m-1,

    A_n(y)= [partial_v^(2m) K_x^n Phi_k(x-y)]_(x=x0),
    B_n(y)= [partial_v^(2m) K_x^n partial_(nu_y)Phi_k(x-y)]_(x=x0),
    kappa_n=C_N ||A_n||_H^(1/2)(Gamma_+)
                              +||B_n||_H^(-1/2)(Gamma_+).

They are smooth since x0 is strictly inside D_-. Formula (8A.6), including BOTH of its terms, and (8C.2) imply

    |partial_v^(2m) K^n H_f(x0)|<=kappa_n ||b_f||_mathcalB. (8C.4)

Thus (8A.8) and (8C.3) give the fully specified estimate

    |partial_v^(2m)R_e(x0)|
         <= delta_K C_source ||e||_L2(Omega),           (8C.5)
    C_source=C_F C_reg sum_(ell=1)^m |p_ell|
                         sum_(j=0)^(ell-1) kappa_(ell-1-j)||M||^j.

The sum is zero when m=0. Every M^j acts on the whole E. The actual exterior response supplies a source-specific bound independent of the sought conclusion: let

    A_p=||U_-[p]||_L2(Omega),

where U_-[p] is the existing actual coefficient-one plane solution for the original D_-, with its full outgoing field. If g_e=p, the physical bridge gives e=U_-[p] on Omega. Equations (8A.9) and (8C.5) then require

    |(2m)!(-k²)^m| <= delta_K C_source A_p.             (8C.6)

Consequently the explicit strict inequality

    delta_K C_source A_p < (2m)! k^(2m)                (8C.7)

is a sufficient noncircular source certificate for this fixed original pair. A rigorously proved upper bound for A_p may replace its exact value. This is an actual fixed-plane response; no arbitrary incoming field, optical-matrix positivity, numerical scattering, or finite-mode approximation enters the argument.

What this does and does not achieve is exact. For the confocal packet001 choice delta_K=0, (8C.7) holds and recovers the already accepted exclusion. If E=0, the empty sum also gives the ordinary nonresonant exclusion. For a general original geometry, (8C.2) proves finiteness of C_A, but gives no upper bound strong enough for (8C.7). Nor do the original hypotheses make delta_K small or bound the actual forced norm A_p by the required threshold. Near a changing shell multiplicity the complement inverse must be rechecked; no uniform passage through a splitting cluster is asserted. I have not established (8C.7) for any newly certified nonconfocal family and do not count this conditional criterion as such a family or as completion of N.

The strict inequality (8C.7) remains an unpaid sufficient test, not a consequence of the original hypotheses. The old flux identities (8A.10)–(8A.11) supply no bound for it. The single first open arrow remains the exclusion of (8A.9) for arbitrary original pairs.

## 8D. Exact countercheck on a proposed radiation replacement for the source bound

One tempting next step would replace the full amplitude in (8C.5) by the norm of the common radiation of e. That replacement is false on the complete E and must not silently discard a kernel. For an exact example take concentric spheres of radii pi/k and 2pi/k, and

    e(x)=j0(k|x|)=sin(k|x|)/(k|x|) on the shell.

This is a nonzero element of the full shell eigenspace. Its actual two conormals are q=-1/R_- and r=1/R_+. The complete layer S_+r equals j0(k|x|) in D_+ and zero outside D_+, by the full solid-ball Green representation. Likewise S_-q equals j0(k|x|) in D_- and zero outside D_-. Thus the two layers have exactly the same zero far field although ||e||_L2(Omega)>0. No estimate of the form ||e||<=C||common far field(e)|| holds on this complete E, even for this smooth nested geometry.

This is an exact source-kernel diagnostic, not an altered-incident construction and not a counterexample to N: g_e=j0(k|x|) is not the prescribed plane. It also does not refute an estimate restricted to an actual hypothetical matching-p state. It says only that a full-E radiation-norm bound cannot supply (8C.7), and that the nonradiating component must remain in any attempted physical estimate.

## 9. Original general target — not proved

### statement

固定任意 k>0、d∈S²，p(x)=exp(ik d·x)，系数一。D_-、D_+ 为非空有界开集，材料路径连通，完整边界 Γ_-、Γ_+ 连通、紧致、嵌入、单侧 C∞，自身外域 G_± 连通；严格嵌套 closure(D_-) compactly contained in D_+。允许柄、非凸、共振及全部重数，不假定球形、解析壁、低频、简单谱、无零点或小间距。

Ω=D_+\closure(D_-)，L=Δ+k²，完整复壳空间

    E={e∈H¹_0(Ω;C):Le=0}.

q_e=∂_{ν_-}e，r_e=∂_{ν_+}e，ν_± 从各自材料指向自身流体；壳外法向内壁为 -ν_-。两份数据始终来自同一个 e，不可独立选择。Φ_k(x-y)=exp(ik|x-y|)/(4π|x-y|)，LΦ_k=-δ；S_± 为完整原壁单层。

唯一主目标 T_N：

    对全部上述原几何，不存在 e∈E 使
    S_+r_e=p 在整个 D_+ 成立。                           (N)

### proof status

OPEN. The independently reviewed immutable packet proves only its stated confocal subclass. The subsequent AUTHOR_RESEARCH retains the exact general-wall sources but does not exclude (8A.9). No general uniqueness or CB completion is asserted. At the safe-checkpoint decision no further concrete source input beyond the conditional estimate (8C) was available; this is a research boundary, not a mathematical impossibility claim.
