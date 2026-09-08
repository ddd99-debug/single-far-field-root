# Scope of the formal nonlinear extension

This extension concerns formal power series only. It proves solvability of all nonlinear boundary coefficients at the transverse seed. No convergence in the deformation parameter is asserted. The preceding C8 proof and all of its exact prerequisites are included in full.

# definition def:entire-angular-space

## statement

Let $\mathcal E_{\mathbb C}$ be the space of entire functions of one complex variable $\mu$, and let $\mathcal E_{\mathbb R}$ be those real on the real line. All vector spaces below are regarded as real when real and imaginary parts are mixed. Write $F^\#(z)=\overline{F(\bar z)}$. These spaces are closed under products, derivatives and $\#$. Integrals and boundary functions refer to $\mu=\omega\cdot d$ on the unit sphere.

A Legendre series represents a member of $\mathcal E_{\mathbb C}$ if and only if its coefficients decrease faster than every exponential in degree. To see the forward direction, approximate the entire function on $[-1,1]$ by its Taylor polynomial of degree $\ell-1$. Cauchy's coefficient estimate on any circle $|z|=R>1$ bounds the error by $C_RR^{-\ell}$. Orthogonality removes the polynomial from the degree-$\ell$ Legendre coefficient, leaving at most a polynomial factor in $\ell$ times this error. Since $R$ is arbitrary, the decay assertion follows. Conversely, the Legendre recurrence bounds the polynomials exponentially in degree on every complex compact set, so such a series converges locally uniformly everywhere and is entire. The same argument applies to the basis $\psi_\ell=\sqrt{2\ell+1}P_\ell$.

# lemma lem:entire-trace-outgoing-extension

## statement

For each $f\in\mathcal E_{\mathbb C}$ on $r=a$, its outgoing extension
\[
 \mathscr E_a f(r,\omega)=\sum_{\ell\geq0}
 f_\ell\frac{h_\ell(r)}{h_\ell(a)}\psi_\ell(\omega)
\tag{38}
\]
is a Helmholtz solution for every $r>0$, is outgoing at infinity, and has entire angular dependence at each positive radius. Fixed radial derivatives have the same angular property. It is the unique outgoing field with the specified trace on $r=a$.

## proof

On every positive compact radial interval the normalized Hankel polynomial converges uniformly to1 as degree tends to infinity: the dominated exponential-series argument in the preceding proof is uniform for the bounded radial variable. Thus its quotient grows at most exponentially in degree on any compact annulus bounded away from zero. The radial recurrence or differentiation of the finite polynomial gives the same conclusion for each fixed number of derivatives, with additional polynomial degree factors. The faster-than-every-exponential coefficients in(38) therefore give locally uniform smooth convergence with entire angular extension on every complex angular compact set. Each term solves Helmholtz. Its trace equals $f$.

The estimates already proved in C7,
\[
\left|r\frac{h_\ell(r)}{h_\ell(a)}\right|\leq ae^a,
\quad
\left|r(\partial_r-i)\frac{h_\ell(r)}{h_\ell(a)}\right|
\leq\frac{ae^a(\ell+1)}r\quad(r\geq a,\ell\geq40),
\]
justify the uniformly outgoing Sommerfeld condition after summation. Finitely many lower degrees cause no issue. Uniqueness follows by projecting an outgoing solution onto harmonics: its degree-$\ell$ radial component is a multiple of $h_\ell$, and $h_\ell(a)\ne0$. Equivalently it is standard exterior Dirichlet uniqueness on a sphere.

# lemma lem:entire-real-quotient

## statement

Suppose $G(z)=\gamma(1-i cP_3(z))$, with $c>0$ and $\gamma\ne0$. If $Z$ is entire and $Z/G$ is real on $[-1,1]$, then $Z/G$ extends to a member of $\mathcal E_{\mathbb R}$.

## proof

