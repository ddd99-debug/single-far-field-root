# Actual-source analytic lifting and the radiation of its jet tests

AUTHOR CANDIDATE — UNVERIFIED. Worker max, controlled round8.
No fact_submit is authorized in this round. This is one proposed
intermediate proposition, not a proof of general N, X, CB or SC uniqueness.
The mathematical predecessor is fact ccec61f8b1a236b2. Historical C055
outer-wall analyticity is reconstructed in the accompanying proof.

Fix \(k>0\), \(d\in S^2\), and the coefficient-one incident plane
\(p(x)=e^{ikd\cdot x}\), before choosing obstacles. Let
\(D_-\Subset D_+\) be the original strictly nested CB pair: both are
nonempty bounded open subsets of \(\mathbb R^3\), their complete boundaries
\(\Gamma_\pm\) are smooth, embedded and one-sided, and each material,
complete boundary and own exterior \(G_\pm=\mathbb R^3\setminus\overline
D_\pm\) is connected. Here \(D_-\Subset D_+\) means
\(\overline D_-\) is compactly contained in \(D_+\).
Let \(U_\pm=p+s_\pm\) be their sound-soft total fields, with outgoing
\(s_\pm\), and assume equality of the complete complex far fields in FF4:
\[
 s_\pm(R\theta)=\frac{e^{ikR}}{4\pi R}F(\theta)+O(R^{-2}).
\]
Put \(U=U_-\), \(\Omega=D_+\setminus\overline D_-\), and \(L=\Delta+k^2\).
Then \(U=0\) on both original walls. The normals \(\nu_\pm\) point out of
their respective materials, and
\[
 q=\partial_{\nu_-}U,\qquad r=\partial_{\nu_+}U.
\]
Let \(G(z,x)\) be the outgoing inner-exterior Dirichlet Green function,
with \(L_zG(z,x)=-\delta_x\), and
\(P(x,y)=\partial_{\nu_y}G(x,y)\) for \(y\in\Gamma_-\).
For real \(h\in L^2(\Gamma_-)\) define, away from the inner wall,
\[
 v_h(x)=-\int_{\Gamma_-}h(y)q(y)P(x,y)\,dS_y,\qquad Vh=v_h|_{\Gamma_+}.
 \tag{1}
\]
For smooth \(h\), this is exactly the outgoing physical shape derivative
with complete inner boundary value \(-hq\). Define real-linear operators
\[
 Ah=\operatorname{Im}(\overline r\,Vh),\qquad
 B(h,g)=Vh+rg .
\]
All \(L^2\) pairings below use surface area, and complex target spaces
are regarded as real when a real adjoint or orthogonality is specified.

The proposition has the following conclusions.

**1. Analytic actual traces, without an analytic-boundary assumption.**
The entire original outer wall is real analytic. The functions
\(r\) and \(Vh\) are real analytic in its analytic charts, for every
real \(L^2\) source \(h\). At each outer point the real germ
\(a=\operatorname{Re}r\) is nonzero. There is a finite analytic chart
cover and fixed complex neighborhoods of the chart centers, independent
of \(h\), on which the holomorphic extensions of
\(\operatorname{Re}Vh\) and \(\operatorname{Im}Vh\) have norm at most
\(C\|h\|_{L^2}\). All constants and neighborhoods depend on the fixed
pair. The zero set of \(r\) has surface measure zero; no distribution
supported on that set is discarded.

