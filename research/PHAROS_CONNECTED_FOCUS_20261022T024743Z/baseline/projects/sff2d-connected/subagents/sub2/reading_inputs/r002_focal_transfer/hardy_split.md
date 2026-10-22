# Actual source characteristic branches and the universal plane-wave Hardy part

R002 X2 author derivation. RH_MODE=RETHLAS_ONLY. Exact source structure; no complete switching-graph exclusion. Terminal verdict: CHECKPOINT.

## 1. Statement

Let D be any one of the original smooth Jordan obstacles, q its actual material-to-fluid normal derivative, and p(x)=exp(ik d dot x) with coefficient exactly one. Let S q use Phi=(i/4)H_0^(1), so S q=p in D. Choose a physical center o in D and characteristic coordinates z=x_1+i x_2, w=x_1-i x_2, with a=o_1+i o_2 and b=bar a.

Split the actual single layer into its two characteristic logarithmic parts, with compatible interior branches as in section 2. Each interior part has an entire extension to C^2. There is an entire Helmholtz wave H_q, represented by an actual analytic Herglotz density determined by q and the branch choice, such that
\[
A_q^{\rm in}=P_+ +H_q,\qquad B_q^{\rm in}=P_- -H_q.
\tag{1.1}
\]
Here P_++P_-=p, and P_+ is the nonnegative angular Fourier-Bessel part of the exact plane wave, with half of mode zero; P_- is its nonpositive counterpart, also with half of mode zero. Every signed angular coefficient is retained. Neither P_+ nor P_- has an L^2 incoming density: their nonzero half-sequence of incoming Fourier coefficients has constant modulus fixed by the unit plane-wave amplitude.

For an actual same-data pair, the difference of the two exterior A-parts is single-valued on E and extends to an entire Helmholtz wave with analytic Herglotz density; the B-difference is its negative. This follows from the full far-field equality and retains all actual source densities. If the interiors overlap, the difference of the two interior A-parts is also such an analytic Herglotz wave (using a common center in the overlap).

This isolates the original incoming atom in the individual interior branches. It does not identify an interior branch with an exterior branch, and it does not prove the complete X2 exclusion.

## 2. Exact split kernel and branch choice

Put lambda=k^2/4, t=z-u, s=w-v, and H_0=0, H_n=sum_{j=1}^n 1/j. Define
\[
R(t,s)=\sum_{n=0}^\infty\frac{(-\lambda)^n t^n s^n}{(n!)^2},
\]
\[
K_z(t,s)=\sum_{n=0}^\infty
 \frac{(-\lambda)^n t^n s^n}{(n!)^2}(\log t-H_n),
\quad
K_w(t,s)=\sum_{n=0}^\infty
 \frac{(-\lambda)^n t^n s^n}{(n!)^2}(\log s-H_n).
\tag{2.1}
\]
Let
\[
c_k=\frac i4-\frac{\gamma+\log(k/2)}{2\pi}.
\]
The required fundamental solution is exactly
\[
\Phi=-\frac1{4\pi}(K_z+K_w)+c_k R.
\tag{2.2}
\]
Thus set
\[
A_q(z,w)=\int_\Gamma q(y)
 \left[-\frac1{4\pi}K_z(z-u,w-v)+\frac{c_k}{2}R(z-u,w-v)\right]ds_y,
\tag{2.3}
\]
and define B_q by replacing K_z with K_w.

The logarithms are branches, not a Schwarz function of Gamma. For each source u on Gamma, choose a holomorphic logarithm ell_u(z) of z-u on D. Such a logarithm exists because D is simply connected and u is on its boundary. Its value at a can be chosen measurably with bounded argument; along the source curve a branch discontinuity at a chosen source cut is allowed. Define the w-branch by ell_u^*(w)=overline{ell_u(bar w)}. Then on the physical interior diagonal w=bar z,
\[
\ell_u(z)+\ell_u^*(\bar z)=2\log|z-u|.
\]
On compact subsets of D the logarithms are uniformly bounded in the source parameter: use their fixed values at a and integrate 1/(z-u) along finitely many paths compactly contained in D. Consequently A_q is holomorphic on D times C, and B_q is holomorphic on C times D^*, where D^* is the reflected complex-plane domain.

