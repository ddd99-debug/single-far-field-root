Run_id: 20260909T154950Z_0073f3f5079c. Statement: # Exact auxiliary obstructions to continuation from a real Helmholtz frequency

Packet identifier: `C015_complex_frequency_boundary_defect`.

Status: author-side normalized auxiliary statement, prepared for a fresh verifier to be submitted separately by the root. No fresh verdict is contained or asserted here.

Scope: these statements concern entire Helmholtz functions, an interior Dirichlet operator, and elementary parameter dependence. They do not construct physical scattering solutions or a pair of obstacles with the same far field. They do not add frequency data to the original fixed-real-frequency, fixed coefficient-one plane-wave problem. Neither terminal alternative of that problem is asserted. No theorem of the journal version of Liu--Sun--Zhang is used as a proof dependency.

All Sobolev and Hilbert spaces below are complex. On an open set O, write

\[
(f,g)_O=\int_O f\overline g,\qquad
a_O(f,g)=\int_O\nabla f\cdot\nabla\overline g,
\]

with the inner product linear in its first argument. Define
\(H_0^1(O)=\overline{C_c^\infty(O)}^{H^1(O)}\).
A zero-Dirichlet weak Helmholtz solution at frequency k is a function
\(u\in H_0^1(O)\) satisfying

\[
a_O(u,\psi)=k^2(u,\psi)_O
\quad\text{for every }\psi\in H_0^1(O). \tag{W}
\]

Here k² is the algebraic square, not |k|². No pointwise boundary trace on an arbitrary rough open set is silently substituted for membership in H_0^1.

## T1. An entire ball family and its exact boundary defect

Fix an arbitrary real k0>0 and put R=π/k0. For z∈C and x∈C³ define

\[
w_z(x)=\sum_{m=0}^\infty
 \frac{(-z^2(x_1^2+x_2^2+x_3^2))^m}{(2m+1)!}. \tag{1}
\]

This is jointly entire in (z,x), and \((\Delta_x+z^2)w_z=0\). For real x and r=|x| it equals sin(zr)/(zr), with the removable values at zr=0 defined by (1). In particular w_z(0)=1.

Let B=B_R(0)⊂R³ and \(u=w_{k_0}|_B\). Then u is nonzero, belongs to H_0^1(B), satisfies (W) with k=k0, and has

\[
u|_{\partial B}=0,\qquad \partial_\nu u=-1/R,
\qquad \|u\|_{L^2(B)}^2=2\pi R/k_0^2. \tag{2}
\]

For every real ε>0 set zε=k0+iε, and let

\[
t_\varepsilon=w_{z_\varepsilon}|_{\partial B},\quad
q_\varepsilon=\partial_\nu w_{z_\varepsilon}|_{\partial B},\quad
M_\varepsilon=\int_B|w_{z_\varepsilon}|^2,\quad
J_\varepsilon=\int_{\partial B}\overline{w_{z_\varepsilon}}
                    \partial_\nu w_{z_\varepsilon}\,ds.
\]

The two traces are constant on the sphere, and their exact values and mass are

\[
t_\varepsilon=-\frac{i\sinh(\varepsilon R)}{z_\varepsilon R},
\quad
q_\varepsilon=\frac{-z_\varepsilon R\cosh(\varepsilon R)
                         +i\sinh(\varepsilon R)}{z_\varepsilon R^2},
\quad
M_\varepsilon=\frac{\pi\sinh(2\varepsilon R)}
                         {\varepsilon|z_\varepsilon|^2}. \tag{3}
\]

The exact Green identity and its imaginary part are

\[
\int_B\bigl(|\nabla w_{z_\varepsilon}|^2
                    -z_\varepsilon^2|w_{z_\varepsilon}|^2\bigr)
=J_\varepsilon=4\pi R^2\overline{t_\varepsilon}q_\varepsilon,
\qquad
\operatorname{Im}J_\varepsilon=-2k_0\varepsilon M_\varepsilon. \tag{4}
\]

As ε decreases to zero,

\[
\frac{t_\varepsilon}{\varepsilon}\longrightarrow-\frac{i}{k_0},
\qquad q_\varepsilon\longrightarrow-\frac1R,
\qquad M_\varepsilon\longrightarrow\frac{2\pi R}{k_0^2},
\qquad
\frac{\operatorname{Im}J_\varepsilon}{\varepsilon}
\longrightarrow-\frac{4\pi R}{k_0}\ne0. \tag{5}
\]

