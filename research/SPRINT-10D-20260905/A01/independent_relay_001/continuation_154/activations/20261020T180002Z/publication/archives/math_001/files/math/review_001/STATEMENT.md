# C154 regional source exclusion with a short angular corollary

AUTHOR_RESEARCH. Complete scoped candidate for whole-package independent
native review by the coordinator. No review has been invoked by this author.
RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.

Fix the original \(k>0\), \(d\in S^2\), and coefficient-one plane
\(p(x)=e^{ikd\cdot x}\). Let
\[
 K=\{\sum_{j=1}^3(x_j^4+x_j^2)<1\},\quad D_\rho=\rho K,\quad
 \Omega_\rho=K\setminus\overline{D_\rho},\quad0<\rho<1.
\]
Let \(U_B=p+u_B^s\) be the actual sound-soft total field for \(B=K,D_\rho\),
with outgoing normalization
\(u_B^s(r\theta)=r^{-1}e^{ikr}F_B(\theta)+O(r^{-2})\).
The complete complex far fields and all observation angles are retained.

Define
\[
 q=\sqrt{(\sqrt3-1)/2},\quad
 G(s)=2s^3-15s^2+24s+1,\quad
 s_*\in(5,129/25),\ G(s_*)=0,
\]
\[
 c_*=[\sqrt{s_*}(s_*-3)]^{-1/2},\quad
 \rho_*=c_*/q,\quad R_{\max}=\sqrt{(\sqrt{21}-3)/2},
\]
\[
 k_\dagger={1\over R_{\max}}
       \sqrt{{\pi^2\over(1-\rho_*)^2}+6}.
\]
The root is unique; \(c_*>9/20\) and \(0<\rho_*<1\).

1. For every original \(k,d\), all \(0<\rho<\rho_*\) satisfy
   \(F_{D_\rho}\ne F_K\). The explicit subrange
   \(0<\rho\le9/(20q)\) is included.
2. A hypothetical collision for the original plane forces a nonzero
   symmetry component \(w\) in the complete shell eigenspace with no
   spherical harmonics of degree 0 or 1 on almost every sphere. Consequently
   \[
     k^2>{1\over R_{\max}^2}
                   \left({\pi^2\over(1-\rho)^2}+6\right).
   \]
   Combined with claim 1, this excludes every \(0<\rho<1\) whenever
   \(0<k\le k_\dagger\), including the frequency endpoint.
3. In either exclusion range put
   \(E_{\rho,k}=\ker(-\Delta^D_{\Omega_\rho}-k^2)\),
   \(T_\rho w=\partial_{\nu_K}w|_{\partial K}\),
   \(f_\rho=U_{D_\rho}|_{\partial K}\), and \(g_K=\partial_{\nu_K}U_K\).
   Normals point out of the obstacles. Then \(f_\rho\ne0\), and
   \[
   \int_{\partial K}\overline{f_\rho}\,T_\rho w\,dS=0
                         \quad(w\in E_{\rho,k}),
   \]
   \[
   \Im\int_{\partial K}\overline{f_\rho}g_K\,dS
          =-k\|F_{D_\rho}-F_K\|_{L^2(S^2)}^2<0,
   \]
   \[
   \operatorname{dist}_{L^2(\partial K)}(g_K,T_\rho E_{\rho,k})
    \ge {k\|F_{D_\rho}-F_K\|_2^2\over\|f_\rho\|_2}>0 .
   \]
   This quantifies over the entire eigenspace, with all multiplicities.

All of candidate_001's claims remain included through the unchanged
regional proof and the stronger all-ratio frequency corollary above.
The angular lower bound is asserted for a component forced by a collision,
not for every shell test function.
A154 for arbitrary measures and the remaining original-plane regime
\(\rho\ge\rho_*,\,k>k_\dagger\) are not proved.


Review scope: verify the complete three-claim regional theorem with all carrying proofs. The general A154, remaining-regime research notes, and general CB uniqueness are not asserted. Correctness of these claims does not certify literature priority or later author diagnostics.