**2. The complete closed smooth-lifting domain.**
There exists a bounded real-linear operator
\(\mathcal Q:L^2(\Gamma_-;\mathbb R)\to C^\infty(\Gamma_+;\mathbb R)\),
where boundedness means
\(\|\mathcal Qh\|_{C^j}\le C_j\|h\|_{L^2}\) for every integer \(j\ge0\),
such that
\[
 \begin{split}
 \mathcal M
 &:=
 \{h\in L^2(\Gamma_-;\mathbb R):
          Vh=rc\text{ for a real }c\in C^\infty(\Gamma_+)\}\\
 &=\ker(V-r\mathcal Q).
 \end{split}                                                    \tag{2}
\]
Consequently \(\mathcal M\) is closed in real \(L^2\).
For \(h\in\mathcal M\), \(c=\mathcal Qh\) is unique, is in fact real
analytic, and has bounded holomorphic extensions on fixed smaller
neighborhoods in the finite cover. Its matching outer speed is
\(g_h=-\mathcal Qh\). The map \(h\mapsto g_h\) on \(\mathcal M\) is
compact into every fixed \(C^j\) space.

The complete smooth shape-matching domain is precisely
\(\mathcal M\cap C^\infty(\Gamma_-;\mathbb R)\). The projection of the
full \(L^2\) kernel of \(B\) is instead exactly
\[
 \mathcal M_2=
 \left\{h\in\ker A:
 c_h=\frac{\operatorname{Re}(\overline r\,Vh)}{|r|^2}
            \text{ on }\{r\ne0\}\text{ belongs to }L^2(\Gamma_+)\right\}.
 \tag{3}
\]
The outer \(L^2\) speed, when it exists, is uniquely \(-c_h\) almost
everywhere. Only \(\mathcal M\subset\mathcal M_2\subset\ker A\) is
asserted for the actual pair. No equality of these three spaces or
closedness of \(\mathcal M_2\) is asserted. Nor does (2) claim closedness
of \(rC^\infty\) on arbitrary, nonanalytic outer dividends.

**3. Complete finite-jet source tests.**
In any analytic chart at \(x\in\Gamma_+\), let
\(R_N=\mathbb R[X_1,X_2]/(\text{monomials of total degree}>N)\);
\(J_x^N\) is the Taylor polynomial with factorial denominators.
Let
\[
 M_{x,N}:R_N\longrightarrow R_N+iR_N,\qquad
 c\longmapsto (J_x^N r)c\pmod{\deg>N}.
 \tag{4}
\]
An actual \(h\in L^2_\mathbb R\) lies in \(\mathcal M\) if and only if
\[
 \ell(J_x^N Vh)=0                                                \tag{5}
\]
for every \(x,N\) and every real functional \(\ell\) annihilating
\(\operatorname{Ran}M_{x,N}\). For this analytic actual-source family it
suffices to use all \(N\) at the finitely many centers of the adapted
cover in part 2. For \(h\in\ker A\), testing all zero points of \(r\)
instead of all outer points also suffices.

Every equation in (5) is the exact complete-inner-source moment
\[
 \ell(J_x^N Vh)=-\int_{\Gamma_-}h(y)K_{x,N,\ell}(y)\,dS_y,\qquad
 K_{x,N,\ell}(y)=
       \ell\!\left(J_{x,z}^N[q(y)P(z,y)]\right).                  \tag{6}
\]
The kernel is real and smooth. In particular \(q(y)\) remains inside
the real functional. A real basis of each finite cokernel in the
finite-center formulation gives a countable collection \(\mathscr K\)
of these actual kernels, and
\[
 \mathcal M=(\overline{\operatorname{span}_{\mathbb R}\mathscr K}
                    ^{\,L^2})^\perp .                         \tag{7}
\]

**4. The exact primitive-divisor remainder.**
At any outer point, in the real analytic germ ring, write
\[
 r=\rho(a_0+ib_0),\qquad \gcd(a_0,b_0)=1,                       \tag{8}
\]
where \(\rho\) is the greatest common divisor of \(\operatorname{Re}r\)
and \(\operatorname{Im}r\), with every prime multiplicity retained.
It is defined up to a real analytic unit. The ideal \((a_0,b_0)\)
need not be the unit ideal. For every actual \(h\in\ker A\), there is
a unique real analytic germ \(t_h\) such that
\[
 Vh=(a_0+ib_0)t_h.                                              \tag{9}
\]
A real smooth matching speed exists near that point exactly when
\(\rho\) divides \(t_h\) in the analytic germ ring.

