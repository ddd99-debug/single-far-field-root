# Proposition 448. Exact square-root range tests on one side or jointly at the physical rim

## statement

Use the strict nesting or the exposed transverse crossing in Propositions 251–253. Keep \(K=\mathbb R^3\setminus E\) closed, \(Q_j=G_j\setminus\bar E\), ignoring empty sides. Let \(J_0\) contain one or both nonempty sides and write \(W_j,X_j,L_j\) for the maps of Proposition 444 on the corresponding filled comparisons, using \(X_j\) here for projection onto the modes. Define two positive angular operators
\[
          B_{J_0}=\sum_{j\in J_0} W_j^* W_j,\qquad
          A_{J_0}=\sum_{j\in J_0} L_j
\]
using the \(H^1\) field norm on the housing ball for the first operator. For a distribution \(h\) on the sphere put \(I=H_h\) and consider the continuous linear functional
\[
     \ell_I(g)=\int_{S^2}F_K(-\omega;h)g(\omega)\,d\omega
               =-\langle q_K^g,I\rangle_{\partial K}               \tag{448.1}
\]
with bilinear boundary pairing. For \(I=p\) at a match the kernel is exactly the measured FF4 reflected in the argument.

The Riesz vector of \(\ell_I\) belongs to \(\operatorname{Ran}B_{J_0}^{1/2}\) precisely in the following cases.

* In strict nesting there is no condition.
* At a crossing with one side \(j\), \(I\) must vanish on the whole exposed face of the same original body \(j\).
* At a crossing with both sides, \(I\) must vanish on the exposed rim \(\Sigma\).

When this test passes there exist compactly supported \(\psi_j\in H^1_0(G_j)\) whose zero extensions sum to \(I\) in trace on \(\partial K\). For \(\operatorname{Ran}A_{J_0}^{1/2}\) the preceding test and the following additional conditions together are necessary and sufficient:
\[
    \int_{Q_j}(\nabla e\cdot\nabla\psi_j-k^2e\psi_j)=0
       \quad(j\in J_0,\ e\in\ker(-\Delta^D_{Q_j}-k^2)).             \tag{448.2}
\]
In strict nesting the measured plane functional fails this latter test at every match.

## proof

The identity (448.1) is Green reciprocity on the Lipschitz exterior with the own conormal into the fluid. The zero extensions of the two totals give the distribution formula in Proposition 444. Throughout, a Riesz vector belongs to \(\operatorname{Ran}D^{1/2}\) for a positive bounded operator \(D\) exactly when the functional is bounded by a constant times \(\langle g,Dg\rangle^{1/2}\), by extension from \(\operatorname{ran}D^{1/2}\).

One has
\[
            \|W_jg\|_{H^1(H)}\asymp\|U_j^g\|_{H^1(Q_j)}.             \tag{448.3}
\]
Indeed in \(\operatorname{int}K\) the field difference is just the own total extended by zero, with squared norm given by the chamber integral. In \(E\) it is outgoing with the same boundary trace, so the bound follows by the interior trace and exterior Dirichlet estimates. This norm is also equivalent to the quotient norm for \(R_j g\) of Proposition 251. The lower bound follows by restriction, the upper by using \(W_jg\) times a cutoff as representative. Its difference from the original representative is the cut-off filled total supported in \(\bar E\), with zero trace.

A functional bounded in the first norm thus extends from the list of room restrictions to the product of their \(H^1\) spaces. As in Proposition 251, each extended functional gives a source on \(G_j\), acting by restriction to \(Q_j\), and its outgoing zero-Dirichlet response \(v_j\) is locally \(H^1\) up to the own wall. Its FF4 at \(-\omega\) is the functional on \(U_j^\omega\). Formula (448.1) and Rellich imply \(\sum v_j=s_K^h\) in \(E\). For a single side the sum has zero trace on its own exposed patch, giving the required vanishing. For both sides write \(r=\operatorname{dist}(x,\Sigma)\) near the rim. Each \(v_j/r\) is locally square integrable in \(E\) up to the rim by the own Dirichlet Hardy inequality, since distance to the own wall is at most \(r\). The same holds for \(U_K^h/r\) by zero extension across the Lipschitz boundary and the boundary Hardy inequality, or by angular Poincaré across the wedge. Thus \(I/r\) is locally square integrable there. Nonzero continuous values on the rim would contradict \(\int_0^a dr/r=\infty\) over a wedge of positive opening.

