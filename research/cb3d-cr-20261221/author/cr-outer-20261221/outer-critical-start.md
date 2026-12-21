# Divergent density on the actual pressures with loss of the radial complex bound

## ZC1. Statement

Use the true two-sided construction U and the notation Y, YB and PD. Write $H$ for the physical positive graph in the scaled meridian coordinates $u,a$. The actual exterior still uses precisely the prescribed unit plane. All controls modify real geometries and the two actual chamber modes, never the incident field.

**Theorem ZC.** In U, replace only the complex bound (NC1) on the positive arm by the weaker sector assertion below. Keep in particular the whole analytic open face with no rotational patch, the smooth closed faces, the nonparallel true leading directions and their nonvanishing, the isolated complete even doublet at one, the exact all-order conormal agreement around the seam, and the $C^\infty$ approach to zero of the open-face error in the sequence of physical members. One can impose on **each fixed member** all of the following properties.

1. For some $\epsilon_0>0$ and successively sufficiently small scales $r_j\downarrow0$, there are
$$
             m_j=\left\lfloor\frac{\epsilon_0}{j r_j}\right\rfloor
$$
complete angular circles of exact pressure equality in the reference parameters $[r_j,2r_j]$. Their radii are $R_{j,i}=r_j\exp((\log2)i/m_j)$, $1\le i\le m_j$. The physical $u$ coordinates are uniformly comparable to these radii, with quotient tending to one. Thus the genuine equality circles satisfy
$$
                         \sum_{j,i}R_{j,i}=\infty .                 \tag{ZC.1}
$$
Both actual real pressures are read on every circle without any angular projection.
2. On a further fixed interior circle the discrepancy (YC.1) is a prescribed sufficiently small nonzero real vector. No choice of basis can give equality on the whole open face. The Robin loss is strictly positive and the full complex far fields of the legal mirror pair differ.
3. For some positive continuous $\eta(t)\to0$ as $t\downarrow0$ and some $c>0$, the graph is holomorphic for
$$
      0<|u|<a,\qquad |\arg u|<\pi/2-\eta(|u|),\qquad
                            |\Im\theta|<c\Re u .                   \tag{ZC.2}
$$
It obeys there
$$
                   |u|\log^+|H(u,\theta)|\le C\eta(|u|)^2 .       \tag{ZC.3}
$$
We may require $\eta(t)\ge\sqrt t$. In particular the logarithmic growth is $o(1/|u|)$ on a sector with opening tending to $\pi$. The graph cannot satisfy the bound and domain in (PD.1) for any admissible constants, by (ZC.1), the second assertion and PD1. Thus if one uses also a necessary (PD.1) theorem for matching with this nonvanishing leading pressure, that theorem excludes **every** such completion of these outer envelopes, independently of the chosen chamber here.

As usual the index $j$ in these additional properties concerns a sequence of scales on a **single finite** geometry. It is not the index approaching a degenerate room in U. The result shows the role of complex control in the density criterion. It does not produce zero loss. The nonzero datum in item 2 is an explicit choice in the construction. We make no assertion here that choosing zero instead produces a match or preserves a bounded holomorphic graph in the tangent disk.

## ZC2. Scales, prior readings and the first nonzero line

We give the argument as changes to Y and YB, using their kernel, retuning and iteration proofs. The main extra estimates are needed because in the present regime the sums over one group have order $1/r_j$, outside the $r_j^{-o(1)}$ regime of YB1. We give the annular estimates in detail, including the scalar compatibility in the recovery of the existing seam rows.

Start at a fixed member of U10. First use Y14–Y18 at one small but fixed reading $R_*$ with a **nonzero** assigned value for (YC.1), for example $(e^{-1/R_*},0)$. All line residuals in that argument are measured after subtracting the assigned vector. Equations (Y.6) and (Y.32) give the same arbitrarily high inverse-power accuracy for the start, the derivatives are exactly the same, and the three-control retuning is unchanged. We retain this first reading thereafter. In the rest of the argument the terms “line error” and “line correction” at this radius use its assigned value. This first insertion may use the original profile (Y.19). Use the second displacement direction specified below also at this first reading, with the open-complex convergence convention given below. Its scalar alone still has the bounds of Y9. No full disk reversion for this second vector is needed.

Now take a group at a new scale $r=r_j$, with $m=m_j$ and $R_i=R_{j,i}$, abbreviating the notation for one insertion. Require $r_{j+1}<r_j^2/16$ and take $r_1$ small compared with $R_*$. The parameters in this insertion are
$$
          \tau=\epsilon_0/m,\qquad K_i=\tau R_i,\qquad
          j r\le\tau\le2j r,\quad R_i\in[r,2r],\qquad m r\le\epsilon_0 .
                                                                    \tag{ZC.4}
$$
Take $r$ sufficiently small at each fixed $j$. All constants for the inverse on **previous** groups may depend on their full list of radii. Estimates involving $r$ tending to zero with that list fixed will be used only in the insertion of this single new group. In contrast the constants multiplied by $m r$ in the new group's internal inversion are taken uniform at every insertion. We maintain a fixed bounded neighborhood in all the finitely many low real and shifted graph orders and the real form and inverse bounds used for those constants. These bounds are available by the small updates of Y17–Y18, with the width allocation there. The finite order required is chosen before the new scales. No uniform bound over the arbitrarily high orders imposed in successive seam equations is used. Throughout use $K_i$ as the line width; the positive constant $\epsilon_0$ will be chosen sufficiently small independently of the group number.

