# Result of the assigned P probe

Execution backend: PHAROS. Author: stage11n. 2026-10-21.
Status: AUTHOR_UNVERIFIED. Complete candidate proof of P.
READY_FOR_GATE: yes, for this single whole proposition, subject to main's
decision. Native fact submissions in this round: zero.

The candidate answers P affirmatively. It gives a little more than the
requested sequence: for every sufficiently close \(\kappa<k_0\), exactly
\(m\) selected actual \(L^2\)-orthonormal relative eigenchannels admit an
invertible coefficient matrix whose actual full shell fields converge
to any preassigned basis of the entire \(E\). The source-space error is
\(O(\sqrt{k_0-\kappa})\), the resulting \(H^1(\Omega)\) field error has
the same bound, and the selected relative eigenvalues obey
\(|\lambda-1|=O(k_0-\kappa)\).

The new mechanism is a complete physical layer, followed by a
finite-kernel argument that controls the entire source span:

1. On the outer wall use the actual inner-background potential
   \(\mathcal L_\kappa a=\mathcal S_{+,\kappa}a-
     w^-_\kappa((\mathcal S_{+,\kappa}a)|_{\Gamma_-})\).
   Its boundary operator \(V_\kappa\) is identity plus compact in the
   imaginary-layer Hilbert norm. Its radiation form is
   \(W_\kappa=\operatorname{Im}V_\kappa
     =(c_\kappa/2)\mathscr H_\kappa\mathscr H_\kappa^*\).
   Its full kernel at \(k_0\) is precisely
   \(N=\{\partial_{\nu_+}e:e\in E\}\), with \(\dim N=m\).

2. A fixed finite \(t>0\) makes
   \(K_0=\operatorname{Re}V_{k_0}+tW_{k_0}\) coercive on \(N^\perp\)
   and zero on \(N\). This follows from identity-plus-compact structure
   and \(\ker W_{k_0}=N\); every negative or zero complement direction
   is accounted for. The crossing form on \(N\) is the positive form
   \(2k_0(e_a,e_b)_{L^2(\Omega)}\). The full off-diagonal blocks remain
   in the Schur complement. Below \(k_0\), \(K_\kappa\) therefore has
   exactly \(m\) negative directions.

3. The compact self-adjoint operator
   \(M_\kappa=W_\kappa^{1/2}K_\kappa^{-1}W_\kappa^{1/2}\) has exactly
   \(m\) negative eigenvalues \(\mu_l\), all in
   \([-C(k_0-\kappa),0)\). Its source eigenvectors satisfy
   \(K_\kappa a_l=\mu_l^{-1}W_\kappa a_l\).
   The exact physical factorization
   \(R^*=I-ic_\kappa\mathscr H_\kappa^*V_\kappa^{-1}\mathscr H_\kappa\)
   converts these to actual eigenvectors of the specified \(R\), with
   \[
   \lambda_l=\frac{\mu_l^{-1}-t+i}{\mu_l^{-1}-t-i}.
   \]
   Their actual outer-obstacle conormals span the same \(m\)-space.

4. Every vector \(a\) in that source span satisfies
   \[
   \|P_{N^\perp}a\|_X\le C\sqrt{k_0-\kappa}\,\|a\|_X.
   \]
   Thus \(P_N\) is an isomorphism from that entire span onto \(N\).
   Inverting its finite coordinate matrix gives precisely the
   coefficient matrix required by P. The exact identity
   \(U_-(\kappa;g)|_\Omega=\mathcal L_\kappa Q_\kappa g|_\Omega\),
   where \(Q_\kappa g=\partial_{\nu_+}U_+(\kappa;g)\), gives the
   actual field convergence. The weak normal trace estimate gives
   both complete wall conormal limits.

The important replacement for a mere phase count is Step 4, together
with the exact actual-source identity in Step 3. Neither step assumes
that independently chosen normalized source limits remain linearly
independent. A common negative cone controls all their combinations.

The outer source \(Q_\kappa g\) is the conormal of \(U_+\), while the
requested field is \(U_-\) throughout the shell. Their finite-frequency
outer conormals are distinct; the full potential and jump formula
explicitly relate them, and both converge to the desired \(r_e\).
The inner field has zero trace at every frequency and converges with
its inner conormal. This distinction was checked in the proof.

No assertion about angular \(L^2\), fixed \(H^{-s}\), or bounded
coefficient matrices is made. The new P candidate therefore does not
answer Q, does not pay sub56's prescribed angular filtering estimate,
and does not exclude the pure \(\delta_d\) endpoint. No new physical
pair, radius, root, mode, donor, or abstract counterexample sequence
was constructed. Material resonances were not removed.

Route worth continuing: **yes**, through one authorized verification
of this complete physical source-frame proposition. The author found
no remaining proof arrow within P, but only the verifier can accept
that assessment. The three substantive interfaces for that review are
the FF4 adjoint identity (15), the all-mode radiation shift and Schur
complement (20)–(25), and the full-rank actual source recovery
(30)–(37). Do not promote the individual algebraic steps separately.

Beyond P, the next mathematical obstacle is still the prescribed
angular topology. This report does not start a new task on that
obstacle; the sibling's existing assignment is retained.
