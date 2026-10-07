# Author A technical closure of three interfaces

This supplements UNIFORM_COMPLEX_INVERSE_AND_ANALYTICITY_003 without
changing its physical hypotheses or claims. It supplies explicit domains
for the boundary-normal estimate, both low-row normalizations, and the
holomorphic patching argument at complex centers. It is author mathematics,
not independent review or service acceptance.

## 1. Intermediate complex radius and both boundary normals

Fix a complex current Q in the chosen disk, one branch of log Q, and
s(x)=(1-x)log Q, r(x)=Q^(1-x). The fixed geometric norm is E_H and
w(x)=sigma+x Re log(1/Q), H=sigma+Re log(1/Q). Thus the meridian arguments
r(x)(mu+-sqrt(mu^2-1)) have absolute values in [exp(-H),exp(H)]. At the
potentially diagonal pole points +-r(x), the log-distance to the inner
annular boundary is at least sigma_min, uniformly in x and Q. The outer
distance is also uniformly positive. Fixed pole disks therefore remain
available for the symmetric divided differences, the removable potential
K=(J/M^2-1)/(4(1-mu^2)), and their finite derivatives. The branch of each
square root is the one near the seed value. Complex phases of r do not
move the arguments outside the annulus.

The outer conormal in (U2) is evaluated ONLY at X_1, with angular width H.
No additional exterior conormal at each intermediate r is being assumed.
At intermediate x the required operators are the potential multiplier
and the exact spherical Green kernels. Their finite rotated derivatives
are controlled by the SAME twelve derivatives of Phi on A_H and the
fixed pole disks. In the conormal proof at X_1 the inverse derivatives
are bounded finite products of the actual variational inverse and its
coefficient derivatives; each difference from the sphere contains one
small factor. The complete Leibniz rule keeps r differentiated inputs.
At r=4 the correct signature is

    Lambda_X1^+- -Lambda_b^+- : A_H^(17/4) -> A_H^(13/4).

Here 17/4=p+4 and 13/4=p+3. There is no estimate on an undifferentiated
A_H^(1/4) input that replaces this signature.

For clarity apply the Green construction first to the SCATTERED field
w^+- with inner datum -q_a^+-. The outgoing/incoming outer condition is
imposed on this field only, never on U^+-=q^+-+w^+-. In the gauge
y=e^(s/2) M^1/2 w, the full equation is

    y=D f-G(V_Phi y)+Z[(B_Phi-B0)y(1)],
    f=Q^1/2 M_Q^1/2(-q_a),

with the endpoint notation y(1) referring to x=1, s=0. The original
form uses y(0) in the s-coordinate; these denote the same outer trace.

Define Y_j by sup_(0<=x<=1)||y(x)||_(w(x),p+j), j=0,4.
The p+4 potential preserves that polynomial order; (U2) at r=4 maps
the outer y value to its needed order p+3 load. The exact Green and outer
lift bounds therefore make the perturbation O(eps_Phi) on Y_4 and Y_0.
Their Neumann inverse gives the uniform actual field estimate at BOTH
orders. It compares the complex geometry to the sphere at the SAME Q.

Differentiate the exact radial kernels ONCE with respect to s. The
original all-degree estimate then costs at most C(l+1), for either sign;
therefore D_s, G_s and Z_s map the just used data to the increasing-width
order p+3 space. For G_s the derivative has a jump only on s=s'; splitting
the integral at x'=x gives the same absolute kernel bound on each side.
The first derivative introduces no delta source. The endpoint x=0 and
x=1 one-sided limits exist in the corresponding A_sigma^(p+3) and
A_H^(p+3) spaces: verify on finite harmonics, then use uniform operator
bounds and density. This proves boundary normal control, not merely an
interior normal estimate away from the walls.

The exact conversion is

    partial_nu w|r
       =(r sqrt J_r)^-1 e^(-s/2) M_r^-1/2
          [y_s-(1/2+M_s/(2M))y], r=Q or 1.

Both normals point outward from their material. The shell's inner
outward normal has the opposite sign in Green's formula, but its value
term vanishes because the total inner trace is zero. The conversion
retains Q at the inner wall, the radial derivative of the gauge, and
all true normal/Jacobian factors. Add the actual incident derivative
partial_nu q^+- to obtain the TOTAL normal a^+-,b^+-. Its source
composition and all finite needed derivatives are bounded by X_L on the
same fixed larger compact. Taking a difference from the spherical problem
at the same Q in the resolvent equation and differentiated kernels gives
the linear O(eps_Phi+eps_source) factor at these boundary spaces. Finally
the spherical q0 problem has only l=0,3 and changes O(|Q-qbar|) with Q,
giving exactly (U4). No uncontrolled angular-tail normal derivative is
discarded in this passage.

## 2. Exact normalization of BOTH low rows and the high sequence