Reality implies $ZG^\#=Z^\#G$ on the interval, hence everywhere. The polynomials $G$ and $G^\#$ have no common zero: a common zero would require $P_3$ to equal both $i/c$ and $-i/c$. Thus at each zero of $G$, the identity forces a zero of $Z$ with at least the same multiplicity. Every possible pole is removable, so the quotient is entire and equals its $\#$ conjugate.

In particular, the two boundary displacements in C7 belong to $\mathcal E_{\mathbb R}$. The inner one already had this property from its coefficient decay. For the outer one its numerator is entire by(38), and the lemma applies to its nonvanishing real-sphere derivative polynomial.

# definition def:formal-trace-map

## statement

Work first at wavenumber1. Let
\[
 S_{v,\theta}(r,\omega)=e^{i\theta}(f_0(r)+ivf_3(r)Y(\omega))
\]
be the exact two-sphere seed. Choose the C8 amplitude $v_*$ and either of its phases $\theta_*$. Seek formal unknowns
\[
 X(t)=(z_a(t),z_b(t),f(t),v(t),\theta(t))
\]
in the real vector space
$\mathcal X=\mathcal E_{\mathbb R}^2\times\mathcal E_{\mathbb C}\times\mathbb R^2$,
with constant parameter terms $v_*,\theta_*$. Define formal radial graphs and total field by
\[
 r_j(t,\mu)=r_j+t z_j(t,\mu),\quad r_a=a,\ r_b=b,
\]
\[
 U(t)=(1-t)S_{v(t),\theta(t)}+t p+t\mathscr E_af(t),\qquad p=e^{ix\cdot d}.
\tag{39}
\]
The incident part of(39) is exactly
\[
 I(t)=(1-t)e^{i\theta(t)}q_{0,v(t)}+tp;
\tag{40}
\]
all remaining terms are outgoing coefficient by coefficient.

Because $S_{v,\theta}$ vanishes at both fixed radii for all $v,\theta$, the two composed traces in(39) are divisible by $t$. Let $\mathscr R(t,X)\in\mathcal E_{\mathbb C}^2[[t]]$ be those traces divided by $t$, interpreted by radial Taylor expansion. Each coefficient is a finite combination of products, fixed radial derivatives, outgoing extension and finite scalar derivatives in $v,\theta$. It is therefore a well-defined entire angular function; no assertion that the radial Taylor series converges is required here.

At $t=0$, with $g_j=\partial_r S_{v,\theta}(r_j)$,
\[
 \mathscr R(0,X)=
 (p_a+f+g_a z_a,\ p_b+\mathcal P f+g_bz_b).
\tag{41}
\]
Choose a constant $X_0$ solving(41) using C7. The outgoing correction here differs from C7's scattered-field derivative by the seed outgoing part, because the derivative of $(1-t)S$ contributes $-S$. That seed has zero boundary traces, so(41) is exactly the same first-order system and does not change its plane coefficient.

# lemma lem:fixed-flux-projection

## statement

At the chosen base let
\[
 \lambda(A,B)=\operatorname{Im}\left[
 b^2\int_{S^2}\overline{g_b}B\,d\omega-
 a^2\int_{S^2}\overline{g_a}A\,d\omega\right].
\]
Put $Y_0=(0,i g_b)$ and
\[
 \Pi(A,B)=(A,B)-Y_0\lambda(A,B)/\lambda(Y_0).
\]
Then $\lambda(Y_0)=b^2\int|g_b|^2>0$. For any formal $X(t)$ with constant term $X_0$, the equation $\Pi\mathscr R(t,X(t))=0$ implies the full trace equation $\mathscr R(t,X(t))=0$.

## proof

