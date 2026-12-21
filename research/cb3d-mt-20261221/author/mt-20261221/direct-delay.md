# Arbitrary delay of the first failing phase on the same nearly critical wall

In the construction with the analytic open exposed side, require also, for any preassigned integer $h\ge1$,
$$
  \Im q-\Re q
       =\sigma_h u^{2h}+O(|(u,s)|^{2h+1}),\qquad
        \sigma_h=\sin(h\pi/2)-\cos(h\pi/2)\in\{-1,1\},             \tag{Z20}
$$
where $q$ is the actual pressure into the fluid in the graph chart in physical model units. Here the first order pressure is $(1+i)c_1u$ with $c_1>1/2$; this replaces the earlier normalization of the imaginary slope to one. All other conclusions of the construction persist, including the real rows, analytic exposed side, positive quadratic term, the exact full double level, finite complex prefix and the outer arc and reflected-wall checks. Either version of the simultaneous real tail return (D26) may be used. This is a statement for each **finite** $h$ separately.

## 1. Two independent small parameters in the local estimates

A change in the magnitude of the cubic displacement is needed. Simply readjusting the imaginary pressure through an arbitrarily high physical order with the old displacement would not give the needed estimate on the finite coordinates.

Take an odd integer $p\ge 2h+3$, let $\delta$ remain the physical width in model units, and put
$$
  \ell=\delta^p,\quad b_*=\ell/\delta,\qquad
     \mathcal S_\delta(a,u,s)=
       \frac{2}{\delta^2}\sin(\delta a/\sqrt2)\sin(\delta u/\sqrt2).
$$
This is symmetric, vanishes on the plane, solves Helmholtz at wave number $\delta$ and is $au+O(\delta^2)$ on fixed real and complex boxes. Its physical version is $\mathcal S_1$. The reference real pressure in the finite chart is now prescribed through degree $p+3$ by the Taylor series through that degree of
$$
       \partial_a\mathcal S_1(0,u,s)
                 +b_*(3u^2+c s^2)+s^{p+3}.                      \tag{Z21}
$$
Use the same small $c>0$ as a parameter before the finite calibration; its required smallness will depend only on fixed local estimates. At $b_*=0$ the last term, of even degree, gives strict positivity on the central closed positive side away from $P$, and derivative in $u$ close to one. It can be joined to the strictly positive target as in cost9-start. For the reference imaginary pressure prescribe its difference from the reference real pressure through degree $2h$ as $\sigma_h u^{2h}$, with errors used as free finite coordinates. The other finite coordinates are the same spectral defect and prefix. All are covered by the pressure-jet rank and arc approximation in the finite construction: the new pressure change is triangular in the real and imaginary data. The proof there works in any fixed finite pressure norm, here taken beyond $p+4$. Thus after calibration and the transversality changes of cost9-start at $b_*=0$ we have a regular finite chart including $b_*$ as a small parameter and $z=(z_0,z_*)$ as before, with $z_0$ the imaginary value error. The reference plane is fixed and the family is smooth. The bounds, inverse matrices, arc and reflected-wall margins and the remote pressure tubes hold for all sufficiently small $b_*,z$. Indeed the tubes may still use their original analytic charts at zero parameters and their small perturbations in the proof of (B4). At $u=0$ near $P$ the physical reference real pressure has the bound
$$
            q^0(0,s)\ge b_*c s^2+\tfrac12 s^{p+3},               \tag{Z22}
$$
for $b_*\ge0$ by uniform Taylor remainder, and $\partial_u q^0>3/4$. The radius for this need not be uniform before choosing the finite body. The real jet is held fixed at (Z21) throughout the finite error box.

Use the scaled variables $P+\delta X$. Then
$$
 F_\delta^0=\mathcal S_\delta+\ell T_3^o+
                 c\ell(as^2-a^3/3)+O_{\rm ref}(\ell\delta)
                                                                    \tag{Z23}
