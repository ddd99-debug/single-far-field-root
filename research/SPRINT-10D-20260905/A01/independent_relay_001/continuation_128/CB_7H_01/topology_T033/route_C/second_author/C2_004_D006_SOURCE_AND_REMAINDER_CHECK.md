# C2-004 — immediate independent D006 source and remainder check

AUTHOR_RESEARCH; no nonauthor/audit status is claimed. D006 was read FULL.

## Source correlation passes at the stated actual pair

With A_j(theta)=F_j(theta;d), F=A_1-A_2, x=-rd, reciprocity gives
F_j(-d;-theta)=F_j(theta;d), with no conjugation. Therefore the actual outgoing far field of Z1-Z2 at -d is exactly int bar(F)F=||F||_2^2. Since F is an actual smooth far field, its full Herglotz-plus-scattered Z1 is O(1/r) on this ray. The identity
U1Z1-U2Z2=U2(Z1-Z2)+(U1-U2)Z1
therefore gives D6.1 with the displayed positive constant. This uses only genuine common exterior.

## Concrete repair: D6.2 is an L2/C0 expansion as written, not C^m uniformly

Let W(r)=U1(-rd)-U2(-rd), gamma=theta.d. The two auxiliary scattered fields t_j(theta)=U_j(-rd;-theta)-exp(ikr gamma) obey

 t1-t2=exp(ikr)F(theta)/(4pi r)+O_Cm(r^-2),
 t_j=O_Cm(r^-1).

Those auxiliary statements hold for every fixed m. But the scalar radial remainder
q(r)=W(r)-exp(ikr)F(-d)/(4pi r)=O(r^-2)
is multiplied by exp(ikr gamma) in the PRODUCT difference. Its C^m norm is only O(r^(m-2)) in general, because angular derivatives hit the incident plane. Thus the bare product O_Cm(r^-2) in D006 is unsupported for m>=1. The L2 and C0 versions remain correct.

An exact useful repair is to KEEP the actual radial coefficient

 b(r)=4pi r exp(-ikr)W(r)=F(-d)+O(1/r).

For the full actual derivative difference one then has

 g1_(-rd)-g2_(-rd) = -(1/r)[F(theta)+b(r)exp(ikr(1+theta.d))]+E_r(theta),
 ||E_r||_Cm<=C_m/r^2

for every fixed m. Indeed expand products as
exp(-ikr)(t1-t2)+W exp(ikr gamma)+s2(t1-t2)+W t1,
with s2=U2(-rd)-exp(-ikr). The last two terms and the auxiliary far-field remainder have genuine C^m order r^-2. No derivative falls on a discarded plane factor. Replacing b(r) by F(-d) returns only the C0/L2 order r^-2, or the safe C^m order r^(m-2).

## Independent hostile bound for M's positive averaging

For positive derivative coefficients rho_j at backward radii r_j, set
 S=sum rho_j/r_j>0, w_j=(rho_j/r_j)/S, P(theta)=sum w_j exp(ik r_j(1+theta.d)).
Then P(-d)=1 EXACTLY. Thus the leading parasite F(-d)P cannot approach zero in C0, or any norm controlling this evaluation, when F(-d)!=0.

If r_j<=R and a=min(1,1/sqrt(kR)), then on the BACKWARD chordal cap |theta+d|<=a,
 k r_j(1+theta.d)=k r_j|theta+d|^2/2<=1/2.
Hence Re P>=7/8 and

 ||P||_2 >= (7/8)sqrt(pi)*min(1,1/sqrt(kR)).

With r_j>=R_min, the complete normalized derivative satisfies

 ||sum rho_j(g1-g2)/S + F||_2
 >= |F(-d)|(7/8)sqrt(pi)*min(1,1/sqrt(kR)) - C/R_min.

The error comes from the ACTUAL fixed-pair remainders and b(r)-F(-d), after summing positive weights; it is not a many-body remainder. For radii in a fixed-ratio interval [R_min,K R_min] and F(-d)!=0, the unavoidable leading parasite has order at least R_min^-1/2, while the normalized one-point expansion error is O(R_min^-1). At theta=-d the normalized mismatch tends to -F(-d), not zero. If F(-d)=0 these lower bounds are vacuous and the leading parasite disappears; this special case is not presumed available.

This is a lower-bound/strong-norm test, complementary to M's planned averaging upper estimate and complete interactions. It does not refute L2 averaging, produce a root, or pay distinct CB attachments. All errors are fixed-pair, not uniform as F tends to zero.