Termwise differentiation is legitimate locally. The identity H_n-1/n=H_{n-1} gives
\[
(\partial_t\partial_s+\lambda)K_z=0,\qquad
(\partial_t\partial_s+\lambda)K_w=0
\]
away from their respective logarithmic cuts. Each split layer therefore solves the complex Helmholtz equation on its stated domain.

Since the full actual layer equals p on D, the two holomorphic functions satisfy
\[
A_q+B_q=p\quad\hbox{on }D\times D^*.
\tag{2.4}
\]
To justify the product identity, first it holds on the real interior diagonal. In a small neighborhood of a diagonal point, substitute the complex linear coordinates z=x+iy,w=x-iy; the holomorphic difference has a Taylor expansion and vanishes for real x,y in an open set, so all coefficients vanish. The identity theorem then covers the connected product.

## 3. Entire extension from the infinite cross, proved directly

Define F=A_q on D times C and F=p-B_q on C times D^*. Identity (2.4) makes F holomorphic on their union.

Here is an elementary proof that this cross has an entire extension in this situation. Choose a small r>0 such that the disks |z-a|<=r and |w-b|<=r lie in D and D^*, respectively. Expand F at (a,b):
\[
F(z,w)=\sum_{m,n\ge0}c_{mn}(z-a)^m(w-b)^n.
\]
For every large R, the two bidisks with radii (R,r) and (r,R) belong to the cross. Cauchy estimates give
\[
|c_{mn}|\le M_R\min(R^{-m}r^{-n},r^{-m}R^{-n}).
\tag{3.1}
\]
For a prescribed target radius rho, choose R>rho and Rr>rho^2. In the half-plane of indices m>=n, use the first bound:
\[
|c_{mn}|\rho^{m+n}\le
M_R(\rho/R)^{m-n}(\rho^2/(Rr))^n.
\]
This is summable. Use the other bound when n>m. Hence the Taylor series converges absolutely on every target bidisk and defines an entire function. It agrees with F by uniqueness on the connected cross.

Call this extension A_q^in, and set B_q^in=p-A_q^in. Both are entire Helmholtz solutions by the identity theorem. The result uses no analyticity of Gamma and no continuation across an actual exterior source cut.

## 4. Growth on characteristic axes from the actual compact source

For fixed z=a in D, the logarithm ell_u(a) is uniformly bounded over Gamma. Using H_n<=n for n>=1 and
\[
\sum_{n\ge0}\frac{T^n}{(n!)^2}\le e^{2\sqrt T},
\qquad
\sum_{n\ge1}\frac{nT^n}{(n!)^2}\le T e^{2\sqrt T},
\]
the actual integral (2.3) gives constants C,A,M such that
\[
|A_q^{\rm in}(a,w)|\le C(1+|w-b|)^M e^{A\sqrt{|w-b|}}.
\tag{4.1}
\]
The analogous bound holds for B_q^in(z,b). Only compactness of Gamma, integrability of actual q, and a positive distance from o to Gamma are used. Branch choices change the constants and an entire R-source term but not the growth class.

Write d=(cos alpha,sin alpha) and p_0=exp(ik d dot o), so |p_0|=1. Define the entire Helmholtz solutions P_+,P_- by their characteristic-axis data:
\[
P_+(z,b)=p_0\left(e^{(ik/2)e^{-i\alpha}(z-a)}-\frac12\right),
\quad P_+(a,w)=\frac{p_0}{2},
\tag{4.2}
\]
\[
P_-(z,b)=\frac{p_0}{2},
\quad P_-(a,w)=p_0\left(e^{(ik/2)e^{i\alpha}(w-b)}-\frac12\right).
\tag{4.3}
\]
Their entire existence follows directly from the Fourier-Bessel series in section 5, and uniqueness from the coefficient recurrence for the Helmholtz equation. Their sum is the original p.