$$
on all required scaled boxes in any fixed finite derivative norm. For this subtract $\mathcal S_1$ before the physical Taylor estimate. The cubic harmonic parts follow from the plane pressure and the equation. The next Helmholtz terms of these cubic data have size $O(\ell\delta^2)$ after scaling. The pressure of degree $p+3$ affects only degrees at least $p+4$, also of size $O(\ell\delta^2)$ after division by $\delta^2$. The analytic plane reflection gives the uniform estimates with derivatives (or expand to additional fixed orders). The frequency in every equation remains $\delta$ in the scaled variables.

## 2. Rates in the real return and in the graph

Use $m\ge 2h+30$ in (E22)–(E29) and the corresponding high but fixed Sobolev estimates for the remote rings. The Fourier proof of (E29) uses only fixed powers depending on $m$ and the embeddings of the smaller spaces; increasing $m$ leaves the order three inverse unchanged. Likewise the analytic kernel and convolution estimates of cost9-ring use only finitely many smooth derivatives and the same fixed difference structure. Alternatively the remote variables may retain the original order since their contributions to the central estimates have separated smooth kernels. Fix $L$ for the axis argument at this order. Make the following replacements:
* In the cubic **datum** replace $\delta$ by $\ell$, including the comparison Poisson term in sharp-high §3. Use the central Hilbert ball
$$
               \|x_0\|\le M r^3\ell(\delta+c+r).                  \tag{Z24}
$$
* In (C3) the incoming annular source has norm $\le\ell\delta^{9/4}$. Set $\epsilon=\delta^{J}$ with $J$ a fixed integer larger than $10(p+m+100)$. Keep the genuine Poisson kernel, dilations, and radiation operator at their original frequencies.
* Use the same finite coordinate radii $\delta^{3/2}$ and $\delta^{1/2}$ as in sharp-close, including the higher pressure differences in the second ball.

Here are details of the estimates with these replacements. Constants carrying a reference or $r$ dependence are used only in terms of higher order in $\delta$ once those parameters are fixed.

The core central trace has size $O_r(\delta^2\ell)$ and gradient $O_r(\delta\ell)$ at solutions in the small ball $y=O_r(\ell)$, with the same bounds in scaled variables after incorporating the dilation. Its physical $H^1$ lift costs $O_r(\ell\delta^{5/2})$. For differences with respect to $y$, these bounds hold with $\ell$ replaced by the $H^m$ difference; this follows from (E24),(E27) and the fact that $w$ is identically zero on the high support. Thus the far ring feedback and the smooth returns from the central change have the same small Lipschitz bounds as in cost9-close. For the tiny extra trace $g_e$, through $m+8$ physical derivatives the bounds in (C1)–(C4) cost at most $C_r\epsilon\delta^{-m-10}$ for the values and their Lipschitz dependence on the axis and remote variables. Here one uses the $C^4$ estimate of the reference Dirichlet map to obtain the fixed scalar contraction for $q$ and differentiates only the fixed cutoffs and the smooth output $W(q)$ with respect to space. These estimates more than absorb the two powers of $\delta$ in the scaling. For higher smoothness with scales fixed, the same freezing argument applies as in cost9-close.

The annular source affects the scaled real box after reflection by $O_{\rm ref}(\ell\delta^{5/4})$ in any fixed number of derivatives, by the extra factor $\delta$ from the plane and the division by $\delta^2$. For the discrepancy of the true real Poisson term and the half-space Poisson term use (R24). The lift is now $O_r(\ell\delta^{5/2})$, hence the scaled return is $O_r(\ell\delta^{3/2})$ by the same reflection argument. In calculating the derivative of this term with respect to $y$ substitute the $H^m$ difference for $\ell$. The far ring terms have size $O_r(\epsilon)$ in the fixed separated neighborhoods. In particular these estimates are uniform on a central $O_r(\ell)$ ball and on the small remote balls. For the contraction on a fixed small central ball they hold with $\ell$ replaced by $C_r(\ell+\|y\|)$ in the central lift and its return. The axis operator differs from the one used in (C5) in its leading derivative by $O_L(\delta^2)$ from $\mathcal S_\delta$ and by $O_L(\ell)$ from the cubic. At $y=0$ the symmetric term has no defect since $(\mathcal S_\delta)_a(0,0,s)=0$. The analytic integral argument (E29) at the same real wave number again gives the small Lipschitz remainder. In (C5)–(C6) the new forcing is $\zeta c\ell s^2$, with error at solutions bounded by
$$
    C_L\|x_0\|+O_{{\rm ref},L,r}(\ell\delta)
                         +C_L(\delta+\|y\|)\|y\|.
