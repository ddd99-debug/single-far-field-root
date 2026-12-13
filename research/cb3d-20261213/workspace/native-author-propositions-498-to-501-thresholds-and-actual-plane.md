# Proposition 498. A critical line integral of the true two Green functions at every exterior pole

## statement

Let \(x\) be in the unbounded common fluid \(E\), \(P\) orthogonal projection onto \(d^\perp\), \(G_j(x,y)\) the outgoing Dirichlet Green functions for \(-\Delta-k^2\) of the two own exteriors, zero extended in \(y\) to their materials. Use the full surface charges
\[
 d\mu_{j,x}=P_*\left(p(y)\partial_{\nu_y}G_j(x,y)\,dS_y\right),
 \qquad \mu_x=\mu_{2,x}-\mu_{1,x},
\]
where \(\nu_y\) points into the fluid. For a match the following ordinary improper integral exists for every \(b\in d^\perp\):
\[
 L_x(b)=\int_{\mathbb R} e^{ikt}(G_1-G_2)(x,b+td)\,dt
       =-{1\over2\pi}\int\log|b-c|\,d\mu_x(c).                      \tag{498.1}
\]
At the pole use the smooth local difference. Everywhere in \(E\),
\[
 {\cal I}(x)=\int_{d^\perp}|\nabla_b L_x|^2db
     =-{1\over2\pi}\iint\log|b-c|\,d\mu_x(c)\,d\bar\mu_x(b)<\infty .  \tag{498.2}
\]
Conversely the existence for each \(x\in E\) of the integral in (498.1) at even one \(b\) per \(x\), or the finiteness for all \(x\) of the full gradient energy of the logarithmic expression, implies a match.

## proof

Green representation with zero extension gives \(G_j(x,y)=\Phi(y-x)-\Phi*(\partial_\nu G_j(x,\cdot)dS)(y)\), with \(\Phi(z)=e^{ik|z|}/(4\pi|z|)\). The mass of \(\mu_{j,x}\) is \(p(x)-U_j(x)\): the exterior homogeneous outgoing solution with trace \(p\) is given by integrating this trace against the inward-to-fluid Green derivative by the second Green identity, and it equals \(-s_j\). In particular the two masses agree on \(E\) in the matched case. For fixed \(x\) each projected measure has total variation at most \(C_x r\) on every disk of radius \(0<r<1\). Indeed on each of finitely many surface charts some scalar component of \(P\) is a smooth coordinate with nonvanishing derivative and the original density is bounded. This proves uniform local logarithmic integrability, even for a surface ruled by vertical lines.

The free pole terms cancel. For a surface element at \(y\), put \(l=d\cdot y,\ \rho=|b-Py|\). In the integral of the free kernel truncated at \(\pm T\), substitute \(s=t-l+\sqrt{(t-l)^2+\rho^2}\). After removing \(p(y)/(4\pi)\) this gives
\[
 \int_{s(-T)}^{s(T)}e^{iks}\,{ds\over s}
          =\log(2T)-2\log\rho+C_k+o(1).
\]
Indeed the lower endpoint is \(\rho^2/(2T)(1+O(T^{-1}))\), the upper one \(2T+O(1)\); split off \(1/s\) below one and integrate by parts at infinity. The error is uniform for bounded \(l,\rho\) with \(\rho>0\). The exceptional fiber has zero surface area. The logarithmic integrability just proved justifies finite truncation and the limit. The positive tail converges separately by oscillation; the negative tail has precisely the logarithmic term with coefficient \(\mu_x(d^\perp)/(4\pi)\). This proves (498.1) and the first converse by equality of the fields throughout \(E\).

For zero mass the logarithmic potential and its first derivative are \(O(1/|b|)\) and \(O(1/|b|^2)\) at infinity. Its negative Laplacian is \(\mu_x\). Mollifying in the plane and integrating by parts proves (498.2): the double integrals for any two mollifications converge to the one shown, since the disk bounds also hold uniformly under convolution with probability mollifiers. Thus the mollified gradients are Cauchy in \(L^2\) and converge to the distributional gradient. Nonzero mass would instead give a gradient with nonzero radial \(1/|b|\) coefficient, of infinite energy, proving the second converse.

The Green functions are mathematical kernels of the tested geometries. The finite values in (498.1) have not been identified as measurements in FF4.

# Proposition 499. The leading Poisson charge at a moving pole, uniformly through projection tangencies

## statement

