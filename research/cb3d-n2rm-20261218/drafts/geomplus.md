# Lemma P1. Signs of the rotational polynomial at axial levels

## statement
Use the single incidence, meridian, $W_D$ and polynomial of (R1) and (R2). On a wall D and at any real level t write
\[
 C_t=-c_t e_t,\qquad
 c_t=(z-t)a-\rho b,\qquad e_t=\rho a+(z-t)b.
\]
Use $S_D$ for the set of real t with $C_t\le0$ along the whole meridian and $C_t<0$ on an open subarc, and $N_D$ for the analogous set with $C_t\ge0$ and a strict positive subarc. Write $T_D$ for the same nonnegative test with $j_t$ replacing $C_t$. Here $S_D$ denotes a set of real numbers, unrelated to a stream function.

If $W_D$ has a strict sign $\sigma_D$ on the open meridian, then
\[
 \sigma_D\Pi_D(s)<0\ (s\in S_D),\qquad
 \sigma_D\Pi_D(n)>0\ (n\in N_D),\qquad
 \sigma_D\Pi_D'(t)>0\ (t\in T_D).
\]
For $s\in S_D$, $n\in N_D$ with $s<n$ one has $(s+n)/2\in T_D$. In particular a physical wall admitting these two levels and pressure order must have a rotation polynomial with two distinct real roots.

## proof
The signs follow by integration against $\rho |W_D|\,dl$, positive on every open subarc. For the geometric meaning let $r_t^2=\rho^2+(z-t)^2$. Differentiation along the southern-to-northern tangent and the material normal gives
\[
 c_t=\tfrac12\partial_\tau r_t^2,\qquad e_t=\tfrac12\partial_\nu r_t^2.
\]
No parametrization by height has been used. Pointwise $C_t$ is quadratic in t with derivative $j_t$, giving $C_n-C_s=(n-s)j_{(n+s)/2}$ and the asserted midpoint membership. Finally $\Pi_D$ has positive leading coefficient by (R2) and takes both strict signs, proving the root assertion.

# Lemma P2. Alternating values and one-sided tests

## statement
Suppose two walls have a common polynomial and their $W_A,W_B$ have strict opposite signs. Each of the following is impossible.

1. There exist $s_D\in S_D$, $n_D\in N_D$ with
   $s_B<s_A<n_A<n_B$.
2. There exist $t_A\in T_A$, $t_B\in T_B$ with $t_B<t_A$ and levels $n_A\in N_A$, $n_B\in N_B$ with $t_A\le n_A<n_B$.
3. There exist $t_A\in T_A$, $t_B\in T_B$ with $t_A<t_B$ and levels $s_A\in S_A$, $s_B\in S_B$ with $s_B<s_A\le t_A$.

The first exclusion only needs a common polynomial of degree at most two. The other two here use (R2). When $T_A$ and $T_B$ intersect, their strict derivative signs already contradict one another.

## proof
For item 1 the successive values
$\Pi(s_B),\Pi(s_A),\Pi(n_A),\Pi(n_B)$ have signs
$\sigma_A,-\sigma_A,\sigma_A,-\sigma_A$. Thus the nonzero polynomial has three distinct roots. Only the shell equality and pressure ordering entered this argument.

For item 2 the strictly increasing derivative $\Pi'$ and its opposite signs at the two t values force $\sigma_A=+1$ and $\sigma_B=-1$. The polynomial is strictly increasing from $t_A$ onwards. But $\Pi(n_A)>0>\Pi(n_B)$ by P1. In item 3 the signs instead give $\sigma_A=-1$ and $\sigma_B=+1$, with strictly negative derivative up to $t_A$. This contradicts $\Pi(s_B)<0<\Pi(s_A)$. These one-sided applications use the physical positivity of J. All levels in the lemma may be chosen without assuming they are in the open material or on the axis portion of the boundary.

# Lemma P3. First-order profile conditions and examples of varying curvature

## statement
Suppose one smooth wall bounds the open material
\[
 s<z<n,\qquad 0\le \rho^2<G(z),
\]
where $G$ is smooth on $[s,n]$, positive inside, zero at the ends and $G'(s)>0>G'(n)$. The notation means that all points with $z$ in the interval and transverse squared distance less than $G(z)$ belong to the open body. If
\[
 \max\{-2(z-s),-2G(z)/(n-z)\}\ \le\ G'(z)\ \le\
 \min\{2(n-z),2G(z)/(z-s)\},\qquad s<z<n,                         \tag{P}
\]
then $s\in S_D$ and $n\in N_D$. A sufficient second-order condition is $-4\le G''\le0$ throughout. Condition (P) also admits smooth nonconcave profiles with arbitrarily many changes of curvature and no common bound on the second derivative.

