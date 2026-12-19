Run_id: 20261219T025425Z_3d325067846c. Statement: Use the nested geometries of M2, $t$ the normalized cumulative area parameter of the wall D in meridian order from south to north, including folds. Suppose the physical pressure $q=\partial_{\nu_D}U_D$ for the sole wave $p=e^{ikz}$, full Dirichlet trace zero and Sommerfeld outgoing remainder belongs to a space as in M1. In particular this property is an input under the frozen one-lower-level matching hypotheses, taking the columns of the full real axial doublet. No short-wall hypothesis is needed. Then
\[
  \max_{j=0,1,2}\|t^j-H_j\|_\infty\ \ge\ \delta_C.                       \tag{M4}
\]
In particular the following geometric and column conditions exclude a match with the stated pressure input:
\[
 \eta=\sup_{\partial D}|t-(1+w)/2|,\quad
 \epsilon=\sup_{\partial D,\,l\in\{0,1,2,n,n+2\}}
               |h_l(kr)/h_l(kR)-1|,\qquad
 2\eta+17\epsilon+48/\sqrt n<\delta_C .                                 \tag{M5}
\]
The approximation part of the test is attainable for every prescribed tolerance on sufficiently large centered spheres, and persists with strict tolerance under sufficiently small radial and area-coordinate errors as quantified here. This statement is about the approximation, with no claim that such spheres are shell doublets with a specified C.. Proof:
# Lemma M1. Three quantitative moments on a possibly long wall

## statement

Let $\mathcal Q$ be a complex two-dimensional space spanned by two real continuous functions on $[0,1]$ with the property that every nonzero real member has at most two sign changes. Use probability measure $dt$ and any constant $C$ such that $\|q\|_\infty\le C\|q\|_1$ on $\mathcal Q$. Then $C\ge1$ and
\[
 \max_{0\le j\le2}\left|\int_0^1 t^j q(t)\,dt\right|
 \ \ge\ \delta_C\|q\|_1,\qquad \delta_C=(64\pi^3 C^2)^{-1}.                \tag{M1}
\]
The constant C exists and can be computed or bounded using only the two columns.

## proof

Take $q\ne0$. The average over unit phases of the $L^1$ norm of $\Re(\alpha q)$ is $(2/\pi)\|q\|_1$. Choose a phase attaining at least the average and write h for the real projection. Between its successive nonzero sign blocks choose one cut each, including the possibility of a zero interval between blocks. The number of cuts is $m\le2$. There is a real polynomial B, a signed product of $t-t_i$ over these cuts, with $Bh\ge0$. In the constant-sign case take the signed empty product. Its coefficient absolute sum is at most $2^m\le4$. Delete intervals of radius $r=1/(4\pi C)$ about the cuts. Since $\|h\|_\infty\le C\|q\|_1$, the loss in $\int|h|$ is at most $4rC\|q\|_1$. On the remaining set $|B|\ge r^2$. Thus
\[
 4\max_j|\int t^j q|\ge \int Bh\ge r^2\|q\|_1/\pi.
\]
This proves (M1). For instance, if the real basis vector of values is $b(t)$, $C=\max |b(t)|^2/\lambda_{\min}(\int b b^t)$ works by bounding the squared $L^2$ norm below by the smallest eigenvalue times the squared coefficient norm and above by $\|q\|_1\|q\|_\infty$.

# Lemma M2. Finite dephased rows generated at an interior point

## statement

Use bounded connected smooth sound-soft materials A and B, strictly nested $\bar A\subset B$ with connected individual exteriors and compact connected embedded one-sided complete walls, both invariant about the z-axis and meeting it in open material. Fix any $c e_z$ in A, $k>0$, $D=A$ or B, $r=|y-ce_z|$ and $w=(y_3-c)/r$ on the source wall $\partial D$. Let $P_l$ be the Legendre polynomial with $P_l(1)=1$ and $h_l$ the outgoing spherical Hankel function. For any $R>0$ put
\[
  T_l(y)=\frac{h_l(kr)}{h_l(kR)}P_l(w),\qquad
  A_l=\frac{(-i)i^l}{k h_l(kR)}.
\]
Any finite complex sum $\sum b_lT_l$ with $\sum b_lA_l=0$ is uniformly approximable on this wall by finite complex combinations of the dephased differences
\[
 L_s(y)=e^{-iks}\frac{e^{ik|y-se_z|}}{4\pi|y-se_z|}
          -e^{-ikc}\frac{e^{ikr}}{4\pi r},                              \tag{M2}
\]
where $se_z$ may be taken in any given open axial interval about $ce_z$ contained in A.

## proof

View each row as a field in y. For $s=c$ the j-th derivative in s of the first term of (M2) is outgoing with far amplitude
\[
 (4\pi)^{-1}[-ik(1+\mu)]^j e^{-ikc(1+\mu)},\qquad \mu=\hat y_3.
\]
This follows by differentiation of the kernel expansion away from the sources. The outgoing spherical modes solve Helmholtz off their center by separation of variables, with $h_l(x)\sim(-i)^{l+1}e^{ix}/x$; the standard real Bessel Wronskian ensures no positive real denominator zero. Their amplitudes are $e^{-ikc\mu}(-i)^{l+1}P_l(\mu)/(k h_l(kR))$. Hence the sum has the common exponential factor times a polynomial vanishing at $\mu=-1$. Such polynomials are spanned by $(1+\mu)^j$ for $j\ge1$. Match its amplitude exactly by a finite combination of **positive** order derivatives above. By Rellich and continuation the combination equals the sum off the center. Each derivative is uniformly approximable on the compact separated wall by its ordinary one-sided finite differences, whose coefficients sum to zero. This uses only (M2). No claim that the unrestricted Runge property survives imposition of a moment constraint is required.

