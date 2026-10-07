Run_id: 20260908T172322Z_37820e5f09b0. Statement: Let $k>0$. For the radiation-range theorem, an obstacle $D\subset\mathbb R^3$ is assumed nonempty and open. It is bounded, has $C^\infty$ boundary $\Gamma$, and has connected exterior $G_D=\mathbb R^3\setminus\overline D$. Its exterior normal points from the material into $G_D$. For the coefficient-one plane wave

\[
p_d(x)=e^{ikx\cdot d},\qquad d\in S^2,
\]

write $U_D=p_d+u_D^s$, where $u_D^s$ is outgoing and $U_D|_\Gamma=0$, and write $g_D=\partial_\nu U_D$. All assertions are at this same, fixed $k$.

Let $P_D^+$ be the outgoing exterior Dirichlet Poisson operator, $T_D^+=\partial_\nu P_D^+$ its Dirichlet-to-Neumann map, and $T_D^-$ the incoming analogue. We use

\[
J_D=\frac{T_D^+-T_D^-}{2i}.
\tag{1.1}
\]

For real Dirichlet data, this is the ordinary imaginary part of the outgoing normal derivative. Reciprocity and Green's identity give $T_D^-=(T_D^+)^*$ on the usual Sobolev duality, so (1.1) is also the operator imaginary part. The proof below constructs its unique smoothing extension to all distributions on $\Gamma$.

The complete conclusions are:

