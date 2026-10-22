**Complete original-source and external-input audit.**

This document accompanies a favorable nonauthor advice check of A06, not a verifier acceptance. All quantities below are those of the fixed original geometry and actual fields. Coefficient extraction is an algebraic decomposition of their finite recurrence; it does not authorize prescribing wall coefficients or primitive states independently.

**The accepted mathematical inputs used.**

| Accepted fact | Essential use in this check |
| --- | --- |
| 5c672a0e2a039ba2 | Entire first-period construction, actual primitive I,J,V and full gauged recurrence entering 49bf |
| 49bf9327e2f93d1d | Complete second finite prescription and its parameter polynomial, with the predecessor retained |
| ca96da6a801f83a9 | Entire P-nonzero exclusion and full P-zero equations, including the lower pole source Q5, constant second coefficient Q7, actual whole-wall current |
| aa913544e84338bb | Full all-degree finite recurrence, complete third-row constant responses, actual third-period necessity and eighth/ninth source extraction |
| e134fee5ad2d6fa8 | Lawful common one-sided jets, finite boundary order and two real phases on the nowhere-zero-twist orthogonal exposed loop |
| 2c98210dc59fde04 | Actual phase independence and period entrance; no new illumination or physical continuation |

The statements and complete carrying proofs were read. These are accepted inputs at the printed scopes, not claims that this advice audit re-proves all earlier long coefficient expansions. Exact baseline bindings are recorded in the exposure ledger. The finite-order argument in e134 Section 5 is internal and was read: weighted harmonic frequency identities with the correct outward-fluid normal, the inward center shift of size Ar^2, dyadic convexity, and the product lift to Helmholtz. It is not an uncited external boundary unique-continuation theorem. No inference that interior analyticity alone prevents flat boundary data is being used.

**Essential external theorems inherited by the physical entrance.**

No new external theorem enters the A06 finite algebra. For completeness the following original cited sources were personally inspected at their actual statements; no theorem is inferred from a search snippet.

1. Chandler-Wilde, Graham, Langdon and Spence, *Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305, DOI 10.1017/S0962492912000037. Lemma 2.5, printed p.105, gives the uniform outgoing Helmholtz far-field expansion. Lemma 2.7, printed p.106, gives vanishing of a Sommerfeld solution in a connected Lipschitz exterior when its large-sphere L2 mass tends to zero. The source's exterior setup and both lemmas were checked in the [author-hosted primary PDF](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf), PDF pages 18–19 (one-based), and archived text lines 700–860. Apply outside a ball containing both obstacles: k>0, C2 regularity, radiation, and connected smooth exterior all hold. Equal far fields make the outgoing difference O(r^-2) in three dimensions, so its sphere mass tends to zero. Continuation into connected E is a separate step. The source's far-field normalization does not affect vanishing. No Lipschitz assumption on the whole intersected exterior is needed.

2. John K. Hunter, *Notes on Partial Differential Equations*, Chapter 2, Theorem 2.10 and Corollary 2.11, printed pp.24–25, chapter PDF pages 7–8 (one-based): C2 harmonic functions on an open set are real analytic; equality of all derivatives at one point propagates on a connected open set. The statements and derivative-estimate/continuation argument were read in the [author-hosted chapter](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf). For Helmholtz, the direct identity \(\Delta_{x,t}(e^{kt}u(x))=0\) transfers the result to each real component. The product is taken only over an actual fluid domain E or G_j. Connectedness and interior regularity hold there; no assertion across material follows.

3. Hunter, Chapter 4, Theorem 4.28, printed p.114, and Theorem 4.31, printed p.116, chapter PDF pages 26 and 28 (one-based). For the uniformly elliptic divergence-form operator (4.34)–(4.35), coefficients C^(r+1) and forcing H^r give H^(r+2) interior regularity to an H1 weak solution; on a bounded C^(r+2) domain the same holds up to the boundary for an H0^1 solution. The estimate includes the solution's L2 norm. Definitions (4.18), (4.34)–(4.37), the interior statement, boundary argument, higher-order statement and smoothness conclusion of Corollary 4.32 were inspected in the [author-hosted chapter](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). Here the matrix is the identity, the original walls are smooth, and k^2u is treated as forcing. Truncate each own exterior outside a ball and subtract a smooth lift of the artificial outer trace; bootstrap the existing solution and use the accompanying Sobolev conclusion. No invertibility or nonresonance assumption enters. The source refers to a textbook for a general higher-order proof; that further textbook is not claimed as read.

The harmonic lift is an extra coordinate over the same true-fluid domain, not an extension of the physical field through a wall. The common jets are limits from the exposed common-fluid quadrant. Smooth auxiliary Taylor extensions, where named in accepted proofs, are not required to satisfy a physical PDE in material. The finite rational Green test at a negative parameter is likewise only a Laurent test on the punctured sector.

