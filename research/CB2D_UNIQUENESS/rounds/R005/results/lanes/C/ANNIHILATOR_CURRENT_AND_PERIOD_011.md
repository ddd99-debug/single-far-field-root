# R005 C011: the plane annihilator also annihilates the original-plane period

Status: AUTHOR_RESEARCH. This is an author reconstruction of main M007, together with an additional exact current calculation relating it to C008/C010. No nonauthor review is claimed or read. The objects are the original coefficient-one p, actual U, q, U#, and the same normalized S. No auxiliary illumination is used.

## Hypotheses and notation

Write z=x+iy, w=x-iy, lambda=(ik/2)exp(-i alpha), eta=(ik/2)exp(i alpha), lambda eta=-k^2/4, and p=exp(lambda z+eta w). Thus U_zw=lambda eta U. For two Helmholtz solutions let

    alpha(f,g)=(g f_z-f g_z)dz+(f g_w-g f_w)dw.

This form is closed: its exterior derivative is 2(f g_zw-g f_zw)dz wedge dw=0. All identities below hold on each original source chart and agree on the actual logarithmic cover. No crossing of a source wall is inferred from holomorphy on its fluid side.

## 1. Independent reconstruction of M007

Let a=U_z-lambda U and a#=U#_w+eta U#. Reflection gives precisely this a#, because conjugate(lambda)=-eta. On S, U=U#=0 and both mixed second derivatives vanish. Consequently

    a=U_z, a#=U#_w,
    a_z=U_zz-lambda U_z, a_w=-lambda U_w,
    a#_z=eta U#_z, a#_w=U#_ww+eta U#_w.

