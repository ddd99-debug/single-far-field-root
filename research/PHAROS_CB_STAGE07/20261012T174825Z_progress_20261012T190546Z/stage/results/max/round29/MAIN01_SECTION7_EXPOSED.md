## 7. Executed spatially weighted derivative test: its exact source cost

18:38UTC continuation, AUTHOR/UNVERIFIED. The constant-coefficient
radiation radical in A29 does not apply automatically to a spatially
weighted test. Here is the actual calculation for that next attempt,
including the forcing which must enter the proposed opposite estimate.
The overlap search returned the old complete localization/gauge and
support-plane calculations (including e1a550f65eb9c368, a47c11bc04d476f2
and max19's exposed current cancellation). This is their specific
derivative-current interface, not a novelty or acceptance claim.

Let Y be a smooth real vector field equal to d outside a fixed ball,
let c=Y.d, and put

    D_Y=Y.grad-ik c,   v_Y=D_Y U=D_Y s.

The equality follows pointwise from D_Y p=0, including variable Y.
Thus v_Y is outgoing near infinity, with far field
ik[(omega-d).d]F=-F_d. In the own exterior it has the FULL forcing

 f_Y^vol = L v_Y = [L,D_Y]U
   =2 (partial_i Y_l) partial_i partial_l U
      +(Delta Y_l)partial_l U
      -2ik partial_i c partial_i U-ik(Delta c)U.           (15)

Repeated Euclidean indices are summed. This forcing is compactly
supported. Its contribution from p is exactly zero: the two Hessian/
gradient terms cancel, as do the two Laplacian terms. Neither that
cancellation nor the outgoing far field says that the forcing on s
is zero. Formula (15) includes every finite deformation region.

On the complete ORIGINAL wall, set h_Y=Y.nu and Y_T=Y-h_Y nu.
The original zero trace gives

    f_Y=h_Y q,
    g_Y=Y_T.grad_Gamma q
          +[nu.DY.nu-H h_Y-ik c]q.                       (16)

In particular nu.DY.nu is retained for a non-Killing Y. Applying Green
to the inhomogeneous v_Y on the actual own exterior gives

 E_D = integral_Gamma h_Y[J_q.Y_T-k c|q|^2]
                      + Im integral_G conjugate(v_Y) f_Y^vol. (17)

Here E_D=k/(16pi^2) integral k^2(1-d.omega)^2|F|^2 is fixed
by the unchanged far field. To check the sign, the imaginary part of
integral conjugate(v_Y)Lv_Y is the outer outgoing flux minus
Im integral_Gamma conjugate(f_Y)g_Y. The real curvature and normal-DY
terms in (16) vanish only AFTER taking this imaginary part. All whole
walls and all own-fluid pieces remain in (17).

This puts a spatially weighted attempt beyond A's constant-coefficient
radical into an explicit, source-correct form. The term needing an
independent estimate is the last integral of (17), not an unspecified
change of the far-field norm. It cannot be removed by calling D_Y a
mathematical test rather than a new illumination.

One possible simplification can now be tested completely. Take
Y=chi d, with real smooth chi=1 near infinity, and set
v=(d.grad-ik)U. Then v_Y=chi v and

    f_Y^vol=2 grad chi.grad v+(Delta chi)v,
    Im integral conjugate(v_Y)f_Y^vol
       = integral_G grad(chi^2).Im(conjugate(v)grad v).    (18)

Since div Im(conjugate(v)grad v)=0, the complete flux theorem gives

    Im integral conjugate(v_Y)f_Y^vol
       =E_D-integral_Gamma chi^2
                                  Im(conjugate(f_v)g_v). (19)

Thus the attempted scalar localization of the derivative current
returns exactly (17), not a positive correction. Its direct estimate

 |Im integral conjugate(v_Y)f_Y^vol|
   <=2 ||chi v||_(L2(supp grad chi))
           ||grad chi.grad v||_(L2(supp grad chi))         (20)

is legitimate for the ACTUAL source, but supplies no small coefficient
relative to E_D or Fwd. Shrinking the collar increases grad chi and
does not replace this complete norm by the accepted pressure. For
two own exteriors, the common-field parts of (18) cancel on E;
the symmetric-difference and hidden-fluid parts retain their actual
fields. No sign is gained by subtracting the two copies.

This specifically settles the scalar-cutoff version of the proposed
weighted test. It does not settle anisotropic Y, a geometry-dependent
adjoint construction, or the real joint DtN comparison. The continuing
hard question is an independent bound for the combined full load in
(17), using those original-pair constraints; a choice of chi alone
does not provide it.


