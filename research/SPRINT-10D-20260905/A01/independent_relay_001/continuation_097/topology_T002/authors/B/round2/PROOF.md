# Complete author proof of B2-W

This file proves the scoped physical work identities and strict countertest in STATEMENT.md. It does not prove the original CB/SC target and has not received nonauthor review or a verifier call. The fixed fields are always those of the original coefficient-one p.

## Definitions

Use the physical hypotheses of STATEMENT.md. Put Omega=D2\cl(D1), Gamma_j=boundary D_j, and qj=partial_nu_j Uj. Let Vj be the zero extension of the ACTUAL Uj into its own material and let w=V1-V2. Q is a rotation fixing the origin; it need not preserve either material. On globally defined functions or distributions T denotes pullback by Q, zeta=exp(2pi i/N), P_r=N^-1 sum_j zeta^(-rj)T^j, and mu_r=min_{ell in Z}|r+ell N|. All source pairings below use scalar densities with Euclidean surface measure, linear in the source and conjugate-linear in the test function.

# Lemma 1: correct global source equation for arbitrary actual nested pairs

## statement

Vj and w are in H¹ locally, and

    (Delta+k²)Vj=qj delta_Gamma_j,
    (Delta+k²)w=S:=q1 delta_Gamma1-q2 delta_Gamma2.       (1)

In Omega, w=U1; on Gamma1, w=0; on Gamma2, w=F=U1|Gamma2; and in G2, w=s1-s2 is outgoing. If f1=f2, then w is the compact zero extension of U1|Omega and F=0.

## proof

Smooth boundary regularity for the physical zero-Dirichlet problem gives Uj smooth up to its own wall. Its zero trace allows H¹ extension by zero locally through that wall, by the standard trace-kernel approximation in flattened smooth charts. This construction differs from zero-extending U1|Omega alone: for an unmatched pair that shell-only extension has source q1 delta_Gamma1-q12 delta_Gamma2-div(F nu2 delta_Gamma2), where q12=partial_nu2 U1 on Gamma2 is NOT q2. The zero-extended actual exterior difference contributes (q12-q2)delta_Gamma2+div(F nu2 delta_Gamma2), so these extra terms cancel exactly in V1-V2. SCOPE_RESPONSE.md supplies the two complete distribution formulas. For compactly supported smooth psi, Green's second identity in the true fluid gives

    <(Delta+k²)Vj,psi>
       =-int_boundaryGj (partial_nGj Uj) psi
       =int_Gamma_j qj psi,

since the exterior-domain outward normal at material is -nu_j. All artificial truncation terms vanish because psi is compactly supported. This proves (1); no physical homogeneous solution through solid has been asserted.

Strict nesting means V2=0 throughout Omega and on Gamma1. In G2 both total fields exist and p cancels exactly, proving the claims about w and its traces. If full far fields agree, all-mode Rellich gives s1=s2 in connected G2. Thus F=0 and w vanishes outside cl(D2); it is exactly the compact field used in round1. This last conclusion is NOT available for an arbitrary unmatched pair.

For completeness the Rellich fact used only in this conditional assertion is: an outgoing zero-far-field Helmholtz solution in a connected exterior vanishes there. Projecting outside a large sphere on every spherical harmonic yields only outgoing h_l^(1)(kt) terms; zero far field sets every coefficient to zero, and constant-coefficient analyticity continues zero. The harmonic lift exp(ky)u(x) proves the required interior analyticity. No boundary contact theorem is involved.

# Lemma 2: exact projection and complex work identity

## statement

Let R enclose all material with strict margin and W=P_r w. Then W is H¹ locally, outgoing outside B_R, satisfies (Delta+k²)W=P_rS, and, with v=W|Sigma_R,

    B_r := int_Gamma2 q2 conj(W)-int_Gamma1 q1 conj(W)
         = int_BR (|grad W|²-k²|W|²)-<Lambda_R_out v,v>.  (2)

Every rotated copy of both wall sources remains in P_rS.

## proof

