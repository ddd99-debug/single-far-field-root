# Constructive inverse of the pure outgoing transfer with an explicit bound

H-forward AUTHOR_RESEARCH, following the lead's bounded Volterra proposal. This is an author derivation, not nonauthor review or acceptance. It uses the SAME actual gauged operator, all angular degrees and both poles. It supplies a forward transfer inverse; it supplies no real shape inverse or zero-control step.

## 1. Exact hypotheses and constants

Use the geometrically admissible non-small class of lead CRITICAL_COLLAR_DRAFT002 and GAUGED_DTN_DERIVATION_004: Q in (0,1), D=log(1/Q), sigma>0, H=sigma+D, positive delta, and a far LOGARITHMIC real fluid level b>H+2delta. The physical C095 dimensional radius is not denoted b here. Every level s in [-D,b] is an actual smooth outward nested embedded closed surface; its shell is fluid in the exterior of the inner body A. Phi, M, J, the regular gauge and both pole quotients have the stipulated analytic margins on exp(-H-eta)<|w|<exp(b+eta).

Let B denote the outer material bounded by X_1, used only to define its OWN ordinary outgoing Dirichlet solver. It may be a fluid interface for the original inner-A problem. Its complete exterior inverse uses the whole sphere DtN. The separate ordinary bound F_phys,B maps the GAUGED datum f at X_1 in H^(1/2) to the physical H1 norm on a fixed truncated exterior containing the far shell [0,b]. This additional physical datum is NOT obtained for free from F_phys,A.

Let A0=N+1/2, p=1/4, and W(s) be the exact potential in R1. Use M_- for a full multiplication bound of W(-x) on A_(H-x)^p, 0<=x<=D. It follows from the full analytic coefficient sum and the common geometric margin. This is not a truncated or freely chosen potential.

From 004 section 6 applied at a=0, tau=H, far level b, define the actual outer gauged remainder

    C_B=B_gauged(0)+A0,
    ||C_B||_(A_H^p->A_H^p) <= c_B.                           (V1)

Here c_B is PROVED from the actual outer-B physical bound and the far-lens geometry, not an independent analytic assumption: with c_b=(1-e^-b)^-1, epsilon=b-H>0, M_+ the wider-lens multiplier bound on [0,b], and

    F_B0=C_tr,B G_B F_phys,B C_H,
    C_H=sup_l (l+1)^(1/4)e^(-Hl),
    C_lens,B=2c_b[1+F_B0+b e^(theta_max,B L_B) M_+ F_B0],
    theta_max,B=(H+b)/2,
    L_B+1>=2c_b b M_+,

a valid explicit majorant is

    c_B=1/b+2c_b e^(-b/2)e^epsilon/(e epsilon) F_B0
                           +c_b b M_+ C_lens,B.              (V2)

The ordinary physical constant F_phys,B can in turn be bounded by (1+K_B L_form,B) E_geom,B C_chi,B using the actual variational inverse K_B, as proved in 005. Normal and area conversions remain those in D3. A uniform family bound requires these ordinary B-forward constants to be uniform; no new normalized inverse has been hidden among them.

## 2. Exact backwards equation and kernel norm

For prescribed f in A_H^p, write v(x)=y(-x), 0<=x<=D. Its intended Cauchy data at x=0 are

    v(0)=f,
    v_x(0)=-B_gauged(0)f=A0 f-C_B f.

The equation is v_xx-A0^2 v=-W(-x)v. Its variation-of-constants formula is exactly

    v(x)=exp(A0 x)f-A0^-1 sinh(A0 x) C_B f
             -integral_0^x A0^-1 sinh(A0(x-t)) W(-t)v(t)dt.   (V3)

A0^-1 and sinh(A0x) commute, but neither is commuted through C_B or W. The sign of the integral is minus. No outgoing Riccati branch is chosen here: C_B comes from the ACTUAL exterior of B.

For d=x-t>=0 and A_l=l+1/2,

    e^(-ld) sinh(A_l d)/A_l
       =e^(d/2)(1-e^(-2A_l d))/(2A_l)
       <=e^(d/2),                                           (V4)

because 2A_l=2l+1>=1. Also it is <=d e^(d/2). This includes l=0. Hence the diagonal kernel maps A_(H-t)^p to A_(H-x)^p with norm at most e^((x-t)/2); exp(A0x) maps A_H^p to A_(H-x)^p with exact norm e^(x/2).

## 3. Existence on the full infinite analytic scale

Let J_x=(N+1)^p exp((H-x)N), an isometry from A_(H-x)^p onto l2. Put z(x)=J_x v(x). Conjugating V3 gives an integral equation on C([0,D],l2): its kernel is the bounded diagonal in V4 followed by J_t W(-t)J_t^-1, whose norm is <=M_-.

The latter is norm-continuous in t: expand W in its full Legendre series. Each polynomial multiplication has finite bandwidth, depends continuously on its coefficients and the weight exp((H-t)(l-n)), and the common spare-width summability gives uniform convergence of those operator series. The diagonal kernel is strongly continuous (indeed norm-continuous away from any harmless identity term) and uniformly bounded on the finite triangle 0<=t<=x<=D. Its value tends to zero in norm as x-t tends to zero by the second bound in V4. The inhomogeneous term is continuous in l2. Thus Picard iteration is justified on the fixed Hilbert space without presupposing an analytic shell solution.

