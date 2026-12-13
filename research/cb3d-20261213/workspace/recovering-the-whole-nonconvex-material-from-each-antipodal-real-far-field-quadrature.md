# Complete material recovery from one antipodal quadrature when the smooth wall has no analytic germ

## Statement

Use the original three-dimensional sound-soft problem with arbitrary prescribed \(k>0,d\in S^2\), the coefficient-one plane \(p=e^{ikd\cdot x}\), and the outgoing normalization \(s(r\theta)=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). The solid \(A\) is nonempty, bounded and connected, with compact connected smooth embedded one-sided complete wall and connected own exterior \(G_A=\mathbb R^3\setminus\bar A\). For any \(|\zeta|=1\), define from the one measured column
\[
 JF(\theta)=\overline{F(-\theta)},\qquad V_\zeta(\theta)
             =\tfrac12\big(\zeta F(\theta)+\bar\zeta JF(\theta)\big).
\]
Choose \(V=F\), or just **one** \(V=V_\zeta\). By a carrier we mean the support \(K\) of any compact real-space complex distribution with exactly the outgoing far coefficient \(V\) at \(k\). Let \(K^*\) be the complement of the unbounded component of \(\mathbb R^3\setminus K\), and let \(S(V)=\bigcap_K K^*\). The zero datum admits the empty carrier. These constructions and the Helmholtz germ at infinity use only \(V\) and \(k\).

For every such experiment and choice of \(V\) one has the equivalence
\[
 S(V)=\bar A \quad\Longleftrightarrow\quad
 \partial A\text{ has no nonempty real analytic open patch}.               \tag{1}
\]
When the right side holds, the complete open set reachable from infinity by real-space analytic continuation of the outgoing germ of \(V\) is precisely \(G_A\), and continuation there is single-valued. Its complement thus reconstructs the full closed material, including any handles and nonconvexities. This is an exact-data characterization; it supplies no noise or finite-computation bound. Every other original obstacle at the same experiment with this measured \(V\) contains \(A\). If two obstacles with this wall regularity have the same \(V\), they coincide. Whether there can be a strictly larger original realizer of another regularity is left open.

In this case every continuous path \(\gamma:[0,\infty)\to\mathbb R^3\) tending to spatial infinity satisfies
\[
 \gamma([0,\infty))\cap\bar A\ne\varnothing
       \quad\Longleftrightarrow\quad
 \gamma([0,\infty))\cap K\ne\varnothing\quad\hbox{for every carrier }K .
                                                                         \tag{2}
\]
In particular \(\pi_{v^\perp}\bar A=\bigcap_K\pi_{v^\perp}K\) in every direction \(v\), as sets of projected points, including projection holes. In fact every ray meeting \(\bar A\) meets every carrier. For a general smooth wall the same one-sided ray or path implication is valid whenever its last contact with \(\bar A\) is at a nonanalytic wall germ.

## Proof

**The outgoing field for a real quadrature.** Denote by \(U=p+s\) the physical total. For \(V=F\) the outgoing field \(s\) in \(G_A\) and the entire background \(p\) give \(U\). To track \(V_\zeta\), put \(b=k/(16\pi^2)\), \(h(\omega)=-ib\bar\zeta JF(\omega)\), and let
\[
 B_\zeta(x)=\Re(\zeta p(x))+\int_{S^2} e^{ik\omega\cdot x}h(\omega)\,dS_\omega .
\]
This is an entire Helmholtz field (in real space and after complexification of the two plane phases). The field
\[
          w_\zeta(x)=\Re(\zeta U(x))-B_\zeta(x),\qquad x\in G_A,
\]
is outgoing and has coefficient \(V_\zeta\). Indeed stationary phase on the sphere gives the Herglotz term the leading asymptotic
\[
 \frac{2\pi}{ik r}\big[e^{ikr}h(\theta)-e^{-ikr}h(-\theta)\big]+O(r^{-2}).
\]
The radial derivative has the differentiated leading terms with \(O(r^{-2})\) error. These formulas follow by localization at the two nondegenerate poles or the usual spherical harmonic expansion; \(F\) is analytic on the sphere. The incoming term cancels exactly the one from \(\bar\zeta\,\overline s/2\), the outgoing coefficient left is \((\zeta F+\bar\zeta JF)/2\), and the Sommerfeld condition follows. The real function \(\Re(\zeta U)\) vanishes on the wall and cannot be identically zero on any open subset of \(G_A\), by unique continuation and its nonzero incident quadrature with a decaying scattered correction at infinity. For \(V=F\) one may take \(\Re U\) when one real function is needed.