P_r is a finite sum of globally defined rotations, so it commutes with the constant-coefficient Helmholtz operator. No Uj is evaluated inside its material: the global Vj with its exact source has been defined first. Rotating a source gives its pullback supported on Q^-j Gamma_j with the rotated density and unchanged surface Jacobian. All such surfaces lie in B_R.

The algebra T^N=I gives P_r²=P_r, TP_r=zeta^r P_r and self-adjointness in the sesquilinear pairing on the rotation-invariant ball. It follows that <P_rS,W>=<S,W>. This pairing is valid even though the outgoing global field need not be L² on all of R³: the source is compactly supported, and a radial compact cutoff identically one on B_R reduces to the local H¹ pairing. Equivalently, the character factor of W cancels each group coefficient after a surface change of variables.

The sphere is separated from all sources, so W is smooth near it. Its actual outgoing continuation has partial_r W=Lambda_R_out v. Weak Green integration over B_R gives

    <S,W>=-int_BR(|grad W|²-k²|W|²)+<Lambda_R_out v,v>.

Negating this equality is exactly (2). Surface traces of H¹ functions are legitimate in the source pairing. Opposite imaginary parts or independent phases have not been discarded.

# Lemma 3: real sign of the COMPLETE outgoing sphere DtN

## statement

For real k>0 and R>0, every spherical harmonic multiplier tau_l=k h_l^(1)'(kR)/h_l^(1)(kR) satisfies

    Re tau_l <= -1/R.                                  (3)

Consequently Re<Lambda_R_out v,v><=-(1/R)||v||²_L2(Sigma_R). All l,m are included.

## proof

Here is an exact derivation fixing the radiation and normal signs. The outgoing radial solution is h_l^(1)(z), normalized by h_l^(1)(z)~(-i)^(l+1)e^(iz)/z as z tends to positive infinity. Substituting e^(iz) sum_{s=0}^l b_s z^-s into the equation for y=z h_l,

    y''+[1-L/z²]y=0,  L=l(l+1),

gives b_0=1 and b_(s+1)=i[L-s(s+1)]b_s/[2(s+1)]. The recursion terminates at s=l and proves

    z h_l^(1)(z)=(-i)^(l+1)e^(iz)
          sum_{s=0}^l i^s (l+s)!/[2^s s!(l-s)!] z^-s.  (4)

