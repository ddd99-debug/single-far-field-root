# Comparison chambers and a phase-period obstruction

Status: PROVED-IN-DRAFT under the explicit field hypotheses below, and CONDITIONAL as a connection to the original scattering problem. There is no accepted fact dependency: the phase lemma's two submission calls returned tool errors. This document is an exploratory continuation of that same candidate, not a verified corollary.

## Exact hypotheses

Let D_1 and D_2 be admissible obstacles from PROBLEM.md: bounded open subsets of R^3 with one-sided smooth embedded boundaries and connected exteriors G_j=R^3\cl(D_j). The sets and their boundaries may be disconnected. Let H be the unbounded connected component of G_1 intersect G_2. Fix the original k>0 and unit vector d, and put p_d(x)=exp(i k x.d), with coefficient exactly one.

Assume fields U_j on G_j have all the following properties:

1. U_j is real analytic in G_j, continuous on cl(G_j), and belongs to H^1(G_j intersect B_R;C) for every sufficiently large R. Here B_R is the open ball of radius R centered at the origin, and H^1 means square integrability of the function and first weak derivatives on the indicated bounded set.
2. (Delta+k^2)U_j=0 in G_j, and U_j=0 at every point of boundary(D_j).
3. U_j=p_d+s_j, with s_j(x)=O(1/|x|) uniformly at infinity.
4. U_1=U_2 on H.

Hypothesis 4 is equality of the exterior fields, not an unproved replacement of the original data equality. The route from equal far fields to 4, and the classical boundary-regularity input in 1, must be accounted for separately when claiming a theorem directly from PROBLEM.md. This draft states exactly where it uses them.

## Chamber construction without a regularity assumption on its boundary

Define E_j=G_j\cl(H). These sets are open and bounded: a large ball contains both obstacle closures, and every point outside that ball lies in H. If D_1 != D_2, at least one E_j is nonempty.

To prove the last assertion, one-sidedness implies D_j=int(cl(D_j)): at a boundary point, the local exterior side prevents that point from being interior to the closure. If both D_2 were contained in cl(D_1) and D_1 in cl(D_2), their closures, and then their interiors, would agree. Otherwise, for some ordering there is a point x in the open set D_2\cl(D_1). It lies in G_1 and has a neighborhood in D_2 disjoint from H, so x is outside cl(H) and belongs to E_1.

Fix a connected component Omega of a nonempty E_j, and let ell be the other index. Every boundary point of Omega is either on boundary(D_j), or lies in G_j intersect boundary(H). To check this, a boundary point belongs to cl(G_j). If it is inside G_j and outside cl(H), a connected ball in the open set E_j that meets Omega would lie in the same component and make the point interior to Omega. If it were inside H, a ball in H would miss Omega. The only remaining possibility inside G_j is boundary(H).

For x in G_j intersect boundary(H), one has x in boundary(D_ell). Indeed, x cannot be in D_ell because a small ball there would miss H. It cannot be in G_ell because a connected ball in G_j intersect G_ell meeting H would belong to H, making x interior. Thus continuity, equality on H, and the whole-boundary Dirichlet condition give U_j(x)=U_ell(x)=0. At a point on boundary(D_j), the same zero value follows directly from hypothesis 2.

Consequently u=U_j restricted to Omega is in C^2(Omega) intersect C(cl(Omega)) intersect H^1(Omega;C), solves the Helmholtz equation, and is zero on the entire boundary of Omega. This construction includes bounded components of the common exterior that may be enclosed by the union of the two obstacles; it does not silently discard them. No Lipschitz claim is made for boundary(Omega).

## Constant phase is incompatible with the prescribed incidence

No U_j can be made real by multiplication by a constant exp(-i c) on any nonempty open subset of G_j. If it could, real analyticity and connectedness would make Im(exp(-i c)U_j)=0 throughout G_j. Choose a unit vector e perpendicular to d and let

    x_T = T e + ((c+pi/2)/k) d,     T -> infinity.

For all large T this point belongs to G_j. The imaginary part of exp(-i c)p_d(x_T) equals one, whereas exp(-i c)s_j(x_T) tends to zero. This contradicts the asserted real-valuedness. The same argument excludes U_j=0 on any open subset.

Applying the *unverified draft argument* of 01_PHASE_RIGIDITY_DRAFT.md, every connected component W of {x in Omega:U_j(x)!=0} must therefore contain a piecewise C^1 closed curve gamma such that

    integral_gamma Im(dU_j/U_j) = 2 pi m,     m in Z\{0}.

In a complete proof submission this cutoff argument must be included in full unless its fact has first been accepted. No accepted fact_id exists in this round.

## A concrete amplitude consequence and its directional quantifiers

Every such nonzero-period loop gamma contains a point with |s_j|>1. Suppose instead that |s_j|<=1 at every point of gamma. Let

    q_j = exp(-i k x.d) U_j = 1 + exp(-i k x.d)s_j.

The nonzero values q_j(gamma) lie in the closed disk of radius one centered at one. Every nonzero point of that disk has strictly positive real part: if Re(q)=0 and |q-1|<=1 then 1+(Im(q))^2<=1, so q=0. Thus q_j(gamma) has a continuous principal argument in (-pi/2,pi/2) with equal initial and final values. Its period is zero. The phase k x.d of the plane wave also has zero period on a closed loop, so U_j would have zero period, a contradiction.

More generally, if |s_1(x)|<=1 for every x in G_1, then E_1 must be empty: q_1 has a global principal argument on its nonzero set, which gives a phase lift on every possible W and contradicts the cutoff argument. It follows that D_2 is contained in cl(D_1), and in fact D_2 is contained in D_1 because D_2 is open and D_1=int(cl(D_1)).

This is an inclusion conclusion with an orientation. It is NOT full uniqueness from an amplitude bound on only one obstacle. If the bound |s_j|<=1 holds on both G_1 and G_2, applying both inclusions yields D_1=D_2. For a nested comparison D_1 contained in D_2, the bound for the smaller obstacle alone excludes strict enlargement.

These are conditional uniqueness criteria for solution-dependent hypotheses. No proof that arbitrary sound-soft obstacles satisfy the amplitude bound, or have trivial phase periods, is supplied or claimed.

## First remaining arrow

At the mathematical program level, after establishing the usual forward-solution properties and equality on H, the missing implication is:

    actual comparison chamber for two sound-soft obstacles with equal data
        => at least one of its nonzero field components admits a real phase lift.

Neither smoothness/simple connectedness of the chamber itself, nor a plane wave plus an outgoing correction, proves this. The adverse examples in the next public draft test precisely those attempted shortcuts. At the verification level, even the cutoff lemma remains unaccepted because the verifier tool returned errors, so no conclusion here is a fact-graph result.
