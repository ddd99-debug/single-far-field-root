# B002 — actual two-width commutator and range test

AUTHOR_RESEARCH; complete auxiliary derivation, not a new actual-source gain or inverse region. Same actual F and S_b as B001. The lead's chord-sign repair has been read: t_b^2 F=-R'_ch+L(h_ch-h_rho). No chord is used in this argument.

## Precise hypotheses and read dependencies

Read C105 PROOF Parts I, III.1–7, IV.1–3 and V in full at inputs/c108/C105/PROOF.md. Use their actual full operator bound U1/U11, exact normalization T1, and equality of the SAME coefficient equations across widths. C095 infinite_inverse.tex was read in full; no verdict is a premise. This is conditional on that old analytic neighborhood, not an independent acceptance of it.

Choose eta>0 so sigma-eta>0 and the SAME S_b satisfies the old operator/normal/source hypotheses at both matching pairs (sigma-eta,H-eta) and (sigma+eta,H+eta). H=sigma+log(1/Q_b). This spends a real retained geometry-width reserve eta. No geometry at H+eta is inferred from a bound only at H. If this reserve is not available for the selected output H, choose a smaller fixed H; this is a restriction of the old domain.

Let Acal=[T V_Q;L_low q_Q]. In raw coefficients it is independent of width. The phase, actual normals, both deformed Q high columns and low rows, and current D_n(Q_b,u) remain. Let U_sigma act on high index n by e^(sigma n)(n+1)^(-1/4), and act as identity on the two controls. Output low coordinates also receive identity. Work in the Hilbert product l2 plus C2; any old sum-product inverse bound must be converted to this norm before assigning constants below.

Write A=U_sigma Acal U_sigma^-1. Let nu be the diagonal frequency n on the high coordinates and 0 on both low/control coordinates. Its frequency-zero multiplicity is three. For |s|=eta, the SAME raw matrix has representative

    A_s=e^(s nu) A e^(-s nu).

By the read old estimates suppose ||A_s||<=M_+/- and ||A_s^-1||<=B_+/-. These are actual endpoint-width bounds; they are not inherited polynomial-order constants. Width compatibility in C105 IV.3 identifies the inverses as the same coefficient matrix.

## Full-tail commutator bounds

Put M=max(M_+,M_-), B=max(B_+,B_-). For any coordinates i,j, their matrix entries satisfy

    |A_ij|<=M exp(-eta |nu_i-nu_j|),
    |(A^-1)_ij|<=B exp(-eta |nu_i-nu_j|).            (B2.1)

Proof: use the individual matrix-entry bound by the operator norm at +eta when nu_i>=nu_j and at -eta otherwise. For inverses use equality across widths first; one cannot apply this argument to unrelated inverses on unrelated coefficient equations.

For r>=0 define the explicit convergent full-tail sum

    S_r(eta)=sum_(d in Z) |d|^r exp(-eta |d|),

where 0^0=1. Multiplicity at most three and row/column Schur estimates give

    ||ad_nu^r A||<=3 M S_r(eta),
    ||ad_nu^r(A^-1)||<=3 B S_r(eta).                (B2.2)

For r=0 the original base norm may replace this coarse bound. All entries, including low-to-high, high-to-low, BOTH Q columns and every tail entry, are in these sums. No finite cutoff is invoked. Each S_r grows at the expected inverse-width scale; it is not a constant independent of eta.

## Domain and actual strong range, not a formal commutation

Let W=1+nu. To justify polynomial domains, set U(s)=exp(i s nu). The entries and B2.1 imply that U(s)A^-1U(-s) is r-times norm differentiable: its differentiated series is controlled in row/column norm by S_r, and its Taylor remainder by S_(r+1). For a vector y in Dom(W^r), differentiate

    U(s)A^-1 y=[U(s)A^-1U(-s)]U(s)y.

The right side has r strong derivatives. The elementary spectral characterization of Dom(nu^r) follows coefficientwise from the l2 norm of difference quotients (Fatou for necessity, dominated convergence for sufficiency). Thus A^-1 y belongs to Dom(W^r), and differentiation gives

    W^r A^-1 y
       =sum_(j=0)^r binom(r,j) ad_nu^j(A^-1) W^(r-j)y.  (B2.3)

This proves the actual range statement and not just an estimate on a hypothetical strong solution. In particular

    ||W^r A^-1 y||
       <=B0 ||W^r y||
         +3B sum_(j=1)^r binom(r,j) S_j(eta)||W^(r-j)y||. (B2.4)

B0 is the independently converted weak inverse bound at sigma. Strong surjectivity follows because A and its inverse both preserve Dom(W^r); the coefficient identities give inverse relations there. The low coordinates have W=1, so their feedback is present in B2.3, not omitted by assigning controls infinite smoothness after solving a different high system.

Equivalently, ad_nu(A^-1)=-A^-1(ad_nu A)A^-1. The complete higher product-rule recursion supplies another valid constant. Neither route permits use of B0 alone as the strong inverse norm.

## Substitution of the same actual F and why this is not the requested gain

For y=U_sigma Red_b(F), B2.3/4 are applied to THIS correlated reduced load, with F=-Rhat_B+E Rhat_A before any norm. Both actual Q returns and both current low rows are already part of A^-1. The separate outer recovery and normal multipliers also have two-width matrix bounds, by C105 U8/U12 and the exact current recovery formula. The same proof therefore controls their polynomial moments, with their OWN endpoint norms and commutators. The weighted constant is recovered from the actual physical load, never from a split trace.

However, bounding ||W^j y|| by the available wider-width norm gives

    ||W^j y||<=sup_n (n+1)^j exp(-eta n) ||y||_(sigma+eta).

The resulting constants spend powers of eta and the old complete inverse/forward/source norms. No signed actual-source gain is obtained. Since the old inverse is already available at sigma+eta, directly solving there and restricting its output gives a simpler bound of the same kind. The commutator lifting does NOT enlarge the old domain, remove width reserve, or improve the actual source correlation. It is a valid auxiliary range mechanism but fails as an improved actual-F certificate under the available substitutions.

## Rejection and alternative

Reject only: 'the weak inverse lifts with its same constant' and 'this two-width argument supplies a new protected range.' No physical noninvertibility or actual-F impossibility follows. Do not continue refining this abstract inverse bound. The substantive alternative is to estimate the COMPLETE Laurent reconstruction directly from the unchanged actual weak response, using exact Legendre-to-Fourier coefficients rather than a new inverse or a finite core. That calculation is B003.

Reproduction: form the exact old normalized matrix, identify its two endpoint weights, prove B2.1 entrywise, apply the displayed full sums and the unitary-difference-quotient domain argument. No numerical matrix construction, scattering solve, new search, verifier request, or model test was used.
