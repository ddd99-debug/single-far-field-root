# What the conjugation defect does to the actual source

Status: UNVERIFIED AUTHOR DERIVATION. Companion to INITIAL_MATRIX_DERIVATION.md; no native fact is asserted. Same complete smooth CB nesting, complete eigenspace, original k,d, and FF4 normalization. Every formula below is either derived here or in the single accompanying full matrix derivation; these two notes form one author argument, not separate unverified predecessor claims.

## The real admissible space and the defect modulo its image

Write P_j=R_j+iH_j, where H_j is entire and R_j is real on real points. Let A⊂R^m be the real coefficient space for which Σa_jR_j has an entire extension. If z=a+ib and P_z extends entirely, then

    Re P_z=R_a-H_b,    Im P_z=R_b+H_a.

Subtracting the known entire H terms proves a,b∈A; the converse follows from the same equations. Thus E_ent=A+iA in coefficient coordinates. This calculation uses general smooth complete walls. C020 S2/P2 proves the same algebra in its stated smooth radial-ball setting and is acknowledged as prior work, not used to infer broader hypotheses.

The map P:E_C→solutions(D_+) is injective. To recall the local justification, Pv=0 implies the outer layer is zero in D_+, has zero exterior Dirichlet trace, and hence is zero in its connected exterior by outgoing uniqueness. Its normal jump then gives q_v^+=0; the shell field has zero Cauchy data on Γ_+, so zero extension and unique continuation give v=0. This is also the technique in verified fact b94bf5a4f5a56f58, whose complete proof was read.

Let I=P(E_ent), and let C_0 denote ordinary conjugation of functions. The anti-linear involution J on I is J(Pv)=P(conjugate(v)). Directly from Φ-conjugate(Φ)=2i Im Φ,

    J(Pv)=C_0(Pv)+2iH_(conjugate(v)).                    (7)

Let π be the quotient map from the vector space of entire Helmholtz fields to its quotient by I. For the linear map H:E_ent→entire fields, the exact quotient identity is

    πH_v=-(1/(2i))π C_0 J(Pv).                          (8)

It follows just by rewriting (7) with conjugate(v); in particular

    dim range(πH)=dim I-dim(I∩C_0 I).                   (9)

Indeed the kernel, in I coordinates, is J(I∩C_0 I); the anti-linear bijection J preserves complex dimension. Equation (9) is a dimension identity for this very defect, not a restriction proving it is zero or small. Ordinary conjugation need not act on the quotient by I, since I need not be conjugation invariant. We do not make that ill-defined quotient operation.

Let H_sm be the space of entire Herglotz waves with smooth angular density. It is conjugation invariant, and H(E_ent)⊂H_sm. Equation (7) shows that J preserves I∩H_sm. Therefore J induces ordinary conjugation after mapping I/(I∩H_sm) into entire fields modulo H_sm. For a unit plane in I, the two classes of p_d and p_-d are independent. This recovers only the known two-real-direction requirement; it does not create another direction or force the smooth correction to belong to I.

The integrated version of (7) is exactly equations (4) and (6) in the matrix note. It controls the sine-kernel Gramian; it does not control A_N=(Y_N-Y_N^*)/(2i). Merely recording the range defect in (8) supplies no norm estimate for A_N.

## Check the consumer on the actual physical source

Now suppose the ORIGINAL two full far fields agree for p_d=exp(ikd·x), with coefficient one. This is a conditional calculation, not an assertion that such a pair exists. Let v=U_-|Ω. It is in the complete E_C; the outer trace q_v^+ is then the actual outer obstacle trace q_+[p_d], not an unrelated derivative of a nonzero residual on Γ_+.

Extension of U_+ by zero through D_+ has source q_+[p_d]δ_(Γ_+). Comparing with the outgoing single layer gives

    P(v)=p_d in D_+,    b_v=S_-q_v^-=-s_- in G_-,
    Q_v=-F,            M=c_k∫_(S²)|F|².

Here F is the common FF4 far field. It cannot vanish identically: Rellich and connected exterior would give s=0 and then p_d=0 on the nonempty original wall, contrary to |p_d|=1. Thus M>0.

For every sphere polynomial f the complete cross entry has f(D)P(v)=f(d)p_d. Hence C_v(f)=C_v(1)f(d)=Mf(d), because the whole zero wall gives L_v(1)=0 and C_v(1)=G_v(1)=M. Equivalently, moving the flux to infinity yields

    L_v(f)=c_k∫_(S²)f(ω)|F(ω)|²dω-Mf(d).               (10)

