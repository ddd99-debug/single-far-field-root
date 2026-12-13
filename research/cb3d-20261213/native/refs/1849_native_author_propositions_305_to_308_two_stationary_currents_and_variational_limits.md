# Proposition 305. A compact variational limit for the true phase flow on every full exterior

## statement

Use an original total \(U\) on \(G=G_D\). Put \(\rho=|U|\) and \(b=\Im(\nabla U/U)\), assigning zero on the null set of zeros. For real \(f\ge0\) in \(H^1_0(G)\) with \(\|f\|_2=1,\ fb\in L^2\), set
\[
 E(f)=\int_G\big(|\nabla f|^2+(|b|^2-k^2)f^2\big),\qquad
 L(f)=\sup_{\psi\in C_c^\infty(\mathbb R^3;\mathbb R)}
 \frac{|\int_G f^2 b\cdot\nabla\psi|}{\|f\nabla\psi\|_2}.
\]
Zero denominators contribute zero. For \(\tau>0\) put
\[
       I(\tau)=\inf_f[E(f)+\tau^2L(f)^2].
\]
Then
\[
             \lim_{\tau\to\infty} I(\tau)=
                 \min_{\operatorname{div}(1_G f^2 b)=0} E(f).          \tag{1}
\]
Use \(+\infty\) for the empty class. If the limit is finite, every sequence of asymptotic minimizers as \(\tau\to\infty\) has a subsequence converging strongly in \(H^1\) and in \(L^2(|b|^2dx)\) to a minimizer, with \(\tau L(f)\to0\). All the constrained densities in (1) are supported in a **common bounded region for every original realizer of this same column**.

If the field has no open real zero surface in the fluid, then \(I(\tau)>0\) for each \(\tau>0\), and the right side of (1) is strictly positive or infinite. If the field has a bounded component \(W\) of \(\{U\ne0\}\), the right side is at most zero.

## proof

The incident plane and the exterior field determined by the column give a radius \(R\) beyond which this exterior germ is regular, nonzero and satisfies \(|b-kd|<k/4\). This follows from the differentiated outgoing asymptotic. Every original realizer is in the closed ball of this radius. Otherwise at a maximum-radius point, equality with the germ from the outside along a radial ray would give a zero of the germ. Thus the bounds hold simultaneously outside the ball, by exterior uniqueness.

Normalize coordinates along \(d=e_3\). Use the finite list of linear functions
\[
                     x_3,\quad x_3\pm x_1,\quad x_3\pm x_2 .
\]
For any one \(\ell\), the quantity \(b\cdot\nabla\ell\) is at least \(k/2\) outside the ball. On either of the two tails \(|\ell|>2R\) take a bounded smooth primitive in \(\ell\) of an arbitrary nonnegative test supported on that tail. This is a permissible limit of compact tests using radial cutoffs. Indeed \(f^2 b\) is integrable by Cauchy–Schwarz and the gradients stay bounded. For a stationary density the integral against the gradient is zero, forcing \(f=0\) on either tail. The intersection of the five remaining slabs is bounded.

For compactness let \(L(f_j)\to0\) with bounded \(E(f_j)\). The sequence is bounded in \(H^1_0(G)\), with \(f_j b\) bounded in \(L^2\). Pass to a subsequence with these weak limits, local strong \(L^2\) convergence and almost everywhere convergence to \(f\) after zero extension. The weak limit of \(f_j b\) equals \(fb\) by the almost everywhere convergence and boundedness. Thus \(f_j^2 b\to f^2 b\) distributionally and the latter is stationary. No mass is lost at infinity. Indeed for \(M>R\) take a radial cutoff \(\chi_M\) zero through radius \(M\) and one above \(2M\), with gradient bounded by \(C/M\). Use \(x_3\chi_M\) in the quotient, first cutting off at a still larger radius. Gradients remain bounded independently of both radii and the outer cutoff can be removed for each \(j\) by dominated convergence. It follows that
\[
             \int_{|x|>2M} f_j^2\le C_k L(f_j)
                              +C_k\int_{M<|x|<2M} f_j^2 .
\]
Take \(j\to\infty\) and then \(M\to\infty\). This proves strong global \(L^2\) convergence and normalization of the limit.

