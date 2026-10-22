# First-probe result

Execution backend: PHAROS. Worker: stage11a. 2026-10-21.
Status: AUTHOR_UNVERIFIED / PRECISE_REMAINING_TERM.

**The requested estimate is unproved and unrefuted.** No one-sided
sequence or fixed positive \(\beta,\gamma\) with the requested leakage
bound has been established. No native gate was called.

The useful output is an integrated reduction with an explicit remaining
term, not a claim that finite dimensionality resolves the problem.
STATEMENT.md and PROOF.md contain every definition and completed
derivation. They preserve the same fixed 3D CB pair, complete original
walls, \(k_0,d\), coefficient-one original plane, FF4, all resonances,
and the entire compatible source
\(\alpha=a\delta_d+b\delta_{-d}+h\).

## What the derivation advances

1. The angular consumer is valid with the actual center phase. A power
   leakage bound would imply convergence of \(\Pi_k f_{\tau,k}\) to
   \(\alpha\) in every fixed \(H^{-s}\), \(s>1\). More generally, if
   \(u=\log(1/\rho)\), the explicit sufficient condition for a fixed
   \(s>1\) is
   \(L_\tau(\log u/u)^s\to0\), with \(u\to\infty\).
   This states the rate needed to pay both the harmonic inverse and
   the \(L^2\) tail; it does not replace that rate by \(\rho\to0\).
2. The part of \(f_{\tau,k}\) on any fixed spectral region of the actual
   \(R_k\) away from \(1\) is \(O(t+\sqrt\tau L_\tau)\) in both angular
   \(L^2\) and source norm. This includes \(R=-1\), without confusing it
   with the small negative spectrum of \(A_k=\operatorname{Re}C_k\).
3. Write \(q_z=T_k^*(I-\Pi_k)f_{\tau,k}\),
   \(e=T_k^*f_{\tau,k}-q_k\), and
   \(d_{\tau,k}=b_k-Z_k^*\Pi_k f_{\tau,k}\). The exact identity is
   \[
   (D_kq_z,q_z)_J
   =\operatorname{Re}(r_k+Q_ke,q_z)_J
       +\|d_{\tau,k}+W^{1/2}e\|_J^2.
   \]
   It yields
   \[
   \rho\le C(\|d_{\tau,k}\|_J+t+\sqrt\tau L_\tau),\qquad
   \|d_{\tau,k}\|_J\le C\rho+C\sqrt\tau L_\tau.
   \]
   Thus the full source question reduces to a finite coefficient
   discrepancy using the already uniform positive completion \(D_k\).
   No uniform \(Q_k\)-coercivity of a moving complement is presumed.
4. The whole projected effect of the compatibility remainder
   \(\mathscr R_\tau T_kr_k\) is bounded by \(Ct/\sqrt\tau\).
   It is therefore paid for if \(0<\beta<2\) and \(\tau=t^\beta\).
   This does not control it for arbitrary \(\beta\ge2\), and does not
   assert that a successful proof must use \(\beta<2\).

## The exact term still requiring a physical estimate

Use the actual arc-selected finite matrices from STATEMENT.md:
\[
\mathbf B=Z^*Y,\quad G=Y^*Y,\quad
\mathscr L_\tau=Y^*\mathscr R_\tau Z,\quad
\mathscr S_\tau=Y^*\mathscr R_\tau Y,\quad
\mathsf E=\bigoplus_i\varepsilon_i I.
\]
All \(G^{-1}\), all different \(\varepsilon_i\), and all cross blocks
are retained. With
\[
a_B=(\mathbf B^*\mathbf B)^{-1}\mathbf B^*b_k,\qquad
b_\perp=b_k-\mathbf B a_B,
\]
the exact leading finite defect is
\[
\widehat d_{\tau,k}
=(I-\mathbf BG^{-1}\mathscr L_\tau)b_\perp
-\mathbf BG^{-1}\mathscr S_\tau(\mathsf E-\tau I)a_B.             \tag{R}
\]
Its difference from the exact \(d_{\tau,k}\) is \(O(t/\sqrt\tau)\).
The identity behind (R) is
\(\mathscr L_\tau\mathbf B=G+\mathscr S_\tau(\mathsf E-\tau I)\).

Even if a later P theorem supplies exact spanning \(b_\perp=0\), the
second term in (R) remains. If spanning is only approximate, the
first term also contains the actual amplification of its error.
The scalar represented-vector estimate
\[
b_0^*\mathcal H_{k_0}(\tau)b_0=O(\tau L_\tau^2)
\]
does not bound these entire matrices or their products.
No abstract operator sequence was constructed to assert failure of
the target; the same-operator formula shows the implication still
needing proof.

The exact \(d_{\tau,k}\) has a power rate if and only if \(\rho\) has
some power rate, for each fixed \(\tau=t^\beta\), \(\beta>0\).
For \(0<\beta<2\), the same is true of \(\widehat d_{\tau,k}\).
This is an equivalence of missing quantitative obligations, not a
solution of them.

## Scope and recommendation

**Worth continuing: yes**, as a focused source-specific estimate on
the actual matrix product (R). The minimum next arrow is a sufficient
rate for that entire product along one side with \(0<\beta<2\), or
for the exact \(d_{\tau,k}\) at another regularization rate. It must
control the scale term as well as the source span. Repeating a
source-frame or fixed-cutoff convergence assertion alone would not
address the remaining term.

The whole physical crossing form and an identification/count of all
near-one channels remain separate questions if invoked. Only
\(\operatorname{rank}\Pi_k\le\operatorname{rank}W\) is derived here.
The pending source-frame P statement is not used. In particular
there is no assertion that the full arc has exactly the shell
multiplicity \(m\).

The candidate does not impose a universal atomic rank bound or discard
the same-pair \(t\delta_d+h\) and time-reversed source mechanisms of
fact 80586ba8c9e84cbe. Its smooth correction is retained in \(q_k,b_k\)
and every displayed projection coefficient. No pure-plane exclusion
or new use of CB connectivity beyond the accepted complete-pair
framework is claimed. N, X, CB, SC, and the independent original-\(p\)
source-budget question remain open.

The assigned bounded probe ends after publication/readback and the
timestamped worker report. It does not automatically start another
topic or request an intermediate matrix-identity gate.
