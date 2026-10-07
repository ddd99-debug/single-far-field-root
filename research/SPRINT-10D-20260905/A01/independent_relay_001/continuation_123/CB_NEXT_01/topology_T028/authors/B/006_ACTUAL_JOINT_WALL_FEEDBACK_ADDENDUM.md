# B006: actual two-wall source pairing and mixed feedback

This addendum follows the current M005 task in the SAME T028 role. B000-B005 are unchanged; the cap-current route is not extended. AUTHOR_RESEARCH only. No matched base is assumed.

## 1. Fixed actual object

B is the ball of radius R=7/k. V_B is its complete coefficient-one p response, with the explicitly known punctured-space continuation. A is a smooth actual material containing0, compactly inside B, with connected exterior. U_A is its ACTUAL full p response. The continuation V_B on G_A is auxiliary until a wall condition is established; its explicit source singularity remains in A. Put

    a=partial_nuA U_A, b=partial_nuB V_B,
    F=U_A|B, tilde_b=partial_nuB U_A,
    r=f_A-f_B.

P_A,P_B denote outgoing Dirichlet solution maps on the respective complete exteriors; E=Tr_B P_A; G=the B-Dirichlet-to-far-field map; Lambda=the complete outgoing B DtN. Inner products are linear in the first argument. All normals point out of the materials. No density or eigenfunction coefficient is free.

## 2. Reconstruct the actual Green relation

For any outgoing Z on G_A, with far field z, Green's identity on the full exterior truncated by a large sphere gives

    int_A Z conjugate(a)
       =4pi z(d)-2ik int_S2 z conjugate(f_A).             (B8)

On A, U_A=0 and the fluid normal is -nu_A, giving the displayed sign. At infinity the pairing with conjugate(p) is +4pi z(d); the pairing with conjugate(s_A) is -2ik int z conjugate(f_A). The incident plane is never called outgoing. Applying the corresponding identity to U_A and its conjugate gives

    Im f_A(d)=k||f_A||^2/(4pi).

The same identity holds for the actual B response. Take Z=V_B-U_A, whose far field is -r and whose A trace is V_B. Subtracting the two actual optical identities yields

    Im int_A conjugate(a)V_B = k||r||^2.                 (B9)

This confirms M005 independently at its normalization. It is OLD optical curvature, not a new theorem. The complete AppendixA1-A5 (lines247-370) of inputs/c099/continuation_089/root_checks/USER_ATTACHMENT.md was read. Its c_k=k/(16pi^2) convention is not substituted for the present k/(4pi) convention. No old correctness label is a premise.

## 3. Both actual responses in the moving trace

U_A-V_B is outgoing outside B, with trace F. Therefore

    r=G F,    tilde_b=b+Lambda F.                        (B10)

For real normal speeds h_A,h_B, the Eulerian field derivatives with fixed p are -P_A(a h_A) and -P_B(b h_B). Differentiating the actual moving trace gives

    dot F=-E(a h_A)+tilde_b h_B,
    dot r=G[-E(a h_A)+b h_B]
         =G[dot F-h_B Lambda F].                       (B11)

Thus tilde_b cannot replace b in the physical far-field derivative away from F=0. Let e=dot F+F be the ACTUAL trace-correction error and m=G(h_B Lambda F). Then

    dot r=-r+G e-m,
    (1/2) d/dt ||r||^2
      =-||r||^2+Re<r,G e>-Re<r,m>.                     (B12)

No norm equivalence between trace and far field has been used.

## 4. A complete actual correlation for the mixed term

Write Lambda=L+iJ, where L=(Lambda+Lambda*)/2 and J=(Lambda-Lambda*)/(2i). Full outgoing Green flux, polarized in its two boundary data, gives J=k G*G with boundary inner product on B. For real h_B,

    Re<r,m>=(1/k) Re<JF,h_B Lambda F>_B
           =(1/k) int_B h_B Re[(JF)conjugate(LF)].       (B13)

The discarded part is purely imaginary, namely -i int h_B|JF|^2. Equation(B13) is the complete correlation required in(B12), evaluated on the SAME F=U_A|B. It is not a free tangent-plane model, a shell coefficient, or a flux sign imposed on the total field.

This produces a specific source-coherent density

    sigma_F=(1/k) Re[(JF)conjugate(LF)].

It may be signed. Positivity of J alone does not bound int h_B sigma_F in the required direction. An absolute-value attempt gives only

    |Re<r,m>| <= (1/k)||h_B||_infinity ||JF||_2 ||LF||_2. (B14)

Those are norms of the actual response. No estimate relates this right side to a sufficiently small multiple of ||r||^2 here. Replacing either factor by an arbitrary normal density would lose the task's source correlation.

## 5. Exact sign for one lawful trial, and its unpaid compatibility

As an infinitesimal trial at the FIXED B, take a constant real normal speed h_B=H. This does not select a new radius or perform a radius scan. The ball's full spectral multipliers are

    lambda_l=k h_l'(kR)/h_l(kR).

