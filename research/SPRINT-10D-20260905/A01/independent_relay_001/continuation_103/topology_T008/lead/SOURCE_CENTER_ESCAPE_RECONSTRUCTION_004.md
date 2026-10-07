# Lead reconstruction: all-real-source-center closure

AUTHOR_RESEARCH. This reconstructs the new root author input at
inputs/c103/ROOT_SOURCE_CENTER_ESCAPE_CLOSURE.md, not an independent verdict.
The first small-center submission01 is preserved unchanged and was not sent
to any reviewer or verifier. The present proposed strengthening keeps the old
u interval and allows any prescribed compact interval 0<v_min<=v<=v_max.

## Exact source asymptotic, including the negative-center sign

Let R=|z|, sigma=sign z, and work on any fixed real spatial compact K.
Taylor expansion of
r/R=sqrt(1+2 sigma y3/R+|y|^2/R^2) gives, in every fixed C^m(K),

 r=R+sigma y3+O(R^-1), r^-1=R^-1+O(R^-2),
 mu=(y3+z)/r=sigma+O(R^-2), P3(mu)=sigma+O(R^-2).

The derivative statements follow by differentiating the smooth Taylor
remainder for arguments in a fixed neighborhood of 1; K and m are fixed.
The exact finite-order formula is
j3(r)=cos r/r-6sin r/r^2-15cos r/r^3+15sin r/r^4.
Thus, with the actual full translated regular source and no multipole cut,

 q_z=sigma exp(i chi)/R [A_+ exp(i y3)
                      +A_- exp(-2iz)exp(-i y3)]+O_Cm(K)(R^-2),
 A_+=-(H0(a)+i zeta H3(a))/2,
 A_-=(H0(a)-i zeta H3(a))/2.

For sigma=-1, r=R-y3+O(R^-1) and P3=-1+O(R^-2); multiplying by exp(iR)
gives plus (H0+i zeta H3)/2 on exp(i y3) and minus (H0-i zeta H3)/2 on
exp(2iR-i y3), exactly the common formula. No sign(z) is suppressed.
The error constants are uniform on compact u,v and phase, and for either sign.

Put C=15-6a^2 and D=a^3-15a. Since a=T/(sqrt(pi^2+T)+pi)<5/6, C>0.
H0(a)=-i exp(ia)/a, H3(a)=(D-iC)exp(ia)/a^4, so the only zero of A_- is

 zeta_*=-i H0(a)/H3(a)=-i a^3/(C+iD),
 Im zeta_*=-a^3 C/(C^2+D^2)<0.

Consequently |A_-|>=|H3(a)|v_min/2>0. This is the forced actual backward
coefficient of q_z; it is not an independently adjustable load.

## Normalized full forward-response contradiction for |z| tending to infinity

Suppose complete zero pairs approach the seed graphs and |z_n|=R_n tends
to infinity. Put epsilon_n=1-t_n and L_n=max(t_n,epsilon_n/R_n)>0.
The bounded ratios tau_n=t_n/L_n and eta_n=epsilon_n/(R_n L_n) lie in [0,1]
and have maximum one. Pass to subsequences of both ratios, all compact source
parameters, exp(-2iz_n), and the center sign. The exact sources obey

 g_n/L_n -> f=c_+ p_++c_- p_-

in every fixed C^m spatial compact norm. The error is bounded by
C epsilon_n/(L_n R_n^2)=C eta_n/R_n, hence tends to zero even when L_n does.
If eta_*>0, the uniform A_- bound forces c_-!=0. If eta_*=0, tau_*=1
and c_+=1. Thus the complete limiting incident is nonzero in either case.

