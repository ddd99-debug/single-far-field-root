# C010 — bounded joint-source follow-through with the off-zero response retained

Same C author, same finite CB-NEXT-01/T028, explicit requested gpt-6-astra/max; backend UNKNOWN. This is an additive continuation of the completed author packet, not a new role or a new source object. Earlier files and their checksum manifest remain untouched. AUTHOR_RESEARCH only.

## 1. Frozen physical object and full norms

FULL read of MECHANISM_COMPARISON_001.md and M005_ACTUAL_SOURCE_SECANT_AND_MOVING_OUTER_RESPONSE.md. Fix the actual B=ball(7/k) original-p response V_B and a smooth lawful A containing0, with closure(A) strictly inside B. U_A is its complete own-exterior physical field. Write

    v=V_B|A, a=partial_nuA U_A,
    F=U_A|B, b=partial_nuB V_B,
    tilde_b=partial_nuB U_A=b+Lambda_B F,
    E_A=Tr_B P_A, r=f_A-f_B=G_B F.

P_A is the full outgoing exterior-A Dirichlet operator. Lambda_B is the outgoing exterior-B DtN with material-outward radial normal. G_B maps full B Dirichlet data to far field in the convention s=exp(ikr)f/r+O(r^-2). No total field is called outgoing. The paid auxiliary continuation gives V_B-U_A=P_A[v] on all G_A, hence F=-E_A v. This does not assert a second zero wall.

Every L2(A) or L2(B) norm below uses ACTUAL surface measure. L2(S2) uses unit-sphere angular measure and is a far-field norm. H1(B) includes actual surface derivatives. These norms are not identified with each other or with the L2 norm of an internal source. The source-cost estimate in C005 is not used to supply a wall norm.

## 2. Test of a lawful real trial, without a nonvanishing hypothesis

To make the signed-versus-unsigned issue concrete, consider a regularized real pointwise projection, with fixed positive eta_A,eta_B (same units as the corresponding normal derivative). This is one analytic trial, not a scan or an asserted Newton step. Put

    h_A=-Re(conj(a)v)/(|a|^2+eta_A^2),
    D_A=v+a h_A,
    z=E_A D_A,
    h_B=Re(conj(tilde_b)z)/(|tilde_b|^2+eta_B^2),
    D_B=z-tilde_b h_B.                                  (C10.1)

The controls are real and smooth, including at all normal zeros. At a=0 the entire D_A=v remains; at tilde_b=0 the entire D_B=z remains. No complex quotient is interpreted as a real displacement. These fields and the complete transfer E_A are determined by the actual two physical problems; no source density is freely loaded after fixing a wall.

Their first actual trace variation is

    dot F=-E_A(a h_A)+tilde_b h_B
         =-F-D_B.                                        (C10.2)

Thus D_B is the COMPLETE trace defect of this trial. Positive denominators make it a lawful smooth direction for sufficiently small parameter, but provide no useful step size, strong geometry bound or contraction. All operators are full own-exterior operators and all modes remain. A quantitative finite step still needs actual C2/Holder control of h_A,h_B relative to the gap, reach and charts.

For J_A=Im(conj(a)v), the exact unsigned pointwise defect is

    |D_A|^2=
      [eta_A^4 |v|^2+(|a|^2+2eta_A^2)J_A^2]
        /(|a|^2+eta_A^2)^2.                              (C10.3)

This follows from D_A=[eta_A^2 v+i a J_A]/(|a|^2+eta_A^2), with no division by a. The identical formula with (a,v,eta_A) replaced by (tilde_b,z,eta_B) gives |D_B|^2. These are full defects, not scalar phase tests which lose the normal-zero cases.

## 3. What the signed optical pairing actually pays

M005's OLD exact physical secant identity, with all own-wall sources retained, is

    int_A J_A dS = k ||r||_L2(S2)^2.                     (C10.4)

Adding any real a h_A to v leaves J_A unchanged. Therefore every real trial obeys the rigorous LOWER bound

    ||D_A||_L2(A) >= k ||r||_L2(S2)^2 / ||a||_L2(A).      (C10.5)

The denominator is positive: a vanishing on the entire actual wall would force U_A=0 by zero-Cauchy continuation, contrary to its plane-wave asymptotic. Pointwise nonvanishing is NOT inferred. The proof of(C10.5) is simply |J_A|<=|a||D_A| followed by Cauchy-Schwarz on the WHOLE A.

The exact scalar(C10.4) does not supply the UPPER bound needed in(C10.3). Even the unsigned integral satisfies

    int_A |J_A| = k||r||^2 + 2 int_A max(-J_A,0),

where the second term is an ACTUAL undetermined source correlation. No sign for it is supplied. The strong defect additionally contains |v| at normal zeros and all tangential derivatives of the quantities in(C10.3). We have neither established a bad sign for this actual J_A nor proved that the needed estimate is impossible. The first inference 'signed physical square -> small strong real projection defect' is unpaid.

This is a quantitative reading of the OLD chord restriction, not a new obstruction theorem. In particular a quadratic LOWER bound is compatible with a useful quadratic nonlinear remainder and cannot rule out a joint nonlinear correction.

## 4. Exact full moving-B defect

For these real controls the actual far-field derivative is

    dot r=G_B[-E_A(a h_A)+b h_B]
         =G_B[dot F-h_B Lambda_B F]
         =-r-G_B[D_B+h_B Lambda_B F].                    (C10.6)

Both the sign and the coefficient tilde_b-versus-b matter. Dropping h_B Lambda_B F would treat trace motion as the motion of the complete physical far field. No analytic continuation of the CHANGED outer response into A is assumed here: the derivative is evaluated on the old true G_B via physical forward shape derivatives.

