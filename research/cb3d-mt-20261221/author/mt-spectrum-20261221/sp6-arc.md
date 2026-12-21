# From a short arc to a whole rotational tube by a product of angular operators

This proof uses only the obstruction on the **first nonzero meridian term**. It applies to the spheres of **sp5-circle.md** and to a class of more general analytic meridians. No estimate of the coupling between successive resonant orders is required. The physical closing argument in §2 is the one in **../mt-20261221/sphere-arc.md** §4.

## 1. Angular continuation

Near \((x,\rho)=(0,b)\), \(b>0\), consider two transverse real analytic meridian arcs, rotated about the \(x\)-axis. Let a Helmholtz solution germ be analytic in all three variables near a point of the circle, and vanish on both sheets there. Use a real analytic meridian chart centered at the intersection, independent of the lifted azimuth \(y\), with \(y=0\) at the given point. We may multiply the solution by a fixed nonzero analytic meridian factor. Call the resulting function \(V\). One can restrict throughout to one mirror parity if the sheets are mirror partners and that parity is known.

Suppose at each possible first meridian order \(n\ge1\) there is a nonzero polynomial \(P_n(D)\) of degree at most a fixed \(d\) such that

* for **every** such germ starting in order \(n\), the degree-\(n\) coefficient functions are killed by \(P_n(1/4+\partial_y^2)\),
* every complex root of \(P_n\) satisfies \(|D|\le C n^2\).

Here first order is computed with coefficients that are analytic germs of \(y\), ignoring terms identically zero as germs. Missing orders can use \(P_n=1\). At an admissible degree with a single leading harmonic, killing its scalar amplitude kills every coefficient of that harmonic. The vanishing on the sheets rules out degree zero.

**Claim.** For every finite \(T>0\) the germ continues analytically over \(|y|\le T\) with a common positive meridian radius. This assertion is on the lifted angular coordinate. It does not assert periodicity.

Indeed set \(L_n=P_n(1/4+\partial_y^2)\). The product
\[
                         Q_l=\prod_{n=1}^l L_n                 \tag{P1}
\]
kills every meridian coefficient through degree \(l\). To prove this, apply its factors to the solution itself in increasing order. The Helmholtz operator in cylindrical coordinates, the chart, the multiplier and any chosen parity commute with angular differentiation. Both zero traces are preserved because the sheets are independent of \(y\). Just before step \(n\) all smaller terms have been killed. If order \(n\) is present, the first assumption kills that entire order, and otherwise it stays zero. This gives (P1) by induction, with no division by the separations between characteristic roots.

Let \(u_l(y)\) be any monomial coefficient of degree \(l\). Cauchy estimates on a small initial complex polydisk give
\[
                 |u_l^{(h)}(0)|\le C_0^{l+1}h!\, r^{-h}\quad(h\ge0)
\]
with constants independent of \(l\) and the monomial. The order \(s\) of \(Q_l\) is at most \(2dl\). If \(s=0\), then \(u_l=0\). Otherwise factor \(Q_l\) over \(\mathbb C\) with characteristic roots \(\lambda_1,\ldots,\lambda_s\), counted with multiplicity, all of modulus at most \(C_1 l\). Put
\[
          V_a=l^{-a}\prod_{i=1}^{a}(\partial_y-\lambda_i)u_l,
          \qquad 0\le a\le s .
\]
Then \(V_s=0\) and
\[
         |V_a(0)|\le C_0^{l+1}\sum_{h=0}^a\binom ah C_1^{a-h}
                       \frac{h!}{(r l)^h}\le C_2^{l+1}
\]
since \(h!\le(2dl)^h\) on this range. The system
\[
                   V_a'=\lambda_{a+1}V_a+l V_{a+1},\quad a<s,
\]
has row sum norm at most \((C_1+1)l\). Its matrix exponential gives an entire continuation with
\[
              |u_l(y)|\le C_2^{l+1}\exp((C_1+1)l|y|).           \tag{P2}
\]
There are just \(l+1\) monomials of degree \(l\). Thus the full meridian series converges normally on the asserted product with a sufficiently small common radius, chosen also inside the fixed analytic charts. The equation and the zero traces persist there by analyticity. This proves the claim, including repeated roots and any coincidences of roots across different degrees.

