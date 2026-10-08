# D2/002 — original-plane test, paired return, and D007 radii

AUTHOR_RESEARCH. Uses the COMPLETE operator and exact weighted spaces of D2_001. This is not an independent review. All estimates here use the actual same p on both backgrounds. Constants may depend on both complete fixed backgrounds and are NOT assumed proportional to the residual ||F_1-F_2||.

## 1. The actual right side and the correct size of the inverse estimate

Retain y_i=-r_i d-b_i xi, r_i=R+ih, h=pi/k. Write

    B_N=sum_i b_i, S_N=sum_i b_i/r_i²,
    a_i=kb_i, C_p=sqrt(4pi(1+2a_*²/3)).

The exact rephased weighted right side is

    g_j,i(xi)=sqrt(b_i) exp(-ikR) exp(-ia_i xi·d)
                    +(-1)^i sqrt(b_i) s_j(y_i(xi)).       (1.1)

The scattering term is the COMPLETE old response s_j, not an assigned l² forcing. Far-field representation on a fixed enclosing sphere, with sphere-variable derivatives paying b_i partial_x, gives

    ||s_j(y_i(.))||_Y<=C_j,src/r_i.

Thus, if P_N²=sum_i b_i ||exp(-ia_i xi·d)||_Y²,

    sqrt(4pi B_N)<=P_N<=C_p sqrt(B_N),
    | ||g_j||_l²Y-P_N |<=C_j,src sqrt(S_N),
    ||v_j||_l²X<=c^(-1)(C_p sqrt(B_N)+C_j,src sqrt(S_N)). (1.2)

The first inequality uses Y>=L² and the H¹ calculation in D2_001. The middle inequality is the reverse triangle inequality; it states the actual forcing size, not just an upper bound on arbitrary data.

For equal radii b_i=b, divide both v and g by sqrt(b). With q_j,i=(-1)^i U_j(y_i), sigma_N=sum_i r_i^(-2)<=1/(hR),

    | ||q_j||-sqrt(N)||exp(-ikb xi·d)||_Y |
       <=C_j,src sqrt(sigma_N),
    ||tau_j||_l²X<=c^(-1)(C_p sqrt(N)+C_j,src/sqrt(hR)). (1.3)

Uniform inverse means O(sqrt(N)) density control in this norm. It does not give an N-uniform total density norm, equal charges, a useful per-cell amplitude, or a prescribed sum of charges. A lower bound obtained solely from boundedness of A is only of order sqrt(N)/(1+beta log N). Neither bound identifies the actual amplitude profile.

## 2. The exact two-background resolvent identity

The free kernels and sphere diagonals are IDENTICAL in the two problems, so A_1-A_2=B_1-B_2. Set W=U_1-U_2=s_1-s_2 on common remote fluid, and let C_W be its actual far derivative bound. The difference of background kernels is the actual R_1-R_2. The proof of D2_001 section 6 gives a finite C_12 for that difference (C_1+C_2 is a permissible majorant). Then

    ||g_1-g_2||<=C_W sqrt(S_N),
    ||A_1-A_2||<=C_12 S_N,
    v_1-v_2=A_1^(-1){g_1-g_2-(B_1-B_2)v_2}.            (2.1)

Consequently

    ||v_1-v_2||
      <= c^(-1) C_W sqrt(S_N)
        +c^(-2) C_12 S_N(C_p sqrt(B_N)+C_2,src sqrt(S_N)). (2.2)

In equal-radius unweighted variables this is

    ||tau_1-tau_2||
      <= c^(-1) C_W sqrt(sigma_N)
        +c^(-2)b C_12 sigma_N(C_p sqrt(N)+C_2,src sqrt(sigma_N)).

The term (B_1-B_2)v_2 is NOT optional. Equality of one original-plane far field would not, by itself, identify the two full Green kernels for all auxiliary sources. Conversely our upper bound does not show that this term is actually large. It records the full paid estimate and the missing cancellation rather than inventing a hostile arbitrary matrix.

## 3. D007's variable positive radii pass the weighted inverse test

