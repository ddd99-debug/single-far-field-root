# R1 isolated reconstruction notes 001

These are intermediate checks, not an acceptance label or a replacement proof.

- Requested role settings: gpt-6-astra, reasoning_effort=max, fork_context=false. Backend UNKNOWN. No model test, child role, search service, verifier, Goal, Git, account or configuration action issued.
- Latest R1-only write scope supersedes generic memory writes; no MCP memory call was issued because its normal destination is outside this role directory.
- C033 Rellich recomputation: for R=|grad v|^2 X-2(X.grad v)grad v, outward graph flux is -(X.nu)|grad v|^2. Integrating div(R w^2) gives -B=(n+2)I-sI'+8J, hence sI'=(n+2)I+8J+B. The plus boundary sign in the packet is correct.
- Outward graph normal for the epigraph is (Df,-1)/sqrt(1+|Df|^2); the shifted numerator is x'.Df-f+a. The Hessian integral gives an error of magnitude at most M|x'|^2/2. For a=Ar^2 and A>M+1 the boundary sign is nonnegative on all graph points in B_(r-a)(ae_n).
- Fixed-center N'=B/(sH)+8J/(sH)-N^2/(2s)>=0 by I^2<=16HJ. The shifts are not differentiated. Separate fixed-center inequalities at each scale are compared pointwise back to G.
- The center comparison yields H(s1)<=G(r/4), H(s2)>=G(r/2), H(s3)<=G(r), with s1=r/4-a,s2=r/2+a,s3=r-a. Consequently F_(j+1)<=L(Ar_j)F_j. Summability of r_j bounds F_j and gives the finite-power lower bound. The exp(kt) lift cancels the positive Helmholtz potential in dimension four.
- The tangent-sheet integral F is zero on the entire open sign set; every derivative tends to zero at its accumulating tip. Its degree m-1 term is partial_z P_m(s,0). Harmonic recursion plus the wall trace rules out that flatness. No cone or positive gap estimate is used.
- C_J closes because the connected region above max(f1,f2) meets an existing J collar; neither hidden-component equality nor source cancellation is assumed from the far field. Both sign sets are excluded using their respective actual true-side fields.
- Whole-wall support: a locally zero V forces local wall inclusion via individual actual q non-silence; opposite sides give a zero actual field on an open fluid set, while same sides give the equality component required by C_J.
- A binary clopen separation of compact S gives positively separated whole pieces, not a separated arbitrary component. Each connected whole wall belongs to one side. A nonzero compact piece with one complete actual q source would equal sigma=W-p by global homogeneous outgoing uniqueness, forcing the actual scatterer to be non-scattering, impossible for the nowhere-zero unit plane.
- Real commutator: C=2 grad chi.grad V+(Delta chi)V is an L2 compact function. div(|V|^2 grad chi)=Re(conj(V)C) is a W1,1 product identity. Testing by chi gives the nonnegative weighted energy. Constancy is obtained along each connected smooth wall and then by the complete actual single-source contradiction; no assertion that a function with zero gradient on an arbitrary connected compact set is constant is needed.

Further exact prior comparison and a complete self-contained INITIAL_REPORT remain to be saved before any cross-report exposure. No mathematical repair has been introduced.
