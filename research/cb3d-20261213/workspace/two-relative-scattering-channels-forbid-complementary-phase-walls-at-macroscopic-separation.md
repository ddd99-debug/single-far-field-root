# Two incompatible relative scattering channels exclude even approximate complementary phase walls

## Statement

Fix any original \(k>0\), unit propagation direction \(d\), center \(o\), desired lower bound \(R>0\) for the inner radius, and any angle \(\varphi\notin\pi\mathbb Z\) between two tested quadratures. There exist radii \(a/k>R,\ b/k>a/k\), widths \(\delta>0\) and a pressure threshold \(c>0\) with the following property. Let smooth connected complete walls \(S_1,S_2\) enclose \(o\) in the spherical bands of width \(\delta\) about these spheres. Put any true smooth original CB obstacle \(\bar C\) in the closed bounded side of \(S_1\), allowing coincidence along portions of its wall. For its one true total \(U_C=e^{ikd\cdot x}+s_C\) and every real \(\beta\),
\[
 \max\{\|\Re(e^{i\beta}U_C)\|_{L^\infty(S_1)},\
        \|\Re(e^{i(\beta+\varphi)}U_C)\|_{L^\infty(S_2)}\}\ \ge c.             \tag{1}
\]
The same radii, widths and bound work for all \(d,o\) by covariance. Genus, surface area, curvature and the true radiated power have no upper constraints. For the real and imaginary parts one may always choose \(b-a=3\pi/2\). This is a class of macroscopic tests that a genuine unit-plane field cannot approximate even in the two different quadratures. It also obstructs a proposed pure-plane match near those walls.

For the exact spheres an explicit lower bound requires no flux restriction and holds for any plane plus outgoing correction smooth outside an enclosed source, with its traces on the spheres. Let \(h_l=h_l^{(1)}\) be the spherical Hankel function and \(\eta_l=\arg h_l\), with continuous phases on the positive ray. In the construction there is a degree \(l\ge1\). With
\[
        K_j=\frac{\sqrt{2j+1}}{|h_j(a)|^{-1}+|h_j(b)|^{-1}},\qquad
        c_{\rm sph}=\tfrac12|\sin\varphi|\min(K_0,K_l)
                 |\sin(\eta_l(a)-\eta_0(a)-l\pi/2)| ,
\]
one can use \(c_{\rm sph}>0\) on the exact spheres. The uniform moving-wall assertion (1) allows a smaller positive constant.

## Proof

Normalize \(k=1,o=0\); translation contributes only a common shift to \(\beta\), rotation fixes the axial coordinate, and the inverse dilation restores the dimensional radii. In real orthonormal spherical harmonics with axis \(d\), the incident zonal coefficients are \(A_j=i^j\sqrt{4\pi(2j+1)}\) multiplying \(j_j(r)Y_{j0}\), where \(j_j\) is the spherical Bessel function of the first kind. Write \(c_j h_j(r)Y_{j0}\) for the outgoing zonal terms. Each degree can be tested separately on concentric spheres by projection; an infinite near-field series down to an endpoint is not needed if using the exterior trace in that fixed degree.

Call a degree resonant here if \(\eta_j(b)-\eta_j(a)+\varphi=n_j\pi\) for some integer \(n_j\). The two scalar rows for the real projected trace at \(a\) and the phase-shifted real projected trace at \(b\), after division by \(|h_j(a)|,|h_j(b)|\), have outgoing terms equal up to \((-1)^{n_j}\). Put \(x_j=\beta+j\pi/2\). Eliminating the outgoing coefficient leaves, up to an overall sign,
\[
 |A_j|\{\cos\eta_j(a)\cos x_j-\cos(\eta_j(a)-\varphi)\cos(x_j+\varphi)\}.
\]
Its modulus is \(|A_j|\,|\sin(\eta_j(a)-x_j-\varphi)\sin\varphi|\). Each projected residual before division has modulus at most \(\sqrt{4\pi}\) times the larger wall sup norm. Thus at each resonant degree the latter norm is at least
\(K_j|\sin(\eta_j(a)-x_j-\varphi)\sin\varphi|\). If degrees 0 and \(l\) both resonate, \(|\sin(u-v)|\le|\sin u|+|\sin v|\) gives the advertised bound for every \(\beta\).

