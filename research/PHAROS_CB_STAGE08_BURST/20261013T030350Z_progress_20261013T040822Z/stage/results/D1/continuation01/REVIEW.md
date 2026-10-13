# D1 continuation01 author audit

This is an AUTHOR SELF-AUDIT, not an independent review or native acceptance. G2 and C2 had been cross-read before the new construction, as disclosed in SOURCE_LEDGER.md.

The audited claim is the construction (21) and exact full residue (22), with source realization (29)--(31). It does not assert a universal matching-state separator.

1. **Force and sign.** L Kf=-f, material normal nu, fluid inner normal -nu. With zero full trace, Im(f,Kf)=gamma||B||^2. The minus sign in -integral conjugate(z)f was explicitly checked. This differs from the old bilinear R(conjugate(h)) test.
2. **Plane term.** Outer flux against conjugate(p) is -B(d), while the conjugate-scattered/outgoing flux is 2i gamma integral B conjugate(F). Therefore M=B(d)-2i gamma integral B conjugate(F), with no omitted coefficient-one source. The bilinear version has B(-d) instead.
3. **Measured matrix.** The outgoing derivative is v_a=ik(d.a)U-a.grad U, so A_a=ik[a.(d-omega)]F and v_a|Gamma=-(a.nu)q. Rmat=gamma integral conjugate(A_i)A_j is real symmetric positive definite; Q=-2gamma k integral(d-omega)|F|^2. The factor of two relative to G2's matrix is explicit.
4. **Projection and complex coefficients.** b_i=gamma integral conjugate(A_i)B and alpha=Rmat^{-1}b. The source pairing is alpha^T c, without a conjugate on alpha. Its conjugate appears in the cross Green identity. The exact complete wall flux is Im(alpha^T c)-b^*Rmat^{-1}b.
5. **Actual forcing.** 4cd supplies u in the entire filled H_0^1 eigenspace. L(x_a u)=2 partial_a u gives (u,partial_a u)=0, including the imaginary part. No real eigenfunction or simple eigenvalue was assumed. Thus c=ikM d.
6. **Source-neutral subspace.** S=d-perp intersect Q-perp always has dimension at least one. Complex linear combinations of its real basis still satisfy both orthogonalities. Hence both the volume correction and the original-source wall pairing vanish, while the full wall self-flux is -H. No zero-normal-trace assertion is made.
7. **Strict residual.** If B^0 vanished, its original-source optical identity would give M=0. Thus E-H>0 for nonempty actual filled regions. Strictness is source-specific; it is not asserted for arbitrary compact forcing.
8. **Both walls and hidden fluid.** Each K_j acts on the complete own exterior. O_j retains all its filled components. The general positive sum has hidden contribution |U_1|^2+|U_2|^2, not |U_1-U_2|^2. In strict N the outer test is zero because its assigned filled source is zero; the outer original physical source remains in the common F,Q identities.
9. **Layer signs and complete Cauchy rows.** Zero-filled z has L-source -f+r delta, hence z=Rf-Sr and Sr=Rf throughout the whole material. Zero-filling the corrected nonzero-trace test adds div(b nu delta), giving the positive double layer in (31). The entire interior row, including resonant compatibility, remains.
10. **First unpaid arrow.** Original equality is equality of F, not of the source-matched test responses B_j^0. Neither (24) nor (28) removes B_j(d). No upper comparison with C2's signed compact Green form is proved. The complete residue therefore does not produce a contradiction.

11. **Removal of the F channel.** Since F is orthogonal to the selected derivative span, subtraction of theta s removes exactly E_F|theta|^2 of radiation. Its full wall trace adds theta p, so the source pairing is -theta conjugate(F(d)). Its volume overlap is theta(M-P^vol), with P^vol=integral conjugate(u)p. Equations (33)--(35) include both costs and do not claim the previously proved positive mixed sign survives this additional correction.

Readback corrected only notational collisions: the finite Gram matrix is Rmat, distinct from free resolvent R; the double-layer operator is DL_j, distinct from the obstacle D_j. No independent verifier was invoked, no fact submitted, and no mathematical computation run.