# Lemma M3. A small correction with nonzero far value

## statement

Write $x=kR\ge20$, $n=\lfloor x/2\rfloor$. At radius R the trace $P_n(w)-P_{n+2}(w)$ has supremum at most $6/\sqrt n$, but
\[
 |A_n-A_{n+2}|\ge R/(4\sqrt2),\qquad |A_j|\le\sqrt2 R
             \quad (0\le j\le n+2).                                  \tag{M3}
\]
For $j=0,1,2$ expand $((1+w)/2)^j=\sum_{l=0}^j b_{jl}P_l(w)$. Define
\[
 a_j=\frac{\sum_l b_{jl}A_l}{A_n-A_{n+2}},\qquad
 H_j=\sum_l b_{jl}T_l-a_j(T_n-T_{n+2}).
\]
Then $|a_j|\le8$ and each $H_j$ is uniformly approximable by (M2).

## proof

For $z=w+i\sqrt{1-w^2}\cos\varphi$ the mean of $z^l$ over $[0,\pi]$ is $P_l(w)$. Indeed summing the geometric series at small real parameter h gives the mean of $(1-hz)^{-1}$, equal to $(1-2hw+h^2)^{-1/2}$ by the tangent half-angle substitution and continuation from real cosine coefficient. Set $s=\sqrt{1-w^2}$. Since $|1-z^2|\le4s$ and $|z|^n\le e^{-ns^2\sin^2\varphi/2}$, the difference is bounded by $4s$ times the mean of this exponential. For $s>0$ reflection and $\sin\varphi\ge2\varphi/\pi$ on the first half give at most $4\sqrt{\pi/2}/\sqrt n$, and at $s=0$ the difference vanishes.

For $v_l(x)=x h_l(x)$ the spherical equation gives $v_l''+(1-l(l+1)/x^2)v_l=0$. The outgoing normalization at infinity gives $\Im(\bar v_l v_l')=1$ by conservation, and
\[
 \frac{d}{dx}\left\{|v_l'|^2+(1-l(l+1)/x^2)|v_l|^2\right\}
       =2l(l+1)x^{-3}|v_l|^2 .
\]
The expression in braces tends to 2 for fixed l by the outgoing asymptotic and its derivative (also immediate from the finite spherical Hankel expansion). Thus at the stated x where $l\le n+2$ the potential coefficient is at least $1/2$, and $1/\sqrt2\le|v_l(x)|\le2$. The standard spherical recurrence $v_{n+2}+v_n=(2n+3)v_{n+1}/x$ now gives
\[
 |A_n-A_{n+2}|=R\frac{(2n+3)|v_{n+1}|}{x|v_n v_{n+2}|}\ge R/(4\sqrt2).
\]
The coefficients in the three expansions are respectively $(1)$, $(1/2,1/2)$, $(1/3,1/2,1/6)$, nonnegative and summing to one. This proves the bound on $a_j$. Apply M2 to the corrected sum.

# Theorem. A quantitative both-rank exclusion with finite axial observations

## statement
Use the nested geometries of M2, $t$ the normalized cumulative area parameter of the wall D in meridian order from south to north, including folds. Suppose the physical pressure $q=\partial_{\nu_D}U_D$ for the sole wave $p=e^{ikz}$, full Dirichlet trace zero and Sommerfeld outgoing remainder belongs to a space as in M1. In particular this property is an input under the frozen one-lower-level matching hypotheses, taking the columns of the full real axial doublet. No short-wall hypothesis is needed. Then
\[
  \max_{j=0,1,2}\|t^j-H_j\|_\infty\ \ge\ \delta_C.                       \tag{M4}
\]
In particular the following geometric and column conditions exclude a match with the stated pressure input:
\[
 \eta=\sup_{\partial D}|t-(1+w)/2|,\quad
 \epsilon=\sup_{\partial D,\,l\in\{0,1,2,n,n+2\}}
               |h_l(kr)/h_l(kR)-1|,\qquad
 2\eta+17\epsilon+48/\sqrt n<\delta_C .                                 \tag{M5}
\]
The approximation part of the test is attainable for every prescribed tolerance on sufficiently large centered spheres, and persists with strict tolerance under sufficiently small radial and area-coordinate errors as quantified here. This statement is about the approximation, with no claim that such spheres are shell doublets with a specified C.

## proof
For the physical solution extended by zero, $(\Delta+k^2)U_D^0=q\,dS$ on the wall as a distribution in three-space. Hence $U_D^0=p-S_D q$ by entire outgoing uniqueness, where $S_D$ uses $e^{ikr}/(4\pi r)$. Thus each difference (M2) pairs bilinearly to zero with q on the full wall by using the two interior observations. The axial measure after integrating out rotations is $|\partial D|dt$ and separation is positive. The pressure is nonzero as a function by Cauchy uniqueness and the incident term at infinity. Uniform approximation gives $\int qH_j\,dt=0$. Now M1 proves (M4), since each moment is bounded by the uniform error times $\|q\|_1$. The same contradiction follows already from finite rows whenever all three errors are strictly below $\delta_C$, by preserving the strict margin under simultaneous approximation.

Since $|P_l|\le1$ by the integral representation, passing radially from R to the actual points costs at most $\epsilon(1+2|a_j|)$, and changing the angular coordinate in the target costs at most $2\eta$. Apply M3 to the remaining correction. On the centered sphere $\eta=\epsilon=0$ and $n$ can grow without bound. For any fixed such R and n all five radial ratios are continuous near R, so the claimed tolerances exist. This construction uses one common material wall and one interior observation interval. It does not establish uniform bounds on C over arbitrary geometries, and it does not assert that (M5) improves previous sphere exclusions.


Use AGENTS.md to verify the above proof for the statement.