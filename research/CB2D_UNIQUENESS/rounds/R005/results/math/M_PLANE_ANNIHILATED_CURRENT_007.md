# M007: plane-annihilated outgoing current on the actual common-zero component

R005 AUTHOR_RESEARCH. This is a main second-cycle calculation using the ORIGINAL coefficient-one plane, original U and U#, and the same S. It is a tested weighted-current route toward mixed exclusion, not a claim that M is proved. No auxiliary physical field is illuminated or matched: the differentiated field below is a mathematical derivative of the existing actual field.

## Definitions and exact statement

Use z=x+iy, w=x-iy, d=(cos alpha,sin alpha),
lambda=(ik/2)exp(-i alpha), eta=(ik/2)exp(i alpha),
so lambda eta=-k^2/4 and p=exp(lambda z+eta w).
On the original logarithmic source charts let
  a=(partial_z-lambda)U,
  a#=(partial_w+eta)U#.
The latter is precisely the reflected phase of a because conjugate(lambda)=-eta. Both solve the same Helmholtz equation; only a is outgoing on the physical exterior, since the differential operator annihilates the original p exactly.

For any Helmholtz pair f,g define the closed characteristic current
  alpha(f,g)=(g f_z-f g_z)dz+(f g_w-g f_w)dw.
Its closedness follows directly from f_zw=-k^2 f/4 and the same equation for g.

On the SAME actual normalized common-zero S, put
  Q=U_z U#_w, Phi=lambda z-eta w, W=exp(-2 Phi).
Then the exact restriction is
  alpha(a,a#)|S=dQ-2Q dPhi,
  W alpha(a,a#)|S=d(WQ).                              (1)
This holds through critical points and zeros of Q; no division by a derivative is used. Consequently every compact closed loop in S has weighted-current period zero. No end regularity, projection properness, global finite sheet count or integrability of actual N is needed for this compact-loop statement.

## Direct computation

On S, U=U#=0, hence
  a=U_z, a#=U#_w,
  a_z=U_zz-lambda U_z, a_w=-lambda U_w,
  a#_z=eta U#_z, a#_w=U#_ww+eta U#_w.
Also
  dQ=U_zz U#_w dz+U_z U#_ww dw,
because the two mixed derivatives vanish on S.

Substitution into alpha gives dQ plus
  (-lambda Q-eta U_z U#_z)dz
    +(eta Q+lambda U_w U#_w)dw.
The tangent identities dU=dU#=0 give
  U#_z dz=-U#_w dw,  U_w dw=-U_z dz.
Thus the two extra mixed terms become another -lambda Q dz and another +eta Q dw. This proves the first equation in (1), and the integrating factor proves the second. These equalities are equalities of holomorphic one-forms on S, so they persist across isolated singular projection points by continuity. They do not cross the original source walls.

The complete original source terms enter a and a# through differentiation of U and U#. None is replaced by a free density or removed in the derivation. The only new special ingredient is the constant plane-annihilator, whose outgoing property would fail for an arbitrary Herglotz input.

## Physical complete-wall consequence and exact sign

On any complete physical zero wall of the same actual U, oriented counterclockwise with material-to-fluid normal nu=-i tau, one has
  U_z=(q/2)(nu_x-i nu_y), U#_w=conjugate(U_z),
  Q=|q|^2/4.
Let t=d_perp dot x with d_perp=(-sin alpha,cos alpha). Then Phi=-k t is real, W=exp(2kt)>0, and dt/ds=d dot nu.

For a physical pair a,a#=conjugate(a), direct substitution of dz=tau ds and dw=conjugate(tau)ds gives
  alpha(a,a#)=-2 Im(conjugate(a) partial_nu a) ds.
Therefore (1), interpreted with the same one-sided source traces when this is the inner wall, gives the pointwise formula
  j_a dot nu := Im(conjugate(a) partial_nu a)
       =-(1/8) partial_s |q|^2 -(k/4)(d dot nu)|q|^2,       (2)
and
  W (j_a dot nu)=-(1/8) partial_s(W |q|^2).                 (3)
In particular the complete closed wall satisfies
  integral_Gamma W (j_a dot nu)ds=0.                       (4)
This is a positive REAL weight on a physical wall only. It is generally complex on an off-diagonal mixed cycle.

For the original source normalization,
  s(x)=exp(i pi/4) exp(ikr) F(theta)/sqrt(8 pi k r)
           +O(r^(-3/2)).
The derivative field a has far-field amplitude
  F_a(theta)=(ik/2)(exp(-i theta)-exp(-i alpha))F(theta).
It is nonzero: F is continuous/analytic and nonzero, and cannot be supported at the single direction alpha. The outgoing flux calculation on an exterior truncation therefore gives
  integral_Gamma j_a dot nu ds=(1/(8pi)) integral |F_a|^2 dtheta>0. (5)
The sign uses the material normal: the inner boundary normal for the exterior domain is -nu. Equations (2) and (5) recover the ordinary radiation-pressure identity. That unweighted consequence is REUSE, not a new uniqueness finding.

## Exact failure of a proposed weighted-positivity closure

A possible route was to combine the positive physical W with outgoing radiation to infer that the weighted flux in (4) is strictly positive for nonzero a. Equations (4)-(5) refute that inference ON THE ORIGINAL ACTUAL FIELD itself: a is nonzero and outgoing, its unweighted flux is strictly positive, but this particular weighted flux is exactly zero.

No new example, incidence, source optimization or obstacle construction was needed. Outgoing positivity is an unweighted global flux law. Multiplying by a nonconstant positive W introduces a volume current term:
  div(W j_a)=grad W dot j_a,
since div j_a=0.
This term has no fixed sign and cannot be dropped in a weighted Green identity. The same issue prevents interpreting the weighted imaginary part of a conjugated exterior DtN map as automatically positive definite.

On a compact mixed correspondence, (1) is a valid additional current representation, but its weight is complex and its source endpoints retain their full off-diagonal data. The zero period is a consequence of the two phase equations and the PDE; without a new source-specific sign or cancellation it is not an independent exclusion. No conclusion about mu(Mixed) follows merely by averaging (1).

## Next usable input and limitations

This calculation pays exactly where the original plane permits a genuinely outgoing derivative field and why the most direct weighted-current positivity attack still fails. It supplies a global same-S exact one-form, without assuming every end is a puncture or every actual loop is a radial deck loop. To turn it into M, one would need a new control of the complete off-diagonal weighted source current or its volume term. Neither optical positivity nor the physical positive weight supplies that control.

General M, N2, X2 and CB2D remain unproved. C's separately frozen proof does not depend on this calculation. Reproduce the characteristic derivatives, the tangent identities, the physical normal sign and the fixed source far-field constant. All constants come from the original source representation already read; no new external asymptotic is imported.