## 2. Closing the lifted tube for a genuine material

Assume additionally that near the starting point the true smooth material wall coincides with one of the two sheets and the analytic solution agrees on its exterior side with a nonzero physical solution. The latter may be a fixed nontrivial real phase projection. A unit incident plane plus a decaying field, or such a real projection, cannot vanish identically in the connected exterior, as is seen along the incident axis at infinity. The solution is restored from \(V\) by dividing by the meridian multiplier.

Choose \(T>2\pi+1\). On this lifted interval follow the property that the wall locally agrees with the first rotated sheet and the analytic solution locally equals the physical field on the fluid side. This property is open. At a limit of points with the property, the limiting point lies on the wall by closedness, and in common tangent graph coordinates all jets of the wall agree with those of the analytic sheet by smoothness. A small chart box on one angular lift has connected fluid side because the material is locally one-sided. Agreement there follows by interior unique continuation from nearby points in the box with the property. Thus the continued analytic function vanishes on the true wall as well as on the analytic sheet.

Write the continued solution in analytic sheet coordinates as \(aH(a,Y)\), where \(a=0\) defines the sheet. The wall is \(a=f(Y)\) with all derivatives of \(f\) zero at the limit point. If \(f\ne0\) arbitrarily close, then \(H(f(Y),Y)\) vanishes on open sets accumulating there. All derivatives of this composition vanish at the limit, by smoothness. They equal those of \(H(0,Y)\) there by flatness. Analyticity would give \(H(0,Y)=0\) locally and hence both Cauchy traces zero, contradicting the nonzero solution by Cauchy uniqueness. Thus \(f=0\) locally. This proves closedness, also at pressure zeros.

After a full turn and a little beyond, the two lifted analytic germs coincide on a common true fluid subset and hence coincide as germs. Therefore the solution is periodic on a smaller tube, with both zero sheets there, and the first sheet is physically realized all around the ring. Only one actual wall was used for this continuation. In particular this reasoning does not identify two distinct physical solutions in a hidden common chamber.

## 3. Concrete hypotheses that guarantee the estimates

1. For the mirror spheres and positive frequency, take (Sph1), (Sph7) and (Sph13) of **sp5-circle.md**, with both admissible parities if needed. An irrational angle gives no nonzero first order. The product proof and §2 give a direct passage from a short physical arc to a complete circle. The finite-spectrum theorem of that file excludes the physical plane wave or its fixed real projection when the wave vector has nonzero transverse component.
2. For the analytic meridians of **sp6-return.md**, take the polynomial \(B(X,D)\) in (B8). Suppose \(B\ne0\), with actual total degree \(a\), and \([D^a]B\ne0\). At an admissible \(n\) take \(P_n(D)=B((n+q/2)^2,D)\). Equation (B5) applies on the lifted arc and the nonzero scalar change from (B8) has no effect on annihilation. For \(a>0\) the polynomial \(n^{-2a}P_n(n^2 Z)\) has bounded coefficients and fixed nonzero leading coefficient, hence all its roots are uniformly bounded. For \(a=0\) there is no nonzero germ. In particular for \(\kappa\ne0\) and \([D^M]B\ne0\) the whole-circle rational-line restriction of **sp6-return.md** applies to a short genuine wall arc with the analytic zero germ. The vertical line exception is then absent because no \(P_n\) vanishes identically. If the unbounded full-circle meridian fluid connection and the complex incident hypotheses of **sp6-tworoots.md** hold, the two-root test applies as well. The connection is an extra hypothesis.
3. For a mirror-even analytic germ in (O1) of **sp6-orthogonal.md**, if the meridian wall begins in order \(4l\), (O5) and (O6) give exactly this bound with \(a=2\) and the shift \(m+2l+2\) in place of \(n+q/2\). If the coefficient at order \(4l+1\) obstructs the preceding row, the germ is already zero. For a start at order \(4l-2\) or \(4l-1\), (O4) gives the bound when \(R-2\iota L^2-L\ne0\). Otherwise it is a scalar in each \(m\) and excludes every leading degree except a possible single one for which the equation is void. The formulas apply to the short arc by treating \(D\) throughout their finite recurrences as \(1/4+\partial_y^2\), since their other coefficients are constant in \(y\). No assertion of propagation is obtained here from a vanishing polynomial at even one admissible degree.

