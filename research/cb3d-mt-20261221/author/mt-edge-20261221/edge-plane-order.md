# A mandatory reversal of wall order near a flat orthogonal jet

This author argument uses the cylinder estimates of **signed.md**, §§1–4, in mt-20261221 and the contact propagation and infinity argument of **cost2-normal.md**, §§3–5, in mt-cost-20261221. It treats either order, including arbitrary changes of sign of the displacement of the crossing curve. We do not assume that the comparison under the second reflection has an escape path to infinity.

## 1. Statement and the formal condition

Let $A$ be a legal sound-soft material, with true total $U=e^{ikd\cdot X}+v$ and $v$ outgoing. Use orthonormal coordinates $(a,u,s)$ at $P=0$ (or centered at $P$ with the constant incident translation phase retained). The actual fluid locally is $a>H(u,s)$, with $H$ smooth and its Taylor jet at zero identically zero. For a fixed $|\eta|=1$ put $V=\Re(\eta U)$ and $R(a,u,s)=(a,-u,s)$. Suppose the one-sided wall jet of $V$ satisfies
$$
        V(a,0,s)=0\quad\text{as a formal series},\qquad
        \partial_u\partial_a V(P)\ne0 .                          \tag{O1}
$$
Then in every neighborhood of $(u,s)=0$ the function
$$
                         H(u,s)-H(-u,s),\qquad u>0,              \tag{O2}
$$
takes both strictly positive and strictly negative values.

In particular, formal evenness under the original exchange $M(a,u,s)=(u,a,s)$ gives the first condition in (O1), since the formal trace on $a=0$ vanishes. The latter follows from the actual Dirichlet trace and the flat jet of $H$. The second condition is the simple transverse pressure slope, for instance when the first nonzero pressure term is $u$. The conclusion applies already to the all-order real readings (9) of the prompt whenever they give this formal evenness. At an exposed transverse crossing of two true equal-data competitors, a second wall with zero jet relative to its tangent plane $u=0$ gives the same first condition by equality of the one-sided field jets from the common open sector. No equality on a hidden component is used.

The discrepancy
$$
                    W(a,u,s)=V(a,u,s)+V(a,-u,s)
$$
has zero jet at $P$: the even-in-$u$ formal part has zero trace on $u=0$ by (O1), zero $u$-derivative there by parity, and the Helmholtz equation recovers all remaining orders. It solves the homogeneous equation on
$$
              a>h_*(u,s):=\max(H(u,s),H(-u,s)).
$$
We may use smooth local extensions of the individual fields for evaluating estimates and jets on their closed sides, never for assigning an equation beyond those sides. In particular, $W$ is the restriction of a smooth flat function, and its individual derivatives on the closed common side are unambiguous.

## 2. A rounded comparison graph and the quadratic sign error

By reversing $V$ if necessary arrange $\partial_u\partial_a V(P)>0$. Write
$$
      V(a,u,s)=(a-H(u,s)) Q(a,u,s),\qquad Q_u\ge c>0              \tag{O3}
$$
near $P$, with a smooth $Q$ obtained by integrating $\partial_a V$ in the normal graph direction. The bound holds after shrinking the box by the slope hypothesis and $\nabla H(P)=0$.

Suppose an order persists. Choose $\sigma\in\{1,-1\}$ with
$$
         D(u,s)=\sigma (H(u,s)-H(-u,s))/2\ge0\quad(u\ge0),
                \qquad d(s)=D_u(0,s)=|H_u(0,s)|.
$$
The formula for $D$ defines an odd smooth function for signed $u$; $d$ is smooth and flat in $s$ by the fixed order. The signed field to be estimated is $w=-\sigma W$. For $u>0$, if $\sigma=1$ then $h_*=H(u,s)$ and the trace of $w$ is $-2D(u,s)Q(h_*,-u,s)$. If $\sigma=-1$ then $h_*=H(-u,s)$ and the trace is $2D(u,s)Q(h_*,u,s)$. The two traces are even in $u$. Put
$$
                       a_0(s)=H(0,s),\qquad q_0(s)=Q(a_0(s),0,s).
$$
On a sufficiently small fixed box $|h_*-a_0|\le o(1)|u|$, with the $o(1)$ as small as needed compared with $c$ and the bound on $Q_a$. Thus by (O3), for $u>0$,
$$
             Q(h_*,-u,s)\le q_0(s)-cu/2,\qquad
             Q(h_*,u,s)\ge q_0(s)+cu/2 .
$$
It follows in **both** orders, using $0\le D(u,s)\le C u$, that
$$
             w(h_*,u,s)^-\le C |q_0(s)|^2
                             {\bf1}_{\{|u|\le C|q_0(s)|\}},      \tag{O4}
$$
where $x^-=\max(-x,0)$. In particular we have not assumed either trace has a strict sign, or that the position of its sign change is known from the formal jet.

