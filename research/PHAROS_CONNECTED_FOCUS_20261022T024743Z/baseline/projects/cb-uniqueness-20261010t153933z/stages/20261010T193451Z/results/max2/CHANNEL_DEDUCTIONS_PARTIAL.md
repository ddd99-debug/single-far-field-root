# X channel gate: completed internal deductions, not submitted

Status: author method notes, UNVERIFIED. No result here has been promoted to the fact graph. Primary interface X1–X2; X3 is retained as the full-source constraint, not a separate pocket project.

Fix k>0 and d in S² with p(x)=exp(ik d·x), coefficient one. Use area-orthonormal complex spherical harmonics Y_lm. For a sphere centered at the original origin enclosing both complete obstacles, the true exterior coefficient is u_lm(r)=a_lm j_l(kr)+b_lm h_l^(1)(kr). With W(f,g)=fg'-f'g, W(j_l,h_l^(1))=i/t². Consequently

    ik R² [h_l^(1)(kR)u_lm'(R)-k(h_l^(1))'(kR)u_lm(R)]=a_lm,
    a_lm=4π i^l conjugate(Y_lm(d)),
    sum_m |a_lm|²=4π(2l+1).

The outgoing coefficient b_lm is eliminated exactly, for every order, with no asymptotic truncation. Every outgoing complete single-layer field is eliminated for the same reason.

Choose z in the common material D1 intersect D2. Such a point exists locally at an exposed transverse crossing: the two independent signed defining functions have a nonempty quadrant on the two material sides. Put r_z=|x-z|, theta_z=(x-z)/r_z. The plane is still the original p; its translated coefficients are a_lm^z=4π i^l exp(ik d·z) conjugate(Y_lm(d)), with the same block norm. Do not silently renormalize the translated plane.

For either complete original wall Gamma_j, with its material-to-fluid normal nu_j and physical q_j=partial_nu_j U_j, let

    N_j,lm(z)=integral_Gamma_j h_l^(1)(k|y-z|) conjugate(Y_lm((y-z)/|y-z|)) q_j(y) dS_y.

The singular test is smooth throughout B_R(z) minus closure(D_j), since z is strictly inside D_j. Green's second identity on this genuine smooth truncated own exterior gives outer Wronskian minus N_j,lm=0: the inner domain normal is -nu_j and U_j=0 on ALL Gamma_j. Thus

    ik N_j,lm(z)=a_lm^z.

This identity holds for each obstacle separately for the same prescribed incident plane, WITHOUT far-field equality. In particular N_1,lm=N_2,lm and k² sum_m|N_j,lm|²/(2l+1)=4π before any matching hypothesis. Smoothness of the physical q_j cannot make these normalized blocks tend to zero.

The separate regular moments are

    J_j,lm(z)=integral_Gamma_j j_l(k|y-z|) conjugate(Y_lm((y-z)/|y-z|)) q_j(y) dS_y.

Green's identity with the regular test, or the exact outgoing layer expansion, gives b_j,lm=-ik J_j,lm. The FF4 coefficient centered at z is F_j,lm^z=-4π(-i)^l J_j,lm, where F_j^z(theta)=exp(ik theta·z)F_j(theta). Hence equality of complete far fields is exactly J_1,lm=J_2,lm for every l,m. The singular-moment equality adds no new independent source condition; it is already forced by the common incident wave.

Precise failed arrow so far: from J_1=J_2, the complete wall equations and the exact common N vector to a new decay estimate for N. No such estimate has been derived. This is not a GO mechanism merely because both moment families have names.

Sources checked: DLMF 10.50.1 (Wronskians), 10.60.7 (plane expansion), 14.30.8–9 (normalization/addition); CWGLS2012 Theorem 2.19 (Green identity), Theorems 2.20–21 (whole interior/exterior representations), Theorems 2.14–15 (layer PDE and H1 mapping), and Lemmas 2.5/2.7. Exact standard statements and applicability will be collected in the final source register. All-order X facts were actually read with proofs; none contains this missing global estimate in its statement.

Remaining bounded check: expand the full two-wall imaginary Green kernel and the real compact-difference energy, keeping hidden-fluid values. It may supply only the existing radiation-zero kernel; if so recommend NO_MATURE_BRIDGE and end this one round.
