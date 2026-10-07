# B author statements, frozen research scope

Status: AUTHOR_RESEARCH; no independent acceptance, verifier or formalization. These are model-local statements, not either original CB/SC terminal alternative. The original fixed data are k>0, d in S^2, and p(x)=exp(ik d·x) with coefficient one.

## B1. Quantitative barrier to a local-field-preserving material connector

In normalized coordinates y=k O^T x, Oe3=d, use the exact a,b,phi_l,lambda=(u,chi),u in [2/25,9/100] of T005 USER_TASK and

    U0(y)=e^(i chi)[phi0(|y|)+(u+i/10)phi3(|y|)P3(y3/|y|)].

Put r*=b+pi/2 and eta=10/(sqrt(181) a r*). Let D be a bounded path-connected smooth one-sided material with connected exterior G, and U its actual full sound-soft total field for p. In normalized coordinates assume D contains points of radius less than and greater than r*, and G contains a point of radius r*. Then

    sup_{S_r* intersect closure(G)} |U-U0| >= eta > 0.       (B1)

Here U on the boundary means its true exterior trace. The comparison is only on actual fluid and its closure. It makes no extension of U through material. In particular no sequence of such connectors can have this uniform total-field error tending to zero, even if connector radii tend to zero.

The statement applies separately to each member of a strictly nested pair of smooth regular neighborhoods of a finite tree of balls. Those materials can be SC and have no shared wall. The theorem does not assert that a different connected return is impossible, that the whole separator cannot be engulfed, or that small capacity implies this strong norm convergence.

## B2. Complete physical neck response and its precise spectral cost

Let a smooth ball-like sound-soft material have a blind fluid chamber C connected to its actual unbounded exterior E by a straight fluid segment N=(0,L)xSigma, L>0, where Sigma is a smooth bounded cross-section. Transitions outside this exact segment are included in C and E. The chamber and neck belong to the actual connected exterior; no fluid cavity is discarded. Let all physical walls carry U=0 and U=p+s with s outgoing in E. Let mu_n, with multiplicity, be the complete Dirichlet transverse spectrum and suppose k^2<mu_1. Define

    K=(-Delta_D,Sigma-k^2)^(1/2),
    T=K coth(KL), S=K csch(KL), sigma=csch(sqrt(mu_1-k^2)L),
    ||a||P=||K^(1/2)a||L2, ||f||P*=||K^(-1/2)f||L2.

Let a=U|z=0, b=U|z=L, and q_C=partial_nC U at z=0. Let Ucap be the actual unit-plane response in E with zero data also on the artificial cap z=L; q_p=partial_nE Ucap there. Let Lambda_E be the complete outgoing exterior Dirichlet-to-Neumann map on that port with zero data on its remaining physical boundary; nE points toward the neck. Then the exact equations are

    q_C+T a=S b,
    (Lambda_E+T)b-S a=-q_p.                               (B2a)

Both are full complex equations in trace spaces; all transverse/azimuthal modes and all mode coupling in C and E are retained.

On H={v in H1(C):v=0 on physical chamber walls}, use

    h_T(v,v)=integral_C |grad v|^2 + <T trace(v),trace(v)>,
    ||v||E^2=h_T(v,v)+||v||L2(C)^2.

Traces lie in P with their zero-edge trace convention. Let nu_j be the complete chamber spectrum of h_T relative to L2, and

    delta=inf_j |(nu_j-k^2)/(nu_j+1)|.

If delta>0, the actual solution satisfies

    ||U|C||E <= sigma/delta ||b||P.                       (B2b)

The complete return operator b -> S trace(U|C) has norm at most sigma^2/delta from P to P*. If, in addition, a bound Co for (Lambda_E+T)^(-1):P*->P is available and Co sigma^2/delta<1, then

    ||U|C||E <= [sigma Co/(delta-Co sigma^2)] ||q_p||P*.   (B2c)

At delta=0, every chamber kernel vector z imposes <S b,trace(z)>=0; the chamber solution includes the full kernel. Its coefficients must also satisfy the second equation (B2a), and are not free sources. No bound Co or delta uniform over a realizing family is claimed.

## B3. Countertest of a uniform isolated chamber inverse

For any fixed below-cutoff circular neck, its k and L, there exists a smooth unknotted chamber family, with the port and a collar fixed, joining a chamber contained in a narrow cylinder to a chamber containing a ball of radius greater than pi/k. All can be accommodated as blind indentations of ball-like materials. Along such a family the lowest eigenvalue of h_T crosses k^2. Consequently the isolated Robin chamber inverse in B2 cannot be assumed uniformly bounded over this geometric class.

This is not a claim that the full exterior Dirichlet problem fails, that the fixed plane necessarily excites the kernel, or that all physical neck returns are impossible.

## First open arrow

For the surviving indented-material mechanism, construct or exclude an actual fixed-plane full coupled response meeting two separately adjusted complete zero walls with controlled chamber resonance and port forcing. B1--B3 do not close this arrow.
