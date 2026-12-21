# Starting the sixth-degree comparison and the degree-ten exterior test

## J1. Normalizations and the small-frequency limit

Use the scaled variables of F, the fourth coefficient of G, and the harmonic coefficient of H3 at degree six. Write $e_E,e_Q$ for the coefficients of $r^6\sin(6\varphi)$ in the respective normalized fields, taking the other particular terms with no such harmonic. They are defined independently of whether the two amplitudes $c_E,c_Q$ agree. If $c_E=c_Q$ and $d_Q=0$, continuation of the ordinary polynomials at degree six requires $e_E=e_Q$. Indeed negating and reflecting as in W4 preserves the sign of this sine harmonic.

Let $T$ denote the degree-ten exterior obstruction, taking the coefficient in the **scaled** positive coordinate $u$ of F and using the normalized real pair. By real linearity $T=0$ is precisely the physical exterior test. Write $h_j$ for the coefficients in this scaled graph. In the present proof $h_6=0$ and we vary $h_7,h_9$, with $h_8$ immaterial. The trace calculation gives the direct variation
$$
      2c_E g+\Lambda(f;c_E),\qquad
      \Lambda(f;c_E)=L_0(c_E f)/18-f L_0c_E/6,
      \quad L_0=b^2+1/4+\partial_\theta^2,                         \tag{J.1}
$$
for $\Delta h_7=f,\Delta h_9=g$ at fixed actual free data. In terms of the two amplitudes $c_E,e_E$, $T$ is a linear differential expression in these data for fixed graph. In the trace calculation the scaled free center coefficient at degree six equals $-e_E$ plus a fixed differential expression in $c_E$ since $\sin(6\pi/4)=-1$. Its multiplier in $T$ is $-4b^2/105$ by (T3) after rescaling. In particular this multiplier vanishes at $b=0$.

At $b=0$ with **constant** $h_7=f_0,h_9=g_0$, one has
$$
            T=C_4\, c_E^{(4)}+C_2(f_0)c_E''+C_0(f_0,g_0)c_E ,
              \qquad C_4=1/(32\cdot405)\ne0.                     \tag{J.2}
$$
Here the value of $C_4$ is the coefficient in the trace formula with $32T$ and $H_j=(\sqrt2)^{j-1} h_j$ in model-scaled variables. Formula (J.1) shows the slope of $C_2$ in $f_0$ is $-1/9$ and that of $C_0$ in $g_0$ is $2$. Fix $f_0,g_0$ by $C_2=C_4$ and $C_0=0$. Then
$$
        T=C_4(\partial_\theta^4+\partial_\theta^2)c_E               \tag{J.3}
$$
at this static reference, annihilating $1+i\cos\theta$. We use (J.3) for a derivative at the reference, without setting the wave number to zero in the final exterior problem.

We record a refinement of F3 for a compact smooth rotational family of scaled central bodies, with the same end construction. On the isolated scaled central body at $b=0$ let $E_i$ be the ratio of the degree-six harmonic to the leading coefficient of the two positive meridian factors of the static constant and transverse dipole solutions of O2, $i=0,1$. The cosine factor is removed in order one. Then, with the same normalization by the disconnected mean and first cosine as in F3,
$$
         c_E=1+i\cos\theta+O(b),\qquad
         e_E=E_0+i E_1\cos\theta+O(b).                            \tag{J.4}
$$
The estimates are in every prescribed fixed finite angular norm, first on the disconnected configuration and then on the actual base for sufficiently small $\eta$ depending on $b$. Here the static body is taken at the limiting scaled shape at $b=0$. In the families used below the chart change is $O(b^2)$ in each fixed norm, including the small change in the quintic coefficient.

