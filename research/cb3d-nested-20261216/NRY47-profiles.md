# NRY47-1. Terminal ordinary profiles cannot have an unanchored coincidence curve

Work on the one-sheet surface of NRS-8 with $D=\mathbb C\setminus L$, $L$ a nondegenerate full continuum compactly inside the signed material. Use a finite genuine terminal diagram of N347, with the two actual physical entries, ordinary finite-clock Brownian laws, and finite limiting anchors. In particular a path between two ordinary marks in N369 qualifies. Choose any two low slots, allowing the **same** slot. Use the signed physical arguments $a,c$ of these slots without changing the signs in the equation
\[
                  Z_{at}=V(a,t)Z,\qquad
          V(a,t)=h^2+(4(t-a)^2)^{-1},\qquad h=k/2>0 .
\]
Let $Z(a,t),\widehat Z(c,s)$ denote any of their actual **full** ordinary test profiles on prescribed compact ordinary tubes, as in N323 §1. They include the true weighted cosine with the anchor determination and either sign of the weighted entire half-sum of the true physical waves. Allow either overall sign too. Use fixed nonzero $\theta$ from any countable list. Write $Z_*,\widehat Z_*$ for their limits in the test variables.

Almost surely, on disjoint ordinary test disks the equation
\[
                        Z_*(t)=\theta\widehat Z_*(s)                 \tag{1}
\]
has a **discrete** set of solutions. No condition that the profiles have ordinary zeros, or that any proposed coincidence map matches zeros, is needed. When the two low slots differ as germs, the conclusion also holds without disjointness. All assertions here are on the actual terminal motion. No uniform exclusion at a prescribed exceptional end is claimed.

## 1. From a terminal coincidence to an ordinary family

On any compact ordinary test system, the full profiles have limits on the terminal path. Indeed use the anchored mixed equation $d(Z^0)_t=V Z^0\,da$ for the weighted cosine, with limiting finite anchor input and fixed test tubes. The bounded-coefficient, finite-clock localization for the derivative in NUC44-5 §1 applies, and the remaining entire terms are regular. The limits are nonconstant and no component is constant. For instance use the countable test of vanishing in one derivative at each rational point in a disk. A vanishing limit of such a scalar along a final portion forces the germ to vanish identically by point polarity as in N161. If a component were constant throughout the limiting disk, all these identities would hold on the same late chart by uniqueness. They contradict the opposite growing directions of the ordinary profiles at infinity in N347 §3, N323 §1. These arguments use Brownian clocks of the projections only up to their actual stops, with countable restarts as in N361.

If (1) has a nonisolated solution in the indicated open disks, it has a nonconstant local curve of coincidences since both sides are holomorphic and nonconstant. Both projections of this curve are nonconstant. On a smaller product take a regular graph with a nonvanishing derivative of the first component in $s$. Use a rational test $t_0$ in the open image and a rational small $s$-disk containing its value, with the first-component inverse selected by one simple zero in this disk and none on its boundary. These choices persist on the late motion. The scalar inverse at $t_0$ and its derivatives are holomorphic functions of the actual test profiles on the open chart, e.g. by the contour formula for the isolated simple root. The second-component residual and **all** its $t$ derivatives at $t_0$ tend to zero. Each must thus vanish as a germ by the same point-polarity test. Countably many disks, signs, determinations, restarts and derivative orders suffice. Vanishing as germs continues along the common late chart, so no uniform neighborhood for infinitely many separate stopping times is required.

Using $a$ as local parameter at an ordinary point of this chart gives, with $c=c(a)$,
\[
                         Z(a,t)=\theta\widehat Z(c(a),s(a,t)) .      \tag{2}
\]
The parameter can be chosen where $\lambda=c'(a)\ne0$. If using distinct slots choose $c(a)\ne a$. We shall rule out (2) except for $c=a,\ s=t$.

## 2. The missing determinant constant

