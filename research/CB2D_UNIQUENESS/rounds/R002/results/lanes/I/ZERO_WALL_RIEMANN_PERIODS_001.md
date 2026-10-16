# Actual zero-wall Riemann periods and the two-endpoint continuation problem

RH_MODE=RETHLAS_ONLY. Lane I author calculation. This is a new exact interface between the complete original source and legal local complex zero-wall continuation. It does not assert the missing global continuation.

## Statement and scope

Let U=p+s be an original actual total field and let Gamma be a complete real-analytic Jordan zero wall such that U is defined and analytic in a full neighborhood of Gamma. In N2 the hypothetical outer wall Gamma_+ meets these hypotheses by INTERFACE_CHECK.md; no such hypothesis is added to Gamma_-.

Orient Gamma counterclockwise about its bounded interior; nu is the normal from that interior to its exterior. Write z=x+iy, w=x-iy, and kappa²=k²/4. The complexified equation is

    U_zw+kappa² U=0.

Near Gamma its complexification is w=S(z), where S is the local analytic Schwarz function; local branches and their inverse are sufficient. Let

    R_P(z,w)=J_0(k sqrt((z-zP)(w-wP)))
            =sum_{j>=0}[-k²(z-zP)(w-wP)/4]^j/(j!)².

The power series, not a chosen square root, defines R_P as an entire function of (z,w,zP,wP).

For P sufficiently near a wall point, put a=S^(-1)(wP), b=zP and choose the short path on the complexified wall from a to b. Then

    U(P)=integral_a^b R_P(z,S(z)) U_z(z,S(z)) dz.       (I.1)

If this wall path is changed by one positive full wall cycle, the integral changes by

    Pi_Gamma(P)=integral_Gamma R_P U_z dz
               =(i/2)integral_Gamma R_P q ds
               =-(i/2)H_F(P),                         (I.2)

provided Gamma carries the actual exterior source q for the SAME original field and normalization. Here H_F(P)=(2pi)^(-1)integral_S1 F(theta)exp(ik theta·P)dtheta, analytically continued as an entire function. For hypothetical Gamma_+, the exterior restriction is the original p scattering solution for D_+, so q=q_+ is actual and F is the common actual far field.

Consequently the wall period is nonzero and obeys the exact source pairing

    integral_Gamma q conjugate(Pi_Gamma) ds
       =-i ||F||²/(4pi).                               (I.3)

This is a period of an open-characteristic representation. It is not monodromy from moving a point once around a physical Jordan wall.

## Proof of the local formula, including the factor of two

Both U and R_P solve f_zw+kappa²f=0. The holomorphic one-form

    omega_P=(R_P U_z-U(R_P)_z)dz
              -(R_P U_w-U(R_P)_w)dw

is closed because its exterior derivative is -2(R_P U_zw-U(R_P)_zw)dz wedge dw=0.

Use the local characteristic triangle with vertices

    A=(a,wP), P=(zP,wP), B=(zP,S(zP)).

The wall side is the path from B back to A. The curve is noncharacteristic: on a regular real curve, dz/ds and dw/ds are nonzero, so S'!=0. The local complexification supplies a simply connected holomorphic neighborhood containing the triangle; no global Schwarz domain is being assumed.

On A->P, w=wP and R_P=1,(R_P)_z=0. The integral of omega_P is U(P)-U(A)=U(P). On P->B, z=zP and R_P=1,(R_P)_w=0. The integral is U(P)-U(B)=U(P). On the wall U=0 and U_z+S'U_w=0, so omega_P=2R_P U_z dz. Closedness therefore gives

    2U(P)+2 integral_B^A R_P U_z dz=0,

which proves (I.1).

The compact analytic zero wall has a sufficiently small complex collar on which its local Schwarz branches and the actual holomorphic germ glue. The pullback eta_P=R_P U_z dz is a holomorphic one-form on that collar. Different paths there with the same endpoints differ by an integer multiple of the wall cycle; the integral changes by that integer times Pi_Gamma. This does not claim the characteristic triangle exists for an arbitrarily long path.

## Actual source and both physical phases

For a positively oriented unit tangent tau=dz/ds, the outward normal is nu=-i tau. Since U=0, grad U=q nu. Thus

    U_z dz = (q/2)(nu_x-i nu_y)tau ds = (i/2)q ds.

On the physical slice R_P(y)=J_0(k|P-y|), understood by the entire power series when P is complex. The original full-source formula gives

    H_F(P)=-integral_Gamma J_0(k|P-y|)q(y)ds_y.

This proves (I.2). The full-source pairing
integral q conjugate(H_F)=-||F||²/(2pi) then gives (I.3), with the sign obtained from conjugate(-i/2)=i/2. Nonempty original material implies F!=0 by Rellich and |p|=1 on the wall.

Nothing here replaces U by a single real phase. Write U=u+iv and q=q_u+iq_v. The same construction gives Pi_u=(i/2)integral q_u R_P and Pi_v=(i/2)integral q_v R_P, and Pi_U=Pi_u+iPi_v. For real P these individual periods are purely imaginary. For the conjugate physical germ U# one has Pi_(U#)=-conjugate(Pi_U) on the real slice; conjugating i is essential. No outgoing condition is asserted for U#.