For one true exterior take \(x=y_0+h n\), \(n\) the normal into the fluid at the nearest wall point \(y_0\), with \(h>0\) small. Write \(s\in n^\perp\) for coordinates on the wall \(y=y_0+s+g(s)n\) near \(y_0\), \(g(0)=Dg(0)=0\). Uniformly on a fixed small disk in these coordinates the charge before modulation and projection has the form
\[
 \partial_{\nu_y}G(x,y)dS_y=
   \left({h\over2\pi(h^2+|s|^2)^{3/2}}+
          O\left({h\over h^2+|s|^2}\right)\right)ds+R_x(y)dS_y ,
 \qquad \|R_x\|_{L^{4/3}}\le Ch.                                   \tag{499.1}
\]
The first parenthesis is **real**, and away from this disk the real part used for that term is \(O(h)\), with the same global remainder estimate. Constants here may depend on the body and \(k\).

Set \(\sigma_x=P_*(p(y)\partial_{\nu_y}G(x,y)dS_y)\), and rescale its coordinates to \(b=(Py-Px)/h\), denoting this rescaled measure by \(\widetilde\sigma_x\). For \(0<r\le1,\ t\ge1\),
\[
 |\widetilde\sigma_x|(B_r(c))\le C r^{1/4},\qquad
 |\widetilde\sigma_x|(\{|b|>t\})\le C/t.                            \tag{499.2}
\]
If \(y_0\to y_*\) with limiting normal \(n_*\), then as \(h\to0\) the weak limit is \(p(y_*)\) times the probability law of \(P(S-n_*)\), with \(S\in n_*^\perp\) of density \(1/(2\pi(1+|S|^2)^{3/2})\) in its plane.

## proof

Enclose the body strictly in a large ball and take the bounded fluid between it and the ball. Use its zero Dirichlet Laplace Green function \(G_0\). By the maximum principle \(0\le G_0(x,y)\le1/(4\pi|x-y|)\). Boundary gradient estimates in the pole variable at scale \(|x-y|\) and zero trace give
\(G_0(x,y)\le Ch/|x-y|^2\)
when \(|x-y|>4h\) (use a fixed small scale for large distances). The latter bound also holds closer by the first inequality. Thus the \(L^{4/3}\) norm in \(y\) is \(O(h)\). Cut off \(G_0\) to zero near the outer sphere, with cutoff one around the body. The difference from \(G\) has zero boundary data, is outgoing, and solves the inhomogeneous Helmholtz equation with compact right side of \(L^{4/3}\) norm \(O(h)\). This follows by cancellation of the point masses, the bound on \(k^2G_0\), and local derivative estimates in the fixed cutoff region. Its \(W^{2,4/3}\) norm near the wall is \(O(h)\) by the fixed exterior solution estimate and local elliptic boundary regularity. In detail, a compact \(L^{4/3}\) load is bounded in \(H^{-1}\) at that cost by Sobolev on the housing. The zero-trace outgoing inverse for the fixed smooth exterior is bounded from such loads to local \(H^1\) by the usual truncated Dirichlet Fredholm problem and uniqueness. Apply the local Dirichlet estimate to the Poisson equation with the zeroth order term moved to the right. The gradient trace is therefore bounded in \(L^{4/3}\), giving \(R_x\).

For the real part used in (499.1), compare \(G_0\) with
\[
 W(y)=N(y-x)-N(y-x^*),\qquad x^*=y_0-hn,\qquad N(z)=1/(4\pi |z|).
\]
The reflected point is in the material. On the local graph write \(\ell=(h^2+|s|^2)^{1/2}\). The trace of \(W\) and its first two derivatives in \(s\) are bounded by \(C_j h\ell^{-1-j}\) for \(j=0,1,2\). Indeed the difference of the squared distances is \(4hg(s)\) up to sign, the distances are comparable to \(\ell\), and \(|D^jg|\le C\ell^{2-j}\). On remote boundary portions the bounds are \(O(h)\). Thus \(|G_0-W|\le Ch/|y-x^*|\) throughout by harmonic comparison, and its boundary gradient on the graph is \(O(h/\ell^2)\) by the rescaled harmonic boundary estimate at a small fixed multiple of \(\ell\), using the two trace derivative bounds. On remote wall portions it is \(O(h)\). Finally the normal derivative of \(W\) times the area factor on the graph is \(h/(2\pi\ell^3)+O(h/\ell^2)\). Explicitly with \(A_\pm=(|s|^2+(g\mp h)^2)^{-3/2}\) the numerator after multiplying by \(4\pi\) is
\[
          h(A_++A_-)+(s\cdot\nabla g-g)(A_+-A_-).
\]
Here \(A_\pm=\ell^{-3}(1+O(\ell))\) and \(|A_+-A_-|\le Ch|g|\ell^{-5}\). This proves (499.1).

