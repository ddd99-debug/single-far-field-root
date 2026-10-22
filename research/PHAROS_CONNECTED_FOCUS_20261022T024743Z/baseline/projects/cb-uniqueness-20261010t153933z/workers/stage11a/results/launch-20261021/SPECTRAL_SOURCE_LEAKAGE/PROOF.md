# Complete derivation and the unresolved estimate

AUTHOR_UNVERIFIED. This entire document belongs to the single candidate
in STATEMENT.md. The only accepted mathematical inputs used below are
facts 2abf707933a28273 and daf802c55518691c, at their stated complete-pair
scope. Internal steps below have not been promoted to facts or used as
independent verified results. The requested power estimate remains open.

## 1. Frequency dependence and compatibility

All spaces, walls, \(J\), \(P\), and \(W\) are fixed. The proof of fact
daf802c55518691c, §1, uses the combined-potential operator on each
complete wall, with fixed nonzero real coupling. On a sufficiently
small compact positive-frequency interval its inverse is uniformly
bounded. The kernel difference estimates displayed there are
\(O(|k-k_0|)\), not merely pointwise continuity estimates. The inverse
identity
\[
\mathcal A_k^{-1}-\mathcal A_{k_0}^{-1}
=-\mathcal A_k^{-1}(\mathcal A_k-\mathcal A_{k_0})
                         \mathcal A_{k_0}^{-1}
\]
therefore gives local Lipschitz dependence. The same separated-kernel
estimates give it for the trace operator \(\mathcal P_k\) and the
far-field map \(G_{+,k}\). The proof there also bounds local \(H^1\)
differences of the potentials and their weak conormals. Consequently
\[
\|T_k-T_{k_0}\|+\|B_{c,k}-B_{c,k_0}\|
                         +\|Q_k-Q_{k_0}\|\le Ct.               \tag{18}
\]
For fixed \(\alpha\), its Herglotz field and every fixed spatial
derivative vary by \(O(t)\) on bounded sets: differentiate the
exponential in its distributional pairing. The atomic terms and the
entire smooth density satisfy this estimate separately and hence
together. Apply the incoming-solution formula (5) of that fact,
the local combined-potential bounds, and the weak normal-trace bound.
This proves
\[
\|q_k-q_{k_0}\|_J\le Ct.                                       \tag{19}
\]
This use of frequency variation imposes no equal-data condition away
from \(k_0\).

Write \(q_0=q_{k_0}\). Compatibility gives \(C_{k_0}\alpha=0\).
The unitary identity
\((R^*-I)\alpha=-R^*(R-I)\alpha\) holds also on distributions,
because all nonidentity factors are smoothing. It gives
\(C_{k_0}^*\alpha=0\). The exact factorizations in (1), extended to
distributions, and the injectivity of \(T_{k_0}\) from
2abf707933a28273 give
\[
B_{c,k_0}q_0=B_{c,k_0}^*q_0=Q_{k_0}q_0=0.
\]
Equations (18)–(19) imply
\[
\|B_{c,k}q_k\|_J+\|r_k\|_J\le Ct.                              \tag{20}
\]
No stronger identification of \(\ker Q_{k_0}\) is used.

Also \(q_0\ne0\). Indeed, the complete incoming reproduction in
daf802c55518691c would otherwise give \(H_{k_0}\alpha=0\) on
\(D_+\). Its entire Helmholtz continuation is zero. The full
spherical-harmonic expansion in that fact then gives all angular
coefficients of \(\alpha\) zero, contrary to (3). Since \(q_0\) lies
in the zero eigenspace retained by \(P\),
\[
Wq_0=\eta q_0,\qquad b_0=\sqrt\eta\,q_0\ne0.                    \tag{21}
\]

## 2. Actual spectral selection and all finite matrices

