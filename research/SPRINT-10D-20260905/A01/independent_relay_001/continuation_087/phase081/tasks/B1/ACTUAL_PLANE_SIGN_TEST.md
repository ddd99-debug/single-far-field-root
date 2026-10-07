# Nonselected saved diagnostic: pointwise covariance-density sign

Status: AUTHOR_RESEARCH. This test was completed and its rational computation executed before the lead instructed B1 not to spend further on local sign countercounts; it is preserved as a nonselected diagnostic. It does not replace the more general sign-changing trace result independently reported by A2. No priority or terminal-progress claim is made.

## Exact statement

At the original fixed k,d, take the actual coefficient-one unit-plane response of D=B_a(0) with a=1/(100k). Let ν=ω on Γ, μ=d·ω and q=∂νU. For a fixed unit e⊥d define the pointwise transverse covariance density

b_e(ω)=(e·ν)e_T·Im(conj(q)∇Γq).

At the two points ω_±=(sqrt(3)/2)e±(1/2)d,

b_e(ω_+)<−10875 k³,
b_e(ω_−)>10875 k³.

The complete infinite partial-wave series is retained. This is an actual unmatched physical geometry diagnostic, not a same-data obstacle pair.

## Proof and full tail

Put z=ka=1/100. The exact sound-soft sphere solution and Wronskian j_l'h_l−j_lh_l'=−i/z² give

q(μ)/k=−i z^-2 Σ_(l≥0)(2l+1)i^l P_l(μ)/h_l(z).

Normalize Q=(z exp(iz)/k)q. Its first two modes are

Q(μ)=1+c1 μ+T(μ),
c1=−3z/(z+i)=3iz/(1−iz).

For real z>0,

|z h_l(z)|²=Σ_(m=0)^l [(l+m)!(2m)!/((l−m)!(m!)²2^(2m))]z^(-2m),

so |h_l(z)|≥(2l−1)!!/z^(l+1). For clarity this identity can be proved without treating it as a black box. The outgoing finite formula makes F_l=z h_l an exponential exp(iz) times a polynomial in z^-1 of degree l with coefficients i^m times real numbers. Hence |F_l|² is an even polynomial in z^-1, with constant coefficient 1. The radial equation F_l''+[1−l(l+1)/z²]F_l=0 implies that R=|F_l|² obeys

R'''+4[1−l(l+1)/z²]R'+4l(l+1)R/z³=0.

Writing R=Σ A_m z^-2m and comparing coefficients gives

A_m=((2m−1)/(2m))(l+m)(l−m+1)A_(m−1), A_0=1.

This yields precisely the positive finite coefficients displayed above, and terminates at m=l. The finite outgoing formula itself follows inductively from h0=−i exp(iz)/z, h1=−exp(iz)(z+i)/z² and h_(l+1)=(2l+1)h_l/z−h_(l−1). This also proves every needed normalization. NIST DLMF 10.49.6, 10.49.17–18 gives the same formulas, with h_l=j_l+i y_l and integer l≥0; its defining context and derivation notes were read and the primary page saved under sources.

Let b_l=(2l+1)z^l/(2l−1)!!. The normalized l-th coefficient has modulus ≤b_l. Since |P_l|≤1 and |P_l'|≤l(l+1)/2 on [-1,1],

|T|≤B:=(5/3)z²/[1−(7/25)z],
|T'|≤C:=5z²/[1−(14/25)z].

Indeed for l≥2, b_(l+1)/b_l≤(7/25)z; the derivative-majorant ratio is at most (14/25)z. These are geometric bounds for the entire tail. The Legendre derivative bound follows from P_l'=(2l−1)P_(l−1)+(2l−5)P_(l−3)+... and |P_m|≤1; summing gives l(l+1)/2. The bound |P_m|≤1 follows, for example, from its elementary Laplace integral over (μ+i sqrt(1−μ²)cos t)^m, whose integrand has modulus at most one.

The term conj(c1 μ)c1 in conj(Q)Q' is real. Since |c1|≤3z and Im c1=3z/(1+z²),

Im(conj(Q)Q')
≥3z/(1+z²)−(1+3z)C−3zB−BC
=249117658/8452115127
>29/1000.

Every inequality and the positive final rational margin are checked in plane_ball_tail_test.py. Therefore Im(conj(q)∂μq)>290k² uniformly. Axisymmetry gives

Im(conj(q)∇Γq)=[Im(conj(q)∂μq)/a](d−μν).

For e⊥d this makes

b_e=−μ(e·ν)² Im(conj(q)∂μq)/a.

Substitute μ=±1/2, (e·ν)²=3/4, a^-1=100k to obtain the stated strict signs and constants.

## Scope and first missing line

The countertest only rejects pointwise nonnegativity of this covariance density as a proposed repair of integrated flux positivity. It does not refute joint pair-specific coercivity and is not an original counterexample. The original physical comparison arrow in PHASE_SENSITIVE_RETURN.md remains open.

Reproduce with the installed interpreter running plane_ball_tail_test.py. The computation is exact Fraction arithmetic against infinite-tail bounds; its finite coefficient audit is only a transcription check and is not used as an all-mode proof.
