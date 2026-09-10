# Fresh M02 and linear reconstruction audit

Run `20260910T133241Z_e83e41a12cd7`; RH_MODE=AUDIT_RH; Device A native verifier. Only the supplied current packet and fresh work were used. The local configuration requests gpt-6-astra / ultra for root and subagents; effective backend identity is unverified. No prior verdict, private project history, higher-jet statement or formalization is a premise.

## Exact source and execution

The complete base64 source appendix was extracted from this run's prompt, stripped of ASCII whitespace, strictly decoded, and checked against its canonical re-encoding. Before exclusive binary creation, the decoded length was checked to be 8666 and its SHA-256 to be `6b87f6a3826d6c89ca4783126378da1800156d758f099dda9c1921a654f0cf94`. The decoded file has 185 bare LF characters and one CRLF. Its AST agrees with the supplied normalized Python appendix, but physical source identity was checked independently.

The first verifier extraction wrapper added an extra terminal newline to the embedded certificate and stopped on the expected-hash assertion before running the author program. That wrapper and its decoded source directory were preserved. A corrected wrapper removed only its own extra separator newline and created a second fresh reproduction root. The certificate's original CRLF serialization was identified by matching the supplied immutable SHA; no JSON field was changed.

The unchanged decoded program was executed with argument `02` using only `C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`. Its `parents[3]` output root was checked before execution. Source, stdout, stderr and produced certificate are under `reproduction_02/`. The produced and supplied certificates are byte-for-byte identical: 125460 bytes, SHA-256 `c5de86f8fd92cb81f6098a220d0b34c9ee13ebd0ea9713f9cb53aa033e55da8f`. Recursive comparison also checked every dictionary field, list entry, integer string, interval, rational, pivot, multiplier, row bound and source hash. There are no interpreter metadata differences. Details are in `certificate_comparison.json`.

Reproduction from this immutable packet can use the stored original source in another new root with the same `results/relay001/continuation_016_tail_attack` and `logs/relay001/continuation_016_tail_attack` layout. The wrapper intentionally refuses to overwrite an existing reproduction directory.

## Arithmetic and roots

All interval endpoints denote integers divided by Q=10^110. Floor and ceiling multiplication/division enclose each endpoint extremum. Division handles a negative divisor by exact negation and rejects any divisor interval containing zero. Complex multiplication uses rectangular enclosures; reciprocal uses the conjugate divided by a squared-modulus interval whose lower endpoint must be positive. Independent interval multiplication for a component square can overestimate, including a negative lower endpoint, but it cannot lose the exact square; the positivity test remains sufficient.

The sine and cosine loops retain terms through index 180. At |r|<=8 the first omitted absolute terms are bounded by the final retained term's magnitude times 64/(362*363) for sine and 64/(361*362) for cosine. Subsequent ratios are below 1/2, so twice the next-term bound encloses each entire remainder. The regular Bessel series uses the correct recursion, leading r^l/(2l+1)!!, and omitted-term bound 2*|term_180|*64/[362(2l+363)]. Setting j1=0 is valid at each isolated root, even though other radial dependencies retain interval enclosures.

The exact endpoint signs are opposite. The displayed intervals lie on (pi,3pi/2) and (2pi,5pi/2). On these branches, tan(r)-r has derivative tan(r)^2>0 and crosses once. There are no earlier positive roots on (0,pi): the derivative of sin(r)-r cos(r) is r sin(r)>0. The intervening negative-tangent branch has no root of tan(r)=r. Thus the isolated roots are precisely the first two positive roots. A_r=cos(r) is nonzero at each root.

The source uses order=0 for mode `02`, and its kappa, p, t, d and diagonal/lower/upper entries agree with (1),(3). Its stable delta numerator is exactly q-conjugate(q), not a surrogate. All d_0 through d_131 divisions and every interval LU pivot reciprocal succeeded. Forward and backward substitution majorants use the submultiplicative complex coefficient-l1 norm. The largest certified inverse majorant is the stored integer divided by Q, approximately 12.90896 and strictly below 13 by exact integer comparison. The conservative 10^6 bound and exact tail rational inequalities also passed.

## Infinite reduction and both joins