To construct the lifts for strict nesting, cut off \(I\) near the outer wall with support in the inner fluid. At a crossing the face of the opponent inside \(G_j\) can be covered away from the edge by ordinary cutoffs in \(G_j\). Near each rim use a smooth angular cutoff on normal circles, equal to one near the opponent's exposed ray and supported strictly inside the sector of \(G_j\). Its gradient is \(O(1/r)\), uniformly in short tubes by transversality. A finite partition gives one such lift on each selected side after multiplication by \(I\), vanishing on the other exposed ray. Since \(I=O(r)\), the lift is in \(H^1_0(G_j)\), by cutting off at \(r\downarrow0\). The required traces follow from the stated tests. The lifts can all be supported in the housing. Consequently
\[
         \ell_I(g)=-\sum_j\int_H
          (\nabla W_jg\cdot\nabla\psi_j-k^2 W_jg\,\psi_j),            \tag{448.4}
\]
by the surface jump. This proves sufficiency for \(B_{J_0}\). If (448.2) holds we can replace \(W_j\) by \((I_{\rm op}-X_j)W_j\), yielding the \(A_{J_0}\) bound by (444.3).

Conversely the latter bound implies the former, and we now have the lifts. In (444.3) the upper form bound also holds with \(W_j\) replaced by \((I_{\rm op}-X_j)W_j\), since the mode part has zero energy and is zero outside \(K\). By the density of Proposition 251, the list \((W_jg)\) can approximate in \(H^1(H)\) any independently prescribed list of zero-extended modes, using (448.3) on differences and the outgoing extension of the zero traces. Testing (448.4) on these limits proves every condition (448.2), for any allowed lifts.

Finally, for strict nesting at a match the mode given by the conjugated inner total in the shell is realized by the incidence \(\mu_-\) of Proposition 445. Its outer conormal is the conjugate of the physical one. Equation (448.1) on this incidence at \(I=p\) therefore gives \(\overline{F(d)}\), nonzero by the optical identity and nonzero scattering of a plane. This contradicts (448.2) for that mode. The obstruction is to the indicated range membership, not to the two-wall hypothesis by itself.

# Proposition 449. The critical loss of the actual reciprocal measurement at a crossing

## statement

In Proposition 448 put \(\epsilon_n=e^{-n\log n}\), \(n\) an integer tending to infinity, and define
\[
 {\cal D}_{J_0}(n;I)=\sup_{g\ne0}
  \frac{|\ell_I(g)|}
  {(\sum_{j\in J_0}\|W_jg\|_{H^1(H)}^2+\epsilon_n^2\|g\|_2^2)^{1/2}} .
\]
For a hypothetical distinct original match, \(I=p\), the following are two-sided bounds with positive constants for the fixed geometries:
\[
 \begin{array}{ll}
       {\cal D}_{J_0}(n;p)\asymp 1
                  & \text{strict nesting},\\
       e^{c n}\le {\cal D}_{\{j\}}(n;p)\le e^{C n}
                  & \text{crossing, either side separately},\\
       {\cal D}_{\{A,B\}}(n;p)\asymp\sqrt{\log n}
                  & \text{crossing, both sides}.
 \end{array}                                                       \tag{449.1}
\]
The numerator is the pairing with the one measured reflected pattern. The denominator tests the two proposed geometries. In the crossing case the last estimate holds also without a match for the functional of the filled scatterer with **any** \(I=H_h\) nonzero somewhere on the rim, in the same smooth transverse geometry. The upper estimate there only requires a fixed smooth incident field. The exponential lower bound for one side uses an analytic open patch of that exposed side with \(I\ne0\), which exists under the match hypothesis at \(I=p\). Hidden fluid is retained throughout.

## proof

In strict nesting apply Proposition 448 and the nonzero pattern. For a single nonempty side the second bound of (444.4) yields the upper exponential bound. Indeed truncate the input through degree \(2n\). The incident tail on the fixed ball and its true responses cost at most \(\epsilon_n\|g\|\) by the first estimate and the same incident series. On the finite band the incident \(H^2\) norm on the ball controls the filled response, hence the functional.

### Upper bound with both sides

Write \(q=q_K^g\) as a surface distribution in the housing, \(D=\sum_j\|W_jg\|_{H^1(H)}\), and \(M=\|H_g\|_{H^1(\operatorname{int}K)}\). Then
\[
               M\le C\|q\|_{H^{-1}(H)}.
\]
Indeed the outgoing free potential of \(q\) is \(H_g\) inside \(K\) and \(-s_K^g\) in \(E\), by the zero-extension formula. Its local \(H^1\) estimate and the exterior Dirichlet estimate also give \(\|s_K^g\|_{H^1(E\cap H)}\le C M\). Denote \(U_K^g\) by \(U\), extended by zero.

