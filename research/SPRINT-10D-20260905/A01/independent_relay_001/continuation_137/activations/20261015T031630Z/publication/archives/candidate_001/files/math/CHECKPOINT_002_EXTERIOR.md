# Checkpoint 002 — full outgoing response and paid source threshold

Evidence: AUTHOR_RESEARCH. This extends CHECKPOINT_001 without replacing its two source terms. The coordinator's ROOT_DTN_CHECK_002 was checked; its formulas are rederived here. No review verdict is a premise.

## Exact full-sphere DtN and its signs

For every integer l>=0 let h_l be the outgoing solution of

    h''+2h'/z+[1-l(l+1)/z^2]h=0,
    h_l(z)=(-i)^(l+1) e^(iz)/z sum_(j=0)^l
                    (l+j)!/[j!(l-j)!] (i/(2z))^j.

Substitution checks both the ODE and the finite formula, including its outgoing leading coefficient. Put w=z h_l and S=|w|^2 for real z>0. The polynomial S in z^-1 has only even powers, constant coefficient 1, and satisfies

    S'''+4(1-l(l+1)/z^2)S'+4l(l+1)S/z^3=0.

Writing S=sum c_lj z^-2j and comparing coefficients gives

    c_l,0=1,
    c_l,j+1=(2j+1)(l-j)(l+j+1)c_lj/[2(j+1)],
    c_lj=(2j)!(l+j)!/[2^(2j)(j!)^2(l-j)!]>0.

Thus h_l has no positive real zero. The ODE also gives (z^2 Im(conjugate(h_l)h_l'))'=0; its outgoing leading coefficient gives that constant as 1. Consequently, for mu_l=k h_l'(kR)/h_l(kR),

    -(l+1)/R <= Re mu_l <= -1/R,
    0<Im mu_l=k/[(kR)^2|h_l(kR)|^2]<=k,
    |mu_l|<=(l+1)/R+k.

These are the standard spherical identities catalogued in NIST DLMF 10.49.6, 10.49.17–18 and 10.50.1, now proved in the required integer-degree, real-positive-argument scope. There is no finite angular cutoff. No missing local .tex file is cited.

For S_R-orthonormal harmonics Y_lm, define

    ||g||H^s(S_R)^2=sum_(l,m) [1+l(l+1)/R^2]^s |g_lm|^2.

The full operator Lambda g=sum mu_l g_lm Y_lm is bounded H1/2->H-1/2 with norm at most C_Lambda=1+1/R+k. Its real quadratic form is nonpositive and its imaginary form is strictly positive for every nonzero trace. Each summand's imaginary coefficient is positive even though there is no uniform lower bound over l.

## Reference exterior inverse is finite

Choose a containing sphere S_R centered at the reference center, outside closure D_+^0. Put O_0=B_R minus closure D_-^0 and V={w in H1(O_0):Tr_Gamma-0 w=0}, with the full H1 norm. Denote the exterior weak operator by mathcal B_0, not by the tensor B. Its form is

    a_0(w,v)=integral_O0 (grad w dot grad conjugate(v)-k^2 w conjugate(v))
                      -<Lambda Tr_R w,Tr_R v>.

The surface pairing is linear in the first entry. The fixed trace operator has finite norm C_S:V->H1/2(S_R), obtained on the annular collar by the one-dimensional trace inequality in each spherical harmonic (or Fourier trace inequality in smooth charts).

The bounded form a_0+(k^2+1)(.,.)L2 is coercive with real part at least ||w||H1^2. Lax–Milgram gives its inverse. The inclusion V->L2 is compact, by a smooth-domain extension to a cube and the Fourier tail bound. Thus mathcal B_0 is an isomorphism plus a compact perturbation, Fredholm of index zero.

If mathcal B_0 w=0, the imaginary form says sum Im(mu_l)|w_lm|^2=0, hence the WHOLE outer trace is zero. Its weak outer conormal is Lambda trace=0. Extending w by zero across S_R produces a weak homogeneous Helmholtz solution in a neighborhood of that sphere: Green's formula has neither value nor conormal jump. Interior regularity and the harmonic lift exp(ks)w(x) give real analyticity and continuation. It is zero on a nonempty outer open set and hence on the connected O_0. The kernel is zero, so Fredholm gives invertibility. Therefore

    M_ext=||mathcal B_0^(-1)||_(V'->V)<infinity.

This is a precisely defined fixed reference constant, not a desired plane-separation quantity or a moving shell gap. It is not numerically evaluated.

## The original unit plane supplies a nonzero, full source

F is identity near S_R. Write T_F=J DF^-1 DF^-T. The actual pulled-back TOTAL field w=U_-^F[p] composed with F satisfies

    a_F(w,v)=F_p(v),
    a_F(w,v)=integral_O0 [T_F grad w dot grad conjugate(v)-k^2 Jw conjugate(v)]
                              -<Lambda Tr_Rw,Tr_Rv>,
    F_p(v)=<(partial_R-Lambda)p,Tr_Rv>.

It is the total-field condition partial_R U-Lambda U=(partial_R-Lambda)p, not a homogeneous DtN condition. The outgoing correction is continued with all spherical harmonics. The form is derived by change of variables in the actual Helmholtz equation, independently of any equal-data hypothesis.

The estimates of CHECKPOINT_001 give

    ||mathcal B_F-mathcal B_0||V->V' <= C_ext delta,
    C_ext=26+5k^2.

A convenient explicit load bound is

    L_p=C_S sqrt(4pi R^2) [k+C_Lambda sqrt(1+k^2)],
    ||F_p||V'<=L_p.

Here ||partial_R p||H-1/2<=k sqrt(area S_R), and the intrinsic H1 norm of p is at most sqrt(area S_R (1+k^2)); H1/2 is bounded by H1 in the stated spectral norm. The bound preserves the original amplitude and all angular coefficients. It does not use an unknown scattered field.

If theta=M_ext C_ext delta<1, the Neumann series gives

    ||U_-^F[p] composed with F||L2(Omega0)
       <= ||w||H1(O0) <= A_*(F):=M_ext L_p/(1-theta).

Existence/identification with the physical solution follows by joining its outgoing exterior extension with trace Tr_R(w-p); conormals match by the displayed source equation. Uniqueness follows from imaginary flux and continuation. No interior nonresonance assumption is used.

## Exact physical bridge and positive threshold

If the two actual full far fields were equal, Rellich on the complete outgoing spherical expansion, followed by continuation only in G_+^F, gives U_-^F=U_+^F there. Thus e=U_-^F|OmegaF has zero trace on BOTH walls and belongs to E_F.

With material normals the full shell identity is e=S_+r_e-S_-q_e and 0=S_+r_e-S_-q_e off closure OmegaF. The actual inner-obstacle representation is U_-^F=p-S_-q_e in its fluid and S_-q_e=p inside its material. It follows that g_e=S_+r_e=p in D_-^F, hence throughout connected D_+^F by analyticity. All normals come from the same e. The whole hidden shell is retained.

Conversely, if an arbitrary e in E_F has g_e=p on D_+^F, then p-S_-q_e equals e on the shell, has zero inner trace and is p plus an outgoing field in G_-^F. Exterior uniqueness identifies it with the actual unit-plane field. Thus the response bound applies to any hypothetical source-matching e, not to arbitrary freely scaled shell vectors.

Let C_hat=max(1,C_src), L_hat=max(1,L_p), and choose

    delta_* = min(delta_geom,
                  1/(256 C_ell),
                  1/(2 M_ext C_ext),
                  1/(4 C_hat M_ext L_hat)) >0.

For every admissible F with delta<=delta_*, the regularity absorption and Neumann bound apply. Also

    epsilon_src(F) A_*(F) <= C_src delta (2 M_ext L_p) <=1/2<1.

Hence g_e=p is impossible, and the original two full complex far fields differ. This supplies a positive symbolic threshold, not just continuity at F=id and not a numerical certificate. The remaining local construction is a truly nonconfocal at-least-threefold resonant family with an explicit nonzero t interval satisfying delta<=delta_*.
