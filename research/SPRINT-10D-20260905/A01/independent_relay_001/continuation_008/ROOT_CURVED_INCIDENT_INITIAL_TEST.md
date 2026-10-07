# Root test of the scope of the linear-path obstruction

This is an exploratory derivation during the single live M46 request, not an accepted repair theorem. The complete curved-incidence manuscript and its independent review are being written separately. No frozen linear-path claim is changed.

The current complete candidate excludes second-order matching for the fixed linear incident interpolation at the complex dipole base. A concrete next test is whether a free entire second incident coefficient removes that obstruction. The relevant freedom is in the incident field; it must not be confused with the already classified one-real-dimensional outgoing first-order freedom.

Let the canonical quadratic boundary loads be Q_R=f_R partial_r W_p. Their azimuthal sectors are -1,1,3. If the degree-one projection of Q_b-tau_1 Q_a is delta_+ Psi+delta_- bar(Psi), the existing current identity makes delta_+ real. The exact projection

    projection_(l=1)[Psi bar(Psi)^2]=(4/5)bar(Psi)

follows by the ratio of the spherical integrals of (1-t^2)^2 and 1-t^2: (8/15)/(2/3)=4/5. The degree-one projection of Psi^3 is zero. Consequently the proposed real correction

    h_b=0,
    h_a=delta_+/(tau_1 kappa_a)
          +5[delta_- bar(Psi)^2+bar(delta_-)Psi^2]/(4 tau_1 kappa_a)

makes F_R=-Q_R-kappa_R Psi h_R satisfy all degree-one shell compatibilities. This must be checked with the exact canonical normalization and the complete current proof, rather than assumed from a scalar compatibility count.

For each nonresonant harmonic, solving A_l j_l(R)+B_l y_l(R)=F_R gives

    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a),
    A_l=[F_a y_l(b)-F_b y_l(a)]/Delta_l,
    B_l=[j_l(a)F_b-j_l(b)F_a]/Delta_l.

The known all-degree transfer signs make Delta_l nonzero for l=0 and l>=2. In the large tail its size is comparable to xi^(-l)/(l+1), with fixed positive constants. If the actual harmonic data have the full factorial-one bound, these formulas give geometric A_l and factorial-two B_l. Those are the estimates needed for a globally entire regular field and an outgoing field smooth all the way to the inner sphere; an arbitrary analytic shell solution would not suffice. At l=1 one cannot divide by j_1(a)=0: choose A_1=0, B_1=F_a/y_1(a) in each resonant harmonic after compatibility is established.

The exact decomposition is

    A_l j_l+B_l y_l=(A_l+iB_l)j_l-iB_l h_l.

Thus the proposed entire second incident coefficient is the complete regular series with coefficients A_l+iB_l, and the scattered second coefficient uses -iB_l h_l. The author must prove normal convergence, the actual whole-series radiation condition and actual far-field Taylor matching; formal block solvability is not enough.

The incident path (1-epsilon)U_0+epsilon p+epsilon^2 v_2 would then have a different second derivative from the fixed linear path. The variant with epsilon^2(1-epsilon)v_2 has the same second jet at zero and equals p at epsilon=1. Neither fact supplies an obstacle family up to one. Geometric regular coefficients prove no L1 or finite-measure Herglotz representation by themselves; the proposed class is only globally entire Helmholtz incidents. The original fixed coefficient-one-plane problem remains unchanged and unresolved.