We first give a polynomial bound near \(K\) on the exterior side:
\[
       \|U\|_{H^1(\{r<n^{-4}\})}\le C n^a(M+\epsilon_n\|g\|),
                \qquad r=\operatorname{dist}(x,\Sigma),              \tag{449.2}
\]
for some fixed \(a\). Taylor truncation of the plane exponent in \(H_g\) through \(2n\) gives a spatial polynomial \(P\) with \(C^1(H)\) error at most \(\epsilon_n\|g\|\) for large \(n\). In the closure of a bounded Lipschitz domain with a uniform interior cone, directional Markov bounds along three uniformly independent fixed-length segments from each point give
\(\|\nabla P\|_\infty\le C n^2\|P\|_\infty\)
on that closure, using the one-variable polynomial Markov inequality. Iteration bounds derivatives of order \(b\) by \((C n^2)^b\|P\|_\infty\). A subcone of radius \(c n^{-2}\) from a point of maximum has \(|P|\) at least half the maximum, hence the sup norm costs at most \(C n^3\|P\|_{L^2(\operatorname{int}K)}\). The same derivative bounds and finite Taylor expansion give polynomial bounds including the first derivatives throughout the \(n^{-4}\) enlargement. Add the scattered estimate to prove (449.2).

There are constants \(\sigma>0,C\) such that for \(0<\rho<b\) small,
\[
             \|U\|_{H^1(r<\rho)}
               \le C(\rho/b)^\sigma \|U\|_{H^1(r<b)}.               \tag{449.3}
\]
To see this, test the homogeneous weak equation on \(E\) with \(U\) times a squared radial cutoff one through \(\rho\) and zero above \(2\rho\). Put \(G(t)=\int_{r<t}|\nabla U|^2\). On each normal circle the zero extension is zero on an arc of uniformly positive length, so angular Poincaré gives the \(L^2\) bound on any ring by its outer radius times the gradient norm on that ring. The energy test consequently gives
\[
   G(\rho)\le C[G(2\rho)-G(\rho)]+ C k^2\rho^2 G(2\rho).
\]
Take the maximal radius small enough to get a strict contraction and iterate. This also bounds the zeroth order term.

For \(\phi\in H^1_0(H)\), let \(\chi_\eta\) be zero through \(r=\eta\) and one after \(2\eta\), with gradient \(O(1/\eta)\). Split \(\chi_\eta\phi\) on the two faces as in (448.4), by angular cutoffs with gradient \(O(1/r)\) near the curve. The sum of the \(H^1\) norms of these lifts, and the norm of \((1-\chi_\eta)\phi\), are bounded by
\[
                  C(1+|\log\eta|)\|\phi\|_{H^1}.
\]
For details, the squared integral of \(|\phi|/r\) between \(\eta\) and a fixed short tube radius is bounded by \(C(1+|\log\eta|)^2\|\phi\|_{H^1}^2\). Integrate along radii from a fixed outer interval using Cauchy–Schwarz with weight \(r\,dr\), then integrate \(1+|\log r|\) against \(dr/r\) and use tubular coordinates. For any fixed smooth \(\phi\), the two outer lifts have the better bound \(C_\phi\sqrt{1+|\log\eta|}\) by direct integration.

The jump formula bounds the pairing of \(q\) with \(\chi_\eta\phi\) by \(D\) times the sum of outer lift norms. The remaining term, by the zero-extended equation for \(U\), costs
\[
 C(1+|\log\eta|)\|U\|_{H^1(r<2\eta)}\|\phi\|_{H^1}.
\]
Set \(\eta=n^{-b_0}\) with \(b_0>4\) so large that (449.2–3) make its coefficient at most \(C n^{-3}(M+\epsilon_n\|g\|)\). Taking the supremum over \(\phi\) and absorbing the \(M\) term gives \(M\le C\log n\, D+C\epsilon_n\|g\|\). Now take a fixed smooth cutoff of \(I\) equal to it near \(K\). The improved lift bound and the remaining-term estimate yield
\[
               |\ell_I(g)|\le C_I\sqrt{\log n}(D+\epsilon_n\|g\|).
\]

### Lower bounds by true exterior fields