## proof
On the open arc put $Q=\sqrt{4\rho^2+G'^2}$. The normal is $(2\rho,-G')/Q$, so
\[
 c_t=\rho[2(z-t)+G']/Q,\qquad e_t=[2G-(z-t)G']/Q.
\]
The four bounds in (P) state exactly $c_s\ge0$, $e_n\ge0$, $c_n\le0$, $e_s\ge0$. At an interior maximum of G all four signs are strict, and continuity gives strictness on an open arc. The products extend to the poles by the smooth wall formulas. If $-4\le G''\le0$, Taylor bounds at either endpoint $q=s,n$ give
\[
 0\le G(z)+(q-z)G'(z)\le 2(q-z)^2 .
\]
With $G(z)>0$, these bounds imply (P).

For a concrete family take
\[
 G(z)=\tfrac32 (1-z^2)+\frac{\epsilon}{m}\chi(z)\cos(mz),
 \qquad -1\le z\le1 ,
\]
with a smooth cutoff $\chi$ supported in $(-1/2,1/2)$ equal to one on $[-1/4,1/4]$, and m a positive integer. For the unperturbed profile the four bounds of (P) are strict on the open interval. Indeed its derivative is $-3z$, the two candidate lower bounds are $-2(z+1),-3(1+z)$ and the two upper bounds $2(1-z),3(1-z)$. They have uniform positive slack on the support of $\chi$. The perturbation has uniformly $O(\epsilon)$ value and first derivative there, so for all sufficiently small fixed $\epsilon>0$ positivity and (P) hold for every m. On the central interval the second derivative is $-3-\epsilon m\cos(mz)$, giving the claimed variations. The same holds for the sign changes of the meridian curvature for large m, since
$(\sqrt{G})''=(2GG''-G'^2)/(4G^{3/2})$ and $G,G'$ are bounded with G bounded away from zero there. The functions are unchanged at the pole charts. Each wall is a smooth embedded sphere of revolution, obtained from the unperturbed one by multiplying the transverse coordinates by the smooth positive factor $\sqrt{G/(\tfrac32(1-z^2))}$ extended as one near and beyond the endpoints. No nonzero quadratic polynomial can vanish on such a wall. Comparing the Fourier modes of orders one and two along the horizontal circles would reduce it to $c\rho^2+Q_2(z)$ for a polynomial of degree at most two in z, which would force either the zero polynomial or a quadratic G. The perturbation is nonzero and vanishes outside the central region.

Strictly nested examples with two such profiles result by scaling one body about zero by a factor of three, using small enough $\epsilon$ for strict inclusion by the original ellipsoid separation. The transformed function is $9G(z/3)$ and satisfies the scaled inequalities. In general strict inclusion of such bodies ensures strict nesting of their two open material axis intervals.

# Theorem. An all-span exclusion using four levels or two derivative tests and two levels

## statement
Fix any prescribed $k>0$ and unit d, and one incident plane $p=\exp(ikd\cdot x)$ with coefficient exactly one. Let A and B be nonempty bounded connected open sound-soft materials in three dimensions with connected own exteriors and compact connected smooth embedded one-sided full boundaries. Suppose $\overline A\subset B$, and A meets its axis of revolution parallel to d in open material. Use the physical Dirichlet totals with Sommerfeld outgoing scattered parts. Under equality of the complete complex far fields use the frozen implications that B is coaxial and that with exactly one strictly lower axial Dirichlet eigenvalue than $k^2$ in the shell, counted with multiplicity, $W_A,W_B$ have strict opposite signs on the open meridians.

Such a one-lower-value match is excluded under any of the geometric conditions in P2, allowing folds in those tests. In particular it is excluded for any two strictly nested coaxial profiles as in P3 satisfying (P), independently of centers and sizes. This includes $-4\le G_D''\le0$ for both squared radii, hence all nested coaxial spheroids with $R_D^2\le2h_D^2$ in terms of transverse and axial semiaxes, as well as the nonconcave examples in P3. No pressure phase-span bound is needed. The four-level exclusion uses only the common polynomial with the ordered pressure signs. The one-sided exclusions using the positive leading coefficient also use the physical flux.

## proof
The frozen implication used here is the pressure sign conclusion in research/cb3d-n2sv-20261217/review-boundary/manuscript.md at 6692e9f454c7d044f1057e4bc3767cf7c1db05ef, with the same material normals and south-to-north orientation as in (R1). The two pressure integrals yield the common degree-two polynomial by (R1) and its shell comparison, with $J>0$ by (R2). P2 now applies. For the profiles, use the actual poles for P2 item 1 by P3. For a spheroid the squared radius is $R_D^2(1-(z-m_D)^2/h_D^2)$ with second derivative $-2R_D^2/h_D^2$. This proves all the stated exclusions without asserting that arbitrary smooth nested pairs pass a geometric test.