Moreover w_zε→u in C^m(closure(B)) for each finite integer m≥0, hence in H¹(B). The boundary trace is O(ε) in every fixed C^m boundary norm, but Jε has an imaginary part of exact first order, not o(ε). Thus homogeneous complex-frequency Helmholtz equations plus an O(ε) boundary residual do not, by themselves, force a zero limiting interior field. This last sentence is only a countertest of that abstract implication.

## T2. Failure of a uniform Dirichlet resolvent bound

Let A be the Dirichlet Laplacian in H=L²(B), defined variationally by

\[
\begin{split}
\mathcal D(A)&=\{v\in H_0^1(B):\text{ there exists }f\in H
\text{ with }a_B(v,\psi)=(f,\psi)_B\text{ for all }\psi\in H_0^1(B)\},\\
Av&=f.
\end{split} \tag{6}
\]

For every ε>0 the operator A−zε² is bijective from D(A) onto H and has a bounded inverse on H. Its norm satisfies

\[
\frac{1}{\varepsilon\sqrt{4k_0^2+\varepsilon^2}}
\leq\|(A-z_\varepsilon^2)^{-1}\|_{H\to H}
\leq\frac{1}{2k_0\varepsilon}. \tag{7}
\]

Consequently

\[
\lim_{\varepsilon\downarrow0}\varepsilon
       \|(A-z_\varepsilon^2)^{-1}\|_{H\to H}=\frac{1}{2k_0}. \tag{8}
\]

The lower bound uses exactly the nonzero eigenvector u of T1, not a numerical eigenvalue estimate.

## T3. A nonstationary frequency derivative cannot preserve the full zero boundary

Let O⊂Rⁿ, n≥2, be any nonempty bounded open set. No boundary smoothness or connectedness assumption is made in the first part. Let k0>0 and let u≠0 in H_0¹(O) satisfy (W) at k0.

There do not exist δ>0, a nonzero complex number c, a frequency curve κ:[0,δ)→C, and a family v:[0,δ)→H_0¹(O) such that all of the following hold:

1. κ(0)=k0 and κ(t)=k0+ct+o(t) as real t decreases to zero;
2. v(0)=u and there is h∈H_0¹(O) with
   \(\|v(t)-u-th\|_{H^1(O)}=o(t)\);
3. for every t∈[0,δ) and every ψ∈H_0¹(O),
   \(a_O(v(t),\psi)=\kappa(t)^2(v(t),\psi)_O\).

In particular this excludes a differentiable zero-Dirichlet family parametrized by k0+t or k0+it, and excludes a holomorphic H_0¹-valued family on a complex neighborhood of k0 with the parameter itself as frequency and value u at k0. It does not exclude the trivial family with frequency identically k0; the condition c≠0 is explicit.

There is a corresponding precise compatibility formula when the trace is allowed to vary. In addition assume that O has C∞ boundary and that u∈H²(O)∩H_0¹(O). Keep the same κ, but let v:[0,δ)→H¹(O), with v(0)=u, be right-differentiable at zero in the H¹ norm with derivative h∈H¹(O). Require the same weak equation against all ψ∈H_0¹(O), without assuming v(t) has zero trace for t>0. Then, denoting the trace by γ and the outward unit normal by ν,

\[
\int_{\partial O}\gamma h\,\overline{\partial_\nu u}\,ds
=2k_0c\int_O|u|^2\,dx. \tag{9}
\]

The integral is the L² boundary pairing: γh and ∂νu belong to H^{1/2}(∂O)⊂L²(∂O). In particular γh cannot be zero. The trace family is differentiable in H^{1/2}(∂O) with derivative γh, by continuity of the trace map. The H² assumption in this part is explicit; no such regularity is presumed for rough O in the first part.

For the ball family \(v(t)=w_{k_0+t}\), c=1, formula (9) has both sides equal to 4πR/k0, with γh=−1/k0 and ∂νu=−1/R. For \(v(t)=w_{k_0+it}\) the corresponding values are multiplied by i.

## T4. A single parameter zero does not give a neighborhood zero