For b_i=m r_i/N, with m>0, the exact quantities are

    B_N=m[R+h(N+1)/2],
    b_max/h=m(1+R/(Nh)),
    S_N=(m/N)sum_i 1/(R+ih)
          <=m/(Nh) log(1+Nh/R).                        (3.1)

Fix 0<m<beta_* from D2_001 and fixed R>=R_*. Every integer

    N>=mR/[h(beta_*-m)]

satisfies the radius/spacing assumption, so the same complete weighted inverse is valid for arbitrarily large finite N. No lower bound on b_min/b_max is needed for the proof. Undoing W for a fixed finite N is legitimate because all radii are positive; an unweighted uniform inverse is NOT obtained from that conjugation as b_min tends to zero.

The exact forcing norm is of order sqrt(B_N), hence of order sqrt(N) for fixed m,R,h as N grows. Formula (2.2) even gives ||v_1-v_2||->0 for this family: its two leading upper bounds are of orders sqrt(log N/N) and log N/sqrt(N), with fixed actual constants. This fact concerns weighted surface densities ONLY. It is not a smallness statement about the complete far-field pair output, whose operator norm also changes.

For example the elementary local-output bound on a fixed compact fluid observation region K, separated from all the remote balls, is

    ||U_j,N-U_j||_K <= C_j,K sqrt(S_N)||v_j||
       <= C_j,K c^(-1)(C_p sqrt(B_N S_N)+C_j,src S_N).   (3.2)

Here the norm may include any fixed finite x derivatives on K; the far-source Green estimate is C/r_i in that genuine fluid region. The exact product satisfies

    B_N S_N <= m²[R/(Nh)+(N+1)/(2N)] log(1+Nh/R).       (3.3)

This upper bound grows logarithmically for fixed m,R. It is not an actual growth lower bound. In particular these estimates do not provide a count-uniform small local change or prescribed attenuation. Total radius and support also grow; no finite admissible endpoint is extracted from this limit.

## 4. Entire angular pair output: exact formula, no automatic contraction

In the stated exp(ikr)/(4pi r) normalization, the complete Green far field is U_j(y;-theta), by bilinear mixed reciprocity on the SAME old background. Thus define the exact operator

    (Q_j v)(theta)=sum_i (-1)^i sqrt(b_i)
            integral_S² U_j(y_i(eta);-theta) v_i(eta)dS_eta.

Every theta and every density harmonic is retained. Then

    F_j,N=F_j-Q_j v_j,
    F_N=F-(Q_1(v_1-v_2)+(Q_1-Q_2)v_2), F=F_1-F_2.    (4.1)

The basic L²(S²_theta) operator estimates are

    ||Q_j||<=C_free sqrt(B_N)+C_j,far sqrt(S_N),
    ||Q_1-Q_2||<=C_12,far sqrt(S_N).                   (4.2)

For the free plane part, the pulled-back eta H^(1/2) norm is uniformly bounded because kb_i<=a_*. Apply Cauchy-Schwarz in the sequence. For the difference part, the common free plane cancels exactly, and both remaining actual scattered direction families are O(1/r_i), with eta derivatives paying kb_i. Integrating over all theta gives (4.2). These are L² output bounds, not an angular truncation or a uniform high-angular-derivative assertion.

Combining (4.1), (4.2) and (2.2) does not give F_N=(1-m)F+small. Even though (2.2) tends to zero in the D007 family, the factor sqrt(B_N) in (4.2) offsets this conclusion. Terms involving sqrt(B_N S_N) and B_N S_N remain. A better source-specific estimate may exploit cancellations; none is established by the inverse theorem.

D006_ERRATUM001 has been read. Its repaired vector remainder is O_L2(r^(-2)), also C0; C^q angular norms instead cost (1+r)^q/r². This file uses only the L² claim when mentioning D006/D007. Fixed-centre higher angular estimates may depend on that centre. No earlier acceptance is inherited.

## 5. Actual source countertest: isolated full-sphere charges are not a uniform approximation

This is an additional hostile calculation on the equal-radius geometry, retaining every sphere harmonic and the complete old-background input. It refutes only the isolated-loading approximation for large N, not the uniform inverse.

Let a=kb be fixed and sufficiently small within D2_001's regime. On one sphere define the EXACT complete free-space plane density

    phi_a=S_a^(-1)[exp(-ia xi·d)].                     (5.1)

