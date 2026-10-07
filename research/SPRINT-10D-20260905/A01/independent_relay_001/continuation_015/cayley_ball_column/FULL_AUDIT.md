# Independent full audit: physical-ball-column Cayley countermodel

Date: 2026-09-10. Complete input read: `../c015_operator_attack/ROOT_CAYLEY_CANDIDATE.md`, SHA256 `e345a4ed6afbfe675b56ea1fe239fda3411dc981dc934c8f990da1d687de281f`.

**Author-side finding:** no load-bearing error found. All main abstract claims hold for every t>0. The ball normalization and the order/sign of the noncommuting resolvent identity are correct. Below is an independent full derivation, including the distribution positivity and inverse-extension steps that should be explicit in a final proof. No old PASS or earlier audit is a mathematical premise. The optional M86 consequence was not used or verified here.

One wording correction is appropriate: only the smoothing kernels are jointly analytic. S_j and the resolvents are **identity plus** analytic smoothing and have an identity-delta term in their full distribution kernels. Also, strict positive quadratic form is not a coercive lower bound, and injectivity of A_j is not surjectivity on D'. These distinctions do not invalidate the candidate as written in its detailed formulas.

## 1. Pairings and basic distribution facts

Let M=S2 with ordinary area measure, and use orthonormal complex spherical harmonics Y_lm. Distributions act complex-linearly on smooth test functions; a density f acts by integral f phi. Thus f_lm=f(conjugate(Y_lm)). Write conjugate(f)(phi)=conjugate(f(conjugate(phi))). The Hilbert inner product is (u,v)=integral conjugate(u)v, linear in its second entry. For a real symmetric smooth kernel R define

    Q_R(f)=conjugate(f)(Rf).

This is well-defined for every distribution. For regular f it is the usual Hermitian quadratic form integral conjugate(f)Rf. An analytic kernel acts by Rf(eta)=f(R(eta,·)); a delta gives its actual plane column without an extra conjugation or antipodal substitution.

Every distribution on the compact sphere belongs to H^-s for some s: finite distribution order plus Sobolev embedding into C^N gives such an s. Spherical harmonic truncations f_N converge to f in H^-s. A smooth kernel acts continuously H^-s -> H^m for every m. A multiplier with factorial decay, or its positive square root, sends every H^-s into every H^m. More explicitly, for a nonnegative rapidly decaying multiplier b_l and f in H^-s,

    sum_lm b_l |f_lm|^2
      <= sup_l[b_l(1+l(l+1))^s] ||f||_(H^-s)^2 < infinity.

Applying this with additional polynomial weights proves the claimed smoothing and square-root mapping properties. These facts justify both distribution quadratic forms and the approximation steps below. They also imply that a distribution with all harmonic coefficients zero is zero: smooth test-function harmonic sums converge in every C^N norm.

## 2. All-l positivity and an explicit decay estimate for the ball reactance

At argument 1 the exact series is

    j_l(1)=sum_{n>=0} (-1)^n/[2^n n! (2l+2n+1)!!].

The ratio of successive absolute terms is

    1/[2(n+1)(2l+2n+3)] < 1.

Therefore the alternating sum lies strictly between its first term minus its second and its first term. In particular, for every l>=0,

    0 < j_l(1) < 1/(2l+1)!!.

Let a_l=-y_l(1). The initial values are a0=cos(1)>0 and a1=cos(1)+sin(1)>a0. For l>=1, the recurrence gives

    a_(l+1)=(2l+1)a_l-a_(l-1).

If a_l>a_(l-1)>0, this implies a_(l+1)>2l a_l>a_l. Induction proves every a_l>0 and

    a_l >= 2^(l-1)(l-1)! a1,  l>=1,

with equality in this displayed lower bound only at its initial l=1 step. Hence r_l=j_l(1)/a_l>0 and, using (2l+1)!!=(2l+1)!/(2^l l!),

    0 < r_l < 2l/[a1(2l+1)!],  l>=1.                   (1)

The remaining coefficient is r0=tan(1)>0. No finite truncation or numerical sign test is needed. In particular R1 is bounded, positive, self-adjoint, compact and injective on L2.

The kernel is

    R1(eta,omega)=sum_{l>=0} (2l+1)r_l/(4pi) P_l(eta·omega).