More explicitly choose real linear coordinates \((z,t)\) and write
\(\rho=uD\), where \(u\) is an analytic unit and \(D(z,t)\) is monic
distinguished of degree \(m\) in \(t\). For \(m=0\) there is no
remainder. Otherwise analytic division gives
\[
 t_h=DQ_h+\sum_{j=0}^{m-1}R_{h,j}(z)t^j.                         \tag{10}
\]
The complete extra source conditions are \(R_{h,j}\equiv0\) as
analytic germs. Fixed nested contour division constructs real-linear
operators \(\mathscr L_j\) on the local analytic complex traces,
independent of \(h\), with
\[
 R_{h,j}(z)=-\int_{\Gamma_-}h(y)
       \mathscr L_j[q(y)P(\,\cdot\,,y)](z)\,dS_y,\quad h\in\ker A.
 \tag{11}
\]
Their kernels are smooth in \(y\), analytic in \(z\), and all their
Taylor moments are bounded source functionals. Thus finitely many
remainder functions can mean infinitely many scalar source equations.
No real zero curve, simple zero, normal crossing, or generic-position
assumption enters (8)–(11); isolated real zeros and singular strata
are included.

Here is the exact remaining quantifier for physical smooth controls.
Put \(\mathcal H=\ker A\) in real \(L^2\), and
\[
 \mathcal H_0=\overline{\mathcal H\cap C^\infty(\Gamma_-;\mathbb R)}
                    ^{\,L^2}.
 \tag{12}
\]
Then every smooth phase-compatible source lifts if and only if
every \(K\in\mathscr K\) belongs to \(\mathcal H_0^\perp\).
Every \(L^2\) phase-compatible source lifts if and only if
\[
 \mathscr K\subset\mathcal H^\perp
            =\overline{\operatorname{Ran}A^*}^{\,L^2}.          \tag{13}
\]
Neither inclusion is proved by this proposition. In particular no
density of the smooth kernel in the full \(L^2\) kernel is assumed.

**5. Global radiation identity and the support of the singular tests.**
Represent a real finite-jet functional at \(x\) by its unique complex
tangential point distribution \(\lambda\) on \(\Gamma_+\):
\(\ell(J_x^N w)=\operatorname{Re}\langle\overline\lambda,w\rangle\).
Finite sums at finitely many points are allowed. Pairings of complex
distributions here are complex-linear in the test function. Set
\[
 Z_\lambda(z)=\langle\overline{\lambda(x)},G(z,x)\rangle,\qquad
 K_\lambda(y)=\operatorname{Re}
                  (q(y)\partial_{\nu_-}Z_\lambda(y)).          \tag{14}
\]
Off the finite support, \(Z_\lambda\) is the actual outgoing Green
probe in the original inner exterior; no obstacle or incident data
is added. Equation (6) becomes
\(\operatorname{Re}\langle\overline\lambda,Vh\rangle
=-\int hK_\lambda\).

