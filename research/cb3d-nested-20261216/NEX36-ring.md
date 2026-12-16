# NEX36-2. Uniform obstruction to removing the incident correction in the R970 construction

We strengthen NEX36-1. The first result concerns genuine corrected full walls, not just finite sampling or a source representation. The second removes an angular norm assumption from (1) there. Both are uniform as the ring radius $R\to\infty$.

Take the original three-dimensional unit-amplitude plane with $k=1$ after coordinate dilation, $d=e_z$. The meridian coordinate is $a=(u,z)$ with $\rho=R+u$. Keep a fixed compact interval of the planar parameters $f$ of R970, all fixed meridian comparison disks and the three local nodal graphs of $V_f$ in that construction. The essential reference properties are that $V_f$ is even in $z$, its graphs are uniformly simple and separated, and the three-dimensional local solutions $V_{f,R}$ on a larger disk converge uniformly there on smaller compacts with every fixed number of derivatives. Use a comparison disk strictly containing all graphs and some vertical exterior patches above and below them.

There exist a sufficiently small fixed tolerance $\epsilon>0$ and constants $R_0,c_0,c_1>0$, $N_0$, such that the following hold for $R\ge R_0$. As in R970 consider an actual axial field $U$ on the comparison tube outside an inner source region, solving the genuine three-dimensional Helmholtz equation. The field extends in the actual exterior to infinity as specified separately below. Require that $W=\Re U$ have an axial Helmholtz extension to the comparison disk (including the enclosed first graph) with
\[
                          \|W-V_f\|_\infty<\epsilon                   \tag{1}
\]
there. The three selected zero curves of $W$ are its three regular perturbed graphs; let $A,B$ be the solids enclosed by the first and third. The normal derivative and graph estimates follow on smaller disks from (1). The tolerance can equivalently be imposed relative to $V_{f,R}$ by increasing $R_0$ and decreasing $\epsilon$. No symmetry of the actual walls is required beyond axial symmetry.

* If $U=p+Hh+s$ in the exterior of $B$ with $s$ outgoing and $U=0$ on the **entire** third wall, then
\[
                       \|h\|_{L^2(S^2)}\ge c_0\sqrt R .             \tag{2}
\]
Here $Hh$ is the entire additional incident wave of R970. For a finite angular measure correction in place of $h\,dS$, its total variation must be at least $c_0$. These conclusions also hold for general angular corrections when the full total is axial, by averaging. In particular adding arbitrarily many resonances or interior loads cannot reduce this correction to zero while (1) holds. For $p$ alone an exact wall is impossible.
* If $U=p+s$ in the full exterior of $A$, $s$ outgoing, with the Helmholtz equation there, no boundary condition is imposed except that $U$ vanish at $N$ distinct meridian points of the third graph. For the signed shell energy one has
\[
            \frac{1}{2\pi R}\int_{B\setminus\bar A}
                         (|\nabla U|^2-|U|^2)\,dx\ge e^{c_1N},
                            \qquad N\ge N_0.                         \tag{3}
\]
We take finite shell $H^1$ norm here as is automatic in R970. There is no bound assumed on the far field or any source. In (3) an admissible real quadrature extension need not represent the imaginary quadrature in the central region.

These restrictions concern an attempted construction, not an additional hypothesis in the general strict-nesting problem. In particular (1) is the small tolerance freely available when producing the three regular graphs of R970. It is not deduced for an arbitrary hypothetical match.

## 1. Exact three-dimensional kernel and the relevant limit

We give details because treating an axial wave at a large radius as an outgoing planar wave without controlling the remote side of the torus could give a wrong sign or an unbounded error. Write $b=(v,h_0)$ for a source meridian variable in a fixed disk. Set $d_0=|a-b|$ and $L=2\sqrt{(R+u)(R+v)}$. Integrating the three-dimensional outgoing kernel against the true azimuthal measure $(R+v)\,d\phi$ gives
\[
 G_R(a,b)=\frac1{2\pi}\sqrt{\frac{R+v}{R+u}}
       \int_0^L
       \frac{e^{i\sqrt{d_0^2+t^2}}}{\sqrt{d_0^2+t^2}}\,
                    \frac{dt}{\sqrt{1-t^2/L^2}} .                  \tag{4}
\]
This follows from the squared distance $d_0^2+L^2\sin^2(\phi/2)$ by setting $t=L\sin(\phi/2)$ on the half-turn. If $n_b$ is the meridian normal, the double-layer kernel is
\[
                D_R=\partial_{n_b}G_R-\frac{(n_b)_v}{R+v}G_R,      \tag{5}
\]
since the azimuthal measure itself is not differentiated in a double layer.

