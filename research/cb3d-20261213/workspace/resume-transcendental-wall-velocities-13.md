# Both wall velocities are transcendental in the meridian angle

For every integer \(D\ge1\), the finite distributions at one propagation direction in [the construction with two sound-soft walls](./resume-single-direction-jet-12.md) can be chosen so that **neither complete wall is contained in any real Cartesian algebraic surface of degree at most \(D\)**. In particular both walls are nonspherical when \(D\ge2\). The same conclusion holds for the affine-incidence family of the corrected C095 section and for sufficiently close perturbations of its inputs with their two real controls. For every fixed \(D\), all sufficiently large jet truncations admit the conclusion with exact zero controls. The conclusion for varying \(D\) concerns possibly different pairs.

The argument uses the uniform first physical shape step and its quadratic remainder established in Module K, §§2, 3 and 5, and the local-input continuity in Module L, of historical Git blob **aad2488611d5e0b451474284eecbd49bc3db2687**. The full radial formulas, bounded high-row inverse and the superfactorial estimate for its first-field solution are in blob **4378530e017f8df8e0ded43b02977083837fb541** of the same local bare repository. All claims about the physical nonlinear section below are conditional on those historical results. The phase argument and the algebraic-degree conclusion are proved here.

## The actual first-order wall equation

Use \(k=1,d=e_3\), the seed radii \(a,b\), parameter \(\lambda=(u,\chi)\), and \(\zeta=u+i/10\) of the finite-jet construction. Let \(H_\ell=j_\ell+i y_\ell\), \(E_\ell=H_\ell(b)/H_\ell(a)\), and let \(E\) denote multiplication by \(E_\ell\) on Legendre coefficients. The phase-normalized radial derivatives on the two seed spheres have the forms

\[
 \gamma A,\quad B,\qquad
 A=1+\zeta P_3,\qquad B=\alpha+\beta\zeta P_3
\]

with real nonzero \(\alpha,\beta,\gamma\). The incident perturbation \(q_\lambda=(1-t)q_0+t p\) has first boundary mismatch

\[
 f=\sum_{\ell\ge0}i^\ell d_\ell P_\ell,\qquad
 d_\ell=(2\ell+1)[j_\ell(b)-E_\ell j_\ell(a)] .
\]

Write \(h_a,h_b\) for the real normal velocities of the two actual walls, with respect to the outward radial coordinates at the seed. Subtracting the outgoing propagation of the inner trace from the outer trace yields

\[
 \gamma E(Ah_a)-Bh_b=e^{-i\chi} f+D_\lambda .                 \tag{1}
\]

Here \(D_\lambda\) is a polynomial of degree at most two. It accounts for the two entire first-order corrections, of degrees one and two, at parameters where the real controls do not vanish. The term \(-q_0\) has zero mismatch. The sign convention in (1) follows from the inner Dirichlet shape derivative \(-\gamma A h_a\) and the outer derivative \(-B h_b\). The velocity functions depend continuously on \(\lambda\), and the actual radial graphs for the affine input before control removal have

\[
 r_{R,t,\lambda}(\mu)=R+t h_R(\lambda;\mu)+O(t^2),\qquad
 R\in\{a,b\},\quad \mu=x_3/|x| .                               \tag{2}
\]

The remainder is uniform on the compact parameter cylinder in the uniform norm on \([-1,1]\). In the historical meridian coordinates the first projected inverse differs from the base inverse by \(O(t)\), its forcing is \(t\) times its base forcing plus \(O(t^2)\), the next residual is \(O(t^2)\), and the remaining geometry increments sum to \(O(t^2)\). On a sphere the normal component is the radial variation. Passing to radial graphs changes the first tangential coordinate variation only in the quadratic remainder, since the base radius is constant.

## The high angular degrees on both walls

As \(\ell\to\infty\), at fixed positive radius \(s\),

\[
 j_\ell(s)\sim\frac{s^\ell}{(2\ell+1)!!},\qquad
 y_\ell(s)\sim-\frac{(2\ell-1)!!}{s^{\ell+1}},\qquad
 E_\ell\sim(a/b)^{\ell+1}.
\]

Consequently the sequences \(s_\ell=d_\ell\) and \(s_\ell=d_\ell/E_\ell\) each satisfy

\[
 s_\ell\sim C\,\frac{K^\ell}{(2\ell-1)!!},\qquad
 (C,K)=(1,b)\ \text{or}\ (b/a,b^2/a),
                                                                    \tag{3}
\]

respectively, with positive real leading terms. In particular \(s_{\ell+1}/s_\ell\to0\) and \(\arg s_\ell\to0\) modulo \(2\pi\). No summability issue arises in applying \(E^{-1}\) to \(f\) coefficientwise.

Let \(G=\sum i^\ell s_\ell P_\ell\), where (3) holds, and let \(c_0,c_3\) be complex constants with \(c_3\ne0\). In the Legendre coefficient of \((c_0+c_3P_3)e^{-i\chi}G\) at degree \(n\), the term coming from \(\ell=n-3\) is

\[
 c_3e^{-i\chi}i^{n-3}s_{n-3}
 \frac{5(n-2)(n-1)n}{2(2n-5)(2n-3)(2n-1)} .
\]

The real fraction tends to \(5/16\). The remaining terms come from \(n-1,n,n+1,n+3\) with bounded multipliers and by (3) are \(o(|s_{n-3}|)\). Dividing by the positive real leading equivalent of \(s_{n-3}\) and restricting \(n\) modulo four gives the four limits \((5/16)c_3e^{-i\chi}i^j\), \(0\le j<4\). At least one has nonzero imaginary part. Hence

