# The actual source prefix and torus collar: geometry, transport and prices

**AUTHOR/UNVERIFIED — max2, W7, 2026-10-26.** This is a candidate supporting proposition for max's sole combined submission. It has not been independently reviewed or submitted as a W7 fact. Historical fact `bd62f7fad5a34b2f` is used only at its accepted W4 external scope. W5 remains `wrong/accepted=false`; none of its geometry prose is used as a verified premise. No W6 response estimate is needed for this proposition. Exact source bindings and personal reading coverage are in `DEPENDENCIES.md` and `READING_LEDGER.md`.

## 1. Statement and precise inherited input

Fix the original physical \(k>0\), the original torus

\[
 B_0=\{x:(\sqrt{x_1^2+x_2^2}-32/k)^2+x_3^2<(8/k)^2\},
 \qquad \Sigma=\partial B_0,
\]

its outward unit normal \(\nu_0\), and its core circle \(\mathcal C\). The original housing \(C_\delta\) has the same core and minor radius \(8/k-\delta\). The original finite trigonometric profile \(f\in C^\infty(\Sigma;\mathbb R)\), positive amplitude \(a\), and positive gap \(\delta\) are fixed. The already executed outer body \(B=B_a\) has boundary

\[
 y\longmapsto y+af(y)\nu_0(y),\qquad y\in\Sigma.
\]

The original AC6 proof, §4 and §7.2, supplies, for these same parameters,

\[
 k\delta<\tfrac12,\qquad d_*:=a\|f\|_\infty<\delta/256. \tag{1.1}
\]

These inequalities are consumed from that original proof and the W4 applicability scope, not inferred from the W7 task text. \(B_a\) stays fixed throughout this proposition.

Here is the exact source-family interface consumed from historical accepted fact `bd62f7fad5a34b2f`, its statement's independent-safe-class clause and proof §§1,4–5. With the original frozen finite \(n\), positive \(h\), routes, strengths, six-root branch and cutoffs, there is the actual smooth family \(D_{\rm src}(t)\), \(0\le t\le1\), and a smooth ambient realization \(\Phi_{\rm src}(t)\). Its maps are identity near the current \(\partial B_a\) and outside \(\lvert x\rvert<44/k\). Every family material is nonempty and path connected, has a compact connected embedded one-sided smooth complete boundary, and has connected own exterior and connected \(B_a\setminus\overline{D_{\rm src}(t)}\). It is contained in \(\overline C_\delta\), with

\[
 \operatorname{dist}(\overline{D_{\rm src}(t)},\partial B_a)
 \ge\delta-d_*>255\delta/256.
\]

Its complete normal tubular radius (hence reach) and marked channel clearances are at least

\[
 r_0=c_{\rm geo}h^2/k>0,\qquad b_0=c_{\rm geo}h/k>0, \tag{1.2}
\]

after taking the smaller of the original positive geometry constants. Here channel clearance means the radii of the specified fluid neighborhoods of the channel cores; a deformed channel need not remain a round cylinder. Complete finite atlases and all fixed finite orders of their derivatives are supplied by the source construction. Its Eulerian velocity \(v_{\rm src}(t)=\partial_t\Phi_{\rm src}(t)\circ\Phi_{\rm src}(t)^{-1}\) satisfies

\[
 \sup_{0\le t\le1}\|v_{\rm src}(t)\|_{C^m}\le C_{{\rm src},m}<\infty
 \quad(m=0,1,\ldots), \tag{1.3}
\]

where the forward prices are those in W4 proof §5, expanded below. This whole-family interface is within W4's accepted scope; initial historical source/six-root existence is not recertified here.

Put \(t_0=3/5\), \(D_{\rm in}=D_{\rm src}(t_0)\), \(E_1=D_{\rm src}(1)\), and

\[
 \Theta_t=\Phi_{\rm src}(t)\Phi_{\rm src}(t_0)^{-1}.
\]

Choose a fixed smooth function \(\widehat\chi\\), with \(0\le\widehat\chi\le1\), supported in ((-1/2,1/2)), and equal to one on ([-1/8,1/8]). Define \(\chi(r)=\widehat\chi((r+\delta)/\delta)\). In the torus normal coordinates \(x=y+r\nu_0(y)\), set

\[
 W(x)=\chi(r)f(y)\nu_0(y), \tag{1.4}
\]

and extend it by zero. Let \(\Xi_\lambda\) be its autonomous flow and let \(E_\lambda=\Xi_\lambda(E_1)\), \(0\le\lambda\le a\). The index (1) in \(E_1\) labels the source endpoint; \(E_{\lambda=0}=E_1\).

**Candidate proposition.** The source prefix \(t\in[t_0,1]\), followed by this entire collar interval, has the following properties independently of any residual decrease.

1. The complete ambient maps and inverses exist, are smooth, orientation preserving, and are identity outside \(\lvert x\rvert<44/k\) and near \(\partial B_a\). Relative to the actual \(D_{\rm in}\), the collar map and inverse are exactly
   \[
   F_\lambda=\Xi_\lambda\Theta_1,
   \qquad F_\lambda^{-1}=\Theta_1^{-1}\Xi_{-\lambda}. \tag{1.5}
   \]
   The concatenation admits a smooth time parametrization with flat junction jets and unchanged integrated Eulerian costs.

2. All complete material, wall, own-fluid and inner-shell connectedness properties are preserved. Strict nesting means \(\overline E_\lambda\subset B_a\); it does not mean monotone inclusion as \(\lambda\) increases. On the collar,
   \[
   \operatorname{dist}(\overline E_\lambda,\partial B_a)
   \ge\delta-2d_*>127\delta/128. \tag{1.6}
   \]
   All marked fluid corridors and channel neighborhoods are transported as whole sets.

3. Let \(A_j=\|D^jW\|_\infty\), with \(D^0W=W\), and set
   \[
   K=aA_1,\quad L=e^K,\quad M=aA_2e^{3K},\quad
   r_c=\frac{r_0L^{-2}}{L+r_0M},\quad r_* =\min\{r_0,r_c\}. \tag{1.7}
   \]
   Throughout the collar the complete boundary reach is at least \(r_c>0\), and the transported channel clearances are at least \(L^{-1}b_0>0\). The analogous image of any reference fluid corridor with clearance \(b>0\) has clearance at least \(L^{-1}b\). All fixed finite derivatives of the maps, inverses, normals, surface densities and reciprocal surface densities have the explicit recursions below.