The left side of (1) exists by monotonicity and is bounded above by every stationary test energy. If it is finite, asymptotic minimizers have \(L\to0\) since \(E\ge-k^2\). Compactness and weak lower semicontinuity identify the constrained minimum and force convergence of both positive norms in the energy and vanishing of the penalty. Weak convergence then gives the two asserted strong convergences. This argument does not assume bounded drift or an eigenvalue formula on the unbounded physical fluid.

In the absence of a real zero sheet the interior real analytic zero set has local dimension at most one. Here is a useful direct description. Use a nonzero real quadrature. At its zero of order \(m\ge2\) the leading harmonic polynomial has at least two independent gradients of derivatives of order \(m-1\), since a power of just one real linear function cannot be harmonic in that degree. Thus the stratum of exact order \(m\) is locally contained in a smooth curve. At a simple zero the other quadrature on the analytic surface is a nontrivial analytic function on every chart, and its strata are again covered by curves and points by the same derivative test for one nonvanishing derivative. Countable charts suffice. Such a set does not disconnect the fluid, as polygonal paths in overlapping balls can be detoured by choosing intermediate points off the cones of lines from the endpoints through countably many smooth curve pieces. It has zero local \(H^1\) capacity. Indeed compact smooth curve pieces have cutoffs of arbitrarily small energy by a logarithmic radial transition in tubular coordinates, including small balls around endpoints. On a compact part of the closed zero set take a countable covering by the inner neighborhoods with arbitrarily small summable cutoff norms, then a finite subcover.

On the complement one has \((-\Delta+|b|^2-k^2)\rho=0\). The ground state identity there gives
\[
       E(f)\ \ge\ \int_{G\cap\{\rho>0\}}\rho^2|\nabla(f/\rho)|^2 .
\]
To justify passage, truncate \(f\) in height and at large radii, then cut away the own wall in normal collars using the \(H^1_0\) Hardy inequality. These operations converge in both form norms. On the remaining compact part cut away the interior zero set by the capacity construction for bounded tests, with cutoff errors tending to zero in both norms by absolute continuity and boundedness of the test for the gradient error. Internal smoothing and integration by parts give the inequality on passing to the limit locally away from zeros. Equality \(E(f)=0\) would force \(f\) proportional to \(\rho\) on its connected nonzero set, impossible for a normalized \(L^2\) function because \(\rho\to1\). If \(I(\tau)=0\) for a fixed positive \(\tau\), a minimizing sequence would have \(E\to0\) and \(L\to0\), contradicting the same conclusion by compactness.

Finally \(f_0=1_W\rho\) for a bounded nonzero component lies in the form domain before normalization. Use \((\rho-\epsilon)_+\) there with zero extension and let \(\epsilon\downarrow0\), using \(\rho|b|\le|\nabla U|\). The same approximation gives \(1_W U\in H^1_0(W)\) using the bounded local derivative of the real and imaginary parts and cutoff in \(\rho\). Testing Helmholtz on \(W\) gives \(E(f_0)=0\) by \(|\nabla U|^2=|\nabla\rho|^2+\rho^2|b|^2\). Testing with \(U\psi\) and taking the imaginary part gives \(\operatorname{div}(1_W\rho^2b)=0\) on all of space. Normalization proves the last assertion.

# Proposition 306. A strictly negative variation at every drift strength for a true two-wall match

## statement

Suppose the original bodies \(A,B\) are distinct with one common column. For at least one of their full exteriors there is a constant \(c>0\) such that the functional of Proposition 305 satisfies
\[
                 I(\tau)\le -\frac{c}{\sqrt{1+\tau}}\qquad(\tau>0).       \tag{1}
\]
This holds on the \(A\) side whenever \(B\) protrudes into \(G_A\), including at an arbitrary crossing. More generally it suffices that the original total has a bounded nonzero component \(W\) on just one side of a regular open interior zero face. No assumptions on the other zero strata are needed.

