# Interlude. Full outer-sphere radiation and ordinary real-domain facts

For completeness the spherical outgoing radial function used in the exact outer condition is
 H_l(z)=(-i)^(l+1)e^(iz)/z sum_(m=0)^l [(l+m)!/(m!(l-m)!)] i^m/(2z)^m.
The formula follows from H_0=-i e^(iz)/z and the recurrence H_(l+1)=(2l+1)H_l/z-H_(l-1), or by direct substitution of each power in the radial ODE. On positive real z the ODE has real coefficients and implies that z^2 Im(conj(H_l)H_l') is constant. The outgoing leading term at infinity makes this constant exactly one. Consequently H_l has no positive real zero and
 Im[k H_l'(kR)/H_l(kR)]=1/(k R^2 |H_l(kR)|^2)>0.

Here is an all-degree justification of the principal estimate used in the real variational form. For l>=1 reverse the finite polynomial:
 H_l(z)=-i(2l-1)!! z^(-l-1) Z_l(z),
 Z_l(z)=e^(iz)sum_(j=0)^l alpha_(l,j)(-iz)^j/j!,
 alpha_(l,j)=product_(q=0)^(j-1)2(l-q)/(2l-q).
Extend alpha_(l,j)=0 for j>l. For j<=l, every factor lies in [0,1] and
 0<=l(1-alpha_(l,j))<=sum_(q<j)q<=j^2;
for j>l the same bound holds because l<j. Thus
 |l(Z_l(z)-1)|<=e^|z| sum_(j>=0)j^2 |z|^j/j!
uniformly on every complex disk. Cauchy's formula on a slightly larger disk gives Z_l'=O(1/l) as well. Therefore, uniformly on compact positive radial intervals,
 H_l'/H_l=-(l+1)/z+O(1/l).
Finitely many lower degrees use the preceding exact nonvanishing. Hence the full spherical T_R has eigenvalues -(l+1)/R+O((l+1)^-1), independently of m. It is a bounded H^(1/2)->H^(-1/2) operator. The remainder relative to -(N+1)/R is compact between those trace scales by its diagonal tail. No angular or resonance mode is suppressed.

Given H^(1/2) data on S_R, the series with radial factors H_l(kr)/H_l(kR) reconstructs the complete outgoing exterior. On every compact R<r<=R_1 the large-degree ratios decay exponentially in l; derivatives add polynomial factors, so the series is smooth away from S_R and has the prescribed weak trace. Near the sphere, integrating that exponential in r gives the H1 norm controlled by the H^(1/2) coefficient norm. On a larger sphere its trace is smooth. The reversed finite polynomial gives a uniform radiation majorant beyond that larger sphere, and dominated convergence of the smooth harmonic series proves the Sommerfeld condition and the full far-field expansion. Thus the exact sphere operator glues an actual outgoing exterior, not an artificial boundary condition.

The ordinary trace/lifting bounds on other smooth boundaries are obtained in boundary coordinates from exp(-t sqrt(1+|xi|^2)) and a finite partition of unity. Fourier tails and the finite chart cover give compact H1->L2 on a bounded smooth domain. For homogeneous Helmholtz solutions, local regular solid-wave expansions, or successive interior derivative estimates and Taylor expansion, give unique continuation along overlapping connected fluid balls. The variational argument below applies these real-domain facts at fixed k and on the whole connected exterior. It assumes no analytic rotation of the exterior and no interior Dirichlet spectral gap.


## Completion notes for draft004

The reverse metric constant used for the physical lifting is E_geom^2=max(2,sup[2|alpha|^2+2|beta|^2+e^(2s)J]) on its real lifting collar; it follows from the exact energy identity by |x-y|^2<=2|x|^2+2|y|^2. This definition was missing from the assembled draft003 cross-reference and is supplied explicitly in draft004. No estimate or historical file is overwritten.

Write D_s for the bounded material whose complete boundary is X_(e^s). Each exterior is connected by the stated geometry hypothesis. The family ordinary inverse constants are separate from F_A and F_B when a uniform family assertion is made.