4. The exposed housing wall has the exact graph \(r=-\delta+\lambda f(y)\). Rounded mouths and terminal channels follow the exact radial ODE in §2; no flat-plateau formula is asserted on a rounded mouth without the additional check in §3. The reference cavity and the physical moment support are fixed pointwise by \(\Xi_\lambda\), with separation at least \((29-9\pi)/(4k)>0\) from its support, as proved in §3. No assertion of commutation with the entire six-control ambient extension is made.

5. For every fixed \(m\), the new Eulerian debit, in the original fixed physical \(C^m\) norm, is
   \[
   c_{{\rm corr},m}[0,\lambda]=\lambda\|W\|_{C^m},\qquad
   c_{{\rm new},m}\le\tfrac25C_{{\rm src},m}+a\|W\|_{C^m}<\infty. \tag{1.8}
   \]
   Formula (4.3) gives a forward majorant for \(\|W\|_{C^m}\) displaying every cutoff derivative \(\delta^{-j}\widehat\chi^{(j)}\), the fixed derivatives of \(f\), and physical powers of \(k\). Historical debits are added to (1.8), never reset.

6. Both legs have finite complete normal-graph subdivisions. A concrete rule is given in §6, including the higher-order atlas inputs needed for graph, normal and density prices. Section 7 gives exact physical transformations and the composite Jacobian. Section 8 gives the general velocity and a finite pushforward \(C^m\) price for any later smooth compensation; it constructs no compensation.

This proposition establishes neither a response decrease nor conormal-zero stability, a uniform complement inverse, a new six-root solution, or endpoint reentry. Its precise endpoint interface is §9.

## 2. The complete flow and strict nesting

Write \(q(x)=\operatorname{dist}(x,\mathcal C)\). On the closed band \(-3\delta/2\le r\le-\delta/2\), \(r=q-8/k\). Its normal parametrization is globally single valued as a point of \(\Sigma\times\mathbb R\). Indeed, in cylindrical coordinates \(\rho=\sqrt{x_1^2+x_2^2}\),

\[
 q=\sqrt{(\rho-32/k)^2+x_3^2},\quad
 \cos\theta=(\rho-32/k)/q,\quad \sin\theta=x_3/q,
\]

with the azimuthal circle coordinate determined by \((x_1,x_2)/\rho\). Here \(q>29/(4k)>0\) and \(\rho>24/k\), so the periodic coordinates and all local lifts are smooth. There is no coordinate singularity on this band. Since the cutoff is compactly supported in its open radial interval, zero extension in (1.4) is \(C^\infty\).

On its support,

\[
 q>8/k-3\delta/2>29/(4k),\qquad \lvert x\rvert\le32/k+q<40/k. \tag{2.1}
\]

The current outer graph has \(r=af(y)\ge-d_*\). The band \(r\le-\delta/2\) lies strictly on its interior side. As \(q\) is a globally 1-Lipschitz distance function, the distance of the support from \(\partial B_a\) is at least

\[
 \delta/2-d_*>127\delta/256. \tag{2.2}
\]

In particular the vector field vanishes in an open neighborhood of that boundary. A trajectory cannot cross this fixed boundary: if it first reached a point there, uniqueness run backward would identify it with the constant trajectory through that point. Applying the same argument in reverse time proves \(\Xi_\lambda(B_a)=B_a\).

For completeness, the global ODE construction uses only bounded derivatives of \(W\). On a time interval \(b\) with \(bA_1<1\), the map

\[
 x(\cdot)\longmapsto x_0+\int_0^{\cdot}W(x(u))\,du
\]

is a contraction on continuous paths with the sup norm. Its unique fixed point stays within \(bA_0\) of its starting point. Repeating intervals of this fixed length constructs the trajectory for every real time; no finite-time escape is possible because \(W\) is bounded. Applying the contraction to differences proves uniqueness. Difference quotients in the initial point satisfy the linear variational equation; its integral equation and bounded successive derivatives justify differentiation inductively, giving the smooth derivative recursions of §5. The same reasoning differentiates in time. Uniqueness gives

\[
 \Xi_{\lambda+u}=\Xi_\lambda\Xi_u,
 \quad\Xi_\lambda^{-1}=\Xi_{-\lambda},
 \quad \det D\Xi_\lambda(x)
 =\exp\int_0^\lambda\operatorname{div}W(\Xi_u x)\,du>0. \tag{2.3}
\]

Every point outside the support is a stationary trajectory. These are global smooth ambient diffeomorphisms, not merely maps on the exposed wall.

The normal ray through \(y\) is invariant. Its exact equation is

\[
 \Xi_\lambda(y+r\nu_0(y))=y+R_\lambda(y,r)\nu_0(y),\qquad
 \partial_\lambda R_\lambda=\chi(R_\lambda)f(y),\quad R_0=r. \tag{2.4}
\]

This equation is understood with the field zero outside the band. It gives

\[
 |R_\lambda-r|\le\lambda\|f\|_\infty\le d_*,\quad
 \partial_rR_\lambda=
 \exp\int_0^\lambda\chi'(R_u)f(y)\,du>0. \tag{2.5}
\]

The angular derivative satisfies

\[
 \partial_\lambda(d_yR_\lambda)
 =\chi'(R_\lambda)f\,d_yR_\lambda+\chi(R_\lambda)d_yf,
 \qquad d_yR_0=0. \tag{2.6}
\]