Let \(\Psi(\theta,x)\) be the FF4 far field of \(G(\,\cdot\,,x)\).
The kernel \(H(x,z)=\operatorname{Im}G(x,z)\) is smooth on
\(G_-\times G_-\), including the diagonal, and
\[
 H(x,z)=\frac{k}{16\pi^2}\int_{S^2}
                    \Psi(\theta,x)\overline{\Psi(\theta,z)}\,dS_\theta.
 \tag{15}
\]
Writing \(\mathcal F_\lambda\) for the FF4 far field of \(Z_\lambda\),
\[
 \begin{split}
 \mathcal Q_{\rm rad}(\lambda)
 &:=\langle\overline{\lambda(x)}\otimes\lambda(z),H(x,z)\rangle\\
 &=\frac{k}{16\pi^2}\|\mathcal F_\lambda\|_{L^2(S^2)}^2\ge0,\\
 \mathcal F_\lambda(-d)&=0 .
 \end{split}                                                   \tag{16}
\]
For finite sums of tangential point distributions the inequality is
strict whenever \(\lambda\ne0\). More generally, (14)–(16) have a
distributional meaning for every
complex distribution \(\lambda\) on the outer wall, with the field
evaluated off its support. The equality is nonnegative in general,
and it is strictly positive whenever \(\lambda\ne0\) and
\(\operatorname{supp}\lambda\) is a proper closed subset of
\(\Gamma_+\). In particular every nonzero distribution supported on
\(\{r=0\}\) radiates, including curve-supported and singular-stratum
distributions. It need not belong to a finite-energy class.
Multiplication by \(r\) on such distributions is still interpreted
distributionally; support on \(\{r=0\}\) alone does not make
\(r\overline\lambda\) zero. No singular boundary self-product or
\(H^1\) energy of \(Z_\lambda\) is asserted.

**6. What the complete shell space can and cannot remove.**
Let
\[
 E_{\mathbb C}=\{e\in H_0^1(\Omega;\mathbb C):Le=0\}
 \]
be the entire shell eigenspace, and put
\(q_e=\partial_{\nu_-}e,\ r_e=\partial_{\nu_+}e\).
Every actual source, with no phase or division restriction, satisfies
\[
 \int_{\Gamma_+}(Vh)r_e=-\int_{\Gamma_-}hqq_e
                 \quad(e\in E_{\mathbb C}).                   \tag{17}
\]
If it lifts to \(g_h\), this is
\(\int g_hrr_e=\int hqq_e\). In particular the two physical modes
\(U,\overline U\) give the \(q^2,r^2\) and \(|q|^2,|r|^2\) identities.

For every \(e\in E_{\mathbb C}\), the Green potential with density
\(r_e\) is \(e\) in \(\Omega\) and zero in \(G_+\). Hence, for a
nonzero \(\lambda\) supported on a proper closed part of the outer wall,
\[
 \mathcal F_{\lambda+\overline{r_e}}=\mathcal F_\lambda,\qquad
 \mathcal Q_{\rm rad}(\lambda+\overline{r_e})
              =\mathcal Q_{\rm rad}(\lambda)>0.                \tag{18}
\]
Thus addition of any retained full-shell mode cannot remove the
radiation of a nonzero jet test or zero-stratum distribution.

All common translations and axial rotations from fact
ccec61f8b1a236b2 belong to \(\mathcal M\cap C^\infty\):
\[
 (h,g)=(b\cdot\nu_-,b\cdot\nu_+),\qquad
 (h,g)=((Kx)\cdot\nu_-,(Kx)\cdot\nu_+),\quad K^T=-K,\ Kd=0.
 \tag{19}
\]
They satisfy every source remainder moment. The forced physical
adjoint mode \(\lambda=ir\), represented by
\(e=-i\overline U\), is unchanged and remains nonradiating.
In particular every jet-test kernel from (5), or a finite sum of
such tests, obeys the necessary global identities
\[
 \int_{\Gamma_-}(b\cdot\nu_-)K_\lambda=0,\qquad
 \int_{\Gamma_-}((Kx)\cdot\nu_-)K_\lambda=0.                    \tag{20}
\]

Equations (11), (16)–(18) locate the physical remainder without
claiming that it vanishes. The complete Green identities (17) hold
for all sources before matching is imposed. Radiation positivity
does not show that \(K_\lambda\) annihilates the smooth phase kernel
in (12), and the full finite shell space cannot cancel its probe's
radiation. Even an affirmative answer to the missing inclusion in
(12) or (13) would establish lifting of tangent controls, not
exclusion of an isolated original equal-data pair. The separate full
adjoint radiation question of ccec61f8b1a236b2 and the global
fixed-plane uniqueness implication remain open.
