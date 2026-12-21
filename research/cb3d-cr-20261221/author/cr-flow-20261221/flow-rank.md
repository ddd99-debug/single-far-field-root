# Outgoing flux separates both real quadratures of the reentrant coefficient

This author proof for CR VI uses the intersection field \(Y\) and the coefficient \(a_\psi\) of F1–F5. At an exact match, the earlier complex-span argument for finite lists of edge tests can be upgraded to **full real rank** on an arbitrarily small physical annulus. The proof accounts for the two distinct singular powers in the outgoing dual field and a geometric correction between them. It also gives a nonlinear near-zero restoration estimate. A genuine initial exact pair is not obtained.

## U1. Setup and assertions

Use the one-room geometry at unit frequency with incident \(e^{iz}\), \(D=A\cap MA\), \(G_D\) of angle \(\alpha=3\pi/2\), \(\nu=\pi/\alpha=2/3\). Use signed transverse coordinates \((r,\varphi)\) and seam arclength \(\theta\) of F1, with \(\varphi=0\) on \(I\), \(\varphi=\alpha\) on \(MI\), and \(t=-\log r\). Let \(N\) denote the outward material normal of \(D\). The normal speed \(h\) is on \(I\) and has its reflected copy on \(MI\). The physical wall \(A\) changes only on \(I\). All variations below fix a neighborhood of the seam for each step and keep the exposed envelope fixed.

At any hypothetical exact match there exist an open arc \(J\subset\Gamma\), an integer \(n\ge1\) and smooth complex functions \(G,G_1\) there, with \(|G|\) bounded below by a positive constant, such that
\[
             \partial_N Y|_I
                 =r^n\big(G(\theta)+rG_1(\theta)+O(r^2)\big) .         \tag{U1}
\]
For any \(p\ge1\) and any smooth complex-linearly independent \(\psi_j\) supported compactly in \(J\), \(1\le j\le p\), write \(a=(a_{\psi_j}(Y))_j\). For each sufficiently small \(s>0\) the real derivative \(da\) onto \(\mathbb C^p\simeq\mathbb R^{2p}\) has a right inverse using only real speeds of the form
\[
                   h=\sum_{l=1}^{L} b_l\,H_l(t+\log s,\theta),
   \qquad H_l\in C_c^\infty((0,1)\times J;\mathbb R).
\]
The profiles are independent of \(s\). Thus the physical support is in \(s/e<r<s\), and the coefficients can be taken with
\[
               |b|\le K s^{-n-\nu}|da[h]|,\qquad
            \|h\|_{C^m}\le K_m s^{-n-\nu-m}|da[h]|.                   \tag{U2}
\]
In these inequalities \(h\) is the chosen preimage, not an arbitrary velocity.

For a convergent sequence of positive-error physical states in a compact smooth family with \(\tau=\sqrt\Phi\to0\), the limit is an exact match. Use a fixed continuous coercive impedance prescription on that family, fixed when the exposed envelope is fixed. In corresponding charts choose \(J,p,\psi_j,H_l,n\) from the limit as above. There exist choices \(s\to0\), \(s=\tau^{o(1)}\) along the sequence such that the same rank bound holds at the current states up to a fixed constant. One can restore all \(p\) complex \(a_{\psi_j}=0\) by a single genuine small nonlinear move there, with costs at most \(\tau^{1-o(1)}\) in each fixed \(C^m\) norm, retaining a true error norm at most \(\tau^{1-o(1)}\). This last upper bound is not a claim of decrease. The construction uses a fixed finite list and the constants can depend on that list.

## U2. Why a finite leading order is available

At an exact match \(Y\) coincides with \(U_A\) up to the open buried arm and its seam on the physical side, by F3. Both derivatives of \(U_A\) along the two transverse zero surfaces vanish at their meeting edge, hence its gradient vanishes there. All smooth physical wall estimates hold for \(U_A\). We justify that the buried normal derivative cannot be flat to every order transversely along the entire seam.