For X=C(S²;C) with its supremum norm and the nonzero constant function h≡1, define

\[
F:\mathbb C\to X,\qquad F(z)(\widehat x)=(z-k_0)h(\widehat x).
\tag{10}
\]

Then F is an entire X-valued function, each observation-direction function is real analytic, F(k0)=0 for all observation directions, and F(z)≠0 for every z≠k0. In fact ∥F(z)∥X=|z−k0|. Hence parameter analyticity and full-direction equality at one parameter cannot alone imply equality on a parameter neighborhood, even when every nonreal parameter is nonzero for this particular difference function.

F is an explicit function-level logical countertest. It is not asserted to be the far-field difference of any physical obstacle pair. No realizability of F, extra measurements, or original-problem uniqueness/nonuniqueness claim is part of T4.
. Proof:
# Proof of the auxiliary statement

This proof uses the definitions and scope of STATEMENT.md. It is a direct analytic proof of T1--T4. It does not invoke a numerical check, the scattering uniqueness theorem of Liu--Sun--Zhang, or a claim that an auxiliary field is a physical scattering field.

## 1. Entire dependence and the Helmholtz equation

The one-variable series

\[
f(q)=\sum_{m=0}^{\infty}\frac{(-q)^m}{(2m+1)!}
\]

has infinite radius of convergence: the ratio of the absolute values of successive terms is |q|/((2m+3)(2m+2)), which tends to zero and is uniformly small when q ranges over a compact set. Thus f is entire. Composing it with the polynomial
\(q=z^2s(x)\), where \(s(x)=x_1^2+x_2^2+x_3^2\), proves joint entire dependence in (z,x) and locally uniform convergence of all differentiated series. For real x with r=|x| the ordinary sine power series gives f(z²r²)=sin(zr)/(zr), including removable values by continuity.

For m≥1 direct differentiation gives

\[
\begin{split}
\Delta s^m
&=\sum_{j=1}^3\bigl(2m s^{m-1}+4m(m-1)x_j^2s^{m-2}\bigr)\\
&=2m(2m+1)s^{m-1}.
\end{split}
\]

For m=1 the same formula follows without interpreting the canceled s^{-1} term. Termwise differentiation of the entire series therefore yields

\[
\begin{split}
\Delta w_z
&=\sum_{m=1}^{\infty}
 \frac{(-z^2)^m2m(2m+1)s^{m-1}}{(2m+1)!}\\
&=\sum_{m=1}^{\infty}\frac{(-z^2)^m s^{m-1}}{(2m-1)!}
=-z^2w_z.
\end{split}
\]

This calculation is valid also at x=0 and z=0 because it is an identity of entire functions. The constant term gives w_z(0)=1.

## 2. Real-frequency boundary, traces, mass, and flux

Fix k0>0 and R=π/k0. At real frequency k0, sin(k0R)=0 and cos(k0R)=−1. For r>0,

\[
\partial_r w_z(r)=\frac{zr\cos(zr)-\sin(zr)}{zr^2}.
\tag{11}
\]

Thus the smooth function u=w_k0 on the closed ball has zero boundary value, normal derivative −1/R, and is not zero because u(0)=1.

For completeness its zero boundary value implies the needed H_0¹ membership directly here. Choose smooth radial cutoffs χη that vanish in a boundary layer of width η, equal one outside a boundary layer of width 2η, and satisfy |∇χη|≤C/η. Since u is smooth and zero on the boundary, |u(x)|≤C dist(x,∂B) near ∂B. The support of 1−χη has volume O(η), and ∇u is bounded. Consequently

\[
\|(1-\chi_\eta)u\|_{L^2}=O(\eta^{3/2}),\qquad
\|\nabla((1-\chi_\eta)u)\|_{L^2}=O(\eta^{1/2}).
\]

The functions χηu belong to C_c∞(B), so they approximate u in H¹(B). This proves u∈H_0¹(B) from the closure definition. Integration by parts against compactly supported smooth tests gives (W); density and boundedness of the two forms extend it to all H_0¹ tests.

The mass at k0 is