The unitary operator \(R_k\) and the self-adjoint operator \(A_k\)
have the same spectral resolution, with the latter obtained by the
real-valued function
\[
e^{i\theta}\longmapsto \frac{\sin\theta}{c_k}.
\]
In particular, \(\Pi_k\) commutes with \(A_k\). On its range
\(A_k\) is strictly negative. For any finite-dimensional negative
subspace \(V\) of \(A_k=M_k-Z_kZ_k^*\), the map \(Z_k^*|_V\) is
injective. If a nonzero \(v\in V\) had \(Z_k^*v=0\), then
\((A_kv,v)=(M_kv,v)\ge0\), contradicting negativity. Hence
\[
\dim V\le\dim\mathcal B,\qquad
\operatorname{rank}\Pi_k\le\dim\mathcal B.                      \tag{22}
\]
This also establishes finiteness of the old strictly negative spectrum.
Choosing a lower arc without that finite old spectrum at \(k_0\)
is legitimate. Norm continuity and the gap at \(e^{-i\delta}\)
imply that any spectral values in this arc as \(k\to k_0\) tend
to \(1\). They are not allowed to enter through the other endpoint.

If \(v\) is in the actual arc and \(A v=-\varepsilon v\), then
\[
(M+\varepsilon I)v=ZZ^*v,\qquad
v=\mathscr R_\varepsilon Z(Z^*v).
\]
Putting \(b_v=Z^*v\) gives \(K(\varepsilon)b_v=0\). Conversely,
the finite-rank equation recovers a negative \(A\)-eigenvector
from a nonzero vector of \(\ker K(\varepsilon)\), but it does
not by itself select the correct \(R\) arc. For this reason
the columns in (11) are chosen from the actual arc first.
An \(A\)-eigenspace can contain both near-\(1\) and near-\(-1\)
\(R\)-eigenspaces with the same sine. It is not legitimate to
insert the entire \(\ker K(\varepsilon)\) into our \(Y_i\).