After conjugating by exp(-x/2), the nth iterated Volterra kernel has norm at most M_-^n x^n/n!. The full Picard series therefore converges uniformly on [0,D], with every angular degree retained, and uniqueness follows either from the same factorial estimate for a homogeneous solution or the integral Gronwall inequality. In particular

    ||v(x)||_(A_(H-x)^p)
       <=e^(x/2)(1+c_B)||f||_A_H^p
          +M_- integral_0^x e^((x-t)/2)||v(t)||_(A_(H-t)^p)dt,

so

    ||v(x)||_(A_(H-x)^p)
       <=(1+c_B)e^(x(1/2+M_-))||f||_A_H^p.                  (V5)

The estimate is deliberately coarse. It does not assert physical blowup when a majorant is large.

Since H-x>=sigma>0, the solution is uniformly smooth in real angular variables. Differentiating the modewise integral equation once and twice on weaker polynomial orders yields v_x in A_(H-x)^(p-1), v_xx in A_(H-x)^(p-2), with the stated initial Cauchy values and the exact PDE. Equivalently, fixed positive angular slack converts all polynomial derivative losses to ordinary smooth convergence. The pole-regular W and final gauge imply a smooth axisymmetric physical shell solution through BOTH poles. No separate pole boundary condition is introduced.

## 4. Physical gluing, without evaluation in the outer solid

Solve the ACTUAL outgoing exterior-B problem with physical trace f/M_1^(1/2) on X_1. Its gauged normal derivative is B_gauged(0)f. Independently use V3 to construct the field on the INNER shell -D<=s<=0, then undo the regular gauge.

At s=0 its gauged value is f and its s derivative is -v_x(0)=-A0 f+C_B f=B_gauged(0)f. Therefore both physical value and material-outward normal derivative match, because

    partial_nu u=(r sqrt(J))^-1 r^-1/2 M^-1/2
                     [y_s-(1/2+M_s/(2M))y].

This retains the actual normal and gauge factors, while surface measure is r^2 M sqrt(J)dOmega. Green's identity on the two sides leaves no surface source. The joined field is a genuine Helmholtz solution on the COMPLETE exterior of A, with the outgoing branch inherited from the exterior-B solution. The shell was constructed by its PDE and Cauchy data; an already-defined B-field was never evaluated in its material. It now becomes part of the joined A-exterior solution by this construction.

Put g=v(D) in A_sigma^p. The joined field has exactly the physical inner trace Q^-1/2 M_Q^-1/2 g. Actual exterior-A uniqueness identifies it with P_A of that datum. This establishes the required outgoing transfer relation using both Cauchy datasets and all modes, without a Fredholm-only step.

## 5. Explicit inverse bound in the exact normalization

The pure normalized transfer is

    K g=Q^-N y(0),
    K=Q^-N M_1^1/2 E_A Q^-1/2 M_Q^-1/2,

where E_A is the actual outgoing physical trace from X_Q to X_1. For any z in A_sigma^p take f=Q^N z. Since H=sigma+D, ||f||_A_H^p=||z||_A_sigma^p. The construction gives g=v(D), K g=z, and

    ||K^-1||_(A_sigma^p->A_sigma^p)
       <=(1+c_B) exp(D(1/2+M_-)).                            (V6)

To see that this is the two-sided inverse, Kg=0 for an actual A-outgoing field means its whole trace on X_1 is zero; outgoing uniqueness outside B and connected-exterior continuation force g=0. Alternatively the analytic Cauchy uniqueness in V3 applied to the actual field gives the same conclusion. Thus the constructed right inverse is the actual inverse. No finite kernel is deleted.

The bound uses separately stated A-forward data for the direct forward theorem and B-forward data for V1-V2. It is a genuine quantitative pure-transfer inverse beyond old small perturbation under the far-level geometry. Its constants may be very large; no favorable near-root, scattering number or source parameter is fabricated.

## 6. Scope and comparison

The new content relative to the fixed-geometry Fredholm/uniqueness consequence is V6 with its actual ordinary B-forward dependence and a constructive analytic shell solve. It does not give a lower bound for the source-dependent REFLECTED real shape difference, its full compact perturbation, or the finite compatibility core. Physical injectivity applies to one outgoing field here; there is no corresponding argument for the real phase difference. The ordered outer-width phase multipliers and true normal/source factors cannot be removed.

At a C105 old-section state where the stronger geometry is checked, the formula is a different forward estimate. It is not an enlarged actual zero-control interval and does not remove the auxiliary epsilon q_z. Original k,d,p remain fixed, and normalization returns by x=Oy/k with Oe3=d. No Q1/Q2 source coefficients or new complex controls are granted.

First terminal open arrow: use the quantitative forward bounds to obtain a source-relative full real high/core solve and protected nonlinear region on attained zero-control states beyond old SECTION. V6 is a tool for that arrow, not its solution.

## Reproduction

Verify V3 by twice differentiating in x, check its two initial values, and prove V4 degree by degree including l=0. Conjugate to the fixed l2 space and sum the factorial Picard estimate. Undo the gauge and use the displayed true normal formula to check BOTH traces at X_1. Finally apply the exact Q^N weight identification to V5 at x=D. No numerical computation, source scan, optimization, finite angular solve or new external theorem is used.