The upper envelope $h_*$ may have a linear cusp. Let $\phi$ be the convolution of $|u|$ with a smooth nonnegative even probability kernel supported in $[-1,1]$. It is smooth, even, at least $|u|$, and equal to it outside that interval. Write $\delta=s^6$, $\phi_\delta(u)=\delta\phi(u/\delta)$ for $s\ne0$ and $\phi_0(u)=|u|$. Set
$$
   h=h_*+d(s)(\phi_\delta(u)-|u|).
                                                                    \tag{O5}
$$
Then $h\ge h_*$, with $0\le h-h_*\le C\delta d(s)$ supported in $|u|\le\delta$. Moreover $h\in C^{1,1}$ and obeys (S1) of **signed.md**. Indeed
$$
     h=\tfrac12(H(u,s)+H(-u,s))
                +[D(|u|,s)-d(s)|u|]+d(s)\phi_\delta(u).
$$
The bracket is $C^2$ across $u=0$ since the odd expansion after removing the linear term starts at order three. Its derivatives through order two are flat at the origin, using the flat derivatives of $D$ and $d$. On $|u|\le s^6$ the derivatives through order two of the scaled smooth profile have at worst fixed inverse powers of $|s|$, absorbed by flatness of $d$ and its derivatives. Outside that strip the product is $d(s)|u|$ and is smooth away from $u=0$. These bounds extend the first and second derivatives continuously at $(0,0)$ with value zero, and give all the required power bounds there.

At $X_0=(a_0(s),0,s)$, actual one-sided derivatives give the two identities
$$
          W_a(X_0)=2q_0(s),\qquad
          W_{uu}(X_0)=-2H_{uu}(0,s)q_0(s)-4H_u(0,s) Q_u(X_0).
                                                                    \tag{O6}
$$
They follow by differentiating (O3) before evaluating at the wall, with the second reflected term contributing the same second derivative. Thus $q_0$ is flat in $s$ and $|q_0|+d\le C(|W_a(X_0)|+|W_{uu}(X_0)|)$. Replace $X_0$ by $\bar X=(h(0,s),0,s)$. The change in each derivative is at most $C\delta d$ by the smooth fixed-order bounds. Absorb this term into the left side by shrinking the box to get
$$
       |q_0(s)|+d(s)\le C\big(|W_a(\bar X)|+|W_{uu}(\bar X)|\big).
                                                                    \tag{O7}
$$
This estimate is important because only the region $a>h$ will enter the cylinder norm.

At $X=(h(u,s),u,s)$, Taylor's formula along the $a$-direction, using the derivative at the **upper** endpoint, gives
$$
 w(X)^-\le w(h_*,u,s)^-
       + C\big(\delta d(s)|W_a(X)|+\delta^2 d(s)^2\big)
                                     {\bf1}_{\{|u|\le\delta\}}.   \tag{O8}
$$
All terms on the right vanish unless $|u|\le C |s|^6$, by (O4) and flatness. In particular the rounded comparison has only a quadratic error in derivatives of the very same discrepancy on its own closed side. No estimate for a second phase or a continuation of the equation through a hidden wall is required.

## 3. Interpolation on a small physical ball

At a boundary point $X$ in (O8) let $r=(u^2+s^2)^{1/2}$, sufficiently small and positive. On the support on the right, $|X-\bar X|\le C r^6$ by the graph slope bound. Define
$$
 I(X)=\int_{B(X,r^4)\cap\{a>h\}} |W(X')|\,dX'.
$$
This is $O_N(r^N)$ for every $N$ by flatness, since all its points have norm $O(r)$. We prove
$$
           |\partial^\lambda W(Y)|\le C I(X)^{2/3},
            \quad Y=X,\bar X,\quad |\lambda|\le2,              \tag{O9}
$$
on that support. Each $Y$ has a fixed interior cone above the graph since the slope of $h$ is bounded. In such a cone truncated at radius $\rho\le r^4/2$, expand the ambient smooth extension at $Y$ through degree eleven. On a fixed unit cone all the coefficients of a polynomial of degree at most eleven are bounded by a constant times its $L^1$ norm, by finite-dimensional norm equivalence and the open interior. Scaling and the bounded twelfth derivatives show
$$
   |\partial^\lambda W(Y)|\le C\left(
               \rho^{-3-|\lambda|} I(X)+\rho^{12-|\lambda|}\right).
$$
If $I>0$ take $\rho=I^{1/15}$, allowed by flatness uniformly at small $r$. If $I=0$ use the same estimate as $\rho\downarrow0$. This proves (O9), since $(12-2)/15=2/3$. The cone and Taylor estimate require no higher derivatives of the rounded graph.

Combining (O4), (O7), (O8), (O9) gives, on the whole graph at sufficiently small radii,
$$
                w(X)^-\le C I(X)^{4/3}\le C r^{60} I(X).          \tag{O10}
$$
The last inequality uses flatness of $I$ once more. The exponent $60$ serves only to match the cylinder estimate.

## 4. Absorbing the signed error in the cylinder

Apply the flattening and notation of **signed.md** to $w$ in $a>h$. Thus $b=a-h(u,s)$, $(b,u,s)=e^{-t}\theta$, $v$ is the transformed field, $g$ its equatorial trace, $n$ is large odd, $T=(\log n)/2$, $\tau=n-1/2$, $Z=e^{\tau t}\chi v$ and $A_n=C_0^n n^{n/2}$. Here we use
$$
         M_n=\int_{\partial\mathcal C} e^{nt}\chi |g|,\qquad
         L_n=\int_{\partial\mathcal C} e^{nt}\chi g^- .
$$
The estimate (S4) is unchanged with $M_n$ so defined, because it bounds the boundary integral by absolute values. We claim
$$
        L_n\le A_n+
             C e^{-(60+3-1/2)T}\|Z\|_{2+4/3}.                   \tag{O11}
$$
On $T\le t\le T+2$ the bound follows from local boundedness of $w$ by enlarging $C_0$. For $t\ge T+2$ and $r=e^{-t}$ all points of the integral $I(X)$ have flattened radius within $C r^4$ of $r$ by the Lipschitz coordinate map. Thus $|t'-t|\le C r^3$ throughout, $\chi(t')=1$, and $n|t'-t|\le C$ since $n\le r^{-2}$. The flattening has unit volume Jacobian before the change to cylinder variables. Consequently
$$
             I(X)\le C r^{3+\tau}\|Z\|_{2+4/3}.
