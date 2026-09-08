# Pure-incidence separation and a compactness alternative

These are author-derived consequences of exact spherical scattering and the exterior perturbation argument used in C10. They clarify two possible ways to reach the original terminal problem. Neither constructs the required sequence or global branch.

# lemma lem:plane-data-gap-at-seed-balls

## statement

At wavenumber1, with the far-field convention $u^s(r\omega)=e^{ir}A(\omega)/r+O(r^{-2})$, the prescribed coefficient-one plane produces far-field patterns for balls of radii a,b whose normalized $L^2(S^2)$ distance is greater than1. Consequently a neighborhood of this pair in the topology of smooth radial graphs has pure-plane far-field distance greater than1/2. At the original k, these bounds become1/k and1/(2k) in the corresponding convention.

## proof

In the normalized zonal basis $\psi_\ell=\sqrt{2\ell+1}P_\ell$, the incident plane has coefficients $i^\ell\sqrt{2\ell+1}j_\ell(r)$. The outgoing scattered coefficient for a ball of radius s is its negative boundary coefficient divided by $h_\ell(s)$. Since the far-field factor of $h_\ell$ is $(-i)^{\ell+1}$, the far-field coefficient is

\[
 A_\ell(s)=i\sqrt{2\ell+1}\,j_\ell(s)/h_\ell(s).
\]

Because b-a=2pi, direct substitution into the elementary degree-one formulas gives

\[
 j_1(a)y_1(b)-j_1(b)y_1(a)=\frac{a-b}{a^2b^2},
 \qquad |h_1(s)|=\frac{\sqrt{s^2+1}}{s^2}.
\]

Thus the absolute difference of the degree-one coefficients is exactly

\[
 \delta_1=\frac{\sqrt3(b-a)}{\sqrt{(1+a^2)(1+b^2)}}>1.
\]

Indeed a<1, b<7, b-a>6 give denominator less than10 and numerator greater than6sqrt3>10. For clarity, the bound b<7 follows without a numerical approximation: the increasing quadratic $2P^2+15P+75-20\pi^2$ is positive at P=5 because $\pi^2<10$, hence its positive root P is less than5. Therefore $b=\pi+\sqrt{\pi^2+P}<22/7+\sqrt{(22/7)^2+5}=7$. The full normalized L2 distance is at least this one coefficient difference. Uniform smooth-domain continuity of the physical far-field map, proved by the fixed-annulus operator perturbation in C10, gives a neighborhood with distance greater than1/2. Dilation y=kx supplies the stated common factor1/k.

# lemma lem:local-auxiliary-incidence-floor

## statement

In a sufficiently small fixed smooth-graph neighborhood of the seed balls there is a constant eta>0 such that a pair with equal physical far fields for incidence $p_d+q$ must satisfy $\|q\|_{C^1(\overline B_R)}\geq\eta$, where R contains all the obstacles and q is any Helmholtz incident field regular on a neighborhood of that ball. The same assertion with a smaller eta holds for far-field differences tending to zero.

## proof

The previous lemma gives a positive lower bound delta on the plane-data difference in this neighborhood. The uniform boundary-correction estimate from C10, applied to boundary data minus q, gives $\|A_D(q)\|_{L^2}\leq C\|q\|_{C^1(\overline B_R)}$, with C uniform for the two graph neighborhoods. The elementary trace bound from C1 to H^(1/2) is uniform because the graph parametrizations have uniform C1 bounds. Linearity gives

\[
 \delta\leq\|A_{D_a}(p_d)-A_{D_b}(p_d)\|
 \leq\|A_{D_a}(p_d+q)-A_{D_b}(p_d+q)\|+2C\|q\|_{C^1}.
\]

For exact equality take eta=delta/(2C); when the first term is at most delta/2, take eta=delta/(4C). Thus the auxiliary incidence cannot tend to zero while the geometry stays near this fixed seed pair and the discrepancy tends to zero. Multiplying a total field by a scalar does not evade this conclusion when the plane coefficient is restored to one.

# proposition prop:compactness-route-to-exact-terminal-counterexample

## statement