For each finite M, Legendre polynomials have an exponential bound |P_l(z)|<=C_M q_M^l for |z|<=M. One direct derivation uses their generating function (1-2zu+u^2)^(-1/2) on a sufficiently small u-circle and Cauchy's coefficient bound. Estimate (1) dominates every such exponential. Consequently the kernel series converges locally uniformly for eta,omega in ambient C3, so it is jointly entire there; restriction gives joint real analyticity on the spheres. Termwise derivatives follow from holomorphic convergence.

The same decay proves R1^(1/2) maps D' into L2, and

    Q_R1(f)=sum_lm r_l |f_lm|^2>0 for every nonzero f in D'.   (2)

The series is finite in value because the distribution coefficients have polynomial weighted growth. Strictness follows from r_l>0 and harmonic completeness. Thus R1 is injective on D', not merely on L2. None of these positive operators has a uniform spectral gap on its infinite-dimensional space; compactness leaves zero in the spectrum even though it is not an eigenvalue here.

## 3. Physical ball normalization checked without interchanging limits

For radius a=1/k, the coefficient-one plane expansion is

    exp(ik r eta·omega)=sum_l (2l+1)i^l j_l(kr)P_l(eta·omega).

For each fixed degree l the sound-soft boundary condition at kr=1 selects outgoing radial coefficient -j_l(1)/h_l^(1)(1). Because y_l(1)<0, this denominator never vanishes. The outgoing spherical Hankel factor at fixed l satisfies

    h_l^(1)(kr) ~ (-i)^(l+1)e^(ikr)/(kr).

To avoid an unsupported exchange of the infinite angular sum and the r-limit, compute the far-field **operator eigenvalue** separately on each harmonic Herglotz incident density Y_lm. Its incident wave is 4pi i^l j_l(kr)Y_lm(eta), and its scattered wave is exactly

    -4pi i^l [j_l(1)/h_l^(1)(1)] h_l^(1)(kr)Y_lm(eta).

Taking the fixed-l far-field limit gives

    F_l=(4pi i/k) j_l(1)/h_l^(1)(1).                    (3)

The direct exterior Dirichlet problem on the smooth ball is unique under Sommerfeld radiation and depends continuously on its smooth boundary data. Linearity therefore identifies the response to each harmonic Herglotz density with the integral of the plane responses. The plane boundary data depend smoothly on their incident direction, so the physical far-field kernel is continuous in that direction and in observation. Thus harmonic completeness identifies the whole physical kernel, with pointwise equality once its convergent continuous expansion below is supplied. This uses direct-problem well-posedness only, including its standard continuous dependence, and no inverse uniqueness. The resulting kernel series is analytic and absolutely convergent: |j_l/h_l|=r_l/sqrt(1+r_l^2)<=r_l, and (1) applies. The addition formula therefore gives

    F_ball(eta,omega)=(i/k)sum_l (2l+1)[j_l(1)/h_l^(1)(1)]P_l(eta·omega).

Thus its delta_d column is exactly the coefficient-one plane-wave far field, not an average or a change of incident amplitude. With j=-r y and h=j+iy,

    1-2j/h = (1-ir)/(1+ir),
    2i j/h = -2r/(1+ir).

Equations (3) imply

    S1=I+(ik/(2pi))F_ball=(I-iR1)(I+iR1)^(-1),
    A1=(S1-I)/i=(k/(2pi))F_ball=-2R1(I+iR1)^(-1).      (4)

A low-mode sign check is exact: r0=tan(1), S1 on the constant mode is e^(-2i), and A1 there is -sin(2)+i(1-cos(2)). This matches the direct l=0 sphere computation. The physical far-field column is F_ball; A1 is its explicitly fixed normalization. Multiplying both abstract A_j by 2pi/k returns the unnormalized far-field convention.

## 4. The four real distributions are independent

Define C1=(I+iR1)^(-1) first by its harmonic multiplier (1+ir_l)^(-1). Since

    (1+ir)^(-1) = 1/(1+r^2) - i r/(1+r^2),

set the real analytic smoothing multipliers

    V=R1^2(I+R1^2)^(-1),  Q=R1(I+R1^2)^(-1).

Their coefficients r_l^2/(1+r_l^2) and q_l=r_l/(1+r_l^2) have the same needed factorial decay. With p=d or -d,

    Re(C1 delta_p)=delta_p-V delta_p,
    Im(C1 delta_p)=-Q delta_p.                          (5)

All these are real distributions; the correction terms extend analytically. In the candidate's order, e1,e2 have point singularities at the two different poles, and e3,e4 are analytic functions.