\[
\begin{split}
\int_B|u|^2dx
&=\frac{4\pi}{k_0^2}\int_0^R\sin^2(k_0r)\,dr\\
&=\frac{4\pi}{k_0^2}
 \left(\frac R2-\frac{\sin(2k_0R)}{4k_0}\right)
=\frac{2\pi R}{k_0^2}.
\end{split}
\tag{12}
\]

Now let ε>0 and z=zε=k0+iε. Since zR=π+iεR,

\[
\sin(zR)=-i\sinh(\varepsilon R),\qquad
\cos(zR)=-\cosh(\varepsilon R).
\]

Substituting these two identities into w_z(R) and (11) gives the asserted formulas for tε and qε. Neither z nor sinh(εR) is zero, so tε≠0 when ε>0.

For any real a,b,

\[
\begin{split}
|\sin(a+ib)|^2
&=\sin^2a\cosh^2b+\cos^2a\sinh^2b\\
&=\tfrac12\bigl(\cosh(2b)-\cos(2a)\bigr).
\end{split}
\]

Hence the exact mass at z is

\[
\begin{split}
M_\varepsilon
&=\frac{4\pi}{|z|^2}\int_0^R|\sin(zr)|^2\,dr\\
&=\frac{4\pi}{|z|^2}
 \left(\frac{\sinh(2\varepsilon R)}{4\varepsilon}
       -\frac{\sin(2k_0R)}{4k_0}\right)
=\frac{\pi\sinh(2\varepsilon R)}{\varepsilon|z|^2}.
\end{split}
\tag{13}
\]

There is no singularity at r=0 in the integral, since w_z is smooth there.

Green's first identity for the smooth function w_z on the ball, followed by ∆w_z=−z²w_z, gives

\[
\begin{split}
\int_B|\nabla w_z|^2
&=\int_{\partial B}\overline{w_z}\,\partial_\nu w_z
  -\int_B\overline{w_z}\,\Delta w_z\\
&=J_\varepsilon+z^2M_\varepsilon.
\end{split}
\tag{14}
\]

The traces are constant and the sphere area is 4πR², proving the full Green identity (4). The gradient integral is real and Im(z²)=2k0ε, so (14) gives

\[
\operatorname{Im}J_\varepsilon=-2k_0\varepsilon M_\varepsilon.
\tag{15}
\]

The same sign and constant can also be checked algebraically without using (14). Write S=sinh(εR), C=cosh(εR). Multiplication of the exact traces gives

\[
J_\varepsilon
=4\pi R^2\frac{iS}{\bar zR}
                    \frac{-zRC+iS}{zR^2}
=-\frac{4\pi S^2}{|z|^2R}
  -\frac{4\pi izSC}{|z|^2}.
\tag{16}
\]

Its imaginary part is −4πk0SC/|z|²=−2πk0sinh(2εR)/|z|², which agrees exactly with (13) and (15).

Using sinh(a)=a+O(a³), cosh(a)=1+O(a²), z→k0 and |z|²=k0²+ε² gives each limit in (5). In particular,

\[
\lim_{\varepsilon\downarrow0}\frac{\operatorname{Im}J_\varepsilon}{\varepsilon}
=-2k_0\lim_{\varepsilon\downarrow0}M_\varepsilon
=-4\pi R/k_0.
\]

Joint entire dependence ensures that each fixed finite set of spatial derivatives depends continuously on (z,x), uniformly on a compact neighborhood of {k0}×closure(B). Therefore w_zε→u in every stated C^m norm. The constant boundary trace has tε/ε→−i/k0, so its C^m norm is O(ε) (all positive-order tangential derivatives vanish). This establishes all assertions of T1, including the nonzero limiting field despite a boundary residual of order ε. No physical radiation condition has been imposed on these entire functions.

## 3. The variational Dirichlet operator and its resolvent

Put H=L²(B) and V=H_0¹(B). The element f in definition (6) is unique because V is dense in H. This definition makes A densely defined, since C_c∞(B)⊂D(A) and is dense in H. It is symmetric and nonnegative: for v,w∈D(A),

\[
(Av,w)=a_B(v,w)=(v,Aw),\qquad (Av,v)=a_B(v,v)\geq0.
\tag{17}
\]

We include a direct justification of the selfadjoint operator property used below. The form

\[
b(v,w)=a_B(v,w)+(v,w)_B
\]

