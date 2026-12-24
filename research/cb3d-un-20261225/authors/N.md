# N | moving the contact into a collar

Author-side check, not independently verified. The target is to exclude an analytic inner obstacle with a second complete exterior zero wall. This check does **not** exclude that possibility. References below are numbered in the frozen map at 607ef9a.

## Which information is available?

In strict nesting the outer wall lies entirely in the fluid of A. Both quadratures vanish there by Rellich and continuation. An open patch of vanishing conormal as well would give zero Cauchy data and then zero total, impossible at infinity. Thus every open nonumbilic patch contains a regular point. At each such point one real component gives a real analytic local graph by the implicit function theorem. If the entire connected outer boundary is umbilic, the shape operator is scalar, Codazzi makes the scalar constant, and the wall is a sphere by compactness. This argument alone does not exclude the sphere case.

Use the marked family in the **conclusion** of R1836 as a hypothesis, with a simple common graph and positive second variation, not as an assumption that every frame admits a mark. No positivity of Re λ follows from that conclusion. At such a mark with tangent v and normal n, let m=n+i v, let the fields be F,G (G continued from the real conjugate), and set q=∂n F(y), c=Gλ/Fλ. The necessary algebra for eliminating the displacement of a simple common root, under any variation for which such a moving root actually persists on the specified branches, is
$$
  \delta G-c\delta F=0.
$$
Here the variation is at fixed ruling parameter and includes the displacement of the anchor and frame when they move. For variations of Dirichlet data induced by a real normal speed f the Eulerian boundary data at the real wall are −qf and −conj(q)f. In particular
$$
 |\overline q-cq|\ge |q|\,|1-|c||>0.
$$
This algebra is not a nonlinear analytic estimate. One could not drop the moving frame terms or infer an admissible family of physical shape variations by differentiating a single hypothetical coincidence. R1790 requires a full circle. The persistent matches in R1948/1952/1957/1961 require hypotheses beyond an open part of the frame bundle. R1739's equal integrals and projected cycles on planes above a supporting plane are not counts at a fixed real anchor for every direction.

## Test of a possible second mark

Suppose in addition that the inner wall is real analytic. The physical fields then have a real Helmholtz continuation through an entire collar, by analytic elliptic boundary regularity for the homogeneous Dirichlet problem, analyticity of the boundary charts and compactness. The germs agree on overlaps by continuation from the fluid (one may use sufficiently small tubular coordinate boxes). Equivalently the following argument needs only a collar continuation and a regular real zero germ near the chosen foot.

Let H_t be obtained by removing a collar of thickness t inside A, 0<t<T small. Identify the foot with y_t=y−tn and the frame with (n,v) on the parallel boundary. I claim that for every sufficiently small positive t there are **two** marked ordinary contacts along the new generator with independent derivative vectors. This does not apply R1797 to λ=0.

Indeed fix a still deeper core H_T within the continuation collar. The outgoing field F−p on the exterior of H_T has the Green representation there on the new boundary, using both trace and normal trace. Apply the conjugate representation for G. Along a path from the exterior whose characteristic circles miss the old closed solid, the same holomorphic germs are obtained because they coincide at the start. The same holds in a neighborhood of the old limiting mark Z because its circle is disjoint from the deeper closed core. More precisely the deeper representation supplies a holomorphic extension across the old mark with the lift selected by the adjacent physical path. The simple F-root graph in the ruling direction now extends as a holomorphic graph, and G vanishes on it by the identity theorem. Consequently for y_t+λm there is a first root λ_1(t)=λ_*+O(t).

For any such nonzero λ the characteristic circle through y_t satisfies, writing X=x−y_t,
$$
 n\cdot X=\tfrac12\Re(1/\lambda)|X|^2.
$$
This follows by taking real and imaginary parts of the defining complex null equation. The tangent at the foot is perpendicular to n,v. For λ_1(t), strict quadratic contact persists by smooth dependence and Taylor's theorem in arclength around the foot, and compact separation persists on the remaining arc. A small translation of the target by εn, ε>0, moves this circle into the free side since the normal derivative of signed distance there is positive near the foot. Accessibility survives as well. First reach the old mark displaced by a fixed small εn, then vary the foot and λ_1 keeping that displacement, then decrease it to zero. These paths avoid the closed H_t because H_t is contained in every earlier parallel core. All local germs use the selected representation on H_T.

Near the real point y, F and G both vanish on the same complexified wall germ by real analyticity and uniqueness on the real slice. At t=λ=0 the derivative in λ is (q,conj(q)), nonzero. Thus a second root is λ_2(t)=t+O(t²), by differentiating F at (0,0). Here and only here the implicit function theorem uses continuation through the real wall. Now Re(1/λ_2) tends to positive infinity. The whole circle is O(t) from the foot. In a uniform tubular neighborhood, exterior signed distance is n·X+O(|X|²), so this is a strict positive quadratic contact with no other intersection. A small shift by εn and contraction of λ_2 to zero at that shift provide access from the real side by the same estimate. The two derivative vectors converge respectively to Fλ(1,c) at the old mark and (q,conj(q)) at the real point. They are independent by the displayed lower bound. All arguments persist on a smaller frame patch.

## What still fails

The marks just obtained are genuine for H_t, yet the deeper H_T already provides the very continuation the two-contact argument would recover. The constants here depend on the available collar. Passing to a last singularity would need existence of an appropriate smooth limiting core, continuation up to it in the required norms, and persistence of two independent ordinary graphs in **every** potentially singular direction there, or a different global mechanism. At the last obstruction the deeper representation used in the first step is precisely what is missing. The R1739 mass identity does not furnish those hypotheses. Even granting exclusion of the analytic wavefront in an open cone on the original wall, the entire analytic-wall case would remain.

In a mixed experiment replace F−p on H_T by F−p−Hh and restore Hh as an entire summand of F, and its conjugate in G. Every step of the collar argument still works given the local contact hypotheses. It cannot use the R998 smooth correction being zero. The R998 conclusion describes analytic nested walls, so even full wall analyticity cannot distinguish the two input types. In the disconnected experiment one must retain the common reflector in the representation, with both boundary components present or the remote one still accounted for separately. The local displacement proof on the central component uses no exclusion of the remote contribution when access persists. This check has **no** step excluding either physical stress test. The first possible input specific to purity here is an independent infinity-to-singularity estimate for the two physical determinations. Neither this note nor the displacement argument establishes one.