First a nonzero real quadrature such as \(\Re U_A\) cannot have every derivative zero at a smooth physical wall point. It is nonzero as a germ by interior continuation and the incident field at infinity. Here is a boundary finite-order argument. Add a real variable \(y\) and multiply that quadrature by \(e^y\) to obtain a harmonic function in dimension \(d_0=4\) with zero trace on the product wall. In normal coordinates to this smooth wall based at the point, orthonormal at the origin, the weak equation is \(\operatorname{div}(A_0\nabla u)=0\), with symmetric positive definite \(A_0(0)=\mathrm{Id}\) and no normal-tangential entries. Reflect \(u\) oddly and \(A_0\) evenly. The result is a weak solution on a ball with Lipschitz coefficients. Indeed antisymmetrizing the test on the positive side gives a zero-trace test there. The solution is smooth on each closed half and \(C^1\) through the plane since the tangential derivatives vanish there. If originally flat at the center, its reflection would be \(O(|X|^j)\) for every \(j\).

For completeness write \(R=|X|\), \(\mu=A_0X\cdot X/R^2\), \(Z_0=A_0X/\mu\). Then \(\mu=1+O(R)\), \(|\nabla\mu|\le K\), \(Z_0=X+O(R^2)\), \(D Z_0=\mathrm{Id}+O(R)\) almost everywhere. Put
\[
        H(R)=\int_{\partial B_R}\mu u^2,\qquad
        D_0(R)=\int_{B_R} A_0\nabla u\cdot\nabla u
              =\int_{\partial B_R}u b,\qquad
        b=A_0\nabla u\cdot n_R
\]
with \(n_R\) the ball outward normal. Both \(H,D_0\) are positive by the equation and nontriviality, since zero value on a sphere or zero energy would imply zero in the ball by the energy identity and the odd symmetry. At almost every radius,
\[
 \begin{split}
      H'&=(d_0-1)H/R+2D_0+O(H),\\
      D_0'&=(d_0-2)D_0/R+2\int_{\partial B_R} b^2/\mu+O(D_0).
 \end{split}                                                            \tag{U3}
\]
For the first identity differentiate the surface integral and replace \(\mu\partial_R u\) by \(b-(A_0n_R-\mu n_R)\cdot\nabla u\). The difference vector is tangent to the sphere with length \(O(R)\) and surface divergence \(O(1)\). Integrating by parts on the sphere gives the stated error. For the second identity take the divergence of
\[
   (A_0\nabla u\cdot\nabla u) Z_0
                   -2(Z_0\cdot\nabla u)A_0\nabla u .
\]
After cancellation of second derivatives the integral equals \((d_0-2)D_0+O(RD_0)\), by the displayed coefficient and derivative estimates. Its sphere flux is \(R D_0'-2R\int b^2/\mu\) since \(Z_0\cdot n_R=R\) and \(Z_0\cdot\nabla u=Rb/\mu\). One can integrate on both halves, whose interior plane terms cancel by continuity. This proves (U3).

By Cauchy-Schwarz, \(D_0^2\le H\int b^2/\mu\). Hence \(\mathcal N=R D_0/H\) satisfies \(\mathcal N'\ge-K\mathcal N\) and is bounded above near zero by its value at a fixed radius times a constant. Then \(H'/H\le K'/R\), giving \(H(R)\ge c R^{K'}\) near zero, contrary to flatness.

If every transverse derivative of the wall normal trace vanished along the entire seam, all its tangential derivatives including the mixed ones would vanish there. The zero Dirichlet trace gives all tangential derivatives of the field itself and the normal trace gives the first normal order. The smooth, noncharacteristic wall equation recursively determines every higher normal derivative by differentiating the equation and solving for the highest normal order. All derivatives would vanish at a seam point, which has just been excluded. Thus there is a least transverse order \(n\) for which its coefficient on the seam is not identically zero. Taking a smaller open arc with positive modulus margin gives (U1) and \(n\ge1\) by the gradient vanishing. This proof needs no nondegenerate first pressure on the whole edge.

