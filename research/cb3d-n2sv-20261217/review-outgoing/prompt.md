Run_id: 20261217T054920Z_47451911883f. Statement: Fix $k>0$ and a unit direction $d=e_z$ in oriented coordinates in $\mathbb R^3$. Each material D considered is a bounded nonempty connected open set with compact connected embedded one-sided full $C^\infty$ boundary, connected exterior, invariant under rotations about one fixed line parallel to d, meeting this line in its open material. We impose the full sound-soft Dirichlet condition and the three-dimensional outgoing Sommerfeld condition for the scattered wave. With material-outward $\nu=(a,b)$ in $(\rho,z)$, $\tau=(-b,a)$, prime along $\tau$, $H=\mathrm{div}_\Gamma\nu$, write $\Lambda=X+iR$ for the axial outgoing Dirichlet-to-material-normal map, separated on real data. On smooth real axial functions write
\[
 K=kI+R b,\qquad L=X b+H b-a\partial_\tau,\qquad C=K^{-1}L,
\]
with b acting by multiplication. Then K is invertible on real axial boundary $L^2$, and its inverse preserves smoothness. The complex kernel of $L+iK$ on smooth axial functions is the complex span of the actual normal derivative of the total field for exactly $p(x)=e^{ikd\cdot x}$. Furthermore $P=K^{-1}R$ is self-adjoint and strictly positive in quadratic form on this $L^2$, and $C P+P C^*=0$ on smooth real data, with stars denoting real $L^2$ adjoints on these tests.

Let A and B be any two such coaxial materials with $\overline A\subset B$, $\lambda_1^{\rm ax}<\lambda_2^{\rm ax}=\lambda_3^{\rm ax}=k^2<\lambda_4^{\rm ax}$ for the shell $\Omega=B\setminus\overline A$ in the axial Dirichlet sector. Let E be the full real eigenspace there at $k^2$. For $D=A,B$ use the material normal trace derivative $\gamma_D:E\to L^2(\partial D)$ from the shell and define
\[
 J_D=(\gamma_D^*\gamma_D)^{-1}\gamma_D^* C_D\gamma_D,\qquad
 \mathcal E_D=C_D\gamma_D-\gamma_D J_D .
\]
Equality of the two complete complex far fields for the same prescribed coefficient-one p is equivalent to $\mathcal E_B=0$ as a full function-valued map and $J_B^2=-I$. These conditions also imply $\mathcal E_A=0$ and $J_A=J_B$. The equivalence makes no assertion that the conditions are attained or impossible.. Proof:
# A real exterior operator test for the prescribed incident plane

All conventions are those of the theorem at the end. We suppress D on a single body, put $\Gamma=\partial D$, and write $G=\mathbb R^3\setminus\overline D$. Operators defined on real functions are extended complex linearly where needed. In particular the two parts of $\Lambda$ are defined first on real data. Write $V_h$ for the exterior outgoing Dirichlet solution with trace h and denote its far amplitude in $e^{ikr}/r$ units by $f_h$ (thus multiply this amplitude by $4\pi$ for the far-field convention of the question). Put $\mu=\omega\cdot d$.

We use the classical exterior Dirichlet theory: on a bounded smooth obstacle with connected exterior, at real positive k each smooth boundary function has a unique outgoing exterior Helmholtz solution smooth up to the boundary, continuously depending on the data in smooth norms on compact sets up to the wall. The far expansion has smooth angular coefficients, is differentiable with the corresponding outgoing asymptotics, and vanishing far field implies the outgoing solution vanishes by Rellich and continuation. The expansion, including derivatives, also follows by Green representation on a large sphere. These statements apply throughout with the given connected exteriors, at the fixed k, independently of interior eigenvalues.

# Lemma 1. Radiation and an invertible real operator

## statement

For every real smooth axial h one has
\[
 \int_\Gamma h R h\,dS=k\int_{\mathbb S^2}|f_h|^2\,d\omega,\qquad
 \int_\Gamma b(R h)^2\,dS=k^2\int_{\mathbb S^2}\mu |f_h|^2\,d\omega .
\]
The operator R has a smooth real symmetric kernel in the sense of restriction of a smooth wall operator to axial functions. The form
\[
 k\langle h,Rh\rangle+\langle Rh,bRh\rangle
\]
is strictly positive on all nonzero real axial $L^2$ data. K is invertible there with smoothness-preserving inverse.

