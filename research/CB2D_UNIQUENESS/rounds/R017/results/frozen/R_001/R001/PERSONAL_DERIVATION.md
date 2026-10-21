# R017 R001 — full-wall interface and the atomic time-reversal probe

RH_MODE=RETHLAS_ONLY. TERMINAL_DUAL_TRACK. Fresh nonleading R context. Original activation CB2D-R017-20261021T073820Z-74452e8e; T0 07:38:20 UTC, hard end 13:38:20 UTC on 2026-10-21. Earlier stage return 09:00 UTC. Requested gpt-6-astra/ultra; backend weights UNKNOWN. Verdict: CHECKPOINT.

Every new derivation below is AUTHOR_RESEARCH. Rebuilding a standard interface is not a new physical exclusion; reviewer-authored countertests are not independently accepted by their author. The original k>0, d in S1 and coefficient-one p=exp(ik d.x) remain fixed. No new physical incidence is solved. The nonphysical examples are explicitly separated from original counterpairs.

## 1. Exact scope, spaces and signed normal convention

Let D and Omega be original legal smooth Jordan materials with cl(D) strictly contained in Omega. Write

    A=Omega\cl(D), Gamma=partial D, Sigma=partial Omega,
    L=Delta+k^2.

The two material normals nu_D,nu_Omega point into their own fluids. The annular outward normal n_A is -nu_D on Gamma and +nu_Omega on Sigma. All sources q_D and q_Omega below are the actual sources of the SAME p. The common-fluid exterior is G_Omega in this nested setting; no statement here identifies fields in hidden fluid for a general nonnested pair.

The real complete kernel is

    K_A={v in H0^1(A;R):
          integral_A (grad v.grad eta-k^2 v eta)=0 for all eta in H0^1(A;R)}.

It is finite dimensional. Smooth boundary regularity makes every member smooth on cl(A). Its outer normal map B_Sigma:K_A -> H^(-1/2)(Sigma;R) is defined by the weak Green identity, not by an assumed pointwise derivative. For w in H^1(A), Lw=f in L2(A),

    <partial_nA w, trace eta>
      =integral_A (grad w.grad conjugate(eta)-k^2 w conjugate(eta)
                    +f conjugate(eta)).                       (1.1)

The left pairing is linear in w and antilinear in the test trace. Independence of the extension eta follows from the weak PDE. Traces belong to H^(1/2); normal data belong to H^(-1/2). On these smooth actual objects they additionally have smooth representatives. Thus equality in H^(-1/2) below implies pointwise equality after regularity. Pointwise zero language is not applied to arbitrary H^(-1/2) elements.

If B_Sigma v vanishes on an open outer-wall arc, zero trace and zero conormal let one extend v by zero across that arc without a distributional source. Interior regularity and Helmholtz unique continuation give v=0 in A. In particular B_Sigma is injective. This is open-arc Cauchy uniqueness, not a prohibition of a point where several normal traces vanish.

Dependencies: smooth trace/Dirichlet regularity; weak Green identity; constant-coefficient interior unique continuation; exterior radiating uniqueness and Rellich under the input normalization. The sign and source foundations are read in R001_FULL_SOURCE, R016_C001 section 2 and R015_MAIN004 sections 2–5. Their historical labels are not premises. Exterior uniqueness may be reconstructed by the imaginary large-circle Green flux, the positive outgoing Hankel flux and Rellich. The total field p+s is never itself declared outgoing.

## 2. Endpoint equivalence, both interfaces and both real phases

### Statement

Assume dim_R K_A=2 and fix any REAL full basis phi_1,phi_2. Put

    Psi=(B_Sigma phi_1,B_Sigma phi_2)^T,
    qvec=(Re q_Omega,Im q_Omega)^T.

Then equality of the complete original complex far fields is equivalent to

    qvec=C Psi in H^(-1/2)(Sigma;R^2)
    for one constant C in GL(2,R).                            (2.1)