Each chosen datum has a carrier supported on \(\partial A\). For \(F\) this is the physical boundary source, obtained by applying \(-\Delta-k^2\) distributionally to the scattered field outside and \(-p\) inside, or by the exterior Green formula. If a compact distribution \(\mu\) has shell transform \(F(\theta)=\langle\mu,e^{-ik\theta\cdot x}\rangle\), its conjugate has shell transform \(JF\). Thus the corresponding real projection of the wall distribution gives \(V_\zeta\). Connectedness of \(G_A\) now gives \(S(V)\subset\bar A\).

**Continuation at a wall point.** An outgoing germ continued from infinity along an exterior path agrees with its just described physical branch as long as the path stays in \(G_A\), by analytic unique continuation. If continuation along such a path reaches a full neighborhood of an endpoint \(y\in\partial A\), it agrees with the physical branch in a one-sided wall chart there. Indeed the open fluid side of a sufficiently small chart is connected, and agreement on one open subset continues over that side. Adding the entire background and taking the real part gives a nonzero real analytic germ whose zero set contains the smooth wall near \(y\). The zero variety has dimension exactly two: it contains the smooth two-dimensional wall and a nonzero real analytic germ has zero set of dimension at most two. By Malgrange's equal-dimension theorem the smooth wall is real analytic at \(y\); no nonvanishing normal derivative is required. The theorem is recalled explicitly in [Lebl, *Levi-flat hypersurfaces with real analytic boundary*](https://arxiv.org/abs/0710.3801).

Conversely at any analytic wall germ \(y\), local analytic boundary regularity applied to the homogeneous Helmholtz Dirichlet problem gives a real analytic extension of \(U\) across a smaller wall disk, with its Helmholtz equation preserved by continuation. It applies to both real components with zero analytic boundary data on the one-sided analytic boundary chart. Hence the relevant outgoing branch, either \(s\) or \(w_\zeta\), extends there as well. [Morrey and Nirenberg, *On the analyticity of the solutions of linear elliptic systems of partial differential equations*](https://doi.org/10.1002/cpa.3160100204)

Inside this disk move the smooth wall a small distance inward with a nonnegative smooth bump positive at \(y\), supported compactly within the region of continuation. A collar diffeomorphism realizes this as a smaller smooth solid \(A'\) with connected exterior, \(\bar A'\subset\bar A\), \(y\in G_{A'}\). The moved patch can be chosen so small that the whole added fluid is in the continuation chart and its original fluid side is connected. The outgoing solution is consequently single-valued in \(G_{A'}\), agreeing on the overlap with the original exterior. Set this field to zero inside \(A'\) and take \(-\Delta-k^2\) of the piecewise locally integrable field. The resulting compact distribution is supported on \(\partial A'\), allowing both single and double layers, and its outgoing potential agrees outside with that extended field by uniqueness of the entire outgoing homogeneous solution. Thus \(y\notin S(V)\). This proves that any analytic wall patch prevents equality in (1).

**No wall point admits continuation.** Assume now the wall has no analytic germ. Every point in \(G_A\) is reached from infinity within the connected \(G_A\), with the explicit single-valued branch above. A continuous path admitting analytic continuation from infinity into \(\bar A\) would hit \(\partial A\) for the first time. Continuation to that point would give the full analytic neighborhood just excluded. Thus the set of all reachable real points is precisely \(G_A\). Equivalently one may continue the uniquely determined outgoing exterior germ through overlapping real neighborhoods in which its Taylor series converge. The complex background \(B_\zeta\) was used to prove this fact. It is not required to continue the germ of \(V_\zeta\).

For any carrier \(K\), its exterior potential is analytic in \(O_K=\mathbb R^3\setminus K^*\) and shares the germ by Rellich's lemma. Every point in the connected \(O_K\) is therefore reachable. Hence \(O_K\subset G_A\), giving \(\bar A\subset K^*\) for every \(K\) and equality in (1). In particular \(V\) cannot be zero in this case. For any other legal realizer \(B\) with the same chosen \(V\), its wall source gives \(S(V)\subset\bar B\) by the first step. Regular openness of the one-sided smooth solids then gives \(A\subset B\). With both walls lacking an analytic patch, (1) gives equality.

**Paths and shadows.** If \(\gamma\) meets \(\bar A\), there is a last point of contact at finite parameter since \(\gamma\) tends to infinity and \(\bar A\) is compact. This point is on the wall and the remaining tail lies in \(G_A\). If a carrier misses that tail including its endpoint, the carrier's compact-source potential can be continued from infinity down the tail into a full neighborhood of the endpoint, where the attached-background argument would force an analytic wall germ. This proves the one-sided assertion for any nonanalytic contact and the forward implication in (2). If the path misses \(\bar A\), the actual wall carrier misses it. A line meeting \(\bar A\) has a last contact in either oriented direction and its subsequent ray meets every carrier; the actual wall carrier gives the reverse inclusion for projections. This proves (2) and the shadow formula. The filled supports used here are the nonconvex supports in the sense discussed by [Kusiak and Sylvester, *The scattering support*](https://doi.org/10.1002/cpa.3038).
