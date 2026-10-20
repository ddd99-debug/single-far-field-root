# C154 regional physical source exclusion

Status: AUTHOR_RESEARCH. This is a complete scoped candidate, not an independent
verification return. RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.

Fix the original \(k>0\), \(d\in S^2\), and coefficient-one incident field
\(p(x)=e^{ikd\cdot x}\). Put
\[
 K=\{x\in\mathbb R^3:\sum_{j=1}^3(x_j^4+x_j^2)<1\},\quad
 D_\rho=\rho K,\quad \Omega_\rho=K\setminus\overline{D_\rho},\quad 0<\rho<1.
\]
For \(B=K,D_\rho\), let \(U_B=p+u_B^s\) be the actual sound-soft total field,
with outgoing scattered field normalized by
\(u_B^s(r\theta)=e^{ikr}F_B(\theta)/r+O(r^{-2})\).
All observation directions and the complete complex far field are retained.

Define the exact constants
\[
 q=\sqrt{\frac{\sqrt3-1}{2}},\qquad
 G(s)=2s^3-15s^2+24s+1,\qquad
 s_*\in(5,129/25),\quad G(s_*)=0,
\]
\[
 c_*=\frac1{\sqrt{\sqrt{s_*}(s_*-3)}},\qquad
 \rho_*=\frac{c_*}{q},\qquad
 R_{\max}=\sqrt{\frac{\sqrt{21}-3}{2}},\qquad
 k_*=\frac{\pi}{R_{\max}(1-\rho_*)}.
\]
The specified root is unique. In particular
\[
 0<\rho_*<1,\qquad c_*>\frac9{20},\qquad
 \rho_*>\frac9{20q}>\frac{\sqrt2}{5r_*},
 \quad r_*=\sqrt{\frac{\sqrt5-1}{2}}.
\]
The decimal \(\rho_*\approx0.747887\) is descriptive only.

The claims submitted for later independent review are:

1. **New regional physical exclusion.** For every \(k>0,d\in S^2\) and
   \(0<\rho<\rho_*\), \(F_{D_\rho}\ne F_K\). Equivalently the original
   \(\delta_d\) is excluded from the true two-wall measure collision kernel.
   This includes the explicit closed subrange \(0<\rho\le9/(20q)\).
2. **Complete-shell consequence.** For every nonzero
   \(w\in H^1_0(\Omega_\rho)\),
   \[
   \frac{\int_{\Omega_\rho}|\nabla w|^2}
        {\int_{\Omega_\rho}|w|^2}
   >\frac{\pi^2}{(1-\rho)^2R_{\max}^2}.
   \]
   Consequently a hypothetical physical collision must obey both
   \(\rho\ge\rho_*\) and \(k(1-\rho)>\pi/R_{\max}\).
   In particular **all** \(0<\rho<1\) are excluded when \(0<k\le k_*\).
3. **Strict pairing on the entire eigenspace.** In either exclusion range,
   let
   \[
   E_{\rho,k}=\ker(-\Delta^D_{\Omega_\rho}-k^2),\quad
   T_\rho w=\partial_{\nu_K}w|_{\partial K},\quad
   f_\rho=U_{D_\rho}|_{\partial K},\quad
   g_K=\partial_{\nu_K}U_K.
   \]
   Then \(f_\rho\ne0\),
   \[
   \int_{\partial K}\overline{f_\rho}\,T_\rho w=0
       \quad(w\in E_{\rho,k}),
   \qquad
   \Im\int_{\partial K}\overline{f_\rho}g_K
       =-k\|F_{D_\rho}-F_K\|_{L^2(S^2)}^2<0,
   \]
   and
   \[
   \operatorname{dist}_{L^2(\partial K)}(g_K,T_\rho E_{\rho,k})
   \ge\frac{k\|F_{D_\rho}-F_K\|_{L^2(S^2)}^2}
            {\|f_\rho\|_{L^2(\partial K)}}>0.
   \]
   No eigenvalue multiplicity or low channel is discarded.

These claims do not establish A154 for arbitrary measures, do not exclude
every remaining pair with \(\rho\ge\rho_*, k>k_*\), and do not solve general CB.
No full-target verified blueprint is asserted.
