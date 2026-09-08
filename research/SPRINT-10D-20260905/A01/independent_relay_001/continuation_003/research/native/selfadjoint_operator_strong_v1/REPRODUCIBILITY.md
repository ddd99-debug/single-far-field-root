# Exact reconstruction instructions

This is a symbolic construction; no executable numerical claim is made.
Choose any real orthonormal frame with third axis d and enumerate
spherical harmonics by degree and a fixed order within each degree.

1. Define epsilon_l=exp(-(l+1)^2) and A_1=-sum epsilon_l*Pi_l.
2. Form f=(I-i*A_1)^(-1)delta_d. Each harmonic coefficient is
   multiplied by 1/(1+i*epsilon_l).
3. On J-real polynomials, use equations(4)--(6) of the density lemma
   with e=0,o=1 to subtract the unique real combination of z_0,i*z_1
   giving lambda=0.
4. Apply that fixed projection to the enumerated J-real harmonic
   basis (real in even degree, i times real in odd degree). Perform
   exact real Gram--Schmidt, discarding zero residuals. This defines
   phi_1,phi_2,...; it is not a finite truncation prescription.
5. Keep ambient polynomial representatives. For
   phi_n(z)=sum c_(n,gamma)z^gamma, set
   C_n=1+sum |c_(n,gamma)|n^|gamma| and
   beta_n=2^(-n-2)/C_n^2. Define B phi_n=-beta_n phi_n.
6. Set A_2=A_1+B and R_j=(I-i*A_j)^(-1), then
   S_j=(I+i*A_j)R_j and F_j=(2/alpha)A_j R_j.

Convergence checks are explicit: the base kernel has Gaussian
harmonic weights and |P_l(s)|<=(2M+1)^l on |s|<=M; the nth B-kernel
term on any coordinate polydisc of radius r is at most 2^(-n-2)
once n>=r; ||A_2||<=exp(-1)+1/8<1 ensures the H resolvent series.
The formula AR=A+i*ARA supplies an entire kernel for F, with the
norm bound on its bilinear representation stated in blueprint.md.

The exact proof of the distributional kernel uses density in the
smooth topology. A finite matrix approximation cannot establish
that result and is neither requested nor substituted here.
All source inputs, formulas and scope distinctions are preserved;
the parent controls the independent native verification.