The same actual forward CFIE used in the mirror proof is uniformly invertible
near the inner sphere. Apply its full linear response to g_n/L_n. Incident
traces converge on the inner graph and observations converge on the moving
outer graph; actual normals and areas remain in the pulled kernels. Exact
outer zeros imply M0 f=0. In the complete plane expansions, the l=1
coefficient is 3i Delta_1(c_+-c_-), and the l=2 coefficient is -5 Delta_2
(c_++c_-), where Delta_l=i phi_l(b)/H_l(a). Both Delta_1 and Delta_2 are
nonzero. Hence c_+=c_-=0, contradiction. These are necessary coefficients
of the complete trace, not a two-mode model or a finite matching argument.

## Exact bounded-center limit from a finite measure, not a plane L2 density

After the preceding contradiction, any zero sequence approaching the seed
has bounded centers (otherwise take an unbounded subsequence). Extract a
limit (t_*,z_*,u_*,v_*,exp(i chi_*)). The exact limiting incident has complete
round outer mismatch zero. Its axisymmetric Herglotz measure, pushed to
mu in [-1,1], is

 dnu(mu)=(1-t_*) exp(i chi_*-iz_*) exp(iz_* mu)
           [-iH0(a)+zeta_* H3(a)P3(mu)] dmu/2 + t_* delta_1.

Here zeta_* in this paragraph denotes u_*+i v_*, not the exceptional complex
root in the first section. In a final freeze use different symbols to avoid
this clash. For clarity that exceptional root is zeta_bad.
The entire incident expansion is

 g_*(r theta)=sum_(l>=0) (2l+1)i^l j_l(r)P_l(theta3) m_l,
 m_l=integral P_l(mu)dnu(mu).

It converges with all fixed derivatives on spatial compacts by factorial
radial bounds and the finite measure norm. This follows equivalently by
integrating the full plane expansion over azimuth and then mu. Its complete
outer coefficient is (2l+1)i^l Delta_l m_l. The all-degree seed enumeration
therefore implies m_l=0 for every l except 0 and3.

The finite measure with density (m0/2)P0+(7m3/2)P3 has exactly these moments
by Legendre orthogonality. Their difference annihilates every polynomial,+and hence every continuous function by uniform polynomial approximation.
Thus the two measures are equal. To avoid an imported abstract measure
criterion, approximate continuous functions by their Bernstein polynomials
after rescaling [-1,1] to [0,1]; uniform continuity plus the binomial variance
bound gives uniform convergence. Equality of integrals against continuous
functions then identifies the finite measures. In particular the atom at1
has weight t_*=0, since the other terms are absolutely continuous.

The remaining continuous density says exp(i z_* mu)P(mu)=Q(mu), where
P=-iH0(a)+(u_*+i v_*)H3(a)P3 is a nonzero polynomial of degree at most3
and Q has degree at most3. Equality almost everywhere gives equality
everywhere by continuity. Differentiating four times yields
(d/dmu+i z_*)^4 P=0. If real z_*!=0, this operator is invertible on the
finite space of degree-at-most-three polynomials: in the monomial basis it
is triangular with diagonal (i z_*)^4. Contradiction. Therefore z_*=0.

## Return to the real physical parity obstruction

At each exact positive-t state sufficiently near the seed graphs, the full
parity eigenspaces have dimension at most one by the moving-shell compactness
proof. The actual fixed plane at infinity forces the even field to be real
and odd field purely imaginary. This argument is made separately at each
finite z_n and positive t_n, before taking any limit; no uniform 1/t estimate
is used. The limiting t_*=z_*=0 field is
exp(i chi_*)[phi0+(u_*+i v_*)phi3P3]. The inherited phases give sin chi_*=0
and u_* cos chi_*-v_* sin chi_*=0, contradicting u_*>=2/25.

Thus a sufficiently small graph neighborhood contains no complete positive-t
zero state in the specified mirror class for ANY real z. The neighborhood
depends on the prescribed positive compact v interval. No numerical delta,
global geometry-cost estimate, full-class uniqueness, or unrestricted state
extension is obtained. Positive-v compactness matters in the normalized
escape step; source-center compactness has been proved for this contradiction
sequence rather than assumed or obtained from an old inverse.
