# Source-dependent loss of the unquotiented real inverse

Status: lead research draft, not independently reviewed or submitted. The endpoint translation kernel is already in C099 authors/B/PROOF.md, Section 4. The proposed C100 increment is the quantitative forcing identity for the specified auxiliary homotopy, its binding to the complete analytic inverse, and a test of the centering repair. No uniqueness or nonexistence of an original-plane pair follows.

## 1. Actual complete fields

Normalize k=1,d=e3. Let A,B be bounded smooth materials with connected exteriors and closure(A) contained in B with positive separation. Both whole walls are retained. For an entire Helmholtz incidence g let U=g+w be the actual solution in G_A, with w outgoing, U=0 on all of boundary A, and suppose additionally U=0 on all of boundary B. P_A is the full outgoing Dirichlet solver, E=Tr_B P_A, and M f=f|B-E(f|A). Thus M g=0 at this exact state. All trace restrictions are in the true fluid; nothing is evaluated inside A.

For any real a, put A_a=A+a e3, B_a=B+a e3 and U_a(x)=exp(ia)U(x-a e3). Its incidence is g_a(x)=exp(ia)g(x-a e3); its scattered part exp(ia)w(x-a e3) remains outgoing. Translation preserves every topological and separation condition. It is not asserted to preserve g, except when g=p=exp(ix3).

Let h_A=e3 dot nu_A and h_B=e3 dot nu_B, where both normals point out of their own material. The Eulerian derivative is V=iU-partial_3 U. Its incident derivative is delta g=(i-partial_3)g and its outgoing remainder is i w-partial_3 w. On either zero wall the tangential derivative of U vanishes, so V=-q h, with q the actual normal derivative of this same U. Exterior uniqueness gives V=delta g+P_A[-delta g|A-q_A h_A]. Taking the outer trace yields the complete identity

    -E(q_A h_A)+q_B h_B = M[(partial_3-i)g].            (T1)

This includes every angular mode and the actual inner normal source. It makes no division by q_A or q_B, and survives their zeros.

For the prescribed augmented source

    g=(1-t)q0(lambda)+t p+c1 Q1(lambda)+c2 Q2(lambda),

(partial_3-i)p=0, whence

    L_shape(h_A,h_B)
      =(1-t)M[(partial_3-i)q0]
         +sum_j c_j M[(partial_3-i)Q_j].                (T2)

In particular at c=0 the translation forcing is exactly proportional to 1-t. This is an identity at actual exact states, not an assumption that such states exist up to t=1.

## 2. Exact binding to the old projection

