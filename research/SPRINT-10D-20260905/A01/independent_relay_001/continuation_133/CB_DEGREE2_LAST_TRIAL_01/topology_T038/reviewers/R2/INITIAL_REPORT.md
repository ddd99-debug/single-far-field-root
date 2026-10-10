# R2 initial independent whole-chain report

Terminal verdict: **PROVED**, scoped to the exact fixed-family theorem in the bound T038 review packet.

Declared theorem supported: **YES**. First unsupported mathematical arrow: **NONE**.

This is one independent informal nonauthor review. It is not a verification-service verdict, a Lean certificate, the other review, or root acceptance. Memory: **NOT_INITIALIZED**. Verification service: **NOT_SUBMITTED**. The stated known refusals were not retried or bypassed. No descendants, messages to another chat, Git/Goal actions, or writes outside `results/c018_topology/T038/reviewers/R2/` were performed. Requested role: `gpt-6-astra / ultra`, `fork_context=false`, `RH_MODE=RETHLAS_ONLY`; actual backend identity **UNKNOWN**.

## 1. Object, independence, and byte boundary

I read the current T038 authority and USER_TASK, then all 33 files of `results/c018_topology/T038/review_packet001`, including the four new mathematical modules, complete old statement/proof/P2/P3/P4, single-determinant clarification, prior A008, bindings, and narrowly scoped exact-check source/returns. The initial combined authority read was truncated; explicit subsequent reads repaired the authority coverage. No carrying packet read remains partial. READ_SCOPE.md records every hash and full line range. No peer review, stage RESULT/DECISION, root mathematical opinion, author final report outside the packet, or earlier independent/service judgment was read.

The four requested hashes match exactly:

| Object | SHA256 |
|---|---|
| CHECKSUMS.sha256 | `3ff93f2136c9726e34cdfe98425619204014f3b1627ec23940df0e68527d32f3` |
| STATEMENT.md | `df8316ea68e613fd3c6f65641d140350370812918941ca1dd675c23b9f179309` |
| PROOF.md | `7876876b56e1adc96e808253d992a62635e8574d741acf219134591a65929ba4` |
| FAMILY_FREEZE.json | `500d276383560727d92a3054051081084eddebe8529a1b254d09fee9a47c4009` |

All 32 manifest entries also match. Packet author-status labels, descriptions of earlier author activity, and `NOT_SUBMITTED` metadata are exposure/provenance only. They were not premises. Source-binding paths outside the packet were not followed: agreement of packet bytes with supplied hashes is established; an additional audit of remote/original storage or dispatch chronology is not claimed.

## 2. Exact statement and hypotheses reconstructed

Fix the original \(k>0\), \(d\in S^2\), and incident field \(p(x)=\exp(ikd\cdot x)\) with coefficient one. Only scattered fields satisfy the outgoing condition. The FF4 convention is \(s(x)=e^{ik|x|}F(\hat x)/(4\pi|x|)+O(|x|^{-2})\). Under \(y=kO^Tx\), \(Oe_3=d\), the dimensionless coefficient is \(A_l=kF_l/(4\pi)\), in the Legendre, not orthonormal, convention.

The single fixed integer is \(n=\lceil T\rceil+1\), and \(a=\pi n, b=a+\pi\). There is no free large-radius variable in the statement. Writing \(E=e^{36}\), the old constants are

\[
C_B=9+219E+216E^2+3888E^3,\quad R_m=2^{m-1}48^m,
\]
\[
C_2=R_2+C_B+216E,\quad M=16C_2+448R_3+1792R_4+1024000C_*.
\]

Here \(C_*\) is exactly the finite source/derivative recursion in old P2(6.2), reconstructed below. With

\[
C_6=e^6(6^4+21\,6^3+135\,6^2+258\,6+90)/72,
\quad K_6=C_6+2(9+C_6)^2,\quad L_6=10(K_6+1000),
\]
\[
T=100000+8M+2(C_6+10)+128L_6+(128\cdot56)^2+128\cdot132.
\]

All constants defining \(n\) use old degree-zero/one estimates. Their definitions do not depend on a new degree-two coefficient, a discovered root, or a new output bound. Each is a specified finite real expression; using a ceiling is an exact single integer definition, as the task allows.

The prescribed targets are \((0,\pi/2,\pi,3\pi/2)\). The actual integer degrees and signs are