For K=|r h_l|^2, the radial ODE gives K'''+4(1-l(l+1)/r^2)K'+4l(l+1)K/r^3=0. The finite Hankel expression makes K a polynomial in r^-2 with constant term 1. Its coefficient recursion gives precisely the positive modulus-square formula in (6), with top coefficient B_l^2. Descending consecutive terms are bounded by 2r^2/[(l+1)s] at descending index s, so summation and square root give the upper Hankel bound; the top term gives the lower bound. The j-series absolute majorant gives the other estimate in (6).

For j>=128, the four Hankel bounds give the q ratio below (9/25)exp(2/3)<18/25<3/4. The explicit Taylor/geometric proof of exp(2/3)<2 suffices. Reverse triangle inequality yields |d_j|>|q_j|/4. The regular/radiating quotient difference gives |delta_j/q_j|<=4 epsilon_j. Multiplication by kappa_j and the q_(j+2)/q_j bound yields the stated p and t estimates. The exact epsilon ratio is decreasing and below 1/1000 from j=128.

A0 is the exact head 2..129 direct-summed with the identity. In each tail row n>=130, the differences from identity involve p_(n-2), t_(n-2), p_n and t_n. Their modulus row bound is at most 32(n+6)epsilon_(n-2); conversion to coefficient-l1 costs at most two. At n=130,131 the lower entries -p_128,-p_129 are the tail-to-head joins. The omitted t_128,t_129 in head rows n=128,129 are the head-to-tail joins. All are below the single bound 10^5 epsilon_128<10^-100. Thus no join was silently omitted.

The finite inverse norm bound times that tail bound is below 10^-94, so the geometric operator inverse converges on bounded complex coefficient-l1 sequences. The forcing estimate follows from the explicit j and h bounds and b^2/a<16; it is factorial, not merely bounded. Rearranging each actual recurrence bounds x_n by this forcing plus a bounded-sequence norm times polynomial multiples of epsilon_(n-2). These terms are factorial (indeed the latter decay faster), yielding |x_n|<=C K^n/n!.

## Infinity conditions, walls, outgoing convergence and poles

The Legendre differential equation and telescoping derivative identity give exactly (4). Plane-wave coefficients obtained by Rodrigues have phase (2j+1)i^j, so their conjugates have phase (-i)^j. The algebra j=(h+conjugate(h))/2 gives j_j(b)-conjugate(q_j)j_j(a)=delta_j h_j(a)/2, verifying the factor in G_j.

With Y_j=p_j x_j+t_j x_(j+2)+f_j, the recurrence gives Y_j-Y_(j+2)=x_(j+2). The coefficient bounds imply Y_j tends to zero in each parity. Summing recovers the entire parity tail, including j=0,1. The residual in the original two-wall eliminated equation is then constant in parity and has zero limit, so it is zero. Formula (8) reconstructs c with factorial wall traces and the exact conjugation. This proves both complete wall identities, not only the diagonal recurrence.

The positive Hankel formula also gives r|h_l(r)|<=a|h_l(a)| for every r>=a. On bounded radial intervals the differential recurrence gives derivatives with at most polynomial factors in l. For the Sommerfeld estimate, h_l'=l h_l/r-h_(l+1) and |h_(l+1)(a)|/|h_l(a)|<=C(1+l) give a polynomial bound on r|h_l'-i h_l|/|h_l(a)| uniformly for r>=a. Factorial coefficients dominate these polynomial factors and angular derivatives. Termwise Helmholtz and the dominated fixed-degree Sommerfeld limit are therefore justified.

The order-two amplitude is (1-t^2)psi_r(t), with smooth psi_r. The recovered order-zero wall amplitude is its conjugate. The real wall height is built from -rho*conjugate(psi_r)/A_r times exp(-i phi) and its conjugate, so the apparent pole division is removable through the smooth Cartesian angular functions rho exp(+-i phi). Heights in physical coordinates are H/k; the prescribed plane incidence and coefficient remain unchanged.

## Scope

No issue was found in this M02/linear subset. These checks establish only the supplied all-degree linear construction and the exact finite computation supporting it. They do not establish any second-order wall identity, nonlinear QTAIL conclusion, wall family or original obstacle alternative. The original full-class target remains unchanged and unresolved. The separate proof-completeness findings later in Propositions 5–6 are recorded in the final verification report.
