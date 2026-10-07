# R4 independent hostile test: nonlinear matched-prefix bound

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Author-side independent derivation, no verifier call. All fields retain the original fixed k>0, d in S2 and coefficient-one traveling plane p=exp(ik x dot d). The original target remains unresolved.

## Exact selected statement

Let D_j=A_j union C, j=1,2, be a hypothetical distinct original same-data pair in C084's one-active-filled-component form. In particular K is its active compact filled component, all material in K is retained in A_j, closure(C) is separated from K, and

    E = R3 minus (K union closure(C))

is the connected unbounded common fluid. Choose j with the fixed bounded open set Omega=int(K) intersect G_j nonempty. Let m be the complex dimension of the COMPLETE weak Dirichlet eigenspace

    E_k(Omega)={v in H_0^1(Omega;C): (Delta+k^2)v=0 weakly}.

Take an actual sufficiently small outward normal thickening C^delta of the original C, supported in a tubular collar disjoint from K. Equivalently use the explicitly constructed ambient collar diffeomorphism Psi_delta below, with C^delta=Psi_delta(C) and Psi_delta identity near K. If C is empty take C^delta empty and Psi_delta the identity.

Let P_l=B_{a_l}(z_l), l=1,...,N, be balls whose closures are pairwise disjoint and are disjoint from K union closure(C^delta). Assume k a_l<pi. Let C_0,...,C_N be common material sets with closure(C_n) contained in closure(C^delta), and suppose every

    D_{j,n}=A_j union C_n union P_1 union ... union P_n

is original-admissible, and for every n=0,...,N the pair D_{1,n},D_{2,n} has equal full complex far fields for the original p. C_0=C is the natural baseline, but the proof also allows any matched C_0 inside the same envelope. The C_n need not be nested, related by a path, small in a function norm, or the same for different n.

Let U_{j,n} be these COMPLETE actual total fields. Then, for the fixed chosen j,

    U_{j,0}|Omega, conjugate(U_{j,0})|Omega, ...,
    U_{j,N}|Omega, conjugate(U_{j,N})|Omega

are 2(N+1) complex-linearly independent elements of E_k(Omega). Consequently

    2(N+1) <= m.

No assertion that the new filled union equals the original K is a hypothesis or a proof step. No physical field is evaluated in its own solid. The extension through the last ball is an explicitly identified combination of EARLIER actual fields, all defined there.

## 1. What the small normal envelope must mean

Since the complete original boundary of C is compact smooth, it has a common tubular collar parameterized by y+s nu_C(y), |s|<epsilon, with disjoint charts patched through the global normal coordinate. Choose this collar disjoint from K. Let chi(s) be a smooth function supported in (-epsilon,epsilon), equal to one near zero. For positive delta sufficiently small that 1+delta chi'(s)>0, put

    f_delta(s)=s+delta chi(s),
    Psi_delta(y+s nu_C(y))=y+f_delta(s)nu_C(y),

and set Psi_delta equal to the identity outside the collar. This is a smooth ambient diffeomorphism, since f_delta is strictly increasing and is the identity at the collar ends. It sends the negative signed-normal side to s<delta, hence maps the whole C onto its outward normal thickening C^delta. It is the identity on a neighborhood of K and at infinity.

Therefore, EXACTLY,

    Psi_delta(E)=R3 minus (K union closure(C^delta))=:T_delta,
    Psi_delta(G_j)=R3 minus (closure(A_j) union closure(C^delta)).

Both sets are connected. This supplies the common-exterior connectivity needed below as well as the separate safe-exterior connectivity in the proposed proof. Merely quoting the separate connectivity without explaining common access would leave a missing proof line. For the specified genuine normal thickening it is supplied by this explicit map; no new hypothesis about regularity of K is added.

## 2. Removing all the balls preserves safe connectivity

If a closed ball is compactly contained in a connected open subset of R3, deleting that ball preserves path connectedness. To prove this, choose a slightly larger concentric sphere still in the open set. For any path with endpoints outside that larger sphere, replace its portion between its first and last contacts with the larger sphere by an arc on the sphere. If an endpoint lies in the intervening annulus, first join it radially to the larger sphere. All replacement paths stay outside the deleted ball and inside the original open set. An arbitrary continuous path exists because connected open subsets of R3 are path connected.

For finitely many positively separated balls one can choose the larger spheres mutually disjoint, and repeat these replacements. In particular

    T=R3 minus (K union closure(C^delta) union all closure(P_l))

is connected, and for each j so is

    H_j=R3 minus (closure(A_j) union closure(C^delta)
                  union all closure(P_l)).

