# R006 A001 — Actual normal-ratio transfer and the forced quadratic jet

RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH. Parent RUN_ID=01a142a8-a0ec-7a13-bc4a-d08725f2f8cf; activation read from runtime/RESUME_CONTINUATION.json is 01a14812-09e6-7781-a090-62cc80ddbdd6. This note is a completed method calculation, not M or N2.

## Hypotheses and dependencies

Keep the original fixed k>0,d, coefficient-one p=exp(lambda z+eta w), lambda eta=-k^2/4, actual source q, full kernels K=E-J Log/(4pi), Kc=K-iJ/2, original Sq=p in D, same normalized S, canonical R and original disk angular mu. C is used only in its accurately adjudicated conditional sense mu(Mixed)>0. Its full PROOF.md and ROOT_ADJUDICATION were read; the proof hash is b856878f894902e69864163a3562f9f5e6eb9c2ba9b390b88d0d23e14624fafb. C does not remove corner mass.

The complete source and jump definitions used here were read at the restored_reference paths in R005/C_FROZEN_19_RESTORATION.json for R002 I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md and N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md. The actual collar is R003 M_MIXED_COLLAR_004.md, with R004 B/LOCALIZED_ANGULAR_ACTION_003.md for positive-mass localization. All complete read hashes/ranges are in READING_LEDGER.jsonl.

The R005 A002 phase result is reused, not counted as a R006 discovery. Its bearing R001 B/BOUNDARY_JET_PROOF_001.md was read in full. It proves that every fixed real phase of the actual q has only finite-order zeros. R005 A002 then proves that the normal ratio on S is nonconstant and has nonzero derivative at almost every actual arrival. The original plane is used in both nontriviality arguments: a fixed phase of the undamped incident plane cannot be canceled by the outgoing O(r^-1/2) part, and p^-1-cp cannot be O(r^-1/2) for a fixed constant c.

Choose a positive-mu measurable E in one regular z-source collar w=phi(z), with phi holomorphic on the genuine exterior side, C-infinity up to the source arc, phi' nonzero, phi in a compact subset of G*, and one actual integer n. Both complete phases u=U_n and v=U#_n vanish on this whole collar. E itself need not contain an arc. On a smaller good collar set

    A=u_w(z,phi(z)), B=v_w(z,phi(z)), h=B/A.

The denominators, h', and q are nonzero almost everywhere on the relevant arrival set by the exact previously proved finite-phase and angular arguments. If E is instead chosen to examine a zero of one of these factors, the quotient calculations below do not apply there; the invariant Delta=qB-bar(q)A remains the valid expression. No degenerate set is discarded in a proof of M.

## 1. The boundary mismatch is not a holomorphic disk function