## proof

The bilinear second Green identity on the exterior between two outgoing solutions gives symmetry of $\Lambda$ for the bilinear pairing since the outer-sphere term tends to zero. Hence X and R are symmetric on smooth real functions. For a solution and its conjugate the imaginary flux on the sphere is $k\int |f_h|^2$. The integration normal on the wall is $-\nu$, proving the first identity.

For real h set $t=\Im V_h$. On the wall $t=0,\ \partial_\nu t=Rh,\ \partial_z t=bRh$. Both t and $\partial_z t$ solve the real Helmholtz equation. In the bracket $t\partial_n\partial_z t-\partial_z t\,\partial_n t$ the inner boundary term is $+b(Rh)^2$. With $A=e^{ikr} f_h(\omega)$ the leading terms of $t,\partial_r t,\partial_z t,\partial_r\partial_z t$ on the sphere are respectively
\[
 r^{-1}\Im A,\quad kr^{-1}\Re A,\quad
 k\mu r^{-1}\Re A,\quad -k^2\mu r^{-1}\Im A,
\]
each with uniform error $O(r^{-2})$. The remote bracket tends after integration to $-k^2\int\mu|f_h|^2$. This proves the second identity without requiring t itself to be outgoing.

For clarity, the far map $\mathcal F:h\mapsto f_h$ has a smooth kernel on sphere times wall. Indeed the exterior Green representation, using $\Phi_k(x-y)=e^{ik|x-y|}/(4\pi|x-y|)$, gives $4\pi f_h(\omega)$ as the integral of $h\partial_\nu e^{-ik\omega\cdot y}-e^{-ik\omega\cdot y}\Lambda h$ on the wall. Here use the full boundary maps before restricting to axial data. Bilinear symmetry moves $\Lambda$ onto the plane trace, giving a jointly smooth kernel by continuity of the solution operator. Polarization of the first identity, valid also before axial restriction, yields R as the real part of $k\mathcal F^*\mathcal F$ on real functions. This proves the smoothing statement and the two identities extend by continuity to $L^2$.

There is no nonzero $L^2$ datum in the kernel of this extended far map. One way to see the trace issue rigorously is by transposition. If smooth data $h_j\to h$ in $L^2$, then at each compact subset of G the exterior representation with the bilinear move just used (now applied to $\Phi_k(x-y)$) gives a smooth limit V with convergence of all derivatives there. It is outgoing by representation on a fixed surrounding sphere and has far amplitude $\mathcal F h$. If this is zero, $V=0$ throughout G. For every smooth compactly supported test $\psi$ on the closure of G with zero trace, we need
\[
 \int_G V_{h_j}(\Delta+k^2)\psi\ \longrightarrow\ 0 .
\]
Here are the required bounds. The solutions are bounded in $L^2$ of every fixed bounded portion of the exterior by $C\|h_j\|_{L^2(\Gamma)}$. For a smooth volume test f supported in that portion inside G, solve $(\Delta+k^2)w=f$ with zero boundary and outgoing condition. A particular solution is $-\Phi_k*f$ after zero extension. It is bounded in local $H^2$ by $C\|f\|_2$ by the locally integrable kernel on bounded regions and interior elliptic estimates. The trace is bounded in $H^{3/2}$. Correct by the outgoing homogeneous solution for its negative trace, bounded in $H^2$ near the wall by the smooth-boundary exterior Dirichlet estimate $H^{3/2}(\Gamma)\to H^2_{\rm loc}(\overline G)$. Equivalently this estimate follows by the bounded-domain Dirichlet estimate between the wall and a fixed sphere, where the representation gives all needed data on the sphere, with a compact $L^2$ error removed by uniqueness and compactness. Thus $\|\partial_\nu w\|_{L^2(\Gamma)}\le C\|f\|_2$. Bilinear Green pairing with $V_{h_j}$ has vanishing remote term and gives the bound by duality. This bound and interior convergence give weak convergence to zero on bounded portions by density of interior tests. The displayed limit follows. The same Green identity with $\psi$ identifies it with $-\int_\Gamma h\,\partial_\nu\psi$. All smooth normal derivatives are attainable by a signed distance cutoff in a collar. Hence $h=0$.

