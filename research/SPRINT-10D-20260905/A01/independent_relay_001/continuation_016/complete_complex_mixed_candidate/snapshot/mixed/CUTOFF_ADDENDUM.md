# Any fixed positive cutoff fraction

New root author corollary to the complete PROOF.md, not a fresh verdict.
The original proof remains byte-for-byte unchanged. All its exact actual
forcing, entire-function and spectral definitions are retained here.

Fix any real delta>0, independently of the output integer N. Replace its
head cutoff by L_delta(N)=floor(delta N^(1/3)), for N sufficiently large
that L_delta>=260. Retain the actual x_l for l<L_delta and use exactly the
same finite expression P_floor(l/4)(l) for l>=L_delta. Define the complete
approximant Psi^[N,delta] by the unchanged formulas (10) and (14).

For every 0<kappa<delta^2/12 there is a finite C_(delta,kappa) such that
for all sufficiently large N,

    ||Psi^0-Psi^[N,delta]||_(b+1/N)
       <=C_(delta,kappa) exp(-kappa N^(2/3)log N).

For sufficiently large even N this also gives

    |N!k_N^central-N![w^N]Psi^[N,delta]|
       <=C_(delta,kappa)b^N exp(-kappa N^(2/3)log N).

These constants and the starting threshold may depend on delta. Uniformity
as delta tends to zero is not asserted, and delta cannot depend on N in
this corollary.

Proof. The exact path error (9) is independent of the chosen cutoff, so
it remains C_c exp(-c l^2log l) above L_delta, for every 0<c<1/4.
In the whole-degree estimate (6), N<((L_delta+1)/delta)^3 and, once
L_delta>=1, log N<=3log l+log(8/delta^3) for l>=L_delta.
Thus the same proof gives C exp(-c' L_delta^2log L_delta) for any
0<c'<c, with constants allowed to depend on delta. The outer and inner
norm gaps remain 1/N and1/(alpha N), respectively. All products and the
entire Q operator have exactly the same estimates. Finally

    L_delta^2log L_delta/(N^(2/3)log N)->delta^2/3.

Choose 3kappa/delta^2<c'<c<1/4 and absorb the fixed polynomial factors.
The fixed F_3 difference is again used only at the Nth coefficient; its
whole norm is not claimed to vanish. This proves both displayed estimates.

The significance is limited but useful: an eventual signed-sum argument
may choose a small FIXED fraction of the natural N^(1/3) degree scale
for its exact retained head, while the proved error remains sufficiently
small for transfer. No head-negligibility claim, complex saddle theorem,
positive coefficient lower bound or original physical conclusion follows.
If a proposed method changes delta with N, it must prove a new uniform
estimate rather than invoking this fixed-delta result.
