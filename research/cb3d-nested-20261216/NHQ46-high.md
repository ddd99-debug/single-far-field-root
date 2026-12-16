# NHQ46-01. A quadratic ceiling on every ordinary high root

Use the actual one-sheet finite expanding alternative of NNT42 in any fixed degree $d\ge2$, with NLS45-09. Coordinates are those of N353–359, $s=\log(1/g(x))$. I obtain
\[
      |\Re q_j(x)|\le C(1+s),\qquad |q_j(x)|\le C(1+s)^2          \tag{1}
\]
throughout the active collar, on all labels. The point is that the high argument need not carry a factor coming from the low access length in front of its square-root type.

Let $x(v)$ be the inverse uniformization of the radial leg to $x$, $s_0\le v\le s$, and $x_0=x(s_0)$. Write $L(v)$ for the maximum distance density in N353. Set $F(x)=\sup_{b\in\mathcal T}|Z(x,b)|$ for the weighted actual cosine, retaining both signs. Then on every sufficiently remote test $q$, $R=1+|q|$, there is an anchor $c\in\mathcal T$ and a determination on which
\[
 |Z(x,q)-Z(x,c)|\le C e^{C\sqrt R}
   + C R\int_{s_0}^s L(v)e^{C\sqrt{R|x-x(v)|}} F(x(v))\,dv.         \tag{2}
\]
Use each component separately. One may start at a later level $s_0$ so the low leg stays in a fixed bounded disk. Choose the remote circle sufficiently large in physical radius. Join $c$ to $q$ outside a fixed much larger disk than the low disk, on a path of length $O(R)$ and maximum radius $O(R)$, for instance using an initial bounded turn and a radial piece. Lowering the threshold on $q$ to $|\phi(q)|<2r_*$ with $r_*$ sufficiently small also works. The NAP36-kernel rectangle has $\theta=(x-\xi)(q-\eta)/((x-q)(\xi-\eta))$ of modulus at most $1/2$ **throughout**, since $|\xi-\eta|$ stays large. The Taylor coefficients in $F_n$ of that formula are bounded by those of $F_0$, so $F_n$ and its derivative are uniformly bounded there. On the low leg $\eta=c$ this gives
\[
 |\partial_\xi\mathcal R|\le CR\,\exp(C\sqrt{R|x-\xi|}),
\]
by termwise differentiation of the two-factorial series using $|\partial_\xi A|\le CR$, $|\partial_\xi\theta|\le C$. On the other leg $\xi=x_0$ the kernel and its derivative are at most $C(1+R)^2\exp(C\sqrt R)$. The initial data there have size $\le C\exp(C\sqrt R)$ by the compact-input cosine test in NNT42. Applying (3) of NAP36-kernel and $|x'(v)|\le CL(v)$ proves (2), including the compact corner terms. No single-valuedness of the unweighted cosine has been used.

Now $F(x(v))\le C e^{Cv}$ by NLS45-09, and $\int_{s_0}^sL=O(1+\sqrt s)$ by N353. The physical diameter of the radial low leg is bounded regardless of its length. Hence (2) gives
\[
           \log(2+|Z(x,q)|)\le C(1+s)+C\sqrt{|q|}.
\]
At a true large root NNT42 (1), for the growing sign of the prescribed plane and the known square-root sine bound, implies $|\Re q|\le C(1+s)+C\sqrt{|q|}$. This holds with larger constants for all the bounded roots. Since the second largest modulus is $O(\sqrt{1+s})$, the symmetric holomorphic sum $Q=\sum q_j$ satisfies the same inequality, and $\max |q_j|\le |Q|+C\sqrt{1+s}$. In the uniformizing disk the gradient estimate for its real part on a fixed hyperbolic disk gives
\[
 M(T)\le C(1+T)^2+C(1+T)\sqrt{M(T+1)},\qquad
 M(T)=1+\max_{s_0\le v\le T}|Q(x(v))|,
\]
taking all radial directions. As in N355, $M(T)/(1+T)^2$ is bounded, since otherwise unit advances would force successive powers $3/2$ of this quotient contrary to NLS45-09. This proves (1). In particular the oscillation of $Q$ on each fixed hyperbolic disk is $O(1+s)$ by the same gradient estimate.

The real-part bound uses the exact two signs. The corresponding estimate does not follow from a freely prescribed mixed illumination with unrelated incoming corrections of linear exponential type. A quadratic almost-imaginary escape and an unbounded sequence of actual ordinary marks are not excluded by (1).