In the local chart a unit direction perpendicular to \(n,d\) gives a coordinate of \(s\) unchanged by projection, also when the normals are parallel by choosing any common perpendicular. Integrating \(Ch/\ell^3\) in the remaining coordinate gives at most \(C/h\). Hence a projected disk of radius \(rh\) costs \(O(r)\) for this part. For the remainder and remote pieces use Hölder and the area bound \(C rh\) from Proposition 498. Integrating the leading bound outside \(|s|\ge cth\) gives the tail estimate for \(t\) larger than a fixed constant; the other terms of total mass \(O(h)\) are supported within scaled distance \(C/h\). The bounded intermediate \(t\)'s follow from uniform total mass. On each bounded set after \(s=hS\) the principal density gives the claimed limit, the graph error tends to zero, and the global \(L^1\) norm of the error in the parenthesis is \(O(h\log(1/h))\). The same integrable radial tail in the \(s\) coordinates justifies the weak limit.

# Proposition 500. A universal logarithmic law for the pair and the exceptional two-face cancellation

## statement

For a matched pair in the original problem, in any fixed bounded housing put \(h_j=\min(1,\operatorname{dist}(x,\partial D_j))\) for \(x\in E\). Then
\[
            {\cal I}(x)={1\over 2\pi}\left|\log{h_1\over h_2}\right|+O(1) .
                                                                    \tag{500.1}
\]
At any point \(y_*\) of simultaneous wall contact reached from \(E\), let \(n_j\) be the two normals into the fluids there. Approach it in \(E\) with \(h_2/h_1\to a\in(0,\infty)\). Let \(\omega_n\) be the law of \(P(S-n)\) in Proposition 499. With \(D_a b=ab\), the limiting energy is the planar logarithmic energy (498.2) of
\[
                      (D_a)_*\omega_{n_2}-\omega_{n_1}.
\]
It vanishes precisely when \(a=1,\ Pn_1=Pn_2\). In particular, at a transverse simultaneous contact this requires that the normals be reflections in the plane perpendicular to the prescribed direction, with nonzero opposite axial components.

## proof

Let \(m=\mu_{1,x}(d^\perp)=\mu_{2,x}(d^\perp)\). In the double logarithmic integral for the \(j,l\) pairing put \(H=\max(h_j,h_l)\). Its value, without the coefficient \(-1/(2\pi)\), is
\[
                          |m|^2\log H+O(1).
\]
Indeed rescale both measures about \(Px\) by division by \(H\). Each has bounded total mass in variation and tails \(C/t\) outside radius \(t\ge1\), and the one belonging to the larger scale has variation on disks bounded by \(Cr^{1/4}\) for \(r\le1\), by (499.2). For poles bounded away from that wall these bounds follow by smooth dependence and the projected area estimate on the fixed housing. Thus the integral of the positive part of the logarithm in scaled variables is bounded using the tails, and the negative part using the larger scale disk bound uniformly in the other variable. The signed difference of all four terms gives (500.1) first with factor \(|m|^2\). Since \(m=p(x)-U_j(x)\) and \(U_j\) vanishes smoothly on the nearer wall, \(|m|^2=1+O(\min h_j)\) when that minimum is small. This absorbs the change in the coefficient into the bounded error.

For a finite positive limiting ratio use \(h_1\) to scale both. The common logarithmic constant cancels exactly by zero net mass. The same estimates make the logarithm uniformly integrable at both extremes, so the weak limits in Proposition 499 give the claimed energy, since \(|p(y_*)|=1\). It vanishes only for the zero signed measure, by the gradient identity of Proposition 498. The same identity holds for these noncompact limits: one can truncate each to a disk, balancing the mass lost with a fixed smooth probability bump. The uniform logarithmic integrability shows convergence of the mutual energies, hence convergence of the gradients of the differences in \(L^2\), with negative divergence of the limit equal to the limiting measure.

