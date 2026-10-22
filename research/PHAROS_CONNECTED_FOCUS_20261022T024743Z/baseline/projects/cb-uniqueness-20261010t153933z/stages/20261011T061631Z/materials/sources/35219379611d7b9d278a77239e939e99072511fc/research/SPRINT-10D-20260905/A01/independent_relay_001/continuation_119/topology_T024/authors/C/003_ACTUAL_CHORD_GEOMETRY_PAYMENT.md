# C119 author C — actual affine-chord versus radial geometry payment

AUTHOR_RESEARCH, append-only draft003. This concerns the fixed actual endpoint, not new state existence. Read lead001 and the full root analytic test. The lead's subsequent sign repair in lead/002_SIGN_REPAIR_TO_CHORD_COMPARISON.md was read: the correct equation is t_b^2 F=-R'_ch(1)+L(h_ch-h_rho). The uncorrected L5 is not used below. Record001 did not use it and is unchanged.

## Exact geometry at the same actual endpoint

To avoid collision with the actual normal b, write a0,b0 for the old radii and Q0=a0/b0. Let Phi=Phi_b=b0 w+deltaPhi(w), Q=Q_b=Q0+deltaQ. Use the real meridian plane as R^2 identified with C and revolve around the fixed axis; all scalar products below are Euclidean REAL scalar products on real geometry. Set w=exp(i theta), and for i=A,B let

    x_A=Phi(Qw), x_B=Phi(w), e_i=x_i/|x_i|,
    v_rho,A=x_A-a0 e_A, v_rho,B=x_B-b0 e_B,
    h_rho,i=v_rho,i.nu_i.

This is the original radial endpoint displacement pulled to the CURRENT meridian parameter. It does not identify theta with the actual polar angle arg x_i. No unknown field is evaluated at a seed point or inside solid.

The affine PRODUCT-coordinate chord is

    Phi_theta=b0 w+theta deltaPhi(w),
    Q_theta=Q0+theta deltaQ, I_theta=q0+theta t_b V.

At theta=1 its physical velocities, computed by the chain rule, are

    v_ch,B=deltaPhi(w),
    v_ch,A=deltaPhi(Qw)+Phi'(Qw)deltaQ w.

Therefore, with delta h=h_ch-h_rho,

    delta h_B=b0(e_B-w).nu_B,                             (G1)
    delta h_A=[a0(e_A-w)+deltaQ deltaPhi'(Qw)w].nu_A.       (G2)

These are exact endpoint formulas. In G2 the linear b0 deltaQ w terms cancel because b0 Q=a0+b0 deltaQ. The extra product term is necessary even for a purely radial dilation Phi=(b0+c)w: then delta h_A=c deltaQ, delta h_B=0. This check uses no alternative actual state or numerical scattering.

## Real quadratic size and its analytic boundary

On a real wall |e_i|=|w|=1, hence

    (e_i-w).nu_i=|e_i-w|^2/2+(e_i-w).(nu_i-e_i).           (G3)

Consequently

    |delta h_B|<=b0[|e_B-w|^2/2+|e_B-w||nu_B-e_B|],
    |delta h_A|<=a0[|e_A-w|^2/2+|e_A-w||nu_A-e_A|]
                                  +|deltaQ||deltaPhi'(Qw)|. (G4)

For example if |deltaPhi(rw)|<=b0 r/2 on the real wall r=Q or1, then |e_i-w|<=2|deltaPhi(rw)|/(b0 r). The real normal difference is controlled by the actual first derivative and nonvanishing tangent of Phi at that r. Thus G4 is quadratic in actual map/modulus displacement in a fixed C1 chart. It is not a uniform strong analytic estimate obtained from C1 smallness.

For complex continuation replace all real dot products by the bilinear analytic pullbacks, and define the radial unit vector with the continued square-root branch R_i^2=X_i.X_i. The algebraic equality (e-w).e=(e-w).(e-w)/2 still holds. Hermitian absolute norms provide the inequality. Its prerequisites are paid nonzero R_i, nonzero tangent and J branches, correct polar removal, and the appropriate analytic domains of BOTH Phi(rw) and its reflected meridian expression. Twelve derivatives of nu or deltaPhi' require a thirteenth map derivative, paid by a positive width margin. Real positivity alone does not pay this branch.

Do not infer that the full radial chord is in the old product-state ball. If an entire affine meridian/source chord remains in that old ball, its forward map is already supplied there at a fixed smaller width, with the complex-Q radius condition. To use a parameter Cauchy remainder around it still requires an open complex tube and a bound, not just the real segment. Equations G1–G4 are endpoint calculations needing no unpaid full radial path.

## Same F and complete real response

Since R'_ch(1)=-M q0+L h_ch and M q0=L h_rho+t_b^2 F,

    F=F_ch+L(delta h/t_b^2), F_ch=-R'_ch(1)/t_b^2.         (G5)

Let B(v,k)=Lv-Gamma k and B(X(f),k(f))=-f on the actually paid physical response class. Both F and F_ch are physical source-minus-real-shape tangents; the chord need not be matched. Uniqueness of the COMPLETE paid response gives

    X(F)=X(F_ch)-delta h/t_b^2, k(F)=k(F_ch).              (G6)

No new inverse is established by G6. It preserves the two control high returns, both low rows and the actual weighted constant. F already contains the earlier -W cancellation; nothing is subtracted twice. The normal correction in G6 must be reconstructed on BOTH walls. Its Laurent means generally need not vanish and its modulus/center cost is not a gauge.

For that reconstruction take actual even coefficients A_n,B_n of delta h_A/(Q sqrt J_Q),delta h_B/sqrt J_1; form

    dQ_geom=Q(A0-B0), f0=B0,
    fn=2(Bn-Q^n An)/(1-Q^(2n)),
    fminusn=2(Q^n An-Q^(2n)Bn)/(1-Q^(2n)).

Then Xi_geom=D Phi f and its actual cost divided by t_b^2 is bounded by the C118 full sum

    ||Phi||_(12,h+xi)/t_b^2
       sum_(n in Z)[(|n|+1)^12-1+xi^-1]|f_n|exp(h|n|).   (G7)

All coefficients and both means are present. If only a weak normal bound is supplied, retain C delta^-15 times that bound. G4's O(t_b^2) on the old selected section yields merely a finite O(1) normalized cost in G6/G7, not a new small factor. The exact correlated difference in G6 may be smaller, but no such estimate has been proved by these chart identities.

## Scope, dependencies and reproduction

Closest sources: C117 lead001/002/004 and A009 for the original radial endpoint; C118 C002 for physical chart acceleration and full Laurent costs; C095 an:conformal-correction and an:complex-Q proofs, read in full at the manifest alias inputs/c108/C095/manuscript/appendices/analytic_foundations.tex; C110 center repair and C112 off-zero derivation, read in full at inputs/c117/C116/topology_T021/review_packet001. C119 lead002 supplies the repaired sign and no acceptance.

Reproduce by differentiating Phi_theta(Q_theta w), subtracting x_i-R_i e_i, then using e_i.e_i=w.w=1. Apply the already paid full real response only after proving the physical load identity G5. This calculation is additional explicit chart bookkeeping; global or corpus novelty UNKNOWN. It is not a carrying theorem or a newly paid source-specific strong bound.

First unproved line for an improvement: bounding the WHOLE actual correlated vector X(F_ch)-delta h/t_b^2 and its two controls at strong widths better than the old bound, together with the same path's actual nonlinear residual cap. G1–G7 pay no new protected range by themselves. This is missing evidence, not physical impossibility.
