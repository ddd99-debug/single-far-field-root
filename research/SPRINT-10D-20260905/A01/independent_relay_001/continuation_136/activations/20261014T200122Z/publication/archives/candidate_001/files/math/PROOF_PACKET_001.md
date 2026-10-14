# Proof of C136 packet001

AUTHOR CANDIDATE; no independent verdict is assumed.

## F. Analytic foundation and exact physical conventions

All coordinates are orthonormal, so an arbitrary translated/rotated configuration reduces to the notation y=x-c; p remains exp(ik d·x), with its actual constant phase exp(ik d·c). No incident amplitude is changed. The two ellipsoidal solids are smooth, strictly nested, with connected exteriors. The shell is a bounded smooth domain with both complete boundary components.

Smooth Dirichlet regularity gives e in C-infinity(closure Omega) for every weak e in E: the local elliptic boundary estimate gains two Sobolev derivatives from a right side in H^j and an H1 bound; iteration on finitely many flattened boundary charts and interior charts yields all orders. This estimate does not invert L and requires no exclusion of Dirichlet eigenvalues. Weak testing gives ||grad e||²=k²||e||². If E had an infinite L2-orthonormal sequence, this identity would bound it in H1_0; zero extension into a containing cube and the Fourier high-frequency tail bound give compactness in L2, a contradiction. Hence m is finite, with every resonance and multiplicity retained.

For the chosen Phi, L S_s t=-t delta_Gamma_s. A smooth density has a continuous layer trace and exterior-minus-interior material-normal derivative -t. These follow from Green's identity and the local Laplace singularity 1/(4pi|x-y|); the remaining Helmholtz kernel has lower singular order. The jump for a continuous piecewise smooth u is (partial_nu u_ext-partial_nu u_int)delta_Gamma in Lu. For div(C grad) it is the C-conormal jump. These distributional rules can also be read directly by integrating twice on each side. No inverse single layer or nonresonance premise is used.

The zero extension e^0 satisfies L e^0=q_e delta_Gamma_- -r_e delta_Gamma_+. Its compact support and the fundamental solution give the complete shell Green identity

    e=S_+r_e-S_-q_e in Omega,
    0=S_+r_e-S_-q_e off closure Omega.

The signs use the shell outward normal -nu_- on the inner wall. Equivalently, subtract the right side from e^0 distributionally; the difference is an entire homogeneous outgoing solution and thus zero.

Here are the continuation/uniqueness facts in the exact scopes needed. A homogeneous Helmholtz solution is real analytic, since exp(kt)u(x) is harmonic in four variables; harmonic interior derivative estimates imply analyticity. Vanishing on a nonempty open set propagates through a connected domain. A globally regular homogeneous outgoing solution has zero imaginary Green flux on every sphere. Its outgoing expansion yields flux k times the squared L2 norm of its far field. Zero far field implies zero exterior field: the complete spherical harmonic expansion has radial outgoing Hankel coefficients, each with nonzero leading exp(ikr)/r coefficient. Thus all coefficients vanish, and continuation finishes. This also proves the usual exterior Rellich implication without imposing an artificial finite angular cutoff. For a globally homogeneous distribution obtained below, local elliptic regularity first makes it smooth, so the same argument applies.

The actual sound-soft fields in (C) are the ordinary outgoing solutions on their own smooth connected exteriors. Their standard existence can be obtained by a containing-sphere full outgoing DtN and a Fredholm variational problem. Uniqueness follows by the imaginary Green flux and the preceding Rellich argument, with zero whole-wall boundary terms. This is at fixed geometry and fixed k, not a uniform estimate. Equal complete far fields give equality in their connected common exterior. The proof below only continues actual fields where they already solve L=0.

Finite words in rotations and constant derivatives preserve the entire outgoing expansion, proved explicitly in Section 7A below. Cayley–Hamilton is used for the actual finite matrix on the whole E. No separated eigenfunction completeness, spectral simplicity, exterior extension through material, Pharos result, or singular-incidence countertest is a premise.

## 3. A different, explicitly restricted source elimination: confocal ellipsoids

The following is an author candidate pending independent verification. It is a **subclass theorem**, not a silent restriction of T_N. C012 already supplies the operator K and zero-Dirichlet ellipsoid boundary preservation, including unequal and repeated axes. Those tools are REUSE. The candidate increment is their application to the complete two-wall shell, the correlated source/layer intertwining in Section 4, and the explicitly nonzero plane separation in Sections 5–7. No singular incident distribution is constructed. All operators act on the original fields and their exact whole-wall sources.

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