Use the old phase normalization c_a=exp(-i chi)q_A and c_b=exp(-i chi)q_B, zeta=u+i v, v=1/10. On a geometry where the old real projection is defined, let

    R f=(zeta f#-bar(zeta) f)/(zeta-bar(zeta)),
    S f=(f-f#)/(zeta-bar(zeta)),
    b_R=R c_b, b_S=S c_b,
    J_b f=S f-(b_S/b_R)R f.

Require b_R to have no zeros on the declared complex angular domain, with bounded reciprocal; this is a hypothesis, not a consequence outside the old neighborhood. For real analytic h_B, J_b(c_b h_B)=0 identically, including separate complex zeros of c_b.

With the unchanged old constants v,alpha,gamma and controls, the full augmented real operator is

    L_*(h,d)=P_ge1[(v alpha/gamma)J_b E(c_a h)
                         -sum_j d_j (v alpha/gamma)J_b M(exp(-i chi)Q_j)].

Applying J_b to (T2), with d=0, gives

    L_*(h_A,0)=-(v alpha/gamma) P_ge1 J_b exp(-i chi)
       { (1-t)M[(partial_3-i)q0]
                         +sum_j c_j M[(partial_3-i)Q_j] }.             (T3)

The sign follows from the minus in front of E in T1. The constant projection is the actual old projection, not a replacement of the full wall equation. Only T1 supplies the full equality.

For the meridian map of the old section, axial translation is Phi_a(w)=Phi(w)+a, Q_a=Q. The difference quotient M_geom and J_geom in the gauge are unchanged, and Z_geom increases by a. The increment Xi=1 is real-symmetric holomorphic on the entire annulus. There is no centering constraint in the old stated geometry space. Hence actual axial translation is an allowed shape velocity; it is not a tangential reparametrization.

## 3. Quantitative conditional estimate, without a free uniform bound

For a fixed positive analytic width sigma use X=A_sigma^(1/4) for the inner normal velocity and Y=P_ge1 A_T^(1/4) for the output, with T=sigma+log(1/Q), exactly as in the source. If the old row normalization is used instead, apply its actual bounded identification to all expressions and constants below; never compare different exponential weights as though they were equal.

Suppose h_A is in X and L_* is invertible at the state. Define, using its actual trace operators,

    K0=||(v alpha/gamma)P_ge1 J_b exp(-i chi)M[(partial_3-i)q0]||_Y,
    Kj=||(v alpha/gamma)P_ge1 J_b exp(-i chi)M[(partial_3-i)Q_j]||_Y.

Then T3 and the actual inverse norm give

    ||h_A||_X <= ||L_*^{-1}|| { |1-t| K0+sum_j |c_j| Kj }.           (T4)

For a compact smooth closed inner wall, a highest point of x3 has outer normal +e3. Thus ||h_A||_C0>=1. On the pulled-back sphere, the coefficient Cauchy-Schwarz estimate

    ||h||_C0 <= C_sigma ||h||_A_sigma^(1/4),
    C_sigma^2=sum_l exp(-2 sigma l)(l+1)^(-1/2)(2l+1)/(4 pi)

is finite for sigma>0. Therefore

    ||L_*^{-1}|| { |1-t| K0+sum_j |c_j| Kj } >= 1/C_sigma.          (T5)

At c=0, if the source-specific K0 is uniformly bounded above by K and sigma is bounded below, the inverse norm is at least 1/(C K |1-t|). If K0=0, L_* already has a nonzero kernel. At t=1,c=0 the inverse cannot exist at all, without any uniformity assumption.

The quantities K0,Kj are finite where the actual analytic operators, source evaluations and projection multipliers have the stated bounds. Uniform boundedness follows inside the old fixed neighborhood from the complete N/R/J/K estimates. No such bound is asserted on a merely smooth or noncompact family. Loss of K bounds, analytic width, embedding, separation, b_R, or inverse bounds is a possible exit; the formula does not decide which occurs along an unconstructed global branch.

## 4. Centering is not yet a repair

One can impose an axial centering condition to remove the translation velocity from the domain. This changes the original operator problem. If, in addition, a continuous Fredholm extension of the old augmented operator of index zero exists up to a plane endpoint in fixed identified spaces, its nonzero kernel forces a nonzero cokernel of at least the same dimension. Restricting the domain by one centering constraint can remove one kernel vector but cannot enlarge the range. Thus centering alone does not make that same two-control operator onto.

This is only an index consequence under the stated Fredholm-extension hypothesis, which has not been proved for distant geometries. It is not a proof of a third universal physical compatibility condition, nor an obstruction after changing the controls/codomain and proving a different inverse.

## 5. Scope and first open arrow

The complete original-plane derivative has translation symmetry (old C099). The present exact homotopy identity forces quantitative degeneration of an unquotiented old-style inverse as the original-plane endpoint is approached under controlled geometry and source norms. It rules out a free uniform reuse of that inverse through the endpoint. It does NOT rule out a singular continuous exact section, a correctly recentered and re-augmented scheme, another incidence path, or a CB/SC pair. The task's conditional degree interface does not require invertibility at t=1, so T5 does not refute that interface.

First open arrow: construct and estimate a quotient/re-augmented full analytic correction which passes this forced degeneracy with all extra controls zero at the original-plane endpoint, or prove a stronger actual compatibility obstruction.

No finite-mode or floating computation is used. No fresh submission is warranted by the old endpoint kernel alone.