For an arbitrary real joint trial, define e=F+dot F instead. Then the same identity is

    dot r=-r+G_B[e-h_B Lambda_B F].                      (C10.7)

Equation(C10.6) is the exact special case e=-D_B. It includes the whole original p, all outgoing tails, and the actual off-zero residual.

## 5. A paid forward bound for the mixed term at the ACTUAL K7 sphere

Here one useful actual inequality can be proved without a Cauchy inverse. With R=7/k and all degrees/m retained,

    ||G_B[h_B Lambda_B F]||_L2(S2)
       <= ||h_B||_Linfty(B)
           [(8k/7)||F||_L2(B)+||grad_B F||_L2(B)].        (C10.8)

Proof, including the surface factors. Expand phi(R omega)=sum phi_lm Y_lm(omega) in unit-sphere orthonormal real harmonics. The exact outgoing solution has coefficients phi_lm h_l(kr)/h_l(kR). Hence the far-field multiplier is

    gamma_l=(-i)^(l+1)/[k h_l(7)].

The complete exact modulus identity already derived in C004/C005 is

    |h_l(t)|^2=sum_(m=0)^l
      (2m)!(l+m)!/[2^(2m)(m!)^2(l-m)!] t^(-2m-2).

Its m=0 term gives |h_l(7)|>=1/7. Therefore |gamma_l|<=R and

    ||G_B phi||_L2(S2)^2 <= R^2 sum_lm |phi_lm|^2
                          =||phi||_L2(B)^2.              (C10.9)

There is no missing R factor: the last norm uses dS_B=R^2 d omega. All modes are present, including resonant interior orders; exterior Hankel denominators are nonzero.

The DtN multiplier is lambda_l=k h_l'(7)/h_l(7). For l>=1 the same positive modulus polynomial proves |h_(l-1)(t)|<=|h_l(t)|: the coefficient ratio at each m<=l-1 is(l+m)/(l-m)>=1, and the l-th term is positive. The recurrence h_l'=h_(l-1)-(l+1)h_l/t gives

    |lambda_l|<=k+(l+1)/R.

For l=0, h_0'/h_0=i-1/t gives the same bound. Since l+1<=1+sqrt(l(l+1)), Parseval and the triangle inequality yield

    ||Lambda_B F||_L2(B)
       <=(k+1/R)||F||_L2(B)+||grad_B F||_L2(B).          (C10.10)

Apply(C10.9) to phi=h_B Lambda_B F and multiply by ||h_B||_infty to get(C10.8). This is a complete forward estimate with an explicit constant for this actual sphere. It neither bounds H1(B) by a far-field norm nor uses an unproved normal lower bound.

Combining(C10.6),(C10.8),(C10.9) gives the usable sufficient bound

    ||dot r+r||_L2(S2) <= Q,
    Q=||D_B||_L2(B)+||h_B||_infty
                    [(8k/7)||F||_L2(B)+||grad_B F||_L2(B)]. (C10.11)

Consequently

    (1/2)d/dt ||r_t||_L2(S2)^2 at t=0
       <=-||r||^2+||r|| Q.                               (C10.12)

A bound Q<||r|| would prove infinitesimal full far-field descent for this trial. It is sufficient, not necessary; cancellation in the exact mixed term may improve it. No such bound has been established for the ACTUAL generated D_B,h_B,F. This is the first unpaid quantitative condition exposed by this bounded follow-through.

## 6. Areas, normals, geometry and finite-step limitations

The dots above are material pullbacks of POINTWISE traces. With B_t a normal graph of velocity h_B, the actual normal and area variations at the old sphere are

    dot nu_B=-grad_B h_B,
    dot(dS_B)=(2h_B/R)dS_B.

Thus a moving surface trace-norm calculation would instead give

    (1/2)d/dt ||F_t||_L2(B_t)^2 at0
      =Re int_B conj(F) dot F + (1/R)int_B h_B|F|^2.

That area term is absent from the FAR-FIELD norm derivative because its unit observation sphere is fixed; it must not be silently omitted when claiming trace-norm decay. On A the corresponding curvature is its actual div_A nu_A, not2/R. These formulas do not identify trace norm and far-field norm.

Estimates(C10.8)-(C10.12) are at the specified sphere base. A nonuniform real h_B makes B_t nonspherical. Integrating the constants along a finite path requires new bounds for the actual changed operators, normals, area, geometric clearance and nonlinear remainder. No such finite continuation or uniform inverse is asserted. Strong C2/Holder costs of h_A,h_B are not bounded by(C10.4) or by the internal source norm.

## 7. Bounded disposition and one first unsupported arrow

The actual all-mode moving-B term has a paid forward estimate, while the signed source pairing supplies only an old quadratic lower bound on the first real defect. The real projection trial retains normal zeros and the COMPLETE off-zero mixed term, but no unsigned strong gain has been obtained. The first unsupported arrow is:

    the actual source-correlated real trial (C10.1)
      -> a full defect/strong-geometry bound sufficient for a legal finite gain,
         in particular control of D_B+h_B Lambda_B F rather than a signed scalar.

The forward estimate is not a new realization mechanism, source-range theorem, or isolated substitute for this missing gain. This bounded attempt stops at that researched quantity. Missing an estimate is not a proof of an obstruction, and no new radius, source filter, near-root, numerical experiment, matched base or additional author was introduced.

Reproduction is exact symbolic algebra, complete spherical harmonic identities and the stated own-exterior maps. No mathematical code or numerical service was run. No private proof was uploaded. New verification remains NOT_SUBMITTED; no new independent acceptance is claimed.