Every ball is compactly contained in the preceding open set by the stated positive separations. The same proof works if the original sets have arbitrary handles or multiple material components. T and H_j are safe comparison sets, not zero-wall chambers and not domains on which a compact source difference is assumed homogeneous through old material.

## 3. The fixed Omega has its whole zero trace at EVERY matched prefix

For each n let E_n be the unbounded common exterior of D_{1,n},D_{2,n}. Every point of T avoids A_1,A_2, every C_n, and every ball present at stage n. Since T is connected and contains the far region, T is contained in E_n. Equal far fields and Rellich/continuation give U_{1,n}=U_{2,n} on E_n and therefore on T.

There is a neighborhood of K disjoint from closure(C^delta) and all the balls, because finitely many compact positive separations are imposed. On that neighborhood the original and stage-n physical materials are exactly A_j. Thus Omega is a true fluid subset for every U_{j,n}, and these fields solve homogeneous Helmholtz on it.

Take x in boundary(Omega). Since Omega lies in K, x lies in K. If x is on the own wall boundary(A_j), U_{j,n} has actual zero trace there. Otherwise x belongs to the open G_j near K. A boundary point of Omega lying in G_j cannot belong to int(K), since the intersection of these two open sets is Omega. Hence x belongs to boundary(K). The boundary of the filled hull lies in closure(A_1) union closure(A_2). Because x is in G_j and on boundary(K), it lies on the OTHER material boundary, rather than inside that other material.

By the definition of boundary(K), there are points outside K approaching x. In the chosen neighborhood of K those points also avoid C^delta and every ball, hence lie in T subset E_n. From equality on T, actual smooth one-sided continuity of the OTHER field and its zero whole original wall trace give U_{j,n}(x)=0. This is precisely the transfer required at every foreign part of the boundary of Omega. It includes boundary accumulation points and uses no finite partition or transversality of original wall intersections. Hidden common-fluid components are retained in Omega with their actual fields; no equality inside them was assumed.

The own-wall zero extension of U_{j,n} is locally Lipschitz on a fixed neighborhood of K, by smooth original-wall regularity. Compactness gives a finite bound L_n for this fixed field; no uniform-in-n estimate is needed. The whole boundary-zero fact now gives

    |U_{j,n}(x)| <= L_n dist(x,boundary(Omega)), x in Omega.

Use a Lipschitz cutoff vanishing where boundary distance is at most epsilon and equal to one at distance at least 2epsilon. Its gradient is at most 2/epsilon. Both gradient-error terms are bounded on the shrinking interior boundary layer, and the layer's measure tends to zero. This proves convergence in H1 to U_{j,n}|Omega by functions supported compactly in Omega; interior mollification gives H_0^1 membership. The PDE then holds weakly. Complex conjugation preserves it because k is real. Hence all 2(N+1) displayed functions belong to E_k(Omega).

Finite dimensionality of this complete eigenspace follows from compact embedding: extend H_0^1(Omega) by zero to a fixed surrounding cube. An L2-normalized eigenfunction has H1 norm squared 1+k^2. An infinite orthonormal eigenfamily would therefore contradict the compact H1-to-L2 embedding of the cube. No regularity of boundary(Omega) or spectral multiplicity bound is assumed.

## 4. Continue any relation only on the safe TRUE domain

Fix j and suppress that index. Suppose, for complex scalars alpha_n,beta_n,

    sum_(n=0)^N [alpha_n U_n + beta_n conjugate(U_n)]=0 on Omega.

Every field in this relation is a genuine homogeneous Helmholtz field on H_j: H_j avoids its own A_j, its own C_n, and every ball it contains. Omega is a nonempty open subset of H_j. Constant-coefficient analyticity and connectedness of H_j therefore continue the relation throughout H_j. No outgoing condition on this mixed combination is asserted or needed.

## 5. Peel the largest nonzero stage using its PRIVATE nonresonant ball

Let r>=1 be the largest stage with a potentially nonzero coefficient pair. Put

    F_r=alpha_r U_r+beta_r conjugate(U_r),
    Q_r=-sum_(n<r)[alpha_n U_n+beta_n conjugate(U_n)].

Each earlier physical exterior contains a neighborhood of the COMPLETE closed ball P_r: this ball is outside A_j and the full envelope containing every C_n, and it is positively separated from all earlier balls. Thus Q_r is an actual smooth homogeneous Helmholtz solution on a neighborhood of closure(P_r), formed entirely from earlier true-domain fields.

