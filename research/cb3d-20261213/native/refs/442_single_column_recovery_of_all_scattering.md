# When a single far-field column forces convergence of all incident planes and frequencies

## Statement

Let \(A\) be any fixed original smooth sound-soft body in three dimensions. Write \(G=\mathbb R^3\setminus\bar A\), and \(U=U_A(k,d)\) for its true field for the prescribed coefficient-one plane at the positive frequency \(k\), extended by zero into \(A\). Each \(C_j\) is a genuine original CB body in a fixed ball, with arbitrary genus and smoothness constants. The original requirements on connected material, complete connected smooth one-sided wall, and connected own exterior apply to both sides. Use the complete complex far fields \(F_{C_j}(k_j,d_j)\) with \(k_j\to k>0\) and \(d_j\to d\).

Assume every compact \(T\subset A\) satisfies \(|T\setminus C_j|\to0\). Choose a connected open \(O\subset G\) containing the whole exterior of some ball such that
\[
   \operatorname{cap}_N(T\cap\bar C_j)\longrightarrow0
                  \qquad\text{for every compact }T\subset O .
\]
The closed compact set \(P=\mathbb R^3\setminus(A\cup O)\) includes the remaining fluid, its possibly hidden chambers, and the physical boundary. Set
\[
 \Lambda(P)=\inf\left\{\frac{\int_{\mathbb R^3}|\nabla h|^2}
                                  {\int_{\mathbb R^3}|h|^2}:
      0\ne h\in H^1(\mathbb R^3),\ h=0\text{ a.e. off }P\right\}.
\]
An empty infimum is \(+\infty\). Suppose \(\Lambda(P)>k^2\).

The following are equivalent.

1. The single columns \(F_{C_j}(k_j,d_j)\) converge to \(F_A(k,d)\) in ordinary \(L^2(S^2)\).
2. The true totals, extended by zero through material, converge strongly to \(U\) in \(H^1\) on every fixed ball.
3. For every \(\epsilon>0\), \(\operatorname{cap}_N(\bar C_j\cap\{|U|\ge\epsilon\})\to0\).

The last criterion depends on the true reference field for precisely the measured illumination. If its complex zero set in the open fluid \(G\) is Newtonian polar, these are also equivalent to Mosco convergence of the Dirichlet fluid spaces to the space of \(A\), on any ball strictly enclosing all bodies (free outer trace). In that case one measured convergence forces uniform convergence of **all** plane-to-far-field kernels on every compact positive frequency band, with both incident and observation direction unrestricted. All bands may be larger or disjoint from the one containing the original measurement. For every fixed smooth \(A\) and every fixed \(d\) this polar conclusion holds outside finitely many frequencies per bounded band, with a finite bound uniform in direction, by the verified angular-frequency discriminant for interior zero sheets. It applies at individual experiments whenever polarity is known, without a genericity assumption in the other assertions. [Angular-frequency discriminant](angular-frequency-discriminant.md)

In particular the spectral condition holds at every frequency if \(P\) has volume zero, for instance for a compact curved screen attached to or near \(\partial A\) when the remaining open fluid is connected. The condition also holds when, apart from a set of three-dimensional measure zero, \(P\) lies in a slab of width \(h<\pi/k\), however large its transverse extent. Connectivity of the complement after removing inaccessible chambers must be checked when choosing \(O\).

## Proof

Use a ball \(B\) with a free collar enclosing \(\bar A\), all \(\bar C_j\), and \(P\) strictly in its interior. Write \(V_j,V_A\) for the complex \(H^1(B)\) subspaces zero quasi-everywhere on the respective closed materials. Write \(T_s\) for the outgoing spherical Dirichlet-to-Neumann map. The variational form and incident forcing are
\[
 a_s(x,y)=\int_B(\nabla x\cdot\nabla\bar y-s^2x\bar y)
             -\langle T_s x,y\rangle_{\partial B},\qquad
 f_{s,e}(y)=\langle\partial_\nu p_{s,e}-T_s p_{s,e},y\rangle_{\partial B}.
\]
The omitted traces are understood. \(T_s-T_0\) is compact from \(H^{1/2}\) to \(H^{-1/2}\), norm continuous on compact positive frequency bands, by its spherical harmonic multipliers. The Hermitian form
\[
 b(x,y)=\int_B\nabla x\cdot\nabla\bar y-\langle T_0x,y\rangle_{\partial B}
\]
is an equivalent squared \(H^1(B)\) norm on the diagonal, since \(-T_0\) has multipliers \((\ell+1)/R\) on the sphere of radius \(R\). The real part of \(a_s\) differs on the diagonal from \(b\) by compact forms, uniformly along a convergent frequency sequence. The imaginary part of the outgoing boundary energy is a positive constant times the squared outgoing far-field norm of the extension with that boundary trace.

