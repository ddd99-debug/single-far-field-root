# Public exposed review — R1 continuation03

AUTHOR ADVICE ONLY, not native verification. Review target is the fixed
E2/PROOF_MAIN_FREEZE_0440.md Sections 15–16, plus MAIN08 and H1
continuation01's complete-source comparison. No sibling write or submission.

## Immediate sign and scope report

No carrying sign error found in the reviewed E2 15.1–16.10 or MAIN08
M8.1–M8.5. The material-outward bilinear force is

    integral_Gamma nu q^2 = -2 i k F(-d) d.

The quadrature matrices Q_+ and Q_- are positive definite for each
fixed actual field; this uses genuine open wall patches and the actual
plane/Cauchy obstruction, not a uniform-over-geometries constant.

The scope distinctions are essential:

1. E2's unweighted angular-coefficient map to Dirichlet H^-1 is compact.
   Its angular L2 Gram inverse cannot be transferred in that norm.
2. E2's layer volume source converges globally to -mu, where
   mu=q delta_Gamma- - r delta_Gamma+. Only its restriction to the
   Dirichlet dual tends to zero. Bulk volume source tends globally to
   +mu; every finite-regulator bulk conormal is zero.
3. H1 filled recovery cancels the nonradiating DIFFERENCE while leaving
   a common source B with <B,p>=F(d). Its weighted O(epsilon) recovery
   does not imply H1-small bulk states or source-free exterior tests.
4. Neither MAIN08's lower translation cost nor E2's radial positive
   Gram supplies the missing upper bound on the same complete source.

## A stronger high-mode statement derived in this continuation

Let a_m=m^2-1, m odd, |m|>=3, F_m=rho exp(i m theta),
f_m=rho|alpha|^2 exp(i m theta), E2=integral rho^2|alpha|^2 and
M2=integral rho^2. The already checked complete-current Haar law gives

    Q(F_m,F_n)=a_m E2 delta_mn.

For every finite coefficient array b, put v=sum b_m F_m/a_m.
Then Lv=-sum b_m f_m, Q(v,v)=E2 sum |b_m|^2/a_m and

    ||grad v||_2^2 <= (E2+k^2 M2/2) sum |b_m|^2/a_m.

The gradient-dual inequality therefore yields the genuine bound

    ||sum b_m f_m||_(H^-1(Omega))
      >= E2/sqrt(E2+k^2 M2/2) * (sum |b_m|^2/a_m)^(1/2).

There is a matching upper bound proved in PROOF.md. Thus the correct
weighted source synthesis is bounded below; only the UNWEIGHTED
transfer fails. This sharpens the domain-loss diagnosis, without a
new physical field or a global uniqueness conclusion. Full proof and
ambient-source extension are being written in the same directory.

## Further source-domain consequence (same continuation)

The weighted lower bound has a nonformal use. Its weighted coefficient
completion has CLOSED image Y in Dirichlet H^-1. The bounded E2 source
f_sep=w psi is outside Y, hence dist_(H^-1)(f_sep,Y)>0 for this fixed
pair. This does not follow just by transferring the earlier L2(w) gap.

Proof mechanism: if f_sep=T b in the weighted completion, test against
EVERY F_n=rho exp(i n theta), n any integer. The Haar law recovers

    <f_sep,F_n>=E2 b_n for n in I, and 0 for n outside I.

The phase pushforward of rho w psi is dominated by
||psi||_infinity E2 dtheta/(2pi). Thus these recovered coefficients are
the Fourier coefficients of a bounded circle function P. In particular
b is actually unweighted ell2, so its source is the ordinary L1 density
w P(theta). Consequently psi=P(theta) in L2(w), contradicting the
already proved nonzero psi perpendicular to ALL phase functions.

This verifies a positive gap after the source-domain change while
retaining its full norm loss. It still supplies no incompatible upper
bound on the complementary original-wall response; that is the first
unpaid original-N implication. A complete proof, constants, and the
corresponding full-space source limit appear in PROOF.md below.
