# AUTHOR C — fixed forward constants and orientation check 013

This is the final SAME-task addendum requested after C's bounded return was saved. FULL source read: lead/007_SPHERICAL_FORWARD_CONSTANTS.md. The exact C095 an:variational proof was also reread at lines290--353; its earlier full semantic reading is unchanged. No new scalar variant, branch, state, executed numerical calculation or independent acceptance is asserted. This addendum supplements RESULT, READ_SCOPE, REQUEST_STATUS and STATE_DELTA without overwriting them.

## 1. Metric and mass constants

Use the supremum of the Euclidean matrix operator norm for ||DV||_infinity; C_cut must bound that norm. If a different componentwise C2 convention is used, its fixed matrix-norm conversion belongs in C_cut. Write B=I+DV and e=C_cut eta<=1/4. The extension is orientation preserving, with det B=m>0 by its continuous nonsingular path from I. Singular-value bounds give

    |m-1| <=3e+3e^2+e^3 <=(61/16)e<5e,
    |m| <=(1+e)^3 <=125/64<2.

For C=B^-1 B^-T,

    C-I=B^-1(I-B B^T)B^-T,
    ||C-I|| <=(2e+e^2)/(1-e)^2 <=4e.

Consequently

    ||G-I||=||m C-I|| <=|m| ||C-I||+|m-1| <=13e.

These are three-dimensional real-domain estimates, precisely the case claimed in lead007. The mass and gradient form differences, by Cauchy--Schwarz in the fixed H1 norm and normalized k=1, are bounded by (13+5)e ||u||_H1||v||_H1. Thus C_A=18 C_cut is safe, although not asserted optimal. The outer full DtN term is unchanged because the map is identity on a neighborhood of that sphere. No coercivity of the Helmholtz form, positivity of its energy, or shell spectral nonresonance is required.

## 2. Actual inverse and lifting constants

On the fixed zero-inner-trace space V, the complete old outgoing variational inverse has norm M0. With eta<=1/(2M0 C_A),

    ||A0^-1(A_rho-A0)||<=1/2,
    ||A_rho^-1||<=2M0.

The endpoint <=1/2 is sufficient for the convergent Neumann series. The fixed inner lift E has zero outer trace and norm C_E. From u0=Ef+w0,

    ||u0||_H1 <= C_E(1+M0 K0)||f||_H1/2 =U0||f||,
    ||u_rho-u0||_H1 <=2M0 C_A eta U0||f||.

The second line uses the FULL form difference evaluated on u0, even though u0 is not in V; only u_rho-u0 and the test functions are in V. The form norm on H1 x H1 in lead007 is exactly enough. This is an actual B-forward estimate from fixed data; it has not assumed a two-wall real inverse.

## 3. Material-normal orientation and conormal constant

For the exterior annulus b<r<R_ext, its domain-outward inner normal is the negative of the material-outward normal used in Phi, beta and C004. With the lift vanishing at the outer sphere, integration by parts therefore gives

    <Lambda_rho f,g>=-a_rho(u_rho,E g).

The minus sign in lead007 is correct. The pulled area is retained in Lambda_rho=j_rho T_rho; it is not merely the physical normal DtN measured against unaltered reference area. The variational form may be written sesquilinearly; converting to the bilinear reciprocity convention conjugates the test variable, not the orientation or this norm estimate.

Subtract conormals by adding and subtracting a_rho(u0,E g). The bound is

    ||Lambda_rho-Lambda0||
      <= C_E C_A eta U0 [1+2M0(K0+C_A eta)]
      <= C_E C_A eta U0 (2+2M0 K0).

Thus the displayed C_Lambda is valid with the stated eta_f. All traces and areas use the same pullback; no extra b^2 factor should be inserted. At the sphere Lambda0 already includes its b^2 area factor, consistently with psi=T_B1=i-1/b and the 4 pi b factors in C002.

## 4. The optional tube and its exact scope

Assume the same REAL label restrictions |u|<=9/100,v=1/10, 0<=t<=1/2, |c|_1<=C_*, the fixed source compact K, lawful forward cutoff/collars and an ACTUAL strictly nested A,B so the A-field residual on B and the common-exterior identity are defined. If a label disk has not been proved to obey those real bounds, the statement applies only to its subset obeying them. Complex C105 labels are not included by inference.

On eta<=eta_* and ||R_X||_H1/2<=eps_R, the geometry error in C004 is at most beta_*/4 and the residual error at most beta_*/4, since |zeta|<zeta_* and N_X<=N_*. The exact spherical baseline is strictly greater than beta_*. Hence beta_A>beta_*/2 follows, with beta_*=17181/71000. All deformed Q contributions enter M*, and the residual term includes the actual P_B response. The restrictions are sufficient and may be conservative.

This checks the displayed constants and orientation: no discrepancy was found under these norm/domain conventions. M0,K0,C_E,C_cut and the source/trace constants remain defined finite fixed-data quantities, not freshly evaluated numerical values. The result is an explicit formula for a positive sufficient radius, not a numerical enclosure for that radius. Nothing here proves that the unchanged paid t_b anchor lies in it; the old anchor guard is preserved. Nothing here constructs matched walls at t=1/2 or extends the complete real inverse beyond the whole C105 sufficient coverage.

## 5. Final bounded status

The main missing arrow remains the complete actual-source/control/geometry response and nonlinear protection estimate, including the moving analytic-dual defect and both Q high returns, beyond whole old coverage. The scalar constants pay one supporting guard only. C010 remains old degree-seven calibration. No new request, service, role, branch, scalar variant, formalization, denied-tool retry or scan was started. No mathematical code was run; the displayed rational inequalities are algebraic checks. The final source-binding script includes lead007 and this addendum; it supplies byte accounting, not proof acceptance.