To prove the second formula, work in fixed charts at $b=0$, absorbing this $O(b^2)$ change by the local analytic estimates, and examine the entire outgoing response on the scaled central collar through first order before normalization. The physical incident from the remote two-ball background has the form $C+bD_z Z_*+O(b^2)$ there, $Z_*$ the scaled axial coordinate of incidence. By O3 the return contributes an $O(b)$ constant and an $O(b^2)$ variation. At fixed scaled shape the interior equation has no first derivative in $b$ at zero. The spherical radiation multiplier derivative at zero is supported on the constant spherical harmonic: in O2 the linear coefficient of $P_l$ for $l\ge1$ is $-i$, cancelling the derivative of the exponential factor. Thus the derivative of the constant-input solution has constant right side on that sphere in the truncated boundary condition and zero wall trace. It is a scalar multiple of the static constant-input field by uniqueness, since the static input constant has nonzero constant forcing there. Accordingly the total through order one is a scalar multiple $C+O(b)$ of the static monopole solution plus $bD_z$ times the static transverse dipole solution, with $O(b^2)$ remainder in local energy and the extracted fixed orders by E. This applies with bounded regular incident returns by the same linear estimates. Using the mean and first cosine to define $T_b$ and $\|T_b\|=O(1/b)$ gives (J.4). At fixed $b$ use the convergence on unchanged central collars in F3 to pass to the connected base within the stated error. This proof uses the whole pure-wave background, including its return.

## J2. A symmetric radial pulse inside the balanced prototype

Keep the meridian construction of B on the fixed small cell scale $\varepsilon$, with the two arc controls $\xi$ in their small compact ball. The meridian passage width $\ell$ will be taken small later. Inside a still smaller scaled collar of the vertex, use the rotational displacement
$$
 \Delta h(-s)=F(s),\qquad \Delta h(s)=-F(s),\qquad
 F(s)=\sigma^5\chi_6(s/\sigma)X+\sigma^3\chi_4(s/\sigma)Y,
                       \quad s>0 .                               \tag{J.5}
$$
Here $X,Y$ are real scalars in a fixed bounded set, and the two smooth profiles supported in $(1,2)$ are dual to $s^{-6},s^{-4}$ in that order. Thus $\int s^{-6}F=X$ and $\int s^{-4}F=Y$. Use $\sigma$ small compared to the fixed cell size. The chamber is shrunk equally in both transverse graph coordinates and the exterior expanded equally.

We compare two pairs of normalized scalar problems separately for $i=0,1$.

* The exterior factors are those defining $E_i$ in J1 in the isolated scaled static domain.
* The interior factors are the Poisson kernels on the **unopened** cell of B at $b=0$, at the centered pole, with their scaled potentials $(1/4-i^2)/R_c^2$ in $(p,q)$ units. All ratios in J2 use the $(p,q)$ units, so a fourth ratio computed in B3 variables is divided by $\varepsilon^2$ and a sixth ratio by $\varepsilon^4$.

In each case divide the original factor by its positive leading coefficient. In the newly perturbed solution divide again by its own new leading coefficient. In these conventions (J.5) has the following effects on the sixth ratios, with $L_i=1/4-i^2$:
$$
 \begin{split}
    \Delta E_i&= \frac8\pi(X-L_iY/30)+\kappa_* Y^2+o(1),\\
    \Delta e_{Q,i}^{\rm cell}
             &=-\frac8\pi(X-L_iY/30)+\kappa_* Y^2+o(1).
 \end{split}                                                       \tag{J.6}
$$
The constant $\kappa_*$ is real and the same in both lines and both orders. Each fourth ratio changes by $o(1)$. Both comparison problems here use the limiting shape at $b=0$, including its vanishing quintic coefficient.

To prove (J.6), first note that the unperturbed normalized local norms in a fixed vertex neighborhood are uniformly bounded, even as $\ell$ decreases. For the cell this follows from B3 at fixed $\varepsilon$ by compactness. For the exterior the static monopole and transverse dipole factors are positive by O2. One can use the proof in the final three paragraphs of F4 locally. For the dipole divide by the scaled cylindrical radius before lifting, which is harmless on this patch. The collar and a smaller reference point for this estimate can be chosen independently of the passage width, as can the local sector barrier giving the lower bound on the leading coefficient in terms of the reference value. Thus E bounds the needed coefficients, including $E_i$, uniformly. The cutoff near the vertex will be chosen inside the fixed polynomial arm portions before the deformations (J.5).

