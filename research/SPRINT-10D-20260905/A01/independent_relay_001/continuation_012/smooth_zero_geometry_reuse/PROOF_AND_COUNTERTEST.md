# Smooth zero hypersurfaces: exact classical reuse and a literal countertest

Status: bounded source-grounded check, 2026-09-09. The relevant connected-domain result is already proved in the retained M32 manuscript. This note is not a new uniqueness theorem and has not been submitted to a fresh verifier.

## 1. Exact local assertion

Let V be an open subset of R^3, and let U:V -> C be real analytic. Let S be an embedded C-infinity two-dimensional submanifold without boundary, contained in V, on which U vanishes. Assume U is not identically zero on any connected component of V that meets S. Then S is a real analytic embedded surface at every point.

Compactness, the Helmholtz equation and closedness of S are unnecessary for this local assertion. If V is connected, the extra component condition is exactly U not identically zero. The component condition cannot be replaced by mere global nontriviality when V is disconnected.

The classical input is Malgrange, *Ideals of Differentiable Functions*, Chapter VI, Proposition 3.11 and especially Example 3.11.2: a smooth graph satisfying a nonzero real analytic equation is analytic. The proposition applies to a smooth manifold contained in an analytic germ of the same dimension; it does not require that the ambient analytic germ be regular. The exact primary statement and complete proof were read, as recorded in SOURCES.md.

## 2. Proof, including critical points

Fix p in S and make a real orthogonal affine coordinate change taking p to the origin and its tangent plane to x_3=0. The smooth submanifold theorem writes S near p as

    x_3 = f(x_1,x_2),   f in C-infinity,   f(0)=0.

Set F=(Re U)^2+(Im U)^2 in these coordinates. This is a real analytic germ. It is nonzero as a germ: otherwise U vanishes on a nonempty open subset of the relevant connected component, and the real analytic identity theorem makes U identically zero on that component, contrary to the hypothesis.

The identity U|S=0 gives F(x_1,x_2,f(x_1,x_2))=0. Malgrange's graph-root consequence, Example 3.11.2, makes f real analytic. Hence this graph is a real analytic surface near p.

Equivalently, to check the dimension in Proposition 3.11 explicitly, the nonzero analytic scalar germ F has zero-set dimension at most two. Its zero set contains the two-dimensional smooth graph, so its local dimension is exactly two. Thus one is not applying an analytic-set theorem to an arbitrary lower-dimensional smooth subset.

The argument works for each p. No inference is made from nonvanishing of a derivative of U. In fact grad F=0 at every zero of U; applying the ordinary implicit function theorem to F would fail at every such point. Malgrange's theorem is the step that includes all singular points and excludes smooth nonanalytic switching between analytic branches.

## 3. Counterexample to the disconnected wording

Fix k>0 and a real unit vector d. Define the smooth flat function

    b(t)=0 for t<=0,     b(t)=exp(-1/t^2) for t>0,

and on the unit sphere define rho(theta)=1+b(theta_3)/4. Let

    S={rho(theta) theta: theta in S^2}.

The function b is C-infinity and all its derivatives at zero vanish, although b(t)>0 for t>0. The surface S is a compact smooth embedded surface without boundary: rho is positive, and radial projection x -> x/|x| is a smooth inverse to the displayed parametrization. Its differential restricted to the surface has rank two. Also 1<=rho<5/4, so S lies in B_2(0).

S is not real analytic at the point corresponding to theta=(1,0,0). If it were, analytic radial projection restricted to that analytic surface would have invertible derivative, and the analytic inverse function theorem would make theta -> rho(theta)theta analytic near that point. Taking its Euclidean norm would make rho analytic there. On the analytic meridian theta(t)=(sqrt(1-t^2),0,t), this would make 1+b(t)/4 analytic near zero. Its Taylor series is the constant 1, whereas it is strictly larger than 1 for small positive t, a contradiction.

Now set

    V=B_2(0) union B_1((10,0,0)).

The two balls are disjoint. Define U=0 on the first ball and U=exp(ik d dot x) on the second. This is a globally defined real analytic function on V, satisfies (Delta+k^2)U=0 on V, and is not identically zero on V. Nevertheless U|S=0 and S is not analytic.

Thus the literal disconnected-domain assertion is false. This is solely a quantifier countertest. It is not a physical obstacle pair: no plane-plus-outgoing total field on a connected exterior is represented by this piecewise construction.

## 4. Exact physical consequence and its limits

Let D be an admissible bounded smooth obstacle with connected exterior G_D=R^3 minus closure(D), and let

    U_D(x)=exp(ik d dot x)+u_D^s(x)

be its physical total field, with u_D^s outgoing and u_D^s=O(1/|x|) at infinity. The field is real analytic in G_D by interior elliptic analyticity. It is nontrivial, since its modulus is at least 1/2 for all sufficiently large |x|. Connectedness then supplies the precise component condition of Section 1.

Consequently every embedded smooth zero surface lying entirely inside G_D is real analytic, at every point. In particular this applies to a compact complete additional zero boundary in the analytic exterior. This is exactly the already retained M32 analytic-catalog assertion, not an additional physical result.

For a strictly nested same-far-field pair with closure(D) contained in H, the entire boundary of H lies in G_D. Rellich uniqueness and unique continuation identify the two physical total fields throughout the connected exterior of H. Continuity up to its boundary then gives U_D=0 on boundary(H); the preceding conclusion applies to every boundary component.

For a general competing obstacle it is essential to establish both that the boundary piece lies inside the analytic field domain and that the full complex field actually vanishes on it. Equality from the unbounded common exterior cannot be silently extended to a hidden common-exterior component. At an intersection with boundary(D), the original physical field need not have a real analytic continuation across that boundary. Smooth one-sided boundary regularity alone supplies no such continuation.

Thus this local theorem neither makes every original smooth obstacle boundary analytic nor resolves all crossing or hidden-boundary cases. It does not exclude analytic zero surfaces. The original unrestricted single-plane-wave uniqueness problem remains unresolved.
