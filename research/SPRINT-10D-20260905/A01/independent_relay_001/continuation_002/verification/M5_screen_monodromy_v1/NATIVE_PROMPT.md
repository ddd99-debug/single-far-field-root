Run_id: 20260908T132621Z_40d561c64ead. Statement: # Entire-wave increments from an outgoing Helmholtz branch

Fix k>0. Let H be a nonzero entire complex Helmholtz solution on R^3, so (Delta+k^2)H=0. Choose a unit vector nu, a>0, the closed oriented disk Sigma={y: y·nu=0, |y|<=a}, and its edge circle C={y: y·nu=0, |y|=a}. Set
    Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|),
    v_H(x)=integral_Sigma [H(y) partial_(nu_y)Phi_k(x,y)
                           -Phi_k(x,y) partial_nu H(y)] dS_y,
for x in R^3\Sigma.

Then v_H is a single-valued analytic Helmholtz solution on R^3\Sigma and is outgoing outside a ball containing Sigma. Its far field is
    F_H(theta)=(1/(4pi)) integral_Sigma
       [-ik(theta·nu)H(y)-partial_nu H(y)]exp(-ik theta·y)dS_y.
Its germs admit analytic continuation across every interior point of Sigma, with the continuation from the plus side to the minus side equal to v_H+H on the minus side.

For a unit vector e perpendicular to nu and 0<epsilon<a, take the closed meridian
    gamma(t)=(a+epsilon cos t)e+epsilon sin t nu, 0<=t<=2pi.
It avoids C, begins outside the disk, and crosses the disk once, from plus to minus. Analytic continuation of the initial germ of v_H along gamma returns the germ v_H+H at the same base point. Repetition or reversal gives the germs v_H+mH for every integer m. They are distinct since H is nonzero.

In particular take the unchanged original plane wave H=p_d=exp(ikx·d), for the original fixed k>0 and d in S^2. Only the m=0 returned branch is outgoing at infinity. Thus the coefficient of an entire incident plane wave is not invariant under analytic continuation around a compact singular edge: an outgoing branch can acquire exactly p_d. Likewise the initial total field p_d+v_(p_d) returns as (m+1)p_d+v_(p_d).

This is an exact auxiliary statement about analytic continuation of a compact-screen potential. Sigma is not an admissible bounded open smooth obstacle, no complete sound-soft obstacle boundary is imposed, and the nonzero-m branches do not preserve the original coefficient-one incident-plus-outgoing condition. No original physical equal-data pair or global uniqueness theorem is claimed.

. Proof:
# Exact screen-potential test of incoming-coefficient invariance

RH_MODE=RETHLAS_ONLY. This is a complete standalone auxiliary candidate developed after the finite-span trace proof. The original target is copied in ORIGINAL_STATEMENT.md and remains separate. The proposed global bridge being tested is that analytic continuation around compact singular sets preserves the incoming plane-wave coefficient. The construction below disproves that bridge for general outgoing Helmholtz branches; it does not disprove the original inverse-obstacle statement.

## Definitions and source boundary

Use the original real k>0, any nonzero entire solution H of (Delta+k^2)H=0, and the disk Sigma with fixed unit normal nu. "Entire" here means a classical Helmholtz solution on all real R^3. Such a solution is real analytic by elliptic analyticity; no complex-space growth assumption is needed. The normal derivative in the disk integral is the fixed directional derivative nu·grad_y, on both H and Phi_k.

An analytic-continuation germ is a germ of a real-analytic Helmholtz solution. Continuation along a real path means a finite chain of overlapping neighborhoods with analytic solutions agreeing on the overlaps. The initial v_H is single-valued on the slit domain R^3\Sigma. Its continued germs form a possibly multivalued solution on R^3\C. The disk is a branch cut; its edge C is the compact set excluded from the continuation paths.

The only paper-specific result used below is the following, stated in its full applicable form.

**Green representation, GR.** Let Omega_- be a bounded Lipschitz open subset of R^3 with connected exterior Omega_+=R^3\closure(Omega_-). Let u belong to H^1(Omega_-) intersect C^2(Omega_-) and solve (Delta+k^2)u=0 there, for real k>=0. With n pointing outward from Omega_- and Phi_k the outgoing fundamental solution, define
    S phi(x)=integral_(boundary Omega_-) Phi_k(x,y)phi(y)dS_y,
    D psi(x)=integral_(boundary Omega_-) partial_(n_y)Phi_k(x,y)psi(y)dS_y.
