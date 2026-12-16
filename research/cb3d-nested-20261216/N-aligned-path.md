# N262. A through-analytic path joining ordinary marks forces an affine identity of the full two fields

Use the two-entry regular equations (1) of NSC22-01, including its terminal and genuine nonextension hypotheses. The path has vertices $0,1,\ldots,m$, $m\ge1$, with an ordinary mark at $0$ and $m$, no other marks needed. Use $a,c$ conventions, so the mixed coefficient is $V(x-t)=(k^2+(x-t)^{-2})/4$. Suppose the actual first coordinates are related by
\[
             x_i=f_i(x),\quad x_0=x,\quad x_m=y=f(x)
\]
where each $f_i$ extends through the terminal coordinate as an analytic local diffeomorphism. This includes an entire path within one class of proportional rows in N258 when its hypotheses hold. Write $d,e$ for the ordinary arguments at the two ends, $W_0,W_m$ for the actual ordinary fields (including all regular terms). Define $\theta_0=1$ and $\sigma_{i,h}\theta_i+\sigma_{i+1,h}\theta_{i+1}=0$ on the edge $h=i(i+1)$.

**Conclusion.** Almost surely on these events a single $\alpha=\pm1$ and a constant $b$ satisfy
\[
          y=\alpha x+b,\qquad e=\alpha d+b,\qquad
          W_m(\alpha x+b,\alpha t+b)=\theta_m W_0(x,t)
\]
as a full product germ. In particular a copy of the true field at two affine-related arguments is required. Neither the number of internal unmarked vertices nor the vanishing of individual velocity determinants on the edge system is restricted.

## Reduced calculus

Take only the path equations and the two ordinary equations, adjoining the known germs $f_i$ through the terminal as analytic data. This use of the germs is legitimate under the countable restart convention of N161. On the normalized path all germs come from simultaneous continuation of the fixed initial ordinary projected germ. Local inverse charts and continuation by chains of rational disks give only countably many analytic elements, also for through-extensions of each given coordinate relation. For example an analytic function on a through-disk containing a portion of the late path is uniquely fixed by the function on one member of a countable chart basis on the original continuation, and its disk can be shrunk to one with rational data. One takes the countable union before applying the terminal pivot test. No holomorphic functional of an undetermined terminal boundary value is postulated.

The starting ordinary equation and the successive tree equations solve for all $F_i$ affinely in the memory states. Thus the states converge and have the pivot property of N161 §2, by its finite clock argument. The velocity system after all identities is in $dx,dd,de$. It cannot have just one direction by the ODE argument of that section (one would in particular extend $F_0$). For a control fixing $x$, all memories are fixed and
\[
           L F_i=-\theta_i p_0 Ld,\quad
           p_m Le=\theta_m p_0 Ld,\qquad p_j=W_{j,t}.
\]
Here and below the ordinary partials are at the root. Neither $p_j$ is identically zero. Thus the vertical control space is one-dimensional. Choose controls $D,L$ with $(Dx,Dd)=(1,0)$, $(Lx,Ld)=(0,1)$ and put $\mu=Le$. The last identity gives $\mu p_m=\theta_m p_0$. We have $D p_0=0$ and $D p_m=W_{m,tt}De$ by the mixed equation at zero. The pointwise independence of $p_m,W_{m,tt}$ as columns over the germ field implies
\[
                            De=D\mu=0.
\]

## The transmitted primitive

Use $J_i(t)=K_i(x_i,t;x_i)$ from the memory calculus, so $\partial_t J_i=V(x_i-t)$. In an edge with other end $j$ the coefficient of $dx_i$ after leaving $dF_i,dF_j$ explicit and dividing by $\sigma_{ih}$ is
\[
             C_{ih}=J_i(x_j)F_i+\text{frozen evaluation derivatives}.
\]
A frozen derivative means the derivative of the regular and memory expressions at fixed states, including evaluation in the opposite slot of the other end. Consequently $LC_{ih}=J_i(x_j)LF_i$. At an ordinary end with opposite argument $d_j$ the same formula reads $LC_j=J_j(d_j)LF_j$, because the additional derivative in the moving ordinary slot gives the mixed derivative at a zero. This includes the derivative of $J_j(d_j)$.

Set $G_i=(L D F_i)/\theta_i$ and $P=LF_0$. Applying $L$ to the $D$ equations now gives
\[
 G_0=-J_0(d)P,\qquad G_m=-f' J_m(e)P,\qquad
 G_i+f_i' J_i(x_{i+1})P=G_{i+1}+f_{i+1}' J_{i+1}(x_i)P .
\]
Since $P=-p_0\ne0$ as a germ, summation gives, with $x_{-1}=d,x_{m+1}=e$,
\[
             \sum_{i=0}^m f_i'(x)\{J_i(x_{i+1})-J_i(x_{i-1})\}=0.
\]
No commutation on the memories was used. One more $L$ differentiation removes every internal term and yields
\[
                  V(x-d)=\mu f'(x) V(y-e).                           \tag{1}
\]

## Rigidity and the full ordinary germ

Write $U=V'/V$. The arguments of $V$ vary under $L$ and the factors in (1) are nonzero as germs. Take the $D$ logarithmic derivative and then $L$ to get
\[
       f''/f'=U(x-d)-f'U(y-e),\qquad U'(x-d)=\mu f' U'(y-e).
\]
Thus $Q=U'/V$ takes equal values at the two arguments. It is nonconstant rational, since at zero its limiting value is $8$ and at infinity it tends to zero for $k>0$. Differentiating this equality by both controls gives $f'=\mu$. It follows from $D\mu=0$ that $f'$ is constant, say $\alpha$. Along the actual curve $de=\alpha\,dd$. Put $y=\alpha x+b$ and $e=\alpha d+c$. Equation (1) is an identity in the nonconstant difference $x-d$. Its only finite pole and its limit at infinity give $b=c$ and $\alpha^2=1$.

Finally $L$ fixes all first coordinates and all memory states. Repeated application to $\mu p_m=\theta_m p_0$ with $\mu=\alpha$ gives the same Taylor identity for every derivative in the ordinary argument. Both zeroth terms vanish. At each ordinary initial point this proves the asserted identity on an open opposite disk, hence as a product germ by analyticity. Equivalently one can repeatedly differentiate $Le=f'$ after $Df'=Lf'=0$ and avoid using any new constants in the pivot calculus.

This conclusion does not identify the continuation charts globally. A nontrivial affine self-correspondence must be ruled out on the relevant branch before using the conclusion to forbid that path. Nor does it settle classes with at most one ordinary mark, cycles disjoint from marks, or equality of terminal prices on identical projected germs. No use of plane-wave purity in this local derivation goes beyond the true ordinary independence at the ends.