$$
The comparison estimate used here for the solution $y=O_r(\ell)$ follows already by contracting in the central variable for fixed remote coordinates: the error at $y=0$ is $O_L(c\ell+\|x_0\|)+O_{{\rm ref},L,r}(\ell\delta)$ uniformly over the remote balls, and their simultaneous small contraction does not increase that order. Consequently the proof of $w\le0$ works with $c\ell$ in place of $c\delta$. The strict central sign outside the core is preserved: at $|s|\ge2L$ in scaled coordinates (Z22) gives $q^0(0,\delta s)\ge c\ell\delta s^2$. The translated cubic costs $O_L(\delta\ell^2)$ in physical normal derivative by the translation and oddness; the fourth power and high terms cost at most $C c\delta\ell L^{-5/2}$ and $C\delta\|x_0\|L^{-3}$ respectively by the separated kernel proof of cost9-close. Here all fixed remainder terms are $o(\delta\ell)$, including the returns just estimated. The constant on the fourth power is independent of $L$ by the localized estimate for $\gamma y$ in (C5). At larger fixed distances use (Z22) or the positive reference margin. In particular $L,c,M,r,\delta$ can be chosen in the order of cost9-close (choose the radius constant $M$ before $c$).

In the central box compare $E$ with $\mathcal S_\delta$ plus the odd Cauchy solution of normal data $3\ell u^2$ and the Poisson term for $-\ell\chi(s)u^3\psi(u)$. This comparison has symmetric cubic term exactly as in sharp-high §3, its difference from $\mathcal S_\delta$ having analytic bound $O(\ell)$. The error on the real half-box is at most $C_L(c\ell+\|x_0\|)+O_{{\rm ref},L,r}(\ell\delta)$. The trace of the error is again $u^4 b(s)$ in the central box, and the axis normal derivative of the error vanishes. Analytic recovery and (D26) give
$$
        \|x_0'\|\le C_L r^3(c\ell+\|x_0\|+r\ell)
                           +O_{{\rm ref},L,r}(r^3\ell\delta).
$$
Subtract $\mathcal S_\delta$ itself, rather than just $au$, before estimating the analytic antisymmetric part. These bounds replace (C7) and preserve (Z24). The root estimate of cost8-root uses only the negative sign and nonzero quadratic slope with fixed parameters, so it applies with $\ell$ in the trace instead of $\delta$. Explicitly $g/v^3$ has upper bound zero and in the central subbox is at most $-\ell/2$ by the choices in (Z24). The implicit operation (H29) gives $H=O_r(\ell)$ through $2h+6$ scaled derivatives: the coefficient $b$ is in $H^{m-3}$ and the high term is bounded through every fixed derivative with $r$ fixed. The needed field derivatives through $2h+8$ follow by lifting in the scaled equation, and division of the trace by $v^3$ uses only three more orders. The argument for the tiny exterior roots (C8) is unchanged. The positive quadratic coefficient of the physical graph can now be small, of order $\ell/\delta$; it is positive on the single final body. The nonzero sign margins giving analyticity of the open exposed side are needed for that body only.

## 3. Calibrating the missing phase in physical coordinates