The projected equation gives $\mathscr R=c(t)Y_0$ for a real scalar formal series $c(t)$. Every coefficient field in(39) solves the real-wavenumber Helmholtz equation on a punctured neighborhood containing the moving annulus. Green's identity there gives zero imaginary boundary flux. Formally, after the common trace factor $t$ is removed, this has the form
\[
 \lambda_t(\mathscr R)=0,
\]
where $\lambda_t$ is a real-linear functional on trace pairs with coefficients determined by the normal derivatives and surface Jacobians of the formal field and graphs. Its constant term is $\lambda$ (a harmless overall sign may be chosen in the flux convention). Thus $c(t)\lambda_t(Y_0)=0$; the second factor has nonzero constant term and is invertible in $\mathbb R[[t]]$. Hence $c(t)=0$.

To justify the formal flux identity, at any chosen coefficient order truncate the series to sufficiently high finite order. The coefficients in(38) define actual fields for all positive radii. The truncated real radial graphs are smooth, positive and strictly nested for sufficiently small real $t$. Green's identity holds for these actual fields on these actual annuli. Its Taylor coefficients through the chosen order are exactly the formal coefficients in question, proving the asserted identity at every order. This reasoning proves a formal identity and assumes no convergent infinite deformation.

# lemma lem:linearized-projected-trace-is-bijective

## statement

The real linear map
\[
 D_X(\Pi\mathscr R)(0,X_0):\mathcal X\longrightarrow\ker\lambda
\tag{42}
\]
is bijective. Its inverse maps entire angular data to entire angular corrections.

## proof

The linearized inner trace determines the complex outgoing trace correction from the inner real displacement, parameter corrections, and prescribed inner source. Eliminating it from the outer trace and then eliminating the real outer displacement gives precisely the real operator of C7, together with the two amplitude/phase correction columns at its solution.

There is exactly one automatic real source condition, namely $\lambda=0$. More explicitly, for arbitrary outgoing inner trace $A$, Green's bilinear identity with the zero-boundary seed gives the complex identity
\[
 b^2\int\overline{g_b}\mathcal P A
 =a^2\int\overline{g_a}A.
\tag{43}
\]
It can also be checked directly in the two resonant degrees, since the corresponding propagation factors are real and $g_{b,\ell}=a^2g_{a,\ell}/(b^2p_\ell)$. Thus the mean condition for the eliminated scalar source $\operatorname{Im}(\overline{g_b}(B-\mathcal P A))$ is exactly $\lambda(A,B)=0$.

On the weighted real Hilbert spaces the shape operator is Fredholm of index-3 and has zero kernel, by C7's full Schur reduction. In the zero-mean output space its range has codimension two. C8's compatibility Jacobian proves that the two parameter correction columns have independent images in this quotient. To identify these columns precisely, differentiate(41) in $v,\theta$ at its solution and eliminate the trace and outer displacement as above. Differentiating the exact C8 shape elimination gives the same two quotient columns, up to a common nonzero normalization or sign. The nonzero Jacobian is invariant under those changes. Therefore adding the two real parameter variables makes the reduced map bijective onto the weighted zero-mean output space. Restoring the uniquely determined inner outgoing trace and outer real displacement proves (42) in the weighted setting. Projection does not alter this derivative: differentiating the flux identity at the zero residual shows its image is already in $\ker\lambda$.

For entire source data, the two fixed parameter columns are entire after undoing the weight: they are obtained by differentiating the finite-band operator and the entire C7 field. Subtract the solved scalar parameter terms. Every shifted high-block inverse remains uniformly bounded, so its tail estimate is controlled by the faster-than-every-exponential source tail and the likewise decaying backward imaginary block. The weighted shape solution therefore decreases faster than every exponential. Undoing the fixed exponential weight preserves that property and gives an entire real inner displacement.

The inner trace equation now fixes an entire complex outgoing trace. Its extension(38) has an entire outer numerator. The eliminated imaginary condition makes the outer displacement quotient real, and the entire-real-quotient lemma makes that displacement entire as well. This proves existence in the stated spaces. Uniqueness there follows from uniqueness in the weighted Hilbert space and the unique trace eliminations.

# lemma lem:algebraic-formal-implicit-recursion

## statement