The limit kernel is
\[
 G_\infty(d_0)=\frac1{2\pi}\int_0^\infty
        \frac{e^{i\sqrt{d_0^2+t^2}}}{\sqrt{d_0^2+t^2}}\,dt
       =\frac{e^{id_0}}{2\pi}\int_0^\infty
               \frac{e^{is}\,ds}{\sqrt{s(2d_0+s)}} .              \tag{6}
\]
It is the outgoing two-dimensional fundamental solution. Indeed the first integral is the integral of the free three-dimensional kernel in one real coordinate; differentiating on compact sets off zero and integrating the transverse second derivative gives the planar homogeneous equation. The near part has leading $-(2\pi)^{-1}\log d_0$ and radial derivative $-(2\pi d_0)^{-1}+O(1)$ by separating the Newton kernel and the remainder on $0<t<1$. The remaining tail and its first derivatives are bounded by oscillatory integration by parts. The second integral gives $G_\infty=O(d_0^{-1/2})$ and $(\partial_{d_0}-i)G_\infty=O(d_0^{-3/2})$ at infinity: use absolute integration on $0<s<1$ and integrate by parts on $s>1$ with the positive decreasing amplitudes and their differentiated versions. This verifies the sign and strength of the singularity and the outgoing condition.

For fixed upper bound on $0<d_0\le C$, the integral in (4) minus that in (6), with the common factor $1/(2\pi)$ suppressed, is $O(L^{-1/2})$. The same bound holds on differentiating the difference in $d_0$, and on differentiating it in $L$ at fixed $d_0$. Here are details.

On $0<t<L/2$ let $m(t)=(1-t^2/L^2)^{-1/2}-1$. It is $O(t^2/L^2)$ and $m'=O(t/L^2)$. Use $e^{i\sqrt{d_0^2+t^2}}/\sqrt{d_0^2+t^2}=(it)^{-1}\partial_t e^{i\sqrt{d_0^2+t^2}}$. The endpoint at zero vanishes and the integral with $m$ is $O(1/L)$. Its $d_0$ derivative can be estimated absolutely before integration by parts by
\[
   C L^{-2} d_0\int_0^{L/2}
       \left(\frac{t^2}{d_0^2+t^2}
                     +\frac{t^2}{(d_0^2+t^2)^{3/2}}\right)dt
          =O(L^{-1}).
\]
Its $L$ derivative satisfies the required bound directly by the derivative of $m$ and the moving cutoff. The omitted infinite tail $t>L/2$ of (6) costs $O(1/L)$ by the same first integration by parts; both derivatives are $O(1/L)$ as well.

On $L/2<t<L$ of (4), put $s=t/L$. The phase is $\sqrt{d_0^2+L^2s^2}$, with derivative comparable to $L$, and the amplitude is $(s^2+d_0^2/L^2)^{-1/2}(1-s^2)^{-1/2}$. Its part within $1/L$ of one costs $O(L^{-1/2})$ absolutely, and on the remainder one integration by parts gives the same bound, since the amplitude endpoint size and integrated absolute derivative are $O(\sqrt L)$. The parameter derivatives satisfy identical estimates: after differentiation the additional smooth factors and their $s$ derivatives stay uniformly bounded on $[1/2,1]$. This handles the entire remote half of the azimuthal integral, including its upper square-root singularity.