Choose \(L=n\pi-\varphi>\pi\) transcendental. There is at most one integer \(n\) giving algebraic \(L\), since distinct such values would differ by a nonzero integer multiple of \(\pi\). For \(\varphi=-\pi/2\) take \(L=3\pi/2\); changing a tested phase by \(\pi\) only changes its sign. Set \(b=a+L\). Degree zero then resonates since \(h_0(r)=-ie^{ir}/r\). The Wronskian gives \(\eta_l'(r)=(r^2|h_l(r)|^2)^{-1}>0\). For a fixed \(a_0>kR\), \(\eta_l(a_0+L)-\eta_l(a_0)\to0\) as \(l\to\infty\) by the uniform fixed-positive-argument large-order asymptotic for \(y_l\) on that compact interval. For each fixed \(l\), the same increment tends to \(L\) when \(a\to\infty\) by the outgoing large-radius expansion. Choose \(l\ge1\) sufficiently large, then choose \(a>a_0\) by continuity with \(\eta_l(a+L)-\eta_l(a)=L-\pi\). This gives both resonances.

Their required common phase choices are different modulo \(\pi\). For integer \(l\) the exact terminating outgoing formula is
\[
 h_l(r)=(-i)^{l+1}\frac{e^{ir}}r\,P_l(i/r),\qquad
 P_l(z)=\sum_{m=0}^l\frac{(l+m)!}{m!(l-m)!\,2^m} z^m .
\]
If \(\eta_l(a)-\eta_0(a)-l\pi/2\in\pi\mathbb Z\), then \(P_l(i/a)\) is real. The two phase increments differ by exactly \(\pi\), so \(P_l(i/b)\) is real too. The imaginary part of \(P_l(i x)\) is a nonzero rational-coefficient polynomial in the real variable \(x\), because its linear coefficient is \(l(l+1)/2\). Hence both \(a,b\) would be algebraic, contradicting transcendence of \(b-a=L\). This proves strict positivity. The spherical functions, series and terminating formulas are the standard NIST DLMF formulas in §§10.19, 10.49 and 10.53, https://dlmf.nist.gov/10.49.

We now prove stability under arbitrary moving walls as stated, using passivity of the physical source. Use the FF4 convention and write \(\kappa=k/(16\pi^2)\) in this part. For a smooth body \(D\) write \(f_D\) for its unit-plane column, \(B_D\) for the outgoing Poisson-to-far-field map on wall data, \({\cal F}_D\) for its Herglotz-to-far-field scattering operator, \(S_D=I+2i\kappa{\cal F}_D\), \(JH(\theta)=\overline{H(-\theta)}\). For wall data \(g\),
\[
                 B_D\bar g=S_D J B_Dg .                                       \tag{2}
\]
Indeed the conjugate outgoing solution plus \(2i\kappa{\cal H}JB_Dg\) is outgoing with pattern \(JB_Dg\), by the incoming and outgoing leading terms of a Herglotz wave. Its boundary value is \(\bar g+2i\kappa{\cal H}JB_Dg\), and the outgoing solution for wall data \({\cal H}h\) has pattern \(-{\cal F}_D h\), proving (2). It follows that for \(F=F_C\) and any \(D\) enclosing \(C\),
\[
 F+e^{-2i t}S_DJF=f_D+e^{-2it}S_DJf_D
                  +2e^{-it}B_D\Re(e^{it}\gamma U_C).                         \tag{3}
\]

We detail the needed fixed-frequency uniform estimates. Suppose \(B_{q-\delta}\subset D\subset B_{q+\delta}\) about one fixed positive radius \(q\). The zero-wall outgoing resolvent on \(L^2\) sources supported in a fixed ball has a uniform local \(H^1\) bound for sufficiently small \(\delta\). In a failure sequence extend normalized solutions by zero through \(D\) to a common large truncated ball with spherical radiation Dirichlet-to-Neumann operator. Their weak \(H^1\) limit is zero on \(B_q\), and tests vanishing on a neighborhood of \(\bar B_q\), then density for its smooth boundary, give the homogeneous outgoing Dirichlet problem outside the ball. Its unique solution is zero. Strong volume \(L^2\) and strong \(L^2\) trace on the fixed truncating sphere, plus the real energy identity, contradict normalization. Here \(\Re\langle T^+g,g\rangle\le C\|g\|_{L^2}^2\) follows from the large-order real parts of the spherical outgoing logarithmic derivatives. No boundary integrals on the rough moving graph are estimated. To bound \(B_D\) from the wall sup norm to every angular \(C^m\) norm, lift the boundary data harmonically to a fixed surrounding sphere with zero data there and cut off in a fixed round collar away from the moving bodies and the outer sphere. The lift has sup norm at most the wall norm, and its derivatives in the transition collar are bounded by the harmonic interior estimates. Its compact Helmholtz residual is bounded in \(L^2\) by that wall norm. The uniform zero-wall resolvent and the exterior Green representation from a fixed far sphere yield the assertion. Pure plane columns and \({\cal F}_D:L^2\to C^m\) are uniformly bounded, since \({\cal H}h\) and the plane have bounded sup norms in the common ball. For each fixed smooth incident wave the scattered field converges on exterior compacts, and smoothly in its far field, to the scattering solution of the limiting ball when \(\delta\to0\). To see this, lift the negative incident field by a fixed cutoff equal to one near the ball; the forced zero-wall solutions have the weak variational limit just described, uniquely the limiting ball problem. Interior estimates on a fixed free annulus and the far-field representation give the claimed convergence. This applies likewise to any fixed \(L^2\) Herglotz density since its incident wave is smooth. These arguments work at the given \(k\) without an interior nonresonance assumption.

If (1) failed, choose a sequence of widths tending to zero with both tested wall sup errors tending to zero. The bands and enclosure of the center give the preceding ball sandwiches by Jordan separation. The phases and directions can be restricted to convergent subsequences. In (3) at phases \(t=\beta,\beta+\varphi\) on the respective walls, multiply the first equation by \(e^{-2i\varphi}\) and subtract the second. The nonsmoothing identity term in \(S_DJ F\) cancels. Since \(1-e^{-2i\varphi}\ne0\), the uniform estimates give
\[
                    \|F_C\|_{C^m(S^2)}\le C_m(1+\|F_C\|_2)
\]
for every finite \(m\) along the sequence. The physical optical theorem \(\Im F_C(d)=\kappa\|F_C\|_2^2\) at the true incident direction bounds its \(L^2\) norm by the \(m=0\) estimate. Extract a subsequence with smooth angular limit \(F\). Passing to (3) at each sphere is justified by strong convergence on every fixed angular input and the uniform \(L^2\to C^m\) bounds. The wall error terms vanish. Thus \(F\) lies in both of the limiting phase constraints (3) with zero residual.

For clarity these exact angular constraints on the limiting spheres imply precisely the projected conditions used at the beginning, degree by degree, even if \(F\) does not generate an outgoing series converging all the way to the inner sphere. On a sphere of dimensionless radius \(r\), \(B_Dg\) maps a real-basis coefficient \(g_{jm}\) to \((4\pi/k)(-i)^{j+1}g_{jm}/h_j(r)\) about the chosen center. At degree \(j\), (2) therefore implements conjugation of the prospective scalar boundary coefficient. Equivalently, write \(F_{j0}=(4\pi/k)(-i)^{j+1}c_j\); the physical sphere has \(c_j^D=-A_j j_j(r)/h_j(r)\). The equality (3) with zero residual says \(\Re(e^{it}(c_j-c_j^D)h_j(r))=0\). At degrees 0 and \(l\) it contradicts the strictly positive lower bound already proved. This contradiction gives some positive width and threshold in (1), uniformly in the common phase. Rigid covariance handles all centers and directions. For a putative equal-column pair with its own two complete walls in the two bands, use the total field of the inner body and Rellich on the exterior of the outer one; both phase traces would vanish.