For Q=U_z U#_w and Phi=lambda z-eta w, direct substitution gives

    alpha(a,a#)=dQ
       +(-lambda Q-eta U_z U#_z)dz
       +(eta Q+lambda U_w U#_w)dw.

The tangent identities U#_z dz=-U#_w dw and U_w dw=-U_z dz change the last two cross terms into -lambda Q dz+eta Q dw. Hence

    alpha(a,a#)|S=dQ-2Q dPhi,
    exp(-2Phi)alpha(a,a#)|S=d(exp(-2Phi)Q).             (1)

No derivative was divided out. The calculation therefore holds at critical projection points and at zeros of Q by holomorphic continuity on the normalization.

On a physical complete wall, with counterclockwise tangent tau and material-to-fluid normal nu=(tau_y,-tau_x),

    U_z=(q/2)(nu_x-i nu_y), Q=|q|^2/4.

Set t=(-sin alpha,cos alpha) dot x. Then Phi=-kt and t_s=d dot nu. Directly expressing dz,dw in the tangent frame gives

    alpha(a,a#)=-2 Im(conjugate(a) partial_nu a)ds.

Thus, putting j_a=Im(conjugate(a) grad a) and W=exp(2kt),

    j_a dot nu=-(1/8)(|q|^2)_s-(k/4)(d dot nu)|q|^2,
    W j_a dot nu=-(1/8)(W|q|^2)_s.                   (2)

These constants and signs agree with M007. In particular the complete-wall weighted flux is zero.

Since (partial_z-lambda)p=0, the field a is the same derivative applied to the original scattered field. Differentiating its actual smooth-source far-field expansion gives

    F_a(theta)=(ik/2)(exp(-i theta)-exp(-i alpha))F(theta).

The outgoing flux constant is 1/(8pi): the leading amplitude is exp(i pi/4)F_a/sqrt(8pi k), and multiplication by the radial phase derivative k gives this value. In the exterior divergence theorem the inner boundary normal is -nu, so

    integral_Gamma j_a dot nu ds=||F_a||_2^2/(8pi)>0.  (3)

The original F is nonzero and continuous, and cannot be supported at the single angle alpha. Nonzero follows already from exterior uniqueness for an outgoing zero far-field: otherwise U=p in the exterior, contrary to the zero wall. Thus the strict sign in (3) is valid.

Equations (2)-(3) do not contradict each other. The nonconstant physical weight contributes div(W j_a)=grad W dot j_a, whose volume integral must be retained. Moreover W is generally complex on a mixed curve. No positive weighted exterior DtN claim follows. On the ambient two-complex-dimensional source chart, W alpha(a,a#) is generally NOT closed: its derivative is dW wedge alpha(a,a#). Its exactness in (1) is a restriction to S. This distinction prevents transporting its zero period through arbitrary ambient fluid homologies.

## 2. Exact cancellation of the original-plane period

Let g=p^{-1}; then g_z=-lambda g and g_w=-eta g. A direct ambient calculation gives the stronger identity

    alpha((partial_z-lambda)U,g)
       =d[g(U_z+lambda U)].                          (4)

Indeed the dz coefficient on either side is g(U_zz-lambda^2 U). The dw coefficient of the left side is

    g(-U_zw-eta U_z+lambda U_w+lambda eta U)
       =g(lambda U_w-eta U_z),

which is also the dw coefficient of the right side because U_zw=lambda eta U. The full U, including every source remainder and its actual sheet dependence, occurs in the primitive. No source term has been discarded.

On S this becomes alpha(a,p^{-1})=d(p^{-1}U_z). In particular its period on a closed actual loop is zero, including the compact mixed loop of C008 whenever its stipulated closed lifts exist. The primitive returns to its initial value on that loop; if a path does not close on the actual source cover, its endpoint difference must instead be retained.

Equivalently,

    alpha(U_z,p^{-1})
       =lambda alpha(U,p^{-1})+d[p^{-1}(U_z+lambda U)]. (5)

For a degree-one loop from C008, the original period is -iF(d), so the U_z period is -i lambda F(d). Subtracting lambda U to make an outgoing plane-annihilated field subtracts exactly that same period. Its vanishing does not force F(d)=0. The far-field explanation is the exact zero F_a(d)=0, while the unweighted quadratic norm ||F_a||_2 remains positive.

The second characteristic direction has the companion identity

    alpha((partial_w-eta)U,p^{-1})
       =-d[p^{-1}(U_w+eta U)].                       (6)

To check it, both dz coefficients are g(lambda U_w-eta U_z), and both dw coefficients are g(-U_ww+eta^2 U).

More generally, for every finite constant-coefficient polynomial P(X,Y), polynomial division gives

    P(X,Y)=P(lambda,eta)+(X-lambda)A(X,Y)+(Y-eta)B(X,Y).

Applying (4) and (6) to A(partial)U and B(partial)U, which still solve the same PDE, yields

    [alpha(P(partial)U,p^{-1})]
       =P(lambda,eta)[alpha(U,p^{-1})]               (7)

in the closed-form period space of the actual source cover. Explicitly the difference is the differential of

    p^{-1}[(partial_z+lambda)A(partial)U
               -(partial_w+eta)B(partial)U].

Thus every finite constant-coefficient derivative that kills the original plane also kills this particular original-plane period. Equation (7) is an exact restriction on this mechanism, not a claim about variable-coefficient multipliers or all possible source currents.

## 3. Relation to the full mixed jump calculation

C010 retains the complete Cauchy/Hardy jump, moving source endpoint and the full-wall increments of the interior/source branch. Its result is

    integral_C 2p^{-1}U_z dz
       =-integral_C 2p^{-1}U_w dw=-iF(d).             (8)

The equality in (8) is dU=0 on S. It is not an exactness assertion for either side. The nonzero period survives the full original source insertion. By contrast (4) is an ambient exactness assertion for a DIFFERENT pair, namely (a,p^{-1}), and the change of pair subtracts the nonzero period as shown in (5).

Adding the exact form (1) to a constant multiple of alpha(U,p^{-1}) cannot eliminate the latter period: it leaves that same multiple of -iF(d). The quadratic weighted current and the linear original-plane current have not been shown cohomologous, and their formulas give no such identification. Their physical restrictions also measure different quantities: forward complex amplitude versus the differentiated outgoing quadratic norm. The plane annihilator makes the forward amplitude zero at precisely the angle used by the original-plane current.

Consequently M007 and C008/C010 do not by themselves provide a new sign contradiction on a compact degree-one mixed cycle. They supply compatible exact identities, with the cancellation (5) locating why this particular attempted combination loses the source obstruction.

## First unpaid arrow, executable continuation and scope

The first unpaid arrow of the compact-cycle route remains a bound or sign on the full off-diagonal composition/arc correlation in C010, beyond the two common-zero equations. A concrete next calculation is to retain both characteristic variables in the pulled-back interior Cauchy data and determine whether a reflection continuation across the fixed outer oval constrains that correlation on the inner cycle. Such a calculation must prove, rather than assume, compact-side existence and continuation through any relevant collar. The identities above already rule out replacing that task by a finite constant-coefficient annihilator paired with p^{-1}.

M007 is mathematically consistent under its stated hypotheses; this is author checking only. Neither M nor N2 nor X2 nor the full uniqueness theorem is proved here. No assertion is made about hidden fluid equality or the currently independent C review. Reproduce all coefficients of (1), (4), (6), the material-normal sign, and the far-field factor. The complete M007 and C010 bodies were read and their file hashes/ranges logged. No external result is imported by this direct computation.