Thus \(\chi'\) contributes a genuine longitudinal deformation in the transition band. Even on the plateau, a nonconstant \(f\) and torus curvature contribute transverse deformation. Neither channel shape nor tunneling action is inferred to be unchanged.

Each source material is contained in the housing, and the source endpoint has gap at least \(\delta-d_*\). Every point moves by at most \(d_*\) under the collar. The triangle inequality proves (1.6). The stronger bound \(L^{-1}(\delta-d_*)\) is also available from the inverse Lipschitz estimate in §5, since the outer boundary is fixed; one may retain the larger of the two bounds.

A diffeomorphism takes closures, boundaries and complements to their corresponding images. Consequently

\[
 G_{E_\lambda}=\Xi_\lambda(G_{E_1}),\qquad
 B_a\setminus\overline E_\lambda=
 \Xi_\lambda(B_a\setminus\overline E_1).
\]

Images of continuous paths remain paths, and an embedded one-sided smooth wall remains such a wall. This proves all the claimed connectedness, topology and smoothness statements for the complete material and fluid, including hidden fluid and every mouth. No component is deleted, capped, or glued in this argument.

Right composition of a time-dependent ambient map with a fixed map cancels from its Eulerian velocity. Hence \(\partial_t\Theta_t\Theta_t^{-1}=v_{\rm src}(t)\). On the collar leg \(\partial_\lambda F_\lambda F_\lambda^{-1}=W\). This proves (1.5) and (1.8). A monotone smooth change of parameter flat to every order at each endpoint joins the two pieces smoothly. Its velocity is multiplied by the nonnegative parameter derivative, so change of variables leaves the integrated norm exactly unchanged.

## 3. Plateau, rounded mouths, cavity and moment supports

At every exposed housing point \(r=-\delta\), (2.5) and (1.1) give

\[
 |R_\lambda+\delta|\le d_*<\delta/256<\delta/8.
\]

The trajectory stays on the plateau, and uniqueness in (2.4) gives \(R_\lambda=-\delta+\lambda f(y)\). More generally this translation formula holds for every starting point satisfying

\[
 |r+\delta|+d_*\le\delta/8. \tag{3.1}
\]

It is not legitimate to identify a rounded lip with \(r=-\delta\). Here is a direct check available from the actual smoothing. BE009 §3 and AFFC (6.1) use dimensionless \(z=kx\), \(\epsilon=h^2/100\), and

\[
 F=m_\epsilon(G_{\rm in},G_C,G_1,\ldots,G_m),
 \qquad \min G-\epsilon\le m_\epsilon(G)\le\min G.
\]

On \(F=0\), \(0\le\min G\le\epsilon\). A coordinate \(G_C\) can contribute to the gradient of this mollified minimum only if \(G_C\le\min G+2\epsilon\): otherwise every point in the convolution support has a strictly smaller different coordinate, and differentiation with respect to \(G_C\) is zero. Thus the housing-active part of a rounded outer lip satisfies

\[
 0\le G_C\le3\epsilon. \tag{3.2}
\]

The source construction places these transitions in the near-housing normal charts, and the root map is identity near junctions. Put \(\bar b=8-k\delta\), and let \(s=-k(r+\delta)\ge0\) be the inward dimensionless depth in this chart. The exact defining function there is

\[
 G_C=s-s^2/(2\bar b).
\]

As \(0\le s\le\bar b\), (3.2) implies \(s\le6\epsilon\). Consequently an explicit sufficient test for the entire housing-active rounded lip to remain on the plateau is

\[
 \frac{6h^2}{100k}+d_*\le\delta/8. \tag{3.3}
\]

The exact test uses its actual largest depth in (3.1), so (3.3) need not be necessary. The source's displayed conditions \(h<h_{\rm geo}\), positive route clearances and mouth/chart separation do not explicitly bind (3.3) to this frozen \(\delta\). This manuscript does not add it as a hypothesis of the geometry proposition, does not shrink \(h\), and does not assert its satisfaction. All lip and terminal-channel formulas used here are instead (2.4) and the full differential (3.6) below. In particular no geometry conclusion needs a whole-mouth plateau assertion.

The cavity support has a different, quantitative separation. BE009 §3 fixes \(x_0=(32/k)e_1\in\mathcal C\), \(K_0=B_{z_1/k}(x_0)\), \(\pi<z_1<3\pi/2\), and the six-control map

\[
 T_u(x_0+\rho\omega)=x_0+
 [\rho+(z_1/k)\chi_{\rm rad}(\rho)f_u(\omega)]\omega,
 \qquad \|DT_u-I\|_\infty<1/2. \tag{3.4}
\]

The latter bound holds on the retained source root range, by W4's applicability statement and AFFC §§6,8. The angular cutoff in \(f_u\) is supported on a proper protected cavity patch. Along any direction outside that patch the map is identity. Its continuity at \(x_0\) therefore gives \(T_u(x_0)=x_0\), without any numerical assertion about the radial cutoff's outer support. Integration along the segment from \(x_0\) to \(x\in\overline K_0\) yields

\[
 |T_u x-x_0|\le\tfrac32|x-x_0|
 \le\frac{3z_1}{2k}<\frac{9\pi}{4k}<\frac{29}{4k}.
\]

Since \(q(T_ux)\le\lvert T_ux-x_0\rvert\), the 1-Lipschitz property of \(q\), together with (2.1), gives

\[
 \operatorname{dist}(T_u\overline K_0,\operatorname{supp}W)
 \ge\frac{29-9\pi}{4k}>0. \tag{3.5}
\]

The physical moment densities from BE009 (5.1) are

\[
 \sigma_j=(\phi_j/J_u)\circ T_u^{-1},\qquad J_u=\det DT_u,
\]

where each original cavity eigenfunction \(\phi_j\) is extended by zero outside \(K_0\). Their supports are contained in \(T_u\overline K_0\). Therefore the collar map is identity on an open neighborhood of the physical reference-cavity volume, its sphere wall pieces, and all three physical moment supports. Their density functions and their moment integrals are unchanged by this collar pullback. The original regularity of the zero-extended \(\phi_j\) is retained; no new claim of smoothness across its support boundary is required. Rounded junction pieces outside this volume still use the full ambient flow.

Equation (3.5) locates these physical sets, not the entire ambient support of \(T_u-I\). BE009 describes \(\chi_{\rm rad}\) as a cutoff near the cavity and makes \(T_u\) identity near tubes, junctions, housing and polar charts, but supplies no numerical outer radius for that whole cutoff. It does not follow that the ambient control map commutes with \(\Xi_\lambda\). Nor does an unchanged moment functional imply invertibility of its full variational complement.

For clarity, the full differential in (2.4) can be retained without any plateau assumption. Let \(S_0=D_\Sigma\nu_0\), \(H_r=I+rS_0\) on \(T_y\Sigma\), and \(R=R_\lambda(y,r)\). Then for \(\tau\in T_y\Sigma\),

\[
 D\Xi_\lambda(H_r\tau)=H_R\tau+\nu_0\,d_yR(\tau),
 \qquad D\Xi_\lambda\nu_0=R_r\nu_0,
 \qquad \det D\Xi_\lambda=R_r\frac{\det H_R}{\det H_r}. \tag{3.6}
\]

The torus normal-coordinate factors \(H_r,H_R\) are invertible on the band. These formulas follow by differentiating \(y+r\nu_0(y)\mapsto y+R\nu_0(y)\) in its two independent coordinates. They apply to every wall and fluid point in the band, irrespective of the orientation of the actual rounded wall there.

On an exposed housing patch only, let \(r_\lambda=-\delta+\lambda f\). Its unit normal and physical area relative to \(dS_\Sigma\) are

\[
 \nu_\lambda=
 \frac{\nu_0-H_{r_\lambda}^{-1}\nabla_\Sigma r_\lambda}
 {\sqrt{1+|H_{r_\lambda}^{-1}\nabla_\Sigma r_\lambda|^2}},
 \qquad
 \frac{dS_\lambda}{dS_\Sigma}
 =\det H_{r_\lambda}\sqrt{1+|H_{r_\lambda}^{-1}\nabla_\Sigma r_\lambda|^2}. \tag{3.7}
\]

Thus the actual scalar normal speed on that patch is

\[
 W\cdot\nu_\lambda=
 f\big(1+|H_{r_\lambda}^{-1}\lambda\nabla_\Sigma f|^2\big)^{-1/2}.
\]

At a mouth the scalar speed is always \(W\cdot\nu_{E_\lambda}\) with the actual complete-wall normal, using §7. Formula (3.7) is not substituted there.

## 4. Explicit physical derivative prices

This section defines a finite forward majorant, rather than hiding cutoff or frequency factors in an unspecified \(C_m\). For tensor derivatives use the sum \(\sum_{j=0}^m\|D^jv\|_\infty\) as a majorizing norm. If the recorded physical \(C^m\) convention uses coordinate multiindices or a maximum instead, insert its fixed norm-comparison factor \(\kappa_m\); it depends only on the convention, dimension and \(m\). The exact cost identities in (1.8) always use the recorded norm. The observation norms are untouched.

Use dimensionless \(z=kx\), and the fixed annulus

\[
 \mathcal A_0=\{z:29/4\le\operatorname{dist}(z,k\mathcal C)\le8\}.
\]

Let \(\bar r(z)=\operatorname{dist}(z,k\mathcal C)-8\), let \(\bar\pi(z)\in k\Sigma\) be its normal foot, and let \(\bar n(z)=\nu_0(\bar\pi(z)/k)\). For \(j\ge1\), put

\[
 R_j=\sup_{\mathcal A_0}\|D_z^j\bar r\|,
 \qquad c_j=\|\widehat\chi^{(j)}\|_\infty,
 \qquad c_0=1.
\]

All \(R_j\) are finite numbers belonging to the dimensionless torus with radii (32,8), independent of \(\delta,h,a\). The annulus has no cylindrical-coordinate singularity. Choose finite periodic coordinate lifts on it. Put \(\widetilde f(\theta,\varphi)=f(Y_0(\theta,\varphi))\), and

\[
 \mathcal F_\ell=\max_{|\alpha|\le\ell}
     \|\partial_{\theta,\varphi}^{\alpha}\widetilde f\|_\infty.
\]

Define \(B_j(f)=\sup_{\mathcal A_0}\|D_z^j[(f\circ(\bar\pi/k))\bar n]\|\). These are explicit derivatives of the displayed torus parametrization and the fixed finite polynomial \(f\). If a bound in terms of its recorded derivative norms is preferred, repeated differentiation gives

\[
 B_j(f)\le\sum_{\ell=0}^j b_{j\ell}\mathcal F_\ell, \tag{4.1}
\]

where \(b_{j\ell}\) is the finite sum of suprema, on these fixed lifts, of the products of derivatives of the two angle coordinates and \(\bar n\) that multiply an \(\ell\)-th angular derivative. This definition specifies the constants by finite product and chain rules, with no unknown solution or smallness requirement. The coordinate changes between lifts are angle translations. In particular \(B_0=\mathcal F_0=\|f\|_\infty\). If \(F_i=\|\nabla_\Sigma^if\|_\infty\) are used instead, differentiation of \(Y_0=k^{-1}\bar Y_0\) gives finite dimensionless constants with \(\mathcal F_\ell\le C_\ell\sum_{i\le\ell}k^{-i}F_i\). This explicitly converts (4.1) to physical surface derivatives.

Let \(\mathcal P_q\) denote the set of partitions of \({1,\ldots,q}\). Define

\[
 Q_0=1,
 \qquad
 Q_q=\sum_{\pi\in\mathcal P_q}
 c_{|\pi|}\delta^{-|\pi|}k^{q-|\pi|}
 \prod_{C\in\pi}R_{|C|}\quad(q\ge1). \tag{4.2}
\]

Here \(D_x^jr=k^{j-1}D_z^j\bar r\) for \(j\ge1\). The derivative chain rule applied to \(\chi(r(x))\) therefore bounds its \(q\)-th derivative by \(Q_q\). Applying the product rule to \(W=\chi(r)(f\circ\pi)\nu_0\circ\pi\) gives the completely explicit price

\[
 A_j\le\mathcal A_j:=
 \sum_{q=0}^j {j\choose q}Q_q\,k^{j-q}B_{j-q}(f),
 \qquad
 \|W\|_{C^m}\le\kappa_m\sum_{j=0}^m\mathcal A_j. \tag{4.3}
\]

Every term at spatial order \(j\) contains \(\delta^{-|\pi|}k^{j-|\pi|}\), the actual fixed derivative \(c_{|\pi|}\), and only the indicated actual derivatives of \(f\). In particular it is not valid to replace this bound by a constant independent of the radial cutoff width. No favorable relationship between \(\delta\), \(h\), \(a\), or the higher derivatives of \(f\) has been used. Formula (4.3) is finite for this frozen instance even if high-order prices are large. One may use \(\mathcal A_j\) in place of \(A_j\) in every forward bound below.

The source cost in (1.3) remains its historical price. To state all its inputs explicitly, W4 proof §5, using AFFC (8.1)–(8.5), gives

\[
 C_{{\rm src},m}=\Pi_m\left[J_LF_{10}(h)
              +C^{\rm rad}_{m,k}h^{2-2m}B_{\beta,1}\right], \tag{4.4}
\]

where \(B_{\beta,1}=\sup_{[0,1]}|\beta'(t)|\), \(J_L=2\|L_{\rm root}^{-1}\|\), and \(F_{10}(h)\) is the full partial-\(t\) derivative majorant of the exact six-root equation

\[
 \operatorname{Re}Z(h,\beta(t),u)-t_h^2A_t=0,
 \qquad t_h=h^3e^{-\mu_{\rm ch}/h}.
\]

It includes the moment-coordinate and complete complement-inverse derivatives before solving for \(u'_h\). It is not a derivative of a \(C^0\) source remainder. The radius velocity uses the full smoothed-min wall equation and the source's tangent-to-\(K_0\) version near inner mouths. Its physical order-\(j\) derivative has the scale conversion

\[
 v^{\rm rad}(x)=k^{-1}\widehat v^{\rm rad}(kx),\quad
 \|D_x^jv^{\rm rad}\|_\infty
 \le k^{j-1}\widehat C_jh^{2-2j}B_{\beta,1}. \tag{4.5}
\]

The \(\widehat C_j\) contain every derivative of the frozen cutoffs, including the extension fixing the current \(B_a\), and the already paid wall-gradient and corner-transversality denominators. \(C^{\rm rad}_{m,k}\) in (4.4) is the original finite majorant of the sum of these physical factors. It cannot be declared independent of those cutoffs or of \(k\).

Writing \(T_t=T_{u_h(t)}\), the exact source velocity is

\[
 v_{\rm src}(t)=
 [\partial_tT_t+DT_t\,v^{\rm rad}(t)]\circ T_t^{-1}. \tag{4.6}
\]

For example, an explicit expansion of the composition factor in (4.4) can be read from the following derivative bound. Let \(T_j=\sup_t\|D^jT_t\|\), \(I_j=\sup_t\|D^jT_t^{-1}\|\), \(P_j=\max_b\|D^j\partial_{u_b}T_u\|\), \(U_1=J_LF_{10}(h)\), and let \(V_j\) denote the right side of (4.5). Set

\[
 L_q^{\rm src}=\sqrt6\,U_1P_q+
        \sum_{i=0}^q{q\choose i}T_{i+1}V_{q-i}.
\]

Then the order-zero source norm is at most \(L_0^{\rm src}\), and its order-\(j\ge1\) derivative is at most

\[
 \sum_{\pi\in\mathcal P_j} L_{|\pi|}^{\rm src}
                         \prod_{C\in\pi}I_{|C|}. \tag{4.7}
\]

The finite \(\Pi_m\) bounds these products in the original source price. In dimensionless coordinates \(\widehat T_u(z)=kT_u(z/k)\), each derivative of \(T_u-I\) or \(\partial_uT_u\) of order \(j\) has the physical factor \(k^{j-1}\). Their fixed radial/angular profile derivatives remain in \(P_j,T_j\). The inherited \(\|DT_u^{-1}\|\le2\) starts the inverse recurrence. Thus neither the source prefix, its root motion, nor its physical scaling has disappeared from (1.8).

If the actual motion stops at source time \(t_s\le1\), its new cost is at most \((t_s-t_0)C_{{\rm src},m}\). If it reaches collar time \(\lambda_s\le a\), its new cost is at most \(\tfrac25C_{{\rm src},m}+\lambda_s\|W\|_{C^m}\). These are forward bounds for actual prefixes, not a claim that an arbitrary motion with that norm is safe.

## 5. Map derivatives, reach and transported corridors

For \(s\ge0\), define \(H_1(s)=e^{A_1s}\), and for \(j\ge2\) define the following finite triangular recursion:

\[
 H_j(s)=e^{A_1s}\int_0^s e^{-A_1u}
    \sum_{\substack{\pi\in\mathcal P_j\\|\pi|\ge2}}
       A_{|\pi|}\prod_{C\in\pi}H_{|C|}(u)\,du. \tag{5.1}
\]

Only orders smaller than \(j\) occur under the integral. Differentiating the ODE gives the term \(DW(\Xi)D^j\Xi\) and exactly the partition terms in (5.1). Applying the scalar integral inequality to their norms proves

\[
 \|D^j\Xi_{\pm s}\|_\infty\le H_j(s),\qquad
 \|\Xi_{\pm s}-I\|_\infty\le sA_0. \tag{5.2}
\]

The negative-time estimate uses the vector field (-W), whose derivative norms are the same. In particular both Lipschitz constants are at most \(L\) on the stated interval and

\[
 \|D^2\Xi_{\pm s}\|_\infty
 \le sA_2e^{2A_1s}\le aA_2e^{3K}=M. \tag{5.3}
\]

The harmless larger last bound also covers \(A_1=0\). Replacing the \(A_j\) by the source's pointwise derivative majorants and \(s\) by \(t-t_0\le2/5\) gives the same bounds for \(\Theta_t\). For its inverse use the time-reversed nonautonomous source flow; it has the same pointwise majorants. Derivatives of (1.5) are then bounded by the finite composition formula

\[
 \|D^j(FG)\|\le
 \sum_{\pi\in\mathcal P_j}\|D^{|\pi|}F\|
                                 \prod_{C\in\pi}\|D^{|C|}G\|. \tag{5.4}
\]

All maps and inverse maps have finite derivatives at every fixed order without requiring their full displacement to be small relative to \(r_0\).

Here is a self-contained reach argument. For a compact smooth hypersurface \(M_0\) of reach at least \(r_0\), its tangent balls of any radius \(r<r_0\), on both sides at \(x\in M_0\), have empty intersection with \(M_0\). Equivalently their centers \(x\pm r\nu(x)\) have \(x\) as nearest point. This follows from the defining injective normal tube: a different closest point, at distance at most \(r\), would give a second normal representation. Expanding the two squared-distance inequalities and letting \(r\uparrow r_0\) gives

\[
 |\nu(x)\cdot(y-x)|\le|y-x|^2/(2r_0),
 \qquad x,y\in M_0. \tag{5.5}
\]

Here a nearest point has a normal displacement because the first derivative of its squared distance along every wall tangent vanishes. The source provides the complete normal tube, so no unproved inference from a local curvature bound is used to obtain (5.5).

Let \(T\) be a global \(C^2\) diffeomorphism with \(\|DT\|\le L\), \(\|DT^{-1}\|\le L\), and \(\|D^2T\|\le M\). At \(X=Tx\), choose the image unit normal \(n'=DT(x)^{-T}\nu(x)/|DT(x)^{-T}\nu(x)|\). Taylor's integral formula and (5.5) give, for \(Y=Ty\),

\[
 |n'\cdot(Y-X)|\le\tfrac12(L/r_0+M)|y-x|^2
 \le\tfrac12L^2(L/r_0+M)|Y-X|^2. \tag{5.6}
\]

In the first inequality \(1/|DT^{-T}\nu|\le L\); in the second, the global inverse Lipschitz bound gives \(|y-x|\le L|Y-X|\).

Set \(r_c=[L^2(L/r_0+M)]^{-1}\). In fact (5.6) gives, for \(z=X+s n'\), \(|s|<r_c\), and \(Y\ne X\),

\[
 |z-Y|^2\ge s^2+(1-|s|/r_c)|Y-X|^2>s^2. \tag{5.7}
\]

Thus \(X\) is the unique closest point for every such normal displacement, and two different normal representations of length \(<r_c\) cannot meet. Every point at distance \(<r_c\) has some closest point by compactness; its displacement is normal, so the closest point is unique. Finally, letting \(Y\to X\) along a tangent direction in (5.6) bounds every principal curvature in absolute value by \(1/r_c\). The derivative of the normal-coordinate map is therefore nonsingular at every \(|s|<r_c\). It is an injective smooth normal tube on that whole range, as well as a unique-projection neighborhood. Apply this with \(T=\Xi_\lambda\) and \(M_0=\partial E_1\). This argument controls nonlocal self-approach as well as curvature; a curvature bound alone would not suffice.

For any sets \(A,B\), the inverse Lipschitz estimate gives

\[
 \operatorname{dist}(\Xi_\lambda A,\Xi_\lambda B)
 \ge L^{-1}\operatorname{dist}(A,B). \tag{5.8}
\]

If \(B(x,b)\subset G_{E_1}\), then \(B(\Xi_\lambda x,b/L)\subset G_{E_\lambda}\): otherwise the inverse image of a point in the latter ball would be outside the former ball while having distance less than \(b\) from \(x\). Apply this to the balls in each marked channel or compact fluid corridor. Lengths of transported curves are at most \(L\) times their original lengths. Finite chains of overlapping interior balls remain connected after applying the actual map; smaller Euclidean-ball covers can be chosen by compactness along the image curve. These are geometric corridor data, with no assertion about a field's size on them.

## 6. A finite complete normal-graph presentation

Use the common positive reach \(r_*\) from (1.7). Let \(V_0^{s},V_1^{s}\) be source suprema of \(|v_{\rm src}|\) and \(|Dv_{\rm src}|\), bounded by (1.3). A sufficient number of equal subdivisions is

\[
 N_s=1+\left\lceil64\max\{(2/5)V_0^{s}/r_*,(2/5)V_1^{s},1\}\right\rceil,
\]
\[
 N_c=1+\left\lceil64\max\{aA_0/r_*,aA_1,1\}\right\rceil. \tag{6.1}
\]

For each source or collar subinterval, write \(M\) for its starting complete wall and \(H_u\) for its relative subflow, initially identity. On every initial part of that interval,

\[
 \|H_u-I\|_\infty<r_*/64,\qquad
 \|DH_u-I\|_\infty<e^{1/64}-1<1/32. \tag{6.2}
\]

Let \(p_M\) be the nearest-point projection on the tube of radius \(r_*/2\), and \(n_M=\nu_M\circ p_M\). The reach bounds the principal curvatures by \(1/r_*\), as follows by letting \(y\to x\) in (5.5). Differentiating the normal-coordinate map gives

\[
 Dp_M(z)=(I+sS_M)^{-1}P_{T_{p_Mz}M},\qquad
 \|Dn_M(z)\|\le2/r_*,\qquad |s|<r_*/2, \tag{6.3}
\]

with \(s\) the signed normal distance. Along the straight segment from \(x\in M\) to \(H_u(x)\), all points remain in this tube by (6.2). Hence

\[
 |\nu_M(p_MH_ux)-\nu_M(x)|<1/32.
\]

For a unit \(\tau\in T_xM\), the tangential projection of \(DH_u\tau\) at \(p_MH_ux\) has norm at least

\[
 1-2\|DH_u-I\|-|\nu_M(p_MH_ux)-\nu_M(x)|>29/32.
\]

Multiplication by \((I+sS_M)^{-1}\) loses at most the factor (1+1/64). It follows that \(G_u=p_M\circ H_u|_M\) has invertible tangent derivative, with inverse norm less than (2).

To justify global, rather than just local, regraphing, fix \(q\in M\) and solve on \(M\)

\[
 \dot x(u)=-(D_xG_u)^{-1}\partial_uG_u(x(u)),\qquad x(0)=q. \tag{6.4}
\]

The right side is a smooth tangent field on the compact manifold \(M\), with the uniform inverse bound just proved. The local contraction construction in coordinate charts and finite continuation therefore gives a unique solution throughout the subinterval. Differentiating yields \(G_u(x(u))=q\). Conversely the same equation can be solved backward from any \(x\in M\) at time \(u\); it reaches a unique point at time zero. Consequently \(G_u\) is globally bijective, and its local inverse charts agree. Thus \(H_u(M)\) is a single-valued normal graph over the complete \(M\). This establishes the finite regraph claim without an unsupported local-to-global projection step.

Here are conservative sufficient derivative inputs for using those graphs at higher order. Fix any finite requested order \(m\). Retain complete source boundary atlas and inverse-atlas bounds through order (m+2), the source velocities through \(C^{m+2}\), and \(A_j\) through \(j=m+2\). These orders are sufficient rather than minimal. Equations (5.1)–(5.4) then supply the moving boundary charts through the needed orders. Normals are obtained by differentiating those charts and normalizing their cross product, whose nonvanishing lower bound follows from the inverse derivative bound. The map \((q,s)\mapsto q+s\nu_M(q)\), on a smaller finite tube atlas, consequently has fixed finite derivatives and an invertible first derivative with explicit chart and reach lower bounds. Its inverse derivatives, hence the projection and signed-distance derivatives, follow from the triangular identity

\[
 \|D^jG^{-1}\|\le\|DG^{-1}\|
 \sum_{\substack{\pi\in\mathcal P_j\\|\pi|\ge2}}
       \|D^{|\pi|}G\|\prod_{C\in\pi}\|D^{|C|}G^{-1}\|,
 \qquad j\ge2. \tag{6.5}
\]

The same identity, with the first inverse bound (2), applies to \(G_u^{-1}\) in (6.4), with the finite atlas transition factors included. Graph height is the signed distance of \(H_u(G_u^{-1}(q))\), so its derivatives are bounded by (5.4). Area, normal and reciprocal-area derivatives are treated in §7. All these inputs are finite by the source interface and the explicit collar recursions. The \(C^0,C^1\) tests in (6.2) prove only that a regraph exists; they are not advertised as higher-order bounds by themselves.

The total number of geometric segments is at most \(N_s+N_c\), or the corresponding smaller number for an actual prefix. One can add subdivisions without changing costs. At no point is the full motion required to remain in the initial microscopic graph ball.

## 7. Actual normals, physical densities and the cumulative map

Let \(F\) be any orientation-preserving smooth ambient map used above, \(M\) its complete reference wall, \(\nu\) its material normal, and \(A=DF\). Define

\[
 j_F=\det A>0,\quad a_F=|A^{-T}\nu|>0,
 \quad J_F=j_Fa_F.
\]

For oriented tangent vectors \(\tau_1,\tau_2\), the determinant identity

\[
 A\tau_1\times A\tau_2=\det(A)A^{-T}(\tau_1\times\tau_2)
\]

gives the exact physical formulas

\[
 \nu_{F(M)}\circ F=A^{-T}\nu/a_F,\qquad
 F^*(dS_{F(M)})=J_FdS_M. \tag{7.1}
\]

They apply at every hidden wall and rounded lip. Their inverse formulas are

\[
 \nu=\frac{A^T(\nu_{F(M)}\circ F)}{|A^T(\nu_{F(M)}\circ F)|},\qquad
 J_{F^{-1}}\circ F=J_F^{-1}. \tag{7.2}
\]

For a reference scalar surface density \(\rho\), its measure-preserving transport is

\[
 \rho_F\circ F=\rho/J_F,
 \qquad \int_{F(M)}\rho_F\,dS=\int_M\rho\,dS. \tag{7.3}
\]

It preserves any exact zero-mean condition. A pushforward vector \(F_*v=(DF\,v)\circ F^{-1}\), on the other hand, has scalar normal component

\[
 (F_*v\cdot\nu_{F(M)})\circ F=(v\cdot\nu)/a_F. \tag{7.4}
\]

Thus scalar normal transport and physical-area density transport have different factors.

For any smooth scalar function \(u\) on the new fluid, put \(\widetilde u=u\circ F\). If its complete wall trace is zero, its reference tangential gradient vanishes, and the ordinary gradient chain rule gives

\[
 (\partial_{\nu_{F(M)}}u)\circ F
       =a_F\partial_\nu\widetilde u. \tag{7.5}
\]

In particular this formula concerns the pullback of the **new actual field**, not the old field held fixed. If the trace is nonzero, with \(g=\widetilde u|_M\), the correct formula instead is

\[
 (\partial_{\nu_{F(M)}}u)\circ F
 =a_F\partial_\nu\widetilde u
  +\frac{A^{-T}\nu}{a_F}\cdot A^{-T}\nabla_Mg. \tag{7.6}
\]

No parallel-wall simplification is used for a general nonconstant graph.

At collar time \(\lambda\), the Jacobian relative to \(D_{\rm in}\) is

\[
 J_{F_\lambda}(x)
 =J_{\Xi_\lambda,\partial E_1}(\Theta_1x)
       J_{\Theta_1,\partial D_{\rm in}}(x). \tag{7.7}
\]

The first factor uses the actual normal of \(\partial E_1\). To verify the product, apply (7.1) twice, or substitute \(D(\Xi\Theta)=D\Xi(\Theta)D\Theta\) and cancel the intermediate normalization. Normal factors themselves obey \(a_{\Xi\Theta}=(a_\Xi\circ\Theta)a_\Theta\) with these respective normals. Inverse physical factors are the reciprocal of (7.7) evaluated at \(F_\lambda^{-1}\).

Let \(K_{\rm tot}=\int_{t_0}^1\|Dv_{\rm src}(t)\|_\infty dt+aA_1\). Singular values of the cumulative derivative lie in \([e^{-K_{\rm tot}},e^{K_{\rm tot}}]\). Hence

\[
 e^{-K_{\rm tot}}\le a_{F_\lambda}\le e^{K_{\rm tot}},\qquad
 e^{-2K_{\rm tot}}\le J_{F_\lambda}\le e^{2K_{\rm tot}}. \tag{7.8}
\]

The second estimate follows by restricting the linear map to its two-dimensional tangent plane and bounding its area distortion by the product of its extreme singular values. Map derivatives through order (m+1), and reference wall derivatives through the orders specified in §6, bound the \(C^m\) derivatives of \(a_F,J_F,\nu_F\circ F\). Their reciprocals have finite explicit derivative bounds: for a positive scalar \(J\), start from \(1/\inf J\) and differentiate \(J\cdot J^{-1}=1\), isolating the highest derivative of \(J^{-1}\). All remaining terms are products of lower reciprocal derivatives and derivatives of \(J\), divided by \(J\). The same argument applies to normalization by \(a_F\). These computations price geometry and transported prescribed densities; derivatives of an actual field still require its own estimates.

If \(F_{\rm hist}\) is the previously accumulated map to \(D_{\rm in}\), the new full map is \(F_\lambda F_{\rm hist}\), and its surface factor is \((J_{F_\lambda}\circ F_{\rm hist})J_{F_{\rm hist}}\). Its cost ledger is the old ledger plus (1.8) or its stopped-prefix version. This retains W1/W2/W4 debits and densities, even when a local chart is based at \(E_1\).

## 8. Correct general compensation formula and its price

This section is a conditional kinematic formula only. Let \(Y_\lambda\) be any given smooth ambient family with \(Y_0=I\), and write \(v_Y=\partial_\lambda Y_\lambda\circ Y_\lambda^{-1}\). Suppose a later construction proposes the actual map

\[
 \Psi_\lambda=\Xi_\lambda Y_\lambda,
 \qquad F^{\rm comp}_\lambda=\Psi_\lambda\Theta_1.
\]

Differentiating the composition and then evaluating at its inverse gives exactly

\[
 v_{\rm total}=W+(\Xi_\lambda)_*v_Y
 =W+[D\Xi_\lambda\,v_Y]\circ\Xi_\lambda^{-1}. \tag{8.1}
\]

This formula holds without commutation, disjoint support, or small compensation amplitude. It does not establish any of those hypotheses.

Set \(H_j=H_j(a)\) from (5.1), and let \(I_j=H_j(a)\) bound the inverse derivatives as well. Put \(V_j(\lambda)=\|D^jv_Y(\lambda)\|_\infty\). The product rule gives

\[
 \|D^r(D\Xi_\lambda v_Y)\|_\infty
 \le\sum_{i=0}^r{r\choose i}H_{i+1}V_{r-i}(\lambda).
\]

After composition with \(\Xi_\lambda^{-1}\), order \(j\ge1\) is bounded by

\[
 \sum_{\pi\in\mathcal P_j}
 \left[\sum_{i=0}^{|\pi|}{|\pi|\choose i}
             H_{i+1}V_{|\pi|-i}(\lambda)\right]
 \prod_{C\in\pi}I_{|C|}, \tag{8.2}
\]

and order zero is at most \(H_1V_0\). Thus, in the derivative sum norm, the explicit factor

\[
 P_m=H_1+
 \sum_{j=1}^m\sum_{\pi\in\mathcal P_j}
 \left[\sum_{i=0}^{|\pi|}{|\pi|\choose i}H_{i+1}\right]
 \prod_{C\in\pi}I_{|C|} \tag{8.3}
\]

bounds the pushforward \(C^m\) operator. Include the fixed norm-comparison factors if the recorded physical norm differs. Forward derivatives through (m+1) and inverse derivatives through \(m\) are necessary inputs to this bound. The extra price, up to an actual time \(\lambda_s\), is at most

\[
 \tfrac25C_{{\rm src},m}+\lambda_s\|W\|_{C^m}
           +P_m\int_0^{\lambda_s}\|v_Y(u)\|_{C^m}\,du, \tag{8.4}
\]

with those norm factors understood. The actual debit is the integral of the norm of the sum in (8.1); (8.4) is an upper bound by the triangle inequality, not an equality. The new physical area uses the additional composition factor \(J_Y\), and the inverse is \(\Theta_1^{-1}Y_\lambda^{-1}\Xi_{-\lambda}\).

No \(Y_\lambda\) is constructed here. Its same-root existence, range, full complement and control inverses, preservation of nesting, and effects on loading, Gram, lifts, background and moments remain obligations of any compensation argument. Six original root controls are not additional free response controls.

## 9. Interface at a future actual stop

The following geometry can be passed to a consumer at **any actual point of this prescribed uncompensated path**, with no assumption that a half-residual point has been reached:

- the exact cumulative map and inverse, all historical composition factors, and the actual prefix costs;
- complete material/wall/own-fluid/shell topology, positive gap, positive complete reach and transported positive channel/corridor clearances;
- finite complete atlases and regraphs, all requested fixed finite map and inverse derivatives, actual geometric normals, positive physical surface densities and their reciprocal bounds;
- fixed physical moment supports on the collar leg, the exact radial flow through rounded mouths, and unchanged ambient coordinates outside \(\lvert x\rvert<44/k\).

The identity of the maps near the observation annuli says nothing about equality of the fields there. The same \(k\), incident plane, full far field, and observation norms remain the physical ones.

The following are separate field-dependent or control-dependent tasks and are **not** consequences of this proposition: a useful-amplitude estimate for the actual paired response; complete operator inverse prices over the consumed interval; actual \(q\)-zero transversality, nonzero supports and reciprocal \(q\) charts; solvability and range of any compensating root; separate outgoing45/incoming56 consumer bounds; the actual strong \(Y_2\) numerator and its normalization by the positive stopped residual; optical/control/propagation/smoothing constants; and one executable finite successor step including its mixed and remainder terms. Geometry alone supplies neither an inverse on the chosen moment complement nor a guarantee that an old \(q\)-chart remains useful.

If a later argument proves continuity of the actual fixed-\(B_a\) residual and reaches its half-level, its first such level on the entire source-plus-collar path inherits the geometry and prices stated here at that actual point. This conditional inheritance does not assert the existence of that level or endpoint reentry. The only open support assertions relevant to simplifying the formulas are (3.3) for whole-lip plateau transport and a quantitative bound on the full ambient control-cutoff support if commutation is desired; neither is needed for the uncompensated geometric proposition proved above.