Then, with the interior trace gamma^-u and same outward normal derivative partial_n^-u,
    S(partial_n^-u)(x)-D(gamma^-u)(x)=u(x) in Omega_-,
    S(partial_n^-u)(x)-D(gamma^-u)(x)=0 in Omega_+.

Source: Chandler-Wilde, Graham, Langdon and Spence, *Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305; paper_id=doi:10.1017/S0962492912000037; theorem_id=Theorem 2.20, equation (2.47); arXiv id=not used. The local source is downloads/relay001/high_frequency_acoustic_scattering.pdf and .txt. Its Section 2.4 statement and proof, normal conventions and surrounding definitions were read. The proof applies Green's second formula (Theorem 2.19) directly for x outside, and removes a small ball about x and passes to its zero-radius limit for x inside. Here u=H is smooth on the closed upper half-ball, so all densities are classical smooth traces on each face and the integrals are ordinary face integrals; no global Sobolev assertion about a radiating plane wave is needed.

For completeness, the sign is also immediate from (Delta_y+k^2)Phi_k(x,y)=-delta_x: Green's identity gives
    integral_(boundary Omega) [H partial_n Phi_k-Phi_k partial_n H]
       =-H(x) for x in Omega, and 0 for x outside closure(Omega).
The small-sphere calculation uses Phi_k=1/(4pi|x-y|)+O(1), fixing the sign. Lipschitz Green representation permits the rim of a half-ball; it is not necessary to pretend that the rim is smooth.

The remaining assertions are proved by this identity and differentiation of compactly supported surface integrals. No open-screen jump theorem, source-audit opinion, or unproved monodromy rule is imported.

# lemma lem:outgoing-disk-potential

## statement
The integral v_H is analytic and solves Helmholtz at every x outside the closed disk. It satisfies the outgoing Sommerfeld condition outside a containing ball, has size O(1/|x|), and has the far field in the standalone statement.

## proof
On every compact subset disjoint from Sigma, the distance to Sigma is positive. H and its first derivatives are bounded on the fixed compact disk, while Phi_k and all needed x derivatives are smooth and analytic in x there. Differentiation under the finite surface integral is valid locally. Each kernel and its y-normal derivative solves Helmholtz in x away from y, so v_H solves Helmholtz. It is real analytic either by the locally uniform analytic kernel representation or by Helmholtz analyticity.

For x=r theta and bounded y, direct expansion gives uniformly in theta and y on Sigma
    Phi_k(r theta,y)=exp(ikr)/(4pi r) exp(-ik theta·y)+O(r^-2),
    partial_(nu_y)Phi_k(r theta,y)
        =exp(ikr)/(4pi r)(-ik theta·nu)exp(-ik theta·y)+O(r^-2).
The same expansions may be differentiated in r; the remainders and the derivatives after removing exp(ikr) have their usual inverse-power bounds because |r theta-y|=r-theta·y+O(r^-1) uniformly on a fixed bounded disk. Integrating gives v_H=exp(ikr)F_H(theta)/r+O(r^-2) with the stated F_H. It also gives (partial_r-ik)v_H=O(r^-2), uniformly, which is stronger than the three-dimensional Sommerfeld condition r(partial_r-ik)v_H tending to zero. This is an exact asymptotic argument, not a numerical truncation. ∎

# lemma lem:half-ball-identity

## statement
Let Omega={x:|x|<a, x·nu>0}, and let K be its curved hemispherical boundary. Define
    A_H(x)=integral_K [H(y)partial_(n_y)Phi_k(x,y)
                       -Phi_k(x,y)partial_n H(y)]dS_y,
where n is the outward spherical normal. Near any interior point of the flat disk, A_H is an analytic Helmholtz field in a full neighborhood, and
    v_H=A_H+H on the upper side,
    v_H=A_H on the lower side.

