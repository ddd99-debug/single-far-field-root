# N86. A positive-slope arc of actual common contacts cannot open from the complex axis

Consider the axial physical setting of R1860 with a smooth signed disk core $K$, open exterior $E$, and the two determinations there. Naturality of the core is not needed. Use
\[
 a=\rho+iz,\qquad c=-\rho+iz ,
\]
so both independent coordinates lie in $E$ and the complex axis is $a=c$. Each local determination of the **unweighted** first total-field component near the diagonal will suffice. It solves
\[
 U_{ac}=\frac{U_a-U_c}{2(a-c)}+\frac{k^2}{4}U .              \tag{1}
\]
In particular it is essential to keep the axial term.

Let $X$ be a smooth regular one-sided conformal boundary coordinate, holomorphic on an upper half-disk and taking its diameter to the boundary, with $X(0)=a_0$. There is no zero identity
\[
                   U(X(s),X(g(s)))=0,\qquad 0<s<s_0,         \tag{2}
\]
on either fixed mark if $g$ is real analytic through $0$, $g(0)=0$, $g'(0)>0$, with real values on the diameter. We write $U$ as a function of $a,c$ throughout. The statement also holds on a left-hand interval and applies to smooth coordinate patches in the open domain. For a nonidentity $g$ the proof only needs a monotone opening as specified below. No assumption of a nonvanishing first pressure or a finite boundary order at the complex axis is used.

### Regularity at the tip

In the signed disk case the two determinations on the diagonal are both regular. To see precisely the boundary regularity needed, start on the diagonal in $E$. The real source contour is available there, with either sign of the square root, as in R1860 §2. In fact $\rho=0$, and for a source at radius $u$, height $v$, the squared complex distance factors as
\[
             Q=u^2+(-ia-v)^2=-(a-iv-u)(a-iv+u).
\]
Use the compact smooth rotational volume density for the given exterior continuation, flat at the physical wall. This representation follows by smooth extension to the core, rotational averaging, taking the Helmholtz source of the extended scattered part, and outgoing uniqueness. Both signed meridian source points belong to $K$. For an exterior argument on a bounded set both factors have modulus at least the depth of the nearer signed source point in $K$. For each derivative the kernel away from zero is bounded by a fixed inverse power of that depth, uniformly on the exterior side. The flat density absorbs every such power, also at poles. On compact subsets in the exterior use continuation along the diagonal, with the two possible signs as stipulated by the disk cover. Thus the diagonal function $f(a)=U(a,a)$ on each local determination is holomorphic on the open side and smooth up to the edge.

For $s,t$ near zero in the upper half-disk, use the regular axial formula
\[
 U(X(s),X(t))=\frac1\pi\int_{X(t)}^{X(s)}
     f(\xi)\frac{\cos(k\sqrt{(\xi-X(t))(X(s)-\xi)})}
          {\sqrt{(\xi-X(t))(X(s)-\xi)}}\,d\xi .               \tag{3}
\]
Integrate on $\xi=X(t+v(s-t))$, $0\le v\le1$. Choose the root so that after pulling out $(s-t)\sqrt{v(1-v)}$ the remaining root tends to $X'(t)$ on the diagonal. Both divided differences extend smoothly, with values near $X'(0)\ne0$. The quotient of $d\xi$ by the denominator is a smooth factor times $dv/\sqrt{v(1-v)}$. This proves smoothness to the **entire closed corner**, including the diagonal. To verify (3), first use a small ordinary interior disk and the straight segment. For exponential data $f(a)=\exp(-i\lambda a)$ the integral is $e^{\lambda z}J_0(\rho\sqrt{\lambda^2+k^2})$ by the circular cosine average, or its convergent series. Differentiating in $\lambda$, local power series approximation and the regular even axis recurrence give (3) for analytic data. Curved short paths use the same analytic branch by deformation, and identity on the connected product of upper half-disks proves the claimed determination. This is the cosine formula of NAS-1, with $J_0$ only in the exponential example.

The trace cannot vanish identically on an open boundary arc. One-sided analytic uniqueness would first make $f$ zero on an open side, then (3) and continuation would kill the entire component. Each determination continues to the actual field by the disk cover, contradicting the prescribed incident plane and decaying scattered field. This also deals with $g$ identically the identity.

### A radial wave on real boundary parameters

Write $T=(s+t)/2$, $h=(s-t)/2$ and $P(T,h)=U(X(s),X(t))$ for real parameters. These are boundary values. They obey (1) in the chain-rule form
\[
 P_{TT}-P_{hh}-h^{-1}P_h=B P_T+D P_h+E_1 P,
\]
where
\[
 B=\frac{X'(t)-X'(s)}{X(s)-X(t)},\qquad
 D=\frac{X'(t)+X'(s)}{X(s)-X(t)}-\frac1h,\qquad
 E_1=k^2X'(s)X'(t).
\]
All three coefficients are bounded, by the divided differences and Taylor expansion. In particular the singular radial derivative has exactly the indicated coefficient. Interchange $s,t$ if necessary, replacing $g$ by its inverse. Formula (3) is symmetric in the two variables on this local determination. A left arc may instead be parameterized in the reverse real direction (using the lower side). After shrinking, a nonidentity analytic germ has $g(s)<s$ and $0<g'(s)<1$ for small positive $s$. This follows also in the tangent case from the first nonzero difference from the identity.

Now the zero curve in (2) is $h=L(T)$ with $L(0)=0$, $0<L(T)<T$ and $0\le L'(T)<1$, since $L'=(1-g')/(1+g')$. These numerical restrictions alone suffice for a $C^1$ graph away from the tip. Put
\[
 {\cal E}(T)=\tfrac12\int_0^{L(T)}
          h\left(|P_T|^2+|P_h|^2+|P|^2\right)\,dh .
\]
Its derivative is at most $C\mathcal E$ plus the upper boundary term. Indeed integration by parts with $h\,dh$ cancels the radial first derivative, the lower term vanishes by smoothness, and the bounded coefficients cost at most $C\mathcal E$. Since $P=0$ and $P_T=-L'P_h$ on the upper edge, the upper contribution is
\[
 L\Re(\overline{P_T}P_h)+\tfrac12 LL'(|P_T|^2+|P_h|^2)
       =-\tfrac12 LL'(1-(L')^2)|P_h|^2\le0 .
\]
By the established first derivative bounds, $\mathcal E(T)\to0$ as $T\downarrow0$. Gronwall from any positive starting time and then passage to zero show that $P$ vanishes on the whole open wedge. In particular $P(T,0)=f(X(T))$ vanishes on a boundary interval, a contradiction.

### Consequences and scope

If a regular closed boundary graph in the two signed exterior coordinates is written using real analytic boundary parameters (for example the logarithmic exterior conformal angles), a fixed point of its increasing parameter map is impossible. Here the two parameter circles must first be identified by $c=-b$, not by complex conjugation. The conclusion concerns actual zero graphs with a chosen local determination. The same proof works if the zero condition holds on the graph away from the intersection with the axis and the mark is fixed on that one-sided arc.

This is a local obstruction. A graph may have no fixed point at all, or it may stop before any fixed point by losing a regular parameter, and arbitrary physical walls do not yet give the required graphs. The argument on an axis chart uses the regular branch property. Torus continuations with possible logarithmic turns are not included merely by using signed coordinates. The local energy argument itself would apply to a mixed illumination having the same regular trace properties.