The formula is exact, not asymptotic. For real z, let A(z)=|z h_l^(1)(z)|². Equation (4) makes A an even polynomial in z^-1 with constant term1. Differentiating A using y''+q y=0, q=1-L/z² real, gives

    A'''+4(1-L/z²)A'+4L z^-3 A=0.

For A=sum_s c_s z^-2s, coefficient comparison gives

    c_0=1,
    c_(s+1)=[(2s+1)(L-s(s+1))/(2(s+1))]c_s.

Thus

    c_s=(2s)!(l+s)!/[2^(2s)(s!)²(l-s)!]>0, 0<=s<=l.  (5)

In particular A>0 and A'<=0 for z>0, and h_l^(1) has no positive real zero. Since |h_l^(1)(z)|²=z^-2 A(z),

    Re[h_l'(z)/h_l(z)] = -1/z + A'(z)/(2A(z)) <= -1/z.

Substitute z=kR to obtain (3). For the actual smooth trace v of W, the full spherical-harmonic expansion gives the corresponding quadratic-form inequality. Termwise products converge by the L² regularity of v and its actual smooth normal derivative; there is no finite-mode substitution.

Primary crosscheck, not a black-box premise: NIST DLMF, paper_id=DLMF_Chapter10, arXiv id=not applicable, equation_ids=10.49.1,10.49.6,10.49.17,10.49.18, https://dlmf.nist.gov/10.49 . The complete relevant formulas are (4) and (5), equivalently j_l(z)²+y_l(z)²=sum_{s=0}^l c_s z^(-2s-2). Their definitions use spherical Bessel/Hankel functions, not ordinary integer-order Bessel functions. The exact source TeX was downloaded/read; the recurrences above independently prove the identities used here.

# Lemma 4: full angular coercivity and the exact radiation component

## statement

For W=P_r w and B_r above,

    Re B_r >= (mu_r²/R²-k²)||W||²_L2(BR)+(1/R)||v||²_L2(Sigma_R), (6)
    Im B_r = -k||P_r(f1-f2)||²_L2(S²)/(16pi²).                    (7)

## proof

Unlike the original nonsymmetric shell, the integration ball B_R contains full angular circles about the chosen axis. The globally defined W satisfies W(rho,theta+2pi/N,z)=zeta^r W(rho,theta,z). Its entire angular Fourier series therefore has indices m=r+ell N for every integer ell. Parseval gives

    int_BR |grad W|² >= int_BR rho^-2 |partial_theta W|²
                     >= mu_r² int_BR rho^-2 |W|²
                     >= (mu_r²/R²)int_BR |W|².

The formula follows by H¹ approximation away from the null axis and monotone integration toward it. No zero trace at Sigma_R is needed. Combine this estimate, (2), and (3) to prove (6).

Outside B_R, W is source free and outgoing with far field f_W=P_r(f1-f2), since Q fixes the origin. Green's identity in the annulus between Sigma_R and Sigma_T makes Im int_Sigma_t partial_t W conj(W) independent of t. Its limit as t tends to infinity, using the stipulated 1/(4pi) far-field normalization, is k||f_W||²/(16pi²). Taking imaginary parts of (2) gives (7). The outgoing DtN is applied to w, whose incident plane has already cancelled exactly; no nonhomogeneous load for an individual Uj has been dropped.

# Lemma 5: the concrete nonsymmetric pair and nonzero source in every character

## statement

For the two ellipsoids in STATEMENT.md, both materials satisfy SC, their boundaries are strictly separated by at least3.5/k, their pair has no nonidentity rigid symmetry, and for rotations around the z axis every finite N>=2 and every character r satisfy P_rS!=0. In particular, W=P_32w is nonzero in B_(17/k) for N=64.

## proof

An invertible affine map sends each ellipsoid to a ball. Its smooth boundary is a single full real wall; both its interior and exterior are connected and its interior is simply connected. The inner ellipsoid satisfies |x|<=|c1|+max a1_i=5/k on its closure. The outer ellipsoid contains B_(10/k)(c2), hence contains B_(8.5/k)(0), because |c2|=1.5/k. It is contained in the closed ball of radius16.5/k. Therefore strict nesting, the gap bound and containment in the sphere R=17/k follow. Common fluid is exactly connected G2; no hidden component is omitted.

Any rigid isometry preserving both bounded ellipsoids preserves their centers. Its orthogonal linear part must preserve every distinct principal-axis eigenspace of the inner ellipsoid and thus is diagonal with entries +1 or -1 in the displayed coordinates. It fixes c2-c1=(-4,1,1/2)/k; since all three coordinates are nonzero, every diagonal entry is +1. The translation part also vanishes. Thus only identity preserves the pair, even allowing reflections. No continuous or finite nontrivial common geometric symmetry is available.

For the analysis rotation Q about z, the N rotated inner ellipsoid surfaces Q^-j Gamma1 are pairwise distinct: their centers Q^-j c1 are distinct. Distinct ellipsoid surfaces cannot share an open patch. To justify this geometrically, restrict one ellipsoid's defining quadratic polynomial to the other's connected real-analytic surface. Vanishing on an open patch forces vanishing throughout that surface by analytic continuation; inclusion of the compact connected surfaces of equal dimension makes them identical, forcing equal enclosed ellipsoids and equal centers. This is elementary analytic geometry, not an invocation of historical C033 contact rigidity.

Therefore Gamma1 has an open patch disjoint from all other rotated inner surfaces. Indeed their intersections with Gamma1 are closed nowhere-dense subsets, and finitely many such sets cannot cover Gamma1. All rotated outer walls have |x|>=8.5/k, whereas all rotated inner walls have |x|<=5/k, so this patch also avoids every rotated outer wall.

The ACTUAL q1 cannot vanish on an entire nonempty wall patch. Otherwise U1 and its normal derivative would both vanish there; zero extension locally through that patch would solve Helmholtz weakly without a surface source. Interior regularity and the harmonic-lift analyticity argument imply U1=0 on a fluid open set and then on connected G1. That contradicts U1=p+O(1/|x|) for the fixed coefficient-one plane. Hence the chosen unique-wall patch contains a smaller patch on which q1 is nonzero.

On this patch P_rS has only the j=0 inner-wall contribution, with nonzero density q1/N. Every other rotated wall is absent there, so no cancellation is possible, for ANY r. Thus P_rS!=0. As its support is within B_(17/k), W cannot be zero almost everywhere there, since its distributional Helmholtz equation would then have zero right side inside that ball. This proves the assertion using actual fields and every physical wall, with no assigned density, approximate response, small perturbation, or near-root.

# Lemma 6: summing the works and the first missing compatibility estimate

## statement

For every actual strictly nested pair in the stated class,

    sum_{r=0}^{N-1} B_r=int_Gamma2 q2 conj(F), F=U1|Gamma2. (8)

If f1=f2 then all B_r are real and sum_r B_r=0. For the displayed ellipsoid pair, hypothetical data equality would require negative total work in sectors mu_r<=17 exactly compensating the positive total work in sectors mu_r>17.

## proof

Sum P_r=I and use linearity/conjugate linearity to obtain sum B_r=-<S,w>. Lemma1 gives w=0 on Gamma1 and w=F on Gamma2, proving (8). Equal full data imply F=0 by Rellich, while (7) makes every imaginary part zero. For N64, r18 through r46 are precisely the29 characters with mu_r>17. Lemmas4–5 give strictly positive real work in every one of these characters. The remaining35 characters must therefore have negative total real work if (8) vanishes.

No contradiction follows: the low-sector Helmholtz energy in (2) is not sign definite, and no independent original-plane inequality bounds it strongly enough to forbid this negative compensation. Counting many nonzero positive high sectors supplies no uniform lower bound for their amplitudes. Nor does radiation positivity control the real component. Thus the exact first missing arrow is a justified bound on the aggregate low-sector work under data equality, not another formal rewriting of the full source relation.

# Main scoped statement B2-W

## statement

For every fixed k>0,d and coefficient-one p, the exact strictly nested SC ellipsoid pair

    D1: center(3,0,0)/k, semiaxes(1,2,3/2)/k,
    D2: center(-1,1,1/2)/k, semiaxes(10,12,15)/k

has no common nonidentity rigid symmetry and gives, with its ACTUAL two sound-soft fields, their zero-extended difference w, N64 rotations about z and character r32,

    Re[int_Gamma2 q2 conj(P_32w)-int_Gamma1 q1 conj(P_32w)]
       >= (735/289)k²||P_32w||²_L2(B_(17/k))
                    +(k/17)||P_32w||²_L2(Sigma_(17/k)) >0.

More generally all identities and the compensation requirement in STATEMENT.md hold. The unconditional nonpositive real-work shortcut beyond common symmetry is therefore false on an admissible actual original-plane pair. No equality/non-equality of this pair's far fields, or general CB/SC resolution, is asserted.

## proof

Apply Lemma5 to the actual ellipsoid fields and the specified projection; W is nonzero in the ball. With mu32=32 and R=17/k, the coercivity coefficient in (6) is

    32²/R²-k²=(1024/289-1)k²=(735/289)k²>0.

Lemma4 therefore gives the strict displayed inequality. Lemmas1–4 retain both source densities and their exact outgoing response, and Lemma6 gives the complete sum rule. This proves the stated physical countertest and diagnostic. Because no equality assumption was imposed on the test pair, the result does not refute a still-unproved sign theorem with equality as an extra hypothesis. That additional compatibility is exactly the open arrow identified above.