### Necessity and why C is invertible

Equal far fields imply U_D=U_Omega in G_Omega by Rellich and continuation. U_D is smooth across Sigma because Sigma lies in its actual fluid. Therefore w=U_D|A has zero trace on Gamma and Sigma, solves Lw=0, and has outer conormal q_Omega. Its two real phases lie in the COMPLETE K_A, giving a real 2 by 2 representation C.

If C were singular, there would be real alpha,beta not both zero such that

    alpha Re U_D+beta Im U_D=0 in A.

This is a real Helmholtz field, so unique continuation gives zero throughout the connected G_D. On x=t d for all sufficiently large t it equals

    alpha cos(kt)+beta sin(kt)+O(t^(-1/2)).                  (2.2)

The mean square of the first two terms over [T,2T] tends to (alpha^2+beta^2)/2, while an identically canceled O(t^(-1/2)) term has mean square tending to zero. Contradiction. This uses the original unit plane, not an abstract choice of a complex eigenfunction. It uses decay of real combinations of s; it does NOT say conjugate(s) is outgoing.

### Sufficiency at the outer wall

Given C, form

    w=sum_j (C_1j+i C_2j) phi_j.

Glue w on A to the actual U_Omega on G_Omega. Both outer traces are zero, so the glued V belongs to H^1_loc(G_D). In distributions in G_D,

    LV=(q_Omega-partial_nuOmega w) delta_Sigma=0.           (2.3)

For example, integrating (1.1) on the two sides gives the sum of the annular outer conormal j and the exterior-domain inward conormal -q_Omega; the distributional L has the negative of that boundary sum, hence q_Omega-j. This independently fixes the sign.

### Sufficiency at the inner wall and the original infinity condition

The glued V has zero trace on Gamma because every phi_j belongs to H0^1(A). Near infinity it is exactly p+s_Omega. Thus V is a solution of the ORIGINAL Dirichlet scattering problem for D with the SAME coefficient-one incident wave and outgoing scattered part. Exterior uniqueness gives V=U_D. Its inner material conormal is consequently q_D; it was not freely prescribed.

If extended by zero into D, the full W has

    LW=q_D delta_Gamma,

and no Sigma term. The inner annular conormal in (1.1) is -q_D, which is consistent with this positive material-source convention. The inner interface is a genuine material boundary, not a fluid/fluid interface on which its source must vanish. This pays both actual walls.

### Zero sets and full-kernel scope

Equation (2.1) uses no division. Since C is an invertible constant matrix, qvec(s)=0 iff Psi(s)=0. Their jets are related by C at every point. If a finite first nonzero jet exists, its order is preserved; if all jets vanish, flatness is preserved. No simple-zero, nonvanishing or finite-zero-set hypothesis is inserted.

If both vector maps are nowhere zero, their ordinary winding numbers obey

    wind(q)=sign(det C) wind(Psi).                          (2.4)

When a common zero occurs, the ordinary winding about zero is not defined on that whole loop. Removing zeros without recording how the loop is completed is not a proof. A projective or regularized index requires its own exact definition and zero contributions.

If m=dim_R K_A>2, the correct relation is qvec=C Psi_full with C a real 2 by m matrix of row rank two. Necessity of row rank two follows from (2.2). Sufficiency is the same gluing proof. Now ker C is nontrivial: q=0 need not imply Psi_full=0. A selected two-mode normal pair is not the full source space. If m<2, (2.2) already excludes an equal-data nested pair. These statements do not reduce general N2 to m=2.

Scope limitation: this is only a nested smooth-interface equivalence, not an X2 gluing theorem across hidden fluid or a theorem that (2.1) is impossible. First unsupported inference after this module: claiming that a finite-dimensional normal image cannot contain the actual q without additional source information.

## 3. Off-root audit: no body, inner-wall or transport term is free

