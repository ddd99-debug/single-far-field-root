# C153 qualitative physical high-frequency theorem — candidate

AUTHOR_RESEARCH; frozen for independent review, not accepted or self-verified.
RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.

## Fixed objects and hypotheses

Let
\[
 K=\{x\in\mathbb R^3:\textstyle\sum_{j=1}^3(x_j^4+x_j^2)<1\},
 \qquad D_\rho=\rho K,\quad
 \Omega_\rho=K\setminus\overline{D_\rho},\quad 0<\rho<1.
\]
Fix the original \(\delta\in S^2\). At every comparison the two obstacles
use the same positive real \(k\), the same \(\delta\), and the same
coefficient-one incident wave \(p(x)=e^{ik\delta\cdot x}\).
Let \(U_B=p+u_B^s\) be the actual exterior Dirichlet total field, with
outgoing scattered field and complete complex far field
\[
 u_B^s(r\theta;k,\delta)=r^{-1}e^{ikr}A_B(\theta;k,\delta)+O(r^{-2}).
\]
Normals point out of the obstacle. Put
\[
 g_K=\partial_{\nu_K}U_K,\quad
 E_{\rho,k}=\ker(-\Delta^D_{\Omega_\rho}-k^2),\quad
 T_\rho w=\partial_{\nu_K}w|_{\partial K}.
\]
The eigenspace is the complete complex eigenspace, with every multiplicity.

## Claims submitted

1. Write \(\nu_K(y(\theta))=(\theta-\delta)/|\theta-\delta|\) for
   \(\theta\ne\delta\), and
   \(\phi_\delta(\theta)=(\delta-\theta)\cdot y(\theta)\).
   There is a frequency-independent, nonzero amplitude \(a_\delta(\theta)\)
   such that the actual unfiltered physical far field satisfies
   \[
   A_K(\theta;k,\delta)
      =a_\delta(\theta)e^{ik\phi_\delta(\theta)}+O_{\theta,\delta}(k^{-1})
      =a_\delta(\theta)e^{ik\phi_\delta(\theta)}+o_{\theta,\delta}(1)
   \]
   at each fixed nonforward angle as \(k\to+\infty\).
   This is an instantiation of Majda's original PNAS Theorem 1,
   with its conjugated scattering-amplitude convention explicitly mapped
   in the proof. No angular-uniform remainder is asserted.

2. There exists a finite \(H(\delta)>0\) such that, for every \(k\ge H(\delta)\)
   and every \(0<\rho<1\),
   \[
   A_{\rho K}(\,\cdot\,;k,\delta)\ne A_K(\,\cdot\,;k,\delta),
   \qquad g_K\notin T_\rho E_{\rho,k}.
   \]
   Only the pointwise \(o(1)\) part of claim 1 is used for this conclusion.

3. For these same high-frequency parameters put
   \(f_\rho=U_{\rho K}|_{\partial K}\) and
   \(\ell_\rho(h)=\int_{\partial K}\overline{f_\rho}h\,dS\).
   Then
   \[
   \ell_\rho(T_\rho E_{\rho,k})=0,\qquad
   \operatorname{Im}\ell_\rho(g_K)
      =-k\|A_{\rho K}-A_K\|_{L^2(S^2)}^2<0 .
   \]
   In particular this strictly separates every complete high-frequency
   resonant block. Moreover \(f_\rho\ne0\), and the per-pair inequality
   \[
   \operatorname{dist}_{L^2(\partial K)}(g_K,T_\rho E_{\rho,k})
     \ge {k\|A_{\rho K}-A_K\|_2^2\over\|f_\rho\|_2}>0
   \]
   holds. No positive uniform numerical lower bound is claimed.

4. For this fixed original \(\delta\), the actual collision set
   \[
   \mathcal C_\delta=
   \{(\rho,k):0<\rho<1,\ k>0,\
       A_{\rho K}(\,\cdot\,;k,\delta)=A_K(\,\cdot\,;k,\delta)\}
   \]
   is finite, possibly empty.

## Dependencies and exact limits

The original PNAS theorem is an explicit classical external dependency.
Its announced statement and physical definitions have been read in the
original scan. Its full CPAM proof has not been read here and is not
represented as a new proof by this author. The full C152 carrying bodies
are included in the accompanying proof field; old verdicts are not premises.

No numerical \(H(\delta)\), angular-uniform error, GO-L2 estimate, uniform
resonant far-field gap, frequency derivative, or all-direction-uniform
threshold is submitted. Finiteness neither locates nor eliminates any
remaining intermediate-frequency pair. No assertion of finiteness with
\(\delta\) varying is made. An arbitrary original fixed frequency cannot
be classified as high frequency without a separate comparison with \(H\).
The old Xi interval and its \(C_0\ne0\) condition are unchanged.
Full global \(T_{QN}\) and general CB remain unresolved.

The C152 conditional contradiction is reused, not claimed as a new C153
method. The C153 increment is the actual original-source recovery and
physical instantiation, closing that conditional input and yielding
claims 2–4 within their stated scope. Independent nonauthor review is pending.
