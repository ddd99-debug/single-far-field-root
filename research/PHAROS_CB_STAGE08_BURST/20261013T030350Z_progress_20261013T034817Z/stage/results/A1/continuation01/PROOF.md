# A1 continuation01: full signed spectral comparison of the actual source

Working author candidate only, not a verified fact; no native submission.
The old A1 body is preserved. The explicit current human quota override
and LIVE_STAGE.json have been read; the former wallclock stop is cancelled.

Fix the original strictly nested smooth pair and notation of A1/A2:
Omega=D_+ minus closure(D_-), u=U_-|Omega, p=exp(ik d.x),
Jz=p^2 conjugate(z), L=k^2-A for the complete Dirichlet Laplacian A.
Let (phi_j,lambda_j) be its entire real orthonormal eigenbasis and
write b_j=(phi_j,Ju), delta_j=lambda_j-k^2. All multiplicities remain.
The actual source is

    f=LJu=4ik p^2 conjugate((partial_d-ik)u)
      =-4ik p^2 conjugate((partial_d-ik)S_-q_-).

With N=||u||^2 and X=||partial_d u||^2, accepted 4cd51a75ed22d09d
gives the complete moments (their proofs are being reread):

    sum_j |b_j|^2=N,
    sum_j delta_j |b_j|^2=4k^2 N,
    sum_j delta_j^2 |b_j|^2=16k^2(X+k^2 N).

Here f_j=-delta_j b_j, with f_j=0 on the ENTIRE zero block.
The first new comparison to check retains the negative block explicitly.
Put E_-=sum_(delta<0) (-delta)|b|^2 and
K_-=sum_(delta<0) delta^2|b|^2. Then Cauchy--Schwarz on the
positive block predicts the actual-source coefficient bound

    sum_(delta>0) |b_j|^2
      >= (4k^2 N+E_-)^2 / (16k^2(X+k^2 N)-K_-)
      >= k^2 N^2/(X+k^2 N) >= N/2.

This is an aggregate of the actual source-selected coefficients
|f_j|^2/delta_j^2; it is not an arbitrary-density or nonresonance input.
The denominator and sharpness/equality issues, and its relation to A2's
complete real Green commutator, are the next derivation steps.