## proof

If \(B\) protrudes, join a point of \(B\cap G_A\) to infinity in \(G_A\), ending with an escaping ray. At the last departure from \(\bar B\) there is a smooth wall patch in \(G_A\) with its exterior side belonging to the unbounded common fluid \(E\), by the local one-sided charts. The two fields agree on \(E\). Thus \(U_A=0\) on that patch and some smaller patch is regular since otherwise there would be zero Cauchy data for \(U_B\) there. On \(\partial E\cap G_A\) the field \(U_A\) vanishes everywhere by continuity from \(E\) and the \(B\) trace. The connected nonzero component touching the inner side of the regular patch therefore cannot enter \(E\). It is bounded and occupies only the inner side there. For distinct bodies one of the protrusions exists by regular openness. This argument keeps all bounded common-fluid components.

Take a small real analytic face disk with coordinates \(y\) in a two-dimensional chart and normal distance \(t\) positive into \(W\). Write \(U=t Q(y,t)\), with \(Q\) smooth and nonzero on a slightly larger closed patch. Thus \(\rho=|t|a,\ a=|Q|>0\), and \(b=\Im(\nabla Q/Q)\) extends smoothly across the disk. The identity \(\operatorname{div}(t^2 a^2 b)=0\) gives
\[
                    b\cdot\nabla t=O(|t|).
\]
Here and below constants may depend on this fixed chart. Let \(f_0=\rho 1_W\) before normalization. On the chart \(f_0=t_+ a\). Choose a nonnegative smooth function \(\zeta\) compactly supported in the \(y\) chart, nonzero, and a nonnegative smooth function \(\phi\) supported inside \((-1,1)\) with \(\phi(0)>0\), nondecreasing for negative argument. For \(0<\delta\ll1\) add the compactly supported layer
\[
                 h=\epsilon\delta\,\zeta(y)\phi(t/\delta),\qquad
                 f=f_0+h
\]
with small fixed \(\epsilon>0\). The energy bilinear term is
\[
          E(f_0,h)=-\epsilon\delta\,\phi(0)\int a(y,0)\zeta(y)\,dS_y
\]
by integration on the positive side using the equation for \(\rho\). Since \(|E(h)|\le C\epsilon^2\delta\) and \(E(f_0)=0\), choose \(\epsilon\) so that \(E(f)\le-c_1\delta\).

We claim the full weighted gradient quotient satisfies
\[
                            L(f)^2\le C\delta^5                         \tag{2}
\]
using the same formula before normalization. The current of \(f_0\) is stationary by Proposition 305. Only \(D=f^2-f_0^2\) in \(|t|<\delta\) contributes. With \(J\) the coordinate volume factor and \(b^t,b^\parallel\) the normal and coordinate tangential components, its pairing against a gradient is
\[
 \int JD b^t\partial_t\psi\,dy\,dt+
                      \int JD b^\parallel\cdot\partial_y\psi\,dy\,dt .
\]
The first is bounded by \(C\delta^{5/2}\|f\nabla\psi\|_2\), since \(0\le D\le f^2,\ f\le C\delta\) in the layer and \(b^t=O(\delta)\). For the second put
\(R=\operatorname{div}_y(JD b^\parallel)\).
Angular integration by parts in the chart uses only compactly supported coefficients. We have
\[
           |R|\le C\delta f\quad(|t|<\delta),\qquad
           |R|\le C\delta^2 .
\]
Indeed \(|\partial_y f_0|+|\partial_y h|\le C\delta\) there, and all fixed geometric derivatives are bounded.

For each positive \(u\in[u_0,2u_0]\) in a fixed inner subcollar with \(\delta<u_0\), write
\(\psi(y,t)=\psi(y,u)-\int_t^u\partial_s\psi(y,s)\,ds\).
Average in \(u\) over that interval. For the first term undo the tangential integration by parts, obtaining a coefficient \(\int JD b^\parallel dt=O(\delta^3)\) paired with the averaged tangential derivative. Since \(f\) is bounded below on that fixed subcollar over the relevant compact base, the cost is at most \(C\delta^3\|f\nabla\psi\|_2\).

