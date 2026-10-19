# R008 C — frozen first report on MAIN005 source jets

Terminal verdict: CHECKPOINT.
Finding scope: AUDIT_FINDING_ONLY, subject to the original main's adjudication.
RH_MODE=AUDIT_RH. Problem: cb2d/CB2D-R001-20261016.
Requested model/effort: gpt-6-astra/ultra. Independently exposed backend identity: UNKNOWN.

## 1. Exact object and independence boundary

This is a fresh reconstruction of the fixed R007 MAIN005 text, not inheritance of C005's earlier finding. The primary object is

`R007/results/frozen/MAIN_005/PERSONAL_DERIVATION_005.md`, SHA256 `8de4d858011636b78363ec5c4f3c19b1bcd9836a164db04f1360384a85237e77`.

The bearing complete source bodies read here are the original problem, R002 N2b `CHARACTERISTIC_BOUNDARY_JUMPS_001.md`, final R007 A002, B002, B003, and MAIN005. The actual R1 B002 first report and C005 first report and scopes were also read in full. C005 has hash `08a156fb299064096347f1d460adeb5d9668d4f2d19d9b79990753bc83051ade`; B003 has hash `e1b800c05e1d31de7f75836e4a1180452966b66c48de6b7e520c7259fa7f96e0`.

Scope of the new reconstruction: MAIN005 §§2–4, the source-coordinate/domain test in §6, and the new hierarchy (7.1)–(7.4), including its connection to B003 and the precise old C005 boundary. MAIN005 §5's separate fold/cubic calculations are not newly audited here: final MAIN004 and A004 are not proof dependencies of the jet identities, and no new audit of their finite-type assertions is claimed. The C005 report was read to determine its actual assertions and version boundary, not to substitute its verdict for proof.

The inherited R005 C conclusion is only: a hypothetical original strict nested equal-data pair forces positive Mixed mass for its same actual source, same normalized S and original disk angular mu. Its complete frozen candidate and root scope have been read; its nineteen-premise chain is not reaudited or promoted here. No corner-null conclusion is inferred.

## 2. Hypotheses and source conventions

Keep the original fixed k,d, coefficient-one plane, both complete walls and their distinct actual densities, both physical phases, all E/Ec/J/log terms, fixed source cuts, actual arriving integers and full resonant kernels. A smooth regular collar supplies the one-sided graph; no positive measurable set is replaced by an interval. Use the positively oriented arclength source b(t), tau=b_t, |tau|=1, normal -i tau, z=b(t), s=bar b(t), kappa=k²/4 and f=(q,bar q)^T. A dot means tau^{-1}d/dt along the original real trace only.

For the entire kernel J(a)=sum_{r>=0}(-kappa a)^r/(r!)², write

    A_t(xi)=integral_t^T J((xi1-b(r))(xi2-bar b(r))) f(r)dr,
    B=A_0,
    F_t=Xcal_0-i A_t/2+i nu B/2,
    Fhat_t=F_t-i nu B/2.

The actual fixed nu is n plus the determined reference-sheet comparison. It is constant on the chosen cut chart. The actual mixed equation is F_t(b,phi(b))=0. It is generally NOT Fhat_t(b,phi(b))=0.

The source jets considered here are

    H_m(t)=partial_2^m Fhat_t(b(t),bar b(t))|G*,

at the PHYSICAL SOURCE coordinates, with the second coordinate approaching from the genuine exterior. They are not jets at the mixed zero (b,phi(b)). The first coordinate is entire; the second has only the specified one-sided source trace.

## 3. Reconstruction of the characteristic trace

Split the full source as Core+Z+W, with Core the original plane minus the full E_f integral, Z the ell_z integral and W the ell_w integral. E_barq=E-iJ/2 is retained. The actual interior source identity gives Core+Z^i=-W^i on D x D*. The two sides are analytic on D x C and C x D*, respectively. At interior centers their common Taylor coefficients satisfy

    |a_mn| <= sqrt(M1(R)M2(R)) (rR)^(-(m+n)/2).

Here r is a fixed interior radius and R is arbitrarily large. Thus their common Taylor series converges on every finite polydisk and gives an entire T. Consequently Xcal_0=T+W^e and Ycal_0=Core+Z^e-T have their stated characteristic domains and sum to the original exterior field on matched lifts. This continues source components, not the physical field through a wall.