# Main scoped theorem

## statement

# C136 packet001: complete confocal-shell source separation

AUTHOR CANDIDATE FOR INDEPENDENT REVIEW. No verification result is a premise.

Fix k>0, a real unit direction d, and exactly p(x)=exp(ik d·x) with coefficient one. Choose any center c, orthonormal frame, real a_1,a_2,a_3, and s_-<s_+ with s_-+a_i>0 for i=1,2,3. In these coordinates write y=x-c and retain d's components in the same frame. Set

    rho_s(y)=sum_i y_i²/(s+a_i)-1,
    D_s={rho_s<0}, Gamma_s=boundary D_s,
    Omega=D_(s_+) minus closure(D_(s_-)), L=Delta+k²,
    E={e in H1_0(Omega;C):Le=0 weakly}.

E is the entire complex Dirichlet eigenspace, including every multiplicity. Normals nu_s point outward from the material D_s. For the same e put q_e=partial_nu_- e and r_e=partial_nu_+ e. Define the full single layers by Phi_k(x)=exp(ik|x|)/(4pi|x|), LPhi_k=-delta, and let g_e=(S_+r_e)|D_+.

Let K=sum_(i<j)(y_i partial_j-y_j partial_i)²+sum_i a_i partial_i². Then K preserves all of E. Let m=dim_C E, P(z)=det(zI-K|E), with P=1 if m=0. For ANY real unit v perpendicular to d set

    Q=partial_v^(2m) P(K), gamma_m=(2m)!(-k²)^m.

The following assertions hold.

(A) For every e in the whole E, the actual correlated sources obey

    q_(Ke)=D_- q_e, r_(Ke)=D_+ r_e, K g_e=g_(Ke) on all D_+.

Here on Gamma_s, lambda_s=|y|²-s, B_s=sI+diag(a_i)-y tensor y, y_T=y-(y·nu_s)nu_s, and the explicit whole-wall operator is

    D_s t=div_Gamma(B_s grad_Gamma t)
            -div_Gamma(y_T t)-k² lambda_s t.

It satisfies the distributional identity

    K(t delta_Gamma_s)=(D_s t)delta_Gamma_s
                         +L(lambda_s t delta_Gamma_s)

for every smooth complex whole-wall density t. The displayed contact term is part of the assertion.

(B) On all D_+, Qg_e=0 for every e in E, whereas Qp=gamma_m p and gamma_m is nonzero. Thus no e in E has S_+r_e=p on D_+. More explicitly, for every ball B compactly contained in D_- and every x0 in B, the order-at-most-4m operator Q gives a finite row c_beta such that

    sum_beta c_beta partial^beta g_e(x0)=0 for all e,
    sum_beta c_beta (ikd)^beta=gamma_m !=0.

If chi is any nonzero nonnegative smooth function compactly supported in B, then phi=Q^dagger(p chi) is compactly supported in B and

    integral_B g_e conjugate(phi)=0,
    integral_B p conjugate(phi)=gamma_m integral_B chi !=0.

In particular the exact distance eta_B=inf_(e in E)||g_e-p||_L2(B) is at least |gamma_m| integral_B chi/||phi||_L2(B)>0. No uniform bound over geometries is asserted.

(C) Let C_ext be empty or any bounded smooth common obstacle whose closure is disjoint from closure(D_+). Assume the own exteriors of D_- union C_ext and D_+ union C_ext are connected. Their actual sound-soft solutions for this same p have different complete complex far fields. More strongly the actual total field for D_- union C_ext cannot vanish on the whole Gamma_+.

This is a confocal subclass theorem, including three unequal axes and arbitrary d, not general N or CB. K and ellipsoid boundary preservation are C012 reuse; aligned prolate coverage is C048/C106 reuse. The source intertwining, explicit nonzero witness and arbitrary-direction triaxial conclusion are the candidate increment relative to those exact supplied statements. No worldwide or full-archive novelty claim is made.

## proof

Part (A) is Sections 3–4; part (B) is Sections 5–7; part (C) is Section 7A. Foundation F supplies the precise smoothness, finite dimension, jumps and outgoing uniqueness scopes. There is no missing assertion within these stated confocal hypotheses. The first unproved extension to general N is the boundary defect (8.1) in the working PROOF.md; it is not set to zero here.