For the second term the coefficient at \(\partial_s\psi\) is, up to a factor in \([0,1]\), the cumulative integral
\[
                  K(y,s)=\int_{-\delta}^{\min(s,\delta)} R(y,t)\,dt,
                 \qquad -\delta\le s\le 2u_0 .
\]
For \(-\delta\le s<0\) we have \(f(y,t)\le f(y,s)\) for \(t\le s\) in the layer, and for \(0\le s\le\delta\) we have \(f(y,t)\le C f(y,s)\) for \(-\delta\le t\le s\). To see the latter, \(f(y,s)\ge c(s+\epsilon\delta\zeta(y))\) on the entire positive half-layer using positivity of \(\phi\) near zero and the term \(sa\) farther in. Thus \(|K|\le C\delta^2 f\) on the layer. Beyond it \(|K|\le C\delta^3\) and \(f\ge c s\). With the quotient zero where both vanish,
\[
              \int |K/f|^2\,dy\,ds
                  \le C\left(\delta^5+\delta^6
                                  \int_\delta^{2u_0}s^{-2}\,ds\right)
                  \le C'\delta^5 .
\]
This completes the Cauchy–Schwarz estimate (2). No tangential first integral or lift of phase is required.

The \(L^2\) norm stays between two positive constants. Both energy and squared quotient are homogeneous of degree two. Choose \(\delta=c_2(1+\tau)^{-1/2}\) with \(c_2>0\) small so the penalty is at most \(c_1\delta/2\). Normalization proves (1).

The estimate distinguishes a transmitting zero face from an ordinary part of the material wall in this variational test. The test uses \(b\) on the full own exterior. Its value is not supplied by knowledge of the common unbounded fluid alone.

# Proposition 307. Two velocities and their bracket span almost everywhere for every oblique axis

## statement

In the true experiment let \(a=|U|^2,\ b=\Im(\nabla U/U)\) off the zeros. For **any** fixed real unit \(e\) with \(0<|e\cdot d|<1\) put
\[
                     c=\nabla a\times e .
\]
On almost all the own exterior, \(b,c,[b,c]\) span \(\mathbb R^3\), where the bracket is \(b\cdot\nabla c-c\cdot\nabla b\). In particular this holds almost everywhere in each bounded nonzero component as well. Both velocities preserve the same density \(a\), and each is computed from the single physical field.

## proof

The equations give \(\operatorname{div}(a b)=0\) and \(a c=\tfrac12\nabla(a^2)\times e\), so both currents are solenoidal. Put \(j=a b\), real analytic throughout the connected fluid. There
\(\det(j,c,[j,c])=a^2\det(b,c,[b,c])\) off zeros. It suffices to prove the latter determinant is nonzero somewhere at the real end.

Write \(x=r\theta,\ \mu=d\cdot\theta,\ \chi=1-\mu,\ w=\theta-d,\ A=F/(4\pi)\), and
\[
                 H=A(\theta)e^{ik(r-d\cdot x)} .
\]
The fixed compact layer gives
\[
       a=1+2\Re H/r+O(r^{-2}),\quad
       b=kd+k(\Re H)w/r+O(r^{-2}),\quad
       c=-2k(\Im H)(w\times e)/r+O(r^{-2}).
\]
These expansions are differentiable, with remainders of the indicated orders after fixed Cartesian derivatives. More precisely the next term of \(a\) is \(r^{-2}\) times a smooth function of \(\theta\) and the periodic phase \(k(r-d\cdot x)\), with remainder \(O(r^{-3})\) through two derivatives. This follows by expanding the distance of a bounded source for large \(r\) and integrating. In particular two differentiations of the next term contribute at order \(r^{-2}\) only a multiple of \(w\otimes w\).

