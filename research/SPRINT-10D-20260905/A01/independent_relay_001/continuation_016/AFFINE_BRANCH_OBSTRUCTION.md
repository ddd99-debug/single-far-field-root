# Complete obstruction to the specified auxiliary affine branch

Root mathematical composition, 2026-09-10T22:34:33.836333+00:00. This is a consequence of the separately fresh-verified M104 and M105R theorems and the complete finite implication below. No new native verifier run, original physical uniqueness proof, or exact plane-wave counterpair is claimed.

Fix k>0,d in S2 and one transverse frame. In dimensionless coordinates r=k|x|,t=x dot d/|x|,rho=sqrt(1-t^2),chi=rho exp(i phi), let a<b be the first two positive j1 zeros and U0=j1(r)chi. For the exact auxiliary incidence I_epsilon=(1-epsilon)U0+epsilon exp(irt), there is no real smooth second-order wall jet W,Z,H_a,H_b,K_a,K_b of the following full class: W,Z solve the unit Helmholtz equation on r>a and are smooth up to r=a; W-(exp(irt)-U0) and Z are outgoing; all four heights are real C-infinity on S2; at r=a,b,

    W+H_r A_r chi=0,
    Z+2H_r W_r+H_r^2(U0)_rr+K_r A_r chi=0,

where A_r=j1'(r) and Z,K are second derivatives in the epsilon^2/2 convention. The conclusion includes EVERY first derivative satisfying these hypotheses.

Consequently no branch exists through the initial total field U0 and both initial spheres in the precise M105R spatial-C-infinity/parameter-C2 pullback class with outgoing scattered fields at every parameter. Physical radii are a/k,b/k and physical first/second radial heights are H_r/k,K_r/k. This is local at the auxiliary epsilon=0 seed; it does not replace the original requirement of one identical coefficient-one plane wave for both obstacles. Other seeds, other incidence paths, weaker parameter topologies and QTAIL4 are outside this theorem.

The premise T104 in the unchanged proof below is discharged by [M104 root acceptance](runtime/M104_ROOT_ACCEPTANCE.md), supported by its [complete statement](complete_actual_qtail_candidate/STATEMENT.md) and [full proof](complete_actual_qtail_candidate/PROOF.md). The premise T105 is discharged by [M105R root acceptance](runtime/M105R_ROOT_ACCEPTANCE.md), supported by its [unchanged theorem statement](complete_all_m_kernel_endpoint_repair_candidate/STATEMENT.md) and [full repaired proof](complete_all_m_kernel_endpoint_repair_candidate/PROOF.md). T105 names that mathematical conclusion, not the original M105 wrong proof. The statement bytes are identical, and the sole endpoint correction does not alter any field or coefficient definition used in the interface.

Root reread the full [interface map](conditional_affine_composition/INTERFACE_MAP.md) and the complete proof below. The selected forced fields coincide by the m0 homogeneous injectivity, independently of finite matrix versions. Thus the s_l that fails QTAIL in M104 is exactly the s_l invariant under every first homogeneous freedom in M105R. These discharged premises give an unconditional conclusion within the explicitly auxiliary class above. This is theorem composition with named complete proofs, not an additional original-problem assertion.

The following original implication is retained verbatim, including its historical conditional phrasing. Its hypotheses are now discharged as just stated; the earlier conditional file is unchanged.

# Complete finite implication proof

This proves (T104 and T105) imply the statement in STATEMENT.md. It does not infer the truth of either premise from a pending run or an author label. INTERFACE_MAP.md checks that their selected field and scalar tail are the same mathematical objects.

## 1. The selected field is common to the two theorems

Write the field supplied by T104 as

    F_*=u_*+v_* exp(2i phi),
    u_*=p+sum c_l^sc h_l P_l,
    v_*=rho^2 E_r, E_r=sum_(l>=2)[h_l(r)x_l/h_l(a)]P_l''.

It has factorial inner traces, is smooth on the exterior of a up to the sphere, and its scattered part F_*-p is outgoing. At both walls u_*=conjugate(v_*)=rho^2 E_r^*. In particular

    H_r^*=-rho[E_r^* exp(-i phi)+E_r exp(i phi)]/A_r   (1)

is real and smooth, including the poles, and F_*=-A_r chi H_r^*.

These are exactly the intrinsic conditions on the selected forced 0,2 field in T105. They identify it uniquely, independent of any stored head matrix or notation: if two such fields had the same p, their difference would be outgoing and confined to azimuthal orders0,2. Their two amplitudes would obey the homogeneous paired wall equation z_2=conjugate(z_0) at a,b. The m=0 injectivity included in T105 makes both amplitudes zero. Thus the selected F_* in T105 can and must be the actual field in T104. This is an equality of the complete fields, not a finite-mode or numerical match.

## 2. Every first jet differs by the one scalar freedom

Suppose data (J) existed. Set F=W+U0. As W-(p-U0) is outgoing, F-p is outgoing. Since U0=0 on the two seed spheres, their first jet identities give F=-A_r chi H_r. Subtract (1):

    G=F-F_*,  G=-A_r chi(H_r-H_r^*) at a,b.