It follows that
\[
 k\langle h,Rh\rangle+\langle Rh,bRh\rangle
    =k^2\int_{\mathbb S^2}(1+\mu)|f_h|^2>0\qquad(h\ne0).
\]
The weight is strictly positive almost everywhere. A vector in the kernel of K would satisfy $R(br)=-kr$. Taking $h=br$ makes the left side zero. Hence $br=0$, then $r=0$. Since R is compact on the real axial $L^2$, the Fredholm alternative proves invertibility. The equation $kr=f-R(br)$ shows that $K^{-1}$ preserves smoothness. Its adjoint inverse does as well, by the same argument with $bR$. No uniform lower bound for the positive quadratic form is invoked.

# Lemma 2. The direction selected by the complete equation

## statement

A smooth axial complex q solves $(L+iK)q=0$ if and only if it is a complex multiple of the actual material normal derivative for the prescribed incident plane $p=e^{ikz}$. For any such solution the outgoing single layer $S^+q$ equals $cp$ in the material, where $c=0$ only for $q=0$.

## proof

Let U be the physical total, with $q=\partial_\nu U$. On the wall $\nabla U=\nu q$. The normal form of the Laplacian gives $\nabla^2 U(\nu,\nu)=-Hq$, and tangential differentiation of q gives $\nabla^2 U(\nu,\tau)=q'$. Since $d=b\nu+a\tau$, the function $Z=(\partial_z-ik)U$ has trace $bq$ and normal derivative $-Hbq+a q'-ikq$. It is outgoing precisely by annihilation of the incident plane and differentiation of the outgoing part. Therefore
\[
 \Lambda(bq)=-Hbq+a q'-ikq,\qquad (L+iK)q=0.
\]
These formulas use no division by b. The vector $a\tau=\nabla_\Gamma z$ is smooth, including at the poles, where it vanishes. For the opposite plane the annihilating derivative has $+ik$ in place of $-ik$ and the real operator in the imaginary part becomes $Rb-kI$. This distinction is essential.

