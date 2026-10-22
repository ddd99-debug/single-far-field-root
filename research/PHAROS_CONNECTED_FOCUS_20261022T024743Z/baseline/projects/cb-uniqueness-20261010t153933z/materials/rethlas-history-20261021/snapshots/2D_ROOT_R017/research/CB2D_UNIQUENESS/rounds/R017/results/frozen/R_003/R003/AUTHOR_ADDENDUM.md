# R003 new author calculation — the single-obstacle translation commutator

2026-10-21, after the immutable FIRST_REPORT freeze at 09:10:00.8359517 UTC. **AUTHOR_RESEARCH; not independently accepted by R003.** This is an additional diagnostic, not a repair needed by MAIN002 or P002, not a second material, and not an original counterpair or uniqueness proof. It uses the same original physical p; there is no auxiliary physical solve.

## Statement and hypotheses

Let D be ANY one original legal nonempty smooth Jordan material. Fix the original k,d and coefficient-one p. Write U=p+s, q=partial_nu U, full far field F, and W=U in G_D, W=0 in D. Thus W belongs to H1_loc, is continuous across Gamma, and L W=q delta_Gamma for L=Delta+k^2.

Put alpha=(Re q,Im q), W_vec=(Re W,Im W), and for any fixed real translation h define

    M(h)_ij=integral_Gamma alpha_i(x)W_vec,j(x+h) ds_x,
    N(h)=M(h)-M(-h)^T,
    delta_h=k d.h,
    P=integral_S1 |F|^2.

Define the two scalar combinations of the real matrix N by

    B_N=N11+N22+i(N12-N21),
    A_N=N11-N22+i(N12+N21).

The proposed exact identities are

    B_N(h)=i/(4pi) [exp(i delta_h)P
                      -integral exp(ik theta.h)|F(theta)|^2 dtheta],
    A_N(h)=-2i sin(delta_h)F(-d).                         (A3.1)

There is NO second wall, no strict-nesting assumption, no complete-kernel dimension assumption and no smallness restriction on h in this statement. For h=te perpendicular to d, it says

    N(te)=(1/(8pi)) [[S(t),C(t)],[-C(t),S(t)]],
    S(t)=integral sin(kt theta.e)|F|^2,
    C(t)=integral[1-cos(kt theta.e)]|F|^2.                (A3.2)

It therefore identifies the inner-side expression of MAIN002 (3.4) as an identity already forced by one actual obstacle, rather than an extra condition that singles out a matched second obstacle. This interpretation does not say that the outer-wall relation is sufficient for matching.

## Proof with complete source and cap terms

Let W_h(x)=W(x+h). The shifted source is q(x+h)delta_(Gamma-h). Choose a physical circle C_R enclosing closure(D) and closure(D-h), with a collar on which both W and W_h are smooth homogeneous fields. H1 Green duality on B_R, or smoothing the source equations before passing to the limit in their H^(-1)/H1 pairings, gives

    integral_Gamma conjugate(q(x))W(x+h) ds_x
      -integral_Gamma q(y)conjugate(W(y-h)) ds_y
       =integral_C_R [U(x+h)partial_r conjugate(U(x))
                      -conjugate(U(x))partial_r U(x+h)] ds. (A3.3)

The left side is B_N. Source crossings require no exclusion: the H1 zero extensions have zero value on their source walls, and both source pairings are retained. Likewise the bilinear identity is

    integral_Gamma q(x)W(x+h) ds_x
      -integral_Gamma q(y)W(y-h) ds_y
       =integral_C_R [U(x+h)partial_r U(x)
                             -U(x)partial_r U(x+h)] ds. (A3.4)

Its left side is A_N. These equations are mathematical source identities for the actual zero extension, not a physical continuation into the material.

Outside a sufficiently large circle define

    z_h(x)=U(x+h)-exp(i delta_h)U(x).

This is a derived outgoing field: its two incident parts cancel exactly. Its complete far field is

    H_h(theta)=[exp(ik theta.h)-exp(i delta_h)]F(theta).

In particular H_h(d)=0 and H_h(-d)=-2i sin(delta_h)F(-d). No outgoing assertion is made for U itself. For any R enclosing D, the total self-flux is zero,

    integral_C_R [U partial_r conjugate(U)-conjugate(U)partial_r U]=0,

because the real-coefficient Green identity in B_R\closure(D) has zero material-wall contribution. In (A3.3) substitute U(.+h)=exp(i delta_h)U+z_h. The self-flux part vanishes exactly. The remaining large-circle limit, with the original normalization, is

    H_h(d)-i/(4pi) integral H_h conjugate(F).

The forward evaluation is the incident-plane part of the cap. The second term is the full outgoing cross-flux. Its coefficient follows from |exp(i pi/4)/sqrt(8pi k)|^2=1/(8pi k). Substitution of H_h gives the first identity in (A3.1), with the stated sign.

In (A3.4) the self-bilinear term is identically zero, without integration. The remaining outgoing-outgoing bilinear Wronskian has zero limit. The plane contribution is H_h(-d): the exact far-field representation on C_R is

    H_h(theta)=integral_C_R[-ik(theta.n)z_h-partial_n z_h]
                                           exp(-ik theta.x) ds,

which at theta=-d is integral(z_h partial_n p-p partial_n z_h). This proves the second identity in (A3.1). Finally solve the four real equations for N at delta_h=0 to obtain (A3.2).

No source/normal nonvanishing assumption was used. F is nonzero for an original material because a zero F would make s=0 and force p=0 on its nonempty Dirichlet wall. Thus C(t)>0 for t nonzero: F is nonzero on an angular open arc, whereas the zeros of 1-cos(kt theta.e) cannot contain such an arc.

## Consistency check and scope

The self-source forcing of G(h)=integral_Gamma conjugate(q(x))W(x+h) cancels exactly with that of conjugate(G(-h)). Their difference is a homogeneous Helmholtz distribution in h. This is consistent with the entire right side of (A3.1). It does NOT contradict P001's nonzero cross-wall contact forcing: B0 uses q_Omega on a different wall and is not this antisymmetrized self-correlation.

At an actual matched pair with |h| below its separation, MAIN002's already-reviewed weak equation identifies M_Sigma(h) with N(h). The addendum explains why its inner skew value already carries the one-obstacle radiation. It does not prove the existence of that second zero wall, determine the full kernel, or imply that arbitrary hypothetical source data satisfy the original source equation.

The first unpaid step of any exclusion based on (A3.2) is still an independent reason why the fixed second zero wall or its complete kernel cannot realize the outer relation while retaining (A3.3). No such reason is supplied here. This new proof must receive a separate nonauthor check before promotion. It cannot be counted as R003 independently accepting its own contribution.

Reproduction is symbolic: retain both shifted source terms in (A3.3)–(A3.4), substitute the exact translation phase, compute the full cap limits and solve the four real equations. No numerical execution, new source, changed incidence, literature theorem or service verification is involved.