This G is an outgoing Helmholtz field smooth up to the inner sphere, with real smooth height differences. T105 therefore gives one real constant eta, common to the whole field and both walls, such that

    F=F_*+i eta h1(r)chi.                              (2)

It follows also that H_r=H_r^*+eta y1(r)/A_r. There is no remaining arbitrary Fourier component, independent choice of eta on the two walls, or unprescribed rapid homogeneous head. The first-order freedom has been exhausted before the quadratic condition is used.

## 3. Derive the exact scalar quadratic requirement

The radial ODE at a zero of j1 gives (U0)_(rr)=-2A_r chi/r. In the second identity (J), divide by chi away from its poles and take imaginary parts. H_r,K_r and F/chi=-A_r H_r are real at each wall. Because W_r=F_r-A_r chi, the seed and height-only terms have real quotients and we obtain

    Im(Z/chi)=(2/A_r)Im(F F_r/chi^2).                 (3)

This fixes both the sign and the factor2 from the epsilon^2/2 convention. Every radial derivative is taken before restricting to a or b.

Let Z_1(r,t)exp(i phi) be the azimuthal order-one part of Z. Taking the azimuthal average in (3) says Im Z_1=g_(eta,r). With C=i eta h1 and F= u_*+C rho exp(i phi)+v_* exp(2i phi), terms linear in C have relative azimuthal exponents plus or minus1 and average to zero. The old scalar term is

    g_r^*=2Im(u_* (v_*)_r+v_* (u_*)_r)/(A_r rho).

The additional scalar term is (2rho/A_r)Im(C C'). At a,b, h1=i y1 and h1'=A_r+i y1', so

    C C'=eta^2 y1 y1'-i eta^2 A_r y1,
    g_(eta,r)=g_r^*-2eta^2 y1(r)rho.                  (4)

The derivation itself reconfirms the T105 invariant-source formula with the T104 convention. Since rho=R1=rho P1', the coefficient of every R_l=rho P_l' with l>=2 agrees exactly with g_(r,l)^*. Other azimuthal second-order components of Z do not enter this projection.

## 4. The same coefficients both fail and must satisfy QTAIL

The scalar outgoing field has an expansion

    Z_1=sum_(l>=1)(a_l^sc+i s_l^Z)h_l(r)R_l(t),

where a_l^sc,s_l^Z are real. Its imaginary trace equations are

    y_l(a)a_l^sc+j_l(a)s_l^Z=g_(eta,a,l),
    y_l(b)a_l^sc+j_l(b)s_l^Z=g_(eta,b,l).              (5)

For l>=2 the determinant is nonzero by the scalar radial theorem included in both candidates. With Q_l=y_l(b)/y_l(a), elimination gives

    s_l^Z=[g_(eta,b,l)-Q_l g_(eta,a,l)]
                          /[j_l(b)-Q_l j_l(a)].       (6)

These are exactly the Q_l and nonzero denominators in T104. Equation (4) therefore gives s_l^Z=s_l^* for EVERY l>=2, without an asymptotic qualifier.

The smooth trace of the outgoing Z on r=a has rapid spherical coefficients. The squared L2 norm of R_l exp(i phi) is 4pi l(l+1)/(2l+1), a polynomial normalization, so ((a_l^sc+i s_l^Z)h_l(a)) is rapid in the same sense. Since the two scalar parts are real,

    |s_l^Z h_l(a)|<=|(a_l^sc+i s_l^Z)h_l(a)|.

Thus smoothness requires (Q*) with s_l^Z. Its exact equality to s_l^* contradicts T104. This proves the nonexistence of the complete real smooth quadratic jet.

The resonant degree1 is not erased: (4) shifts it by -2eta^2 y1(r); multiplication by r^2 A_r gives the same2eta^2 at both walls. Its compatibility is retained, and the finite real outgoing coefficient changes by -2eta^2. QTAIL starts at l=2, so it cannot be repaired by that finite freedom. No sufficiency theorem for the remaining second-order sectors is needed for this contradiction.

## 5. Branch and physical-coordinate consequences

For a branch in the stated M105 pullback-C2 class, the first and second Eulerian derivatives W,Z are smooth up to the seed inner wall, solve Helmholtz on r>a and satisfy the two chain-rule identities (J). The incident derivatives are I'_0=p-U0 and I''_0=0. T105's full outgoing-derivative argument then supplies the radiation hypotheses used above. Hence the jet contradiction applies. In particular this conclusion uses the specified initial total field U0 and the stated spatial/parameter topology, not a formal parameter expansion of an arbitrary family.

The scaling is exact. If x is physical and xi=kx, then U_tilde(xi)=U_phys(xi/k) transforms (Delta_x+k^2)U_phys=0 into (Delta_xi+1)U_tilde=0. The plane wave remains exp(i xi dot d), with coefficient one. A physical radial displacement H_phys equals H_r/k; similarly K_phys=K_r/k. Since partial_|x|=k partial_r, every k cancels in the first and second wall identities. Also

    |x|(partial_|x|-ik)u_phys = r(partial_r-i)u_tilde,

so the outgoing condition is unchanged. The corollary is therefore precisely about the seed spheres of physical radii a/k,b/k and the stated auxiliary affine incidence. It supplies no theorem about the original globally fixed plane-wave problem or an equal-far-field physical pair.