Suppose there is a sequence of admissible pairs $(D_{1,n},D_{2,n})$, all in a fixed ball, with the following properties. For j=1,2, their boundaries converge by C1 diffeomorphisms to smooth boundaries of admissible domains $D_{j,*}$; the diffeomorphisms extend to the exterior truncated at a common outer sphere and converge to the identity there. The symmetric-difference volumes have a positive lower bound. Let q_n solve Helmholtz on a neighborhood of the containing ball with $\|q_n\|_{C^1}\to0$. If

\[
 \|A_{D_{1,n}}(p_d+q_n)-A_{D_{2,n}}(p_d+q_n)\|_{L^2(S^2)}\to0,
\]

then the two limit domains are distinct admissible obstacles with exactly equal full complex far fields for the original coefficient-one plane. These hypotheses would therefore prove terminal alternative B. They have not been established by the annular construction.

## proof

The domain-perturbation proof in C10 works at any fixed smooth admissible limit domain. To check this extension, truncate its connected exterior at a sphere outside the common containing ball and use the same exact outgoing spherical DtN form. The trace inequality and compact H1 to L2 embedding give the same coercive-plus-compact Fredholm argument. A homogeneous solution has zero outer trace by the strictly positive imaginary DtN multipliers and zero outer normal derivative by the weak boundary condition. It vanishes in an outer collar by the local constant-coefficient Cauchy uniqueness (or analytic continuation of Helmholtz solutions), then throughout the connected exterior by unique continuation. This proves injectivity and hence bounded inversion. The C1 diffeomorphism perturbation gives uniform inversion and convergence of the solution operators exactly as in C10.

It follows that $A_{D_{j,n}}(p_d)\to A_{D_{j,*}}(p_d)$ in every smooth far-field norm, and that $A_{D_{j,n}}(q_n)\to0$. Linearity and the discrepancy assumption yield equality of the two limit far fields in L2. Far-field patterns are smooth, so this is equality at every observation direction. The limits are smooth, bounded and have connected exterior by the stated hypotheses. Convergence by the diffeomorphisms implies convergence in measure of the domains; hence their symmetric-difference volumes converge. The positive lower bound makes the two limits distinct. Incidence, k, d, amplitude and radiation have remained the original ones throughout the limit argument.

# lemma lem:normalized-auxiliary-pointwise-lower-bound

## statement

For the actual C10 incident homotopy, after restoring the plane coefficient to one, the auxiliary incident term obeys the exact bound

\[
 \|q_t\|_{C^1(\overline B_R)}\geq |q_t(0)|
          =\frac{|1-t|}{a|t|},\qquad t\ne0,
\]

for every containing ball centered at the seed center, regardless of the real amplitude v(t) and unit phase. Thus no subsequence with t tending to zero can satisfy the small-auxiliary-incidence hypothesis in the compactness proposition. This is an author-derived direct consequence of the checked seed decomposition, not a separately submitted verifier theorem.

## proof

The regular incident part of $f_0+i v f_3Y$ is $q_{0,v}=-i h_0(a)j_0(r)+v h_3(a)j_3(r)Y$. The degree-three regular solid wave vanishes at the origin, while $j_0(0)=1$ and $h_0(a)=-ie^{ia}/a$. Hence $q_{0,v}(0)=-e^{ia}/a$, independently of v. The normalized auxiliary term is $(1-t)e^{i\theta(t)}q_{0,v(t)}/t$. Taking its absolute value at zero proves the formula. Pullback by y=kx keeps the origin and the incident value fixed, so the same bound holds at the original k. No rescaling that restores the prescribed plane coefficient changes this normalized ratio.

# Exact remaining alternatives for this mechanism

One may either construct an exact nonlinear family and continue it until the auxiliary incident part vanishes, or construct the compact approximate sequence in the proposition. The second route could bypass exact correction at each intermediate parameter. It still needs simultaneous small auxiliary incidence, small full complex data discrepancy, distinct limiting geometry and an admissible smooth limit. C10 gives a small discrepancy only while its normalized auxiliary part is large; the local floor explains precisely why its existing seed neighborhood cannot supply the required sequence.