If sum c_j e_j=0 with complex c_j, inspection in disjoint neighborhoods of the two poles forces c1=c2=0. An analytic function cannot cancel a nonzero delta. To test c3 e3+c4 e4=0, first use the constant test function, giving q0(c3+c4)=0. Then use the degree-one test function omega -> omega·d, giving q1(-c3+c4)=0. Since q0,q1>0, c3=c4=0. This proves complex independence and real independence without assuming any asymptotic genericity.

The subspace E=span_C{e1,e2,e3,e4} is invariant under conjugation and under antipodal pullback: that pullback exchanges e1/e2 and e3/e4. Its L2 intersection is exactly span_C{e3,e4}, a useful check on what the four-dimensional kernel means.

## 5. Rebuild the Gram construction and its distribution positivity

This step does not import a prior audit. Let T have kernel exp(eta·omega-1)/(4pi). Funk-Hecke and Rodrigues give

    t_l = 1/(2e) integral_-1^1 e^u P_l(u)du
        = 1/(2e 2^l l!) integral_-1^1 e^u(1-u^2)^l du,
    0<t_l<=1/(2^l l!).                                (6)

In the integration-by-parts proof, endpoint derivatives of (u^2-1)^l below order l vanish; the two signs cancel. Thus T is injective on D' and positive in the distribution quadratic form by exactly the coefficient argument of (2). T^(1/2):D' -> L2 is defined by its positive multipliers and continuous from every H^-s. Its kernel is analytic. The elementary Schur bound ||T||<=1 suffices.

For real e_j define Jc=sum c_j e_j and J*u=(e1(u),...,e4(u)) on smooth u. This is a complex-linear formal adjoint pairing; J itself is not being asserted to map C4 into L2. Set W=T^(1/2)J:C4 -> L2. The reality conventions and self-adjoint spectral square root imply

    W*W=J*TJ=B.

Because the four e_j are independent and every t_l>0, B is real symmetric positive definite. The operator Pi=W B^-1 W* is the L2 orthogonal projection onto ran W. Consequently

    K=T-TJB^-1J*T=T^(1/2)(I-Pi)T^(1/2) on L2.

For a distribution f the sharper form identity is

    Q_K(f)=||(I-Pi)T^(1/2)f||2^2 >=0.                 (7)

One rigorous justification is to apply the L2 identity to harmonic truncations f_N -> f in H^-s. T^(1/2)f_N converges in L2. Meanwhile Kf_N -> Kf in H^s, so the distribution pairings converge. This proves (7) on all of D', not only on the four chosen distributions or on measures.

All finite-rank correction kernels consist of products of the entire functions Te_j with entries of B^-1. Thus K is jointly analytic, real and symmetric. Its exact distribution kernel follows algebraically:

    Kf=0 => T[f-JB^-1J*Tf]=0 => f in ran J,
    KJ=0,
    ker_D' K=E.                                      (8)

K is nonzero and infinite rank; a finite-rank map on L2 could not have the finite two-dimensional L2 kernel found above. Antipodal invariance of T and ran W implies that Pi and K commute with antipodal pullback. No basis-dependent condition on B is needed.

## 6. General analytic smoothing resolvent lemma on D'

This is the main functional-analytic insertion recommended for the candidate. Let R be any bounded self-adjoint operator on L2 whose real symmetric kernel has a holomorphic extension to a complex neighborhood of S2 x S2. Both R1 and R2 here have the stronger entire ambient extension already proved. For sigma=+1 or -1 put

    C_sigma=(I+sigma i R)^(-1) on L2.

The spectral theorem gives ||C_sigma||<=1, with no smallness assumption on ||R||. Define the smoothing operator

    Q_sigma=R-sigma i R C_sigma R.                    (9)

This has a jointly analytic kernel. To verify it, let r(z,u) and r(u,w) be analytic endpoint kernels on fixed complex neighborhoods and write the second kernel as the continuous bilinear pairing

    integral r(z,u) [C_sigma r(·,w)](u)dS_u.

The endpoint functions are locally bounded holomorphic L2-valued maps; the middle operator is bounded. A continuous bilinear pairing preserves their joint holomorphy and has bound ||r(z,·)||2 ||C_sigma|| ||r(·,w)||2. Expanding the two endpoint maps into their locally convergent L2-valued power series and applying the bounded bilinear map term by term proves joint holomorphy directly. The pairing is bilinear, not a sesquilinear pairing introducing a hidden conjugate variable. Thus (9) extends continuously D' -> analytic functions, and in particular H^-s -> H^m for every s,m.

