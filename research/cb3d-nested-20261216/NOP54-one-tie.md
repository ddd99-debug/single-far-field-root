# NOP54-4. Isolating any regular actual real tie without degree two

Use NOP54-1 and the hypotheses there including the true finite expanding alternative. Write $\nu=-\Delta m$ on the normalized curves, $\tau=X/Y$, $w=XY$. All ties are now in a compact subset of the open product. Exchange and reflection on the reduced normalization are the genuine ones. Orient the ties by increasing $\arg\tau$ as in NLG49-2. Away from their finitely many critical points, $d\nu=d\arg\tau$ on each of the arcs so oriented. This statement uses neither angular injectivity on either oval nor a sign of the $X$ normal derivative separately.

Choose a regular point on the lift of a physical real arc. Up to omitting finitely many ratio values, assume $\tau_0=X_0/Y_0\notin\{\pm1\}$ is regular for the whole tie family and that its different normalization preimages have distinct images $(X,Y)$. Such choices can approximate any given real point. Indeed $\tau$ is not constant on each retained irreducible component, by its value along the corresponding real oval, and the tie set is compact. Thus the critical points are finite and every fiber on the circle is finite. Distinct normalization preimages with the same product chart coordinates can occur only at the discrete singular locus of the reduced analytic curve, hence only at finitely many tie points. This also applies to the exchanged point at $\tau_0^{-1}$. The two real ovals are interior by N301.

There exist exchange-symmetric Laurent polynomials $L_N(X,Y)$, $N=1,2,\ldots$, of bidegrees $O(N)$ in both directions, such that:

* They are uniformly bounded on every tie and on the full torus $|X|=|Y|=1$.
* On the tie set they equal, up to uniform error $O(e^{-cN})$, a real nonnegative function supported on two chosen small arcs of the physical oval through the point and its exchange. These arcs may be chosen in advance sufficiently small.
* The function on the first arc is
\[
            \left(\frac{2+\tau/\tau_0+\tau_0/\tau}{4}\right)^{qN}
           =\cos^{2qN}\!\left(\frac{\arg(\tau/\tau_0)}2\right)     \tag{1}
\]
for a fixed positive integer $q$, and it is given by exchange on the second. On the ordinary boundary $X=\xi$, $0<|Y|<1$ one has $|L_N|\le C^N |Y|^{-C N}$ for $N\ge1$.

## Proof

On a small complex disk about $\tau_0$ the tie preimages continue as a finite list $(X_j(\tau),Y_j(\tau))$ holomorphic and pairwise distinct as ordered pairs. This follows from the local inverse at every preimage, and compactness excludes any additional tie preimage on a sufficiently short arc. Continue the chosen real preimage as index 1. Since $\tau$ is fixed, the $X_j(\tau)$ themselves are distinct. In particular this construction works also when two preimages differ by $(X,Y)\mapsto(-X,-Y)$ and have the same product $w$. Use the polynomial
\[
             Q(\tau,X)=\prod_{j\ne1}
                           \frac{X-X_j(\tau)}
                                {X_1(\tau)-X_j(\tau)}.
\]
Its coefficients are holomorphic on a fixed neighborhood. Replace each by the Taylor polynomial of order $N$ at $\tau_0$. Call the result $Q_N$. On a smaller fixed closed complex disk the approximation error is $\le C e^{-cN}$ for $|X|\le1$ by Cauchy's estimates, and $Q_N$ is bounded there. On $|\tau|=1$ the crude bound on this polynomial is $C_1^N$ for $|X|\le1$. On $|\tau|$ arbitrary it is at most $C_1^N(1+|\tau|)^N$, with an enlargement of $C_1$.

Multiply by (1). On $|\tau|=1$ outside that smaller disk the base of (1) has modulus bounded by a fixed number strictly below one. Take $q$ large enough to dominate $C_1^N$ there with exponential slack. On the smaller disk intersected with the circle the base is between zero and one. Thus on the selected arc the product agrees with (1) to exponential precision, and on every other tie above this arc of the ratio circle it is exponentially small. This uses the polynomial $Q$ itself for interpolation. Add the same expression with the arguments exchanged, choosing the two ratio arcs disjoint. This proves the asserted tie statements, and on the torus both summands are bounded independently of $N$. The arbitrary-radius estimate for $Q_N$ and the powers of $\tau$ in (1) give the ordinary boundary estimate.

## A contour consequence

If $K(X,Y)$ is symmetric and holomorphic near the truncated active pieces, then on the cut $X=e^{-s}\xi$ for small regular $s$ we have
\[
   \int_{\mathbb T}\sum_{j=1}^d
             K(e^{-s}\xi,Y_j(e^{-s}\xi))\,d\ell(\xi)
                 =\frac1{4\pi}\int_{\rm ties} K(X,Y)\,d\nu .        \tag{2}
\]
Indeed integrate $K\,d\log X/i$ on the portion $t(X)\ge s$, $t(Y)>t(X)$. It is relatively compact, and the cut integral in positive angular orientation equals the integral on the ties with their reverse boundary orientation. Exchange reverses the tie orientation and preserves $K$, so half of $K(d\log X-d\log Y)/i$ can be substituted there. The latter difference is the angular parameter of $\tau$ along a tie. The isolated crossings can be cut off by small disks, giving no endpoint terms. This is the same calculation as NLG49-2 §1 with a general symmetric test.

The Laurent growth in the ordinary sector is essential to this construction. Substituting the torus bound on that sector would discard exactly the ordinary response to be tested.