\[
j_0=0,\qquad j_i=\left\lfloor \tfrac12\sqrt{1+4in\pi^2}\right\rfloor\ (i=1,2,3),
\quad \epsilon_i=(-1)^{j_i+1}.
\]

This is nearest-integer rounding of \((\sqrt{1+4in\pi^2}-1)/2\), ties upward. A tie would force \(\pi^2\) rational. Thus the symbolic degree/parity formulas determine actual single integers/signs; they do not leave a choice. The controls are real with \(Z=\sum_i|z_i|\le4/a\), and \(f=\sum_i\epsilon_i z_iP_{j_i}(d\cdot\omega)\). The two materials are \(D_z=\{r\omega:0\le r<(a+f(\omega))/k\}\) and the fixed \(B_{b/k}\). They have separate actual whole-exterior sound-soft problems with the same \(p\).

For \(H_l=A_l(D_z)-A_l(B_{b/k})\), set \(Z_1=\{z:Z\le4/a,H_0=H_1=0\}\), and \(Z_2=\{z\in Z_1:H_2=0\}\). The claim supported here is

\[
Z_1\ne\varnothing,\qquad \operatorname{Re}H_2(z)\le-50/a^3\quad\hbox{for every }z\in Z_1,
\]

with the unchanged geometry protection. Thus \(Z_2=\varnothing\), only in this one fixed family. Rotations about \(d\) preserve each actual obstacle and its incident field; uniqueness of the full forward solution implies that every \(m\ne0\) coefficient vanishes. This conclusion is obtained from the complete PDE, rather than assumed by deleting modes.

## 3. Full source, outgoing fields, and old nonlinear payment

The complete sphere total field in dimensionless coordinates is

\[
U_0(r,\mu)=\sum_{s\ge0}(2s+1)i^s
\left[j_s(r)-j_s(a)\frac{h_s(r)}{h_s(a)}\right]P_s(\mu).
\]

The Wronskian gives

\[
Q_s=-(2s+1)i^{s+1}/(a^2h_s(a))
=\frac{(2s+1)(-1)^se^{-ia}}{a\mathcal H_s(a)},\quad
\mathcal H_s(a)=\sum_{r=0}^s\frac{(s+r)!}{r!(s-r)!}\left(\frac{i}{2a}\right)^r.
\]

No source degree is discarded. For \(v_s=xh_s(x)\), its ODE gives the third-order equation for \(|v_s|^2\) printed in P4. Coefficient comparison yields positive coefficients \(c_0=1\), \(c_r=(2r-1)[s(s+1)-r(r-1)]c_{r-1}/(2r)\). Consequently \(|\mathcal H_s|\ge1\), \(|Q_s|/(2s+1)\le1/a\), and the factorial all-degree bound also holds. Positivity and detailed balance of the explicitly printed Gaunt coefficients justify both coefficient-algebra estimates and reverse-path transposition. These are estimates on functionals of the complete fields.

The complete outgoing comparison fields, with no factorial absorbed into their labels, are defined by

\[
b_m=W_m(a)=-\sum_{q=1}^m\frac{f^q}{q!}\partial_r^qW_{m-q}(a),\quad
W_m(r)=\sum_{s\ge0}(b_m)_s\frac{h_s(r)}{h_s(a)}P_s,
\]

for \(m=1,\ldots,4\), with \(W_0=U_0\). The radial source derivatives through order four are exactly \(Q,-2Q/a,[-1+(L_C+6)/a^2]Q,[4/a-(8L_C+24)/a^3]Q\), where \(L_C=-\Delta_{S^2}\). The recurrence defines all Taylor terms before any estimate; it does not assume an infinite convergent shape expansion.

I checked the complete old P2 source/collar budget as follows.