For the finite return use the pressure of the coupled solution on the **new** graph. For the real component use the normal derivative there even before it has been imposed that the real field of the coupled solution vanish on that graph. Its reference-plane trace in the coupled problem is the prescribed real datum. Take the imaginary-minus-real pressure differences in the actual chart through order $2h$ minus the targets in (Z20), along with the spectral and prefix defects. At the fixed point these are exactly the desired physical quantities.

To check the return estimates, first $G^0(P+\delta X)=O(\delta^2)$ through all required scaled derivatives by the zero boundary, $|z_0|\le\delta^{3/2}$ and bounded higher physical derivatives. The scaled real field has the same bound before division by $\delta^2$. The coefficient changes in the imaginary pullback have order $O_r(\ell)$ through the required scaled derivatives. As in (R23) both field errors in physical $H^1$ are $O_r(\ell\delta^{5/2})$, by the real lift and the $O(\delta)$ old gradient on the main support of volume $O(\delta^3)$. The other terms are smaller by the exponent chosen in $\epsilon$: in the reference physical charts the auxiliary trace and its first four derivatives cost at most $C_r\epsilon\delta^{-4}$, the graph displacement near the unaffected pressure zeros has the same small-order property by (C1),(C8) and the ring root, and a cutoff on width proportional to $\delta$ costs one further inverse power. The collar extensions can be chosen as in cost9-close. The annular source return is thus $O_r(\ell\delta^{5/2})$ and stays in its ball.

On scaling the main box, the errors divided by $\ell\delta^2$ have bounded local $L^6$ and gradient $L^2$, by the physical error bound and change of variables. The real error has scaled trace with the corresponding fixed high-order bounds. The imaginary error has zero trace and scaled volume forcing bounded through the needed orders by the coefficient change and $O(\delta^2)$ reference estimate. Local estimates give bounded derivatives through $2h+2$ there for these normalized errors. Translating the real derivative from the reference plane to the graph, and undoing the imaginary pullback and changing the unit normal, have the same order since the graph is $O_r(\ell)$ in scaled variables with these derivatives. Thus a physical order-$j$ chart derivative of pressure changes by at most
$$
                           C_r\ell\delta^{1-j}
                              \qquad(0\le j\le2h).                \tag{Z25}
$$
This bound, including the zeroth derivative, fits the respective finite balls by the choice of $p$. The spectral defect changes by $O_r(\ell)$ by the same $C^1$ transverse chart perturbation as in (R25), and the separated prefix and other readings are controlled by the physical error estimates. This proves invariance of the finite boxes for the modified outputs. Their continuity and compactness follow from the same smooth convergence with scales fixed. All other coordinates obey the same fixed point proof, giving an actual physical body and (Z20).

Finally, the field $G=\Im U-\Re U$ has zero Dirichlet value on the actual graph. Since its normal derivative has leading term (Z20), recursive Cauchy differentiation in flattened coordinates gives zero derivatives of $G$ through order $2h$ and a leading homogeneous harmonic term of degree $2h+1$ with plane value zero and plane normal derivative $\sigma_h u^{2h}$. Equivalently subtract successive homogeneous terms: at the first possibly nonzero degree the equation is harmonic and all curvature corrections involve lower terms already zero. The unique such harmonic is
$$
        \frac{\sigma_h}{2h+1}\Im (u+ia)^{2h+1}.
$$
At $x=0$ we have $u+ia=t e^{i\pi/4}$, so its $x$ derivative is $t^{2h}/\sqrt2$. The real component has all mirror rows zero. Therefore on the visible arc of directions
$$
     \partial_x\Im U(P+t e_z+s e_y)
                  =t^{2h}/\sqrt2+O((|t|+|s|)^{2h+1}).           \tag{Z26}
$$
This is an independent failure on all sufficiently late samples of the chosen physical body, uniform over the directions. Allowing the order $h$ to vary reselects the finite chart and both small scales. Passing to a common limit in $h$ has not been justified.