Two elementary consequences of the geometry will be used. Any \(H^1\)-weak limit of bounded \(x_j\in V_j\) is zero a.e. in \(A\). Indeed volume \(L^2\) convergence and local material filling give this on compact subsets, by absolute continuity of the limiting squared function's integral on the missing sets. By smoothness of \(A\) an \(H^1\) function vanishing a.e. inside has zero trace on its wall and is in \(V_A\). Every smooth test compactly inside \(O\) has recovery tests in \(V_j\) converging strongly in \(H^1\): multiply by one minus a cutoff of the material on a compact neighborhood of its support. Compact Newtonian capacity supplies cutoffs between zero and one with gradient energy tending to zero and local \(L^2\) norm tending to zero by Sobolev's inequality. Larger balls can be used for tests across \(\partial B\).

The spaces \(V_j\) have a uniform inverse bound at the given \(k_j\), even for arbitrary right sides in the dual. Otherwise, passing to a subsequence, take \(x_j\in V_j\) of \(H^1\) norm one with \(\sup_{y\in V_j,\|y\|_{H^1}\le1}|a_{k_j}(x_j,y)|\to0\). Extract a weak \(H^1\), strong \(L^2\) limit \(x\). Testing with \(x_j\), the imaginary part and continuity of the trace-to-outgoing-far-field map show that the outgoing exterior weak limit has zero far field. This can also be seen by compactness of the imaginary boundary form and the positive flux identity applied to the limiting trace. The weak limit extends by its outgoing exterior solution across \(\partial B\), since the variational residual tends to zero on the common free collar. It solves the free equation on \(O\) by the recovery tests, hence vanishes on all of \(O\) by Rellich and unique continuation, and vanishes in \(A\) by local filling. It extends by zero to an \(H^1\) function supported a.e. on \(P\). Its sphere trace vanishes. Weak lower semicontinuity in the real energy and compactness of the correction to \(b\) give \(\int|\nabla x|^2\le k^2\int|x|^2\). The Rayleigh hypothesis implies \(x=0\). Now \(b(x_j,x_j)\to0\) by the same energy identity, contradicting normalization. Existence and uniqueness on each \(V_j\) follow from compact Fredholm perturbation and exterior uniqueness for the individual smooth original body. This establishes the required uniform trailing inverse bound and in particular boundedness of the true totals.

Assume the observed columns converge as in (1). Any weak \(H^1\) subsequential limit \(X\) of the totals is in \(V_A\), solves the free equation on \(O\), and has the reference plane plus outgoing exterior with the limiting column. Here one passes through the fixed free collar and the bounded trace-to-far-field operator, or uses a Green representation on an exterior free sphere. Rellich and continuation give \(X=U\) on \(O\). Thus \(w=X-U\) is zero on \(A\cup O\), has zero sphere trace, and lies in \(V_A\). The weak energy bound for the totals and the exact variational equation for \(U\) give
\[
 \Re a_k(X,X)\le \Re f_{k,d}(X),\qquad a_k(U,y)=f_{k,d}(y)\quad(y\in V_A).
\]
The boundary source vanishes on \(w\). Both mixed terms in \(\Re a_k(U+w,U+w)\) have zero real part: \(a_k(U,w)=0\) and the reverse ordering is its conjugate because \(w\) has zero trace. Subtraction gives \(\int|\nabla w|^2\le k^2\int|w|^2\), hence \(w=0\) by \(\Lambda(P)>k^2\). Every weak limit is \(U\). Convergence is strong, since the energy identity for each physical total and compactness of \(a_s-b\) now give convergence of the squared \(b\) norms to \(b(U,U)\). Exterior representation extends the assertion to larger balls (or repeat the argument on each). This proves (1) implies (2). Strong convergence gives convergence of the far-field traces and of the full columns, proving the reverse implication.