Let H_q=A_q^in-P_+. Then
\[
H_q(a,w)=A_q(a,w)-p_0/2,
\quad
H_q(z,b)=p_0/2-B_q(z,b).
\tag{4.4}
\]
Both characteristic-axis functions satisfy the order-one-half finite-type bound (4.1). These are explicit actual-source formulas for H_q; no remainder is chosen freely.

## 5. Axis bounds imply an analytic Herglotz density

Let H be any entire Helmholtz solution with characteristic-axis bounds of the form (4.1) on both axes. Write
\[
H(z,b)=\sum_{m\ge0}f_m(z-a)^m,\qquad
H(a,w)=\sum_{m\ge0}g_m(w-b)^m,\quad f_0=g_0.
\]
Taking a Cauchy circle of radius m^2 (or a fixed larger scaling of it) gives, for m>=1,
\[
|f_m|+|g_m|\le C B^m m^{-2m},
\tag{5.1}
\]
after absorbing the fixed polynomial factor into B^m. Thus the angular coefficients
\[
c_m=m!(2/k)^m f_m,\quad
c_{-m}=m!(2/k)^m g_m,\quad c_0=f_0
\tag{5.2}
\]
obey
\[
|c_m|+|c_{-m}|\le C B_1^m/m!.
\tag{5.3}
\]
Indeed m!<=m^m implies (m!)^2<=m^{2m}, which is enough for this estimate.

The entire Helmholtz solution is therefore
\[
H(o+r(\cos\theta,\sin\theta))
=\sum_{m\in\mathbb Z}c_mJ_{|m|}(kr)e^{im\theta}.
\tag{5.4}
\]
This is checked by expanding each Bessel function; the prescribed two axis series determine every Taylor coefficient through
\[
(m+1)(n+1)h_{m+1,n+1}=-\lambda h_{mn}.
\]
Consequently (5.4) agrees with H on all of C^2, not only on real points.

Define
\[
g_H(\beta)=\frac1{2\pi}\sum_{m\in\mathbb Z}
 i^{-|m|}c_m e^{im\beta}.
\tag{5.5}
\]
The factorial bound makes this a periodic entire function of the complex angular variable beta, hence in particular an analytic L^2 density. Expanding the plane wave and integrating termwise gives the exact representation
\[
H(x)=\int_0^{2\pi}g_H(\beta)
 e^{ik(\cos\beta,\sin\beta)\cdot(x-o)}\,d\beta.
\tag{5.6}
\]
This is the Herglotz representation used in (1.1).

For P_+, the coefficients in the basis (5.4) are
\[
c_0=p_0/2,\qquad
c_m=p_0 i^m e^{-im\alpha}\ (m>=1),\qquad
c_m=0\ (m<=-1).
\tag{5.7}
\]
For P_- the signs of m are reversed. Thus their incoming Fourier coefficients do not tend to zero on the indicated half-axis. Their sum has exactly the single Dirac mass at alpha with the original unit coefficient, translated by p_0. In particular neither half can be replaced by an L^2 density or by finitely many modes.

## 6. Actual equal-data exterior differences

Now take the two original sources and write sigma=q_1 delta_Gamma1-q_2 delta_Gamma2. Full far-field equality gives
\[
\int R(z,w;u,v)\,d\sigma(u,v)=0\quad\hbox{for all }(z,w)\in C^2.
\tag{6.1}
\]
For real observation x this follows by expressing R(x-y)=J_0(k|x-y|) as the angular average of plane waves and using the exact far-field source formula; the entire identity follows by analytic continuation.

Take exterior split branches on a common cover of E and its reflected domain. The actual R001 filled envelope has connected closure and a single Jordan boundary, and both original source curves lie in that closure. For every closed loop in E, its winding number is constant on this connected filled set. Thus all source points acquire the same integer logarithmic increment. This connected-envelope input is essential: on an arbitrary multiply connected common exterior, vanishing of the total R-source would not cancel separately weighted component windings.