Fix \(\theta\ne d\) with \(A(\theta)\ne0\). Along a sequence \(r\to\infty\) take \(H=i h\), \(h=|A(\theta)|>0\). Then \(c\cdot\nabla b=O(r^{-3})\), as the leading derivative matrix of \(b\) is proportional to \(w\otimes w/r\) and \(c\) is perpendicular to \(w\) to first order. Also \(b\cdot\nabla c=k\,(\nabla\partial_d a)\times e+O(r^{-3})\). Modulo a multiple of \(w/r^2\),
\[
 \nabla\partial_d a
     =-\frac{2kh}{r^2}
          \big[d-\mu\theta+(\mu-1)(\nabla_{S^2}\log|A|-\theta)\big]
          +O(r^{-3}).
\]
Indeed differentiate \(-2k(\mu-1)\Im H/r\) and note that the gradient of the fast phase is parallel to \(w\). The other terms of \(\partial_d a\) are of order \(r^{-2}\) with fast derivatives only along \(w\). The bracketed vector differs from
\(\chi(d+\theta-\nabla_{S^2}\log|A|)\) by a multiple of \(w\).

Suppose the bracket determinant vanishes identically. The order \(r^{-3}\) coefficient at these radii then implies
\[
           (e\times w)\cdot\nabla_{S^2}\log|A|
                         =2(e\times\theta)\cdot d.                   \tag{1}
\]
In fact the determinant of \(d,w\times e,V\times e\) is
\((d\cdot e)(e\times w)\cdot V\), and \(d\cdot e\ne0\). The amplitude is not identically zero by Rellich and the nonzero incident trace. Write \(s=(e\times\theta)\cdot d\) and \(X=e\times w-s\theta\), the tangential projection of \(e\times w\). Then \(X\chi=-s\chi\). Equation (1) gives
\[
                          X(\chi^4|A|^2)=0                            \tag{2}
\]
also through angular zeros by continuity.

Use stereographic coordinates \(u=\theta_\top/\chi\) in the real plane \(d^\perp\), with \(\top\) denoting orthogonal projection there. Thus
\[
  \chi=\frac{2}{1+u^2},\qquad\theta=d+\chi(u-d),\qquad
  Xu=(d\cdot e)\,d\times(u-u_0),\qquad u_0=-e_\top/(d\cdot e).
\]
For the last formula differentiate \((\theta-d)/\chi=u-d\), giving \(e\times(u-d)-(s/\chi)d\), and take the tangential projection. Hence (2) makes the intensity with this weight rotation invariant about \(u_0\ne0\).

Complexify the two coordinates of \(u\), using bilinear squares. By the compact layer \(A\) is holomorphic on the entire complex unit quadric, and so is \(A^\sharp(\theta)=\overline{A(\bar\theta)}\). The function
\[
          J(u)=\chi^4 A(\theta(u)) A^\sharp(\theta(u))
\]
is holomorphic off \(1+u^2=0\). The rotation equation holds holomorphically there by uniqueness from the real plane. This forces
\[
                          J(u)=G((u-u_0)^2)
\]
for an **entire** one-variable \(G\). To see this set \(z_\pm=(u-u_0)_1\pm i(u-u_0)_2\). For each nonzero \(q=z_+z_-\) the fibre is \(\mathbb C^*\) minus at most finitely many points, since substituting \(z_-=q/z_+\) in \(1+u^2\) gives a nonzero Laurent polynomial with nonzero linear coefficient from the real \(u_0\ne0\). The fibre is connected and the rotation vector spans its complex tangent, so \(J\) is constant there. Regular local sections give holomorphy in \(q\). A section with fixed nonzero \(z_+\) avoiding the cut at \(z_-=0\) extends the same function across zero. This also verifies the relation everywhere on the complement by continuity.

Now take \(u=u_0+\sqrt q\,v\) for one fixed real unit vector \(v\) of the coordinate plane. As \(|q|\to\infty\) in every complex direction, \(1+u^2=q+O(\sqrt{|q|})\) and \(\theta(u)\to d\) uniformly. Thus \(G(q)=O(|q|^{-4})\). Liouville's theorem forces \(G=0\), a contradiction. The exterior determinant is therefore nontrivial, and the connected real analytic identity principle for \(\det(j,c,[j,c])\) proves the assertion everywhere up to a null set.