## proof
The boundary of Omega consists of K and Sigma, up to their measure-zero rim. On the disk the outward normal of Omega is -nu. Consequently the disk contribution to the boundary integral with the convention of GR is -v_H. GR, equivalently the final signed Green formula above, gives
    A_H(x)-v_H(x)=-H(x),   x in Omega,
    A_H(x)-v_H(x)=0,       x outside closure(Omega).
Fix an interior point of Sigma. It has positive distance from K. A sufficiently small ball about it is disjoint from K, has its upper half inside Omega and lower half outside closure(Omega), and carries an analytic A_H by the same compact-integral argument as before. The two formulas follow there.

In particular all one-sided derivatives of v_H are smooth up to this interior disk patch, and the jumps are exactly
    v_H^+-v_H^-=H,
    partial_nu v_H^+-partial_nu v_H^-=partial_nu H.
The local identities establish the derivatives and their signs directly; they do not assume global screen trace regularity at the edge C. ∎

# lemma lem:continuation-through-the-cut

## statement
The analytic continuation of v_H from the plus side through an interior disk point is v_H+H on the minus side. From minus to plus it is v_H-H. More generally a branch v_H+mH changes to v_H+(m+1)H for a plus-to-minus crossing and to v_H+(m-1)H for the reverse crossing.

## proof
In the full local ball of half-ball-identity, the plus-side function v_H equals A_H+H. That analytic expression continues across the disk, and on the minus side it equals v_H+H. Conversely the minus-side v_H equals A_H, which on the plus side is v_H-H. Since H is entire, adding mH commutes with these continuations, proving the general rule. These are identities on open neighborhoods and hence actual analytic continuations, not merely a jump in assigned boundary values. ∎

# lemma lem:meridian-monodromy

## statement
For the exact loop gamma(t) in the standalone statement, continuation adds H. Integer traversals give v_H+mH at the same base point, with distinct germs for distinct m.

## proof
Write x·nu for the signed height. Along gamma this is epsilon sin t. For 0<t<pi the path is on the plus side; for pi<t<2pi it is on the minus side. The only height-zero points are t=0, pi, 2pi. At the first and last, |gamma|=a+epsilon>a, outside the disk. At t=pi, gamma=(a-epsilon)e, an interior point of the disk because 0<epsilon<a.

Thus gamma avoids the edge C and crosses the branch cut precisely once, from plus to minus. Away from this crossing the initial expression v_H is single-valued and analytic. At the crossing, continuation-through-the-cut replaces it with v_H+H on the lower side; that expression then continues without another cut crossing to the same base point. This proves the claimed returned germ. Reversing the path subtracts H, and repeating either direction gives every integer increment.

If v_H+mH and v_H+lH had equal germs for distinct integers m,l, their difference (m-l)H would vanish on an open neighborhood. Analytic unique continuation on R^3 would force H=0, contrary to the hypothesis. Thus the germs are all distinct.

The base point (a+epsilon)e lies outside a ball of radius a+epsilon/2 containing the disk. Once the loop has returned, each displayed branch expression is analytic on the connected exterior of that ball and gives its continuation toward infinity. No homotopy classification of all paths is required for the explicit loop calculation. ∎

# lemma lem:plane-wave-increment-is-not-outgoing

## statement
For H=p_d=exp(ikx·d), v_H+m p_d is outgoing at infinity if and only if m=0. The total field p_d+v_H therefore changes its incident-plane coefficient to m+1 after the indicated m traversals.

## proof
The m=0 case is outgoing-disk-potential. For m!=0, choose the observation ray theta=-d. The exact plane wave obeys
    (partial_r-ik)p_d(r(-d))=-2ik exp(-ikr).
The outgoing term satisfies (partial_r-ik)v_H=O(r^-2). Hence
    r(partial_r-ik)(v_H+m p_d)(r(-d))
        =-2ik m r exp(-ikr)+O(r^-1),
whose magnitude does not tend to zero. Thus the Sommerfeld condition fails directly. Also |v_H+m p_d| is bounded below by |m|-O(1/r), unlike the O(1/r) size of an outgoing Helmholtz field.

Adding the single-valued entire p_d to the continuation result gives (m+1)p_d+v_H. The wave number and direction are exactly the original k,d; no rotation or scaling changes them. The argument works for every choice of disk normal. If nu·d=0, the single-layer term in v_H happens to vanish, but that simplification is not needed. ∎

