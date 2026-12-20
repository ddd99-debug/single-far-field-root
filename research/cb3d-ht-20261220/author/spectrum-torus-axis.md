# A tilted rotational axis at a toroidal exposed patch

For the original one-plane three-dimensional CB problem, consider the two connected exposed faces and the positive planar seam of the half-turn torus template in [core.md](core.md). This author note adds to [the exposed-patch obstruction](one-patch.md) and [the horizontal-line argument](spectrum-skew.md), §5. The new case is a line meeting the incident axis with nonzero vertical and horizontal components. In particular all axes coplanar with the incident axis are covered in the torus template when these results are combined. No arbitrary CB or unrestricted half-turn decision follows.

## 1. Geometric inputs

Assume $A\ne RA=B$ with the actual coefficient-one plane $e^{ikz}$ and equal complete complex FF4. A nonempty open patch on $S_A=\partial A\cap G_B$ is tangent to infinitesimal rotation about the line $l$. We use §§1–2 of [one-patch.md](one-patch.md) with their stated hypotheses. The two exposed faces are connected and adjacent to the connected common exterior. Their analyticity follows from the true interior zero graphs of the opposite fields and propagates tangency on $S_A$ and about $Rl$ on $S_B$. The common jets of the physical fields, transversality and finite order give constant crossing angle on each seam as in R27. An open plane patch on either face is impossible by the supporting-direction argument. The comparison is entirely within the actual unbounded common component.

The two axes meet on the incident line. Put that point at the origin, using $Z$ as the shifted height. Write $e=(a,b,c)$ for a unit vector on $l$ with $c\ne0$, and $(a,b)\ne(0,0)$. Its mate has direction $(-a,-b,c)$. Use only the positive seam, a regular smooth simple closed curve in $y=0,x>0$. Dots denote arclength derivatives. In its orthonormal normal frame $(H,Y)=((\dot Z,0,-\dot x),(0,1,0))$, the rotation vectors
\[
                  (bZ,cx-aZ,-bx),\qquad (-bZ,cx+aZ,bx)
\]
give normal directions
\[
            (cx-aZ,-b r\dot r),\qquad (cx+aZ,b r\dot r),
             \qquad r=\sqrt{x^2+Z^2}.                               \tag{TA1}
\]
These need only be used where nonzero. If $b=0$, on every open arc where $cx\ne\pm aZ$ both planes contain the $y$ direction and the tangent, impossible by transversality. Such an arc exists since the simple closed curve is not contained in two lines. Assume $b\ne0$. If $a=0$, an extremum of $r$ makes both vectors in (TA1) nonzero and collinear since $cx\ne0$, again impossible. Hence $abc\ne0$.

## 2. A strictly convex relation and the direction of travel

Write $x=r\cos\theta$, $Z=r\sin\theta$, so $-\pi/2<\theta<\pi/2$. Set $q=\dot r$ and $\eta=r\dot\theta$, giving $q^2+\eta^2=1$. The ratio of the dot product to the signed normal-plane determinant of the two true normals is constant, say $C$. It is unchanged by the nonzero real scalings in (TA1). When one vector vanishes, the cross-multiplied relation still holds. Therefore
\[
          c^2\cos^2\theta-a^2\sin^2\theta-b^2 q^2
                           =2Cbc\,q\cos\theta .
\]
The quadratic in $\cos\theta$ has negative constant term and only one positive root:
\[
 \cos\theta=F(q)=
 \frac{Cbc\,q+\sqrt{(a^2+c^2)a^2+
                          b^2(a^2+(1+C^2)c^2)q^2}}{a^2+c^2}.       \tag{TA2}
\]
This positive analytic function is strictly convex.

The two values $q=1,-1$ both occur. Indeed a maximum and minimum of $\theta$ are supporting points of the angular sector containing the curve and its bounded interior. The two supporting rays lie on opposite sides of that interior. The unit tangent at either such point is radial, and a consistent orientation of the closed simple curve gives opposite radial senses at the two extrema. For example orient the interior on the left. At the maximum the increasing-angle side is exterior, forcing the tangent to be inward radial. At the minimum it is outward radial. A constant angle cannot occur for the whole curve. Consequently $F(\pm1)\le1$ and strict convexity gives $F(q)<1$ for $|q|<1$.

In fact neither endpoint has value one. If $F(1)=1$, then $F'(1)>0$ by strict convexity and $F(-1)\le1$. Thus $1-q\le C_1(1-F(q))\le C_2\theta^2$ near any point with $q=1$. It follows that $|\dot\theta|\le C_3|\theta|$ there since $r$ is bounded away from zero. Starting from $\theta=0$ forces it to remain zero locally. The identical argument with the reversed sign applies at $q=-1$ if $F(-1)=1$. Every zero would therefore be interior to the zero set; by connectedness this contradicts nonconstant angle. In particular $\sin\theta$ never vanishes.

At $|q|<1$, differentiating (TA2) gives
\[
        -\sin\theta\,\dot\theta=F'(q)\dot q .
\]
The left side is nonzero, so $F'$ has fixed nonzero sign on $(-1,1)$ and every traversal between the endpoints is monotone. Neither endpoint derivative can be zero: on a traversal
\[
                  \dot q^2=\frac{(1-F(q)^2)(1-q^2)}{r^2F'(q)^2}.
\]
A zero of the analytic derivative at an endpoint would contradict bounded $\dot q$. Differentiation of this last formula on a traversal gives $\ddot q\to -q(1-F(q)^2)/(r^2 F'(q)^2)\ne0$ on approach to an endpoint. Hence endpoints met by a traversal are isolated, with no interval of waiting possible. There are only finitely many traversals by boundedness of $\dot q$ and compactness.

## 3. Failure to close

Along each complete traversal the change of $\log r$, in either direction of the traversal, is
\[
       \int_{-1}^1\frac{q}{\sqrt{1-q^2}}\,
                       \frac{|F'(q)|}{\sqrt{1-F(q)^2}}\,dq .         \tag{TA3}
\]
This follows from $d\log r/ds=q/r$ and the preceding formula for $|\dot q|$. If $F'>0$, then $|F'|/\sqrt{1-F^2}$ is strictly increasing by positivity and strict convexity of $F$. If $F'<0$ it is strictly decreasing. Pairing $q$ and $-q$ shows that (TA3) is nonzero with fixed sign. The total change of $\log r$ on a closed curve is zero, a contradiction.

This argument uses angular extrema around the meeting point of the two axes, which need not be inside the curve. The condition $x>0$ is what supplies the single range of angles and the positive root in (TA2). It does not apply to arbitrary axes that are skew to the incident line.