Fernandez-Bertolin–Grochenig–Jaming arXiv:1711.05520 is mentioned as a mechanism in the accepted historical proof. Its full-neighborhood irrational-angle theorem is not invoked here. No N strict-nesting theorem or author-level A05 Euler comparison is imported.

**Fifth-wall residue, both channels retained.**

Use \(A_j=\tau(\partial_s+2ju)\), \(\rho_j=w^j/\tau\), \(I=T_1Q\), \(J=T_1R\), and \(I_R=wJ\). Thus \(I_R'=\rho_1R\) and \(I_R(0)=I_R(L)=0\). At the rational extraction parameter n=-3 the full regular arrays preceding the first pole are

\[
V_0:(0,1)_{q=0},\quad V_1:(3a,3e)_{q=1},
\]

\[
V_2:(3\tau u/2,M/8)_{q=0},\quad
       (3(2ae-v),3(J-V))_{q=2},
\]

where \(M=V_\star-8\tau^2+4lu+4u^2+2u'\). In particular c20=-n tau u/2 and c22=nv+n(n+1)ae give the signs independently. The degree-four tag-two divisor is 4(n+3), hence

\[
(P_c,P_s)=-\tfrac14[\widehat Q_0V_2+\widehat Q_1V_1+
                                  \widehat Q_2V_0]_{q=2,n=-3}.
\]

Its harmonic correction is (-Pc,K), with \(K=-2T_2R_2\), \(R_2=\operatorname{Res}_{-3}E_2\). The entire accepted second-period collapse has no -3 pole, so \(\int\rho_2R_2=0\). K is therefore a completed periodic based state, with \(A_2K=-2R_2\).

Writing \(L_s=\partial_s+l+2u\), direct differentiation of \(A_1J=R\) gives

\[
L_sJ=R/\tau+lJ,\quad
(L_s^2+V_0-\tau^2)J
 =V_\star J+[R'+(4l+2u)R]/\tau.
\]

This proves \(P_s=P_s^0-(3/4)V_\star J\), with Ps0 the complete local expression in A06 (1.2), including Dloc and the R derivative term. This uses the full operator, not a principal-part replacement.

The last fifth-wall shift of the residue section has derivative factors -1 on tag two and +1 on tag four; the corresponding second-wall sine signs are -1,+1. With \(S_5=d_1+d_2\), \(D_5=d_1-d_2\), the entire explicit fifth contribution is -Ps S5+K D5. A harmonic first born at fifth or higher wall order cannot reach the next new -3-pole tag; the remaining shifts of a residue born at degree four have advance at most four. Therefore

\[
R_3=H_3-P_sS_5+KD_5,\qquad
C_1=-\tfrac23\int\rho_3R_3.
\]

H3 is the complete finite extraction after the displayed subtraction, including every lower source and propagated state. It is not an unidentified remainder. The factor -2/3 includes both the residue normalization two and 1/n=-1/3.

As \(Q=D_5+B\), the exact product rule is

\[
A_3(KI)=KQ-2IR_2.
\]

Its integral is \([w^3KI]_0^L=0\). Thus

\[
C_1=\tfrac23\int\rho_3[P_sS_5+KB-H_3-2IR_2].
\]

**The old scalar equations and their weighted use.**

The full accepted P-zero lower conditions are

\[
\int\rho_2Q_5=0,\quad Q_5=V_\star S_5+4L_5,\quad
L_5=H_{00}-H_cR-2IR,
\]

\[
H_c=-5a^2+2e^2-V-V_\star/16+\tau^2/2-lu/2-u^2-u'/4,
\]

and

\[
\int\rho_2Q_7=0,\quad Q_7=g_1=S_7+B_6,\quad
B_6=4(ef_{1,6}-af_{2,6})+g_{1,low}.
\]

H00 is the full accepted -1 second-row residue coefficient after its specified J-group and Vstar S5/4 subtraction. The entire g1, including g1low, was independently regenerated in this check. The coefficient four comes from n(n+5)-n(n+1), not from dropping the displaced degree-one section.

Define the complete based primitives \(J_5'=\rho_2Q_5\) and \(T_7'=\rho_2Q_7\), both zero at 0 and L. For a periodic multiplier eta,

\[
\int\rho_2\eta Q_5=-\int\eta'J_5,\qquad
\int\rho_2\eta Q_7=-\int\eta'T_7.
\]

Using eta=I_R gives, with no missing endpoint,

\[
\begin{split}
C_1={}&\tfrac23\int\rho_3[P_s^0S_5+KB-H_3-2IR_2]\\
 &+\tfrac12\int\rho_1RJ_5+2\int\rho_2I_RL_5.
\end{split}
\]

An unweighted scalar zero has not been multiplied by a nonconstant function for free. The derivative cost is exactly retained.

**Seventh, eighth, and ninth walls.**

The split contribution of nS7 to the second state is \(-n(n+5)T_2S_7/(n+4)\). In this split alone, T2 means the explicit based interval primitive. S7 need not have zero period. This propagated column has only possible poles -4,-5,-6,-7, so it is regular at -1 and -3 regardless of its separate endpoint mismatch. Only the completed Q7 state is asserted periodic.

The direct degree-two displacement into E3/n has terms \(s_{20}D_7+(n+2)Z_1S_7/n\). Their -1 residues are respectively -Vstar/4 and -2J. Multiplication by the outer residue normalization six gives the complete identity

\[
C_9=C_{9,low}-\tfrac32\int\rho_3V_\star D_7
                         -12\int\rho_3JS_7.
\]

Its endpoint-correct rearrangement is

\[
C_9=C_{9,low}-\tfrac32\int\rho_3V_\star D_7
              +12\int\rho_1RT_7+12\int\rho_3JB_6.
\]

The sign and normalization of the seventh-wall difference are retained. C9low is exact extraction from the full rational source after these explicit terms, not a discarded term.

No bulk term sees eighth/ninth coefficients at this degree. The entire next odd response and degree-one displacement give n(n+7)-n(n+1)=6n. Hence

\[
C_0=C_{0,low}+\int\rho_3[6(ef_{1,8}+af_{2,8})+f_{1,9}-f_{2,9}].
\]

This is consistent with the original definition \(C_0=\int\rho_3(e_1-16e_3)\); e3 has no eighth/ninth dependence and its full period is zero. C0low remains the exact finite extraction, not an unresolved parameter remainder.

**R_nm is not deleted.**

For the two actual origins, put \(J_{nm}=(D_9/2)J_5+12D_1T_7\). The source preserved from A05(11.4) is exactly

\[
\begin{split}
R_{nm}={}&\tfrac{2D_9}{3}\int\rho_3[P_s^0S_5+KB-H_3-2IR_2]
            +2D_9\int\rho_2I_RL_5\\
 &+D_1\left[C_{9,low}-\tfrac32\int\rho_3V_\star D_7
                                +12\int\rho_3JB_6\right],\\
p_{nm}={}&\int\rho_1R J_{nm}.
\end{split}
\]

Multiplying the full C1 and C9 expressions gives \(D_9C_1+D_1C_9=R_{nm}+p_{nm}\). The whole collapse and the actual roots give precisely

\[
R_{nm}+p_{nm}=0,\qquad
D_9\left\{C_{0,low}+\int\rho_3[6(ef_{1,8}+af_{2,8})+f_{1,9}-f_{2,9}]\right\}-8C_9=0.
\]

No division by a residue, Vstar, R, or a primitive was used. This includes their zeros. The source expression at A05 (11.4) was directly read and compared; its earlier Delta terms are removed only by the newly checked entire remainder proof.

All based endpoints in the following pairing vanish:

\[
p_{nm}=-\int I_R\rho_2[(D_9/2)Q_5+12D_1Q_7]
       =\tfrac12\int(I_R'J_{nm}-I_RJ_{nm}').
\]

This is a skew pairing, not a square. R_nm compensates it in the full equation. The term \(-(3/2)\int\rho_3V_\star D_7\) also remains independently present. These identities do not produce a source sign or pointwise rigidity; they do not prove that no other method could do so.

**The all-zero branch and current normalization.**

C0=C1=C9=0 is retained as three complete integral equations:

\[
\begin{split}
0={}&\int\rho_3[P_s^0S_5+KB-H_3-2IR_2]
                 +\tfrac34\int\rho_1RJ_5+3\int\rho_2I_RL_5,\\
0={}&C_{9,low}-\tfrac32\int\rho_3V_\star D_7
                 +12\int\rho_1RT_7+12\int\rho_3JB_6,\\
0={}&C_{0,low}+\int\rho_3[6(ef_{1,8}+af_{2,8})+f_{1,9}-f_{2,9}].
\end{split}
\]

None sets individual summands to zero. If the residues are nonzero, the exact discrete ratio and both sign relations in REPORT.md remain necessary; no general-source exclusion follows merely from their interval bound.

The accepted whole own-wall current is

\[
\int_{\Gamma_i}\delta_i\operatorname{Im}
   (\overline q_i\,d_{T_i}\cdot\nabla_{\Gamma_i}q_i)=-k^2F_{gap},
\quad
F_{gap}=\frac{k}{16\pi^2}\int_{\mathbb S^2}(1-(d\cdot\omega)^2)|F|^2>0.
\]

Consequently the entire complementary own-wall term is -k^2Fgap-Cwall_i and tends to -k^2Fgap as the accepted collar term tends to zero. No wall component or hidden-fluid source was removed. This identity supplies no cancellation of the retained terms above. No source step required for this A06 consumer remains unchecked; the unresolved issue is a new restriction on the actual correlated sources, which the candidate does not claim.