## Nested conservation: what the second wall really supplies

For a hypothetical nested pair, U is smooth on the closed annulus and vanishes on both walls. The real restriction of omega_P is closed throughout A, even though the inner wall is only smooth. Stokes gives

    integral_Gamma+ omega_P=integral_Gamma- omega_P,

with both boundary curves written counterclockwise about their own interiors. On either zero wall omega_P=2R_P U_z dz. Hence

    Pi_+(P)=Pi_-(P)=-(i/2)H_F(P).                       (I.4)

This uses the correct inner annular orientation: the oriented boundary of A is Gamma_+ minus Gamma_-.

Equation (I.4) is an exact global two-wall source identity. It shows that the annulus carries a nonzero conserved Riemann period. Annular topology allows such a period; it does not force it to vanish. Replacing this closed form by an exact form would silently erase the original source.

## Endpoint transport versus physical and radial loops

For a local Schwarz model, the two endpoints in (I.1) are a(P)=S^(-1)(wP) and b(P)=zP. A path of P can add a period only through the RELATIVE winding of these endpoints, provided all required continuations and integration chains are legal.

The exact circle calculation makes the distinction explicit. For Gamma={|z|=R}, S(z)=R²/z, hence

    a(P)=R²/wP,   b(P)=zP.

On a physical loop zP=r exp(it), wP=r exp(-it), both a and b wind +1, so their relative winding is zero. On a radial complex deck loop zP=r exp(it)zeta, wP=r exp(it)zeta^(-1), b winds +1 and a winds -1; their relative winding is two. Its change is 2Pi=-iH_F, matching the full integer-Hankel radial monodromy constant. This is an exact normalization and topology check, not a new physical counterexample.

Near any analytic wall, a small physical parallel loop similarly transports both endpoints together. A second complete zero wall does not by itself change this local relative winding.

## Attempted exclusion and first unpaid implication

A contradiction would follow if the actual two-wall configuration forced an admissible continuation chain that starts and ends on the same zero-wall germ while transporting the endpoints with nonzero relative winding AND has no compensating nonlocal/source contribution. Equations (I.2)-(I.3) would then require a nonzero period to vanish.

That implication has not been proved. The first unpaid step is:

    two actual complete zero walls
      => a legal zero-germ return with nonzero relative characteristic-endpoint winding.

Neither Jordan topology nor outer analyticity supplies it. Inner analyticity is unproved; global inverse branches of S, source-characteristic crossings, endpoint singularities, and the nonlocal reflection term remain real obligations.

## Primary-source comparison and precise reading

Tatiana Savina, “On non-local reflection for elliptic equations of the second order in R^2 (the Dirichlet condition),” arXiv:1009.1262, is saved as downloads/I/savina_1009.1262.pdf with extracted text beside it. Read text lines 111-160, 212-275, 348-473, 474-530, 780-1048, 1066-1134. These include characteristic definitions, Helmholtz kernel, Theorem 3.1, the proof's contour construction, logarithmic endpoint obstruction, and the reduction discussion. Theorem 3.1 is stated in that version for an algebraic curve, so it is NOT imported for a general analytic wall. Its nonlocal integral structure and fixed endpoint explain why a point reflection cannot be assumed. The present formula (I.1) was proved directly by a closed one-form on a local triangle and requires only the locally proved analytic wall.

No global reflection theorem from that paper is used. In particular, the displayed proof of its Theorem 5.1 argues from a vanishing integral to vanishing Cauchy data; that inference is not adopted here.

## Distinct executable attack

The period route loses the incident term because p is entire. A genuinely distinct source-sensitive route retains the complete open-path formula and the EXACT normalized b sequence rather than only periods. Define c_m=H_m(kR)b_m. The exact source says

    c_m=C exp(-im beta),  C=-2i exp(ikd·o)/(pi R),
    beta=alpha-pi/2.

As a distribution on the physical circle,

    sum_{m in Z} c_m exp(im theta)=2pi C delta_beta(theta).  (I.5)

This equality is in distributions, not as a convergent ordinary series; the Hankel multiplier is unbounded and its domain must be paid. It identifies the full source as a specified angular atom, including its amplitude and phase. The executable question is whether Cauchy data extendable from a complete annular Dirichlet eigenfunction, through the actual outer wall to infinity, can have precisely this atomic incoming trace. A smoothing/analyticity claim would exclude it, but no such claim follows from finite-dimensionality or local smoothness. The next calculation must analyze that extension operator and its high-mode growth WITHOUT assuming a globally regular inner reflection.

## Reproducibility and status

Differentiate the closed one-form, integrate the characteristic triangle, compute U_z dz on the correctly oriented wall, then insert the exact original source identity. Replay the circle endpoint windings and the two-sided Fourier distribution identity. No numerical approximation or physical optimization is used. The new formulae are exact scoped author calculations, not a uniqueness theorem or final independent audit.