Consequently $G_R\to G_\infty$ and $D_R\to\partial_{n_b}G_\infty$ in continuous-density integral-operator norm on a uniform smooth compact family of meridian curves. Indeed the prefactor in (4) is $1+O(R^{-1})$ with derivatives $O(R^{-1})$, and first derivatives of $L$ in $b$ remain bounded. On a common curve $|(b-a)\cdot n_b|\le C|a-b|^2$ near the diagonal, so the normal derivative of the logarithmic term is bounded there. The kernel error is bounded by
\[
                    C R^{-1/2} + C R^{-1}(1+|\log|a-b||)
\]
on such curves, with a common integrable upper bound in smooth parameters. The same convergence holds for separated compact sources and targets, with no logarithmic factor. On separated compacts the kernels are uniformly bounded and holomorphic also on a fixed small complex neighborhood in the **target** variables. To verify this replace the real $d_0^2$ by the squared bilinear distance. It has positive real part there by clearance. The imaginary part of $L$ is bounded independently of $R$ when the target is so perturbed. Write the finite integral on $0\le s=t/L\le1$ and use the same splitting estimates, with uniformly bounded exponential modulus in the far half. For $s\le 1/2$ the substitution $t=Ls$ follows a short-angle straight complex segment; the same integration by parts bounds its tail away from 0 uniformly, since $|\sqrt{d_0^2+L^2s^2}|\ge c(1+R s)$ and the imaginary part of the square root is bounded. On this segment the integral and its source derivatives are uniformly bounded: up to $s=1/R$ this follows directly from clearance, and above that value the amplitude and its first parameter derivatives have size $O(1/s)$ with $s$ derivatives $O(1/s^2)$ while the phase derivative has size $\gtrsim R$. A single integration by parts gives $O(1)$. These representations agree with the holomorphic continuation of (4) by equality on the real patch. In particular all separated normal derivatives used below are controlled.

## 2. Actual exterior solution and uniform reflection gap

For definiteness represent a scattered solution for a given boundary trace by a double layer minus $i$ times a single layer. Its exterior trace is $(\frac12 I+D_R-iG_R)$ in the standard principal boundary integral convention; the measures $ds_b$ in meridian arclength are implicit. The same formula holds at infinity with the kernels of (6). We recall the argument for invertibility. The integral terms are compact on continuous densities, by cutting off the uniformly integrable diagonal singularity and approximating continuous kernels. A null trace gives an identically zero exterior solution by outgoing Dirichlet uniqueness. Standard single- and double-layer jumps then give the homogeneous interior impedance condition with nonzero imaginary coefficient. Green's identity forces zero trace, hence zero Cauchy data and zero density. One may equivalently start with smooth null densities by the usual weakly singular kernel regularity on smooth curves. Thus Fredholm inversion holds both for the planar limiting operator and for the physical axial operators. In the three-dimensional case this is the invariant restriction of the true closed-wall operator. No agreement of nonaxial components is being postulated.

For any smoothly convergent family of profile graphs, pull the integral to a fixed parameter circle. Section 1 and the near-diagonal cutoff show convergence in operator norm to the appropriate limiting operator, and evaluation off the wall converges on separated patches. The inverses therefore stay bounded, uniformly on compact families. In particular the pure outgoing totals for meridian curves tending to a reference third ellipse at radii tending to infinity converge on the comparison patches to the planar outgoing totals for the ellipse. The plane remains exactly $e^{iz}$ under this change of coordinates. The ordinary exterior trace-to-patch operators on the same families are uniformly bounded.

On any such limiting ellipse the difference of $\Re U[p]$ at a patch and its $z$-reflection is nonzero by precisely (2) of NEX36-1. In the plane the real outgoing uniqueness used in that argument follows also from the outgoing real-axis expansion and the incoming one obtained by conjugation. For contradiction to uniformity, take $R_j\to\infty$, $\epsilon_j\downarrow0$ in (1), and parameters tending to some $f_*$. By local elliptic estimates the third real zero graphs tend smoothly to that limiting third ellipse. Take a fixed small patch above the ellipse and its reflection inside the comparison disk and away from all late walls. The actual pure response must tend to the response for the ellipse there, whereas $W_j$ has reflection difference tending to zero. It follows by contradiction that for some fixed sufficiently small $\epsilon$ and large $R_0$ the estimate (3) of NEX36-1 holds uniformly on a finite list of such patches, with a fixed positive right hand side. The same conclusion applies for all small enlargements of these data after choosing strict margins. Local smooth compactness for bounded intervals of $R$ follows from (1) and elliptic interior estimates on smaller disks. Thus the exterior maps just discussed have uniform bounds for all the needed graphs and patches.