The zero extension \(U\) is bounded and locally Lipschitz, since \(A\) is smooth and its trace is zero. If (2) holds, a compact spatial cutoff times \(\min(1,|U-U_{C_j}^0|/\epsilon)\), equal to this expression on all the materials, is one quasi-everywhere on the compact set in (3) and has energy tending to zero. The equivalent quasi-everywhere characterization of Newtonian capacity proves (3).

Conversely (3) allows strong recovery of the particular \(U\) by elements \(r_j\in V_j\). For a fixed \(\epsilon>0\), set \(U^\epsilon=(1-\epsilon/|U|)_+U\), with value zero when \(U=0\). These functions are bounded in \(W^{1,\infty}(B)\) uniformly and converge in \(H^1(B)\) to \(U\) as \(\epsilon\downarrow0\): the radial contraction is Lipschitz and the Sobolev gradient of \(U\) is zero almost everywhere on \(\{U=0\}\). For fixed \(\epsilon\) multiply \(U^\epsilon\) by one minus a truncated Newtonian cutoff for \(\bar C_j\cap\{|U|\ge\epsilon\}\). The energy and local \(L^2\) norm of that cutoff tend to zero, so the change tends to zero in \(H^1(B)\). The product vanishes quasi-everywhere on the entire material. A diagonal choice yields \(r_j\to U\) strongly. Now
\[
 \sup_{y\in V_j,\ \|y\|_{H^1}\le1}
   |a_{k_j}(r_j,y)-f_{k_j,d_j}(y)|\longrightarrow0 .
\]
Indeed a violating sequence has a weakly convergent subsequence whose limit belongs to \(V_A\), where the reference equation holds. Strong convergence of the first argument and continuity in the parameters complete the argument. The uniform inverse bound implies \(U_{C_j}^0-r_j\to0\) strongly. This proves (3) implies (2).

Suppose the fluid zero set of \(U\) is polar. For each compact \(T\Subset G\), the nested compacts \(T\cap\{|U|\le\epsilon\}\) decrease to a polar compact, so their capacities decrease to zero as \(\epsilon\downarrow0\). Subadditivity and (3) imply \(\operatorname{cap}_N(T\cap\bar C_j)\to0\). Along with core filling this gives Mosco convergence: the weak condition was proved above, while dense smooth tests supported away from \(\bar A\) are recovered by the same capacitary cutoffs. Such tests can meet the free enclosing sphere, where all bodies have a common clearance. Conversely Mosco convergence gives strong convergence for any chosen illumination and limiting positive frequency, by the same compact coercive argument and outgoing uniqueness on \(V_A\). More explicitly weak solutions with an unbounded norm would after normalization have a homogeneous limit in \(V_A\), tested against strong recovery sequences, hence zero; the compact energy identity would contradict normalization. Bounded solutions analogously have the correct limit and convergence of energies. For sequences of \(k,e\) in a compact positive band times \(S^2\), take a convergent subsequence of parameters. The preceding argument applies at the limit to that sequence. Spherical outgoing representation on a free annulus turns strong solution convergence into uniform convergence in the observation direction, and continuity for the fixed \(A\) gives the claimed uniform convergence in all three variables. No additional measurements enter this implication.

An analytic common zero set with no two-dimensional germ in \(G\) is locally stratified by real analytic arcs and points, a countable union of Newtonian polar sets in three dimensions. This justifies the discriminant application for any smooth \(A\), including all genera. If \(P\) has volume zero its variational space is zero. In the slab case, almost every line perpendicular to its faces restricts any supported function to an \(H^1\) function with Dirichlet endpoints in an interval of length \(h\). The one-dimensional inequality gives \(\Lambda(P)\ge\pi^2/h^2\) by integration. These complete the examples.
