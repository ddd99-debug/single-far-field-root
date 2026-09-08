# Canonical first-order dependency audit

RH_MODE: AUDIT_RH. Allowed history: supplied proof and local verification tooling only. No prior verdict is a premise.

The finite certificate replay exited with code 0 and produced PASS at 768-bit Arb/Acb precision. Both 64-by-64 inverse blocks have 64 row enclosures below 1000. The exact rational tail threshold and required exponential inequalities pass. Source and raw execution log are retained beside the fresh certificate.

Independent reconstruction found no mathematical errors or gaps in the canonical algebra, complete tail inverse, A1 upgrade, pole regularity and outgoing-series identification. The external Kirsch/DLMF reference checks and final aggregate verdict belong to the root verifier.

## COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §1

- The two certified brackets isolate simple roots. Their identification as the first two positive j1 zeros is independently justified by the supplied interval/monotonicity argument in SECOND_ORDER_RANGE_AUDIT §3.
- The Herglotz normalization follows from differentiating the spherical plane-wave integral: integral omega_j exp(i x.omega)=4pi i j1(r)theta_j.
- U0 vanishes on each complete sphere and its scattered part is identically zero.

## COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §2

- The fixed-angle radial derivative gives W_R=-kappa_R Psi f_R, with incident derivative p-U0 for the stated interpolating path.
- Constructing Wp=p+V and subtracting U0 preserves both root-sphere traces; no additive/interpolating incident convention is conflated.
- Physical differentiability is supported separately by the supplied fixed-domain and topology addenda; external Kirsch reference checking is reserved to the root reference lane.

## COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §3

- Q_l e^(2i phi)=Psi^2 P_l'' is smooth at the poles.
- The Legendre triangular identity and its top coefficient agree with differentiation/telescoping.
- Inner trace phase condition gives X=conjugate(BY)-p(a). Conjugating the outer condition yields exactly (B diag(tau)-diag(conjugate(tau)) B)Y=d(b)-diag(conjugate(tau))d(a).

## COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §4

- Expanding L_(j-2)-L_j with Y_j=S_j-S_(j+2) yields diagonal e_j+d_j delta_j+d_(j-2)delta_(j-2), lower -d_(j-2)delta_(j-2), upper -(1+d_j)delta_j, with the forcing sign as displayed.
- The low terms S0,S1 vanish with d0=d1=0. Recovering every original row additionally requires L_j->0, proved later rather than assumed.
- The finite/tail proofs cover e_j!=0 for every j>=2.

## COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §5

- The positive Hankel coefficient backward ratio yields the stated upper/lower modulus estimates; the beta integral yields |j_l(r)|<=r^l/E_l.
- For j>=128 the transfer ratio is <3/4; the lower transfer bound and exp(-25/127)>4/5 give |e_j|>q^(j-1)/5.
- The delta_j bound gives |delta_j/e_j|<40q^2 H_j<15H_j and |delta_(j-2)/e_j|<40H_(j-2).
- The row sum estimate is at most 15(1+j/2)H_j+20(j-2)H_(j-2)<=30jH_(j-2); its monotone tail follows from the exact neighboring H ratio.

## COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §6 and certify_complex_dipole.py

- Read and independently transcribed the supplied certificate source without changing its formulas. Replayed using the user-permitted installed interpreter, at ctx.prec=768, exit code 0 and fresh status PASS.
- Both parity matrices are exactly 64x64 principal blocks of the written H. Acb inverse enclosures give 64 row bounds per block strictly below 1000 over the complete root balls.
- The omitted finite-to-tail entries in rows128,129 are below 30*130*H128, as are all rows j>=130; the certificate checks the exact rational threshold <10^-200.
- H0 is boundedly invertible on ell-infinity and the norm product <10^-197<1/2 supplies the actual infinite Neumann inverse. No finite spectrum or small residual is substituted for this bridge.

## COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §7; canonical A1 strengthening in curved quadratic proof §2

- R_j=(-i)^j[j_j(b)-conjugate(tau_j)j_j(a)]/2 and the denominator lower bound imply |q_j|<=C16^j/(2j-3)!!; finite exceptional entries are finite.
- The bounded solution obeys |S_j|<=|q_j|+30jH_(j-2)||S||infinity, and both terms have A1 decay after geometric constants change: (2j-3)!!>=(j-1)! and H_(j-2) has two factorial denominators.
- Y_j=S_j-S_(j+2), polynomial factors in BY, the triangular parity tail and the incident coefficients all preserve A1. This proves the stronger required |X_j|+|Y_j|<=CA^j/j!, not merely supergeometric decay.
- Fixed Legendre derivatives and transfer factors cost geometric and polynomial factors; consequently K_a,K_b are entire of finite exponential type. All fixed spatial derivative series converge on every compact real exterior collar.
- Absolute decay gives L_j->0 and recovers the two low rows. The spherical outgoing Dirichlet extension identifies the complete modal series as radiating without a nonuniform infinity interchange.

## COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §§8–11

- The trace identity Wp=(theta_x^2+theta_y^2)conjugate K+Psi^2 K=2Psi Re(Psi K) holds globally on the real sphere.
- The recovered f=-2Re(Psi K)/kappa is real analytic, real-valued and zero at both poles; no division by Psi is used.
- For small real parameter the two bounded radial speeds preserve positivity and nesting. The common outgoing derivative has the correct incident p-U0 and complete boundary traces.
- All asserted conclusions remain first-order/local; continuation to epsilon1 and physical nonzero-parameter equality are explicitly absent.

## Reproduction and evidence boundary

Run the supplied `certify_complex_dipole.py` using `C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`, with `--output` pointing to a fresh file. No installation, source replacement, branch change or external dispatcher was used. The source was transcribed directly from the user-supplied code block; no claim of filesystem identity with an unavailable frozen source is made. Fresh root enclosures and first/last row enclosures agree with the supplied certificate values inspected. Acceptance of the infinite problem uses the written analytic bounds as independently reconstructed above, not PASS alone.

The main theorem, countermodels and original physical Goal are outside this bounded certificate audit. No original physical conclusion is promoted here.

