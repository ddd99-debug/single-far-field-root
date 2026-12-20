# Can other chambers cancel the nonplanar illumination?

HM author theorem for (O4). Copies of a given chamber may scatter into one another under the single prescribed plane. A local pole does not by itself block a collective solution. In fact the leading field of one opening at another decays only as the inverse distance. We keep that entire interaction. A positive angular test and a separate estimate for the vertical derivative resolve the problem below for an arbitrary number of apertures. The constants do not depend on the number or diameter of the array.

## 1. The result

Work at a fixed $k>0$ with prescribed incidence $p=e^{ikd'\cdot u}$, $d'\in S^1$. Take any fixed finite list of smooth graph openings $f^{(b)}$ over round planar disks, each zero at its rim with unit outward radial derivative. For each isolated graph let $\mathcal V_b$ be the entire kernel (O2) and let $\mathcal P_b=\mathcal B\mathcal V_b$ be its planar primitive space. Assume
$$
 \begin{gathered}
  G\in\mathcal P_b\ \Longrightarrow\
    G(u)=\int_{S^1} e^{ik\theta\cdot u}\,d\alpha(\theta)
            \quad\text{on the disk,}\\
    \alpha\ \text{a finite complex measure with }
                          \alpha(\{d'\})=0 .                      \tag{D20}
 \end{gathered}
$$
There is no hypothesis on multiplicity. In particular **every radial opening** meets (D20), as does every graph with zero kernel. A more general strict inequality below can replace (D20), and in particular allows a nonzero atom.

**Theorem.** There exist a finite $L_0$ and open smooth neighborhoods of the reference graphs on their respective disks such that no finite nonempty collection of members centered at mutual distances at least $L_0$ can satisfy (O4) on the union of the disks. The members may be chosen independently and arbitrarily often. For a finite list of radial graphs this holds simultaneously for all $d'$. No common neighborhood size is asserted over all possible lists. In particular, taking the radial seed of guide-iteration.md, it is impossible to replace the added uniform circular wave in (C15) by the scattering of any number of sufficiently separated members sufficiently near that seed, with the genuine plane as the only external input.

More precisely put $f=f_i$ on the disks translated by centers $y_i$ and zero on the rest of the mirror. The negative subgraph $x<f$ must be contained in the own fluid, the disk graph patches must be genuine wall and the plane outside the closed disks must be visible in the unbounded common fluid. For arbitrary legal mirror completions with these properties the complete complex far fields cannot agree. The theorem allows true bounded common-fluid components over the disks and does not require fields in them to agree. Only the restriction of oblique.md §1 is used. There is no condition on whether the openings of a given assembly are related by a further reflection. In the single-opening case the large-spacing condition is vacuous.

## 2. Even extension, local radiation, and signs

Use the lower-domain mixed total $U$ and suppose its vertical derivative $V$ is an energy solution of (O2) for the actual pure incidence. A genuine physical mirror match has this property. Coordinates on each local disk are relative to $y_i$; write $J_i=\sqrt{1+|\nabla f_i|^2}$ and use normal $\nu$ out of the lower domain. Then
$$
       q_i=\partial_\nu U=J_i V|_{f_i},\qquad
       m_i=J_i q_i,\qquad \rho_i=2 m_i .
$$
The pressure equality follows by differentiating the zero graph trace. In the energy case the traces on the open graph follow by local regularity and are in $L^2$ up to the edge by the trace bound for $V$. Write $\mu_i$ for the even sum of the two measures $m_i(u)\,du$ on $x=\pm f_i(u)$. Put
$$
    W_i=\Phi_k*\mu_i,\quad F_i(\omega)=\widehat{\mu_i}(k\omega),
         \quad \Phi_k(X)=\frac{e^{ik|X|}}{4\pi|X|}.
$$
We use the Fourier sign minus. In particular $F_i(0,\theta)=\widehat{\rho_i}(k\theta)$. On the negative end the exact field is
$$
               U=p+\sum_i W_i(x,u-y_i).                           \tag{D21}
$$
Indeed extend $U$ by zero above the graph and add its reflection, each term supported on its own side of the folded surface. On the exterior plane the two traces agree and their Neumann data vanish. The resulting distribution has source $\sum_i\mu_i$ translated by the centers for $-\Delta-k^2$, by Green's identity. The sign is positive since the boundary term on a Dirichlet face is the test times the outward normal derivative. There is no edge source, as follows by cutting off near the circles using the logarithmic energy cutoffs of oblique.md and the integrable face pressures. The extended field minus the plane is outgoing on the full free end, so the representation follows by outgoing uniqueness. This argument adds two copies in the positive part of a chamber when the copies overlap. It never equates them.

For an **isolated** kernel element $V$, use $G=\mathcal BV$ and $U=G+W$ in the opening, where $W$ is its primitive outgoing at the negative end. Here $G$ is initially defined only on the disk. One has $W=W_i$ on the negative end and
$$
            \Im(\rho_i,G)_{L^2(D_i)}
                        =-\frac{k}{16\pi^2}\int_{S^2}|F_i|^2<0
                                    \qquad (V\ne0).                \tag{D22}
$$
Inner products conjugate the first entry. To see these claims, the proof under (D20) uses (D21) with the corresponding entire $G$ as incident wave. For the more general version it suffices to extend $W$ alone by its reflected copy, using the following rule at each horizontal point:
$$
  W^{\rm ext}(x,u)=
      {\bf1}_{x<f}U(x,u)+{\bf1}_{-x<f}U(-x,u)-G(u)
                    \qquad (u\in D_i).
$$
Off the disk use the ordinary even extension of the negative $W$. At $x\ne0$ near each rim point with that nonzero $x$, exactly one copy is present, so $G$ cancels and there is no side source. The rule is locally $H^1$ through the rim. Indeed on the disk $W$ and $U$ are locally $H^1$ up to the graph and $G\in H^1(D_i)$, by evaluating the difference of the two primitives on a fixed negative plane and integrating vertically. Equivalently $G=-W|_{f_i}$, with horizontal derivatives obtained by integrating $\nabla_u V$ and taking the trace of $V$ times the graph slope. On the open cylinder the zero extensions across the Dirichlet graphs are $H^1$. Glue at the disk side by the equal traces almost everywhere. Thus the same cutoff argument gives $W^{\rm ext}=W_i$.

On the positive part $f_i>0$ this extended field on the graph equals $-G+U(-f_i,u)$ and on the rest it is $-G$. The integral
$$
              \int_{f_i>0}\overline{m_i(u)}\, U(-f_i,u)\,du
$$
is real: apply Green's identity between $U$ and its reflection on $-f_i<x<f_i$. One field vanishes on the upper graph, the other on the lower graph, and the two remaining terms are conjugates. For a possibly irregular interior zero contour one can instead integrate over the cylinder on the disk using the two zero extensions of the Dirichlet fields. Their distributional sources on the separate faces pair with the opposite extended traces, giving the same result. In detail insert a horizontal cutoff equal to one except within distance $\delta$ of the rim and an axial cutoff beyond the largest height. The commutator terms at the rim contain an undifferentiated field on the overlap, bounded there in $L^2$ by $C\delta$ times the $L^2$ norm of its vertical derivative there, by the vanishing on its own graph. Cauchy–Schwarz makes the error tend to zero. Taking imaginary parts in $(\mu_i,W_i)$ now proves (D22) by the identity
$$
    \Im\Phi_k(X)=\frac{k}{16\pi^2}\int_{S^2}e^{ik\omega\cdot X}\,d\omega.
$$
All pairings of these compact graph measures with the single layers are legitimate, by the trace theorem or the planar bound by $C/|u-v|$. Vanishing far field gives zero primitive on the end by Rellich and then zero derivative everywhere. This proves strictness. A graph with $f_i>0$ on a hidden aperture thus contributes an extra real term that must be retained before taking imaginary parts.

## 3. A planar test that kills exactly the specified direction

For a real nonnegative trigonometric polynomial $h$ on the direction circle with $h(d')=0$, define $\psi=\Psi_h\rho$ supported in the disk by requiring
$$
         \widehat\psi(k\theta)=h(\theta)\widehat\rho(k\theta).
                                                                    \tag{D23}
$$
Use the minimum planar $L^2$ norm choice. It exists for our data and
$$
        \|\psi\|_2\le C_h\sum_{j=0}^{s}\|\partial_\ell^j\rho\|_2,
                          \qquad s=\deg h .                       \tag{D24}
$$
Indeed in the angular character $n$ the planar Fourier restriction is a scalar functional on the radial coefficient with kernel $2\pi(-i)^n J_n(kr)$ in measure $r\,dr$, by the exponential series. Its norm is $2\pi\|J_n(kr)\|_{L^2(rdr)}$. On a disk of radius $R$ the latter norm without $2\pi$ is comparable, for large $|n|$, to
$$
       \frac{R(kR/2)^{|n|}}{|n|!\sqrt{2|n|+2}} .
$$
Use the defining series with relative remainder $O(1/|n|)$ uniformly, and positivity of the norm for every finite order. A shift by at most $s$ therefore increases the minimum inverse cost relative to the original coefficient by at most $C_s(1+|n|)^s$. Summing by Parseval proves (D24) and gives an explicit linear choice. This is the place where we use **round** local disks. The graphs need not be radial.

For each isolated kernel require the strict test
$$
        \Im(\Psi_h\rho,G)<0\qquad\text{for every nonzero }V         \tag{D25}
$$
with a common $h$ for the list. This condition can replace (D20). The angular derivatives in (D24) exist by rotation regularity, proved below. Under (D20), take
$$
                  h(\theta)=1-((1+\theta\cdot d')/2)^n .
$$
By (D23) the pairing is $\int h(\theta)\overline{F_i(0,\theta)}\,d\alpha(\theta)$, tending to $(\rho,G)$ by dominated convergence. This is uniform on unit vectors in each kernel by finite dimensionality: choose representing measures for a basis and apply convergence entry by entry. Thus (D22) gives (D25) for a single sufficiently large $n$.

For radial graphs the finite-dimensional primitive space is rotation invariant, hence a finite sum of angular characters. Angular projection by averaging preserves the space, and infinitely many nonzero such projections would contradict its dimension. Each regular planar solution at order $m$ is a multiple of $J_{|m|}(kr)e^{im\ell}$ and therefore has a smooth circle density. This proves (D20). The preceding convergence is uniform over $d'$ in this case since the densities are uniformly bounded for unit vectors. One can also take $h=1-\cos(n(\ell-\ell_{d'}))$ for $n$ greater than twice the largest angular order in the finitely many kernels. The wall pressure of an isolated kernel has the same allowed angular orders by injectivity and equivariance of its primitive. Thus angular orthogonality gives exactly (D22) in (D25).

## 4. Vertical derivatives of a putative many-body solution

Suppose the theorem fails. Use a sequence with $L\to\infty$ and local graphs approaching their respective references uniformly over sites in smooth norms. This is sufficient to prove the existence of fixed neighborhoods: take shrinking basic neighborhoods, controlling derivatives through an increasing order. The argument uses only finitely many orders once $h$ is fixed. For simultaneous radial directions take the uniform tests just proved.

Choose fixed equal truncation radii greater than all local graph sizes, with a free collar, and retain the upper graph parts in the truncated lower problems. Write $V_i$ for the translated restriction of the **actual** $V$. Pull it back to the corresponding reference domain with a smooth vertical displacement supported off the outer collar and zero on the exterior plane. Divide the entire equation by the positive number $(\sum_i\|V_i\|_{H^1}^2)^{1/2}$ in these coordinates, so henceforth the sum of these squares is 1. The number cannot be zero: a solution independent of $x$ would coincide with the incident field by decay, violating the wall. Denote the divided incident coefficient by $a$. It can be arbitrarily large. It will be annihilated exactly, without an estimate of its size. The same scaling applies to all pressures and sources. By the trace theorem
$$
                 \sum_i(\|\rho_i\|_2^2+\|\mu_i\|_{\rm TV}^2)\le C .
$$

At the lower truncating hemisphere the exact boundary defect of $V_i$ relative to the odd outgoing map is caused solely by
$$
          E_i(X)=\sum_{j\ne i}\partial_x W_j(x,u+y_i-y_j).
$$
Indeed the derivative of the incident wave vanishes, and the self term is odd outgoing outside its own enclosing sphere. By (S6) of hm95-sparse.md,
$$
                \sum_i\|E_i\|_{C^p(B)}^2=o(1)                     \tag{D26}
$$
on a fixed ball $B$ containing the whole local truncation, for each fixed required $p$. The constant does not involve the number of sites. In particular, the defect $(\partial_r-\Lambda^-)E_i$ tends to zero in the squared-sum boundary dual norm with any fixed number of angular derivatives, by oddness and the sphere bounds. Each pulled-back variational operator converges uniformly in operator norm to its reference Fredholm operator by the smooth coordinate change in (O3). The distance in energy to the corresponding closed kernel is bounded by the norm of the residual times a fixed constant, by the bounded inverse on a closed complement. Hence there are isolated vectors $V_i^0$ in the respective reference kernels, possibly zero, with
$$
                 \sum_i\|V_i-V_i^0\|_{H^1}^2=o(1).                 \tag{D27}
$$
All comparisons in this formula are in the common coordinates. Their squared norms sum to $1+o(1)$. In particular, if all reference kernels vanish, the argument has already ended in a contradiction.

For (D24) we need angular regularity with a uniform constant. The Gårding estimate for (O3) on each reference and on its small smooth neighborhood is
$$
          \|Y\|_{H^1}\le C(\|\mathcal L Y\|_{(H^1_{\rm test})'}
                                                        +\|Y\|_2),
$$
where $\mathcal L$ is the truncated variational operator. This follows by testing with $Y$, taking real parts and absorbing the compact trace term as in oblique.md. Use fixed rotational coordinates for differentiating, by first transferring every graph to the flat chart with graph height zero in the disk and plane zero outside it. Such a chart can be given by $x\mapsto x+\chi(x) f_i(u)$ below the plane with $1+\chi'f_i>1/2$ and $\chi=1$ near zero, taking the truncation large. The extension of $f_i$ by zero is Lipschitz, and every fixed number of its angular derivatives is uniformly Lipschitz since the rim is a circle. Thus derivatives of the volume coefficients under rotation are bounded. The graph pairing differentiates as a bounded form on the common zero-extended $H^{1/2}$ traces using smooth extensions of the disk gradients on the planar side. The sphere operator commutes with rotation.

Apply angular difference quotients to the pulled-back equation. A first quotient has controlled $L^2$ norm by the previous energy, and the commutator costs only that energy by these coefficient bounds. The differentiated data are bounded by (D26). Apply the estimate and pass to weak limits. Iteration after differentiating the lower-order equations bounds $\sum_i\|\partial_\ell^j V_i\|_{H^1}^2$ in these charts for every fixed needed $j$. This applies also to the isolated kernel vectors with their own norms. Formula (D27) gives convergence of the pressures in the squared-sum disk $L^2$ norm by the trace theorem and the smooth convergence of the graphs. In the flat chart the surface parameter is the same $u$. Uniform angular bounds one order higher and Fourier interpolation therefore give
$$
 \sum_i\big(\|\rho_i-\rho_i^0\|_2^2+
      \|\Psi_h\rho_i-\Psi_h\rho_i^0\|_2^2\big)=o(1).                \tag{D28}
$$
No inverse of an unbounded far-field map has been taken on arbitrary data.

## 5. The effective incidence on each opening

Fix a plane $x=-b$ below every graph and reflected graph, still well inside the local truncations over their disks. There (D21) is valid by the extension rule, and vertical integration to the true zero graph gives
$$
 \begin{split}
 G_i^{\rm eff}(u)&=a e^{ikd'\cdot(y_i+u)}
                  +\sum_{j\ne i}W_j(-b,u+y_i-y_j)\\
            &=-\int_{-b}^{f_i(u)} V_i(x,u)\,dx-W_i(-b,u).
 \end{split}                                                       \tag{D29}
$$
For the isolated vectors the second line using the reference graph and $V_i^0,W_i^0$ is exactly $G_i^0=\mathcal B V_i^0$. The integral operators there are bounded from local energy into disk $L^2$ uniformly and converge in norm after pullback: change the vertical variable by a smooth cutoff translation fixed at $-b$, and use Cauchy–Schwarz on each bounded fiber. The local layers use a smooth kernel at that plane with uniform separation. By (D27)–(D28)
$$
            \sum_i\|G_i^{\rm eff}-G_i^0\|_{L^2(D_i)}^2=o(1).
$$
Put $\psi_i=\Psi_h\rho_i$. Hence the signed sum
$$
               \mathcal J=\Im\sum_i(\psi_i,G_i^{\rm eff})          \tag{D30}
$$
is bounded **above** by a fixed strictly negative number for late members, by (D25), norm equivalence on the finitely many kernel unit spheres and (D27). This reasoning uses no bound on $a$. In the first line of (D29) the incident term drops out of (D30) identically, including the translation phase, by the exact character equation (D23).

## 6. The opposite sign from the full far field

For $i\ne j$ put $r_{ij}=|y_i-y_j|$, $\theta_{ij}=(y_i-y_j)/r_{ij}$, $\Omega_{ij}=(0,\theta_{ij})$. Set
$$
       A_{ij}(\omega)=\overline{F_i(\omega)}F_j(\omega).
$$
Expansion of the compact layers at the translated plane, followed by (D23), gives
$$
     \mathcal J=\Im\sum_{i\ne j}\frac{e^{ikr_{ij}}}{4\pi r_{ij}}\,
                         h(\theta_{ij})A_{ij}(\Omega_{ij})+o(1).
                                                                    \tag{D31}
$$
Here and below we justify the $o(1)$ on the whole sum. With $r=r_{ij}$ and bounded local offset $Z=(-b,u)-Y$, the distance is
$$
       r+\Omega_{ij}\cdot Z+
          (|Z|^2-(\Omega_{ij}\cdot Z)^2)/(2r)+O(r^{-2}).
$$
Thus after the displayed leading term the next term is $r^{-2} e^{ikr}$ times a smooth amplitude on the direction circle, with all fixed derivatives bounded by $C\|\psi_i\|_1\|\mu_j\|_{\rm TV}$ after integration, and the remaining absolute error has factor $Cr^{-3}$. The order-two amplitude is a finite sum of factors depending on receiver and source separately by the polynomial correction and the separated exponential. Expand each smooth factor in angular characters. Their coefficients divided by the respective data norms decay faster than any fixed power. Thus (S1) and absolute summation over the character indices yield $O(\log(2L)/L^2)$ times the product of the two squared-sum data norms (each square root taken). For the order-three errors use the packing estimate (S2) with dyadic summation at exponent three. Both estimates are uniform even for unbounded numbers of sites.

Choose $0<\eta<1/2$ and let $H_\eta(\omega)\ge0$ be a smooth extension of $h$ on the equator to a spherical belt $|\omega_x|\le\eta$, bounded by $\max h$, zero outside. Use a smooth cutoff in $\omega_x/\eta$ times the value at the normalized horizontal projection. Consider
$$
 \frac{k}{16\pi^2}\int_{S^2}H_\eta(\omega)
         \left|\sum_j e^{-ik\omega'\cdot y_j}F_j(\omega)\right|^2d\omega .
                                                                    \tag{D32}
$$
The diagonal part is $O(\eta)$ uniformly since $\sum_i\|F_i\|_\infty^2\le C$. For fixed $\eta$ the off-diagonal part equals the right side of (D31) up to $o(1)$. For clarity, use polar axis $\Omega_{ij}$ and $s=\Omega_{ij}\cdot\omega$, so area is $ds$ times the azimuthal angle measure. The integral of $H_\eta A_{ij}$ in azimuth is a smooth function of $s\in[-1,1]$ taking endpoint values $2\pi H_\eta(\pm\Omega_{ij})A_{ij}(\pm\Omega_{ij})$. Three bounded derivatives up to the endpoints follow by Taylor expansion of a smooth function in transverse Cartesian coordinates and cancellation of odd terms under circular averaging. For example expand through degree eight in $\sqrt{1-s^2}$ and differentiate the integral remainder through order three. The bounds use only fixed derivatives of each factor. The endpoint first derivative is a linear combination of derivatives through order two there, with smooth angular coefficients. One can take a global transverse frame along the direction circle using the vertical unit vector and its cross product with $\Omega_{ij}$.

Integrate against $e^{ikrs}$ three times by parts. After multiplication by $k/(16\pi^2)$ the leading term is
$$
  \frac{e^{ikr}h(\theta_{ij})A_{ij}(\Omega_{ij})-
            e^{-ikr}h(-\theta_{ij})A_{ij}(-\Omega_{ij})}
                                    {8\pi i r}.
$$
In the ordered double sum the second term in the numerator is the conjugate of the first with indices swapped. The next terms have factors $r^{-2}e^{\pm ikr}$ times separated smooth angular amplitudes by the derivative formula just given. Their sums tend to zero by (S1) and conjugation, exactly as for (D31), with constants depending on the fixed $\eta$. The remaining terms are absolutely controlled by $C_\eta r^{-3}\|\mu_i\|_{\rm TV}\|\mu_j\|_{\rm TV}$. This proves the claim about the off-diagonal terms.

By nonnegativity of (D32), $\liminf\mathcal J\ge-C\eta$. Let $\eta\downarrow0$ **after** the separation limit. This contradicts (D30). In particular the sign is obtained without assuming any small bound on the coherent $r^{-1}$ matrix. This proves the theorem.

## 7. What can be concluded when there is an atom?

In the one-dimensional case $G=e^{ikd'\cdot u}+cJ_0(k|u|)$ the integral in (D25) is
$$
          \Im\left(c\int h(\theta)\overline{F(0,\theta)}
                                      \frac{d\theta}{2\pi}\right).
$$
Thus an arbitrarily small nonzero admixture with a definite negative contribution somewhere would still obstruct a separated assembly of copies of that member. For the sufficiently large $|c|$ choices in guide-iteration.md the uniform exclusion follows already by proximity to a fixed radial seed. At the exact pure datum the expression would be zero for every allowed $h$, and this test gives no contradiction. The proof explains the role of the missing incoming measure rather than excluding a genuine plane solution by fiat. A dense system with no separation lower bound is outside the theorem.