Write \(b_n={\cal D}_{J_0}(n;I)\). By (448.3) and Hilbert space extension from the list
\(((U_j^g|_{Q_j})_{j\in J_0},\epsilon_n g)\)
there exist dual sources on the selected rooms and a residual angular functional, each of norm at most \(C b_n\), the latter acting on \(\epsilon_n g\). As in Proposition 448 the outgoing responses \(v_j\) on the genuine own exteriors have local \(H^1\) norms bounded by \(C b_n\) on every fixed housing. Thus
\[
       w=s_K^h-\sum_{j\in J_0}v_j
\]
is outgoing and homogeneous in \(E\), has far-field norm at most \(C\epsilon_n b_n\), and local \(H^1\) norm up to the boundary bounded by \(C(1+b_n)\).

In a fixed sufficiently distant annulus \(w/(1+b_n)\) has \(L^2\) norm at most \(C e^{-c_0 n}\). Indeed truncate outgoing spherical harmonics through \(\lfloor n/2\rfloor\). The far-field cost of recovering these modes there is at most \(\exp((n/2)\log n+C n)\), by the Hankel recurrence. Higher modes have a geometric bound from a fixed inner free annulus with bounded field norm. This follows by the fixed-argument large-degree formula
\(|h_l^{(1)}(kr)|\asymp (2l-1)!!/(kr)^{l+1}\)
uniform on the two compact radius intervals, or by the singular Bessel series there. A finite chain of three-ball interpolations propagates the exponential estimate, with changed positive exponent, to any fixed compact subset of \(E\).

For one side \(j\), choose a smooth analytic disk of its exposed face on which \(I\ne0\), away from all other walls. At an original crossing it exists for \(p\): the total of the opposite body vanishes on that face and is analytic across it, with a nonzero real gradient of a quadrature somewhere by Cauchy uniqueness. Here \(U_K^h-v_j\) solves the homogeneous equation with zero wall trace, and its analytic continuation across a smaller disk has a bound \(C(1+b_n)\) on a fixed ball. To justify this local assertion, straighten the analytic patch with analytic coordinates. In a sufficiently small half-ball the zero-Dirichlet variational operator on the whole half-ball is invertible by Poincaré. Use tangential coordinate translations localized by a smooth cutoff away from the spherical part, equal to translations near the center. For real small parameters the pullback satisfies the pulled equation with unchanged boundary data, zero on the flat part. The pulled coefficients are analytic in the parameters in the bounded coefficient norm by the analytic coordinate chart and small Jacobian change. Subtract the original solution as boundary lift and invert on the zero-trace space by a Neumann series, giving analytic dependence into \(H^1\) with uniform norm bound. On smaller half-balls the same conclusion holds in any fixed local Sobolev order by differentiating the pulled equation and using local Dirichlet estimates, or by applying those estimates on the small complex parameter disk to its uniformly elliptic perturbations. Tangential factorial bounds now yield the normal ones by the equation as in Proposition 381. This gives the claimed extension. Subtract \(I\) and propagate the annular smallness of \(w/(1+b_n)\) across this disk. Its value on the disk is \(-I/(1+b_n)\), giving \(1+b_n\ge c e^{c' n}\).

For both sides use a short rim arc on which \(|I|\ge c>0\) and a fixed closed subinterval of the normal angles inside the exterior wedge. For some \(\tau>0\), throughout this sector with \(n^{-\tau}\le r\le r_0\) one has
\[
                 |w|\le (1+b_n)\exp(-c\sqrt n).
\]
Indeed balls of radius a sufficiently small constant times \(r\) stay in \(E\) there with room for fixed dilations. From a fixed compact set on the outside of this sector one needs at most \(C+C|\log r|\) overlapping balls, decreasing their radii geometrically, to reach any stated point along its radius. Interpolation for the \(L^2\) norms has a uniform exponent \(\lambda\in(0,1)\) on each step by the harmonic lift \(e^{kt}w(x)\) to four dimensions, using fixed radius ratios. The normalized global norm is bounded, and the multiplicative constants stay bounded under iteration of \(a\mapsto C a^\lambda\). Thus the negative exponent is at least \(c n r^{C'}\). Interior point evaluation costs \(C r^{-3/2}\), absorbed by taking \(\tau\) sufficiently small.

By Hardy as in Proposition 448,
\[
    \|U_K^h/r\|_{L^2(E\cap\{r<r_0\})}\le C_h,\qquad
    \|v_j/r\|_{L^2(E\cap\{r<r_0\})}\le C b_n .
\]
On the indicated truncated sector the norm of \(I/r\) is at least \(c\sqrt{\log n}\) after reducing \(r_0\). But \(I=U_K^h-\sum v_j-w\) there. The bound for \(w\) contributes at most \(C(1+b_n)e^{-c\sqrt n}\sqrt{\log n}\) in that norm. This gives \(b_n\ge c'\sqrt{\log n}\) for large \(n\), completing (449.1).