For any w in H0^1(A;C) with Lw=f, write j_Sigma=partial_nuOmega w, j_Gamma=partial_nuD w and e=j_Sigma-q_Omega. Gluing to U_Omega gives

    LV=1_A f-e delta_Sigma,
    L(U_D-V)=-1_A f+e delta_Sigma.                          (3.1)

The difference is outgoing and has zero Gamma trace. Define the mathematical forced outgoing responses R_D^vol and R_D^surf using Lz=f and Lz=e delta_Sigma, respectively, with zero Gamma trace. These operators are not extra measurements. Then

    F_D-F_Omega=-R_D^(vol,infinity) f+R_D^(surf,infinity)e.  (3.2)

The compact zero extension of w to the whole plane instead satisfies

    L(1_A w)=1_A f+j_Gamma delta_Gamma-j_Sigma delta_Sigma.  (3.3)

Its far field is zero. For every observation theta, with hats denoting the complete exponential integrals in the input normalization,

    fhat=jhat_Sigma-jhat_Gamma,
    F_D-F_Omega=fhat-ehat+(j_Gamma-q_D)hat.                 (3.4)

At fixed geometry a change in representation w only redistributes the terms on the right of (3.2); it cannot change the two actual responses. Across geometry changes, writing the fixed-space response map K_V and augmented error E_V,

    R(V')-R(V)=K_(V')[E_(V')-E_V]+[K_(V')-K_V]E_V.         (3.5)

The second term remains off-root. In an exactly resonant representation f=0; at an approximately resonant point it is generally not zero. The complete normal traces and density Jacobians under pullback remain necessary. These calculations reconstruct the relevant R015_MAIN004 identities; they do not reopen its geometry search or introduce a new physical control.

For two output fields F_Omega and R=F_D-F_Omega, every weighted quadratic difference retains

    integral w(|F_D|^2-|F_Omega|^2)
      =2 Re integral w conjugate(F_Omega)R+integral w|R|^2. (3.6)

The cross term cannot be dropped because the last term is positive. R016_MAIN003 section 7 explicitly retains it; that source does not prove a general positive two-wall discrepancy.

## 4. Concrete countertests of proposed short closures

All examples in this section are NONPHYSICAL intermediate tests. None supplies two original obstacles.

### 4.1 Isolated common normal zeros are compatible with local Helmholtz

At k=1 in a neighborhood of the flat wall y=0 take

    u(x,y)=sin(2x)sinh(sqrt(3)y),
    v(x,y)=sin(3x)sinh(sqrt(8)y).

Both solve (Delta+1)h=0 and vanish on the wall. They are linearly independent. With the upward normal their normal pair is

    (sqrt(3)sin(2x),sqrt(8)sin(3x)),

which vanishes at x=0 with finite first order. This refutes the inference from local PDE plus independence plus Cauchy uniqueness to pointwise nonzero normal pair. It does NOT prove the existence of a common zero in the COMPLETE two-dimensional eigenspace of a legal annulus. That stronger global assertion is left undecided.

### 4.2 Matching degree and matching zeros still do not give a constant matrix

Let Psi(s)=(cos s,sin s) and identify a vector with a complex number. For fixed 0<epsilon<1/4 put

    q(s)=exp(i[s+epsilon sin(2s)]).

Both are nonzero with winding one. If q=C Psi, |C Psi|=1 on the entire circle forces C^T C=I by its quadratic form on every unit vector. An orthogonal matrix gives phase +s+alpha or -s+alpha. Neither equals the displayed phase for epsilon nonzero. Thus matching winding is not sufficient.

Multiplying BOTH maps by h(s)=sin s gives identical common zero sets {0,pi} and identical first orders, while constant-matrix matching still fails on every open complement and hence globally. This explicitly retains the zeros rather than inferring anything from a quotient at them. These are boundary maps, not actual q or annular eigenfunctions.

### 4.3 A two-dimensional space can have an infinite angular tail

