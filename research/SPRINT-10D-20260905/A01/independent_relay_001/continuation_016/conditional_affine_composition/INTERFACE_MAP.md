# Exact public-candidate interface audit

Only completed public inputs were read. The four full mathematical documents are M104 final STATEMENT, its selected composition PROOF, and M105 final STATEMENT and PROOF. Their exact paths and hashes are in SOURCE_BINDINGS.json. M104 INPUT_BINDINGS identifies the composition as S019; the actual public snapshot/S019.md was checked byte for byte against actual_qtail_composition_candidate/PROOF.md. The assembled469644-byte M104 proof and any live verifier material were not newly reviewed in this interface task. Its theorem is an explicit premise, not silently re-proved here.

## The common selected coefficient sequence

For both candidates use q_j=h_j(b)/h_j(a), delta_j=q_j-conjugate(q_j), d_j=conjugate(q_(j+2))-conjugate(q_j). At m=0 the M105 coefficient formula becomes exactly

    kappa_j=j(j-1)/[2(2j+1)],
    p_j=kappa_j delta_j/d_j,
    t_j=-(kappa_(j+2)+1)delta_(j+2)/d_j.

The plane coefficients in the R_j^(0)=P_j basis are (2j+1)i^j j_j(r). The forced paired equation has right side conjugate(p), hence S_(r,j)=(2j+1)(-i)^j j_j(r). Its normalization by 2(2j+1) gives exactly the M104 input

    G_j=(-i)^j[j_j(b)-conjugate(q_j)j_j(a)]/2,
    f_j=(G_j-G_(j+2))/d_j,
    x0=x1=0,
    -p_(l-2)x_(l-2)+(1-t_(l-2)+p_l)x_l+t_l x_(l+2)
                                          =f_(l-2)-f_l.

Thus the factors1/2 and (2j+1), the conjugation and the right-hand-side parity difference match exactly. The reconstructed scattering coefficient is

    conjugate(c_j^sc)=[-j(j-1)x_j
       +2(2j+1)sum_(l>=j+2, parity)x_l
       -(2j+1)(-i)^j j_j(a)]/conjugate(h_j(a)).

M104 uses e_l=x_l/h_l(a), X_l(r)=h_l(r)x_l/h_l(a) and v=rho^2 sum X_l P_l''. This is M105's no-Condon R_l^(2) normalization. Even without comparing computation versions, the m0 homogeneous uniqueness proves that the whole selected F_* is common, as in PROOF Section1.

## Interface conclusions

| Object | Exact identification and check |
|---|---|
| Physical scale | r=k|x|; the unit radial equation is the same scaling in both candidates. Physical wall radii are a/k,b/k. |
| Frame and phase | One fixed transverse frame defines the same phi and chi=rho exp(i phi) in both. No independent phase change of the seed is made. |
| Radial basis | The same j series, y0,y1 recurrence and h=j+i y; no incoming/outgoing or Hankel-sign substitution. |
| Seed | U0=U_seed=j1(r)chi, with total-field initial value equal to this seed. |
| Incidence | I_epsilon=(1-epsilon)U0+epsilon exp(irt), so I'_0=exp(irt)-U0 and I''_0=0. |
| First total derivative | W=F-U0, not F itself. Both F and F_* have incident part exp(irt). |
| Selected first height | H_r^*=-rho(E_r^* exp(-i phi)+E_r exp(i phi))/A_r; real and polar-smooth. |
| General first freedom | W=F_*-U0+i eta h1 chi with one real eta, and H_r=H_r^*+eta y1/A_r. All other Fourier sectors are killed by T105. |
| Second convention | Z=partial_epsilon^2 U at zero; wall K=partial_epsilon^2 r at zero. Both expansions use epsilon^2/2. |
| Scalar source | g=2Im(u v_r+v u_r)/(A_r rho), so g/rho=sum g_(r,l)P_l' is exactly g=sum g_(r,l)R_l^(1). |
| Radial differentiation | It precedes wall restriction in both sources; no differentiation of an endpoint-only equality. |
| Radial scalar elimination | Q_l=y_l(b)/y_l(a), s_l=(g_(b,l)-Q_l g_(a,l))/(j_l(b)-Q_l j_l(a)), l>=2. |
| QTAIL | Every integer N>=0, sum_(l>=2)(1+l)^N|s_l h_l(a)| finite. Same inner radius, same weight and same real imaginary-outgoing coefficient. |
| Eta effect | Delta g_(r,l)=0 for every l>=2 at both radii, not merely cofinally. The l1 term and compatibility are retained. |
| Radiation | I''_0=0 makes the second derivative outgoing; the full derivative closure is provided by the precise M105 branch topology. |
| Endpoint | No epsilon=1 pair is produced or presumed; this is a local auxiliary-path obstruction at epsilon=0. |

No mathematical interface mismatch was found in these definitions. In particular M104's selected-jet limitation is exactly the missing scope supplied by M105's classification; it is not an obstacle to their conditional composition. The proof needs neither the separate QTAIL4 construction nor a lower bound for an individual high coefficient.

The scalar name s_l is not the radial Q_(l+2)-Q_l difference that occurs elsewhere in the explicit-source formulas. The latter is not an outgoing scalar coefficient and does not appear in the final tail identity. Likewise c_j^sc is not c=alpha^2, and the real scalar outgoing coefficient is denoted a_l^sc in the present proof to avoid confusing it with radial r or the tridiagonal p_j.

A separate literal endpoint issue in the public M105 proof is recorded and proved precisely in ENDPOINT_NOTE.md. It does not enter any of the interface identities above. It is not silently edited and is not a verdict on either live run.