A loop of winding number n therefore changes the A-difference by

\[
-\frac {in}2\int R\,d\sigma=0.
\]
Thus A_1^out-A_2^out is single-valued on E times C. The B-difference is single-valued on C times E^*. Their sum is zero on the real exterior diagonal, hence on E times E^*. Apply the cross-extension proof in section 3, using any small disk contained in E and its reflection. The A-difference extends to an entire Helmholtz function H_out, and the B-difference to -H_out.

At a center o_E in E the actual integral for the A-difference has the characteristic-axis bound in w, and the B-difference has it in z. Section 5 therefore gives an exact analytic Herglotz density for H_out.

If D_1 intersection D_2 is nonempty, use a common center in that overlap for the interior splittings. Then
\[
A_1^{in}-A_2^{in}=H_{q_1}-H_{q_2}
\]
is likewise an entire analytic-density Herglotz wave. This conclusion needs no assumption about equality of hidden-fluid fields.

The exterior and interior entire functions need not agree. They are extensions of different branches. Identifying them across the full graph, or identifying an individual interior half with an exterior half up to an analytic Herglotz wave, would require a new global continuation theorem.

## 7. Why this does not yet exclude the incoming atom

The actual coefficient-one atom has been isolated exactly in P_+ and P_-. It disappears automatically when subtracting the two interior source representations because they have the same p. The equal-data exterior difference is also regular in the Herglotz sense, by (6.1). Therefore comparing only these two differences does not leave a nonzero atom to contradict.

One would need a graph-driven branch relation that retains an individual P_+ or P_- while all remaining terms have analytic Herglotz density. Such a relation is not proved. Endpoint logarithmic coefficient cancellation gives only finite-jet information and cannot identify those actual branches. A physical Green-form period is also insufficient, as GLOBAL_GREEN_PERIODS_001.md shows.

This is not an abstract finite-dimensional or factorial-norm exclusion: the source kernels and full unit-amplitude Hardy coefficients are explicit, but the global branch connection remains unpaid. Hidden-fluid cross traces remain in the complete Cauchy/source system.

First open arrow for this source route: derive a valid global relation connecting the actual interior and exterior characteristic branches, with its continuation domains and hidden sheets specified, that retains a nonzero plane-wave Hardy component.

First open arrow for complete X2 remains the actual fixed-source simultaneous conormal-range nonmembership. Coverage: NOT_COVERED.

## 8. Search, source audit, and reproduction

Native search_arxiv_theorems for the axis-growth/Herglotz and cross-extension claims is saved as raw/search_008.json; no matching theorem was returned. Every assertion used here is proved by the displayed series, two-radius Cauchy estimate, and Fourier-Bessel reconstruction.

The characteristic kernel split agrees with the structure discussed in Savina arXiv:1009.1262, whose complete proof was previously read, but the required normalization and all calculations are derived here. No reflection theorem or Schwarz function for the smooth wall is imported.

A separate range-regularity search (raw/search_007.json and raw/web_003-005.json) returned Herglotz approximation results and penetrable-medium non-scattering criteria. Hovsepyan and Vogelius, Scattering of plane waves, arXiv:2509.19716, was downloaded and read completely, including every proof. Its constant positive material parameters (a,q), transmission Cauchy conditions, and resulting positive volume integrals are absent from this two-obstacle source system. Its results are not invoked.

Reproduce (2.2) from the convergent Bessel series, verify the harmonic-number recurrence, and follow the cross Taylor estimate (3.1). Compute the actual axis source integrals (4.4), then use Cauchy radii m^2 to obtain (5.3). Finally use exact same-data moments to check (6.1) and its exterior monodromy cancellation. No new measured illumination, truncation, physical same-data optimization, or numerical inference is used.

No whole-problem verifier was called. This is an author source decomposition, not a claimed complete proof.