The two smooth functions exp(cos s)cos s and exp(cos s)sin s span a real two-dimensional space but have infinite Fourier series. Its complexification contains exp(cos s+is). Thus an infinite Fourier tail of the actual source is not, by itself, incompatible with a finite-dimensional normal image. Basis dimension and Fourier support are different data.

### 4.4 Row rank two does not create an invertible full coefficient matrix

For the abstract full normal vector Psi_full=(cos s,sin s,1)^T, take

    C=[[1,0,-1],[0,1,0]].

It has row rank two, while C Psi_full=(cos s-1,sin s) vanishes at s=0 and Psi_full never vanishes. This exactly tests the false zero-set inference at m>2. It is not a three-mode physical annulus construction.

### 4.5 What survives from the R016 screens

The C001 winding proof is valid under its stated full-rank-two and nowhere-zero hypotheses. Its straight-line homotopy argument does not extend automatically through zeros or spectral multiplicity changes. MAIN003's complete missing-character argument retains the NN-even complement and excludes the stated symmetric family without needing complete multiplicity two. It does not exclude arbitrary nonsymmetric geometry. Its continuum arithmetic and C001's numerical derivative enclosures were read as historical claims, not freshly replayed here. No quantitative source floor, source event or asymmetric radius is used in this report.

## 5. Independent direct probe: time reversal of the actual original field

This section uses the SAME original p, U=p+s, q and F for a legal material. It constructs an identity, not an auxiliary physical experiment. Put Jf(theta)=f(-theta) on S1; here -theta means the antipodal unit vector. For a smooth angular density g define the entire Herglotz field

    H_g(x)=integral_(S1) exp(ik xi.x)g(xi) dxi.

All angular integrals are complete. No delta is treated as an L2 density.

### 5.1 The exact coefficient and radiation cancellation

Uniform stationary phase at xi=theta and xi=-theta gives

    H_g(r theta)=sqrt(2pi/(kr))[
      exp(i(kr-pi/4))g(theta)+exp(-i(kr-pi/4))g(-theta)]
      +O(r^(-3/2)).                                        (5.1)

The differentiated remainder has the corresponding radiation estimate. This formula can be derived directly by partitioning the circle into two stationary neighborhoods and their nonstationary complement; integration by parts controls the complement and the quadratic phase gives the two Fresnel factors. The smooth g below is the analytic actual far field, so the required angular derivatives exist. Formula (5.1) describes the full integral, not a finite Fourier substitute.

In the input convention the scattered outgoing coefficient is

    c_+=exp(i pi/4)/sqrt(8pi k),

so conjugate(s) has incoming coefficient conjugate(c_+) conjugate(F). Choose

    g=-i/(4pi) J conjugate(F).                             (5.2)

The incoming term in H_g is exactly that of conjugate(s). The outgoing coefficient of H_g in the original normalized far-field units is -4pi i g=-J conjugate(F). Consequently

    conjugate(s)-H_g is outgoing,
    F_(conjugate(s)-H_g)=J conjugate(F).                    (5.3)