The inverse exists by (5.1) of D2_001 and the adjoint argument. Also ||phi_a-1||_X=O(a): the real kernel difference is O(a²), while

    sin(ar)/r = a integral_0^1 cos(tar)dt

gives an O(a) trace-operator bound for the imaginary kernel using its first surface derivatives and D2_001 (2.1). The right side differs from 1 by O(a) in Y. The inverse bound therefore proves the asserted density estimate on all harmonics. In particular

    M_-=integral exp(-ia eta·d)phi_a(eta)dS_eta,
    M_+=integral exp(+ia eta·d)phi_a(eta)dS_eta

both equal 4pi+O(a). Further reducing the fixed positive beta if needed ensures Re M_±>=2pi and sin(a)/a>=1/2. This is a small-radius choice, independent of N; there is still no beta log N condition.

For the constant sequence z_i=exp(-ikR)phi_a, the exact leading cross operator of D2_001 acts as

    (Lz)_i=exp(-ikR) beta/(4pi)
       [exp(+ia xi·d) H_(i-1) M_- + exp(-ia xi·d) H_(N-i) M_+]. (5.2)

Pair with the legitimate constant test 1 (whose X norm is sqrt(4pi)) and multiply by exp(ikR). Its real part is at least

    pi beta [H_(i-1)+H_(N-i)].

For all middle indices N/3<=i<=2N/3 this is bounded below by a positive constant times beta log N for large N. Therefore

    ||Lz||_l²Y >= c_0 beta sqrt(N) log N.              (5.3)

Now use the ACTUAL isolated old-background sphere densities. For each i solve, on its full sphere,

    (S_a+b R_j,ii) z_iso,j,i=(-1)^i U_j(y_i(.)).      (5.4)

This is precisely the rephased density when just that single sphere is installed on background D_j. It includes the original plane, all old scattering, and the old-wall reaction to this sphere. The uniform diagonal coercivity and the complete far bounds give

    ||z_iso,j,i-exp(-ikR)phi_a||_X<=C_j/r_i,
    ||z_iso,j-z||_l²X<=C_j/sqrt(hR).                  (5.5)

Let A_j^eq denote the rephased UNweighted full matrix in the equal-radius case (identical entries to A_j). Its exact residual on these isolated densities is

    Res_j=A_j^eq z_iso,j-q_j,

where q_j is the actual forcing in (1.3). The diagonal equations (5.4) are exactly satisfied. The free cross part equals L+E_off, and the background off-diagonal part has its uniform bound. The norm of the cross operator is O(1+beta log N), while the norm of z is O(sqrt(N)). Equations (5.3)-(5.5) and the reverse triangle inequality therefore give

    ||Res_j||_l²Y
       >= c_0 beta sqrt(N) log N
          -C_j sqrt(N)-C_j(1+beta log N)/sqrt(hR).     (5.6)

All constants are fixed after b,R,k,D_j are fixed. Since ||q_j|| is comparable to sqrt(N), this residual-to-forcing ratio diverges as N grows. Thus the exact isolated ONE-sphere physical densities, not just a monopole truncation, fail as a count-uniform approximate solution of the full actual array. It would be false to substitute their charges into D006/D007 solely because the many-body inverse is bounded.

Equation (5.6) does not identify the new solved densities or prove their attenuation rate. The full inverse may reorganize them nonlocally; that is the remaining source calculation. The estimate is a concrete physical failure of one proposed approximation, not a fabricated arbitrary-matrix counterexample.

## 6. Mechanism boundary

The forward inverse question and its natural weighted extension have an author proof. The actual source test preserves the two full responses and exposes the unestimated output cancellation. The single first unpaid physical arrow remains: quantify the FULL original-plane pair response Q_1v_1-Q_2v_2 sufficiently to prove a useful finite residual contraction with its complete error. M is studying that interface; this leaf does not claim to settle it.

Every finite array remains disconnected from its background. Common exposed sphere walls bar its use as a distinct exact whole-CB same-data endpoint even after attachments that leave those walls exposed. No connected realization, bounded-support limit, all-CB conclusion or terminal state is claimed.