## U3. The next coefficient of the singular outgoing test

For any smooth \(\psi\) use \(W_\psi\) from F4 in the reentrant coefficient proof. Write near the seam
\[
               W_\psi=r^{-\nu}\sin(\nu\varphi)\psi(\theta)
                             + r^{1-\nu}P_\psi(\varphi,\theta)+w_\psi . \tag{U4}
\]
The angular correction is smooth, complex linear in \(\psi\), and zero at the angular endpoints. It is chosen so \(|L w_\psi|\le K_\psi r^{-\nu}\), \(L=-\Delta-1\). Indeed the flat transverse Laplacian of the first term is zero. Taylor expansion of the smooth operator coefficients in transverse Cartesian variables gives for \(L\) on this term \(r^{-1-\nu} B_\psi(\varphi,\theta)+O(r^{-\nu})\), with \(B_\psi\) smooth. The leading error comes from linear principal coefficient changes times two transverse derivatives and bounded first-order terms times one transverse derivative. The transverse and longitudinal directions are orthogonal on the edge, so a mixed second derivative cannot produce a higher singularity. Choose
\[
     (\partial_\varphi^2+(1-\nu)^2)P_\psi=B_\psi,\qquad
                  P_\psi(0,\theta)=P_\psi(\alpha,\theta)=0 .
\]
This is uniquely solvable since \(0<1-\nu<\nu\), the first angular Dirichlet frequency. Its sign cancels the degree \(-1-\nu\) contribution of \(L\) on the first term. The correction is of finite local energy. Thus \(w_\psi\) is also of finite energy up to the edge and has zero side traces. Here \(w_\psi\) denotes just this remainder in the tube.

For any smooth test \(\eta(\theta)\), projection of \(w_\psi\) satisfies
\[
         \int_\Gamma \eta w_\psi\,d\theta
           = b_\psi[\eta]e^{-\nu t}\sin(\nu\varphi)
                              +e^{-\gamma t}R_{\psi,\eta},
       \qquad R_{\psi,\eta}\in H^1((T,\infty)\times(0,\alpha)),          \tag{U5}
\]
for fixed \(\nu<\gamma<1\). This follows from the proof of F2, since the additional cylinder source \(r^2 Lw_\psi\) is \(O_\psi(r^{2-\nu})\), square integrable after multiplication by \(e^{\gamma t}\). The coefficient \(b_\psi[\eta]\) is complex bilinear. In particular the following identity tests the outgoing regular part against the singular part,
\[
                 \pi\,\Im b_\psi[\overline\psi]
                 =\frac1{16\pi^2}\int_{S^2}|F_{W_\psi}|^2\,d\omega>0
                          \qquad(\psi\ne0) .                            \tag{U6}
\]
Here \(F\) is the FF4 coefficient of the outgoing test and the frequency is one.

To prove (U6) use the real conserved flux \(\Im(\overline W_\psi\nabla W_\psi)\). Cut it off by \(\eta_0(t-u)\), with \(\eta_0=1\) up to argument zero and \(\eta_0=0\) from argument one onwards. The flux through a large enclosing sphere equals
\[
 \Im\int_{u<t<u+1}
      \overline W_\psi D_c\eta_0\cdot A_c D_c W_\psi\,
                                        dt\,d\varphi\,d\theta ,
 \qquad D_c=(-\partial_t,\partial_\varphi,r\partial_\theta),
\]
where \(A_c=\mathrm{Id}+r A_1(\varphi,\theta)+O(r^2)\) is the coefficient in the cylinder energy form. There is no boundary flux on the true zero sides. The sphere flux is constant in the enclosing radius and equals the right side of (U6) by the outgoing far-field asymptotic with \(1/(4\pi)\) normalization.