On an exterior collar of P_r, which is a subset of H_j because all balls and the envelope are separated, the continued relation gives Q_r=F_r. The whole actual stage-r trace U_r=0 on boundary(P_r), and likewise its conjugate, imply Q_r=0 on that WHOLE sphere. The Dirichlet interior problem on P_r is nonresonant, since k a_r<pi, so Q_r=0 throughout P_r.

For an elementary verification of this last fact, write w(s,theta)=s Q_r(z_r+s theta). It vanishes at s=0 and s=a_r. The radial identity gives

    integral_(P_r) |grad Q_r|^2
      >= integral_(S2) integral_0^a |partial_s(s Q_r)|^2 ds dtheta
      >= (pi/a_r)^2 integral_(P_r) |Q_r|^2.

The first equality behind the radial bound follows by integrating the cross term in |partial_s(sQ_r)|^2, whose endpoint term s|Q_r|^2 vanishes. The second bound is the one-dimensional Dirichlet Poincare inequality. Green's identity for the homogeneous zero-trace Q_r gives the same gradient integral equal to k^2 times its L2 norm. Strict k^2<(pi/a_r)^2 forces Q_r=0.

Since Q_r solves the PDE on a neighborhood of the closed ball, its interior zero open set implies zero also in an exterior collar by analytic continuation. Therefore F_r is zero on that collar. F_r itself is a homogeneous Helmholtz field in its entire TRUE connected stage-r exterior G_{j,r}; continuation gives F_r=0 throughout that exterior.

This step does not assign U_r a value inside P_r. It uses Q_r as an explicit extension, and equality on an OPEN exterior collar transfers all Cauchy data automatically. Dirichlet-only gluing is never invoked.

## 6. Traveling-plane infinity kills the two coefficients separately

In the true stage-r exterior,

    U_r(x)=exp(ik d dot x)+O(1/|x|),
    conjugate(U_r(x))=exp(-ik d dot x)+O(1/|x|).

From F_r=0, take x=t d+R e with e perpendicular to d and R tending to infinity, for each fixed real t. The bounded obstacle misses these points for large R. One obtains

    alpha_r exp(ikt)+beta_r exp(-ikt)=0 for every real t.

At t=0 and t=pi/(2k) the two equations give alpha_r=beta_r=0. This uses the actual coefficient-one traveling plane, not a standing wave, a freely chosen incidence or a homogeneous outgoing total field.

Repeat the argument for r=N,N-1,...,1. Once these pairs vanish, the remaining relation alpha_0 U_0+beta_0 conjugate(U_0)=0 on Omega continues directly in the true connected G_{j,0}. The same plane argument gives alpha_0=beta_0=0. All 2(N+1) functions are independent, proving the stated bound.

## 7. Hostile tests and limits of the result

- Interior nonresonance is load-bearing. At a=pi/k, j_0(k|x-z|) is a nonzero smooth Helmholtz function with zero whole sphere trace. The specific implication 'Q has zero sphere trace, therefore Q=0 inside' fails exactly there. This is an auxiliary local test, not a physical matched-prefix counterexample.
- Excluding every new ball from the entire repair envelope is load-bearing. With a single actual obstacle A, let C_0=P_1 and C_1 empty. Then A union C_0 and A union C_1 union P_1 are the SAME physical obstacle with the SAME actual field. The two stage fields cannot be independent. The specified envelope-exclusion hypothesis forbids this relabeling, since P_1 would already lie in the envelope containing C_0.
- No conjugate-radiation shortcut is used: conjugate(U_n) is not outgoing. Only the scattered field in U_n is outgoing; analytic continuation works for every homogeneous combination, and the two plane phases separate at infinity.
- Different matching at each prefix need not share a far field across n. The proof uses equality ONLY between j=1 and j=2 at each fixed n to obtain the chamber restriction.
- No regularity of the new filled hull is required. The safe T proves the needed old-boundary access even if the repaired background creates additional hidden fluid elsewhere.
- The bound does not imply that a first hypothetical matched pair is impossible. It prohibits a sufficiently long sequence of exact matched repairs with the stated fixed active geometry, fixed envelope and cumulative private balls. Existence of those repairs is NOT a consequence of the original same-data premise.

## Source grounding and reproducibility

The exact native theorem search for this successive-ball independence mechanism returned only distinct-incidence elastic-wave independence and Steklov multiplicity results. They were off-target and are not imported. The entire argument above is direct, using the carried C084/B4 original-field regularity, Rellich and continuation. Reproduce by checking the collar map, inclusion T subset E_n, whole boundary-zero transfer, private-ball domain membership, nonresonance energy estimate and two plane phases. No numerical computation or verifier verdict is asserted.