1. Actual strictly nested concentric sound-soft balls can have identical full far field for a nonzero **$L^2$ Herglotz input**, while a scattering eigenphase moves strictly through a complete turn. Thus a strict phase derivative alone does not exclude an endpoint kernel.
2. For every nonempty admissible $D$, every $d\in S^2$, and every $|\zeta|=1$,
   \[
   \operatorname{Im}(\zeta g_D)\notin J_D\bigl(\mathcal E'(\Gamma;\mathbb C)\bigr).
   \tag{1.2}
   \]
   This includes, in particular, the $H^{1/2}$ version. The distributional conclusion includes the boundary-regularity justification, not an assumption that a rough Poisson field has classical traces.
3. For each prescribed $k>0$, there are actual bounded smooth obstacles $\overline D\subset H=B_R$ and a nonzero real solution
   \[
   (\Delta+k^2)W=0\text{ in }H\setminus\overline D,
   \qquad W=0\text{ on all of }\partial(H\setminus\overline D),
   \tag{1.3}
   \]
   whose outer normal derivative satisfies
   \[
   \partial_r W|_{\partial B_R}\notin
   J_{B_R}\bigl(\mathcal E'(\partial B_R;\mathbb C)\bigr).
   \tag{1.4}
   \]
   Consequently the full, genuine Dirichlet shell equations do **not** imply the radiation-range membership needed to combine them with (1.2).

4. There are such genuine smooth shells with a two-dimensional real Dirichlet eigensubspace whose entire nonzero outer-flux span is disjoint from $J_{B_R}(\mathcal E')$. This remains true after taking the complex span. The full proof, including smoothness at the polar axis, is in Section 9.

We also prove a calibration result: one plane wave distinguishes concentric balls of different radii, despite conclusion 1. This identifies an actual additional physical constraint which the phase-wrap argument discards.

Also prove the exact physical nested trace factorization on all finite-order angular distributions in Section 7, and the complete strengthening in Section 9: for every prescribed k>0 there is one real analytic smooth nested shell H\closure(D), H=B_(2pi/k), with two linearly independent real Dirichlet eigenfunctions W_c,W_s at k^2 whose complex two-dimensional outer normal-trace span intersects J_H(Eprime) only in zero. The claim concerns this specified two-dimensional eigensubspace, not the entire eigenspace dimension and not a prescribed-plane-wave physical same-data pair. All other quantitative choices and regularity statements are exactly those in the complete proof.

. Proof:
# Physical phase wrapping, a distributional radiation-range obstruction, and a genuine shell countertest

Author-side V3 candidate, 2026-09-09. V1 and V2 remain byte-for-byte preserved. V3 corrects only the external-theorem inclusion hypotheses and definition locator in Section 8, after inspecting the primary PDF pages visually. The constructions and their proofs in Sections 1-7 and 9 are unchanged from V2. This file contains proofs, not a verifier decision. The unrestricted single-plane-wave obstacle uniqueness problem remains unresolved. No pair constructed here has equal data for the prescribed plane wave. The two countertests below concern two proposed intermediate implications, and their input classes are stated explicitly.

## 1. Setting and precise results

Let $k>0$. For the radiation-range theorem, an obstacle $D\subset\mathbb R^3$ is assumed nonempty and open. It is bounded, has $C^\infty$ boundary $\Gamma$, and has connected exterior $G_D=\mathbb R^3\setminus\overline D$. Its exterior normal points from the material into $G_D$. For the coefficient-one plane wave

\[
p_d(x)=e^{ikx\cdot d},\qquad d\in S^2,
\]

write $U_D=p_d+u_D^s$, where $u_D^s$ is outgoing and $U_D|_\Gamma=0$, and write $g_D=\partial_\nu U_D$. All assertions are at this same, fixed $k$.

Let $P_D^+$ be the outgoing exterior Dirichlet Poisson operator, $T_D^+=\partial_\nu P_D^+$ its Dirichlet-to-Neumann map, and $T_D^-$ the incoming analogue. We use

\[
J_D=\frac{T_D^+-T_D^-}{2i}.
\tag{1.1}
\]

For real Dirichlet data, this is the ordinary imaginary part of the outgoing normal derivative. Reciprocity and Green's identity give $T_D^-=(T_D^+)^*$ on the usual Sobolev duality, so (1.1) is also the operator imaginary part. The proof below constructs its unique smoothing extension to all distributions on $\Gamma$.

The complete conclusions are:

1. Actual strictly nested concentric sound-soft balls can have identical full far field for a nonzero **$L^2$ Herglotz input**, while a scattering eigenphase moves strictly through a complete turn. Thus a strict phase derivative alone does not exclude an endpoint kernel.
2. For every nonempty admissible $D$, every $d\in S^2$, and every $|\zeta|=1$,
   \[
   \operatorname{Im}(\zeta g_D)\notin J_D\bigl(\mathcal E'(\Gamma;\mathbb C)\bigr).
   \tag{1.2}
   \]
   This includes, in particular, the $H^{1/2}$ version. The distributional conclusion includes the boundary-regularity justification, not an assumption that a rough Poisson field has classical traces.
3. For each prescribed $k>0$, there are actual bounded smooth obstacles $\overline D\subset H=B_R$ and a nonzero real solution
   \[
   (\Delta+k^2)W=0\text{ in }H\setminus\overline D,
   \qquad W=0\text{ on all of }\partial(H\setminus\overline D),
   \tag{1.3}
   \]
   whose outer normal derivative satisfies
   \[
   \partial_r W|_{\partial B_R}\notin
   J_{B_R}\bigl(\mathcal E'(\partial B_R;\mathbb C)\bigr).
   \tag{1.4}
   \]
   Consequently the full, genuine Dirichlet shell equations do **not** imply the radiation-range membership needed to combine them with (1.2).

4. There are such genuine smooth shells with a two-dimensional real Dirichlet eigensubspace whose entire nonzero outer-flux span is disjoint from $J_{B_R}(\mathcal E')$. This remains true after taking the complex span. The full proof, including smoothness at the polar axis, is in Section 9.

We also prove a calibration result: one plane wave distinguishes concentric balls of different radii, despite conclusion 1. This identifies an actual additional physical constraint which the phase-wrap argument discards.

## 2. A physical phase-wrap countertest

Fix $0<R_1<R_2=R_1+\pi/k$. Use the incident Herglotz wave

\[
v(x)=\frac1{4\pi}\int_{S^2}e^{ikx\cdot\omega}\,d\omega=j_0(kr),
\quad r=|x|.
\]

Its angular density is the nonzero $L^2(S^2)$ function $1/(4\pi)$. It is not a single plane wave. The exact total field outside a sound-soft ball $B_R$ is

\[
U_R(r)=j_0(kr)-\frac{j_0(kR)}{h_0^{(1)}(kR)}h_0^{(1)}(kr)
=e^{-ikR}\frac{\sin(k(r-R))}{kr}.
\tag{2.1}
\]

Here $j_0(z)=\sin z/z$ and $h_0^{(1)}(z)=-ie^{iz}/z$. Equation (2.1) vanishes at $r=R$; its second term is outgoing. Exterior uniqueness therefore identifies it as the physical total field.

Both factors on the right of (2.1) change sign when $R$ increases by $\pi/k$. Hence

\[
U_{R_2}(r)=U_{R_1}(r)\qquad(r>R_2),
\tag{2.2}
\]

and the two actual scattering operators have a common nonzero $L^2$ input with equal full far field. No approximation or limiting obstacle is involved.

In the standard partial-wave convention in which free scattering is the identity, the radial scattering eigenvalue is

\[
S_0(R)=1-2\frac{j_0(kR)}{h_0^{(1)}(kR)}=e^{-2ikR}.
\tag{2.3}
\]

Its continuous phase lift (-2kR) has the strictly negative derivative (-2k), but $S_0(R_2)=S_0(R_1)$. Reversing a scattering-matrix convention reverses the phase orientation and leaves the complete-turn obstruction unchanged. The intervening shell carries the nonzero Dirichlet solution (2.1), so interior eigenvalues or full turns cannot be silently excluded.

This refutes the implication “strict one-signed phase flow implies that an endpoint difference has no kernel.” It does not refute any claim restricted to the prescribed plane-wave input.

## 3. Why the same example cannot preserve one plane-wave column

For a ball centered at the origin, separation of variables for $p_d$ gives

\[
u_{B_R}^s(r,\theta;d)=
-\sum_{l=0}^\infty i^l(2l+1)
\frac{j_l(kR)}{h_l^{(1)}(kR)}h_l^{(1)}(kr)
P_l(\theta\cdot d),\qquad r>R.
\tag{3.1}
\]

Since $h_l^{(1)}(kr)\sim(-i)^{l+1}e^{ikr}/(kr)$, its far field is

\[
u_{B_R}^{\infty}(\theta;d)=\frac{i}{k}
\sum_{l=0}^\infty(2l+1)\frac{j_l(kR)}{h_l^{(1)}(kR)}P_l(\theta\cdot d).
\tag{3.2}
\]

Orthogonality of the Legendre polynomials shows that equality of these functions for two radii forces equality of $j_l(kR)/h_l^{(1)}(kR)$ for every $l$. For each fixed $z>0$,

\[
j_l(z)=\frac{z^l}{(2l+1)!!}(1+o(1)),\quad
y_l(z)=-\frac{(2l-1)!!}{z^{l+1}}(1+o(1)),
\]

and therefore

\[
\frac{j_l(z)}{h_l^{(1)}(z)}
=\frac{i z^{2l+1}}{(2l+1)!!(2l-1)!!}(1+o(1)).
\tag{3.3}
\]

These formulas follow either from the defining series or the fixed-argument large-order formulas in [NIST DLMF 10.19](https://dlmf.nist.gov/10.19), together with the spherical definitions in [10.47](https://dlmf.nist.gov/10.47). If $R_2>R_1$, (3.3) implies

\[
\left|\frac{j_l(kR_2)/h_l^{(1)}(kR_2)}{j_l(kR_1)/h_l^{(1)}(kR_1)}\right|
=\left(\frac{R_2}{R_1}\right)^{2l+1}(1+o(1))\longrightarrow\infty.
\tag{3.4}
\]

For sufficiently large $l$ both denominators in (3.4) are nonzero. Thus equal far field for the one plane wave forces equal radii. A common center different from the origin adds the same translation factor $e^{ikc\cdot(d-\theta)}$, which cancels in the comparison.

The physical ingredient here is the simultaneous determination of every angular-momentum coefficient by one plane wave in a radial geometry. General obstacles do not share this diagonalization; this proof makes no claim for them.

## 4. Distributional construction of the imaginary Poisson field

We record the standard analytic tools used here: the smooth bounded-domain Dirichlet Green operator at a non-eigenvalue, extended to boundary distributions by transposition; smooth elliptic boundary regularity; the outgoing exterior Dirichlet problem with a compactly supported smooth source; and unique continuation for Helmholtz solutions. The following construction supplies the rough-boundary step explicitly.

### 4.1 A real local Poisson operator

Choose a sufficiently thin exterior tubular collar $C$ of $\Gamma$, with inner boundary $\Gamma$ and outer boundary $\Sigma$. Compactness and smoothness give such a collar even when $\Gamma$ has several components. A one-dimensional Poincare inequality on its normal fibers, and uniform bounds on the normal-coordinate Jacobian, give

\[
\|w\|_{L^2(C)}^2\le C_0 a^2\|\nabla w\|_{L^2(C)}^2
\qquad(w\in H_0^1(C)),
\]

where $a$ is its width. Choose $a$ so small that $C_0a^2k^2<1$. In particular $k^2$ is not a Dirichlet eigenvalue in this collar.

Let $Q\mu$ be the collar solution with traces $\mu$ on $\Gamma$ and zero on $\Sigma$. For smooth $\mu$ this is the usual Dirichlet solution. For a distribution $\mu$, define it by pairing $\mu$ with the Dirichlet Poisson kernel of $C$, or equivalently by transposition with the Dirichlet Green operator. The kernel is real because the differential operator and the nonresonant boundary problem are real. Thus $Q\mu$ is real if $\mu$ is real.

For every compact set in the collar at positive distance from $\Gamma$, this kernel is smooth in both its spatial and boundary variables. Consequently the restriction of $Q\mu$ to such a set is $C^\infty$, depends continuously on $\mu$ in every fixed negative Sobolev space, and has bounds in every $C^m$ norm. This is an off-diagonal statement about the ordinary bounded-domain Green kernel; it does not posit any smoothness of $Q\mu$ at its rough inner trace.

### 4.2 Cutoff and a smooth-source correction

Choose a real smooth cutoff $\chi$ supported before $\Sigma$, equal to one near $\Gamma$, with all derivatives supported a positive distance from both boundary components. Regard $\chi Q\mu$, extended by zero beyond its collar support, as a distribution in $G_D$, and set

\[
f_\mu=(\Delta+k^2)(\chi Q\mu)
=[\Delta,\chi]Q\mu\in C_c^\infty(G_D).
\tag{4.1}
\]

There is no contribution at the support edge, since the cutoff vanishes on a neighborhood of it. The commutator is supported away from the rough inner boundary. In particular, for every (s,m), the map $\mu\mapsto f_\mu$ is continuous from $H^{-s}(\Gamma)$ to $C^m$ on one fixed compact interior support.

Let $w_\mu$ be the unique outgoing solution

\[
(\Delta+k^2)w_\mu=-f_\mu\text{ in }G_D,
\qquad w_\mu|_\Gamma=0.
\tag{4.2}
\]

It is smooth up to $\Gamma$; its source is smooth and separated from the boundary. Exterior solvability here holds at every real $k>0$; it requires no interior nonresonance for $D$. Local regularity and the fixed-frequency solution operator give continuity of $\mu\mapsto w_\mu$ into all smooth norms on compact subsets of $\overline{G_D}$.

Define the distributional outgoing Dirichlet solution by

\[
P_D^+\mu=\chi Q\mu+w_\mu.
\tag{4.3}
\]

It solves the homogeneous equation in $G_D$, has generalized trace $\mu$, and is outgoing. For smooth $\mu$ it is the usual Poisson solution by exterior uniqueness. For real $\mu$, its potentially singular first summand is real. Hence

\[
\operatorname{Im}P_D^+\mu=\operatorname{Im}w_\mu
\in C^\infty(\overline{G_D}),\qquad
\operatorname{Im}P_D^+\mu|_\Gamma=0.
\tag{4.4}
\]

Here smoothness on the noncompact closure means smoothness on every compact portion. Its classical normal derivative is

\[
J_D\mu:=\partial_\nu\operatorname{Im}w_\mu
\in C^\infty(\Gamma)\qquad(\mu\text{ real}),
\tag{4.5}
\]

extended complex-linearly. On smooth real data this agrees with (1.1). The estimates just established show

\[
J_D:H^{-s}(\Gamma)\longrightarrow H^m(\Gamma)
\quad\text{continuously for every }s,m.
\tag{4.6}
\]

This construction is independent of the auxiliary collar and cutoff: smooth data give the same operator, and smooth approximations converge to every distribution in some fixed negative Sobolev norm. Equation (4.6) forces the extensions from any two constructions to agree. Equally, (4.4), away from the boundary, is the continuous extension of the imaginary part of the classical outgoing Poisson operator. Thus its meaning does not depend on a choice of rough classical trace.

Outside a large ball, (4.3) is just $w_\mu$; its outgoing far-field expansion gives

\[
P_D^+\mu(x)=O(|x|^{-1})
\tag{4.7}
\]

uniformly in direction. This remains true for every boundary distribution of finite order.

## 5. The radiation-range exclusion for the physical plane-wave normal derivative

### 5.1 The $H^{1/2}$ theorem

Suppose $J_D\mu=\operatorname{Im}(\zeta g_D)$ for some $\mu\in H^{1/2}(\Gamma;\mathbb C)$. The right side is real. Since $J_D$ has a real kernel, taking real parts permits us to assume $\mu$ real. Put $V=P_D^+\mu$, and

\[
Z=\operatorname{Im}(\zeta U_D)-\operatorname{Im}V.
\]

This is an $H^1_{\rm loc}$ real Helmholtz solution, including up to the boundary. Its Dirichlet trace is zero, and its normal derivative is

\[
\partial_\nu Z=\operatorname{Im}(\zeta g_D)-J_D\mu=0
\]

in the Sobolev trace sense. Extending $Z$ by zero across any boundary patch gives a weak homogeneous Helmholtz solution because both traces vanish. Interior unique continuation shows $Z=0$ near the patch, then throughout the connected exterior.

Consequently

\[
\operatorname{Im}(\zeta p_d(x))
=\operatorname{Im}V(x)-\operatorname{Im}(\zeta u_D^s(x))
=O(|x|^{-1}).
\tag{5.1}
\]

Writing $\zeta=e^{i\alpha}$ and taking $x=t_nd$ with $kt_n+\alpha=\pi/2+2\pi n$ contradicts (5.1). These points lie in the exterior for all large $n$. This proves (1.2) for $H^{1/2}$ data.

### 5.2 The full distribution theorem

Now allow any $\mu\in\mathcal E'(\Gamma;\mathbb C)$, again replacing it by its real part. Construct $V$ by (4.3). Equations (4.4)-(4.5) show that $\operatorname{Im}V$ is smooth up to the boundary, with classical Dirichlet trace zero and classical normal trace $J_D\mu$. Thus the same $Z$ is a smooth Helmholtz solution with zero Cauchy data. The identical unique-continuation and far-field argument proves (1.2).

The role of the collar construction is essential: no step asserts that $V$ itself has a smooth Dirichlet trace when $\mu$ is a distribution. Only its imaginary part has that regularity, because the entire boundary-singular part in (4.3) is real.

The obstacle is nonempty, so the boundary patch used in both proofs exists. The empty obstacle is deliberately excluded from (1.2): its empty-boundary normal trace is zero and lies in the zero range. This does not impose a new assumption on the original uniqueness goal. If the empty obstacle had the same plane-wave far field as a nonempty sound-soft obstacle, Rellich's lemma would make the latter's scattered field zero, and its boundary condition would force $e^{ikx\cdot d}=0$ on a nonempty boundary, which is impossible.

## 6. A genuine smooth shell whose eigenfunction flux is outside the range

This construction uses the same prescribed $k>0$. Set

\[
a=k^{-1},\quad R=(1+\pi)k^{-1},\quad b=(16k)^{-1},\quad \rho=16,
\quad H=B_R.
\tag{6.1}
\]

Write $Z_0=kR=1+\pi$. For $l\ge0$, define the real radial solution

\[
\phi_l(r)=kR^2\bigl[j_l(kR)y_l(kr)-y_l(kR)j_l(kr)\bigr].
\tag{6.2}
\]

The spherical Bessel Wronskian $j_l(z)y_l'(z)-j_l'(z)y_l(z)=z^{-2}$ gives

\[
\phi_l(R)=0,\qquad\phi_l'(R)=1.
\tag{6.3}
\]

The identity is also recorded in [NIST DLMF 10.50](https://dlmf.nist.gov/10.50). The product $\phi_l(r)P_l(\omega\cdot e_3)$ solves Helmholtz for $r>0$. Moreover,

\[
\phi_0(r)=\frac{R\sin(k(r-R))}{kr},\quad
\phi_0(a)=0,\quad\phi_0'(a)=-\frac Ra=-Z_0.
\tag{6.4}
\]

### 6.1 Full convergence, including differentiated series

Define

\[
V(r,\omega)=\sum_{l=1}^\infty16^{-l}\phi_l(r)P_l(\omega\cdot e_3).
\tag{6.5}
\]

We prove convergence on the entire fixed annular neighborhood

\[
I=[a/2,R+a/2].
\]

For $z$ in any compact interval $[m,M]\subset(0,\infty)$, the defining series for $j_l$ gives, for each derivative order $s$,

\[
|\partial_z^s j_l(z)|\le C_s(l+1)^s\frac{z^l}{(2l+1)!!}.
\tag{6.6}
\]

One can see the uniform bound directly: after removing the leading factor, the $n$-th series term is bounded by $[M^2/(2(2l+3))]^n/n!$. Differentiation introduces at most a factor $m^{-s}(l+2n)^s$, whose exponentially weighted sum has the stated polynomial bound.

The exact finite formula, also given by [NIST DLMF 10.49.1 and 10.49.6](https://dlmf.nist.gov/10.49),

\[
h_l^{(1)}(z)=\frac{(-i)^{l+1}e^{iz}}z
\sum_{n=0}^l\frac{(l+n)!}{n!(l-n)!}\left(\frac{i}{2z}\right)^n
\tag{6.7}
\]

similarly gives

\[
|\partial_z^s y_l(z)|\le C_s(l+1)^s\frac{(2l-1)!!}{z^{l+1}}.
\tag{6.8}
\]

For completeness, compare the term $n=l-t$ in the absolute-value sum in (6.7) with the term $n=l$. Its ratio is

\[
\frac{(l)_t}{(2l)_t}\frac{(2z)^t}{t!}\le\frac{z^t}{t!},
\]

since each factor $(l-j)/(2l-j)\le1/2$. Their sum is at most $e^M$. Differentiating (6.7) gives only fixed powers of (l+1) and $m^{-1}$. Since $y_l=\operatorname{Im}h_l^{(1)}$ on the positive real axis, (6.8) follows. The harmless $l=0$ case can be covered by increasing the constants.

The quotient $(2l-1)!!/(2l+1)!!=1/(2l+1)$, inserted in (6.2), now bounds every fixed radial derivative by a polynomial in (l+1) times

\[
(R/r)^l+(r/R)^l.
\]

On $I$,

\[
\max\{R/r,r/R\}\le
\max\{2(1+\pi),1+[2(1+\pi)]^{-1}\}<9<16.
\tag{6.9}
\]

Every fixed smooth angular derivative of $P_l(\omega\cdot e_3)$ has a polynomial bound in (l+1). For example this follows from $-\Delta_{S^2}P_l=l(l+1)P_l$, the bound $\|P_l\|_{L^2}\le\sqrt{4\pi}$, elliptic estimates, and Sobolev embedding on the fixed sphere. Combining these bounds proves, for every integer $m\ge0$,

\[
\|\phi_l(r)P_l(\omega\cdot e_3)\|_{C^m(I\times S^2)}
\le C_m(l+1)^{N_m}9^l.
\tag{6.10}
\]

Thus (6.5) converges with all derivatives, by comparison with $\sum(l+1)^{N_m}(9/16)^l$. It solves Helmholtz term by term on the open annulus $a/2<r<R+a/2$. Since Helmholtz has constant analytic coefficients, interior analytic elliptic regularity makes $V$ real analytic there. In particular the construction supplies an analytic neighborhood of both future shell boundaries, rather than merely a formal spherical series.

Equations (6.3) and the established differentiated convergence give the exact outer traces

\[
V(R,\omega)=0,\qquad
\partial_rV(R,\omega)=\sum_{l=1}^\infty16^{-l}P_l(\omega\cdot e_3).
\tag{6.11}
\]

### 6.2 A definite nonzero perturbation and the entire inner boundary

Let $K=[a-b,a+b]\times S^2$, and define the finite constants

\[
M_0=\sup_K|V|,\qquad M_1=\sup_K|\partial_rV|.
\]

Choose the specific positive real number

\[
\eta=\frac12\min\left\{1,
\frac{Z_0b}{4(1+M_0)},
\frac{Z_0}{4(1+M_1)}\right\}>0,
\qquad W=\phi_0+\eta V.
\tag{6.12}
\]

This is an actual choice in terms of the explicitly convergent series (6.5), not a sequence with an unspecified limit. The estimates above also provide convergent majorants for its defining bounds.

On ([a-b,a+b]), put $x=kr$ and $u=x-1$. Then $|u|\le1/16$, and differentiation of (6.4) gives

\[
\phi_0'(r)=Z_0\frac{-x\cos u+\sin u}{x^2}\le-\frac{Z_0}{2}.
\tag{6.13}
\]

Indeed $x\ge15/16$, $x\le17/16$, $\cos u\ge1-1/512$, and $|\sin u|\le1/16$; substitution gives a bound strictly stronger than (6.13). Thus

\[
\phi_0(a-b)\ge Z_0b/2,\qquad
\phi_0(a+b)\le-Z_0b/2.
\]

The choice (6.12) gives

\[
W(a-b,\omega)>0,\quad W(a+b,\omega)<0,\quad
\partial_rW(r,\omega)\le-Z_0/4<0\text{ on }K.
\tag{6.14}
\]

For every $\omega$, the intermediate value theorem and strict monotonicity therefore give exactly one zero $a_\eta(\omega)\in(a-b,a+b)$. The analytic implicit function theorem makes $a_\eta$ an analytic function on $S^2$; local definitions agree by uniqueness of the zero. Define

\[
D=\{r\omega:0\le r<a_\eta(\omega),\ \omega\in S^2\}.
\tag{6.15}
\]

Its radius is bounded below by $a-b>0$, so it is a bounded smooth star-shaped obstacle with connected exterior. Its closure is strictly inside $H$, since $a+b<R$. The entire boundary of the connected smooth shell $\Omega=H\setminus\overline D$ consists of $\partial D$ and $\partial H$. By construction $W$ vanishes on both complete components, and it solves Helmholtz on a neighborhood of $\overline\Omega$.

Its outer normal derivative is

\[
q(\omega):=\partial_rW(R,\omega)
=1+\eta\sum_{l=1}^\infty16^{-l}P_l(\omega\cdot e_3).
\tag{6.16}
\]

Since $|P_l(t)|\le1$ for $-1\le t\le1$, and $\eta\le1/2$, we have $q\ge1-\eta/15>0$. Hence $W\not\equiv0$, and $W\in H_0^1(\Omega)$ is a genuine Dirichlet eigenfunction at eigenvalue $k^2$. No assertion about a single-plane-wave scattering field was used to produce it.

### 6.3 Its flux cannot be $J_{B_R}$ of any distribution

Pull back boundary data on $\partial B_R$ to the unit sphere. On each spherical harmonic of degree $l$, the outgoing Poisson solution has radial factor

\[
\frac{h_l^{(1)}(kr)}{h_l^{(1)}(kR)},
\]

and hence $T_{B_R}^+$ has multiplier $kh_l^{(1)\prime}(kR)/h_l^{(1)}(kR)$. The Wronskian gives the strictly positive multiplier

\[
\gamma_l:=J_{B_R}|_{\mathcal H_l}
=\frac1{kR^2|h_l^{(1)}(kR)|^2}.
\tag{6.17}
\]

Choose normalized zonal harmonics $Y_{l0}=\sqrt{(2l+1)/(4\pi)}P_l(\omega\cdot e_3)$. Equation (6.16) has coefficients, for every $l\ge1$,

\[
q_{l0}=\eta16^{-l}\sqrt{\frac{4\pi}{2l+1}}.
\tag{6.18}
\]

If $J_{B_R}\mu=q$ for any distribution $\mu$, its harmonic coefficients would necessarily be

\[
\mu_{l0}=\eta16^{-l}\sqrt{\frac{4\pi}{2l+1}}
\,kR^2|h_l^{(1)}(kR)|^2.
\tag{6.19}
\]

The necessity follows by applying both sides to each smooth harmonic; the smoothing extension in Section 4 agrees on this diagonal basis with (6.17). The fixed-argument asymptotics used in (3.3) give

\[
|h_l^{(1)}(kR)|^2=
\frac{[(2l-1)!!]^2}{(kR)^{2l+2}}(1+o(1)).
\tag{6.20}
\]

Since $(2l-1)!!=(2l)!/(2^ll!)$, Stirling's formula yields

\[
\log|\mu_{l0}|=2l\log l+O(l).
\tag{6.21}
\]

In contrast, the spherical harmonic coefficients of a distribution on the compact sphere have at most polynomial growth: finite distribution order bounds them by a fixed $C^m$ norm of $Y_{l0}$, and the elliptic estimates used above bound that norm by a power of (l+1). Equation (6.21) contradicts this necessary condition. The same argument works for complex distributions. This proves (1.4).

The countertest is stronger than a failure of $H^{1/2}$ solvability: no distribution of any finite order on the entire outer boundary can be a preimage. It uses actual smooth material $D$, the full outer sphere, the complete shell boundary, and exactly the prescribed $k$.

## 7. What the complete physical boundary equations give for a nested pair

Let $D\subset H$ be actual admissible sound-soft obstacles. For any angular distribution $f\in\mathcal E'(S^2)$, its incident field

\[
p_f(x)=\langle f(\omega),e^{ikx\cdot\omega}\rangle
\]

is a smooth entire Helmholtz solution. Let $U_D^f$ denote its physical total field, and define the complete trace map

\[
\mathcal T_{D,H}f=U_D^f|_{\partial H}.
\]

Traces on any shared components are zero. Let $\mathcal G_H$ map exterior Dirichlet data on $\partial H$ to its outgoing far field. Exterior Dirichlet uniqueness and Rellich's lemma give the exact physical factorization

\[
F_H-F_D=-\mathcal G_H\mathcal T_{D,H},\qquad
\ker(F_H-F_D)=\ker\mathcal T_{D,H}
\quad\text{on }\mathcal E'(S^2).
\tag{7.1}
\]

To check it, $U_H^f-U_D^f$ is outgoing in $G_H$, has boundary value $-U_D^f$, and has far field $(F_H-F_D)f$. The map $\mathcal G_H$ is injective because a zero far field makes that outgoing solution zero.

Thus a common plane-wave column is exactly the full equation

\[
\mathcal T_{D,H}\delta_d=0.
\tag{7.2}
\]

If $\overline D\subset H$, the restricted $U_D$ then solves the complete Dirichlet shell problem. Section 6 shows that this shell property alone does not put its real or imaginary normal traces in the range of $J_H$. In particular the intended argument

\[
\text{Dirichlet shell solution}
\Longrightarrow \operatorname{Im}(\zeta g_H)\in J_H(\mathcal E')
\Longrightarrow\text{contradiction with (1.2)}
\]

has no valid first implication from the shell property alone. Section 6 refutes the more basic universal assertion that shell eigenfunction fluxes belong to this range. It does not refute an implication with further genuine global plane-wave hypotheses; establishing such an implication would be new work.

Nothing in (7.1) assumes that an additional zero component bounds only fluid. The filled-union reduction can produce extra outer zero components enclosing old material; their fluid region has inner boundary components, exactly the geometry that cannot be discarded here. General nested configurations with shared components or added disconnected material require their full boundary trace equation (7.2), not an unannounced replacement by a fluid-only nodal domain.

## 8. Full-text monotonicity check and remaining scope

The primary text of Albicker and Griesmaier, *Monotonicity in inverse obstacle scattering on unbounded domains*, was checked at Theorem 3.2, Remark 3.3, the unnumbered finite-order definition preceding Remark 5.1 and Lemma 5.2, and Theorems 5.3 and 5.5 with their proofs. Its sound-soft factorization is

\[
F_D=-G_D S_D^*G_D^*.
\]

For open bounded Lipschitz sets $B,D\subset\mathbb R^3$, with $\mathbb R^3\setminus\overline D$ connected and no Neumann obstacle, Theorem 5.3 gives these two distinct implications:

\[
\overline B\subseteq D
\quad\Longrightarrow\quad
\operatorname{Re}F_D\le_{\rm fin}-H_B^*H_B,
\tag{8.1}
\]

\[
B\not\subseteq D
\quad\Longrightarrow\quad
\operatorname{Re}F_D\not\le_{\rm fin}-H_B^*H_B.
\tag{8.2}
\]

Here $H_B$ is a Herglotz trace operator on $L^2(S^2)$. The forward hypothesis puts the compact closure of $B$ strictly inside the open set $D$; its proof uses this separation for compact trace transfer. These implications are not asserted as a biconditional with either inclusion condition. Boundary-contact and equal-boundary cases are not supplied by the quoted forward statement.

The order permits an unknown finite-dimensional exceptional subspace. It does not compare single-incidence columns pointwise. Theorem 5.5's mixed-boundary test additionally assumes interior nonresonance. Neither result supplies (7.2)'s exclusion for $\delta_d$. [Primary full text, printed pages 12-13 for Theorem 5.3](https://publikationen.bibliothek.kit.edu/1000117730/100668100).

Griesmaier and Harrach, *Monotonicity in inverse medium scattering on unbounded domains* (2018), Theorem 3.2, instead treats penetrable real media. Its comparison uses the real part of $\mathscr S_{q_1}^*(F_{q_2}-F_{q_1})$, tested on $g\in V^\perp\subset L^2(S^2)$ for some finite-dimensional $V$. It is neither an obstacle theorem nor a comparison valid automatically on every distributional input. [Author's public primary full text](https://www.math.uni-frankfurt.de/~harrach/publications/farfield_monotonicity.pdf).

Approximating $\delta_d$ by $L^2$ cap densities does not repair this scope: their $L^2$ norms diverge and they need not lie in $V^\perp$. Even if the basis of $V$ were smooth, subtracting its projection would generally change the distributional limit to $\delta_d-P_V\delta_d$. A known zero column on $\delta_d$ gives no zero column on that altered input. Unknown exceptional directions cannot be discarded by a density assertion.

For clarity, Galkowski, Marchand, Wang, and Zworski, *The Scattering Phase: Seen at Last*, discuss monotonicity with respect to frequency and its failure under strong trapping; they also distinguish monotonicity with respect to obstacle inclusion in their low-energy discussion. Those are different assertions. Section 2 above tests obstacle-size phase winding directly, without misusing a frequency counterexample. [Public primary full text](https://discovery.ucl.ac.uk/10181263/7/Galkowski_23m1547147.pdf).

Sections 1-8 establish (1.2), supply two exact physical countertests, and prove the concentric-ball calibration. Section 9 strengthens the shell countertest to a two-dimensional subspace. It does not exclude (7.2) for arbitrary actual smooth nested obstacles. In particular, a finite-dimensional shell eigenspace, density of Herglotz waves, or the abstract analytic/reciprocal/unitary conditions do not fill the missing distributional range implication.

## 9. A two-dimensional genuine shell flux space disjoint from the radiation range

The next construction eliminates an additional possible inference: the existence of two independent real shell eigenfunctions does not force their two-dimensional flux span to have a nonzero intersection with the radiation range. It supplies a specified two-dimensional eigensubspace, not a claim that the entire eigenspace has exactly that dimension.

### 9.1 Explicit radial mode and a transverse inner root

For the same arbitrary fixed $k>0$, now put

\[
R=\frac{2\pi}{k},\qquad H=B_R,\qquad \rho=16,
\tag{9.1}
\]

and define $\phi_l$ by exactly (6.2), with this new $R$. Its outer values are still (6.3). The explicit $j_1,y_1$ formulas give

\[
j_1(2\pi)=-\frac1{2\pi},\qquad y_1(2\pi)=-\frac1{4\pi^2},
\qquad
\phi_1(r)=\frac1k\bigl[j_1(kr)-2\pi y_1(kr)\bigr].
\tag{9.2}
\]

In particular,

\[
\phi_1\!\left(\frac{\pi}{2k}\right)
=\frac1k\left(\frac4{\pi^2}+4\right)>0,
\qquad
\phi_1\!\left(\frac{\pi}{k}\right)=-\frac1{k\pi}<0.
\tag{9.3}
\]

Let $a$ be the smallest zero of $\phi_1$ in $[\pi/(2k),\pi/k]$. This minimum exists by compactness of the nonempty zero set, and (9.3) puts it strictly in the interior. Every positive zero of $\phi_1$ is transverse: its radial ODE is a nonsingular linear second-order ODE at every $r>0$, so simultaneous zero value and derivative would force $\phi_1\equiv0$, contrary to $\phi_1'(R)=1$. Since $\phi_1$ is positive on the interval immediately to the left of this first zero,

\[
c=-\phi_1'(a)>0.
\tag{9.4}
\]

Choose a definite positive interval by setting

\[
b_*=\frac12\min\left\{
a-\frac{\pi}{2k},\ \frac{\pi}{k}-a,\ \frac a4,\ \frac{R-a}{4}
\right\},\quad
M_2=\sup_{|r-a|\le b_*}|\phi_1''(r)|,
\quad
b=\min\left\{b_*,\frac{c}{4(1+M_2)}\right\}>0.
\tag{9.5}
\]

The mean value theorem gives

\[
\phi_1'(r)\le-\frac{3c}{4}\le-\frac c2
\quad(|r-a|\le b),\qquad
\phi_1(a-b)\ge cb/2,\quad \phi_1(a+b)\le-cb/2.
\tag{9.6}
\]

No numerical root-finding or unproved spectral existence is used.

### 9.2 The common $m=1$ angular factor, and convergence through the polar axis

For $-1\le t\le1$ define

\[
B(r,t)=\sum_{l=2}^\infty16^{-l}\phi_l(r)P_l'(t).
\tag{9.7}
\]

This series converges smoothly on $[a/2,R+a/2]\times[-1,1]$. Indeed the radial estimate in Section 6 applies unchanged, and now

\[
\max_{r\in[a/2,R+a/2]}\{R/r,r/R\}<8<9,
\tag{9.8}
\]

because $a>\pi/(2k)$. The fixed-order derivatives of $P_l$ on $[-1,1]$ have polynomial growth in $l$. One direct bound is the repeated Markov inequality for the polynomial $P_l$, starting from $\|P_l\|_\infty\le1$, which gives $\|P_l^{(s)}\|_\infty\le l^{2s}$. Together with the radial estimates, every fixed derivative of (9.7) is bounded by a convergent polynomial multiple of $(9/16)^l$.

Here is also an explicit analytic extension across $t=\pm1$, so no division by a coordinate singularity is implicit. Let $E_s$ denote the closed Bernstein ellipse with parameter $s>1$. The polynomial integral formula

\[
P_l(z)=\frac1\pi\int_0^\pi
\bigl(z+\sqrt{z^2-1}\cos\theta\bigr)^l\,d\theta
\]

gives $|P_l(z)|\le s^l$ on $E_s$. On its boundary put $z=(w+w^{-1})/2$, $|w|=s$; the integrand base is a convex combination of $w$ and $w^{-1}$, so its absolute value is at most $s$. The interior bound then follows by the maximum principle. Cauchy's estimate between $E_{4/3}$ and $E_{3/2}$ gives

\[
\sup_{E_{4/3}}|P_l'(z)|\le C(3/2)^l.
\tag{9.9}
\]

The radial estimates (6.6)-(6.8) also hold on a sufficiently small complex neighborhood of the compact real interval $[a/2,R+a/2]$, with the geometric base $9$ retained. For $j_l$ use its entire series with $|kr|$; for the two Hankel functions use their finite formulas with the same absolute-value bounds, and $y_l=(h_l^{(1)}-h_l^{(2)})/(2i)$. The neighborhood can be chosen so that $r$ stays away from zero and both $|R/r|$ and $|r/R|$ are below $9$. Thus the series in (9.7) converges normally on a complex neighborhood of the real rectangle, since

\[
\frac{9(3/2)}{16}=\frac{27}{32}<1.
\tag{9.10}
\]

It follows that $B$ is real analytic on a neighborhood of $[a/2,R+a/2]\times[-1,1]$. All outer traces can be differentiated term by term:

\[
B(R,t)=0,\qquad
\partial_rB(R,t)=B_R(t):=\sum_{l=2}^\infty16^{-l}P_l'(t).
\tag{9.11}
\]

For $\omega=(\omega_1,\omega_2,\omega_3)\in S^2$, the function

\[
(\omega_1+i\omega_2)P_l'(\omega_3)
=-P_l^1(\cos\theta)e^{i\varphi}
\tag{9.12}
\]

is a smooth degree-$l$ spherical harmonic. In (9.12) the right side is merely a familiar coordinate expression, with the convention $P_l^1(t)=-\sqrt{1-t^2}P_l'(t)$. The left side is a polynomial restricted to $S^2$ and is the definition at the poles. It vanishes smoothly there. Therefore there is no division by $\sin\theta$ in either eigenfunction constructed below.

### 9.3 A single smooth axisymmetric inner boundary for two independent modes

Define finite constants

\[
M_0=\sup_{\substack{|r-a|\le b\\-1\le t\le1}}|B(r,t)|,\qquad
M_1=\sup_{\substack{|r-a|\le b\\-1\le t\le1}}|\partial_rB(r,t)|,\qquad
M_R=\sup_{[-1,1]}|B_R(t)|.
\]

Choose the particular positive number

\[
\eta=\frac12\min\left\{
1,\frac{cb}{4(1+M_0)},\frac{c}{4(1+M_1)},\frac1{4(1+M_R)}
\right\}>0,
\qquad A(r,t)=\phi_1(r)+\eta B(r,t).
\tag{9.13}
\]

Equations (9.6) and (9.13) imply

\[
A(a-b,t)>0,\quad A(a+b,t)<0,\quad
\partial_rA(r,t)\le-c/4<0
\tag{9.14}
\]

throughout the indicated rectangle. For every $t\in[-1,1]$ there is exactly one zero $a_\eta(t)\in(a-b,a+b)$. The analytic extension proved above and the analytic implicit function theorem make $a_\eta$ analytic on a neighborhood of the closed interval. The local extensions agree on overlaps by the uniqueness in (9.14).

Set

\[
D=\{r\omega:0\le r<a_\eta(\omega_3),\ \omega\in S^2\}.
\tag{9.15}
\]

It is a bounded analytic axisymmetric star-shaped obstacle with connected exterior. Its boundary is smooth also at the poles, because the radial graph is the composition of an analytic function with the smooth global coordinate $\omega_3$. Its closure is strictly inside $H$.

On the connected shell $\Omega=H\setminus\overline D$, put

\[
W_c(r,\omega)=\omega_1 A(r,\omega_3),\qquad
W_s(r,\omega)=\omega_2 A(r,\omega_3).
\tag{9.16}
\]

Each term in $W_c+iW_s$ is a radial solution times the degree-$l$ harmonic (9.12); for the leading term $P_1'=1$. The convergent series therefore proves

\[
(\Delta+k^2)W_c=(\Delta+k^2)W_s=0
\quad\text{on a neighborhood of }\overline\Omega.
\tag{9.17}
\]

Both functions vanish on the entire inner boundary by (9.14)-(9.15). Both vanish on the entire outer boundary by $\phi_1(R)=B(R,t)=0$. Consequently they are real Dirichlet eigenfunctions in $H_0^1(\Omega)$ at this same $k^2$.

Their outer normal derivatives are

\[
q_c(\omega)=\omega_1[1+\eta B_R(\omega_3)],\qquad
q_s(\omega)=\omega_2[1+\eta B_R(\omega_3)].
\tag{9.18}
\]

The square bracket is strictly positive, since $\eta M_R<1/4$ by construction. Evaluation on the equator at $(1,0,0)$ and $(0,1,0)$ shows that these two normal traces, and hence the two eigenfunctions, are linearly independent over both $\mathbb R$ and $\mathbb C$.

### 9.4 Every nonzero vector of their flux span fails the distributional range test

Use normalized real spherical harmonics

\[
Y_l^c=N_lP_l^1(\cos\theta)\cos\varphi,\qquad
Y_l^s=N_lP_l^1(\cos\theta)\sin\varphi,\qquad
N_l=\sqrt{\frac{2l+1}{2\pi l(l+1)}},\quad l\ge1.
\tag{9.19}
\]

Their normalization follows from
$\int_{-1}^1[P_l^1(t)]^2dt=2l(l+1)/(2l+1)$
and $\int_0^{2\pi}\cos^2\varphi\,d\varphi=\int_0^{2\pi}\sin^2\varphi\,d\varphi=\pi$.
For any complex constants $\alpha,\beta$, (9.12) and (9.18) show that the coefficients of $\alpha q_c+\beta q_s$ in these harmonics are, for every $l\ge2$,

\[
(\alpha q_c+\beta q_s)_l^c=-\frac{\alpha\eta16^{-l}}{N_l},
\qquad
(\alpha q_c+\beta q_s)_l^s=-\frac{\beta\eta16^{-l}}{N_l}.
\tag{9.20}
\]

There is no cancellation between different degrees or between the sine and cosine harmonics. If $(\alpha,\beta)\ne(0,0)$, at least one of the two displayed coefficient sequences is nonzero at every $l\ge2$.

The radiation multiplier is still exactly (6.17), now at $kR=2\pi$. If $J_{B_R}\mu=\alpha q_c+\beta q_s$, the corresponding nonzero coefficient sequence of $\mu$ would therefore have absolute value

\[
C\,\frac{16^{-l}}{N_l} kR^2|h_l^{(1)}(2\pi)|^2,
\quad C>0\text{ independent of }l.
\tag{9.21}
\]

Here $N_l^{-1}$ grows only as a constant times $\sqrt l$, while the Hankel factor satisfies (6.20). Thus (9.21) again has logarithm $2l\log l+O(l)$ and violates the polynomial harmonic-coefficient bound for every distribution on the sphere. We have proved

\[
\operatorname{span}_{\mathbb C}\{q_c,q_s\}
\ \cap\ J_{B_R}\bigl(\mathcal E'(\partial B_R;\mathbb C)\bigr)
=\{0\}.
\tag{9.22}
\]

In particular (9.22) holds for the real two-dimensional flux span. This is a complete boundary statement for two genuine eigenfunctions on one actual smooth shell at one fixed frequency. It refutes the universal claim that every two-dimensional real shell flux space must intersect the radiation range nontrivially. It does not assert that this shell admits a plane-wave scattering field which vanishes on both boundaries, nor that the full shell eigenspace has precisely dimension two. Those stronger statements have not been proved or used.


# Fresh complete verification boundary

Independently check the entire statement and complete proof, including every construction, all generalized distributional traces and the two-dimensional complex flux-span assertion. V2 is preserved with its actual wrong response: its Section 8 overclaimed Albicker–Griesmaier's inclusion theorem and mislabeled the unnumbered finite-order definition. V3 gives the two source-accurate implications separately. Check the external hypotheses and both directions directly; no earlier acceptance of other sections is a premise. Sections 1–7 and 9 are unchanged. No conclusion is an original prescribed-plane same-data pair or unrestricted uniqueness theorem.


Use AGENTS.md to verify the above proof for the statement.