We detail the extraction of the constant term on the moving strip. In the flat part the product reduces to \(\eta_0'\overline W_\psi\partial_t W_\psi\). The product of the leading term in (U4) with itself has zero imaginary part there. The coefficient \(r A_1\) applied to that pair has order \(r^{1-2\nu}\), up to smaller terms from the factor \(r\) in the longitudinal derivative. The flat cross terms of the leading and \(P_\psi\) terms have the same order. All these possible contributions together have the form \(c_\psi e^{(2\nu-1)u}\) for a fixed real constant, by integration over a translated unit strip. The next coefficient error, the corrected cross terms with \(r A_1\), and the square of the \(P_\psi\) term are \(O(e^{-(2-2\nu)u})\). With \(w_\psi\), the square and the terms involving \(P_\psi\) tend to zero by finite cylinder energy and angular Poincaré. The nonflat cross terms of \(w_\psi\) with the leading part also tend to zero by the factor \(r^{1-\nu}\) and finite energy.

Only the flat cross of \(w_\psi\) and the leading part remains to contribute a constant. By (U5) with \(\eta=\overline\psi\), and its conjugate, the angular and seam integral of this imaginary part is
\[
                -2\nu\,\frac{\alpha}{2}\,\Im b_\psi[\overline\psi]
\]
up to an error tending to zero after integration against \(\eta_0'\), since \(\gamma>\nu\). The derivative integrates to \(-1\). Thus the fixed sphere flux equals \(c_\psi e^{(2\nu-1)u}+\pi\Im b_\psi[\overline\psi]+o(1)\). Since \(2\nu-1>0\), the coefficient \(c_\psi\) must vanish. This proves equality in (U6). If the flux were zero, Rellich and continuation would give \(W_\psi=0\) throughout the exterior. Its non-energy singular part for \(\psi\ne0\) contradicts this, proving strict positivity. The argument uses outgoing radiation even though the physical normal controls are real.

## U4. Three radial moments and the two real quadratures

Take \(u=-\log s\) large and \(h=\zeta(t-u)\ell(\theta)\) with real \(\zeta\in C_c^\infty(0,1)\), \(\ell\in C_c^\infty(J)\). Use the moments
\[
                        m_q(\zeta)=\int_0^1 e^{-qv}\zeta(v)\,dv .
\]
We compute the product on the right side of (F6). For any fixed \(\nu<\gamma<1\),
\[
\begin{split}
  \int_I h\,\partial_N Y\,\partial_N W_\psi\,dS
   ={}&\nu s^{n-\nu}m_{n-\nu}(\zeta)\int_\Gamma \ell G\psi\,d\theta\\
     &+s^{n+1-\nu}m_{n+1-\nu}(\zeta) B_\psi(\ell)\\
     &+\nu s^{n+\nu}m_{n+\nu}(\zeta)b_\psi[\ell G]
                                      +O(s^{n+\gamma}).                 \tag{U7}
\end{split}
\]
Here \(B_\psi(\ell)\) is a fixed scalar for these tests and geometry, independent of the radial profile. To see the first two terms, use (U1) and the first two terms of (U4). On the ray \(\varphi=0\) the outward material derivative of a zero-trace function is a smooth factor \(1+O(r)\) times \(r^{-1}\partial_\varphi\), and the area is \((1+O(r))\,dr\,d\theta\), with smooth factors up to \(r=0\). The derivative formula follows because tangential derivatives vanish and the two normals agree to leading order. Taylor expansion gives the stated powers and a remainder of order \(s^{n+2-\nu}\). This is smaller than the displayed error.

For the \(w_\psi\) term we give the weak trace computation. Use a lift of the boundary value \(h\,\partial_NY\) in the strip, multiplying it by any fixed smooth angular function \(q(\varphi)\) with \(q(0)=1,q(\alpha)=0\). The lift is
\[
       H=r^n\zeta(t-u)\ell(\theta)G(\theta)q(\varphi)+O(s^{n+1})
\]
with the same error bound for its first cylinder derivatives. By Green's formula the integral of \(h\,\partial_N Y\,\partial_N w_\psi\) is
\[
   -\int D_cH\cdot A_c D_c w_\psi
       + \int r^2 b_c H\,(w_\psi+L w_\psi)
\]
in cylinder measure, \(b_c=1+O(r)\). The sign is negative for the gradient term since \(N\) points into the fluid. The second integral is \(O(s^{n+2-\nu})\) by (U4) and finite cylinder energy. In the first one the coefficient error, the longitudinal term and the lift error are \(O(s^{n+1})\) by the same energy bound and the factor \(r\) in the lifted longitudinal derivative. In the leading transverse part project \(w_\psi\) against \(\ell G\). Formula (U5) yields an error \(O(s^{n+\gamma})\) and a flat harmonic term \(b_\psi[\ell G]e^{-\nu t}\sin(\nu\varphi)\). Integration by parts against the lift gives its inward angular derivative at \(\varphi=0\), namely \(\nu e^{-\nu t} b_\psi[\ell G]\) in strip measure. This is exactly the third term of (U7).

The three powers \(n-\nu,n+1-\nu,n+\nu\) are distinct. The three corresponding real exponentials are linearly independent on \((0,1)\), so choose fixed real smooth compactly supported radial profiles giving any requested three moments by inversion of a Gram matrix against a positive interior bump. Use two profiles, one isolating the first moment with value one, the other isolating the third with value one, the other moments zero in both cases. Divide the corresponding two kinds of columns of the real derivative by \(s^{n-\nu}\) and \(s^{n+\nu}\), respectively. The limits of these columns are given by (U7) and (F6). We show they span all of \(\mathbb C^p\) over \(\mathbb R\) as \(\ell\) varies.

If a real linear combination annihilates them, write the real functional as the real part of a complex linear combination and put \(\psi=\sum c_j\psi_j\) with those coefficients. The first columns give \(\Re(G\psi)=0\) on \(J\). The third columns give \(\Re b_\psi[\ell G]=0\) for every real smooth \(\ell\) compactly supported there. Now
\[
                         \ell=-i\,\overline\psi/G
\]
is real and smooth with compact support on that arc, since \(\Re(G\psi)=0\) and \(G\ne0\). Thus \(0=\Re b_\psi[-i\overline\psi]=\Im b_\psi[\overline\psi]\), forcing \(\psi=0\) by (U6). Complex independence gives every \(c_j=0\). This proves the real span assertion.

Choose \(2p\) fixed real limiting columns forming a real basis. The rescaled matrices from the corresponding profiles have uniformly bounded inverses for small \(s\). Undoing the column scaling costs at most \(K s^{-n-\nu}\), and each fixed \(C^m\) norm of a unit-coefficient speed costs at most \(K_m s^{-m}\) in smooth charts. This proves (U2).

## U5. Recovering selected exact conditions on actual near-zero states

Let the physical states and fixed prescription be as in U1. On convergence to the limiting geometry the physical exterior solutions converge on the pulled domains, with all fixed smooth norms on compact pieces up to the physical wall by standard smooth elliptic estimates and the truncated sphere form. Thus (G1) implies that the limit has zero physical test trace, hence equality by G3. Work in common seam and face charts and use the tests and profiles from U4 at this limit, transported to the current seam and with the current distance variables.

For each **fixed** small \(s\), the derivative of the current vector \(a\) in these finitely many smooth velocities converges to the limiting derivative. Indeed their supports are a positive distance from the edge at this fixed scale. Pull back the perturbed exterior problem as in F5 and differentiate the bounded inverse. The coefficients and differentiated coefficients converge, hence the Eulerian derivatives converge in energy near the common unchanged tube. Their leading projections converge by (F3) and the unit-strip comparison in F2. Thus the rank bound (U2) holds at all sufficiently late members for each fixed small \(s\), with twice the limiting bound. Choose \(s_j\downarrow0\) in this valid range and use \(s_j\) on a block of sufficiently late members before switching to \(s_{j+1}\). The start of each block can be chosen late enough that \(|\log s_j|/|\log\tau|\le1/j\) on that block, as well as the derivative bound. This yields scales \(s=\tau^{o(1)}\) tending to zero with the stated rank. The diagonal choice provides no rate of geometry convergence.

Here is a nonlinear estimate on those scales. Implement the finite vector of physical velocities with coefficients \(b\in\mathbb R^{2p}\) by smooth extensions on the two mirror arms. Take a normal tube of width \(c s\) with fixed small \(c\), avoiding the edge, the opposite arm, the exposed faces and the mirror plane, with a smooth taper at that scale. This is possible by the right-angle seam and the two half-space directions, as in B2. The extensions have \(C^m\) norm at most \(K_m |b|s^{-m}\). For \(|b|\le c' s\) with \(c'\) small, the maps are diffeomorphisms, leave a tube of radius \(c''s\) at the edge unchanged and are small in \(C^1\). All partitions and joining conditions persist. The pulled-back true exterior solution on \(G_D\) has first and second derivatives in \(b\) bounded in local \(H^1\) by \(K/s\) and \(K/s^2\), uniformly in this ball. This follows by differentiating the volume coefficients and bounded inverse as in F5. The inverse stays bounded by operator norm perturbation since \(|b|/s\) is small.

On the unchanged smaller edge tube the coefficient extraction has norm at most \(K s^{-\nu}\) from the physical energy norm on that tube for homogeneous zero-side solutions. To see this translate the cylinder argument of F2 to \(t'=t+\log(c''s)\). The coefficient errors in the new cylinder are bounded by \(K c'' s e^{-t'}\), and all the weighted estimates used there are uniform from fixed \(t'\) onwards. Cylinder \(L^2\) is controlled by angular energy as before. The extracted first coefficient in the translated variable is \((c''s)^\nu\) times the original one. This proves the norm bound, also for the first and second derivatives of the pulled solution since they solve the unchanged local equation. We obtain
\[
       a(b)=a(0)+A b+\mathcal R(b),\qquad
       \|A^{-1}\|\le K s^{-n-\nu},\qquad
       \|D\mathcal R(b)\|\le K s^{-2-\nu}|b|.                            \tag{U8}
\]
Here the real matrix coordinates use the \(2p\) columns chosen in U4. No assertion about a full infinite-dimensional derivative inverse is made.

By (AI1) in the signal calculation, \(|a(0)|\le \tau^{1-o(1)}\) in the sense of a bound \(K_\delta\tau^{1-\delta}\) for each fixed \(\delta>0\). If \(a(0)=0\) take \(b=0\). Otherwise set \(R_s=2K s^{-n-\nu}|a(0)|\) with \(K\) as in (U8). On \(|b|\le R_s\), the map
\[
                    b\longmapsto -A^{-1}(a(0)+\mathcal R(b))
\]
has Lipschitz constant at most \(K' s^{-n-2-2\nu} R_s=o(1)\) and maps the ball into itself for late members since its value at zero has norm at most \(R_s/2\). The ball lies in the allowed chart by \(s=\tau^{o(1)}\). The fixed point restores the entire selected complex vector exactly. Its costs at each fixed order are at most \(K_m R_s s^{-m}=\tau^{1-o(1)}\), including the extension and the physical graph. All fixed smooth priors are retained up to errors tending to zero.

For the resulting true pressure norm, the exposed envelope, its true pressure and its surface area are unchanged and the impedance is fixed on that fixed face. The two pulled Robin inverses change in operator norm at most \(K |b|/s\) by the usual variational perturbation of the room coefficients, since the maps are identity near the loaded face. The starting inverses and pressure norms are uniformly bounded by the family assumptions. Hence the actual pair of Robin traces changes by at most \(K|b|/s\) in \(L^2\) and
\[
                       \tau_{\rm new}\le \tau+K|b|/s
                                           \le \tau^{1-o(1)} .          \tag{U9}
\]
This verifies a nonlinear restoration cost on a near-zero sequence for every **fixed** finite list. The constants in (U6)–(U8) can deteriorate when the number or angular frequency of the tests grows. Neither a rate for an infinite sequence of restored lists nor a decrease of the full \(\Phi\) follows from (U9). The existence of a starting state admitting the requisite continued actual descent is unresolved.