Thus the actual conjugate total field has the precise decomposition

    conjugate(U)=H_(a#)+[conjugate(s)-H_g],
    a#=delta_(-d)+g.                                       (5.4)

Its incident field is conjugate(p)+H_g, not conjugate(p) alone. This distinction is the first critical screen against incorrectly reusing the original one-column data as reverse-plane data.

### 5.2 Full-source check with both Hankel parts retained

From F(theta)=-integral_Gamma exp(-ik theta.y)q(y)ds_y,

    H_g(x)=(i/2) integral_Gamma J0(k|x-y|) conjugate(q(y))ds_y
          =(S_Gamma-conjugate(S_Gamma)) conjugate(q)(x).   (5.5)

Here conjugate(S) means conjugation of the kernel, not conjugation of its argument. The identity follows from integral exp(ik xi.(x-y)) dxi=2pi J0(k|x-y|) and Phi-conjugate(Phi)=(i/2)J0. It keeps the full outgoing and incoming Hankel kernels; it does not discard the regular part of an operator.

Conjugating W=p-Sq and adding/subtracting S conjugate(q) yields globally

    conjugate(W)=[conjugate(p)+H_g]-S conjugate(q).         (5.6)

In the actual exterior this also gives the exact, untruncated radiation identity

    conjugate(s)-H_g=-S conjugate(q).                     (5.7a)

The right side is outgoing by its full Hankel representation, and its far field is -integral exp(-ik theta.y) conjugate(q(y))ds=J conjugate(F). Thus (5.3) does not depend on accepting a formal cancellation of asymptotic leading terms: (5.7a) pays the entire remainder and all tails directly. Formula (5.1) remains a separate normalization check.

Inside the material, conjugate(S) conjugate(q)=conjugate(p). Therefore the entire incident field in brackets equals S conjugate(q) there, with the correct full wall source conjugate(q). This source is not generally the actual source for the pure reverse plane. At an original matching pair, the same g is obtained from both complete far fields, so (5.4) applies simultaneously at both actual interfaces.

### 5.3 Exact dimension count and closure under two reversals

For the hypothetical fixed nested pair, let M be the vector space of entire incident densities in

    span_C{delta_d,delta_(-d)}+C^infinity(S1)

whose associated two total fields have equal far fields. This is a mathematical solution space; no additional scattering solve or measured input has been performed. Restricting the common-matching inner total field to A defines an injective linear map M -> (K_A)_C. If the restriction were zero, continuation would make the total field zero in G_D; its entire incident field would then be outgoing everywhere. An entire radiating Helmholtz field is zero. Finally the Herglotz map on these distributions is injective: expand its angular Fourier coefficients in J_n(kr), which is not identically zero for any n, to recover each density coefficient. Hence

    dim_C M <= dim_R K_A.                                  (5.7)

Equal original data gives a0=delta_d in M. Equations (5.2)–(5.4) give a1=delta_(-d)+g in M. Since d and -d are distinct, their atomic parts prove linear independence. For full multiplicity two,

    M=span_C{a0,a1},
    M intersection C^infinity(S1)={0}.                      (5.8)

Thus finite dimension is perfectly compatible with the two original real phases. The smooth g alone has not been proved to lie in M.

More explicitly, for a general common incident density a with common scattered far field F_a, time reversal acts by

    T(a)=J conjugate(a)-i/(4pi)J conjugate(F_a),
    F_(T(a))=J conjugate(F_a).

Taking the conjugate of the first line, applying J, and using the second line gives T(T(a))=a exactly. In particular a0 -> a1 -> a0. Iteration cannot generate a third independent vector.

The actual F is nonzero: otherwise Rellich gives s=0 and the original wall condition would force |p|=1 to vanish. The injectivity just proved makes g nonzero and H_g nonzero. If, by a SEPARATE argument, the reverse plane delta_(-d) also belonged to M, then g=a1-delta_(-d) would be a nonzero smooth member. The three independent vectors delta_d,delta_(-d),g would contradict (5.7) at m=2. That separate assertion is not supplied by reciprocity: reciprocity converts the known column into a row, not into the reverse column.

In operator notation only, without evaluating an auxiliary physical solve, the exact consequence is

    (F_D-F_Omega)g=-(F_D-F_Omega)delta_(-d).                (5.9)

Both sides would have to be nonzero under the hypothetical m=2 match. Replacing either side by zero is the unpaid step.

### 5.4 First failure and a genuinely different second attack

The first attempted closure was that conjugation plus an atomic/smooth decomposition forces a third common incidence. Equations (5.4),(5.8),(5.9) show exactly why it does not. The smooth correction accompanies the reverse atom; one cannot separate a known vector of a linear space into two members without further information.

The next attack is not another winding calculation or a symmetry family. Section 6 constructs an exact infinite-dimensional unitary reciprocal analytic scattering-operator model with a two-dimensional distributional matching kernel and a nonzero common atomic column. It tests whether the broader operator axioms could force the missing separation. They do not.

## 6. Exact nonphysical operator countermodel

### 6.1 Statement and limitation

There exist two unitary operators S_1,S_2 on L2(S1,dtheta), each identity plus an analytic smoothing kernel, satisfying antipodal reciprocity

    S_j=J S_j^T J,

such that ker_(distributions)(S_2-S_1) has exactly complex dimension two, contains delta_0, has no nonzero smooth element, and the common scattered column (S_j-I)delta_0 is nonzero. With the input normalization, their far-field kernels F_j=-4pi i(S_j-I) obey the optical theorem and agree at the single incident atom delta_0.

This is NOT a physical obstacle construction. No material, normal source, two-wall PDE or full annular eigenspace is realized. Its role is to refute the proposed implication from finite matching dimension plus atom plus these operator axioms to incompatibility. It cannot refute original N2[2], U or prove B.

### 6.2 Construction with every Fourier mode retained

Use angular coordinate theta modulo 2pi, v=1/sqrt(2pi), and P f=v integral v f. Let

    beta=pi/4,
    B=I+(exp(i beta)-1)P.

B is unitary, B^T=B and it commutes with J. Let H be the exact heat operator with Fourier multiplier exp(-n^2), n in Z. It is positive, injective on distributions and has an analytic kernel. Write M for multiplication by sin(theta), and set

    h(theta)=[1-sqrt(2)+i cos(theta)]/sqrt(2pi),
    ell_h(f)=integral h(theta)f(theta)dtheta,
    G=I-v ell_h,
    A=G^* M H M G.                                        (6.1)

The functional ell_h is bilinear in the displayed formula, so its use on a distribution is unambiguous. Since ell_h(v)=1-sqrt(2), Gv=sqrt(2)v and

    G^(-1)=I+v ell_h/sqrt(2).                              (6.2)

The same finite-rank inverse extends to distributions. A is self-adjoint and nonnegative on L2. Define the antiunitary T0=J conjugation. The identities h(theta+pi)=conjugate(h(theta)), T0 M=-M T0 and T0 H=H T0 imply T0 A=A T0. Thus A=J A^T J.

The choice of G is derived, rather than a finite numerical fit. For a general beta with cos(beta) nonzero, write h(theta)=[a+i b cos(theta)]/sqrt(2pi), with real a,b. Requiring G[B delta_0]=delta_0 gives

    a+i b=(exp(i beta)-1)(1-a).

The real and imaginary equations give a=1-sec(beta), b=tan(beta). The antipodal conjugate condition simultaneously gives G[conjugate(B)delta_pi]=delta_pi. Setting beta=pi/4 yields exactly (6.1). This makes the two desired singular-plus-smooth null directions compatible with the antiunitary reality structure while preserving a nonzero common scattered column.

The elementary norm bound is

    ||h||_2^2=7/2-2sqrt(2)<1,
    ||G||<2,
    ||A||<4<2pi.                                          (6.3)

No finite Fourier cut is used. Finally put

    S_1=B^2,
    S_2=B exp(iA) B.                                      (6.4)

Both are unitary. Transposing the product and using B^T=B, J B=B J and A=J A^T J proves their reciprocity. The exponential minus identity is an analytic smoothing operator: its power series starts with A, which has an analytic kernel, and all following bounded compositions converge in each fixed complex-strip kernel norm. Equivalently factor one A on each side after the linear term and use the factorial convergence of the middle L2 operators. Thus no distributional diagonal besides the original identity is introduced.

### 6.3 The full distributional kernel, not two selected numerical modes

If M H M f=0, the smooth function H(Mf) vanishes wherever sin(theta) is nonzero, hence everywhere by continuity. Injectivity of H on distributions gives M f=0. Multiplication by a function with the two simple zeros 0,pi has distributional kernel exactly span{delta_0,delta_pi}; derivatives of deltas do not survive a simple zero. Therefore

    ker A=G^(-1) span{delta_0,delta_pi}.                    (6.5)

With c=(exp(i beta)-1)/sqrt(2pi), direct substitution into (6.2) yields

    G^(-1)delta_0=delta_0+c v=B delta_0,
    G^(-1)delta_pi=delta_pi+conjugate(c)v=conjugate(B)delta_pi.

Because A is positive with norm less than 2pi, exp(i lambda)-1 vanishes on its spectrum only at lambda=0. For a distribution f, A f is smooth. Factoring exp(iA)-I=Q(A)A with Q(z)=(exp(iz)-1)/z and Q(0)=i, the bounded inverse of Q(A) on L2 proves

    ker_(distributions)(exp(iA)-I)=ker_(distributions) A.   (6.6)

This is a complete kernel argument on distributions; no selected-mode inference is involved. Combining (6.4)–(6.6),

    ker(S_2-S_1)
      =span{delta_0, B^(-2)delta_pi}
      =span{delta_0, delta_pi+(-1-i)/(2pi)}.                (6.7)

The two atomic supports are distinct. Every nonzero combination is singular, so this kernel has dimension exactly two and contains no nonzero smooth function.

### 6.4 Nonzero common column and exact normalization

Since B delta_0 belongs to ker A,

    S_2 delta_0=S_1 delta_0,
    (S_1-I)delta_0=(i-1)/(2pi).

Thus the common normalized far-field column is

    F_1(theta,0)=F_2(theta,0)=2(1+i),                      (6.8)

and it is not zero. It satisfies

    Im F_1(0,0)=2=||F_1(.,0)||_2^2/(8pi).

In general S=I+i F/(4pi) is the normalization obtained by comparing the outgoing stationary-phase part of a Herglotz field with the outgoing s. Unitarity gives the full operator optical identity; the displayed diagonal calculation checks its coefficient on the common atom.

The time-reversal companion of delta_0 is

    J conjugate(S_1 delta_0)
       =delta_pi+(-1-i)/(2pi),

exactly the second generator in (6.7). Its smooth part is nonzero but is not in the matching kernel. Reciprocity also holds, so it cannot be used to separate this part from its reverse atom. The model realizes the obstruction found in section 5 at the abstract operator level.

### 6.5 What extra input the model deliberately lacks

It lacks a legal material realization, the actual original source equation V_D q_D=p on a boundary, a second compatible Jordan zero wall, and an annular Dirichlet PDE realizing its two distributional matching modes. These are precisely geometric/source constraints that a successful proof must use. The model is not an existence argument for any of them. Its two-dimensional kernel is an operator kernel, not an annular eigenspace.

## 7. Source and review boundary

R001_FULL_SOURCE and its errata were read completely. Its two-dimensional strict Gram result is a one-material statement; its own joint diagonal kernel explains why it does not exclude two equal-data materials. R001_GEOMETRY and R001_BOUNDARY_ORDER were also read completely to keep exposed geometry, smooth boundary order and hidden-fluid scopes distinct. Their stronger historical conclusions are not needed for sections 2, 5 or 6.

R016_C001 and R016_MAIN003 were read completely, in untruncated ranges after an initial combined output was truncated. R016_REPORT, PROOF_INVENTORY and REVIEW_SCOPE were read completely. R015_MAIN004 was read completely for the signed off-root/full-source calculation. Neither the presence of these files nor their previous labels constitutes a fresh executable audit. R016_C001's numeric enclosures, MAIN003's imported scalar comparisons and the separate source-zero certificate were not rerun. No result here depends on accepting that zero event. Its independent full replay remains missing after prelaunch EPERM.

The local immediate-conclusions, construct-counterexamples and search-math-results skills were read and used only within the current user override. The refused memory/theorem-search tools were not called; all artifacts are fixed files in this results directory. No global skill, parent directory, Git, Goal, service, extra role, nested model, approval change or permission escalation was used.

An early web search located background on Schiffer's finite-eigenspace argument and boundary nodal estimates. No external paper theorem is imported here: no abstract-only statement, general smooth-boundary zero theorem, or multiplicity bound is used as a carrying premise. The source log records this distinction. The new operator example and time-reversal identity are derived above. Any later external carrying theorem still requires its exact assumptions and proof to be inspected.

## 8. Failure ledger, statuses and the one next arrow

1. The assertion that local Cauchy uniqueness forbids a common normal point zero fails by section 4.1; the full annular global assertion is not thereby refuted.
2. Winding and zero-order compatibility do not imply GL2 matching, by section 4.2.
3. Infinite angular input/output tails do not contradict finite-dimensional span membership, by section 4.3 and the stronger section 6 model.
4. General full resonance does not reduce to a selected doublet, by sections 2 and 4.4.
5. Conjugation of the actual field does not produce the reverse plane alone. It produces the exact additional Herglotz term (5.2),(5.5).
6. Repeating time reversal gives no third common incidence. Its second application returns the original datum exactly.
7. Reciprocity, unitary radiation balance, analytic full kernels, nonzero scattering and a two-dimensional distributional matching space together still do not rule out a common atom. Section 6 is an exact NONPHYSICAL countermodel to that abstract inference.

| Target | Status |
|---|---|
| Complete N2[2] | OPEN; interface reconstructed, no global exclusion or physical realization |
| U | OPEN |
| B | NOT_CONSTRUCTED; section 6 is explicitly nonphysical |
| Certified near-root | NONE |
| General N2 | OPEN; all m>2 modes retained |
| X2 | OPEN; hidden fluid not identified |
| X0 | OPEN |
| M | OPEN; old same-source/same-S/original-mu scope unchanged |

The ONE first open arrow of the selected direct probe is:

    actual legal fixed-plane nested matching
      -> an additional geometric/source incompatibility beyond
         its exact two-dimensional time-reversal closure.

A separately forced nonzero smooth common incidence would be sufficient in multiplicity two, but is currently unpaid. The derived g is not such a result. A different actual wall/source identity or a complete legal construction could instead change the decision. Nothing here demands that P pursue this particular sufficient route, or that C abandon all construction.

This is a substantial first-stage front-screen and independent mathematical challenge. It is not terminal independent review, round completion, mathematical exhaustion, whole-problem service acceptance or formalization. Later author feedback must be recorded separately from the immutable FIRST_REPORT.

## 9. Reproducibility

Read the exact files in READ_LEDGER.json. Recompute (1.1)–(3.4) with n_A=-nu_D on Gamma. Check both Fresnel coefficients in (5.1), the normalization in (5.2), and the full-layer identity (5.5). For section 6 check the finite-rank inverse (6.2), simple-zero multiplication kernel, the complete heat Fourier multipliers, and the spectral bound (6.3). These are exact proofs, not finite numerical PDE claims.

The sibling exact_algebra_check.py is a prepared checker for the finite constants in Q(sqrt(2),i), using rational arithmetic. Its intended output is raw_algebra_check.json, but that file WAS NOT PRODUCED: the actual command returned exit code 1 with empty output. No successful checker entry or execution is established. The separate build_records.py command also returned exit code 1 with empty output and produced no read ledger. Both failures are retained in EXECUTION_LOG.json; their causes remain UNKNOWN, and neither is labeled EPERM or an approval denial. The mathematical checker was not rerun through another launcher. Administrative read/hash records were subsequently produced directly by PowerShell and are not a successful Python replay. No execution of an obstacle, spectrum or far-field calculation is claimed. SHA256 manifests bind bytes, not mathematical truth.