is the H¹ inner product on the Hilbert space V. For f∈H the Riesz representation theorem on V gives a unique v∈V such that b(v,ψ)=(f,ψ) for every ψ∈V. Equivalently a_B(v,ψ)=(f−v,ψ), so v∈D(A) and (A+I)v=f. Thus Ran(A+I)=H.

To prove A*=A, let f∈D(A*) and choose v∈D(A) with
(A+I)v=(A*+I)f, using this surjectivity. Symmetry gives A⊂A*, hence f−v lies in Ker(A*+I). The elementary adjoint identity

\[
\operatorname{Ker}(A^*+I)=\operatorname{Ran}(A+I)^\perp=\{0\}
\]

implies f=v∈D(A). Thus A is selfadjoint, in particular closed.

Let ζ∈C have Im ζ≠0. For v∈D(A), (17) implies

\[
|\operatorname{Im}\zeta|\,\|v\|_H^2
=\left|\operatorname{Im}((A-\zeta)v,v)_H\right|
\leq\|(A-\zeta)v\|_H\|v\|_H.
\tag{18}
\]

This proves injectivity and the inverse bound on the range. The range is closed: if (A−ζ)v_j converges in H, (18) makes v_j Cauchy in H; then Av_j=(A−ζ)v_j+ζv_j also converges, and closedness of A supplies a limit v∈D(A) with the required image. The range is dense as well, since its orthogonal complement is Ker(A*−bar ζ)=Ker(A−bar ζ), which is zero by (18) with bar ζ. Therefore A−ζ is onto and

\[
\|(A-\zeta)^{-1}\|\leq |\operatorname{Im}\zeta|^{-1}. \tag{19}
\]

By T1 and definition (6), u∈D(A), u≠0 and Au=k0²u. For ζ=zε², Im ζ=2k0ε>0. Applying the inverse to the eigenvector gives the exact equality

\[
(A-z_\varepsilon^2)^{-1}u
=(k_0^2-z_\varepsilon^2)^{-1}u. \tag{20}
\]

Since

\[
k_0^2-z_\varepsilon^2=\varepsilon^2-2ik_0\varepsilon,
\qquad
|k_0^2-z_\varepsilon^2|
=\varepsilon\sqrt{4k_0^2+\varepsilon^2},
\]

the norm of (20), divided by ∥u∥H, gives the lower bound in (7). Equation (19) gives its upper bound. Multiplying both bounds by ε and taking the limit proves (8) by squeezing. This proves T2 without any appeal to computed spectral data.

## 4. Differentiating the weak equation on an arbitrary bounded open set

For the first part of T3, suppose the asserted forbidden family existed. The norm expansion v(t)=u+th+o(t) in H¹(O) implies both the L² and gradient expansions. For any fixed ψ∈V=H_0¹(O), the forms a_O(·,ψ) and (·,ψ)_O are continuous on H¹(O). Also

\[
\kappa(t)^2=k_0^2+2k_0ct+o(t).
\]

Subtract the weak equation at t=0 from the equation at t>0, divide by t, and pass to the limit. The product on the right differentiates as

\[
\begin{split}
\frac{\kappa(t)^2(v(t),\psi)-k_0^2(u,\psi)}{t}
&=\kappa(t)^2\left(\frac{v(t)-u}{t},\psi\right)
 +\frac{\kappa(t)^2-k_0^2}{t}(u,\psi)\\
&\longrightarrow k_0^2(h,\psi)+2k_0c(u,\psi).
\end{split}
\]

Consequently

\[
a_O(h,\psi)-k_0^2(h,\psi)_O=2k_0c(u,\psi)_O
\quad(\psi\in V). \tag{21}
\]

Here h∈V by the hypothesis of differentiability as a V-valued family. Choose ψ=u in (21). Since u satisfies (W), testing its equation with ψ=h and taking the complex conjugate yields

\[
a_O(h,u)-k_0^2(h,u)_O=0. \tag{22}
\]

Realness of k0² is used in this conjugation. Equations (21)--(22) imply
0=2k0c∥u∥²L²(O), impossible because k0>0, c≠0 and u≠0. The proof required no trace theorem, integration on ∂O, smoothness or connectedness of O. This proves the first part of T3 and its particular paths. A holomorphic V-valued family on a neighborhood restricts to the real path z=k0+t with exactly the strong derivative required, so it is excluded as well.

