# ROOT actual high-mode certification attack 002 — AUTHOR_RESEARCH, conditional on the outgoing series

Purpose: replace the unpaid existential fixed-DtN/source constants by an explicit high-n response tail for the SAME f=2,a=5/4,3. This is not a sign certificate. It needs the exact outgoing spherical-Bessel-series identity/convergence independently proved; no material is made spherical.

Write an actual real angular eigenfunction u_n=sum_l u_l P_l, u_n coefficient at l=n normalized to1 (for high n this normalization is legal by the argument below). Let D_l=l(l+1), V=4mu^2 in the UNnormalized Legendre coefficient coordinates. Every column of V has nonnegative entries summing to4, since mu^2P_l(1)=1. Thus ||V||_(ell1->ell1)<=4. Its offdiagonal couplings only change l by2; all are positive. Actual regular eigenfunctions have absolutely summable coefficients by angular smoothness.

For actual lambda_n in[D_n,D_n+4], on the same-parity complement l!=n:
min|D_l-lambda_n|>=4n-2 (n>=2).
The complement diagonal resolvent and Neumann series then give, if n>=3,
sum_l!=n |u_l| <= t_n := 4/(4n-6).
Indeed the complement equation is (D_Q-lambda+V_QQ)u_Q=-V_Qn u_n. If u_n=0, invertibility would imply u=0. This normalizes the actual eigenfunction, not a freely prescribed one.
Consequently |s_u|=|sum_l u_l|<=1+t_n and N_u=int u^2>=2/(2n+1). For n>=3, t_n<1, so also s_u>=1-t_n>0. The all-mode normalization and eigenvalue are the actual ones.

Below n, lambda-A_lower is a strictly diagonally dominant M-matrix in these coefficient coordinates (equivalently its positive resolvent follows by a Neumann series); above n, conjugate A_upper-lambda by the alternating sign diag((-1)^((l-n)/2)). This yields a positive diagonal minus positive nearest-neighbor matrix with inverse entrywise nonnegative, because the same diagonal gap dominates the ell1 column norm4. The genuine upper coefficients therefore satisfy
(-1)^((l-n)/2) u_l >=0 for all l>=n,
and lower coefficients are nonnegative. Check exact signs/orientation and all infinite limits before use.

Assume the exact outgoing identity
H_n(xi)=(2i/s_u) sum_l u_l i^l h_l^(1)(2xi)
has been proved with convergent full series. For a fixed x=2a in{5/2,6}, all same-parity i^l are i^n(-1)^((l-n)/2). Hence the spherical-Neumann part of the upper l>=n series has the SAME sign if y_l(x)<0 there. The j_l part is the perpendicular real component, so it cannot cancel that Neumann component. No independent radial phase is introduced.

A finite exact rational sin/cos check at x=5/2 and6 can establish a starting index L (suggest L=40, not predetermined proof) for which y_L,y_(L+1)<0 and max_(0<=l<=L)|y_l|<=|y_L|, with successive magnitude ratios >=1. Recurrence
y_(l+1)=(2l+1)y_l/x-y_(l-1)
then propagates negativity and, for sufficiently large l,
|y_(l+1)|/|y_l| >= (2l+1)/(2x)
provided the previous ratio is at least1 and (2l+1)/(2x)>=1. All are exact inequalities at the same TWO fixed arguments, not geometry scans.
This proves monotonic high magnitude and an explicit factorial high-tail lower bound. To use both parities choose verified consecutive starts and check low maxima exactly.

For n beyond that certified start, the lower-block contribution is at most t_n max_(l<n,same parity)|y_l|, so the Neumann part gives at least
|y_n| - t_n max_(l<n)|y_l|
and in particular >=(1-t_n)|y_n| when the verified magnitude maximum is <=|y_n|. Therefore
|H_n(a)| >= 2(1-t_n)|y_n(2a)|/(1+t_n).
Use the sharper two-ratio bound if needed, but the displayed crude bound already suffices for n>=40.
The actual normalized incident coefficient satisfies |I_n(a)|<=sqrt2, so
|F_jn|=8pi |I_n(a)/H_n(a)|
 <=4pi sqrt2 (1+t_n)/[(1-t_n)|y_n(2a)|].
This is the T034 project farfield convention; confirm factors before adoption.

Since t_n decreases and the y ratio grows, the high-n sum of |F_jn|^2 admits an explicit geometric/factorial majorant beginning at a single verified index. This is an ACTUAL response high-n tail if all preceding assumptions and inequalities hold. To obtain an ordinary Legendre output tail still pay the actual angular-basis transform and the finite low-n angular tails, as well as coefficient/radial interval errors. A high-n spheroidal response tail by itself is not the ordinary epsilon_j,N certificate.

No evaluations or finite-check outputs are supplied in this note. The first unpaid arrow is exact outgoing series convergence/ODE/branch normalization, followed by the indicated finite exact Neumann checks and finite low modes. If adopted, bind these steps and certify; otherwise preserve as rejected/unpaid exploration. It does not use the sphere growth theorem or any free density.