# Exact countertest, scope and reproducibility

The tested bridge was: compact-loop analytic continuation of an outgoing Helmholtz branch cannot introduce an entire incident plane wave, so its incoming plane-wave coefficient is invariant. Taking H=p_d and traversing gamma once is an exact counterexample to that bridge. It is stronger than only observing that a square-root source can change an outgoing spherical wave to an incoming spherical wave: the increment here is the actual coefficient-one plane wave.

The construction does not assert that every continued branch is physical for the original incidence. Indeed the preceding lemma proves that it is not. The disk has an edge and is not the boundary of a bounded open C-infinity one-sided obstacle; no homogeneous Dirichlet condition has been proved on any complete admissible obstacle boundary. This explicit failure of the physical admissibility requirements prevents any promotion to original alternative B.

To reproduce, evaluate Green representation on the upper half-ball with disk normal -nu, separate the hemispherical and disk integrals, and follow the signs at the single crossing of the exact meridian. All identities are symbolic. The local source statement and proof are identified above. There is no numerical residual, approximation of the disk, or infinite-series convergence assumption in the construction.

The first still-unproved physical extension is whether a suitable branch construction admits the complete smooth Dirichlet obstacle boundaries and original outgoing normalization required for an actual pair. The current construction supplies neither. No finite-dimensionality of the original physical zero-extension family follows from it.

# theorem thm:outgoing-branch-entire-monodromy

## statement
# Entire-wave increments from an outgoing Helmholtz branch

Fix k>0. Let H be a nonzero entire complex Helmholtz solution on R^3, so (Delta+k^2)H=0. Choose a unit vector nu, a>0, the closed oriented disk Sigma={y: y·nu=0, |y|<=a}, and its edge circle C={y: y·nu=0, |y|=a}. Set
    Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|),
    v_H(x)=integral_Sigma [H(y) partial_(nu_y)Phi_k(x,y)
                           -Phi_k(x,y) partial_nu H(y)] dS_y,
for x in R^3\Sigma.

Then v_H is a single-valued analytic Helmholtz solution on R^3\Sigma and is outgoing outside a ball containing Sigma. Its far field is
    F_H(theta)=(1/(4pi)) integral_Sigma
       [-ik(theta·nu)H(y)-partial_nu H(y)]exp(-ik theta·y)dS_y.
Its germs admit analytic continuation across every interior point of Sigma, with the continuation from the plus side to the minus side equal to v_H+H on the minus side.

For a unit vector e perpendicular to nu and 0<epsilon<a, take the closed meridian
    gamma(t)=(a+epsilon cos t)e+epsilon sin t nu, 0<=t<=2pi.
It avoids C, begins outside the disk, and crosses the disk once, from plus to minus. Analytic continuation of the initial germ of v_H along gamma returns the germ v_H+H at the same base point. Repetition or reversal gives the germs v_H+mH for every integer m. They are distinct since H is nonzero.

In particular take the unchanged original plane wave H=p_d=exp(ikx·d), for the original fixed k>0 and d in S^2. Only the m=0 returned branch is outgoing at infinity. Thus the coefficient of an entire incident plane wave is not invariant under analytic continuation around a compact singular edge: an outgoing branch can acquire exactly p_d. Likewise the initial total field p_d+v_(p_d) returns as (m+1)p_d+v_(p_d).

This is an exact auxiliary statement about analytic continuation of a compact-screen potential. Sigma is not an admissible bounded open smooth obstacle, no complete sound-soft obstacle boundary is imposed, and the nonzero-m branches do not preserve the original coefficient-one incident-plus-outgoing condition. No original physical equal-data pair or global uniqueness theorem is claimed.

## proof
Outgoing-disk-potential proves the Helmholtz, radiation and far-field claims on the slit domain. Half-ball-identity and continuation-through-the-cut establish the exact continuation across every interior disk point. Meridian-monodromy computes the returned germs and their distinctness. Plane-wave-increment-is-not-outgoing proves the original-plane specialization and the failure of the proposed incoming-coefficient invariant. The explicitly stated physical limitations remain part of the theorem. ∎



Use AGENTS.md to verify the above proof for the statement.