Keep the original positive reference coordinate $s=U_*$, $T_l$ and shift $\chi(s)$ of Y2. Use the original direction of displacement of V1 for the old starting terms and all central seam updates. For every **line** update only, use also a second meridional direction in that same additive reference chart,
$$
       \mathcal D_2=(-1,Y/R_{**})/\sqrt2,\qquad
            R_{**}=\sqrt{R_c^2+\exp(-2L/X)},\qquad L>0             \tag{ZC.5}
$$
in the notation of V1. Here $X$ and $Y$ in (ZC.5) are the axial and transverse coordinates of the positive rotational reference. All additions are made over that reference, with the same angular parameter. The actual two smooth pressure problems are recomputed on the sum of the displacements. The difference from the old direction is flat at the seam, and on every compact subset of the open arm the second direction is analytic, including at the pole. In particular (ZC.5) changes none of the low orders of the normal speed factor in Y4. Rotational comparisons use this same direction for these new inputs. The two tangential changes of $u$ from these displacements are both flat on the real arm. The faster flatness of the second will be used on the complex sectors. It is not used to infer any radial complex extension of a pressure.

## ZC3. Profiles and cross-group factors

For $R_i$ in the new group put $v=s/R_i=1+\tau t$ as in YB2. Replace its weight by
$$
 \begin{split}
  W_i(t)={}&
  \exp[-\tau^{-1}(\sqrt v+1/\sqrt v-2)]\,
      {\rm sinc}^{200}(\log v/\tau)
      {\rm sinc}^{200}(\pi m\log v/\log 2)\\
     &{}\times\prod_{R'\ {\rm earlier}}\frac{B_{R'}(s)}{B_{R'}(R_i)},
      \qquad
      B_{R'}(s)=\left(\frac{s^2-(R')^2}{s^2+(R')^2}\right)^{16}.
 \end{split}                                                       \tag{ZC.6}
$$
Use the same conditions (Y.17)–(Y.18), (YB.5), with the three entries of (Y.18) regarded as the prescribed vector row. Thus the factors for **earlier** readings in the profile are included in the moment calculation itself. No further factor from (Y.20) is used. As each group is added, multiply the **directions** of every earlier group for future corrections by
$$
                     \prod_i B_{R_i}(s)/B_{R_i}(R')                \tag{ZC.7}
$$
at its own center $R'$. The already applied displacements are never changed by such multiplication. Keep the triple of angular amplitudes, the divisor $v$, $T_l$ and $e^{-d|l|s}$ of (Y.19), and use (ZC.5). All velocities are zero on every one of the lines; within a group the last sinc provides the off-diagonal zeros.

Here are uniform real bounds. On the real axis each $B$ is at most one in modulus, with $|(s\partial_s)^k B|\le C_k$ and with its positive-order logarithmic derivatives in the sense $(s\partial_s)^k B$ of size $O_k(\min((s/R')^2,(R'/s)^2))$. For $k=0$ apply the last bound to $B-1$. At the centers of a new group the denominator product is arbitrarily close to one at sufficiently small $r$ with the old list fixed. The same holds for the change in the denominators of (ZC.7) since $m r^2\to0$. We require successive changes in these products at earlier centers to be summably small, leaving a fixed lower bound. Thus all denominators in each active profile are bounded below in product by a common positive number.

The real derivative bounds in $t$ of YB2 hold uniformly at the insertion, with the exponential there reduced by a fixed constant and with the $|t-t_0|^{16}$ gain at every companion center. For detail, on $1/2\le v\le2$ the scaled derivatives of the old product are uniformly bounded since the new scale is chosen sufficiently small relative to the entire old finite list. For the rest of $v>0$ one can enforce the same estimates all the way up to $v=r^{-1/4}$, using the fixed old list and $s\le2r^{3/4}$. For $v>r^{-1/4}$, fixed powers of the old list size from finitely many derivatives can be absorbed at sufficiently small $r$ by reducing the exponential in $\sqrt v$. The derivative of the exponent in (ZC.6) in $t$ costs only powers of $v,1/v$ since $\partial_t=\tau\partial_v$. The real exponential is bounded by $e^{-(\sqrt v+1/\sqrt v-2)}$. On compact $t$ intervals its limit as $\tau\to0$ is one. Thus the matrix argument of YB2 applies with a uniform inverse bound for small $\epsilon_0$. One can see the uniformity directly by the compactness argument there: in a contrary sequence with $\epsilon_0\to0$ the old factors on the new scale can be required to tend to one with every needed fixed derivative by the preceding choices, and $W_i$ has exactly the limiting weight of YB2. In particular both real mean conditions and (Y.18) hold exactly, not up to errors depending on the earlier groups.

For old profiles the extra product (ZC.7) converges with all derivatives to one on compact positive real subintervals. Its effect thereon at fixed old scales tends to zero also in all required real smooth norms including the endpoint. To check this split at $s=\sqrt[4]r$. Above that point the deviation and the fixed scaled derivatives are bounded by $C_k m r^2/s^2$ since the factors are $1+O((r/s)^2)$. Below it allow polynomial costs in $m,1/s$ and absorb them by the old real flat weight. These estimates also apply on the real charts with angular shifts, with the polynomial losses in the width decrement as in Y8. On approaching the new readings one retains one explicit zero of order sixteen for the relevant direction by extracting the corresponding factor. Estimates for the complex radial variable are treated separately in ZC9.
