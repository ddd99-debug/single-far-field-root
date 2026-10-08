# Exact finite angular certificate: full-operator proof

AUTHOR_RESEARCH, no independent review or service acceptance. Fixed J034/v1, c=2. The accompanying script uses rational arithmetic only. One fixed section uses l=0,2,...,32 and l=1,3,...,33 and certifies n=0,...,11. No geometry or sign parameter was scanned.

## Statement and dependencies

For each n=0,...,11, ANGULAR_CERTIFICATE.json encloses the actual regular angular eigenvalue lambda_n, the unit real eigenfunction S_n with S_n(1)>0, its endpoint, all displayed ordinary Legendre coefficients, and its actual coefficient-one incident projections I_n(a)=integral exp(2ia mu)S_n(mu)dmu at a=5/4,3. These are angular/incident quantities; this certificate alone does not enclose F or Theta.

The complete relevant T025 PROOF_A Sections2–3 supply the self-adjoint regular Legendre domain, completeness, endpoint regularity/nonvanishing, simple eigenvalues and parity. For clarity the parity index also follows continuously from L+t mu², 0<=t<=4: simplicity precludes crossings, and reflection parity is discrete and hence fixed from P_n at t=0. Min-max gives lambda_n in[n(n+1),n(n+1)+4]. Other same-parity intervals are disjoint. Those complete proofs, STATEMENT_A, ENDPOINT_DETAIL_A, DEPENDENCIES_AND_DELTA_A, and SOURCE_BINDINGS were read. No old verdict or existential DtN constant is used.

## Rational matrix and finite candidate

In the unnormalized P_l coordinates, use D_l, B_l, C_l and w_l as in EARLY_ANGULAR_STEP_001. They follow by twice applying mu P_l=((l+1)P_(l+1)+lP_(l-1))/(2l+1). Weighted symmetry is w_(l+2)B_l=w_l C_l. The finite section is similar to a real symmetric tridiagonal matrix with off-diagonal square B_l C_l. Exact LDL Sturm pivots count its eigenvalues below any rational test number. No zero pivot occurred in the recorded computation.

The n-th same-parity finite eigenvalue lies in the same min-max interval. Bisection encloses it to width2^-110; its rational midpoint is m. Resolve both blocks on either side of index n at m and set the anchor coefficient u_n=1. The lower block is strictly below m and the upper block strictly above m. Exact continued-fraction solves give rational u_l. Their entire residual inside the finite section is zero except at n. The infinite residual additionally has the escaped coefficient B_M u_M at M+2. The script sums ALL these squared coefficients with weights w_l, divides by N=sum w_l u_l², and outward-encloses the square root. Thus rho is an upper bound for ||(A-m)v|| with v=u/sqrt(N) a genuinely unit vector in the domain of the full operator.

## Spectral and endpoint errors

Let g be the smaller distance from m to the other same-parity min-max intervals; the immediately adjacent indices suffice by monotonicity. The recorded rho<g/4 guarantees an eigenvalue within rho of m, by expanding v in the complete spectral basis. Every other eigenvalue is at least g away, so the eigenvalue is exactly lambda_n. Hence |lambda_n-m|<=rho. If v=c S_n+w with w perpendicular to S_n, then ||w||<=rho/g. Choosing the sign with c>=0 gives ||v-S_n||²=2(1-sqrt(1-||w||²))<=2||w||²; the script uses the looser e=2rho/g.

Put d=S_n-v and r=(A-m)v. Then

 Ld=lambda_n d+(lambda_n-m)v-4mu²d-r,

so ||(1+L)d||<=(lambda_n+5)e+2rho. For e_l=sqrt((2l+1)/2)P_l, Cauchy–Schwarz yields

 |d(1)|<=||(1+L)d|| [sum_l (2l+1)/(2(1+l(l+1))²)]^(1/2)<=||(1+L)d||.

Indeed the l=0 contribution is1/2 and the l>=1 sum is at most one-half of sum_l (1/l²-1/(l+1)²)=1/2. Endpoint evaluation is legitimate by this convergent graph-norm expansion; the smooth actual eigenfunction and polynomial agree with their endpoint series. The code bounds lambda_n+5 by n(n+1)+9. The candidate endpoint lies strictly beyond this error from zero in all twelve runs, fixing S_n(1)>0. It changes the whole rational candidate sign when required. For any displayed degree l, the coefficient error in P_l coordinates is at most e/sqrt(w_l). All normalization square roots are enclosed by integer isqrt with exact square checks; no floating normalization is used.

## Actual incident projections and their complete error

For finite u, direct integration of the plane gives I_u(a)=2 sum_l u_l i^l j_l(2a). This identity can be proved by the Legendre Rodrigues formula and l integrations by parts, followed by the exponential power series; no numerical Bessel package is used. The script computes

 j_l(z)=sum_(q>=0) (-1)^q z^(l+2q)/(2^q q! (2l+2q+1)!!)

through q=79 at the EXACT rational z=5/2,6. For the omitted tail, the absolute successive ratio decreases in q and is bounded by z²/[2(81)(2l+163)] after its first omitted term. The absolute tail is at most that first omitted term divided by1 minus this ratio. The script uses this geometric bound even where the early terms are not decreasing. The finite sum and sqrt(N) are interval-evaluated with outward rational endpoints. Finally the full eigenfunction replacement error is at most sqrt(2)e because the original plane has L2 norm sqrt(2). Thus no angular tail or endpoint error is silently suppressed.

## Reproduction and scope

Run the existing bundled Python executable on angular_certificate.py in this directory. No third-party modules are imported, no floating arithmetic occurs, and every output is confined to this directory. The computation completed with exit_code0; ANGULAR_CERTIFICATE.json and per-mode JSON files contain exact fractions, while angular_certificate.actual.jsonl gives outward decimal summaries. The first two PATH/PowerShell launches failed before execution and are preserved in EXECUTION_ERRORS_001.md.

First unproved arrow for the requested phase result: these actual angular/incident enclosures -> actual outgoing radial quotient enclosures and the remaining full response/output tails -> a strict all-error sign of Theta. A global L2 eigenvector error must NOT be multiplied by a huge truncated Hankel norm and called a useful radial enclosure. The next local step uses the actual angular recurrence for componentwise relative tail control, with the lead's separately supplied radial-series proof.
