# N309. Two separated compact contours for the decaying term at each ordinary low argument

Assume N303. Work in its signed $a,q$ coordinates, with $h=k/2$ and the growing sign positive. This can be arranged also by reversing both coordinates if the other sign grows at the selected record. The field considered here has plane $e^{-k(a+q)/2}$ and the decaying sign. Depending on the reversal, for its scattered term the physical sign at the upper axial end can be either one. Choose $\epsilon=1$ for exterior axial behavior $e^{ks}$ and $-1$ for $e^{-ks}$, with $s=iz$ on that end. For the perpendicular reflection of the real coordinate system the labels of the ends have to be reversed accordingly.

There is a single-valued $f$ holomorphic on $D=\mathbb C\setminus L$, including holomorphy and vanishing at infinity, such that with either determination of the radical the two actual unweighted scattered determinations are
\[
 {\cal G}_{\pm}(q,a)=
 \frac{1}{2\pi i}\int_{\gamma}
        f(\xi)e^{\epsilon k\xi}
        \frac{\exp(\epsilon k\, w_\pm(\xi))}{w_\pm(\xi)}\,d\xi,
       \qquad w_\pm(\xi)=\pm\sqrt{(a-\xi)(q-\xi)}.                  \tag{1}
\]
Here $\gamma$ is a positively oriented smooth Jordan curve in $D$ enclosing $L$ and excluding $a,q$ from its closed interior. It suffices to use exterior Green levels with sufficiently small positive level and to take the radical in the interior of $\gamma$. The determination is transported as a whole, allowing exchange around either axis-coordinate generator. In particular the two compact images $\pm\sqrt{a-L}$ defined using a single analytic branch near $L$ are disjoint at each fixed $a\in D$. For $q=R\tau+o(R)$ with $\Re\tau>0$ one obtains, for either marked derivative $H_j$ of the scattered term and its corresponding unweighted value,
\[
 \limsup_{R\to\infty}\frac{\log^+(|H_j(q,a)|+
                          |{\cal G}_j(q,a)|)}{\sqrt R}
   \ \le\ \max\{0,\max_{\xi\in L}\Re (\epsilon k\,w_j^0(\xi))\},
       \qquad w_j^0(\xi)=\pm\sqrt\tau\sqrt{a-\xi}.                  \tag{2}
\]
The assignment of signs follows the test sector. The two support functions inside (2) cannot have equal values for a positive-length set of directions of $\sqrt\tau$. Equality after clipping at zero is immaterial when the maximum is positive. These are upper bounds at a **fixed ordinary** low position.

## Proof

Take the actual physical scattered restriction $g(s)$ to $q=a=s$ at the upper axial end. By NRS-8 its continuation along the diagonal in $D^2$ is single-valued: both cosine signs change on one generator and the entire term has no monodromy. Put $f(s)=e^{-\epsilon k s}g(s)$. The true outgoing or reverse radiation representation outside a fixed enclosing sphere gives a convergent series in $1/s$ without constant for $f$ near infinity. Indeed in each kernel on this compact source the axial range is $-is$ plus a bounded analytic series in $1/s$ on the upper determination, and the prefactor is $O(1/s)$. The reversed radiation kernel uses the opposite phase with the same analytic bound. Differentiation at a compact source preserves this assertion. The same calculation after reversal of the axis chooses the upper determination for the new coordinates.

For $q=a=s$ near the upper end take $w=s-\xi$. Cauchy's formula on the exterior, using $f(\infty)=0$, gives exactly $g(s)$ on (1). Each elementary kernel is an axisymmetric Helmholtz solution away from its range singularity, since $-i w$ is a complex distance to the axial point $z=-i\xi$. Near an ordinary diagonal point the branch in (1) is regular and even under coordinate interchange, hence the regular axial recurrence determines it from $g(s)$. This proves the identity of that determination as a germ. A circuit of one variable about $\gamma$ changes the sign of every radical, and the true cosine sign changes on that same circuit. Thus analytic continuation in the full exterior of $\gamma$ proves (1) on both determinations. In particular (1) uses the full actual outgoing coefficient. A free entire incident supplement is not absorbed into $f$.

For fixed $a$ take the contour sufficiently close to $L$ to exclude $a$. The two analytic branches of $\sqrt{a-\xi}$ on its closed interior have disjoint compact images of $L$: equality for opposite branches would require equal $\xi$ after squaring and then a vanishing square root. On each fixed such contour $w_j(\xi)=\sqrt R(w_j^0(\xi)+o(1))$ uniformly. Differentiating under the integral in $q$ or multiplying by the weight introduces at worst polynomial factors. The contours decrease to $L$ in the sense that their closed interiors decrease to $L$ as the Green level decreases to zero. This proves (2).

Finally the maximum of the two support functions is that of the compact union after scaling by $k$. For almost every direction there is a unique maximizing point in the union. For example the support as a function of angle is Lipschitz and at differentiability both the support and its derivative prescribe the two orthogonal coordinates of every maximizing point, by comparison with the sinusoid of each point. The two images are disjoint, so a tie is impossible there.

## What still needs proof

The integral may have cancellations. Even if $f$ has a noncontinuable point on the original compactum, it need not be at a support maximum for the direction being tested. More seriously, contours excluding a fixed $a$ do not uniformly exclude the low positions on N303 approaching $L$. Neither a strict growth gap nor a hitting probability at an exposed direction follows from (2). A valid use must control continuation to these low arguments and establish the true growth of the detected term.
