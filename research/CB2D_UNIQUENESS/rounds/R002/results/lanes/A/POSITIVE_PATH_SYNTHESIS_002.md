# R002 A: bounded synthesis with the N2 palindromic path

RH_MODE=RETHLAS_ONLY. This short author synthesis is an abstract mechanism check, not the principal research result and not physical realization.

Use V and A from `INDEPENDENT_MECHANISM_001.md`, where V^2 is the actual disk scattering matrix, T A T=A, A>=0, ||A||<1, and E=ker_D' A=span{V delta_d,T V delta_d}. Choose a finite Fourier projection P whose restriction to E is injective. Such a P exists because the decreasing finite-dimensional spaces E intersect ker P_N have zero intersection. P is T-invariant. Put R=I-2P, A'=R A R, B_t=exp(-i pi t P), C_t=exp(-it A'), and

    W_t=B_t C_t B_t,    S_t=V W_t V,   0<=t<=1.

The palindrome gives T W_t^* T=W_t and thus T S_t^* T=S_t. The operators are unitary and I plus analytic smoothing. At the endpoints,

    S_0=V^2,
    S_1=V exp(-iA)V,
    S_1 delta_d=S_0 delta_d,
    ker_D'(S_1-S_0)=span{delta_d,T S_0 delta_d}.

Direct differentiation gives

    i W_t^* dot W_t
       =pi P+B_t^* A' B_t+pi B_t^* C_t^* P C_t B_t.

The quadratic form is strictly positive on every nonzero distribution. If it were zero, the first term would give Pg=0, hence B_tg=g and Rg=g. The second would give A'g=0, hence Ag=0. Then g lies in E intersect ker P={0}. Congruence by V preserves this strict positivity for i S_t^* dot S_t. All generators are trace class and their trace norms are uniformly bounded on the compact parameter interval.

This retains the actual disk column, its full source b, all reciprocity, and the exact two-dimensional singular endpoint kernel. It strengthens the earlier N2 abstract path example without changing its physical-realization limitation. No further abstract-axiom extension is pursued here.

The construction follows the full `lanes/N2/POSITIVE_PATH_STRESS.md`, read after the independent initial freeze. Its ingredients and proof are all restated above. The remaining open arrow is still geometry-dependent fixed-atom exclusion, not generator positivity.

Terminal verdict for the assigned exclusion: CHECKPOINT.
