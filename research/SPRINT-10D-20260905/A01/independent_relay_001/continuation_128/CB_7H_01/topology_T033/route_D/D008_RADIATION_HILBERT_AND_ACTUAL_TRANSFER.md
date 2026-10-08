# D008 — imaginary radiation form and exact paired scalar return: proposed follow-through
AUTHOR_RESEARCH. D2_001 and D2_002 FULL read by M; no independent acceptance inherited. All formulas use their weighted l²X/Y spaces and y_i=-r_i d-b_i xi.

## 1. A possible improvement over the elementary sqrt(B_N) farfield bound
For the full outgoing Green single layer and its whole farfield Q_j,
  Im [A_j v,v]=c_rad ||Q_j v||², c_rad=k/(16pi²).
This follows from the distributional surface source, bilinear/ sesquilinear Green flux and zero trace on the old D_j. The source energy pairing is sum b_i int (K tau)_i conjugate(tau_i), exactly [A v,v] after weighted rephasing. No old-wall source is lost.

The HERMITIAN imaginary part of the leading reciprocal long-range kernel is
 sqrt(b_i b_l)/(4pi h(i-l)) [s_i(xi)c_l(eta)-c_i(xi)s_l(eta)]
for i!=l. Here c_i=cos(kb_i xi.d), s_i=sin(kb_i xi.d).
The discrete Hilbert matrix H_il=1/(i-l) has l² norm<=pi, uniformly over finite compressions: its Abel Fourier multiplier is 2i sum rho^n sin(nt)/n, bounded in magnitude by pi, with finite-vector limit. Applying this to the cosine/sine profile sequences bounds Im L uniformly in N. The full complex summable remainder E and old-background block B_j already have N-uniform bounds; Im S_ai has an O(a_*) X->Y bound from sin(ar)/r and the same kernel-to-trace argument. Therefore the radiation identity appears to give an N-independent ||Q_j||_(l²X->L²) bound, improving D2_002(4.2)'s crude sqrt(B_N) estimate. This is being independently tested by D2; no count-uniform HIGH angular norm is inferred.

## 2. Exact source return, with true radial phase retained
For the difference of the two actual auxiliary responses at y_i=-r_i d-b_i eta, the complete far expansion and reciprocity give
 U1(y_i;-theta)-U2(y_i;-theta)
 =exp(ikr_i)exp(ikb_i eta.d) F(theta)/(4pi r_i)
       +O_L²theta,C¹eta(r_i^-2),
uniform for0<b_i<=b_* and both fixed backgrounds. The incident planes cancel. The remainder uses full actual two-incidence families; its constant need not be controlled by ||F||. Radial phase correction and observed direction shift are O(b_i/r_i); all source-domain evaluations are true fluid.

Set
 t_N=exp(ikR)/(4pi) sum_i [sqrt(b_i)/r_i]
                         int exp(ikb_i eta.d) v_2,i(eta)dS_eta.
Then
  (Q1-Q2)v2=t_N F+E_N,
  ||E_N||_L² <= C sqrt(sum_i b_i/r_i^4) ||v2||_l²X.
This is an ACTUAL scalar extracted from the FULL solved densities, not an assigned control or isolated charge sum.

Together with the exact two-background identity,
  F_N=(1-t_N)F-Q1(v1-v2)-E_N.
For D007 radii b_i=m r_i/N, D2's actual weighted difference bound tends to zero. If section1's uniform Q bound closes, its corresponding whole output tends to zero as well. Also
 B_N sum_i b_i/r_i^4
 <=m²[R+h(N+1)/2]/N * sum_i r_i^-3
 <=m²[R+h(N+1)/2]/(2Nh R²).
Thus the last error has an N-uniform O(m/R) bound (plus a smaller source term), NOT an automatically small relative-to-F bound. This reduces the attempted complete contraction to a precisely defined actual transfer coefficient t_N and current source error.

## 3. First truly unpaid source question
Uniform inverse does not set t_N=m. The isolated-density residual grows beta logN; treating t_N as the formal positive sum is false. A useful contraction needs actual control of |1-t_N| and the displayed complete error relative to ||F||, plus distinct connected geometry. Neither t_N->1 nor a positive lower bound on Re t_N has been proved. A heuristic monopole picture is not a substitute; no asymptotic coefficient sign is asserted here.

If the only outcome is attenuation with support tending to infinity or roots shrinking, that remains old-type nonterminal approximation. Common exposed added walls are not an exact distinctCB endpoint. This file supplies a concrete source test and a candidate output improvement, not a state increment or a review submission.