Conversely solve the outgoing exterior problem for $Z=V_{bq}$, where q satisfies the full complex equation. Its extension by zero to the material satisfies
\[
 (\Delta+k^2)Z^0=(\partial_z-ik)(q\,dS_\Gamma).
\]
Indeed on a smooth compact test $\psi$ the left hand side gives the wall integral of $-bq\,\partial_\nu\psi+(-Hbq+a q'-ikq)\psi$. On the right hand side integrate the tangential term $-q\nabla_\Gamma z\cdot\nabla_\Gamma\psi$ by parts and use $\Delta_\Gamma z=-Hb$ on the full closed wall. This identity follows from taking the tangential divergence of $d-b\nu$. There are no endpoint terms and the formula is valid for nonaxial tests.

Let $S^+q(x)=\int_\Gamma\Phi_k(x-y)q(y)\,dS_y$. Its Helmholtz source is $-q\,dS_\Gamma$. Thus $Z^0+(\partial_z-ik)S^+q$ is an entire distributional Helmholtz solution, smooth by elliptic regularity and outgoing at infinity. By the imaginary flux on a sphere and Rellich it vanishes. Inside D, $T=e^{-ikz}S^+q$ then satisfies $\partial_zT=0$ and, off the axis, $T_{\rho\rho}+\rho^{-1}T_\rho=0$ by axisymmetry. Locally the radial solutions there are constants plus multiples of $\log\rho$. In a ball about a point on the axis in the open material, independence of z and smoothness force the logarithmic coefficient to vanish. Thus $S^+q=cp$ in this ball and by analytic continuation throughout the connected D. No connectedness of horizontal slices was used.

The single layer has continuous trace and its exterior minus interior normal derivative in the material normal is $-q$. These usual jump identities for smooth densities also follow by continuity of the weakly singular integral, smooth Dirichlet regularity on either side and the distributional source above. In particular $cp-S^+q$ in G has zero trace and normal derivative q. If $c=0$, exterior outgoing uniqueness forces that field, and hence q, to vanish. For $c\ne0$ divide by c and use exterior uniqueness. The actual physical pressure is nonzero as a function, since otherwise zero Cauchy data would force a vanishing total, incompatible with its prescribed nondecaying plane. This proves the kernel assertion even at interior resonances.

# Lemma 3. Translation identity and the positive form

## statement

On smooth real axial data,
\[
 L^*=b X+a\partial_\tau,\qquad LR+RL^*=0,\qquad KR=RK^*,
 \qquad P=P^*>0,\qquad CP+PC^*=0 .
\]
Strict positivity of P holds on real axial $L^2$ in quadratic form.

## proof

The adjoint of $a\partial_\tau$ on smooth axial functions is $-a\partial_\tau+Hb$ by the closed-surface divergence formula above. With symmetry of X this gives $L^*$. The real inner products are the physical ones, reducing to $2\pi\rho\,ds$ on the meridian. For real smooth h let $V=V_h$. The derivative $\partial_z V$ is outgoing with trace $b\Lambda h+a h'$. Its normal derivative off the poles is
\[
 b(-H\Lambda h-\Delta_\Gamma h-k^2h)
 + a\big((\Lambda h)'-\kappa h'\big),
\]
where $\partial_\tau\nu=\kappa\tau$ on the meridian. This follows by the normal form of the Laplacian and the mixed Hessian formula for nonzero trace. Take imaginary parts after applying $\Lambda$ to the trace:
\[
 X(bRh)+R(bXh+a h')=-HbRh+a(Rh)' .
\]
All imaginary terms extend smoothly over the poles. This is $LR+RL^*=0$.

Direct multiplication gives $KR=RK^*$ and thus $P=K^{-1}R=R K^{-*}$. For $h=K^*y\ne0$,
\[
 \langle h,Ph\rangle=\langle K^*y,Ry\rangle
       =k\langle y,Ry\rangle+\langle Ry,bRy\rangle>0
\]
by Lemma 1. Finally $CP+PC^*=K^{-1}(LR+RL^*)K^{-*}$ on smooth data. Here stars of unbounded operators on smooth test functions are given by the integration formulas with smooth images, so the test functions are indeed in the adjoint domains. No inverse of the smoothing operator P on physical pressures is used.

# Lemma 4. Common real structure and reconstruction

## statement

For the shell in the final theorem both $\gamma_D$ are injective, equality of far fields forces the same J on E on both walls and both full residuals vanish. Conversely the outer residual and square condition in the theorem suffice.

## proof

The shell is connected. To recall the topology, each smooth connected invariant wall meeting the axis has horizontal tangent at an axis point by rotation invariance, hence a local graph in z over a horizontal disk. Its closed meridian is the continuous image of the wall by $(\rho,z)$ and is a connected compact one-manifold with boundary, with half charts precisely at the axis. It meets the axis since the material does and is bounded. Thus it is an arc with two endpoints and the material occupies the axis interval between them. Completing each arc by that interval bounds its material side in the half-plane. Strict nesting leaves one Jordan disk of positive-radius fluid between the two arcs joined by the two free axis segments. Rotation gives the connected shell. An axial shell eigenfunction satisfies the full weak equation by rotational averaging, and is smooth to the walls. If its material normal derivative vanishes on either wall, zero extension across that wall solves Helmholtz locally by both zero Cauchy traces. Analytic continuation gives zero in the shell. Thus $\gamma_D$ is injective and $\gamma_D^*\gamma_D$ is invertible on E.

For equal far fields the totals agree in $G_B$ by Rellich and continuation, so $u=U_A|_\Omega$ is a shell eigenfunction with the same material derivatives as the physical totals at both walls. Its real and imaginary parts are independent: a vanishing projection in the shell would extend throughout $G_A$, contradicting the nondecaying sinusoidal plane projection on a remote axial ray. By the assumed exact spectrum these two components span E. Define $J(\Re u)=\Im u$, $J(\Im u)=-\Re u$. Writing $q_D=h+ig$, Lemmas 1–2 give $Lh=Kg,\ Lg=-Kh$ and hence $Ch=g,\ Cg=-h$. This gives $C_D\gamma_D=\gamma_D J$ on the full space. Applying the left inverse gives exactly $J_D=J$, both residuals zero and $J^2=-I$.

Conversely take $\mathcal E_B=0,\ J_B^2=-I$ and $0\ne v\in E$. Write $w=v+iJ_Bv$, $q=\gamma_B w$. Injectivity gives $q\ne0$. The two hypotheses yield $C_B\gamma_Bv=\gamma_BJ_Bv$ and $C_B\gamma_BJ_Bv=-\gamma_B v$ as actual smooth functions. The residual equality in $L^2$ implies equality everywhere by continuity. Thus $(L_B+iK_B)q=0$. By Lemma 2 the exterior total $cp-S_B^+q$ has $c\ne0$, zero trace and normal derivative q at B. Join this function to w in the entire shell. The common value is zero and the normal derivatives along the same material normal agree. Hence the piecewise field is a weak Helmholtz solution across the outer wall by cancellation of the two boundary terms, smooth there by elliptic regularity. It vanishes on the full inner wall. Divide the joined field and the outer total by c. Both now have incident plane exactly p and three-dimensional outgoing scattered parts, and exterior uniqueness identifies them with the physical totals for A and B. They agree in $G_B$ and have identical complex far fields. The already proved implication yields the inner conditions and the common J. No invertibility of an interior layer trace operator was used.

# Theorem. Complete axial outgoing test for the unit plane

## statement
Fix $k>0$ and a unit direction $d=e_z$ in oriented coordinates in $\mathbb R^3$. Each material D considered is a bounded nonempty connected open set with compact connected embedded one-sided full $C^\infty$ boundary, connected exterior, invariant under rotations about one fixed line parallel to d, meeting this line in its open material. We impose the full sound-soft Dirichlet condition and the three-dimensional outgoing Sommerfeld condition for the scattered wave. With material-outward $\nu=(a,b)$ in $(\rho,z)$, $\tau=(-b,a)$, prime along $\tau$, $H=\mathrm{div}_\Gamma\nu$, write $\Lambda=X+iR$ for the axial outgoing Dirichlet-to-material-normal map, separated on real data. On smooth real axial functions write
\[
 K=kI+R b,\qquad L=X b+H b-a\partial_\tau,\qquad C=K^{-1}L,
\]
with b acting by multiplication. Then K is invertible on real axial boundary $L^2$, and its inverse preserves smoothness. The complex kernel of $L+iK$ on smooth axial functions is the complex span of the actual normal derivative of the total field for exactly $p(x)=e^{ikd\cdot x}$. Furthermore $P=K^{-1}R$ is self-adjoint and strictly positive in quadratic form on this $L^2$, and $C P+P C^*=0$ on smooth real data, with stars denoting real $L^2$ adjoints on these tests.

Let A and B be any two such coaxial materials with $\overline A\subset B$, $\lambda_1^{\rm ax}<\lambda_2^{\rm ax}=\lambda_3^{\rm ax}=k^2<\lambda_4^{\rm ax}$ for the shell $\Omega=B\setminus\overline A$ in the axial Dirichlet sector. Let E be the full real eigenspace there at $k^2$. For $D=A,B$ use the material normal trace derivative $\gamma_D:E\to L^2(\partial D)$ from the shell and define
\[
 J_D=(\gamma_D^*\gamma_D)^{-1}\gamma_D^* C_D\gamma_D,\qquad
 \mathcal E_D=C_D\gamma_D-\gamma_D J_D .
\]
Equality of the two complete complex far fields for the same prescribed coefficient-one p is equivalent to $\mathcal E_B=0$ as a full function-valued map and $J_B^2=-I$. These conditions also imply $\mathcal E_A=0$ and $J_A=J_B$. The equivalence makes no assertion that the conditions are attained or impossible.

## proof

Lemmas 1–3 establish the claimed single-body operator facts and Lemma 4 proves both directions in the stated spectral position. The inner consistency follows from the complete outer conditions. It is not an extra independent condition once those hold. The same is true of the transverse identity: for a reconstructed physical total $(\partial_{x_1}+i\partial_{x_2})U=e^{i\varphi}U_\rho$ is outgoing because it kills the plane, and the wall Hessian formula in Lemma 2 gives the order-one outgoing derivative $\Lambda_1(aq)=-Ha q-bq'$ after removal of $e^{i\varphi}$. Cartesian differentiation gives regularity on the axis. This transverse derivation also kills the opposite plane, whereas Lemma 2 uses the specified sign of the axial derivative. The theorem does not rule out the simultaneous conditions or exhibit a shell satisfying them.


Use AGENTS.md to verify the above proof for the statement.