On L2, R commutes with its own resolvent, so Q_sigma=C_sigma R=R C_sigma. Now define explicitly on D'

    C_sigma^D f=f-sigma i Q_sigma f.                  (10)

It agrees with the L2 inverse. All factors in

    (I+sigma i R)C_sigma^D=I,
    C_sigma^D(I+sigma i R)=I                          (11)

are continuous H^-s -> H^-s. Prove these equalities on L2 and pass through harmonic truncations for each f in H^-s. Hence (10) is the genuine two-sided continuous inverse on all D'. This proves both surjectivity and injectivity of the resolvent extension; no compact Fredholm assertion on D' or illegal evaluation of an L2 operator at a delta is needed.

Equivalently C_sigma^D f=f-sigma i C_sigma(Rf), where R is explicitly applied first; (9) shows that this second term is analytic, not merely L2. The extension commutes with real conjugation after switching sigma. It is **identity plus analytic smoothing**, not an operator with an analytic full kernel.

## 7. R2 and the individually distribution-injective scattering operators

For every fixed t>0 let R2=R1+tK. It is bounded, self-adjoint and positive on L2, with real symmetric jointly analytic kernel and antipodal invariance. From (2) and (7),

    Q_R2(f)=Q_R1(f)+t Q_K(f)>0 for every nonzero f in D'.

If R2 f=0, pairing with conjugate(f) contradicts this strict inequality. Thus R2 is injective on D'. This argument depends essentially on the distribution version of (7), now proved.

Apply the resolvent lemma to R1 and R2. Write C_j=(I+iR_j)^(-1), including its distribution extension. Define

    S_j=(I-iR_j)C_j=2C_j-I,
    A_j=(S_j-I)/i=-2R_j C_j
       =-2R_j+2iR_j C_j R_j.                         (12)

The last formula establishes the analytic kernel and its distribution extension. If A_j f=0, then R_j C_j f=0. Distribution injectivity of R_j gives C_j f=0, and invertibility of C_j gives f=0. Thus

    ker_D' A1=ker_D' A2={0}.                          (13)

This rules out every zero plane column as a special case. It is much stronger than merely excluding L2 nullvectors, but it does not make a smoothing A_j surjective onto D'.

The spectral theorem makes S_j unitary on L2 and A_j normal there. Expansion of S_j*S_j=I gives i(A_j-A_j*)+A_j*A_j=0, hence

    A_j-A_j*=i A_j*A_j.

The scalar check is -2r/(1+ir)=-2r/(1+r^2)+2i r^2/(1+r^2), so the imaginary part is positive and equals half the squared modulus. No sign change is required.

For precision, define the bilinear transpose of a bounded L2 operator by B^t=conjugation B* conjugation. Since R_j^t=R_j, one has (I+iR_j)^t=I+iR_j and (C_j)^t=C_j. Also R_j and its own C_j commute. Therefore A_j^t=A_j. Its analytic kernel satisfies A_j(eta,omega)=A_j(omega,eta). Antipodal commutation then yields

    A_j(eta,omega)=A_j(-omega,-eta).

This argument uses only each resolvent's commutation with its own generator. It never assumes that R1, K, or R2 commute with one another.

## 8. Noncommuting difference identity and exact four-dimensional kernel

The ordinary inverse identity has the order

    C2-C1=C2[(I+iR1)-(I+iR2)]C1=-it C2 K C1.

Using S_j=2C_j-I and A_j=(S_j-I)/i gives

    A2-A1=-2t C2 K C1.                               (14)

All factors act continuously on every H^-s, with K smoothing in the middle. The L2 identity therefore extends to D' by the same approximation argument as (11), or directly by the two-sided inverse algebra on D'. In particular, the order of the two inverses is correct even when they do not commute.

Both C_j are injective and surjective on D', so (8) and (14) imply

    ker_D'(A2-A1)=C1^(-1)E=(I+iR1)E,
    dim_C ker_D'(A2-A1)=4.                           (15)

Because f_+=e1+i e3=C1 delta_d and f_-=e2+i e4=C1 delta_-d belong to E, this kernel contains both deltas. Therefore

    A2 delta_d=A1 delta_d=(k/(2pi))F_ball(·,d),
    A2 delta_-d=A1 delta_-d.