The initial analytic germ is essential to this argument. For example it is available at a genuine spherical Dirichlet patch by the reflection argument in **../mt-20261221/sphere-close.md**. The product proof alone does not yield analytic continuation across an arbitrary smooth boundary.

### Further root criterion

In item 2 let \(r=\deg_D B\), and assume \(B((n+q/2)^2,D)\) does not vanish identically for any admissible \(n\). It suffices that
\[
                   \deg_X [D^r]B=a-r .                           \tag{P3}
\]
Indeed \(n^{-2a}P_n(n^2 Z)\) then has degree \(r\) for all large \(n\) and its \(Z^r\) coefficient has a nonzero limit. The other coefficients stay bounded by the total-degree bound. The finitely many small \(n\) pose no issue by the assumption. This also treats \(r=0\), in which case no nonzero germ starts in any degree.

## 4. If the actual whole rotational collar is given, smooth walls suffice

Use the hypotheses of **sp6-orthogonal.md** §1 concerning a true smooth rotational wall all around the circle and an even fluid-side jet at every point of the circle. Replace orthogonality by any transverse mirror angle as in **sp6-return.md**, and initially drop the unbounded full-circle fluid connection. The transverse component of the incident wave vector must be nonzero. The following conclusions do not require the initial analytic continuation across the material.

There is a fixed open meridian neighborhood on the true fluid side on which every rotation is in the actual exterior, by the given rotational collar and compactness. On that neighborhood take all meridian Fourier coefficients of the physical solution, complex or a fixed nontrivial real phase projection, assuming the even-jet condition for the chosen field. The projection here refers to taking the real part after a constant phase multiplication before angular Fourier expansion. Each coefficient solves (A5) with its own \(j\), vanishes on the genuine smooth wall, and has an even meridian jet. It is smooth up to the wall by the smooth Dirichlet regularity of the actual solution. Every nonzero coefficient has a nonzero finite meridian jet. Indeed apply the boundary finite-order argument of **sp6-orthogonal.md** §2 to any nonzero real or imaginary part multiplied by \(\cos(jy)\). This step is local and uses no meridian continuation to infinity.

The normalization (B2) requires only a finite jet. The shifted recurrence (B4)–(B5) uses ordinary formal Taylor identities at the boundary and thus applies in exactly the same way to this finite-order start. Transverse intersection implies \(0<\alpha<\pi/2\), and an even leading harmonic vanishing on the wall forces \(\alpha/\pi=p/q\) in reduced terms with even \(q\), as in (B1). There must be at least one nonzero coefficient by uniqueness in the physical exterior. When \(\kappa\ne0\), the Fourier support on the meridian neighborhood is therefore constrained by the same (B8)–(B12). If no admissible rational line supplies infinitely many indices, that support obeys (A1), which **sp6-angular.md** contradicts for the actual field. Thus the rational line necessity holds also for this smooth collar. This proof uses neither (P3) nor a full-circle fluid path to infinity.

Now impose also the unbounded full-circle connection, the even-jet condition on the full complex solution and the incident condition \(d_x=0\) of **sp6-tworoots.md**. The two real meridian solutions in each mode are independent by its §1, since the radius varies along the smooth meridian. Boundary finite order for each nonzero real combination is just as above. Consequently two distinct orders are needed at every integer \(j\), including zero. Equations (T1) and (T2) continue to hold under their stated polynomial and degree hypotheses. For (T3) the same argument with the outgoing difference and its conjugate uses boundary finite order for each nonzero complex combination, by taking a nonzero real component. An even-jet condition only on one real projection would not give this last set of conclusions.

There are two separate uses of a whole circle here. A smooth actual collar supplies all angular integrals locally. For a short analytic arc, §§1–3 can produce such a collar under additional nondegeneracy hypotheses. Neither a local smooth arc alone nor a set of jets at a single point is substituted for it.