* In the squared norm \(4\pi\sum_s |v_s|^2(2s+1)^{-1}e^{2\sigma s}(1+s/a)^{2r}\), \(\sigma=1/(4a)\), the entire plane trace has norm at most \(P_r\), where \(P_r^2=4\pi[81\,9^{2r}+S_r]\) and \(S_r=\sum_{s\ge0}(2s+1)(1+s)^{2r}4^{-s}\). For \(s\le8a\), Parseval pays the trace. For \(s>8a\), \(|j_s(a)|\le a^s/s!\), \(s!\ge(s/e)^s\), and \(e^\sigma<4/3\) give \(e^{\sigma s}|j_s(a)|\le2^{-s}\). The sum defining \(S_r\) is exactly a finite differentiation of \(1/(1-z)\) at \(z=1/4\).
* Multiplication by \(P_j\) has weighted norm at most \(e^{\sigma j}(1+j/a)^r\): its positive Gaunt matrix is dominated entrywise by that multiple of its unweighted contraction matrix. Thus multiplication by \(f\) costs \(M_r Z\), \(M_r=3\,5^r\), on the stated old band.
* The exact radial recurrence gives \(|\partial_r^t h_s(r)|\le D_t(1+s/a)^t|h_s(r)|\), \(D_t=8^t t!\), for \(r\ge a/2\). Positivity of the squared-Hankel polynomial gives \(|h_s(r)/h_s(a)|\le\exp[\sigma_0(s+1)]\), \(\sigma_0=\log(a/(a-1/8))<\sigma\), for the entire bilateral collar. This proves that the independently constructed comparisons exist below and above the reference wall and on the actual exterior. It is not continuation of an unknown physical field through solid.
* The finite recursions are exactly \(B_{q,r}=2^{(r+1)q}P_r+D_qP_{r+q}\) and \(C_{m,r}=\sum_{q=1}^m(M_r^q/q!)[B_{q,r}\text{ if }q=m;\ D_qC_{m-q,r+q}\text{ otherwise}]\). They bound the full traces by \(C_{m,r}Z^m\). The needed indices have \(m+r\le7\); the radial formula is defined at all finite orders, including seven.
* Variable-radius evaluation is paid by radial integration over the fixed collar and Minkowski, including \(a^{-1}\nabla_Sf\,\partial_rW\), bounded by \(16Z\,\partial_rW\). A fixed-radius \(L^2\) estimate is not substituted for graph evaluation. \(E_t=8(D_t+D_{t+1}+D_{t+2})\), \(K_0=10\sqrt{4\pi}+E_5P_7\), \(K_m=E_{5-m}C_{m,7-m}\) for \(m\ge1\), and
  \(C_*=\sum_{m=0}^4[1+16(5-m)]K_m/(5-m)!\)
  are precisely the constants used in the freeze.

The exact integral Taylor defect is the sum of \(f^{5-m}\int_0^1(1-t)^{4-m}\partial_r^{5-m}W_m(a+tf)dt/(4-m)!\). It follows that the whole current-wall defect \(b_f\), including its surface derivative, satisfies

\[
\|b_f\|_{L^2(\Gamma_f)}+\|\nabla_{\Gamma_f}b_f\|_{L^2(\Gamma_f)}\le3aC_*Z^5.
\]

The graph has area at most \(16\pi a^2\), material-outward support function \(y\cdot\nu\ge a/4\), and \(|y|\le2a\). Applying P4's outgoing multiplier to the actual correction \(e\) on the current exterior gives \(\|\partial_\nu e\|_2\le72aC_*Z^5\). In particular the multiplier is applied to an outgoing correction, not to the incident plane or the total field. The identity is obtained from \(M e=y\cdot\nabla e+e-i|y|e\); its nonnegative bulk divergence and vanishing outgoing infinity flux give the stated boundary inequality with the correct inward exterior orientation. The full Green formula then gives the old all-angle \(600\pi a^2C_*Z^5\) bound and the old scaled low-output \(1000C_*a^3Z^5\) bound.

Thus \(U_0+W_1+\cdots+W_4+e\) has exactly the original plane, an outgoing scattered part, and zero trace on the actual whole graph. Full exterior uniqueness identifies it with the physical response. Neither an unretained mode nor a current normal derivative is omitted.

## 4. Old degree-one existence at this exact a

For \(G=(H_0,a(H_1+3H_0))\), with output norm \(|u|+|v|\) and real input \(\ell^1\), the exact signed columns are \(t_j\) and \(3a(t_j-t_1E_1t)\), \(t_j=1/\mathcal H_j\). The finite-product expansion in old P3 yields the limiting columns

\[
J_\infty^{(i)}=(e^{-i\lambda_i^*},3(2i+\lambda_i^*)e^{-i\lambda_i^*}).
\]