The actual w-log jump is +i A_u/2. First for zeta in D, and then for every finite zeta by entire-coordinate uniqueness and locally uniform one-sided traces, it gives

    Fhat_t(zeta,bar b(u))|G*
       = (i/2) integral_u^t J((zeta-b(r))(bar b(u)-bar b(r)))f(r)dr.       (A)

The integral is oriented; the complete two arcs have been subtracted, with their remote terms retained. Smooth finite-order traces are legitimate: separate the singular Cauchy part of each differentiated logarithmic integral, subtract the source Taylor polynomial to the required finite order, and integrate the remaining locally integrable terms. Smooth density and a nonzero smooth tangent suffice at each fixed order. On compact zeta sets this procedure is uniform. It supplies no common factorial bound as the order grows.

At u=t, (A) gives H_0=0, Fhat_1(zeta,s)=0. Differentiating in u with t,zeta held fixed leaves only the lower-end term -if(t)/2. Therefore

    K=Fhat_2(zeta,s)|G*=-if/(2 bar tau),   H_1=K.                        (B)

K is independent of zeta. The physical normal check is independent: tau U_z+bar tau U_w=0 and q=-i tau U_z+i bar tau U_w imply U_z=iq/(2tau), U_w=-iq/(2bar tau). Thus (B)'s sign and factor agree with the original normal.

For unnormalized F the trace remains i nu B/2 and its derivatives have the corresponding i nu partial^m B/2 additions. Those are not zero in general.

## 4. Endpoint derivative, m=0, and full hierarchy

At fixed field variables, differentiating the full moving lower endpoint gives

    partial_t Fhat_t(xi)=(i/2)J((xi1-z)(xi2-s)) f(t),
    dot Fhat_t(xi)=-J((xi1-z)(xi2-s))L,
    L=-if/(2tau).                                                    (C)

