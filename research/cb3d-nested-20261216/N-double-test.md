# N104. Two local Weyl orthogonality conditions select a single spin component

Let the geometric setting be that of N103 with coaxial A and B. Keep the full sector of spinors of orders $(-1,0)$. For a smooth solution $Lg=kg$ on the shell consider both conditions
\[
      g\perp\ker(L+k),\qquad e^{-2ikz}g\perp\ker(L-k)                 \tag{1}
\]
in volume $L^2$ on the shell, using all smooth solutions on its closure, in the same sector. No restriction to exterior outgoing tests is imposed here.

Then (1) holds exactly on the space
\[
           g=(L+k)(\phi e_2), \qquad
                \phi\in E_k^{\rm ax}.                               \tag{2}
\]
The purely local space in (2) therefore has the full scalar axisymmetric multiplicity. Its subspace continuing throughout the inner exterior as an outgoing spinor has dimension zero or one and is nonzero precisely in a physical match for the prescribed single plane. This is a new selection within the sign-switch system, not an evaluation of that last dimension.

### Proof

The first condition yields $g=(L+k)w$ in the shell for a two-entry Dirichlet eigenfunction $w$. For example take $w=(L-k)\Phi_k^+*({\bf1}_\Omega g)$. By testing the first condition against the columns of the incoming kernels with poles on both complementary sides, this function vanishes in A and outside B, as in the kernel argument of N103. It is locally $H^1$ by ellipticity, hence has zero traces, and $(L+k)w={\bf1}_\Omega g$. Applying $L-k$ inside yields the scalar eigen-equations and smoothness to the wall by Dirichlet regularity. The two indicated orders are preserved by all these operations. The representation is unique since a compact zero extension in the null space of $L+k$ must vanish. Conversely it suffices to integrate by parts with the zero trace.

In the second condition use
\[
 (L-k)(e^{-2ikz}w)=e^{-2ikz}g-4k e^{-2ikz}w_1 e_1 .
\]
The left side is orthogonal to the indicated test space by zero trace. N103 now forces $w_1=0$, even when the inner material misses the axis. Conversely if $w_1=0$ both tests follow immediately. This proves (2). In particular the shifted test in N103 cannot be applied to $\phi$ in the second entry: its coefficient in the commutation identity is exactly zero.

For completeness, if (2) has an outgoing continuation, extend that continuation by zero through A. The distributional $L-k$ image is $-q_A e_2\,dS_A$ where $q_A=\partial_{\nu_A}\phi$, by the outer trace $-i(\sigma\cdot\nu_A)q_A e_2$ and the first-order jump. Outgoing uniqueness gives this extension as $-(L+k)(S_A^+ q_A\,e_2)$. In A the scalar $S_A^+q_A$ is therefore $c e^{ikz}$, as follows from the two rows and axial symmetry. In the shell the difference between $\phi$ and $-S_A^+q_A$ solves the same homogeneous first-order system in the second component, so is also a constant multiple of the plane. Continuity at A fixes the same $c$. Thus $\phi=c p-S_A^+q_A$ throughout the shell. If $c=0$, exterior Dirichlet uniqueness gives zero; otherwise division by $c$ gives a true match. In the reverse direction $(L+k)(p e_2)=0$, hence the descendant of an actual match is outgoing and nonzero. Scalar uniqueness proves the dimension claim. In an experiment with additional smooth illumination its incoming spinor radiation is the angular density times a factor proportional to $(I+\sigma\cdot\theta)e_2$ at the incident label $\theta$. This factor vanishes only at the prescribed pole, so no nonzero smooth correction survives. In particular local (1) still holds on the mixed double walls, whereas the outgoing requirement fails.

### The one-bank issue

Full local tests in both slots were needed. In particular the volume argument for N103 with poles restricted to A gives no zero scalar potential outside B, so compact transverse dilation cannot simply be repeated. The one-bank opposite-sign dimension balance N02 is not a balance for the intersection (1). No eigenfunction with the outgoing continuation in (2) is supplied or excluded here.