The complete Cauchy equations are

    C_q=-4pi[(lambda+eta phi')p+R_q+phi'T_q],
    C_barq=-4pi[-(lambda+eta phi')p^-1+R_barq^c+phi'T_barq^c].

Here C_r(z)=integral r(a)/(z-a) ds, and, with t_a=(z-a)(w-bar(a)),

    R_q=integral (w-bar(a))[-E'(t_a)+J'(t_a)Log_a/(4pi)
                             +(J(t_a)-1)/(4pi t_a)]q(a)ds,
    T_q=integral {(z-a)[-E'(t_a)+J'(t_a)Log_a/(4pi)]
                          +J(t_a)/(4pi(w-bar(a)))}q(a)ds.

The companion uses Ec and bar(q). Thus

    Delta=qA[h-bar(q)/q].

The actual h is holomorphic on the collar, and its globally meromorphic version is on S. The other term is the physical trace bar(q)/q on Gamma. No theorem has made this trace the boundary value of the same holomorphic function on the same domain. Angular uniqueness cannot be applied to Delta simply because h is holomorphic. On the original disk cover the composition h is meromorphic and the actual global derivative expressions have finite angular limits; the q trace is only supplied at source-face arrivals. There is no defined holomorphic extension of that q expression to the whole cover.

This distinction remains when Delta vanishes on a positive measurable subset of E. It is not permissible to promote that set to an interval of equality, or to use the full-cover mean with mu restricted and renormalized to E.

For reference, the original angular measure has the same source-face harmonic domination as the exhaustion construction, by a direct argument using this measure: for nonnegative continuous b on Gamma, let H_b be its bounded exterior harmonic extension. H_b(z(pi(.))) is bounded harmonic on the original disk, so its mean gives H_b(z0). Its angular limits are H_b(z_b), and the contribution of the source face is the integral of b. All other contributions are nonnegative. Therefore the original source marginal is <= omega_G^{z0}. This is a proof for the original mu, not an identification with an exhaustion limit. It alone supplies no lower domination and no interval inside E.

## 2. Exact variable-ratio field and its full source formula

On the legal product of the z collar and G*, with the actual continued sheet, define

    V_h(z,w)=v(z,w)-h(z)u(z,w).

This is a combination of the same original two phases; no auxiliary incident experiment is introduced. Direct differentiation gives

    (partial_z partial_w+k^2/4)V_h=-h'(z)u_w.             (2.1)

The complete source expression is

    V_h=p^-1-h(z)p -(i/2)H#
          - integral K_a(z,w)[bar(q(a))-h(z)q(a)]ds_a.   (2.2)

Indeed v=p^-1-integral Kc bar(q), Kc=K-iJ/2, and H#=-integral J bar(q). In particular the entire source term -(i/2)H# cannot be dropped. For each fixed z the density in brackets is only the indicated fixed scalar combination of the actual sources. Its z-dependence must be differentiated when z varies.

The interior equality Sq=p and its conjugate imply the corresponding full interior combination is zero wherever h is meaningfully extended as a scalar multiplier. They do not continue h through Gamma or identify that interior combination with the ee branch. Formula (2.2) retains every full-wall logarithmic turn and all regular source terms.

## 3. Forced quadratic jet at the actual mixed graph

On w=phi(z), by definition of h,

    V_h=0, (V_h)_w=B-hA=0.

Differentiating the first relation gives (V_h)_z=0. Differentiating the second along the graph and using (2.1) gives

    0=(V_h)_zw+phi'(V_h)_ww
      =-h'A+phi'(V_h)_ww.

Consequently

    (V_h)_ww=h'A/phi',
    V_h(z,w)=[h'A/(2phi')](w-phi(z))^2
                    +O((w-phi(z))^3).                       (3.1)

All derivatives are actual branch derivatives, including the derivatives of the canonical logarithm. The leading coefficient is nonzero at every good point under consideration. Thus the zero Cauchy data of V_h on the mixed graph coexist with an explicit nonzero forcing and an exact quadratic zero. Replacing (2.1) by the homogeneous Helmholtz equation would give a false inference.

## 4. Forced physical wall jet at a Delta-zero point

The same h is a holomorphic function on a genuine physical exterior z collar. Evaluate the original physical fields there and set

    v_phys(x)=bar(U(x))-h(x+iy)U(x).

Its physical branch need not equal the particular off-physical n branch at w=phi(z); that equality is not used. It obeys

    (Delta+k^2)v_phys=-4h'(z)U_w,
    v_phys|Gamma=0,
    partial_nu v_phys=bar(q)-h q.                       (4.1)

At any source point b where Delta(b)=0 and A(b),q(b) are nonzero, the last trace is zero. Write nu as the unit complex material-to-fluid normal. Since U=0 on Gamma, the physical Cauchy formula is U_w=nu q/2. Tangential differentiation of the zero Dirichlet trace shows that the Hessian in the tangent direction is zero at a point where the full gradient of v_phys is zero. Hence at such b the Laplacian equals its normal-normal second derivative. Substituting in (4.1) gives

    partial_nu^2 v_phys(b)=-2h'(b)nu(b)q(b),
    v_phys(b+t nu(b))=-h'(b)nu(b)q(b)t^2+o(t^2).       (4.2)

The right side is nonzero at a good arrival. This is an actual-source conclusion, not a constructed free-density example. It shows exactly why zero Dirichlet data plus a Delta-zero Neumann trace, even on a large set, is not a homogeneous boundary-uniqueness situation. The first surviving physical normal jet is explicitly forced. It does not rule out such a point.

If Delta vanishes on a measurable set, (4.2) is pointwise at its good points; no differentiation of the indicator or assumption that the set contains an arc is used. Conversely, (4.2) does not prove positive-measure degeneracy occurs.

## 5. Exact scope and first unpaid line

Paid in this calculation: the precise domain and trace obstacle to applying Privalov to Delta; original-mu harmonic domination reconstructed directly; full variable-ratio source formula; and the nonzero quadratic jets at the actual mixed graph and at a good physical Delta-zero point. The original unit plane is essential in the reused noncriticality and nontriviality input, and remains explicitly in (2.2). The algebraic jet equations themselves hold more generally and are not the missing single-plane uniqueness mechanism.

No M, general N2, X2 or original CB2D theorem follows. The first unpaid implication is an original-source restriction which forbids the same positive-mu mixed witness while retaining the nonzero forcing in (2.1)/(4.1). Local boundary uniqueness does not pay it. The next separate computation uses a source-complete Green correlation and retains its boundary cuts and bulk forcing, rather than repeating the canceled product jumps.

## Reproduction and retrieval

Differentiate v-hu before imposing the zero graph; use u_zw=v_zw=0 on that graph; differentiate (V_h)_w along the graph; on the physical wall use U_w=nu q/2 and the zero-gradient Hessian identity. Verify (2.2) by Kc=K-iJ/2 before any source integration. The native searches 001 and 002 returned no theorem with the required actual-source hypotheses; web fallback likewise supplied no imported lemma. No external search result is used as proof.

Terminal verdict: CHECKPOINT.