Since \(K'(x)=Z^*\mathscr R_x^2Z\), the within-block Gram is
\(Y_i^*Y_i=\mathbf B_i^*K'(\varepsilon_i)\mathbf B_i\).
For different \(\varepsilon_i\), self-adjoint orthogonality of
\(A\) gives \(Y_i^*Y_j=0\). Thus \(G\) is exactly (11) and
is positive definite. The columns of \(Y\) span the full arc,
and
\[
\Pi=YG^{-1}Y^*,\qquad Z^*Y_i
  =(I-K(\varepsilon_i))\mathbf B_i=\mathbf B_i.                 \tag{23}
\]
These prove (13).

The concatenated \(\mathbf B\) is also injective. If
\(\mathbf B u=0\) for a nonzero coefficient vector \(u\), then
\(v=Yu\ne0\), \(Z^*v=0\), and
\[
(Av,v)=-\sum_i\varepsilon_i u_i^*G_i u_i<0,
\]
contradicting the first argument of this section. This proves that
\(\mathbf B^*\mathbf B\) is invertible at each fixed \(k\).
It does not prove a uniform bound for that inverse as \(k\to k_0\).

There is only one block diagonalization justified above, namely \(G\).
For example, with \(J_s=(I-\Delta_{\mathbb S^2})^{-s}\),
\[
\|g\|_{H^{-s}}^2
=\ell^*G^{-1}(Y^*J_sY)G^{-1}\ell,                              \tag{24}
\]
and \(Y^*J_sY\) need not be block diagonal. With
\(\Psi=T^*Y\), the complete source error is
\[
T^*f-\Psi G^{-1}\ell,
\]
whose squared norm includes every block of \(\Psi^*\Psi\).
In the finite badspace the corresponding exact square is
\[
\|d_{\tau,k}\|_J^2
=\|b_k\|_J^2-2\operatorname{Re}(b_k,\mathbf BG^{-1}\ell)_J
 +\ell^*G^{-1}\mathbf B^*\mathbf BG^{-1}\ell.                  \tag{25}
\]
The off-diagonal blocks of \(\mathbf B^*\mathbf B\) remain.
Formula (25) is not replaced by a sum of channelwise errors.

## 3. The angular consumer, with the actual center phase

Fact daf802c55518691c supplies, uniformly in \(k\),
\[
\|f\|_2\le CL_\tau,\qquad
\|T_k^*(f-\alpha)\|_J\le C\sqrt\tau L_\tau,\qquad
\|f-\alpha\|_{H^{-s}}\le C_sL_\tau^{1-s}.                       \tag{26}
\]
Orthogonality in \(L^2\) gives \(\|g\|_2,\|z\|_2\le CL_\tau\).
It gives no \(H^{-s}\) contraction assertion.

Use the two actual balls \(B_r(x_*)\Subset D_+\Subset B_R(x_*)\)
from that fact. Set \(m_k(\omega)=e^{ik\omega\cdot x_*}\).
For an angular distribution \(\beta\),
\[
H_k\beta(x_*+x)=H_k(m_k\beta)(x).
\]
Multiplication by \(m_k\) is unitary on \(L^2\) and bounded,
with bounded inverse, on every fixed \(H^{-s}\), uniformly in \(k\);
these multiplier bounds were proved in §4 of the accepted fact.
For \(z\), the lower-ball estimate gives
\[
\sum_{\ell,m}\lambda_\ell(r,k)|(m_kz)_{\ell m}|^2\le C\rho^2,
\]
where
\[
\lambda_\ell(r,k)=16\pi^2\int_0^r j_\ell(kv)^2v^2\,dv
 \ge e^{-2\ell\log(\ell+1)-C_r(\ell+1)}.                       \tag{27}
\]
This is the accepted integrated radial bound, including the low
degrees and their possible pointwise Bessel zeros.

Let \(P_N^{\rm sph}\) be projection onto degrees \(0,\ldots,N\).
Equations (27) and the \(L^2\) bound give
\[
\|P_N^{\rm sph}(m_kz)\|_{H^{-s}}
 \le C e^{N\log(N+1)+C(N+1)}\rho,\qquad
\|(I-P_N^{\rm sph})(m_kz)\|_{H^{-s}}\le C_sN^{-s}L_\tau.
\]
Apply the inverse multiplier and use \(g-\alpha=f-\alpha-z\).
This proves (6), with all center phases retained.

For \(\tau_n=t_n^\beta\), put \(v_n=\log(1/t_n)\).
Then \(L_{\tau_n}=\beta v_n/\log(\beta v_n)\). If
\(N_n=\lfloor\xi L_{\tau_n}\rfloor\), then
\[
\frac{N_n\log(N_n+1)+C(N_n+1)}{v_n}\longrightarrow\xi\beta.
\]
Choose \(0<\xi<\gamma/\beta\). The middle term of (6) tends to
zero exponentially in \(v_n\), and the other terms are
\(O(L_{\tau_n}^{1-s})\). This proves the stated consumer.

For (7), choose \(N_n=\lfloor u_n/(2\log u_n)\rfloor\).
For large \(n\), its exponential term in (6) is bounded by
\(C_s e^{-u_n/3}\); its tail is bounded by
\(C_s L_{\tau_n}(\log u_n/u_n)^s\). This proves the more general
sufficient condition. Exact zero leakages can be treated separately:
the low-degree bound then vanishes, and \(N\) can tend to infinity.
For example, a rate
\(\rho_n\le \exp[-cL_{\tau_n}^{a}\log L_{\tau_n}]\), with fixed
\(a>1/s\), suffices for this one \(s\). A statement only that
\(\rho_n\to0\) does not provide the simultaneous bounds in (7).

## 4. Separation of the actual old spectrum and \(R=-1\)

The factorization for the whole unitary operator, not just its real
part, gives
\[
(R_k-I)f=i c_kT_kB_{c,k}(q_k+e).
\]
By (20), (26), and uniform boundedness of the operators,
\[
\|(R_k-I)f\|_2\le C(t+\sqrt\tau L_\tau).                        \tag{28}
\]
On \(|\arg\lambda|\ge\delta\),
\(|\lambda-1|\ge2\sin(\delta/2)>0\). The spectral norm identity
therefore proves
\[
\|E_{\mathrm{far},k}f\|_2
\le[2\sin(\delta/2)]^{-1}\|(R_k-I)f\|_2.
\]
Apply the uniform bound for \(T_k^*\) to obtain (8).
The exact split of the complement of the lower arc is the upper
near-one part, including \(R=1\), plus this far part. Its far
contribution is estimated in full; it is not erased.
An \(A\)-only spectral cutoff would not justify (28) for channels
near \(R=-1\), since their real-part eigenvalues can be zero or
small. This is why the actual \(R\) selection is essential.

## 5. A coercive identity for the entire source leakage

Set \(q_g=T_k^*g\), \(q_z=T_k^*z\), so \(q_g+q_z=q_k+e\).
Because \(A_k\) commutes with the orthogonal projection \(\Pi_k\),
\[
(Q_kq_g,q_z)_J=(A_kg,z)_{L^2}=0.                              \tag{29}
\]
This is \(Q_k\)-orthogonality of the sources, not ordinary
orthogonality in \(X\). It implies the exact identity
\[
\begin{split}
(D_kq_z,q_z)_J
 &=\operatorname{Re}(Q_k(q_k+e),q_z)_J
                       +\|W^{1/2}q_z\|_J^2\\
 &=\operatorname{Re}(r_k+Q_ke,q_z)_J
                       +\|d_{\tau,k}+W^{1/2}e\|_J^2 .
\end{split}                                                    \tag{30}
\]
The second equality uses
\(W^{1/2}q_z=b_k+W^{1/2}e-Z_k^*\Pi_kf\).
All contributions of \(W\), including old negative, zero and
small positive modes of \(Q_{k_0}\), occur in (30).

Write \(h_\tau=\sqrt\tau L_\tau\). The lower bound for \(D_k\),
(20), and (26) give
\[
\frac\eta2\rho^2
\le C(t+h_\tau)\rho+(\|d_{\tau,k}\|_J+Ch_\tau)^2.
\]
For nonnegative numbers satisfying \(c x^2\le a x+b^2\),
one has \(x\le a/c+b/\sqrt c\), by the positive quadratic
root formula. This gives the second inequality of (10).
The first follows directly from
\[
d_{\tau,k}=W^{1/2}q_z-W^{1/2}e.
\]
This proves (10) with constants independent of the channel Gram.
In particular the proof does not assert a uniform inverse for a
moving \(Q_k\)-positive complement; the finite coefficient defect
is exactly what remains when the fixed positive completion is used.

## 6. The compatibility remainder can be paid for in a stated regime

The complete right side in the regularization is
\[
T_kD_kq_k=Z_kb_k+T_kr_k.
\]
This proves the exact decomposition in (14).
Let \(\mathcal L_k=T_kD_k^{1/2}\), so
\(M_k=\mathcal L_k\mathcal L_k^*\) and
\(T_k=\mathcal L_kD_k^{-1/2}\). The operator norm identity
\[
\|\mathscr R_{\tau,k}\mathcal L_k\|^2
 =\|\mathscr R_{\tau,k}M_k\mathscr R_{\tau,k}\|
 \le\sup_{\lambda\ge0}\frac{\lambda}{(\lambda+\tau)^2}
 =\frac1{4\tau}
\]
and (20) give
\[
\|\mathscr R_{\tau,k}T_kr_k\|_2\le Ct/\sqrt\tau.                \tag{31}
\]
In particular no per-channel \(\varepsilon_i^{-1/2}\) is incurred.

Write \(\zeta=Y^*\mathscr R_\tau Tr_k\). Then
\[
\ell=\mathscr L_\tau b_k+\zeta,\qquad
d_{\tau,k}-\widehat d_{\tau,k}=-\mathbf BG^{-1}\zeta.
\]
By (23), the last vector is exactly
\(-Z^*\Pi\mathscr R_\tau Tr_k\). Boundedness of \(Z^*\), the
\(L^2\) norm one of \(\Pi\), and (31) prove the first estimate
in (15). Combining with (10) proves its second estimate.
This argument preserves all cross-channel cancellations before
taking a whole-vector norm.

If \(\tau=t^\beta\), \(0<\beta<2\), the explicit errors are
\[
t,\quad t^{\beta/2}L_{t^\beta},\quad t^{1-\beta/2}.
\]
For any \(\epsilon>0\), \(t^\epsilon L_{t^\beta}\to0\);
hence all three have some positive power bound.
The reverse estimate is
\[
\|\widehat d_{\tau,k}\|_J
\le C\rho+C\sqrt\tau L_\tau+Ct/\sqrt\tau.
\]
This proves the power-rate equivalence in this regime.
For general \(\beta>0\), use the exact \(d_{\tau,k}\) in (10)
instead; the exact power-rate equivalence still holds.
Nothing here excludes a potential proof with \(\beta\ge2\);
it only states the range where (31) pays for the remainder
without further structure.

## 7. Full divided differences and the unresolved normalization term

The resolvent identity, with its order kept, gives
\[
\mathscr R_{\varepsilon_i}\mathscr R_\tau
 =\frac{\mathscr R_{\varepsilon_i}-\mathscr R_\tau}
              {\tau-\varepsilon_i}.
\]
Since \(\mathbf B_i^*K(\varepsilon_i)=0\), the \(i\)-th row block
of \(\mathscr L_\tau\) is
\[
(\mathscr L_\tau)_i
 =\frac{\mathbf B_i^*K(\tau)}{\tau-\varepsilon_i}.              \tag{32}
\]
At \(\tau=\varepsilon_i\) the numerator vanishes as an operator
row, and the value is \(\mathbf B_i^*K'(\varepsilon_i)\).
The exact coefficient is therefore
\[
\ell_i=\frac{\mathbf B_i^*K(\tau)b_k}{\tau-\varepsilon_i}
       +\mathbf B_i^*Z^*\mathscr R_{\varepsilon_i}
                          \mathscr R_\tau Tr_k.               \tag{33}
\]
There is no true pole in (32) or (33).

For each column block \(j\),
\[
\mathscr R_\tau Z\mathbf B_j
 =Y_j+(\varepsilon_j-\tau)\mathscr R_\tau Y_j.
\]
Multiply by \(Y_i^*\), retain every row and column, and concatenate.
This gives (16). The matrix \(\mathscr S_\tau=Y^*\mathscr R_\tau Y\)
is positive definite, but its off-diagonal blocks are generally
present: \(M\), and hence \(\mathscr R_\tau\), need not preserve
the \(A\)-eigenspaces.

Using \(b_k=\mathbf B a_B+b_\perp\) and (16) now gives (17)
without approximation. Projection onto
\((\operatorname{ran}\mathbf B)^\perp\) annihilates every term
with a leading \(\mathbf B\) and leaves \(b_\perp\). This proves
the lower bound following (17).

This identity is the concrete limit of the second direct attempt.
Even if a full source-frame theorem eventually supplies exact
spanning, the entire remaining term is
\[
-\mathbf BG^{-1}\mathscr S_\tau(\mathsf E-\tau I)a_B.           \tag{34}
\]
It is a normalization and scale term of the orthogonal projection,
not a missing source-frame column. If
\((\mathsf E-\tau I)a_B=0\) and \(b_\perp=0\), then it is
exactly zero. This is a check on the formula for the actual
operator, not an assertion that the required common scale
occurs. With several different \(\varepsilon_i\), a single
\(\tau\) is not known to have this property. No equality or
uniform comparison of the different eigenvalue scales has
been proved.

For clarity, filtering before projection and filtering after
projection are different. For the bounded \(L^2\) filter
\(F_\tau=\mathscr R_\tau M=I-\tau\mathscr R_\tau\),
\[
[\Pi,F_\tau]
=\tau\mathscr R_\tau[\Pi,M]\mathscr R_\tau
=\tau\mathscr R_\tau[\Pi,ZZ^*]\mathscr R_\tau.                  \tag{35}
\]
This follows by multiplying out the inverse commutator; it
does not assume that \(\Pi\alpha\) is an \(L^2\) input to a
commuting filter. The exact regularization used here always
has the distributional right side in (4).

## 8. Audit of the zero-parameter Birman–Schwinger matrix

The injectivity and dense range of \(T_k\) follow from
2abf707933a28273 (equivalently, the injectivity of \(T_k^*\)
also follows from the full incoming reproduction). Thus
\(\mathcal L_k=T_kD_k^{1/2}\) is injective with dense range.
Its polar decomposition can be written
\(\mathcal L_k=M_k^{1/2}V_k\), where \(V_k:X\to L^2\) is unitary.
Define the bounded finite-column operator
\[
\mathcal U_k=V_kD_k^{-1/2}W^{1/2}|_{\mathcal B}.
\]
Then \(Z_k=M_k^{1/2}\mathcal U_k\). It follows directly that
\[
\begin{split}
K_k(0)&=I_{\mathcal B}-W^{1/2}D_k^{-1}W^{1/2}|_{\mathcal B},\\
K_k(x)&=K_k(0)+\mathcal H_k(x),\\
\mathcal H_k(x)&=\mathcal U_k^*x(M_k+xI)^{-1}\mathcal U_k
                         \ \downarrow0\quad(x\downarrow0).
\end{split}                                                    \tag{36}
\]
The last convergence is in finite-matrix norm: the middle
operator tends strongly to zero, since \(M_k\) is injective,
and there are finitely many columns. It supplies no power rate.

There is an exact bijection, used only as a matrix identity,
\[
b\in\ker K_k(0)
\quad\longleftrightarrow\quad
q=D_k^{-1}W^{1/2}b\in\ker Q_k,\qquad b=W^{1/2}q.              \tag{37}
\]
The proof is substitution in (36). It does not identify this
kernel with a shell eigenspace. In particular if \(R_kv=-v\),
then \(A_kv=0\), so injectivity of \(T_k\) gives
\(Q_kT_k^*v=0\). Such channels are not automatically absent
from (37).

Let \(P_0\) be the orthogonal projection in \(\mathcal B\) onto
\(\ker K_{k_0}(0)\), and \(P_1=I-P_0\). The complementary
block \(P_1K_{k_0}(0)P_1\) has a nonzero finite spectral gap
and is invertible on \(P_1\mathcal B\). This remains true for
small \(t,x\). To justify the latter joint continuity, for
each fixed \(x>0\) the matrices in (36) are continuous in
\(k\), and \(K_k(0)\) is continuous by its displayed formula.
The nonnegative continuous scalar functions
\(\operatorname{tr}\mathcal H_k(x)\) decrease to zero for
each \(k\) in a compact interval. Given a positive tolerance,
choose one \(x\) and one neighborhood at each \(k\) where
the trace is below the tolerance; a finite subcover and
monotonicity give a common sufficiently small \(x\).
Thus the convergence is uniform. This proves the required
joint matrix continuity.

The exact kernel equation reduces to
\[
P_0K_k(x)P_0
-P_0K_k(x)P_1
   (P_1K_k(x)P_1)^{-1}
   P_1K_k(x)P_0.                                              \tag{38}
\]
Both cross blocks occur. Invertibility of the complementary
block follows from the fixed gap just proved; it supplies no
uniform inverse for the small matrix (38). Selecting the
actual near-one \(R\) channels is still an additional step.

At \(k_0\), \(M_{k_0}\alpha=Z_{k_0}b_0\). Differentiating
\(K(x)\) for \(x>0\) and integrating its quadratic form gives
\[
b_0^*\mathcal H_{k_0}(\tau)b_0
 =\int_0^\tau\|\mathscr R_{x,k_0}Z_{k_0}b_0\|_2^2\,dx
 =\int_0^\tau\|f_{x,k_0}\|_2^2\,dx
 \le C\tau L_\tau^2.                                         \tag{39}
\]
For the last estimate use (26). Explicitly, with
\(v=\log(1/\tau)\), substitute \(x=\tau e^{-u}\); the integral
is bounded by
\[
\frac{C\tau}{(\log v)^2}\int_0^\infty e^{-u}(v+u)^2\,du
\le C'\tau \frac{v^2}{(\log v)^2}.
\]
This proves the exact assertion about the represented vector
\(b_0\), not a matrix estimate on the entire kernel.

If one differentiates \(K_k(0)\) in frequency, its exact form
on kernel vectors is
\[
(\dot K_{k_0}(0)b,b')_J
   =(\dot Q_{k_0}q,q')_J,\qquad
q=D_{k_0}^{-1}W^{1/2}b,\quad
q'=D_{k_0}^{-1}W^{1/2}b'.                                    \tag{40}
\]
This follows from differentiating the inverse in (36).
It does not evaluate the right side as a shell \(L^2\) form.
The proposed shell Green identity in sub59(8) still requires
the complete physical source correspondence, its incoming/
outgoing and \(S_+^*\) correction, and exclusion or separation
of the \(R=-1\) kernel. None of those is silently supplied by
(37). Even a positive crossing form would leave (34) to estimate.

## 9. Direct attempts and the exact remaining gap

The first direct attempt sought a positive source-complement
bound from angular nonnegativity. The available assertion is
only nonnegativity of the \(A\) form on its full negative
orthogonal complement; this supplies no fixed positive
\(Q\)-coercivity constant in the source norm. The completed
replacement is the exact identity (30), which leaves
\(d_{\tau,k}\) rather than hiding the loss in an unspecified
inverse.

The second direct attempt inserts a hypothetical successful
source spanning statement into the exact projection formula.
Equation (17) shows precisely why spanning does not complete
this attempt: the amplified \(b_\perp\) term and (34) remain.
The estimate (39) on one compatible vector does not bound the
whole derivative Gram, its inverse, or these cross blocks.
For the task's allowed atomic and smooth sources there is no
proved estimate of them at the rates required by (6)–(7).

The narrow logical stress test keeps the same actual operators:
even the formal specialization \(b_\perp=0\) leaves (34).
This identifies an unpaid implication, not a counterexample
to the target. The specialization
\((\mathsf E-\tau I)a_B=0\) also shows why one cannot declare
the term always nonzero. No abstract counterexample sequence,
alternative geometry, new mode, radius, donor or physical
counterpair is constructed. The allowed target is not refuted.

The minimal next estimate, in the convenient regime
\(0<\beta<2\), is therefore
\[
\left\|
(I-\mathbf BG^{-1}\mathscr L_{t^\beta})(I-P_{\mathbf B})b_k
-\mathbf BG^{-1}\mathscr S_{t^\beta}
       (\mathsf E-t^\beta I)
       (\mathbf B^*\mathbf B)^{-1}\mathbf B^*b_k
\right\|_J
\le Ct^\kappa,                                                \tag{41}
\]
along some one-sided sequence, for fixed \(\kappa>0\), where
\(P_{\mathbf B}=\mathbf B(\mathbf B^*\mathbf B)^{-1}\mathbf B^*\).
Alternatively it is enough to prove a rate for the exact
\(d_{\tau,k}\) in (13) satisfying (7), with the baseline errors
also included. Equation (41) is a named unproved arrow, not
a new verified lemma or a conclusion of finite dimensionality.
If the arc is empty, (21) and (26) give
\(\rho\to\|q_0\|_J>0\); existence of the needed side therefore
also cannot be omitted.

## 10. Item-by-item status of the sub59 interface

* (2): derived algebra within this candidate, with bases selected
  by the actual \(R\) arc before forming the Gram. All other
  Sobolev and source Gram cross blocks are retained in (24)–(25).
* (3): the commutator is exactly (35), with the displayed order.
* (4): the divided difference and residual are exactly (33).
  The residual is paid for by (31) when \(0<\beta<2\).
* (5): the zero-parameter formula and finite-column limit are
  (36); no quantitative rate is supplied on the full badspace.
* (6): the actual Schur complement is (38), with both cross
  factors and its complementary gap justified.
* (7): the represented-vector integral identity and its bound
  are (39), using the now accepted daf802 fact.
* (8): remains a proposed physical crossing identity. Formula
  (40) alone does not establish it or identify the full kernel.
* (9): remains unproved and unrefuted. Equations (10), (15),
  and (17) isolate its exact finite coefficient obligation.
* (10): the two-ball angular consumer is derived in §3,
  with the center phase and full \(L^2\) tail.

All new mathematical statements in this document remain author
derivations until any later native gate explicitly selected by main.
No individual matrix identity is being offered as a stand-alone fact.
