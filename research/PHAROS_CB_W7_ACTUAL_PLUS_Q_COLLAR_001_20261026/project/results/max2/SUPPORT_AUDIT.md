# Actual collar support audit

**AUTHOR/UNVERIFIED — max2, 2026-10-26.** Supporting proof: [GEOMETRY_AND_COST.md](GEOMETRY_AND_COST.md), especially §§2–3. No separate review or fact submission has been requested.

The collar geometry is sufficient for the full prescribed uncompensated motion. Two optional simplifications need additional support evidence: treating every rounded lip as a plateau translation, and commuting the entire ambient six-control extension with the collar.

Write \(\mathcal C\) for the torus core circle, \(q(x)=\operatorname{dist}(x,\mathcal C)\), \(r=q-8/k\), and \(d_*=a\|f\|_\infty<\delta/256\). AC6 §4 gives \(k\delta<1/2\); AC6 §7.2 proves the amplitude bound for the actual original step. These are source-derived inequalities, not new assumptions from PROBLEM.

| Actual object | Quantified conclusion | Exact source and proof boundary |
|---|---|---|
| Collar vector field support | \(q>29/(4k)\), \(\lvert x\rvert<40/k\) | Torus radii (32/k,8/k), \(-3\delta/2<r<-\delta/2\); direct calculation |
| Current fixed outer boundary | \(r=af(y)\ge-d_*\); distance to collar support at least \(\delta/2-d_*>127\delta/256\) | AC6 outer graph and original amplitude; \(q\) is 1-Lipschitz |
| Swept exposed housing wall | \(r=-\delta+\lambda f(y)\), \(0\le\lambda\le a\), entirely inside the plateau | Starts at \(r=-\delta\), moves at most \(d_*<\delta/256\) |
| Rounded outer lips | Exact radial ODE always applies; a sufficient whole-lip plateau test is \(6h^2/(100k)+d_*\le\delta/8\) | BE009 §3/AFFC (6.1): \(m_\epsilon\le\min G\le m_\epsilon+\epsilon\), active-coordinate gap \(2\epsilon\), \(\epsilon=h^2/100\); housing-active lip has \(0\le G_C\le3\epsilon\), hence inward depth at most \(6\epsilon/k\) |
| Reference cavity \(K_0\) | \(q\le z_1/k<3\pi/(2k)\), so fixed by collar | BE009 §3, AFFC fixed-object definitions; \(x_0\in\mathcal C\) |
| Physical cavity volume \(T_u(K_0)\), sphere wall pieces, moment support | \(q<9\pi/(4k)\); separation from collar support at least \((29-9\pi)/(4k)>0\) | Source range has \(\lVert DT_u-I\rVert<1/2\). Angularly unchanged rays and continuity imply \(T_u(x_0)=x_0\). Thus \(\lvert T_ux-x_0\rvert\le3\lvert x-x_0\rvert/2\). Physical densities are \(\sigma_j=(\phi_j/J_u)\circ T_u^{-1}\) |
| Entire ambient six-control cutoff support | **Not quantitatively located by the consumed texts** | BE009 gives a cutoff “near the cavity” and identity near tubes/junctions/housing/polar charts; it gives no outer radius for all of \(\operatorname{supp}(T_u-I)\) |
| Terminal channel parts in the transition band | Transported by the full flow; longitudinal and transverse derivatives retained | \(R'=\chi(R)f(y)\), \(R_r=\exp\int\chi'(R)f\), and the full differential in (3.6) of the proof |

The whole-lip test is a **sufficient optional test, not a proved frozen-parameter fact**. No inequality in the directly consumed selector/geometry ranges explicitly establishes it. A sharper check can use the actual largest lip depth instead of \(6h^2/(100k)\). No change of \(h,\delta,a\), or cutoff is made to force it. All geometric conclusions in the proposition use the exact ODE and remain valid without this test.

The separation of \(T_u(K_0)\) proves that the existing physical moment densities are fixed by the collar. It does not prove that the complete moment complement stays invertible, that physical loaded coefficients are stable, or that the entire ambient maps commute. Rounded inner junctions outside \(T_u(K_0)\) are not relabeled as moment support and are transported by the full map.

For any later \(\Psi_\lambda=\Xi_\lambda Y_\lambda\), retain

\[
 v_{\rm total}=W+(\Xi_\lambda)_*v_Y,
 \qquad (\Xi_\lambda)_*v_Y=(D\Xi_\lambda v_Y)\circ\Xi_\lambda^{-1}.
\]

The finite pushforward factor in proof (8.3) uses \(D^{\le m+1}\Xi\), \(D^{\le m}\Xi^{-1}\), and all actual \(D^{\le m}v_Y\). No compensated solution or allowed root range is supplied here.

At a future actual stop, geometry passes the complete map/inverse, topology, gap/reach/channel/corridor margins, finite charts, physical normals/area/reciprocals and prefix cost. The consumer must separately establish every field-dependent \(q\) condition, full inverse price, response bound, normalized strong observation bound and finite successor qualification that it uses.