$$
In this bound the $L^1$ norm of $Z$ on the slab $|t'-t|\le1$ is bounded by its sum-space norm by Hölder applied to each part of a decomposition, since slab volume is uniformly bounded. Multiplication of (O10) by $e^{nt}$ and integration in $t$ and over the finite equator prove (O11).

The boundary conormal multiplier of the test $\Phi_n$ in (S5), with sign chosen positive, lies between $\frac12 e^{nt}$ and $C e^{nt}$ in the cutoff region, by its normalization and the coefficient bounds there. The signed boundary term is therefore at least $\frac12 M_n-C L_n$. Keeping the other estimates of (S4)–(S5) gives
$$
 \begin{split}
   \|Z\|_{2+4/3}&\le C n^3 (M_n+A_n),\\
   \tfrac12 M_n&\le A_n+C L_n+
              C n^6 e^{-(60-1/2)T}\|Z\|_{2+4/3}.
 \end{split}
$$
Use (O11) and absorb just as in (S5) to get (S6), namely $M_n+\|Z\|_{2+4/3}\le C_1^n n^{n/2}$. The cone and holomorphic-sector argument of §4 of **signed.md** now applies without change, since it uses only (S6), the equation on the true comparison side and fixed local boundary bounds. It yields $w=0$ on an open fluid neighborhood in that side.

## 5. The second reflection and the original plane

The fields $V$ on $G_A$ and $-V\circ R$ on $G_{RA}$ coincide in the component of the common fluid containing the local comparison neighborhood, by interior unique continuation. Its boundary contains $P$ because the connected local epigraph $a>h_*$ contains the comparison side and approaches $P$. The two actual walls have identical Taylor jets and the same fluid orientation there. Neither real field is identically zero, by (O1).

The contact propagation of **cost2-normal.md**, §§3–4, applies to this particular component and shows $A=RA$, with the equality of these two real fields throughout $G_A$. To specify the input to that propagation, local separation of the two graphs arbitrarily near the contact would, on one strict-order open subset approaching the point, give a vanishing trace of the second field at both graphs by the equality already proved above them. Taylor's formula across the gap makes the normal derivative on the second graph equal to the gap times a smooth bounded factor with each fixed derivative bounded. All its jets therefore vanish at contact, contradicting finite boundary order. Equality and orientation of the germs propagate by the open and closed argument on the two connected walls. In particular there is no assumption that the original comparison component was unbounded.

Finally the plane direction need not be invariant under $R$. As in §5 of **cost2-normal.md**, take a unit vector parallel to its fixed plane and perpendicular to $d$. Along parallel lines escaping to infinity the two incident phases are constant and the scattered fields decay. Hence $\Re(\eta(p+p\circ R))=0$ everywhere. The outgoing sum $\eta(v+v\circ R)$ then has zero real part in the full exterior; zero imaginary flux and Rellich's lemma make it identically zero. The zero Dirichlet traces would force $p+p\circ R=0$ on the complete wall. This sum is a nonvanishing exponential factor times $2\cos(k u\,d\cdot e_u)$, whose zero set cannot contain a compact connected embedded boundary surface without boundary. This contradiction proves the asserted reversal in (O2).

The proof uses the slope at one point and the full formal flatness of the second-reflection discrepancy. It does not exclude a wall whose order in (O2) reverses at every scale, and it gives no general uniqueness conclusion.
