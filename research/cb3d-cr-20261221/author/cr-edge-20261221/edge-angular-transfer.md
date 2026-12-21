# Real transfer with a short logarithmic interval of radii

## HQ1. Transfer cost

We finish the proof of HW. Keep (HW.1), with $\eta$ further restricted by fixed constants in this chapter. In particular $T\to\infty$ for every fixed such $\eta>0$. We exhibit costs $e^{C M T}$ with constants independent of $\eta$. A single propagation on a rectangle of length $T$ and bounded imaginary width would not give this rate.

Take a unit real dual vector at the original normalization $\delta$ in the chamber ordinary or exterior divided list. Before applying (HW.4) rescale the entries by $(\delta/r_0)^{n-1}$ and divide by the resulting norm $A$. Then $1\le A\le e^{MT}$. The initial dual vectors in HJ are precisely these rescaled vectors of norm one. The finite density of HJ for integration against $d(s/r_0)\,d\theta$ therefore corresponds to the original functional divided by $A$. At scale $d\ge\delta$ one multiplies the density by $d/r_0$ for integration in $d(s/d)\,d\theta$.

Let $F$ be as in HJ3, and use the variable $z$ with $s=r_0 e^z$. Each term of $F(e^z,\theta)$ is entire in $z$. Fix a sufficiently large numerical constant $D$ as below and require $D\eta<(\sigma-1/2)/2$. On the right half disk
$$
                 \mu=1+z,\qquad \Re\mu\ge0,\quad |\mu|\le D T
$$
this expression is bounded by $e^{C M}$ on a fixed angular strip by (HW.4), (HS.19) and HW4. Indeed $|e^{-n z}|\le e^M$, the divided log polynomials have at most a polynomial loss and $r_0 e^{D T}\sqrt M\to0$.
 By (HJ.7) at some $z=i v_*$ the real angular $L^2$ norm is at least $c_I M^{-20}$. Here $0\le v_*\le2\pi(I+4)$ is bounded for the chosen $\eta$. Scalarize by an attaining fixed unit angular vector there.

For an explicit barrier on the indicated half disk with the segment $[1.2 T,1.8 T]$ in the $\mu$ variable removed, set
$$
     b(\mu)=\int_{1.2}^{1.8}
       \log\left|\frac{\mu+T t}{\mu-T t}\right|dt .
$$
It is harmonic off the slit, continuous and bounded above by an absolute constant on the slit including the endpoints by integrability of the logarithm. It vanishes on the imaginary axis. On $|\mu|=D T$ with $D\ge4$ it is at most $C_0\Re\mu/(D^2 T)$ by the difference $4Tt\Re\mu$ of the squared moduli. At $\mu=1+i v_*$ it is at least $c/T$ for large $M$ by that same difference since $|v_*|\le T$ eventually. Choose $D$ so large that $C_0/D^2<c/2$. Subtract $C_0\Re\mu/(D^2 T)$ and divide by a positive absolute upper bound on the slit. The resulting harmonic function is at most zero on the outer boundary, at most one on the slit and at least $c_1/T$ at the test point.

Using this barrier with the subharmonic logarithm of the modulus of the scalarized function proves
$$
                   \max_{T\le z\le 2T}\|F(e^z,\cdot)\|_2
                                               \ge e^{-C M T}.
                                                               \tag{HQ.1}
$$
 Indeed if the maximum on the slit in the scalarized function is $m$, add the barrier multiplied by $\log m-CM$ to $CM$ for the majorant. The lower value at the test point costs only $O_I(\log M)$ in this comparison, bounded by $M$ for large $M$. The maximum in (HQ.1) may be taken on $z\in[1.2T-1,1.8T-1]$.

Fix any small constant $h_0>0$. Cover $[T,2T]$ by intervals of radius $h_0/4$ about the finite mesh in this interval of spacing at most $h_0/4$, using $O_{h_0}(1+T)$ mesh points. Set $d=r_0 e^{z_j}$ at each center. Then
$$
                  \delta\le d\le\delta M^\eta .