## 5. The compatibility formula for a varying trace

Now use the additional smooth-boundary and H² hypotheses in the second part of T3. The same differentiation is valid for v taking values in H¹(O), because the test functions still lie in H_0¹(O). Hence (21) holds with h∈H¹(O); in particular,

\[
a_O(h,u)-k_0^2(h,u)_O=2k_0c\|u\|_{L^2(O)}^2. \tag{23}
\]

One must not apply (22) here: h need not be in H_0¹(O).

Because u∈H²(O), its distributional equation implies ∆u=−k0²u in L²(O), and the normal trace belongs to H^{1/2}(∂O). Green's first identity, with the derivative integrated off u and h∈H¹(O), reads

\[
\int_O\nabla h\cdot\nabla\overline u
 +\int_O h\,\Delta\overline u
=\int_{\partial O}\gamma h\,\overline{\partial_\nu u}\,ds.
\tag{24}
\]

This identity is the usual integration by parts for smooth functions extended to these Sobolev spaces by density and continuity of their traces. All volume terms and the stated L² boundary pairing are finite. Substituting ∆bar u=−k0²bar u in (24) and then using (23) gives (9), including its sign and the factor c.

The trace map γ:H¹(O)→H^{1/2}(∂O) is bounded on a smooth bounded domain. Applying it to v(t)=u+th+o_H¹(t) shows

\[
\gamma v(t)=t\gamma h+o_{H^{1/2}}(t),
\]

since γu=0. The right side of (9) is nonzero, so γh≠0. This is a necessary first-order boundary defect, not a datum supplied by the original inverse problem.

For the promised check on the exact ball family, differentiate sin(zR)/(zR) with respect to z at z=k0:

\[
\left.\partial_z w_z(R)\right|_{z=k_0}
=\left.\frac{zR\cos(zR)-\sin(zR)}{z^2R}\right|_{z=k_0}
=-1/k_0.
\]

Together with ∂νu=−1/R, this gives the left side of (9) for c=1 as
4πR²(−1/k0)(−1/R)=4πR/k0. Its right side is
2k0(2πR/k0²)=4πR/k0 by (12). The curve k0+it has derivative i times the preceding spatial function and c=i, so both sides are multiplied by i. This completes T3.

## 6. The purely function-level analytic countertest

Let h be the constant one function on S² and X=C(S²;C). The expression F(z)=(z−k0)h is a polynomial with values in the Banach space X, hence is entire; explicitly its complex Fréchet derivative is the linear map η↦ηh, independent of z, and all higher derivatives vanish. Every F(z) is constant in the observation variable, hence is real analytic on S². Also

\[
F(k_0)=0,\qquad\|F(z)\|_X=|z-k_0|\|h\|_X=|z-k_0|.
\]

It follows that zero at the one parameter k0 coexists with nonzero values at every other parameter, including every nonreal parameter. Thus neither analyticity of the parameter dependence nor analyticity in observation directions propagates that single parameter zero to a neighborhood. This proves exactly T4. It establishes no realization of F by scattering from obstacles.

## 7. Proof scope

T1--T4 give exact tests of proposed frequency-continuation and energy arguments. The ball field has no asserted incident/scattered decomposition satisfying the physical outgoing condition. A Dirichlet eigenmode in an auxiliary ball is not an admissible obstacle counterpair. The general-open-set statement starts from explicit H_0¹ membership and does not derive that membership for a geometric difference of two physical obstacles. The boundary compatibility formula has additional stated regularity. The Banach-valued function in T4 has no claimed scattering realization. No journal uniqueness theorem, original-problem terminal result, numerical asymptotic extrapolation, or fresh native verdict has been inferred.


# Complete accompanying file: SOURCES.md