I checked the inverse by subtracting (6iu) from the second row. If \(w=v-6iu\), it gives \(z_2=-\operatorname{Re}w/(3\pi)\), \(z_0=\operatorname{Re}u+z_2\), \(z_1=\operatorname{Im}w/(3\pi)-(3/2)\operatorname{Im}u\), \(z_3=\operatorname{Im}w/(3\pi)-(1/2)\operatorname{Im}u\). Its norm is at most four in the stated norms.

The P3 bound is not an unspecified asymptotic: the product defect is bounded by a displayed polynomial in the summation index, uniformly even at small nonzero degrees. On ([0,6]), \(|A|\le9,|A'|\le5/2,|A''|=1/3\) for \(A(\lambda)=\lambda/2+i\lambda^2/6\). The signed neighbor moments give the \(13/a^2\) exponential error and \(109/a\) bound for the averaged correction. Multiplication by the exact \(t_1\) then yields the displayed \(L_6/a\) finite-column bound. Rounding costs \(56/\sqrt a\). The old-threshold definition ensures

\[
\|J_a-J_\infty\|\le L_6/a+56/\sqrt a<1/64,\quad \|J_a^{-1}\|<8.
\]

The actual forcing is \(G(0)=(0,3\pi a/[(a+i)(b+i)])\), with \(|aG(0)-(0,3\pi)|\le132/a\). Since \(J_\infty(1,0,1,0)=-(0,3\pi)\), \(z_N=-J_a^{-1}G(0)\) satisfies \(|az_N-(1,0,1,0)|<5/16\), hence \(|z_N|_1<3/a\).

The exact quadratic identity \(W_2(a)=if^2Q+fS_a(fQ)\), \(S_a=\mathcal H'/\mathcal H\), retains the outgoing imaginary term. Old P2's correlated \(H_1+3H_0\) cancellation, and the complete cubic/quartic/remainder costs just reconstructed, give

\[
|R_G(z)|\le C_2Z^2+7aR_3Z^3+7aR_4Z^4+1000C_*a^3Z^5\le M/a^2.
\]

For this fixed geometry list the actual map is continuous. Pulling the truncated whole exterior back by the printed radial cutoff diffeomorphism gives mass \(\det D\Psi\), exactly once, and stiffness \(\det D\Psi\,D\Psi^{-1}D\Psi^{-T}\). The outer load remains \((\partial_r-\Lambda_{\rm out})p\); the entire spherical outgoing DtN is used. Standard smooth connected exterior Dirichlet wellposedness, equivalently its Fredholm form plus outgoing Green uniqueness, yields the continuity. No estimate from this qualitative step is used as an uncomputed matching radius.

The continuous real map \(z\mapsto z_N-J_a^{-1}R_G(z)\) maps the closed radius-\(1/a\) ball about \(z_N\) into itself, because \(a>8M\). That ball lies in \(Z\le4/a\). Brouwer's theorem (a continuous self-map of a nonempty compact convex finite-dimensional ball has a fixed point) gives \(Z_1\ne\varnothing\). Moreover **every** actual \(Z_1\) point obeys \(J_az=-G(0)-R_G(z)\) and \(|z-z_N|_1\le8M/a^2\). No uniqueness or branch assertion is extracted from a value remainder.

## 5. New exact rational column and every-root linear separation

Write \(K=H_2+5H_1+10H_0\). This is A003's scalar \(L\), never an angular operator. The exact full-source derivative is

\[
DK[\epsilon_jP_j]=5t_j\left(t_2\frac{N}{D_2}-3t_1\frac{v}{D_1}+2\right),
\quad u=1/a,\ q=j(j+1),\ w=-i\mathcal H_j'/\mathcal H_j,\ v=1+w.
\]

Here \(D_1=v^2+ivu+qu^2\), and the packet's \(N,D_2\) follow by taking the actual \(j-2,j,j+2\) Gaunt weights and two exact neighboring Hankel recurrences. I independently cleared their denominators symbolically; both the denominator product and numerator identity agree. Zero negative-index weights handle \(j=0,1\); these endpoints do not require a fictitious physical negative mode.

Differentiating the actual coefficient defect with \(q\) held fixed, rather than differentiating an unspecified big-O, gives

\[
|w+\lambda u-(i\lambda-\lambda^2/2)u^2|\le1000C_{36}u^3,
\quad C_{36}=(157985/4)e^{36},\quad \lambda=q/(2a)\le36.
\]

The derivative-error bound is \(42C_{36}/a^3\); division is justified by \(|\mathcal H_j|\ge1\). Substituting \(w_0=-\lambda u+\eta u^2\) into the exact rational expression gives the coefficient \(-12+9i\lambda+3\lambda^2+3\eta\). With \(\eta=i\lambda-\lambda^2/2\), it becomes \(-12+12i\lambda+(3/2)\lambda^2\). My independent exact check verifies that the cleared numerator after subtracting this coefficient times \(u^2\) has no terms of orders zero, one, or two.

The Cauchy step has an actual pole-free disk: on \(|u|\le10^{-4}\) the displayed majorants give \(|D_1-1|<0.015, |D_2-1|<0.001, |N|<1.03\), and the low denominators are bounded away from zero. These three rational majorants were independently checked exactly. Cauchy's bound gives the quoted \(14\cdot10^{12}u^3\) tail. The segment from actual \(w\) to \(w_0\) lies in the stated denominator bounds; the rational derivative in \(w\) costs less than ten. Together these yield

\[
\left|DK[\epsilon_jP_j]-\Phi(\lambda)/a^2\right|\le R/a^3,
\quad \Phi(\lambda)=e^{-i\lambda}(-60+60i\lambda+\tfrac{15}{2}\lambda^2),
\quad R=110000C_{36}.
\]

The bound is uniform on the full band needed for quadratic heights, not just selected columns. New threshold conditions fit the unchanged radius: \(a>128\pi C_B>497664\pi e^{108}>10^{50}\), whereas \(R<10^{27}\). I checked the relevant integer comparisons without computing \(a\), \(n\), or a scattering solution.

At the **four target values**, the real \(\Phi\)-row is exactly \((-60,30\pi,60-15\pi^2/2,-90\pi)\). It equals \(\ell J_\infty\), where

\[
\ell(u,v)=60\operatorname{Re}u+15\pi\operatorname{Im}u+\tfrac{5\pi}{2}\operatorname{Re}v-20\operatorname{Im}v,
\quad \|\ell\|<77.
\]

This row identity is needed only at those four targets; it is not assumed for arbitrary \(\lambda\). Rounding and the old finite-matrix error give \(\|a^2\operatorname{Re}DK-\ell J_a\|\le(R+77L_6)/a+5992/\sqrt a<1\). Put that row error equal to \(E_a\). On every \(z\in Z_1\),

\[
a^3\operatorname{Re}[K(0)+DKz]
=a^3\operatorname{Re}K(0)-\ell(aG(0))-\ell(aR_G(z))+aE_az.
\]

The two last errors are less than four each, by \(a>8\pi M\) and \(Z\le4/a\). This step covers all components and boundary points of \(Z_1\); it does not pick the Brouwer point.

The exact source values are \(H_0(0)=0\), \(H_1(0)=3\pi/[(a+i)(b+i)]\), and \(H_2(0)=-15\pi(ab+3)/[(a^2+3ia-3)(b^2+3ib-3)]\). Direct subtraction gives A003's numerator \(2i(a+b)(ab-6)-3(a^2+b^2)-11ab+12\) for (K(0)); I independently checked this polynomial identity. The denominator modulus and the finite \(a\ge100000\) bounds give

\[
|a^3\operatorname{Re}K(0)-\ell(aG(0))+15\pi^2/2|<1.
\]

Consequently \(a^3\operatorname{Re}[K(0)+DKz]<-15\pi^2/2+9<-58\). The sign comes from real low-row elimination of the actual source, not from counting equations or assuming a generic phase.

## 6. Dangerous quadratic source term: both summands paid

For the bilinear pairing \(\langle u,v\rangle=\frac12\int_{-1}^1uv\), define the actual source functional

\[
\mathcal L_a(h)=ae^{-ia}\langle Q,h\rangle=\sum_s(-1)^st_sh_s,
\quad T=5[t_2P_2+3t_1P_1+2].
\]

Then the outgoing low transfer is \(K[v]=ae^{-ia}\langle v,T\rangle\), and \(DK[h]=-\mathcal L_a(hT)\). This verifies the normalization and every sign in B002. Diagonal transposition gives exactly \(K[fS_a(fQ)]=\mathcal L_a(fS_a(fT))\); no arbitrary boundary density replaces \(Q\).

The elementary finite-product defect and signed first two neighboring moments give \(|\mathcal L_a((1+\mu)h)|\le C_N\|h\|_{\rm coef}/a\), \(C_N=468e^{36}+38\), on the required reverse band. Also

\[
S_a=-iL_B/a^2+R_a,\quad L_B=-\Delta_{S^2}/2,
\quad |(R_a)_s|\le17532e^{36}/a^2.
\]

The latter bound follows by differentiating the finite polynomial and summing the coefficient defect; it retains, rather than discards, the imaginary outgoing part.

Crucially, \(T_0=(15/2)(1+\mu)^2\) and \(\|T-T_0\|_{\rm coef}\le45/a\). Product differentiation, with \(L_B=-[(1-\mu^2)\partial_\mu^2-2\mu\partial_\mu]/2\), gives

\[
fL_B(fT_0)=\tfrac{15}{2}\{(1+\mu)^2[fL_Bf-2(1-\mu)ff']+f^2(1+\mu)(3\mu-1)\}.
\]

Thus there is an actual factor \(1+\mu\) available to the complete source functional. The remaining coefficient norm is at most \(800aZ^2\), since \(c_J\le9a\) and the positive derivative expansion bounds both \(\|f'\|_{\rm coef}\) and \(\|L_Bf\|_{\rm coef}\). The \(T-T_0\) term costs \(450Z^2\) before division by \(a^2\); the \(R_a\) term costs \(30(17532e^{36})Z^2/a^2\). Both source factors and the noncommuting placement of \(S_a\) are preserved.

For the other quadratic term, \(K[if^2Q]=-iDK[f^2]\). B002's first-order reciprocal expansion together with the complete \(l=2\) signed moments cancels the two leading orders of this row. The moment values used are \(E\delta=3/a\), \(E\delta^2=6\lambda/a+9/a^2\), \(E\delta^3=48\lambda/a^2+27/a^3\), \(E\delta^4=48\lambda^2/a^2+246\lambda/a^3+81/a^4\), from the displayed exact three Gaunt weights. The bound is \(C_K\|f^2\|_{\rm coef}/a^2\), \(C_K=30(K_{36}+50000)\), where \(K_{36}=C_{36}+2(234+C_{36})^2\). Bounds for the smooth correction and exact \(t_1,t_2\) pay multiplication; no unknown smooth degree-index remainder is differentiated.

Adding the two complete quadratic summands gives

\[
|K[W_2]|\le C_Q Z^2/a^2,\quad
C_Q=4816210+\tfrac{2222279895}{2}e^{36}+\tfrac{374388903375}{4}e^{72}.
\]

My exact coefficient check agrees. Since \(C_Q<2\cdot10^{11}e^{72}\) and \(3888\,2^{36}>2\cdot10^{13}\), \(C_Q<C_B/100\). The **already fixed** \(a>128\pi C_B\) therefore gives \(a^3|K[W_2]|<1/(800\pi)\). This addresses the potentially dangerous \(fS_a(fQ)\) term, rather than paying only \(if^2Q\).

## 7. Complete cubic, quartic, and current-wall correction

Keep \(L_C=-\Delta_{S^2}=2L_B\). Substituting \(T_a=i-1/a+S_a\) into the exact recurrence with \(D_2=-2T_a/a-1+L_C/a^2\) gives

\[
W_3(a)=\tfrac23f^3Q-i[f^2S_a(fQ)+fS_a(f^2Q)]-fS_a(fS_a(fQ))
+\frac{f^2L_C(fQ)}{2a^2}-\frac{f^3L_CQ}{6a^2}.
\]

I independently expanded six times this identity as ordered words. The difference is exactly zero. The two single-\(S_a\) words do not commute, and the terminal \(L_CQ\) term remains. This separately verifies the factor-two conversion to B's angular notation. A's scalar \(L=K\) is unrelated to either operator.

For cubic reverse paths \(s\le2+3J\), \(\lambda_s<80\), \(|S_s|\le W/a\), \(W=80e^{80}\), and \(|(L_C)_s|\le160a\). Full source and transfer bounds cancel \(1/a\) against \(a\), with coefficient weight sum \(5+15+10=30\). The leading \(f^3Q\) term uses the source-specific first-order \(DK[f^3]\) gain, proved from finite-product and signed-neighbor estimates. The two single-\(S\) terms, double-\(S\) term, and both angular terms have costs \(60W/a\), \(30W^2/a^2\), and \(40\cdot80/a\), times \(Z^3\), respectively. Since the old threshold gives \(a>W\), these sum to

\[
|K[W_3]|\le40000e^{80}Z^3/a,\qquad a^3|K[W_3]|<10^{-8}.
\]

For the quartic field the largest reverse band is \(s\le2+4J\), on which \(1+s/a<6\). The all-order radial recurrence bounds each differentiated outgoing factor by \(48^q q!\); the exact source derivatives satisfy the same safe bounds. Transposing only the output functional gives \(R_m=\sum_{q=1}^m48^qR_{m-q}=2^{m-1}48^m\), hence \(a^3|K[W_4]|\le7680R_4/a<15/(28\pi)\), using the old \(M\ge1792R_4\). This is not a finite-mode forward approximation.

For the actual current-exterior correction, projecting the **full** Green formula before estimating gives

\[
A_l(e)=\pm\frac{(2l+1)(-i)^l}{4\pi}\int_{\Gamma_f}
[e\,\partial_\nu(j_l(r)P_l(\mu))-j_l(r)P_l(\mu)\partial_\nu e]\,dS.
\]

Both terms remain. On the true current wall, \(l\le2\) and \(r\in[a-1/8,a+1/8]\), the printed elementary \(j_l\) formulas give \(|j_l|,|j_l'|\le2/a\). The full ambient gradient, including its angular component, gives \(|\partial_\nu(j_lP_l)|\le3/a\) for the **actual** unit normal. The polynomial spherical derivatives are bounded at both poles. Using the actual surface area and normal-trace estimates gives

\[
|A_l(e)|\le(2l+1)\frac{153}{\sqrt\pi}aC_*Z^5
<100(2l+1)aC_*Z^5.
\]

Therefore \(a^3|K[e]|\le3072000C_*/a<3/(8\pi)\), from the old \(M\ge1024000C_*\). The extra factor \(1/a\) belongs to fixed-output Green kernels; it is not an improvement asserted for the entire farfield. The full high tail is paid through the actual correction.

The sum of cubic, quartic and correction bounds is \(10^{-8}+51/(56\pi)<1/3\). Every comparison uses the same already frozen \(a\); no threshold enlargement or physical \(a\to\infty\) endpoint is used.

## 8. Geometry, source domains, and conclusion

For \(Z\le4/a\), all radial functions are positive and smooth. The fixed-degree finite-dimensional closed coefficient ball is compact in every \(C^m\) seminorm and thus in the \(C^\infty\) topology. The cutoff radial map has \(1+\chi'f>1/2\), is identity near the origin and outside its collar, and is a smooth ambient diffeomorphism. The materials, complete walls, and their own exteriors are connected; each material is ball-like. The sphere has the same properties independently.

I also reconstructed the printed global normal-chord reach bound, rather than substituting a curvature-only claim. Put \(\rho=a+f\), \(\rho_-\ge a-Z\), \(\rho_+\le a+Z\), \(G_1=\|\nabla_Sf\|\), \(G_2=\|\nabla_S^2f\|\). For angular separation \(\theta\le\pi\), the material normal formula, the second-order geodesic remainder for \(\rho\), and \(\theta-\sin\theta\le\theta^2/2\) give

\[
|\nu_p\cdot(X_q-X_p)|\le \rho_+(1-\cos\theta)
+\tfrac12(G_1+G_2)\theta^2+G_1^2\theta^2/\rho_-.
\]

Also \(|X_q-X_p|^2\ge2\rho_-^2(1-\cos\theta)\) and \(\theta^2/[2(1-\cos\theta)]\le\pi^2/4\). The normal-chord/tangent-ball criterion therefore gives exactly

\[
\operatorname{reach}\ge\frac{(a-Z)^2}{(a+Z)+(\pi^2/4)(G_1+G_2)+(\pi^2/2)G_1^2/(a-Z)}>0.
\]

This is a reconstruction of the packet's stated bound, not a new repair assumption. Its \(G_1\le J(J+1)Z/2\) and \(G_2\le3J(J+1)Z/2\) follow from the exact Legendre ODE/Hessian formulas, including the pole limits. Physical lengths and reach divide by \(k\).

The gap is at least \((\pi-4/a)/k\ge\pi/(2k)\), support lies in \(B_{b/k}\), and the witness ball centered at \((a+\pi/2)d/k\) with radius \(\pi/(8k)\) has radial range \([(a+3\pi/8)/k,(a+5\pi/8)/k]\). Because \(4/a\le\pi/4\), it is strictly outside every closed inner material and strictly inside the outer one, with positive margins. This also certifies distinctness. No material merger, shared wall, hidden extension of a physical field, new mode, or free complex control appears.

Finally the **exact actual-field** decomposition gives

\[
K(z)=K(0)+DKz+K[W_2]+K[W_3]+K[W_4]+K[e].
\]

On every \(Z_1\), its linear/anchor real part is below \(-58/a^3\), and its full remaining magnitude is below \([1/(800\pi)+1/3]/a^3<1/a^3\). Hence \(\operatorname{Re}K(z)<-57/a^3\le-50/a^3\). Since \(K=H_2\) exactly on \(Z_1\), the declared uniform separation and \(Z_2=\varnothing\) follow.

## 9. Errors, scope qualifications, and actual increment

No carrying mathematical error or unsupported implication was found in this frozen packet. The old mass-coefficient sentence, if read as two determinants, would be wrong. The supplied clarification explicitly fixes it to one determinant, and the current assembly expressly incorporates that clarification. This is an already supplied wording correction whose formula I independently checked by change of variables; I did not silently repair the old bytes. The overloaded \(L\) notation is also resolved by the supplied dictionary and the explicit factor-two checks above.

No AUTHOR repair content was added to obtain this verdict. The report expands and independently checks the supplied derivations and their constants. The extra exact script is verification of finite algebra already in the packet, not a new existence or error-estimate lemma.

Compared with the included A008, the actual increment is a signed lower separation on **all** low-row roots at one explicitly instantiated finite family. A008 already supplied the degree-two anchor, an upper bound on \(H_2\), geometry corrections, and proposed the correlated combination. The proposal of \(K\), the old degree-one existence, and the whole-wall comparison are not new achievements of T038. The new carrying additions are the finite rational column bound and low-row elimination, the complete source-correlated quadratic payment, the noncommuting cubic gain, and the fixed-output current-wall estimate assembled at the same radius. No broader literature priority claim has been examined or established.

State increment supported by this review: the frozen family's \(Z_2\) is empty while \(Z_1\) remains nonempty. The family is not a reduction of all admissible CB or SC geometries. General CB/SC uniqueness, a counterexample, full farfield equality, a controlled near-root, and a percentage of progress toward either original problem are not established. Higher outputs remain part of the physics. This exclusion does not satisfy the user's **feasible** continuation gate; the stipulated strategic direction is SWITCH_TO_UNIQUENESS, separately from the theorem's correctness. I have not initiated another mathematical batch or changed canonical state.

The mathematical definition and inequalities using old thresholds are independently checked. The assertion that no other historical storage ever instantiated an earlier integer, and the exact order of external author dispatches, are operational provenance outside this isolated packet audit; I do not claim an independent archive/chronology certification. Nothing in the proof changes the fixed integer actually supplied for this review.

## 10. Reproduction and closure

Read the files and full ranges in READ_SCOPE.md under the exact hashes in INPUT_HASHES.json; apply only the explicitly included mass clarification and notation dictionary. The source identities, recursions, inequalities, and finite constants above reconstruct the carrying chain. Standard exterior Dirichlet uniqueness/Fredholm continuity and finite-dimensional Brouwer are used only with the exact hypotheses stated in sections 3–4; no external unexamined theorem, old verdict, numerical scattering result, or service assertion enters the argument.

For a narrow independent algebra replay, execute `independent_exact_checks.py` in this R2 directory using the user-specified existing Python executable. It uses only integer/Fraction arithmetic and sparse commutative/noncommutative polynomials. Seventeen exact checks returned true with exit code zero. The script, actual stdout, exit record, and execution command are retained. No numerical PDE, floating scan, optimization, continuation, or large enumeration was performed. Algebra checks support the displayed analytic reconstruction and do not replace it.

This initial report is frozen before any peer discussion; none has occurred. INITIAL_BINDING.json binds the report, exposure record, read scope, exact checks, and candidate hashes. All R2-owned tool calls have returned; owned descendants = 0; pending requests = 0. No process, Goal, or other role was closed or manipulated. Return normally to the caller.
