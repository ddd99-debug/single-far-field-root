# Exact hostile tests for interior data and full continuation

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Independent author-side diagnostic arguments, not an independently accepted result and not an original counterpair. No current author draft was read in constructing these tests.

## Test 1: a complete complex bounded nonzero component with entire continuation but wrong incoming datum

Fix k>0. Let j1(t)=sin(t)/t^2-cos(t)/t and let alpha be its first positive zero. Existence and alpha in (pi,3pi/2) follow because sin(t)-t cos(t) has derivative t sin(t), is positive on (0,pi], and decreases from pi to -1 on [pi,3pi/2]. Put R=alpha/k and

    v(x,y,z)=j1(k r)(x+i y)/r,    r=sqrt(x^2+y^2+z^2).

The apparent singularity at r=0 is removable: j1(k r)/r is an entire power series in r^2, starting k/3. Separation of variables, or direct radial differentiation, gives (Delta+k^2)v=0 on all R3. Its two real phases are nonproportional. Its zero set inside B_R is exactly the z-axis, since j1>0 on (0,alpha).

Consequently

    V={r<R, x^2+y^2>0}

is one bounded GLOBAL connected component of {v!=0}. The whole sphere r=R is a zero wall. Any path leaving this ball must cross that wall; deleting the axis leaves a connected punctured ball. The restriction belongs to H01(V) by the distance-cutoff argument applied to the Lipschitz function equal to v on B_R and zero outside. This is an exact rough-domain eigenfunction with two independent real phases and winding 1 around the z-axis.

Writing g(r)=j1(kr)/r, the current is

    J=Im(conjugate(v) grad v)=g(r)^2(-y,x,0).

It has zero vector integral on V. If the fixed direction is taken as e_x (choose the auxiliary axis perpendicular to the original d), J.d has both signs. Relative to the coefficient-one plane p=exp(ikx), at any interior point with x=0,y>0 one has |v-p|^2=1+y^2 g(r)^2>1. Thus even the phase/current/overshoot necessary tests are satisfied. The function v-p is NOT outgoing.

### Complete compact source and all on-shell moments

The zero extension w=1_V v agrees almost everywhere with 1_B_R v. With n the outer sphere normal,

    q=partial_n v=k j1'(alpha)(omega_x+i omega_y)
      =k cos(alpha)(omega_x+i omega_y),
    (Delta+k^2)w=-q delta_S_R.

There is no axis source: v is smooth across it and its removal changes no distribution. For every unit vector a,

    integral_S_R q exp(-ik a.y) dS
      =-4 pi i k cos(alpha) R^2 j1(alpha)(a_x+i a_y)=0.

The equality follows by differentiating the exact spherical integral integral_S2 exp(-it a.omega)=4pi sin(t)/t. Thus every outgoing-shell moment is zero, not merely finitely many of them.

### Explicit incoming mismatch

On any sphere S_t, let Lambda_out(k) be the exterior outgoing Dirichlet-to-Neumann map. A coefficient-one-plane total field must satisfy

    (partial_r-Lambda_out(k))U=(partial_r-Lambda_out(k))p.

The degree-zero spherical harmonic is Y00=1/sqrt(4pi). Since v has degree one, the Y00 coefficient of the left side is zero. The coefficient on the right is exactly

    sqrt(4pi) exp(-ikt)/t,

which is nonzero for every t>0. Indeed h0^(1)(z)=-i exp(iz)/z, so its outgoing logarithmic derivative is ik-1/t; applying partial_r-ik+1/t to j0(kt)=sin(kt)/(kt) yields exp(-ikt)/t. Multiplication by sqrt(4pi) gives the plane coefficient.

This exact single coefficient excludes the complete fixed-plane Cauchy relation. Independently, v=O(1/r) uniformly, whereas any physical p+s with outgoing s=O(1/r) has modulus tending uniformly to 1. Unique continuation forbids any connected-exterior physical field agreeing with v on an open set from repairing that mismatch later.

**Refuted implication:** bounded zero-free complex Dirichlet component + independent phases + nontrivial winding + full nonradiating source moments + entire Helmholtz continuation implies fixed-plane physical realizability. The last implication is false. This is an auxiliary diagnostic, never an admissible scattering counterpair.

## Test 2: an ambient source is not every separate rough-boundary trace

Let Q=(0,pi)^3 and remove the relatively closed half sheet

    S={x=pi/2, 0<y<=pi/2, 0<z<pi}.

The open set Omega=Q minus S is connected; one can pass around the sheet through y>pi/2. Set f=sin(2x) sin(y) sin(z). Then (-Delta)f=6f and f belongs to H01(Omega): it vanishes continuously on every boundary piece and is Lipschitz, so the same distance-cutoff argument applies.

The ambient zero extension 1_Omega f equals 1_Q f almost everywhere. Hence (Delta+6)(1_Omega f) has only the outer cube sources. It contains no sheet source: the two opposite sheet normal traces cancel when tested by a single ambient smooth function.

Nevertheless the complete abstract conormal functional on H1(Omega)/H01(Omega) detects the two sides. Let chi(x) be smooth, supported near pi/2, with chi(pi/2)=1 and supported away from x=0,pi. On Omega define phi=chi(x) sin(2y) sin(z) for x>pi/2 and 0<y<pi/2, and phi=0 elsewhere. This is H1(Omega); at the sheet edge y=pi/2 its value tends to zero. Its trace is sin(2y)sin(z) on the right sheet and zero on the left sheet.

The right-side outward derivative is +2 sin(y)sin(z). Therefore the bilinear conormal functional is

    integral_Omega grad f.grad phi -6f phi
      =2 integral_0^(pi/2) sin(y)sin(2y)dy integral_0^pi sin^2(z)dz
      =2pi/3 >0.

Thus the map that restricts the full quotient-boundary functional to traces of ambient smooth functions can lose separately accessible sides. A proof that calls the compact distribution 'the full normal trace' must specify that it means the net ambient distribution, or must prove a density/extension assertion before equating it with all of H1(Omega)/H01(Omega).

**Scope limitation:** Omega is not claimed to be a complex nonzero component, and the unremoved part of the plane x=pi/2 still contains zeros of f. This refutes a general rough-domain functional identification, not a theorem using extra actual-global-component structure. The physical compact source remains valid; the countertest forbids silently using it as every separate Cauchy trace on an arbitrary rough domain.

## Reproducibility and first open physical arrow

Every identity above follows from the displayed elementary functions and exact integrations; no floating-point fit or numerical assumption is used. The first original open arrow is still an actual fixed-plane global Cauchy realization or exclusion. Neither of these auxiliary examples crosses it.