```text
# Sources, standard facts, and byte provenance

This packet is a normalization of the exact auxiliary calculations in the already frozen private source review `.runtime/c015_complex_k_source/RESULT.md`. Its proofs are reproduced completely in PROOF.md. A reviewer need not obtain the referenced scattering paper or execute any numerical code to check T1--T4.

## Mathematical dependencies actually used

1. **Power series calculus.** A complex power series with infinite radius of convergence is entire, admits termwise differentiation on compact sets, and composition with a polynomial preserves entire dependence. The needed radius-of-convergence estimate and the complete Laplacian coefficient calculation appear in PROOF.md §1. The sine/sinh/cosh identities and all mass/flux integrals are computed in §2.
2. **Sobolev Hilbert space foundations.** H_0¹ is the closure of compactly supported smooth functions in H¹, hence a Hilbert space with the H¹ inner product and a dense subspace of L². The boundedness of a(f,g) on H¹×H¹ and of the L² pairing follows from Cauchy--Schwarz. The ball eigenfunction's H_0¹ membership is proved by explicit cutoffs in §2. No theorem equating a pointwise rough-boundary condition to H_0¹ membership is used.
3. **Riesz representation on a Hilbert space.** Every bounded conjugate-linear functional of the test variable ψ has a unique representation b(v,ψ) when b is the Hilbert inner product, linear in v. This is applied only to b=a+(·,·) on H_0¹(B) and ψ↦(f,ψ). PROOF.md §3 then derives surjectivity of A+I, selfadjointness, the nonreal resolvent bound, and the eigenvector lower bound. No spectral enumeration or scattering resolvent theorem is needed.
4. **Elementary adjoint facts.** For a densely defined operator T, Ran(T)⊥=Ker(T*); adjoints are closed. These identities, Cauchy--Schwarz, and completeness are the operator facts used in §3. No compactness theorem or Weyl law is needed.
5. **Trace and Green identity on a smooth bounded domain.** The trace map H¹(O)→H^{1/2}(∂O) is bounded. For u∈H²(O), the normal trace belongs to H^{1/2}(∂O), and integration by parts in the form
   \(\int_O\nabla h\cdot\nabla\bar u+\int_Oh\Delta\bar u
     =\int_{\partial O}\gamma h\,\overline{\partial_\nu u}\)
   holds for h∈H¹(O). This is the standard smooth-boundary Green identity extended by Sobolev density and continuous traces; its exact instantiated use and all subsequent substitutions are in §5. H² regularity of u is explicitly assumed there. No unstated elliptic regularity theorem on a cusp or arbitrary open set is invoked.
6. **Bounded linear maps preserve strong derivatives.** This is used for testing the weak equation and for the trace derivative; the difference-quotient calculation is written in §4. Banach-valued polynomial analyticity in T4 follows directly by the exact difference quotient in §6.

These are standard foundational facts, stated here at the level actually used. This preparation made no external service calls to retrieve further material and no fresh model/native/Lean calls. In particular it does not claim independent formalization of these foundations.

## Frozen predecessor binding

The predecessor is unchanged. Its MANIFEST has 22 file rows, and its CHECKSUMS has 23 rows including that MANIFEST; all 23 checksums were independently rechecked when preparing this normalization (actual tool `aca570`, exit 0). This was a byte check, not a mathematical rerun.

| Predecessor file | Bytes | SHA256 |
|---|---:|---|
| RESULT.md | 11240 | `c56c489eabc808172e3f1b3ff1e5bb81fc2bd5bcc7ced39ac1977d68f9e0640a` |
| SOURCE_AUDIT.md | 3365 | `8b5a1bc016b7c064d4236c472709d05bf6837186606fc59007f4c783b553767d` |
| RESUME.md | 1513 | `4f839d2bf86ec37ec2063ac2a1773d5e5b03150ffd28c5cbb69336685a8da363` |
| MANIFEST.json | 3851 | `9218b43fca7ea5697696c8d7c97f6b3265420cc76615e7b57f83da5bd4763faf` |
| CHECKSUMS.sha256 | 2015 | `c32362ce839d2db1b29c63f12ddd39008b9e30367e993d5b0091af54f988e4ea` |
| BALL_LIMIT_CHECK.json | 12972 | `49ea43e5b5d66f475bcb6a67cf9663d05abb1e6e5d1c0e15277fd018925cf795` |

`SOURCE_BINDING.json` additionally binds every predecessor checksum row and the predecessor checksum file itself. None of the original PDF, original downloaded HTML, old prose, or numerical files has been rewritten or copied into this candidate as if newly produced.

The predecessor's 15-point floating arithmetic check was actually executed earlier, but it is not a dependency of this proof and was not rerun for this packet. Equations and limits here are proved analytically for all indicated parameters.

## Literature boundary retained

The earlier source review lawfully obtained and read the complete author preprint [arXiv:2507.04242v1](https://arxiv.org/abs/2507.04242v1), dated 2025-07-06. Its unchanged 693461-byte PDF has SHA256 `0e3dafee59c546c0b7d70dee7edd5b5573034abb6dd44704908275d1c7515403`. The [AIMS DOI record](https://www.aimsciences.org/article/doi/10.3934/ipi.2026004) identifies the later journal article as Inverse Problems and Imaging 24 (2026), 34--52, with an October 2025 revision. The journal final full text was not obtained: the HTML entry returned an access restriction and the public citation PDF endpoint returned zero bytes. This normalization neither rereads nor represents the final journal version as read.

The source-review discussion of the preprint's pure-imaginary-frequency proof step, its plane-wave wording, and its point-source geometry is outside the current theorem. This packet does not prove or reject the paper's whole Theorem 2.6, nor independently audit Labreuche's older paper. T1--T4 stand on their displayed calculations and the standard facts above.

## Scope and execution provenance

All new writes are confined to `.runtime/c015_complex_k_normalized/`. No changes to the frozen source package, public relay files, Git, original Goal, B, PR/Issue, environment, or model configuration are made. The root will decide whether and how to submit a complete fresh verification request; there is no verifier handle or verdict produced by this preparer. Visible model configuration remains inherited Astra/ultra; effective backend identity is UNVERIFIED.

```