The positive finite polynomial for |h_l(t)|^2, derived in the fully read C098 proof, gives

    Re lambda_l=-(1/R)
      [sum_(m=0)^l (m+1)c_lm (kR)^(-2m-2)] /
      [sum_(m=0)^l c_lm (kR)^(-2m-2)],
    -(l+1)/R <= Re lambda_l <= -1/R,

where every c_lm>0. All angular orders and all m-degeneracies remain. Since constant H commutes with the ball operators,

    Re<r,m>=H sum_(l,m) Re(lambda_l)|r_lm|^2.            (B15)

Hence an inward constant H<0 is FAVORABLE for this actual mixed correlation:

    Re<r,m> >= |H| ||r||^2/R.

For actually realizable real speeds, (B12) would consequently yield

    (1/2) d/dt ||r||^2
       <= -(1+|H|/R)||r||^2+Re<r,G e>.                  (B16)

This does not certify a correction: the actual real h_A producing a suitably small e has NOT been supplied. For nonconstant inward speeds, multiplication by h_B does not commute with L or J; their pointwise sign is not enough to infer(B15). The all-mode mixed term has been controlled for this trial direction, but its geometrically realizable trace equation remains unpaid.

## 6. Test that missing real compatibility using the actual B source

The stronger full-secant target dot r=-r requires

    E(a h_A)=F+b h_B.                                   (B17)

Let Z_B=P_B(b h_B), with far field z_B. If(B17) holds, Z_B has the continuation to G_A forced by the equality with the actual A solution. For a constant H this continuation is explicitly paid independently:

    Z_B=-H partial_R V_B.

This is the derivative of the complete exact sphere response; it is homogeneous on punctured space and has the correct -b shape derivative on B. Its singularity remains in A. The unique A-side boundary preimage in(B17) is therefore

    a h_A=-V_B-H partial_R V_B on A.                    (B18)

For a nonzero a, the exact transverse real-wall condition is

    tau_H(x)=Im[conjugate(a)(V_B+H partial_R V_B)]=0.    (B19)

At every zero of a one additionally needs V_B+H partial_R V_B=0, and the quotient defining h_A must extend with the required real regularity. Normal zeros are not divided away.

Applying(B8) to Z_B and to the actual B response gives

    Im int_A conjugate(a) Z_B=-2k Re<z_B,r>.

Thus(B17) has the necessary condition

    2 Re<z_B,r>=-||r||^2.                               (B20)

This agrees exactly with OLD C089 AppendixA3; it is not newly claimed. For the present actual constant-speed source, z_B=-H partial_R f_B, so

    int_A tau_H=k||r||^2-2k H C_A,
    C_A=Re<partial_R f_B,r>.                            (B21)

This is a usable trial split, but it remains a necessary condition:

- If C_A>=0 and r!=0, no inward constant H<0 can satisfy(B19), since its integral is strictly positive.
- If C_A<0, the ONLY possible constant H is H*=||r||^2/(2C_A)<0. Even at H*, only the integral cancels; the actual full function tau_H* and the normal-zero conditions remain.

The original source fixes partial_R f_B completely. In real orthonormal spherical harmonics, including every l,m,

    (partial_R f_B)_lm=4pi Y_lm(d)/[(kR)^2 h_l(kR)^2].   (B22)

It follows by differentiating f_B,lm=(4pi i/k)Y_lm(d)j_l(kR)/h_l(kR) and using the exact Wronskian. But r contains the full ACTUAL U_A response. No sign or useful lower bound for C_A was obtained from the available source relation. The unweighted optical identity does not determine this differently weighted all-mode correlation.

## 7. Exact first unsupported arrow after the attempted estimates

The mixed term itself admits the full correlation(B13) and the favorable inward-constant trial(B15). The missing arrow is an ACTUAL real two-wall correction satisfying the full transverse/source condition, with the trace error and geometric cost small enough for(B12). In the paid constant-speed full-secant trial this is precisely the pointwise condition(B19), after(B21) fixes or excludes H, together with its normal-zero and regularity requirements. No sign estimate for C_A or cancellation estimate for the remaining tau_H* has been proved.

Consequently this addendum supplies no non-diagonal corrected state, near-root, geometric gain, inverse or contraction trajectory. It does not promote an isolated norm identity to the task result. The exact first source-specific cancellation attempt stops at the actual pointwise transverse function; a scalar optical cancellation is insufficient.

## Reproduction

Read M005 FULL, AppendixA1-A5 of the named C089 attachment in its own convention, and the positive Hankel polynomial derivation in the C098 proof. Reconstruct(B8)-(B22) by Green's formula, fixed-incidence shape differentiation and the complete sphere multipliers. No numerical experiment, new radius, source change, mode truncation, adjoint at an invented matched state, service call or independent verification was used. These are author calculations, with standard and old portions explicitly identified.