$$
For one such $d$, (HQ.1) and the derivative upper bound $e^{CM}$ on the real segment by Cauchy give $L^2(dt\,d\theta)$ lower bound $e^{-C' MT}$ for the finite density in $t=s/d$ on $|\log t|\le h_0/2$. This follows by taking a short interval around the maximizing point of length $e^{-C'' MT}$ on which the norm stays at least half of its value. The Jacobian $d/r_0\ge1$ has no adverse effect. The constants can be taken independent of fixed $h_0$ and $\eta$ by increasing the starting $M$.

## HQ2. Interpolation with the actual supports

Use all scales $d$ of HQ1 in a direct sum of real coefficient spaces. Put $N=\lceil MT\rceil$. For the buried chart use the cutoff polynomials of HS7 with radial and angular degrees $L N$ and argument $t=p/d$ on $p>0$ in chamber coordinates. Thus these are graph speeds at fixed physical $p$. For the positive chart use (HE.7) with $d$ replacing $\delta$, $H N$ replacing $HM$ and degrees $L_1 N$. We describe the negative-side extension in HQ3. It has no action on exterior readings.

In the buried chart $p=s+O(s^4)$ analytically, and in the positive chart $\xi=s+O(s^3)$. The common change in either case on a fixed neighborhood of $1$ in $s/d$ and a fixed angular strip is a bounded analytic perturbation of the identity, tending to zero in the normalized coordinate. For the positive case include the analytic speed and Jacobian factors of HE6. For the buried case the Jacobian alone suffices. Therefore for the favorable scale $d$ in HQ1, after the change, the finite expression times its speed and Jacobian has $L^2(dt\,d\theta)$ norm at least $e^{-C MT}$ on $|\log t|\le h_0$ in the relevant chart. Use the smaller common interval of $s/d$ and its preimages for every real angle as in HE6. Its upper bound is $e^{CM}$ on the appropriate larger disk used for polynomial approximation in HS7 or HE6, with the fixed angular strip. The factor $d/r_0$ is at most $e^{2T}$ here. The actual remainder on each fixed real interval away from zero and infinity has $L^1$ norm $\le e^{-c M\log M}$ for a $c>0$ independent of small $\eta$ by HW4. Indeed the difference of the normalizations costs the same factor $d/r_0$ and the favorable ratio $(r_0/d)^n\le1$ per singular term.

For the buried list apply the approximation and pair as in HS7. The errors are bounded by $e^{CM-c L N}$ and $e^{-c' M\log M}$, where one uses the supremum of the approximant on the cutoff support. Choose $L$ large enough and then $\eta$ sufficiently small to dominate both by a fixed fraction of the square of the lower bound. This gives transpose lower bound $e^{-C N}$ after paying $e^{C(1+L)N}$ for the coefficient norm. Since the original functional is multiplied back by $A\ge1$, the same lower bound holds in the $\delta$ normalization.

For the exterior divided list use the choice of $J_1$ and polynomial test of HE6. The angular perturbation in the Fourier algebra now has norm $O(L_1 N d^2)$, tending uniformly to zero since $2(\sigma-\eta)>1$. Thus the approximation on $J_1$ costs $e^{CM-c L_1 N}$ with coefficient norm $\le e^{C(1+L_1) N}$. On the real interval $J_1$ the true remainder still costs at most $e^{-c' M\log M}$ after multiplying by the approximant and $w^{HN}$ since the approximant there is bounded by $e^{CM}$. Outside $J_1$ the absolute contribution is at most
$$
                         e^{C_5(1+L_1)N-c_5 H N}
                                                               \tag{HQ.2}
$$
for $H\ge C_6(1+L_1)$. For this last point use the exact formula with $r_0^n$ for the normalized singular contribution to the functional divided by $A$. The test bounds of HE6 apply on the singular support since $r_0/s\le C/t$ for $t=\xi/d$ and the fixed-strip growth $e^{C K}$ costs at most $e^{C M}$. Fixed polynomial factors in $M$ and $d/r_0$ are harmless. The regular correction bound holds with $r_0^{n-1}$ by $r_0\sqrt M\to0$. Thus the proof of (HE.9) yields (HQ.2).

Choose $H=B_0 L_1$ as in HE6, then $h_0$ sufficiently small for both charts and $L_1$ sufficiently large. The real main term on $J_1$ has lower bound
$$
                   e^{-2C N-H N\max_{|\log t|\le h_0}(-\log w(t))}.
$$
It dominates the first approximation error and (HQ.2) by these choices. It also dominates the actual remainder by decreasing $\eta$ further. The mesh uses this choice of $h_0$ from the start. All choices through this point are independent of $\eta$ except for the permitted starting $M$, the contour length for HJ and the mesh realization. As before this gives the lower bound $e^{-C N}$ on the original exterior transpose. Finite-dimensional singular value decomposition yields both real right inverses with costs $e^{C N}$. Undoing division by $\nu_n$ is harmless.

## HQ3. A signed extension retaining the fixed angular strip

To apply the angular priors of HT it is convenient to implement the negative cutoff directly in the physical graph parameter. In particular an angle-dependent change of variable in a merely smooth cutoff is unnecessary. The construction below also works in HE with its scales.

Let the sum of the positive chart parameters act on the exposed surface as in HE5, by radial multiplication at fixed $X$. On $|\xi|\le c_2\delta$ with $c_2$ sufficiently small, use the analytic formula itself with the original signed germ. For the real or complex coefficient ball of radius $c M^{-C}$, with $C$ sufficiently large, the resulting perturbation on this disk and a fixed angular strip is bounded by
$$
        C^N \|\mathbf t\|\,(|\xi|/\delta)^{HN},                \tag{HQ.3}
$$
where $\mathbf t$ denotes the coefficient vector, not the radial argument. This follows from (HE.7) using $d\ge\delta$ and the uniform nonvanishing of the complexified denominator near the ring. The number of parameters is polynomial in $M$, absorbed in the stated bound.
 Decrease $c_2$ so that even after fixed-order differentiations this is exponentially small in $N$. In the radial multiplication parameterization the physical coordinate $u$ equals $\xi+a(\xi,\theta)$ with $a=O(\xi^3)$ and the graph height is $a$. The resulting inverse on $|u|\le c_3\delta$ is jointly holomorphic in angle and coefficients by contraction, with $c_3$ sufficiently small and $|\xi(u,\theta)|\le2|u|$. The perturbed graph in $u$ differs from the original by at most
$$
                  C^N \|\mathbf t\|\,(|u|/\delta)^{HN}
$$
there by (HQ.3) and the contraction estimate, applied first at the original inverse. Fixed derivatives obey the corresponding bounds with losses of the order of differentiation, by Cauchy's formula on smaller disks.

For negative $u$ use this difference times a fixed smooth cutoff of $u/\delta$, one near zero and supported strictly in $|u|<c_3\delta$ on the negative side. Add the independent buried sum in $p=-u$ of HQ2. This sum vanishes near the whole cutoff. These definitions produce a smooth real wall with an analytic signed disk of radius $c_4\delta$ and the high jet agreement. The negative construction is holomorphic in coefficients with polynomial smooth costs of each fixed real order, by the smaller disk and cutoff. The fixed angular strip bounds for the buried chart and its fixed derivatives cost at most $e^{C N}$ before coefficient decay. For the positive open face the estimates of HE8 give the same analytic bound, with the same sector and compact margins. In particular at fixed real $u>0$ near the edge these bounds are valid for the graph after inverse substitution when the coefficients are sufficiently small on the scale $e^{-C N}$, by the cubic and contraction estimates there. This proves the angular priors used in HT for such small movements directly in the physical parameter. No analytic continuation of a smooth cutoff in its own variable has been invoked.

## HQ4. The nonlinear ball and solved block

We verify the analytic upper bound on the normalized readings. The coefficient ball of radius $cM^{-C}$ used above admits the same real pullback and holomorphic form perturbation bounds as HE7. On the real positive wall the cost of each fixed derivative of the chart remains polynomial by $d^{-1}\le\delta^{-1}$ and the polynomial number of parameters. Use the given real wall parameterization and the radial vector extension of HE7 here, without any inverse on the positive part needed for this estimate. On the negative wall use the physical graph displacement of HQ3 in the fixed base parameter. These reparametrizations need only be taken separately in the two sectors meeting at the edge, each zero to high order there. They need not give the same tangential extension off the edge. The buried cutoff, the sector cutoffs, the retuning and the frame use HN2 and HE7. In particular a bound of the form (HE.10) holds on $r<c_5\delta$ with $C^N$ and power $HN$ in place of $C^M$ and $HM$, choosing $c_5$ small. The normalized energy bounds are independent of $M$.

For an arbitrary unit dual vector of the readings at $\delta$, the rescaling of HQ1 to $r_0$ costs at most $e^{MT}$. The transformations (HW.4) give fixed-strip cylinder costs $e^{CK}$ there, also for the full even list of ordinary readings when applied locally to a symmetric solution. Their derivation in HP2 uses the two-side pencil and a triangular local Wronskian, and needs no global load for nonsymmetric data in this estimate. In (HE.11) the bound on the volume contribution before normalization is now at most
$$
                              C^N\delta^{-1-n}
$$
using the dyadic sum with $HN-1-n\ge1$ and strip cost $e^{C K}$. The same estimates apply to the cutoff and source terms as in HE7. Normalizing by $r_0^{n-1}/n$ is favorable since $r_0\le\delta$. Returning to the original normalization and multiplying by $\nu_n$ when needed costs at most another $e^{C N}$.
 Thus the normalized joint nonlinear map extends holomorphically to this coefficient ball with upper bound $e^{C N}$. As in HN and HE, these volume representations at complex arguments are extensions of the real readings of the true fields. No complex geometry is used as a physical solution.

Cauchy's bound gives norm $e^{C N}$ for the cross effect of the positive movements on the chamber difference rows. The buried chart leaves all exterior readings fixed. Thus first inverting the exterior block and then the chamber block including this cross effect gives a joint right inverse of cost $e^{C N}$. The real smooth costs and the retuning coefficients have the same exponential control. By the quantitative finite-dimensional inverse estimate of HN3 the image contains a ball of radius $e^{-C' N}$ with parameters as small as $e^{-C''N}$ for an arbitrarily large fixed $C''$ by increasing $C'$ in advance. Choose $C''$ to pay for all the analytic margins of HQ3 and HE8 and to leave fixed exponential decay in them. The same return to real legal materials applies, since the edge jets are unchanged and the movements are small in each fixed real order.

Finally $N=\lceil \eta M\log M\rceil$ and the constants just used are independent of small $\eta$. Choose $\eta$ sufficiently small to get the asserted $\zeta$ in HW1. For the high-block conclusion use the true seed coefficient bound of HE8,
$$
                           C M^C C_9^n M^{-(\sigma-1/2)n}.
$$
It pays the cost on every fixed range $\alpha M\le n\le M$ by choosing $\zeta<\alpha(\sigma-1/2)$, including the polynomial number of angular entries. Set the lower increments to zero and use the true negative readings as high increments. This completes the proof of HW.

The widened angular bandwidth meets the angular scale in HT. The unchanged low readings still obstruct its use on the entire pressure unless the low prefix is supplied by some additional means. The constants here apply to one fixed analytic signed member. Neither repetitions on shrinking analytic neighborhoods nor convergence to a legal matching pair is claimed.