# Complete accompanying file: RESUME.md

```text
# Normalized C015 auxiliary packet

Read STATEMENT.md and PROOF.md in full. T1 is the exact entire ball family with first-order boundary flux. T2 proves explicit two-sided Dirichlet resolvent bounds. T3 specifies strong H¹ right differentiation, a nonzero first-order frequency speed, the general-open-set H_0¹ obstruction, and a separate smooth-domain variable-trace identity. T4 is a Banach-valued analytic function countertest only.

The package is ready for root review and a separately submitted fresh verifier. No service, model task, subagent, Lean build, or floating arithmetic rerun was started here. It has no native verdict. The original physical inverse obstacle problem remains UNRESOLVED; none of these auxiliary results is a physical obstacle counterpair or a terminal uniqueness theorem.

SOURCES.md states every standard fact used and the precise relationship to the frozen `.runtime/c015_complex_k_source/` package. SOURCE_BINDING.json anchors the predecessor bytes. The final MANIFEST.json and CHECKSUMS.sha256 bind this new candidate. Do not edit the predecessor package. The final journal paper has not been read, and its Theorem 2.6 is not part of the submitted mathematical statement.

All new writes are in this directory only. Visible model: Astra/ultra inherited from the parent. Effective backend: UNVERIFIED. Root handles native submission, acceptance, publication and Goal decisions.

```


# Fresh complete verification boundary

Independently verify every complete assertion T1-T4 and its full proof, not merely a sampled formula. This is a specified auxiliary mathematical problem, not original physical inverse-obstacle uniqueness. Check joint entire dependence including z=0/x=0 and the dimension-three Laplacian series; exact zero boundary and H1_0 cutoff; t,q,M,complex Green identity, flux sign, all epsilon limits and C^m convergence; selfadjoint variational Dirichlet Laplacian proof, domain density/Riesz/surjectivity of A+I, resolvent onto argument and both exact norm bounds for every epsilon>0. Inspect the precise strong H1 one-sided derivative and nonzero complex speed c in T3; the proof on arbitrary bounded rough O uses H1_0 itself and no unstated trace. Verify conjugation of k0^2, all weak pairings, and the separate smooth-domain H2 normal trace hypothesis and boundary identity with c. Check the exact real/imaginary ball-path constants. T4 is an explicit Banach-valued analytic countertest only; do not infer any physical realization. The earlier public-source review and journal version distinctions are provenance, not a proof or disproof of that paper's Theorem 2.6. No cited scattering theorem, numerical residual, interval certificate, actual two-obstacle pair, extra frequency measurement, Lean result or original-goal completion is a premise or conclusion. Read all appended SOURCES/RESUME for scope consistency and report any actual gap despite this limited endpoint.


Use AGENTS.md to verify the above proof for the statement.