The original D_n(u) and the compatibility coordinates are defined in the
UNNORMALIZED Legendre basis P_l. Use that basis for the following exact
identities; its Hilbert norm is
sum exp(2sigma n)(n+1)^(-1/2)|h_n|^2. This is equivalent to the normalized
Y_l0 convention of A_sigma^(1/4), with the already fixed conversion.

For f=sum f_l P_l, put hatf_l=Q^-l f_l and d_n(u)=D_n(u)/qbar^(n+1).
The ENTIRE augmented output identification is

    N_(Q,u) f = (Q hatf_1, Q^2 hatf_2,
                       {Q^2 d_n(u)^-1 hatf_(n+3)}_(n>=0)).       (T1)

It equals (f_1,f_2,{f_(n+3)/D_n(Q,u)}), exactly. Thus the two low rows
can be estimated from the same full Q^-N transport as the high rows, then
multiplied by their finite powers Q,Q^2. Those finite powers change by
O(|Q-qbar|). Both coordinate functionals are bounded on A_sigma with
uniform constants for sigma in its compact interval. They were never
discarded or frozen at the wrong modulus.

If every high sequence is instead written in normalized Y_l0 coefficients,
the exact row n+3 to n shift includes the additional diagonal
sqrt((2n+7)/(2n+1)). It is bounded above and below, independent of Q,u,
and must be included in an exact normalized-coordinate matrix. It has
no effect on the small-perturbation estimate or holomorphy. Formula (T1)
in the original P_l convention avoids this extra notation altogether.

This also clarifies the telescoping comparison in U8-U11: first bound
Q^-N times the FULL h-block difference on A_sigma, then apply (T1).
The high normalizer contributes its bounded Q^2/d_n and the shift; the
low normalizer contributes its bounded Q,Q^2 factors. For the control
columns G_j-P_j use the same identification. Since P1,P2 have no high
coefficients, their seed low coordinates are exactly unchanged. All
finite-to-infinite and infinite-to-finite couplings remain in the operator
being estimated.

## 3. Norm-local holomorphy at COMPLEX centers and equality across widths

Let S_c be any complex state satisfying the strict uniform neighborhood
conditions of U1-U11, at current width H and modulus Q_c. Choose

    sigma_c=H-2delta-Re log(1/Q_c)

as a CONSTANT for this local construction. On
|log Q-log Q_c|<delta/8 and a sufficiently small E_H state ball, its
required terminal widths sigma_c+Re log(1/Q) lie strictly below H-delta.
The operator estimates U1-U11 apply at every such local state with
input width sigma_c: just use that state's permitted terminal width,
which is below the available geometric width H. Thus the complete
inverse has the same uniform bound on ONE FIXED Banach space throughout
this local complex ball. It is not obtained by returning to a real center.

In that fixed space, each finite harmonic matrix entry of the kernels,
compositions, projections and exact normalizer is holomorphic. The radial
integrals use the fixed x interval [0,1], with s(x,Q) holomorphic in Q;
the uniform Green bounds give the needed local domination. All denominators
and branches stay in their fixed domains. For finite input/output vectors
scalar Cauchy integrals give bounded Taylor coefficients of the operator.
Their norm bounds extend by density; the uniformly bounded operator
Cauchy remainder tends to zero in operator norm. Hence Ltilde is
norm-holomorphic, not merely entrywise analytic. Its inverse is locally
norm-holomorphic by the resolvent identity and U11. The same proof applies
to the forcing; the Laurent output then lands holomorphically in
E_(H-8delta) using its explicit reserved margins.

Suppose two such local choices use sigma_1 and sigma_2 at an overlapping
complex state. Both solutions belong to A_min(sigma1,sigma2) x C^2 and
solve the SAME complete coefficient equations. U11 also supplies the
inverse at this smaller width, with the same actual Q and actual sources.
Their difference is in its kernel, so h_A and both d_j agree exactly.
The full R recovery gives the same h_B. The fixed Laurent formulas,
including f0=B0 and dQ=Q(A0-B0), then give the same meridian increment;
no unrecorded gauge freedom is introduced. The forward exterior inverse
likewise identifies the resulting w. This proves equality across widths,
not merely equality of two zero sets or agreement to leading order.

Consequently each finite iteration is one holomorphic map on the common
external domain whose pointwise existence and uniform bounds were proved
by U17-U18. Local state radii may shrink with delta_n; the induction still
defines that map for every external parameter in the SAME fixed domain.
Uniform convergence into E_Hinfty permits Banach Cauchy integrals on
fixed compact parameter polydisks there. Re log Q appears only in norm
choices and is never treated as a holomorphic function. This closes the
norm-local versus common-domain distinction explicitly.

## Exact scope of this closure

These additions address all three requested interfaces without adding
physical hypotheses, a source control, a finite tail truncation, or an
extra parameter assumption. The carrying conclusion remains regularity
of the actual selected section and its normalized core. Branch extraction,
physical budget on that extracted branch, final lead freeze, independent
nonauthor reconstruction, and any whole-object verification are separate.
