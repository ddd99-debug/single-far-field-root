# Author formula audit, not independent or native review

The entire carrying object is DERIVATION_v02.md. This audit records
manual reconstruction of its most fragile transitions. It does not
promote any author assertion to a fact.

1. Source/normal convention: L R_-=-Id. In the outer inward coordinate
   U=nQ with Q|wall=-r. Therefore the zero-extended product H conjugate(U)
   has L-source c_H-h conjugate(r)delta_Gamma+, and
   W_h=H conjugate(U)_ext+R_-c_H. Its inside nu_+ derivative is
   h conjugate(r); its outside derivative is zero. Both signs checked.

2. Full real adjoint: lambda=i r s gives Z_lambda=-i W_s and first
   component -Im(q partial_nu- W_s), second zero. Lambda=r c has second
   component |r|^2c. The two real trace costs are int|r|s^2 and
   int|r|c^2. The complete trace is their sum; no component is omitted.

3. Whole-wall source estimate: U=nQ gives J_U=n^2 Im(conjugate(Q)grad Q)
   exactly, hence mu<=n^2|grad Q|^2 without a lower bound on Q or r.
   Thus the O(delta^3) direct source term is valid at critical zeros.
   No uniform O(n) bound for a itself is claimed there.

4. Spatial commutator: all normal, tangential, curvature/Jacobian and
   cutoff second derivatives occur in the exact Fermi expression.
   The source is not small in H^-1: c_H=L(H conjugate(U)_ext)
   +h conjugate(r)delta_Gamma+. Only its difference from that entire
   surface source tends to zero. The outgoing trace, far field and
   inner adjoint are unchanged before the limit.

5. Logarithmic extension: normal rho-energy is O(1/log(delta/epsilon));
   tangential energy is O(epsilon^2+delta^2/log^2). The L2(a) norm
   tends to zero by dominated convergence with the actual finite a.
   The product H conjugate(U) tends to zero in ordinary H1, whereas
   the source correction tends to the same whole surface density.
   The continuity/nonradiation equivalence is tested with every real
   smooth outer h, and then with actual s,c by a bounded diagonal
   approximation. This makes no divisibility assertion at r=0.

6. Literal old-source trace: positivity and the r^2 ball estimate of
   accepted a47 control the local pole integral by O(h). Far dyadic
   annuli give O(h log(1/h)); the Green correction is smooth on compact
   target sets away from Gamma_-. Thus the old source has a continuous
   outer moment. No global C1 statement is inferred. Continuity plus
   dense r!=0 suffices for C_out=0 -> full t=0.

7. Amplitude form: polarizing the trace identity and testing Lv=-f by
   rho w gives S_rho(v,w)=B_sigma(v,w)+int rho(f conjugate(w)
   +v conjugate(g)) for Lw=-g. The self identity therefore has
   C_out+B_R=S_rho-2 Re F_a(rho v). The sign of its source term is minus.
   The inner sigma term is evaluated as zero by Tr_-v=0; q_v remains
   in the original-plane row and q in the real-control adjoint.

8. Full spectrum: on Dirichlet basis vectors the coefficient is
   (lambda_i+lambda_j-2k^2)int rho e_i e_j+B_R(e_i,e_j).
   Off-diagonal amplitude weights, every lambda<k^2 and every E mode
   remain. Double sums are H1 partial-sum limits, not an asserted
   absolutely convergent double series. F_a(E)=0 is never used as
   F_a(rho E)=0.

9. Forced circle row: n''+n=-C-W_v with C=theta_*(rho f), while
   m''+m=k^2 M-W. The two first Fourier coefficients are retained.
   Subtraction gives (m^2 h')'=-m(C+W_v-hW+k^2hM), with no missing
   source. The BV second-derivative residual is paid by the explicit
   mollifier estimate, not a formal pullback of a distribution.

10. Phase energy signs: the pure-phase energy contains +2 Re F_a(rho h).
    It cancels only that identical source term in the full response
    energy. The residual still contains +2 Re int rho f conjugate(eta),
    +2k^2 Re int rho eta conjugate(h), and the gradient cross term
    4 Re int rho grad eta.beta conjugate(h'). The inner residual trace
    is -h(arg q), and both interior sheet phases have separate values.

11. Current covariance: H_v-n'=b_v with
    <b_v,chi>=int rho beta.grad v chi+int a v chi'. Since b_1=-m',
    H_v-mh'=b_v-hb_1. This is a whole weak definition; no unproved
    absolute radial density or erased critical distribution is used.

12. The two method limitations are deliberately scoped. The fixed-ball
    oscillatory test refutes only a universal nonpositive sign of the
    spatial form; it is not a physical source or a counterpair. The
    collar identities do not prove that the actual trace is nonzero.
    They prove exactly why the tested small-extension estimates do
    not reduce its value. General N/X/CB/SC remain OPEN.

No mathematical computation or testing program was used. No independent
checker or fact_submit was run in this round; zero new fact IDs.