For \(\xi\in d^\perp\) the characteristic function with the positive exponential of the law scaled by a factor \(s>0\) is
\[
             \exp\!\left(-is\,\xi\cdot n-s\sqrt{|\xi|^2-(n\cdot\xi)^2}\right).
\]
This follows from the ordinary half-space Poisson kernel in three dimensions, whose transverse Fourier transform solves the bounded decaying ordinary differential equation at each nonzero frequency, with boundary value one. Equality of the phases for all \(\xi\) gives \(aPn_2=Pn_1\); squaring the real decay rates now gives \(a=1\). The converse is immediate. Two different unit normals with identical transverse projections have the asserted reflection relation.

# Proposition 501. The actual plane resolves the reflected leading cancellation

## statement

At a transverse simultaneous exposed point with \(Pn_1=Pn_2\), for every approach as in Proposition 500 with \(h_2/h_1\to1\),
\[
  \liminf_{x\to y_*}
  {{\cal I}(x)\over h_1^2\log(1/h_1)}
          \ \ge\ {k^2\over 2\pi}\big(d\cdot(n_2-n_1)\big)^2>0 .       \tag{501.1}
\]
In particular, for every distinct original matching pair, near the entire boundary of \(E\) there is a uniform lower bound
\[
        {\cal I}(x)\ \ge\ c\,h^2\log(1/h),\qquad h=\min(h_1,h_2),
                                                                    \tag{501.2}
\]
with \(c>0\) depending on the pair. At a regular exposed face there is the stronger divergence in (500.1).

## proof

For a single wall at a limiting point with \(d\cdot n_*\ne0\), use \(h\) for its pole distance. We claim
\[
       {1\over h}\Im\left(\bar p(x)\sigma_x(B_r(Px))\right)
                 \longrightarrow -k\,d\cdot n_*                    \tag{501.3}
\]
whenever \(r\to0,\ h/r\to0\). In the local graph of Proposition 499 the projection is uniformly invertible after reducing the patch. Thus only \(|s|\le Cr\) contributes there. The remainder \(R_x\) over the whole preimage is \(O(h r^{1/4})\) by Hölder and the area estimate. The remote real density costs \(O(hr)\). Locally the real density is multiplied in this imaginary part by
\[
 \sin(kd\cdot(y-x))= k d\cdot(s-hn)+O(|s|^2+h^2).
\]
The error against the principal density is \(O(hr)\) by radial integration, and the entire \(O(h/\ell^2)\) density error against the sine is also \(O(hr)\), with \(\ell^2=h^2+|s|^2\). The constant \(-kh d\cdot n\) is integrated against mass \(1+O(h/r)\), since the local preimage contains a disk of radius \(c r\) in \(s\). The term linear in \(s\) integrates to zero on \(\{|Ps|<r\}\) by oddness. Its symmetric difference with the actual preimage in the chart lies in a strip \(||Ps|-r|\le C(h+r^2)\) of area \(O(r(h+r^2))\), with \(|s|\) comparable to \(r\). Its cost is \(O(h(h/r+r))\). These estimates prove (501.3).

Use \(v_x=\Im(\bar p(x)L_x)\). Since its negative Laplacian is \(\Im(\bar p(x)\mu_x)\), its outward gradient flux on the circle of radius \(r\) about \(Px\) is minus that enclosed mass for almost every \(r\), by testing the distribution with radial cutoffs. The gradient is in \(L^2\) and the measures have no atoms. By Cauchy–Schwarz on these circles,
\[
 {\cal I}(x)\ \ge\ \int_{r_-}^{r_+}
       \left|\Im(\bar p(x)\mu_x(B_r(Px)))\right|^2{dr\over2\pi r}.
\]
Choose \(r_-=h_1\log(1/h_1)\), \(r_+=1/\log(1/h_1)\). The two estimates (501.3) hold uniformly throughout this interval by their sequential form. Division by \(h_1^2\log(1/h_1)\) proves (501.1).

If (501.2) failed, a sequence with quotient tending to zero could be taken approaching a fixed boundary point by compactness. Proposition 500 forces the distances to be comparable and thus both to tend to zero. Passing to a subsequence with limiting ratio, zero limiting energy requires equal transverse projections and ratio one. The exposed contact conclusion of source 27, fact e069ec44db95bf21 used in Proposition 473, gives transversality at every such simultaneous point for a distinct match. This contradicts (501.1). The hypothesis that the full energy should tend to zero faster, or remain bounded along a singly exposed wall, is not a consequence of (498.1).