Freeze a generic ordinary $a$ for (2), write $P(t)=Z(a,t)$, and define
\[
 K(t)=Z_a(a,t)-\theta\lambda\widehat Z_c(c,s(a,t)),\qquad
 H(t)=\det(P,P').
\]
Derivative in $a$ gives tangency of $K$ to $P'$. The mixed equation gives
\[
 K'=\big(V(a,t)-\lambda V(c,s)s_t\big)P,\qquad
                       C=\det(P,K)=\text{constant}.
\]
$H$ is not identically zero, by the two different growing directions on the large two-turn end. Unlike N347, there need not be a known matched ordinary zero giving $C=0$. Suppose $C\ne0$. On the regular chart
\[
 K=C P'/H,\qquad
 \lambda\,d j_c(s)=
 \left(V(a,t)-C\,\frac{\det(P'',P')}{H^2}\right)\,dt=\omega(t),
 \qquad j_b(t)=h^2(t-b)-\frac{1}{4(t-b)} .                           \tag{3}
\]
Here the right side is meromorphic on the ordinary test cover away from $t=a$. It is not identically zero since $s$ is nonconstant.

We can continue to a small sector at $t=a$. To see this, use the test cover with the actual determinations and delete the isolated zeros and poles of $\omega$, the zeros of $H$, and $a$. Integrate $\omega/\lambda$ on its universal cover with the required initial constant. Delete there the discrete inverse images of critical values of the rational $j_c$. On every remaining path the inverse $s$ continues as a finite ordinary complex variable, avoiding $c$, with nonzero derivative. It stays in $D$. A first contact with $L$ would give an extension of the true second profile by (2), since $s$ is locally invertible at that contact. This violates first inward nonextension at the ordinary anchor $c$, exactly as in N347 §3. This continuation needs no boundary regularity. The extra deletions on the universal cover do not disconnect it.

At $t=a$ the unweighted field is regular on every arriving determination by NRS-8. For generic fixed $a$ its diagonal value is nonzero on each determination. Indeed vanishing identically on an open diagonal patch for either branch of the unweighted field would give identically zero by the regular axial Helmholtz equation. The series in the signed radius $\rho$ has coefficient of order one zero by regularity and the equation, and each higher coefficient is obtained from the coefficient two orders earlier by applying $-(\partial_z^2+k^2)$ and dividing by the square of the new order. Identical vanishing contradicts the growing exterior estimates. Only finitely many branch signs occur, so the excluded diagonal zeros for $a$ are discrete locally.

Put $z=t-a$. On a sector we have $P=z^{1/2}(p+O(z))$ with $p\ne0$, and $H=H_0 z^\ell(1+O(z))$ with $H_0\ne0$, $\ell\ge1$ integer. Thus $C P'/H$ has nonzero vector leading coefficient of order $z^{-\ell-1/2}$. Since $K'$ is a scalar times $P$, (3) gives $\omega/dt$ a pole of order $\ell+2$, strictly above the order two of $V(a,t)$. This computation uses the continued identities where $H\ne0$. Equivalently compute $(C P'/H)'$ there before taking the local expansion. On any fixed bounded-argument sector in a chosen lift the primitive has a nonzero leading term $d z^{-\ell-1}$. In particular such a sector sufficiently near the puncture avoids all the remaining critical-value deletions and can be reached by the preceding continuation.

There are only two inverse types. If $s\to c$, then $s-c=O(z^{\ell+1})$, and the right side of (2) is $O(|z|^{(\ell+1)/2})$ by the other regular diagonal, contradicting $p\ne0$. If $s\to\infty$, then $s$ has nonzero leading term of order $z^{-\ell-1}$. On a smaller ray with $|\Re s|\gtrsim |s|$ one of the two prescribed planes grows exponentially against a remainder of size at most $\exp(C_1\sqrt{|s|})$. This contradicts (2). Hence $C=0$.

## 3. The rigid coincidence

On $H\ne0$, $C=0$ gives $K=0$. Integration yields $j_a(t)=\lambda j_c(s)+b$. The continuation and comparison of N347 §3 apply to this relation, which allows an arbitrary integration constant. In detail, outside the finite critical and pole set continue $s$ by this rational equation. Again it cannot hit $L$ by (2). At large $t$ the inverse tending to $c$ fails by the growing plane and the regular diagonal. On the other inverse $s=t/\lambda+O(1)$ with convergent Laurent correction. On an open sector with $\Re t\gtrsim|t|$, equality of the first components forces $\Re(t/\lambda)=\Re t$ to leading order in every direction there, hence $\lambda=1$. After dividing by the first growing plane, the ratio of the two leading terms differs from one by an exponentially small quantity on the positive ray and is analytic in $1/t$, so it equals one. Continue the same determination and compare the other component on a negative ray. Multiplication forces $s-c=t-a$ identically, using the leading coefficient one and common signs in the two entries. This translation sends $D$ minus finitely many points into $D$. By nondegeneracy and connectedness $L-(c-a)\subset L$, and compactness gives $c=a$. Thus $s=t$ as well, excluded in the claimed cases.

The dependence on the exact unit plane and the true opposite radiation is in the two ordinary large-argument estimates. They have not been extended to genuine mixed examples of a second full wall. The arguments used the full terminal profiles without a free additive displacement. Such a displacement would change (2) and its mixed differentiation.