The inverse for a compactly supported perturbation of the exterior static problem has uniform local energy bounds as well. For the difference field use the whole-space Dirichlet integral and the closure of smooth compactly supported exterior functions, extending by zero for the Sobolev bound of the local $L^2$ norm. The form is coercive with this norm regardless of the outer shape, and the data from the graph variation are supported in the fixed patch. This works for each angular factor by rotational invariance. For the cell use the coercive inverse of B3 after subtracting the singular part supported away from the perturbation, with fixed nonzero kernel normalization. Hence the estimates (P.5)–(P.7) apply with $m=6$, $\delta=\sigma$ and with constants uniform in the parameters just discussed. For precision, the norm of the local graph derivative is $O(\sigma^2)$, so on the complex disk of radius $c\sigma^{-2}$ the pulled-back operator difference is small in the energy form norm, and the changed form on the unperturbed normalized field has dual norm $O(\sigma^2)$. The substitution and scaled regularity proof of P2 is unchanged, with the separate two quadrant walls in the cell. No angular estimates are needed beyond the fixed two sectors. The inner expansions through degree six are ordinary polynomials by H3. It follows that at field degree $l=2,4,6$ the Taylor coefficients of order $j\ge1$ in a scalar parameter multiplying (J.5) are bounded by
$$
                          C\sigma^{2-l}(C'\sigma^2)^j .
$$
In particular the new leading coefficient is $1+O(\sigma^2)$. At degree four it remains to show that the linear term tends to zero. Use (H.5) and its face formula, with $\psi=1$ after removing each fixed angular factor, using the corresponding scalar $L_i$. The leading singular densities are opposite, so cancel on the equally displaced faces. All remaining densities are $O(s^{-2})$ on the support, and their integrals against $F$ are $O(\sigma^2)$. The bulk term is $O(\sigma^4)$ by the Eulerian form of (P.5). The same proof applies with the exterior wall coefficient or one can use the exact symmetry there.

For $e$ use the singular test beginning
$$
   r^{-6}\sin(6\varphi)+
    r^{-4}\left(\frac{L_i}{20}\sin(6\varphi)-6k\cos(4\varphi)\right),
$$
where $k$ denotes the common cubic coefficient in the relevant quadrant. Continue by P3 with separate wall corrections, lifting and cutting off as in G3. Indeed the order $-4$ trace error of the first term is $6k$ on each ray, cancelled by the displayed cosine. Both leading derivatives are $6s^{-7}$. As in (P.9) the inner constant from $e$ is $-3\pi$ times its change. The other constants pair only lower changes, already $o(1)$. On multiplying the increasing-coordinate derivatives with the conormal graph factor on each arm, the leading density is $12s^{-6}$, followed by zero at $s^{-5}$ and by
$$
                          (3L_i/5-L_i\ \pm24d)s^{-4}
$$
at the next order by (G.8). The $d$ terms cancel. The remaining densities are $O(s^{-3}(1+|\log s|)^k)$ for some fixed power here. With the two opposite domain signs of (J.5), Green's formula gives exactly the two linear terms in (J.6), up to $o(1)$.

The only other nonvanishing term can be the quadratic one at degree six. As in P4, in the meridian scaled by $\sigma$ the first Eulerian variation divided by $\sigma^4$ converges on the annulus to $\pm Y$ times the unique finite-energy harmonic function on the quadrant with traces $-2s\chi_4(s)$ on both rays, the sign being that of the graph motion. The $X$ term is smaller by $\sigma^2$. For any sequence of parameters compactness on scaled annuli follows by the same energy and smooth estimates, with uniqueness by the logarithmic strip argument, so convergence is uniform. Formula (P.6) for the second coefficient now gives the same limiting scaled trace on both domains and in both orders, since the sign occurs twice. The term containing the second field derivative is smaller because the order-two field is $2pq$ and has zero second derivative in the displacement coordinate. Only the $6s^{-7}$ leading singular test derivative survives. This proves the common real multiple $\kappa_*Y^2$. Terms of order at least three vanish by the coefficient bound above, and division by the slightly altered leading coefficients changes the bounded resulting ratios by $o(1)$. This proves (J.6).

## J3. Simultaneous initial smallness, with exact triplet

Also add the rotational displacement
$$
              \zeta(u/\tau)(f_0u^7+g_0u^9)
$$
on both signs of the graph variable, with $\zeta$ smooth, supported on $(-1,1)$ and equal to one near zero. This gives the desired exact jets of J1. The change of all ratios through degree six is $o(1)$ for fixed $\sigma$ as $\tau\downarrow0$, uniformly on the same families. Indeed the graph change has $C^6$ norm $O(\tau)$ and the local chart and energy estimates used above, followed by E with $N=6$, give the claimed continuity. One can keep the annulus (J.5) outside this new collar. The comparison in the exterior remains uniform as $\ell$ decreases by the same local estimates and static coercivity. With $\sigma,\tau$ sufficiently small the displacements preserve the graph properties of B4. Their sizes divided by the distance to the seam and their first derivatives are uniformly small. Each is rotational. Retain the identical formulas at positive $b$, with the original polynomial through degree five from F1.

Here are the simultaneous parameter choices. Use the pair of divided fourth ratios in (B.4) for the **true** two chamber sectors. Use as the other pair the difference of the two **static** exterior ratios $E_i$ on the perturbed limiting shapes and the corresponding **actual** chamber ratios $e_{Q,i}$ in $(p,q)$ units. In all four entries the chamber sectors are on the triplet corrected by the two end controls, and the ratios are continuous in $(\xi,X,Y)$ by F2, F4 and B4. The static shaped exterior used in these entries need not include the corrected far ends. Their physical effect on the normalization has already been taken into account in (J.4).

Choose the compact ball of $\xi$ and then $\varepsilon>0$ as in B4, allowing strict margins for the self-map there. At fixed $\varepsilon$ the unperturbed centered kernel ratios and the unperturbed static exterior ratios are uniformly bounded by J2 independently of $\ell$. Put
$$
                    \mathcal L(X,Y)_i=\frac{16}{\pi}(X-L_iY/30).
$$
This map is invertible since $L_0-L_1=1$ in the scalar notation of J2. Choose the closed ball for $(X,Y)$ large enough that applying $\mathcal L^{-1}$ to the unperturbed ratio differences plus any error of size at most one lands strictly inside it. Next choose $\sigma$ and then $\tau$ small. By (J.6) and its fourth-order estimate, the pair of centered fourth data stays within the strict error margin of B4 and the static exterior minus centered kernel sixth difference differs from its unperturbed value plus $\mathcal L(X,Y)$ by less than $1/3$. Here the unperturbed values are evaluated at the same $\xi,\ell$, and the fixed powers of $\varepsilon$ in the fourth pair do not affect the choices.

Fix $\ell>0$ sufficiently small, then $b>0$ sufficiently small and finally $\eta>0$ sufficiently small depending on $b$. The actual chamber ratios approximate those of the comparison kernels uniformly on the two compact balls. Indeed on the unopened cell B4 expresses **both** ratios as weighted averages over the small arc, and B3 gives uniform continuity in the pole for the compact family with $\varepsilon,\sigma,\tau$ fixed. The change of the centered kernel ratios from $b=0$ is uniformly small by continuity in shape and potential. The physical inputs are positive on the passage by F4 with the small cap cut as before. Hence the two prescribed error margins hold with the true chamber ratios. Subtract from $(\xi,X,Y)$ the two actual residual pairs multiplied respectively by the inverse derivative of (B.3) and by $\mathcal L^{-1}$. This continuous map takes the product of closed balls into itself. A fixed point gives
$$
             d_Q=0,\qquad c_Q=1+i\cos\theta,\qquad
                          e_Q=E_0+iE_1\cos\theta .                \tag{J.7}
$$
The two sector amplitudes here are normalized afresh as in F4 before freezing the reference moments and choosing the initial identity basis.

All newly selected shape parameters other than $b,\eta$ lie in compact sets, with the three additional scales fixed strictly positive. Consequently all estimates of F hold uniformly in the same sense as in the last paragraph of B4. In particular for each prescribed finite set of angular orders we obtain on these starting configurations
$$
      \|c_E-c_Q\|+\|d_Q\|+\|e_E-e_Q\|+\|T\|=O(b) .                \tag{J.8}
$$
This uses (J.4), (J.7) and (J.3), with the remaining coefficients in the tenth trace bounded and smooth in $b^2$. The small-frequency comparison establishes a uniform starting estimate for actual **positive** $b$ with the original physical wave number one. The desired zeros of the four entries require a further nonrotational, physical iteration.