All constants are in FF4. In particular the consumer's actual number is

    D_L=L_v(1-d·ω)
       =c_k∫_(S²)(1-d·ω)|F(ω)|²dω>0.                  (11)

The strict inequality does not follow merely from M>0 for an arbitrary measure: it uses that the actual F is continuous and nonzero on a nonempty sphere open set, which cannot be supported at d. No second illumination is assumed.

There is also an exact original-wall version of the same check. On either complete wall, the zero Dirichlet trace gives ∂_d v=(d·ν_±)q_v^±. The flux at that wall is therefore

    L_v(d·ω)=(1/(2k))∫_(Γ_±)(d·ν_±)|q_v^±|²,
    D_L=-(1/(2k))∫_(Γ_±)(d·ν_±)|q_v^±|²>0.             (12)

Both physical normals and both entire walls are retained. Equation (12) is the axial Ward balance already represented in MATH003, not a new sign for arbitrary shell vectors.

For P_N^+=((1+d·ω)/2)^N and N≥1, (10) says exactly

    C_v(P_N^+)=M,
    L_v(P_N^+)=G_v(P_N^+)-M→-M.                        (13)

The smooth term tends to zero by (5). Also P_N^+≤P_1^+, so

    L_v(P_N^+)≤-D_L/2.

This checks the actual consumer, including strict D_L and normalization. It does NOT prove the desired producer L_v(P_N)→0 or a finite-N lower separator. The complete compatibility identities under the hypothetical match reproduce the nonzero atom exactly.

## The opposite source does not acquire conditional positivity

For a polynomial f put f^r(ω)=f(-ω). Conjugation reverses D and the sign of the Hermitian flux. More explicitly,

    B(conjugate(u),conjugate(w))=-conjugate(B(u,w)),
    f(D)conjugate(v)=conjugate(conjugate(f)(-D)v).

Together with the Hermitian polynomial transfer, these give

    L_(conjugate(v))(f)=-L_v(f^r).                      (14)

Applying (10), and using Q_(conjugate(v))(ω)=conjugate(Q_v(-ω)), gives

    L_(conjugate(v))(f)
       =Mf(-d)-c_k∫_(S²)f(ω)|Q_(conjugate(v))(ω)|²dω,
    C_(conjugate(v))(f)
       =2c_k∫_(S²)f(ω)|Q_(conjugate(v))(ω)|²dω-Mf(-d). (15)

Thus on the opposite detector P_N^-, the cross term tends to -M, exactly canceling the +M of (13) in the polarized conjugation identity. There is no requirement that C_N be positive semidefinite.

If R is a nonzero sphere polynomial with R(-d)=0, then (15) gives

    L_(conjugate(v))(|R|²)
       =-c_k∫_(S²)|R|²|Q_(conjugate(v))|²<0.            (16)

For strictness, a nonzero polynomial restriction cannot vanish on a sphere open set: in a coordinate chart it is real analytic, so vanishing on an open set would make it identically zero. The continuous nonzero Q is nonzero on an open set. This proves the integral positive.

The conjugate shell field therefore does NOT satisfy CPP at -d. Its actual entire incident field is p_-d+2iH_(conjugate(v)), not p_-d alone. Omitting that smooth incident correction would incorrectly transfer conditional positivity and manufacture a contradiction. This is precisely how the radiation defect pays the integrated conjugate pairing.

## Relation to C087 and the first unpaid term

C087 REQ3 §§4–5 concerns the relative energy form on the Helmholtz solution space with zero inner trace. For φ in the full E and ψ in that solution space, Green's identity gives its polarized volume form as ∫_(Γ_+)∂_(ν_+)φ conjugate(ψ), which vanishes by the second Green identity and both zero inner traces. Thus the whole E is in the radical. That observation is rechecked here for comparison; the historical manuscript is not adopted as a verified fact.

Our nonzero A_N is not removed by that radical assertion. The differentiated field T_Nψ generally has nonzero inner trace and does not belong to the zero-inner-trace test space of the relative form. Projecting the entire E away would also remove v in (10). Verified fact 2abf707933a28273 supplies the separately accepted version of the actual source obstruction for the finite-codimension route; it does not estimate A_N.

The remaining producer is precisely an estimate or source-sensitive restriction on the cosine transfer A_N for actual compatible complete-wall eigentraces, beyond (1), (6), and (7). The next file tests the claim that finite-dimensional entire admissibility plus the conjugation/radiation algebra alone provides such a restriction.