The second equality uses the actual mixed zero equation to identify L=DF_t(b,phi(b))(1,phi'(b)); it does not normalize that zero equation. The whole-wall correction has zero endpoint derivative on this fixed chart.

For m>=1, take field derivatives BEFORE evaluating:

    partial_2^m dot Fhat_t(xi)
      = -(xi1-z)^m J^(m)((xi1-z)(xi2-s))L.

At xi=(z,s) this vanishes exactly. In particular, differentiating the J kernel first causes no residual constant when m>=1. The remaining chain rule is

    dot H_m = [partial_2^m dot Fhat]_source
             +[partial_1 partial_2^m Fhat]_source
             +Q[partial_2^(m+1)Fhat]_source,
    Q=bar tau/tau.

Since the complete corrected history satisfies Fhat_12=-kappa Fhat, this proves

    dot H_m=-kappa H_(m-1)+Q H_(m+1),  m>=1.                         (D)

For m=0 the first term in (C) is -L rather than zero. The first field derivative is zero by (A), and hence

    0=-L+Q H_1.                                                     (E)

This is the required exceptional endpoint equation. Neither omitting -L nor extending (D) to m=0 without a separately defined forcing would be correct.

The first two checks are

    dot K=QH_2,
    dot H_2=-kappa K+QH_3,
    H_2=K_t/bar tau
       =-i f_t/(2 bar tau²)+i f bar tau_t/(2 bar tau³).               (F)

At a fixed zeta the PDE also gives Fhat_22(zeta,s)=H_2-kappa K(zeta-z). Differentiating K there gives kappa(zeta-z)L+[H_2-kappa K(zeta-z)]Q=QH_2 by (E). This independently matches B003's next-jet calculation. It shows why the physical-diagonal recurrence and the entire horizontal-slice calculation agree.

The formal exponential generating series H(a)=sum H_m a^m/m! obeys, coefficient by coefficient,

    dot H(a)=-kappa integral_0^a H(r)dr+Q partial_a H(a)-L.            (G)

The constant coefficient is exactly (E). This proves a formal identity, not convergence or boundedness of a shift operator. Smoothness at every fixed order does not supply a positive two-sided complex radius at the source boundary.

## 5. Reflection and cross-manuscript connection

Let C_t(eta)=overline(F_t(bar eta)), let Pi swap phase components, and let sigma swap field coordinates. Conjugating the complete source with exchanged compatible paths gives

    C_t=Pi[U_0-F_t] o sigma
       =Pi[U_ell-F_t-i ell B/2] o sigma.                             (H)

The second expression initially has eta1 in G*, eta2 in G; the first characteristic representation extends the difference to C x G. It does not extend the two separate summands across a source face. The sign of the period is negative after conjugation.

Dividing both real-parameter derivatives by the SAME tau gives

    dot C(eta)=J((eta1-s)(eta2-z))Pi L,
    DC(Y)dot Y=-Pi L.

The derivative of F+Pi C o sigma-U_0 cancels identically before a root velocity is selected. Thus this reflected constraint supplies no extra singular-velocity row.

For Utilde=U_0-i nu B/2, (H) becomes C=Pi(Utilde-Fhat)o sigma. On the actual reflected exterior zero graph let v_c=bar(phi'(b)) and R=Pi Utilde_z(bar(phi(b)),s). One-sided differentiation, using (B), gives

    DC(Y)e2=R,       DC(Y)e1=-v_c R-Pi K.

When the scalar chart C_1,2(Y)!=0 is valid, j=R2/R1 and

    delta=C_2,1-jC_1,1=jK2-K1,
    N=jL2-L1=Q delta.                                                (I)

The quotient Q=L1/K1 further requires q!=0. There is no division by delta or by the fold/cubic variable P. K2 is not bar K1: both denominators are bar tau. |Q|=1 on the actual trace gives |N|=|delta|, including delta=0. Equations (D)–(F) therefore agree with B003/C005 while adding the explicit all-order jet relation that their old first report did not cover.

The local history bidisk at (b,phi(b)) has its second coordinate strictly exterior. K instead evaluates the second coordinate at s on its source boundary. Entire dependence in the first coordinate does not remedy that. The alternative formula K1=-C_2,1-v_c C_2,2 needs v_c at the variable reflected coordinate; a Schwarz lift sends an exterior normal to the conjugate interior, outside the known graph domain. Replacing v_c by dot Y2/dot Y1 returns the second existing root equation. These checks retain the original one-sided objects.

## 6. Findings, limitations, and first unpaid line

No false sign, missing endpoint term, or unsupported finite-order chain-rule implication was found in the stated source-jet identities (7.1)–(7.4) at the declared one-sided physical-source scope. The m=0 exception and period correction are essential. At q=0 the finite-order hierarchy still makes sense, but Q=L1/K1 is unavailable. At a cut crossing the determined arc/reference/period changes must be transported first; this report does not assert one globally fixed formula without those changes.

First unpaid local implication: these actual one-sided jets define a controlled holomorphic state functional K1, or an adequate actual-source difference estimate, on a neighborhood through the singular state. A finite hierarchy retains H_(m+1); the formal infinite hierarchy supplies no analytic norm estimate. This is missing evidence, not a proof of impossibility.

No reviewer-authored repair or new analytic-closure theorem is accepted by this report. A later independent author note must remain separate. The report is not a full M/N2 reconstruction, a whole-target verifier result, or either of two future nonauthor full-chain audits.

M: no original mixed mass excluded. N2: not closed. X2: not closed; hidden fluid unchanged. Original CB2D: not proved. Local source identities do not alter the old S or mu, eliminate ends, make ph homogeneous, or continue the outer-wall interior zero branch as the inner annular field.

The single first open arrow toward the original target remains: the full original two-wall source system excludes its same-S positive-original-mu mixed witness, or a direct source argument forbids the corresponding nonzero actual compact field difference.

## 7. Reproduction

Use the fixed hashes and local paths in READ_LEDGER_001.json. Derive (A) from the complete source before normalization; differentiate in u before setting u=t; differentiate in field variables before setting xi=(b,bar b); include all three terms of the moving-point chain rule; check m=0 separately; then check the coefficient of a^0 in (G). Finally carry the actual opposite period through (H) and compute both columns in (I). No numerical certificate or external theorem is needed for these calculations. No new model, subagent, verifier, Goal, service, Git or permission operation was performed.