# Proposition 308. Zero or divergence for a two-current variational test on arbitrary realizers

## statement

Fix any one of the oblique axes of Proposition 307. In Proposition 305 also form \(L_c\) by replacing \(b\) in the quotient by \(c=\nabla|U|^2\times e\). Put
\[
            I_e(\tau)=\inf_f\big[E(f)+\tau^2(L(f)^2+L_c(f)^2)\big].
\]
Then exactly the following alternatives hold on the full true exterior.

* If there is no bounded connected component of \(\{U\ne0\}\), then \(I_e(\tau)\to+\infty\).
* Otherwise \(I_e(\tau)\to0\). The normalized nonnegative simultaneous stationary amplitudes are exactly
\[
                 f=\sum_W a_W 1_W |U|,\qquad
           a_W\ge0,\qquad \sum_W a_W^2\int_W |U|^2=1,               \tag{1}
\]
where \(W\) ranges over finitely many bounded components. These all have energy zero. The distance of every asymptotically minimizing sequence to this set tends to zero in the joint form norm.

For an actual distinct equal-data pair the second alternative holds on each side into whose fluid the other solid protrudes. On each such side, for some \(c_*>0\) and every \(\tau>0\),
\[
                   I_e(\tau)\le-c_*(1+\tau)^{-1/2}.
\]
The constants can be taken independent of the choice of oblique axis for a fixed pair.

## proof

The additional velocity is bounded, and its density current \(a c\), with \(a=|U|^2\), is divergence free. Compactness in Proposition 305 applies unchanged to bounded-energy sequences for which both quotients tend to zero. In particular \(\operatorname{div}(1_G f^2 c)=0\) passes to the strong \(L^2\) limit by boundedness. Thus the monotone limit is the minimum of \(E\) subject to both equations, or infinity if there is no normalized admissible test solving both.

On any open nonzero component write \(H=f^2/a\), locally in \(W^{1,1}\). The two equations give \(b\cdot\nabla H=c\cdot\nabla H=0\) distributionally, since \(a\) is smooth and strictly positive there and preserves both velocities. Commuting these two smooth derivations of distributions gives \([b,c]\cdot\nabla H=0\) as well. This last equation is again a first derivative of a \(W^{1,1}_{\rm loc}\) function. Proposition 307 now gives \(\nabla H=0\) almost everywhere on that entire component. Thus \(H\) is constant there. The unique component reaching infinity contains a full exterior end, and its constant has to be zero by integrability.

All other components are in a fixed ball. Each \(1_W U\) is a zero-extended Dirichlet eigenfunction by the cutoff argument in Proposition 305. There can be only finitely many, since after \(L^2\) normalization these functions would otherwise be orthonormal on this ball with bounded \(H^1\) norm, contradicting compact embedding. For each such component, \(a1_W b\) is solenoidal on all of space by Proposition 305. Also
\[
       a1_W c=\tfrac12\nabla(1_W a^2)\times e
\]
distributionally, by zero trace or the same cutoff. Hence both equations hold for (1). The zero-set complement has full volume, so no additional terms are possible for an admissible density. The energy vanishes by the corresponding local energy equalities and disjointness. Strong subsequential convergence in the form norm now follows as in Proposition 305, proving the distance assertion.

Finally in the physical variation of Proposition 306 we have \(a=t^2|Q|^2\) near the regular face. Thus \(c\) is smooth across the face with \(c\cdot\nabla t=O(t^2)\). The entire estimate (2) there applies to \(L_c\), since it only used the vanishing normal component, bounded smooth coefficients and stationarity of the initial density. The bounds are uniform in \(|e|=1\). Shrinking the fixed prefactor of \(\delta\) in that proof establishes the strict estimate with both penalties.

This is a test on continuations through the whole candidate fluid. On the common unbounded nonzero component alone the stationary probability in (1) is never visible. No equality of the two own-fluid infima has been assumed.