When $U$ has a prescribed full third zero wall with additional illumination $Hh$, its difference from $U_B[p]$ is exactly the total for $Hh$. It is bounded on the patches by $C\sup |Hh|$ on the third graph and the patches together, by that uniform exterior bound. For an axisymmetric angular density one has
\[
  Hh(R+u,z)=2\pi\int_{-1}^1 h(t)e^{itz}
                  J_0((R+u)\sqrt{1-t^2})dt .
\]
The elementary bound $|J_0(s)|\le C(1+s)^{-1/2}$ follows from its angular plane-wave average by removing intervals of length $s^{-1/2}$ around the two stationary points and integrating by parts on the remainder. Therefore the squared $L^2(dt)$ norm of the kernel is $O(1/R)$ by integrability of $(1-t^2)^{-1/2}$. This proves (2), and the measure bound follows directly from the real modulus of each plane. The pressure or spectrum in the interior cannot change this exterior lower bound.

## 3. Uniform signed shell control

In meridian variables let
\[
 T^2=\int_{\Omega^{\rm mer}}
      (1+u/R)(|U|^2+|\nabla_{u,z}U|^2)\,du\,dz,\qquad
 E=\int_{\Omega^{\rm mer}}
      (1+u/R)(|\nabla_{u,z}U|^2-|U|^2)\,du\,dz .
\]
The physical three-dimensional integrals are exactly $2\pi R$ times these expressions. Here and below take $U=p+s$, without an extra incidence. We have
\[
                         T^2\le C(1+E_+).                           \tag{8}
\]
In contrast with NER-2, the real part bound in (1) permits removal of any far-field norm assumption. Suppose that (8) fails. Divide the fields by $T\to\infty$, pass to smoothly converging meridian walls, and take either a finite limit of $R$ or $R\to\infty$. On the limiting meridian shell take a weak $H^1$, strong $L^2$ subsequential limit using the same domain identification as in NEX36-1. The normalized real part tends uniformly to zero. On a fixed interior intermediate curve and its neighborhood the Cauchy data converge smoothly by elliptic estimates. The outgoing Green formula there, after the incident contribution tending to zero is removed, gives a genuine outgoing extension beyond this curve by (4)–(6) and the corresponding compact finite-radius formula. At a finite limit this is a three-dimensional outgoing solution. At an infinite radius it is an outgoing planar layer solution. Its real part vanishes initially on a nonempty open part of the shell and therefore on the entire connected exterior of the intermediate surface. A purely imaginary outgoing field must vanish. Continuation annihilates the whole shell limit, contradicting the vanishing normalized positive signed energy exactly as in (5) of NEX36-1. This proves (8).

Uniform analytic strips for the selected graphs require no assumption that the $Hh$ representation of $W$ is angularly bounded. Indeed (1) controls $W$ on the real comparison disk, and on any fixed inner disk its corresponding three-dimensional field solves the constant-coefficient Helmholtz equation on uniform interior balls. The coordinate $R+u$ remains positive and these balls are contained in the revolved comparison domain. Green's formula on a smaller ball and interior estimates give bounded analytic continuation to uniform small complex patches. The radial implicit theorem as in NEX36-1 now gives the uniform strips. Apply (8), interior Cauchy estimates and the separated complex target bounds of §1 to the actual outgoing solution beyond a fixed intermediate curve in each compact parameter patch. This proves (6) of NEX36-1 with the present normalized $E$. The trace lower bound (4) there follows again from the uniform reflection gap and the pure outgoing exterior maps. The strip zero estimate proves (3).

These conclusions do not assert a lower cost when the reference evenness error is allowed to exceed the chosen tolerance, nor when the reference meridian grows without a common housing. They rule out turning the indicated R970 approximation into a full pure matching pair by increasing the number of exact controls or by enlarging the ring radius with this same limiting design. The two physical signs of the corrected experiment are kept in (2). The mixed walls of R998 do not provide an example contradicting either estimate.