Both common columns are nonzero by (13). All equalities are exact infinite-dimensional identities, not finite harmonic matching or limiting data. Since K!=0, t>0 and the resolvents are invertible, (14) also proves A2!=A1.

The kernel's regular/singular structure is worth making explicit. Images of e1,e2 under I+iR1 still contain their respective point masses plus analytic functions. Images of e3,e4 are analytic and independent. Thus the L2 intersection of the four-dimensional kernel is exactly the two-dimensional analytic span of (I+iR1)e3 and (I+iR1)e4; the full kernel also contains the two singular deltas. Equivalently, one may write

    ker_D'(A2-A1)
      =span_C{delta_d,delta_-d,S1^(-1)delta_d,S1^(-1)delta_-d}.

Here S1^(-1)=(I+iR1)(I-iR1)^(-1), and the last two vectors equal their deltas plus analytic corrections. Independence follows from (15), not from pretending that four different singular supports exist.

## 9. Attack ledger and exact final-proof edits

No substantive formula needs repair. The following possible failures were specifically tested:

| Potential failure | Outcome |
| --- | --- |
| Wrong physical k, 2pi, 4pi or outgoing sign | Fixed-degree modal derivation (3)-(4) and the l=0 check agree with the candidate |
| Some higher y_l changes sign or vanishes at 1 | The monotone recurrence for a_l rules this out for all l |
| Positivity of j_l inferred from a few terms only | The exact alternating ratio proves positivity for every l |
| “Factorial decay” insufficiently specified for analytic kernels | Explicit estimate (1) dominates complex-variable Legendre growth |
| The four real vectors are actually dependent | Separate singular supports plus constant/degree-one tests give exact independence |
| Gram positivity known only for L2 | Square-root weighted coefficient sums and H^-s limits prove it on every distribution |
| R2 loses injectivity on singular distributions | Strict form positivity Q_R1+tQ_K proves (13) after the genuine resolvent extension |
| L2 resolvent is used directly on a delta | Define it by (9)-(11); both distribution inverses are proved |
| Joint analytic kernel invalid after bounded functional calculus | Analytic endpoint kernels and a bounded middle operator give a bilinear holomorphic formula |
| Cayley difference silently commutes R1 and R2 | Ordered resolvent identity (14) is valid without that assumption |
| Four-dimensional kernel has lost the exact delta_d | C1 delta_d=e1+i e3 is explicitly in E |
| Common ball column is rescaled incidence data | The only scale is the declared common operator normalization k/(2pi); delta_d remains coefficient one |
| Operator axioms suffice to construct a second physical obstacle | Not established; realization remains an additional physical condition |

Recommended insertions into a full theorem are estimate (1), the definition and limit proof of (7), and the entire resolvent lemma (9)-(11). Replace the broad phrase about “all kernels defined from R1” by “R1 and the smoothing parts of the operators below have jointly analytic kernels; resolvents and S_j are identity plus such operators.” Keep S_j's unitarity distinct from A_j's normality. No small-t restriction is needed: all t>0 work, since the self-adjoint resolvents have no real-axis denominator zero.

## 10. Source and scope boundaries

The official NIST DLMF formula pages were read, including their hypotheses: [j_l power series, 10.53.1](https://dlmf.nist.gov/10.53#E1), [unmodified three-term recurrence, 10.51.1](https://dlmf.nist.gov/10.51#E1), [initial j_l and y_l and exact Hankel formulas, 10.49](https://dlmf.nist.gov/10.49), [fixed-order outgoing asymptotic, 10.52.4](https://dlmf.nist.gov/10.52#E4), and [plane-wave expansion, 10.60.7](https://dlmf.nist.gov/10.60#E7). The standard Rodrigues and spherical-harmonic normalization formulas in DLMF 14.7/14.30 were also already available; (6) was rederived here rather than accepted from an earlier result. All all-l sign/decay estimates, Gram arguments and instantiated resolvent identities are proved in this audit. No external claim of inverse-scattering uniqueness is used.

The base A1 really is the normalized complete sound-soft ball operator. The new A2 is an explicit abstract analytic reciprocal unitary-normalized scattering operator with the same physical ball d-column and with individual distribution injectivity. This defeats the abstract regularity inference described in the candidate. It neither supplies a second obstacle nor settles unrestricted uniqueness. The optional M86 physical nonrealizability consequence is deliberately **not assessed**, because this task did not reread its full proof. No new native verifier, model service, installation, subagent, B, Git, public-file, or Goal operation was performed. Earlier audit files remain untouched.