Let $\mathcal X,\mathcal Y$ be real vector spaces, and let a formal map $F(t,X)$ near $(0,X_0)$ have well-defined coefficientwise multilinear Taylor operations, with $F(0,X_0)=0$ and bijective linear derivative $D_XF(0,X_0):\mathcal X\to\mathcal Y$. Then there is a unique formal series $X(t)=X_0+\sum_{n\geq1}X_nt^n$ satisfying $F(t,X(t))=0$.

## proof

After $X_1,\ldots,X_{n-1}$ have been determined, the degree-$n$ coefficient is $D_XF(0,X_0)X_n+K_n$, where $K_n$ is determined by earlier coefficients. Any occurrence of the new coefficient in a higher-order term is multiplied by enough positive powers of $t$ or $X-X_0$ to lie above degree $n$. Thus set $X_n=-D_XF(0,X_0)^{-1}K_n$. This gives existence and uniqueness inductively. At every fixed order only finitely many Taylor partitions occur. No norm estimate or convergence conclusion is part of this elementary formal result.

# theorem thm:all-formal-boundary-orders

## statement

Fix the original $k>0$ and $d\in S^2$. At either phase of the unique transverse amplitude seed from C8, with a fixed real representative of that initial phase, there exist unique real formal amplitude and phase series $v(t),\theta(t)$, formal radial graph series about radii $a/k,b/k$, and a common formal Helmholtz field whose incident part is exactly
\[
 (1-t)e^{i\theta(t)}q_{0,v(t)}(kx)+t e^{ikx\cdot d},
\]
with outgoing remainder coefficient by coefficient, such that every coefficient of both composed Dirichlet boundary traces vanishes. All angular boundary coefficients are entire in $\mu=\omega\cdot d$ and real on the real line. Every outgoing coefficient is an actual outgoing Helmholtz solution, smooth at all positive radii after the appropriate scaling. The first boundary coefficients are not both zero.

Uniqueness means uniqueness of these formal coefficients for the chosen initial phase and the specified radius/field parametrization(39)--(40). For each finite truncation order, the boundary graphs are actual real analytic, strictly nested admissible surfaces for sufficiently small real $t$, and the common field's boundary traces vanish to that finite order.

No convergence of the full series in $t$ is claimed. The theorem does not give a nonlinear exact pair with equal pure-plane far fields and does not resolve either terminal alternative A or B.

## proof

At wavenumber1, apply the formal recursion lemma to $F=\Pi\mathscr R$ in(42). Its Taylor operations are well defined in the entire angular spaces by the trace-map definition and the outgoing extension lemma. Its base solution is C7's analytic first-order solution at the C8 transverse parameter. The bijective derivative supplies unique coefficients in $\mathcal X$ at every order. The fixed-flux projection lemma then forces the full, unprojected residual to vanish as a formal series. The outgoing and incident decomposition is exactly(39)--(40); $e^{i\theta(t)}$ has unit modulus as a real formal series because $\theta(t)$ is real. Nontriviality of the initial boundary coefficients is the one proved in C7.

For a fixed finite order, its finitely many entire angular boundary coefficients define real analytic radial graphs close to the positive radii $a,b$. Boundedness on the real sphere and $b-a>0$ ensure positivity and strict separation for sufficiently small real $t$. Their enclosed domains are bounded, with analytic boundary and connected exterior. Using the finite amplitude and phase polynomials and the finite outgoing correction series in(39) gives actual analytic-in-$t$ fields on a common annular neighborhood. Their Taylor traces have the claimed vanishing coefficients, by the formal identities. This establishes only finite-order trace matching, not exact traces at nonzero $t$.

Finally substitute $y=kx$ and divide every radial displacement coefficient by $k$, just as in C7. This preserves the coefficient-one target plane and maps each outgoing coefficient to a genuine outgoing wavenumber-$k$ field. All formal identities and finite-truncation admissibility checks transform exactly. The argument gives no estimate uniform in truncation order and hence no assertion of convergence or terminal equality.