\[
 \Im[(c_0+c_3P_3)e^{-i\chi}G]
 \quad\text{is not a polynomial in }\mu .                       \tag{4}
\]

If \(h_a\) were polynomial, \(E(Ah_a)\) would be polynomial. Multiply (1) by \(\overline B=\alpha+\beta\bar\zeta P_3\) on the real interval. The term \(|B|^2h_b\) is real, so \(\Im(\overline B e^{-i\chi}f)\) would be polynomial, contrary to (4) for \(s_\ell=d_\ell\). If \(h_b\) were polynomial, apply \(E^{-1}\) to (1) and multiply by \(\overline A=1+\bar\zeta P_3\). The term \(\gamma|A|^2h_a\) is real and \(E^{-1}(Bh_b+D_\lambda)\) would be polynomial. This contradicts (4) for \(s_\ell=d_\ell/E_\ell\). Both velocities therefore have infinitely many nonzero Legendre degrees for every \(\lambda\).

Both velocities are entire functions of the complex variable \(\mu\). For the inner velocity the archived high-row estimate is \(|(h_a)_\ell|\le C70^\ell/(2\ell-1)!!\) for the two real forcing columns of \(e^{-i\chi}f\). The finite controls add no forcing above the first two projected rows, so exactly the same high-row solution and estimate apply before control removal. The Legendre recurrence gives locally uniform convergence on \(\mathbb C\). The numerator \(N=\gamma E(Ah_a)-e^{-i\chi} f-D_\lambda\) is also entire by the same estimate and (3). Since \(h_b=N/B\) is real on the real interval, \(N B^\#=N^\# B\) holds identically, where \(g^\#(\mu)=\overline{g(\bar\mu)}\). The polynomials \(B,B^\#\) have no common root because their difference forces \(P_3=0\) at such a root and \(B=\alpha\ne0\) there. Every zero of \(B\) is therefore canceled in \(N\) with its full multiplicity. Thus \(h_b\) is entire as well.

An entire function algebraic over \(\mathbb C(\mu)\) is polynomial. To check this, write a polynomial relation with leading coefficient \(a_m(\mu)\ne0\). Outside a sufficiently large disk the Cauchy bound for roots gives \(|h(\mu)|\le1+\max_{j<m}|a_j(\mu)/a_m(\mu)|\le C(1+|\mu|)^N\). The Cauchy estimates for the Taylor coefficients then give a polynomial. By (4) both \(h_a\) and \(h_b\) are transcendental over \(\mathbb C(\mu)\).

## Excluding bounded algebraic degree on each actual wall

Suppose for a fixed \(D\) a sequence \(t_i\to0\), \(t_i>0\), and parameters \(\lambda_i\) produces an affine-input wall contained in the zero set of a nonzero Cartesian polynomial of degree at most \(D\). After taking a subsequence choose one of the two fixed values \(R=a,b\), and \(\lambda_i\to\lambda_*\). Write the selected radial graphs as \(r_i=R+t_i H_i(\mu)\). By (2), \(H_i\to h_R(\lambda_*;\cdot)\) uniformly on the real interval.

Take real defining polynomials \(p_i\) and average \(p_i(x)^2\) over rotations of \(x\) about the common axis. The averaged polynomial is nonzero since it is nonnegative and \(p_i\) is nonzero somewhere. It vanishes on the wall, is invariant under axial rotations, and has degree at most \(2D\). Every invariant real polynomial is a polynomial \(Q_i(\rho^2,z)\). This follows by writing \(x_1\pm i x_2\) as variables of opposite rotation weights. Thus

\[
 P_i(\mu,y)=Q_i\big((R+t_i y)^2(1-\mu^2),(R+t_i y)\mu\big)
\]

is a polynomial of uniformly bounded degree in both variables, and \(P_i(\mu,H_i(\mu))=0\) on \([-1,1]\). Each \(P_i\) is nonzero. Indeed \((r,\mu)\mapsto(r^2(1-\mu^2),r\mu)\) has image with real interior for \(r>0,|\mu|<1\), and \(y\mapsto R+t_i y\) is invertible. Normalize the finite vector of polynomial coefficients to have Euclidean norm one. A subsequence converges to a nonzero polynomial \(P_*\), and the uniform convergence of \(H_i\) gives \(P_*(\mu,h_R(\lambda_*;\mu))=0\) there. Analytic continuation contradicts transcendence.

For all sufficiently small \(t>0\), the affine-input walls for all parameters therefore avoid the degree-\(D\) algebraic class. For a fixed such \(t\), this property persists under sufficiently small uniform perturbations of the compact family of radial graphs. Indeed the existence of a defining polynomial of bounded degree is a closed condition: normalize its Cartesian coefficients, pass to a convergent subsequence, and pass to the limit at the points of the converging graphs. Now fix \(t\) small enough for this conclusion and for the control windings. The local-input section is continuous around the compact family, and the one-direction Taylor inputs converge uniformly to it in \(X_L\). For every sufficiently large \(M\), at every parameter, both jet-input walls still avoid the degree-\(D\) class. The two controls vanish at a parameter supplied by the winding argument, producing the claimed actual pair.

This proof applies equally to any other entire input family lying sufficiently close to these fixed affine inputs, maintaining both windings. It establishes no algebraic-degree bound for the original prescribed-plane inverse problem. That problem remains **OPEN / NOT_LEAN_FORMALIZED**.
