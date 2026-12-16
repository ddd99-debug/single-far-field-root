# N207. The two physical walls and exact angular slices of the entire incidence

Take the true one-axial-puncture continuation, puncture at zero, and the closed union of the relevant marked complex curves, invariant by coordinate interchange and complex conjugation. Include the real meridian curves of both walls when these are available. Write $S$ for its reduced normalization. Use the short-test compactum $K=K_n$, conformal exterior map $\Phi$ from the disk and $g=g_n$ of N183, with $d=\operatorname{cap}(K)$. Use $x$ for the first coordinate and $y$ for a joint neighbor. In the exterior product set
\[
         z=\Phi^{-1}(x),\quad w=\Phi^{-1}(y),\quad
          U=g(x)=-\log|z|,\quad V=g(y)=-\log|w|,\quad H=V-U .
\]
Conjugation on physical coordinates is respected by the map because the two signs and marks occur together and the normalization is real at infinity. Consider only positive-dimensional components with nonconstant projections as in N119. In what follows a component on which $w/z$ is constant needs separate care. In fact it cannot occur for the sections through a full wall by nonconstant physical angle there. We include in the proof below how to account for it away from wall arcs.

For $\delta>0$ and $t>-\delta$ set
\[
 P(t,\delta)=\frac1{2\pi}\int_{H=t}(U-\delta)_+\ |d\arg(w/z)|,\qquad
 N(t,\delta)=\frac1{2\pi}\int_{H=t,\ U>\delta}|d\arg(w/z)|.             \tag{1}
\]
On a locally constant level component assign zero. Integrals on ordinary levels use the normalization with all sheets. Then
\[
\begin{split}
 P(t,\delta)
 &=\int\!\sum_{y:\,x=\Phi(e^{-\delta+i\theta})}
                       (g(y)-\delta-t)_+ \,\frac{d\theta}{2\pi},        \tag{2}\\
 P(t,\delta)&=P(-t,\delta+t),\\
 N(0,\delta)&= 2\int\!\#\{y:g(y)>\delta\}\,\frac{d\theta}{2\pi}
             +\int\!\#\{y:g(y)=\delta\}\,\frac{d\theta}{2\pi}.         \tag{3}
\end{split}
\]
The count identity is for ordinary $\delta>0$, meaning here outside a null set. In (2) and (3) roots use their actual incidence and projections. The counts in (3) are on the same $x$ contour as in (2).

### Proof

The region $U\ge\delta$, $H\ge t$ is compact on $S$: both coordinates stay away from $K$ and hence zero, and unboundedness of either would force the other to zero by R2243. A locally constant $H$ on a component of the exterior product would have $w=c z$ there for some finite nonzero $c$. The open image in $0<|z|<\min(1,1/|c|)$ would be relatively closed by local properness and analytic continuation of that graph identity. Equivalently continue in this punctured disk on the explicit graph, which meets the joint curve on an open set, using the finite radial cover locally. This is impossible near $z=0$ since both heights would diverge. Thus there are no such pieces.

Apply Green's identity on $S$ to $(H-t)_+$ and $(U-\delta)_+$. Their simultaneous support is compact inside the exterior product. One can integrate by parts on a compact neighborhood, or regularize each positive part from the inside. The Laplacian of the positive part of a harmonic function is the absolute conjugate differential on its zero set. This follows in a conformal coordinate and also at a critical point by a local power substitution. This gives (2), since the conjugate differential of $U$ is $-d\arg z$. The second identity is immediate by swap.

For almost every $\delta$, the measure in $N(0,\delta)$ charges no equality $U=\delta$, by local finiteness and the at most countably many atoms. Then $N(t,\delta')\to N(0,\delta)$ as $(t,\delta')\to(0,\delta)$. Indeed all levels in question are restricted to the same compact range as above. Away from critical points this is integration on a coordinate strip with a null cutoff. A finite collection of small power disks around critical points has arbitrarily small uniform level mass, by bounding the conjugate differential on the power-plane images. The same argument gives continuity of $P$ at the relevant levels without the null-cutoff assumption. Now
\[
 P(-t,\delta)-P(t,\delta)
    =P(t,\delta-t)-P(t,\delta)
    =\int_{\delta-t}^{\delta}N(t,v)\,dv,\qquad 0<t<\delta.
\]
Divide by $t$ and use (2) on the left, where for fixed $\delta$ all the relevant joint points stay in a compact range. This gives (3).

For a full physical meridian enclosing zero, on its real slice $y=\bar x$ one has $H=0$. On a signed simple circuit the total variation of $\arg(w/z)$ is at least $4\pi$, since the conformal coordinate winds once about zero in absolute value for sufficiently small $K$. This can also be seen from $z=d/x+O_K(d^2)$ away from zero, with a uniform error on the fixed circuit. Each such wall contributes at least 2 to $N(0,\delta)$ as long as its Green level exceeds $\delta$. The integral can be taken over regular pieces since the physical circuit lies on the marked incidence and its points on the singular set away from zero are discrete. No assertion about the orientation of projections of **other** curve components is needed. For the single point case, a genuine zero wall on a torus with material disjoint from the puncture would enclose an ordinary interior field. The argument here uses only the stated enclosing circuits. In particular it need not extend to other end types.

### A quantitative crossing requirement

On $H=0$, both $|x|,|y|$ are bounded uniformly in large $n$. Indeed $g$ differs from $\log(|x|/d)$ by $O(1)$ for $|x|>2\ell_n$ by the exterior distortion bound and is bounded for $|x|\le 2\ell_n$. A divergence of one modulus would force the other to diverge as well, violating R2243. In particular $U\le D_n+C$, with $D_n=1+\log(1/\ell_n)$.

Use $f_n=f_n(1)$ of NMA26-price, equivalently the harmonic-measure mean of $\sum_y\log^+|y|$ in NMA26-reciprocal. Then
\[
 \liminf_{\delta\downarrow0}P(0,\delta)\ge f_n,\qquad
 \lim_{\delta\downarrow0}N(0,\delta)\ \ge\ \frac{f_n}{D_n+C}.          \tag{4}
\]
For almost every angle the radial contact is nonzero. Each finite collection of marked roots with $|y|>1$ there persists in its own neighborhoods with multiplicity under small inward parameter moves by proper local normalization and the open projection. Also $g(y)\ge\log^+(|y|/\ell_n)$ by comparison with the disk. Hence (2) and Fatou yield the first inequality. The second follows by (1). The ratio on the right tends to infinity by NMA26. Thus (3) counts many neighbors in mean at arbitrarily small positive Green cutoffs even without singling out the physical walls.

The issue is the cutoff: (3) involves the relation $g(y)>\delta$ at $g(x)=\delta$, and includes half-weight ties if the strict count is placed alone on the left. Bounds giving only $g(y)\le 2 n^{-1/160}$ at $g(x)=0$ for the low labels do not remove them from this formula. A derivative at $t=0$ cannot be taken after a limiting comparison for fixed $t>0$. No contradiction with N201 or NHJ27 has yet been obtained.