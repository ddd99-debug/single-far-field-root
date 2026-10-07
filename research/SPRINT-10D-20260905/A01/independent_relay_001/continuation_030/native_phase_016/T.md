# No-cone tangent refinement tested during route selection

Author-only, not included in req1. This refines phase009 N Lemma2 without its cone hypothesis, but does not force a pair's contact to be tangent.

Let u be smooth up to z=f(s), solve Helmholtz on z>f(s), and vanish on that boundary. Let g be another smooth graph, with f(0)=g(0)=0 and Df(0)=Dg(0)=0. Suppose an open set A accumulates at0, g>f on A, and u(s,g(s))=0 on A. Choose any local smooth extension u_tilde through the graph, and define the smooth function

 F(s)=integral_0^1 partial_z u_tilde(s,f(s)+tau(g(s)-f(s))) d tau.

For s in A the whole vertical segment lies on the true solution side, and the fundamental theorem of calculus gives F(s)=0. Since A is open, every derivative of F vanishes on A. By continuity of those derivatives and 0 in closure(A), every derivative of F at0 is zero. If m is the least nonzero one-sided derivative order of u, its leading homogeneous harmonic polynomial P_m satisfies P_m(s,0)=0 and the lowest possible transverse term of F is partial_z P_m(s,0), of degree m-1; f,g=O(|s|^2) only contribute higher degree. Flatness of F therefore gives partial_z P_m(s,0)=0 as a polynomial. A harmonic polynomial with both zero Cauchy polynomials on a plane is zero, contradiction. Finite m comes from the complete boundary lemma carried in P.

This uses no lower bound on the positive gap and no cone in A. It does not apply at a genuinely transverse pair contact. In particular it does not supply the old third-member tangency inference for an arbitrary isolated pair. A claimed exclusion of all pair contacts from this lemma would still be false in its first geometric implication; no such conclusion is taken.
