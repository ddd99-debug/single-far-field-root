# Actual half-source phase law and what the far field fixes

AUTHOR_RESEARCH after the actual scoped acceptance of005. This is not a
new review packet or a uniqueness claim. It continues journal023's source
cut calculation with the SAME actual density; no free density is substituted.
All statements below are before any identification of the post-contact
holomorphic branch with a chosen real Wick distribution.

## 1. An actual whole-space distribution and its Wick prescription

Let E be D or K. Extend its actual total field by zero in E, writing
U_E^0 on real R3. Since u_E=0 on Gamma_E, its distributional gradient
has no surface delta, and direct integration by parts gives

    (Delta+kappa^2)U_E^0=gamma_E delta_(Gamma_E),
    U_E^0=p-S_+gamma_E.                                  (H1)

The second equality is the actual exterior formula together with AS1 in
the WHOLE real interior. U_E^0 is locally Lipschitz, not a holomorphic
continuation through its wall. Equation(H1) does not assert otherwise.

Write real sources v=(a,h) in the SAME adapted coordinates as005. For
complex (xi,omega) define the actual half-source transforms

 B_E^+(xi,omega)=integral_(h>0) gamma_E(v)
                   exp(-i xi.a+i omega h)dS
                  +(1/2)integral_(h=0)gamma_E(v)exp(-i xi.a)dS,

 B_E^-(xi,omega)=integral_(h<0) gamma_E(v)
                   exp(-i xi.a-i omega h)dS
                  +(1/2)integral_(h=0)gamma_E(v)exp(-i xi.a)dS.   (H2)

The h=0 term is the actual surface measure of that set; it is not dropped
when there is a planar patch, a flat positive-measure set, or another
degeneracy. Every B is entire in all three momentum variables. For
R_E=max(1,sup_Gamma_E|v|) and G_E=integral_Gamma_E|gamma_E|dS,

    |B_E^+|, |B_E^-|
       <=G_E exp(R_E(|Im xi|+|Im omega|)).               (H3)

This follows by differentiation under a finite compactly supported actual
measure; it does NOT analytically continue gamma_E or Gamma_E in source
coordinates. These are different operations.

On omega^2+xi.xi=kappa^2, take the outgoing real-frequency sheet from
journal023. The symmetric principal-cut Wick distribution S_E^W has
the EXACT horizontal Fourier transform

 Shat_E^W(T,xi)=i/(2omega)
        [exp(omega T)B_E^+(xi,omega)
                      +exp(-omega T)B_E^-(xi,omega)].             (H4)

Here symmetric means that actual sources with h=0 use the average of
the two kernel boundary values. For h!=0 it uses exactly(P3) of023.
The imaginary-frequency exponents are oscillatory; the real-frequency
ones are bounded by exp(kappa|T|). Distributional Fubini is justified by
the uniform tempered bounds in023 and the finite actual source measure.
Thus(H4) defines a full real Wick distribution solving the homogeneous
negative-mass Klein-Gordon equation for T>0.

At T=0 its value is the real single layer. Its first time derivative is
i times the symmetric real normal trace of that layer. Define

    f_E=U_E^0(.,0),
    g_E=i (symmetric trace of partial_3 U_E^0 on h=0).

The trace can equivalently be DEFINED distributionally by(H4), avoiding
an unjustified transversal-section assumption. On every open real-plane
patch in the fluid it is i partial_3 u_E; in the material interior it
is0. On a planar wall patch it retains the average of the two actual
one-sided derivatives. No surface delta is added to the derivative of
the continuous zero extension. Then

    U_E^W=p(X,iT)-S_E^W
       =cosh(T sqrt(kappa^2+Delta_X)) f_E
          +sinh(T sqrt(kappa^2+Delta_X))
                          (kappa^2+Delta_X)^(-1/2)g_E.            (H5)

The quotient is its entire power series at zero. This notation is exactly
the Fourier multipliers cosh(omega T) and sinh(omega T)/omega, so no
choice at the frequency threshold or omitted mode is hidden.

On the actual source-free incoming tube this distribution agrees with
the original full holomorphic field, because the principal source roots
there have no cut and(H4) is simply their Fourier representation. After
the source cuts appear, (H5) is a SPECIFIED Wick prescription. Acceptance
of005 does not identify it with the holomorphic zero-wall continuation.

## 2. Exact equal-data relation on the entire momentum quadric

Put

    N_E(xi,omega)=B_E^+(xi,omega)+B_E^-(xi,-omega)
                =integral_Gamma_E gamma_E(v)
                              exp[-i(xi.a-omega h)]dS.            (H6)

The complete far field is -N_E/(4pi) on the real sphere with momentum
(xi,-omega)=kappa theta. Therefore equal actual far fields imply

    N_D=N_K on omega^2+xi.xi=kappa^2.                    (H7)

This is an identity on the FULL connected complex quadric, not just the
real frequencies. To justify the extension, choose a real sphere patch
where one momentum coordinate is nonzero, solve that coordinate by an
analytic square root, and apply the two-variable identity theorem to
the real open two-dimensional patch. Analytic continuation along the
connected smooth quadric gives(H7). Connectedness may be checked by the
usual stereographic rational parametrization, whose dense image is
connected; the omitted chart is reached by overlapping such patches.

Set B=B_D^+-B_K^+. The SAME actual source transforms obey

    B_D^-(xi,omega)-B_K^-(xi,omega)=-B(xi,-omega),

    Shat_D^W-Shat_K^W
       =i/(2omega)[exp(omega T)B(xi,omega)
                              -exp(-omega T)B(xi,-omega)].        (H8)

All signs and all two half-space contributions are retained. In particular
the far field fixes their SUM in(H6), not either summand separately.
No coefficient has been transported across a kernel incidence by calling
it locally constant.

For real |xi|>kappa let lambda=sqrt(|xi|^2-kappa^2). Both B(xi,i lambda)
and B(xi,-i lambda) are bounded by G_D+G_K: the first uses the actual
upper half-space representation, and the second uses(H7) and the actual
lower half-space representation. The apparent exp(lambda R) growth of
the second upper transform cancels by the FULL equal-data identity.
This is a paid actual-source estimate, not an assumption of phase bandwidth.
It is an estimate for this momentum transform; it supplies no complex
source collar or finite transported source-cycle norm.

## 3. The remaining half-source data are actual compact relative Cauchy data

Let w=U_D^0-U_K^0 on real R3. Rellich equality in the common unbounded
exterior makes w compactly supported; hidden fluid is retained inside
that compact support. Its real-plane value f=f_D-f_K and symmetric
normal time trace g=g_D-g_K are compactly supported distributions.
From(H8) at T=0 and its first derivative one gets exactly

    B(xi,omega)=i[ghat(xi)+omega fhat(xi)]
                       on omega^2+xi.xi=kappa^2.                 (H9)

Indeed the difference of the two B sheets is2i omega fhat and their sum
is2i ghat. Substitution in(H8) gives

    U_D^W-U_K^W=R_T*f+R*g.                               (H10)

This is a complete actual relative phase law for the chosen Wick
prescriptions. It includes every mode, both full actual densities, and
the possible planar source component. It is not a statement about an
unknown holomorphic source-cycle return.

The distribution(H10) is supported in the causal future of the compact
initial support. Hence it vanishes on the sufficiently far SAME escape
tail by(P2) of023. This is consistent with physical far-field equality;
it does not make either canonical Wick field vanish on the quartic wall.
Its analytic continuation from a precontact open set where it is zero
would remain zero. A possibly nonzero real Wick evaluation in a later
causal region must therefore not be relabelled that analytic continuation.

In the strictly nested diagnostic Dbar subset K, w equals the actual u_D
on K minus D and0 elsewhere. It is an actual interior Dirichlet
eigenfunction there, with the complete complex Cauchy data (f,g). These
are not freely chosen compact functions. Equations(H8)-(H10) neither rule
out such an actual field nor construct one. They isolate exactly the
data not determined by the half-source SUM in(H7). The earlier spectral
and hidden-fluid limitations remain in force.

## 4. Consequence for the attempted post-contact mechanism

The zero-Dirichlet mixed continuation of005 uses the actual exterior
initial footprint and the quartic wall. For a nested competitor, exterior
real-plane initial data outside K are the same as for K. A mixed problem
with imposed zero wall can therefore be insensitive to the compact
relative initial data lying on the interior side. Causal uniqueness of
that mixed problem cannot eliminate those data from(H9).

There is also a concrete initial-collar issue:005's source deformation
pays an analytic neighborhood of the CLOSED initial footprint, including
forward-contact corners. Outside its strict past interior, that deformed
analytic data need not be the principal-cut values of(H4). Thus even a
comparison framed as a future boundary-forcing correction must retain
the actual initial-collar correction. Assuming it zero would discard
the very source deformation which paid the corner.

The next unproved arrow is now explicit: identify the analytic continuation
of the SAME source integrals across the post-contact cuts, including their
full two-variable cycles and initial-collar contributions, rather than
substituting the real Wick prescription(H4). The actual AS1 condition fixes
the material-side values in(H1); it does not by itself evaluate this
analytic-continuation/Stokes contribution. No new packet is frozen here.

Reproduction uses only the exact kernel Fourier formula in023, finite
actual source measures, the real whole-interior AS1 identity, and Rellich
equality on the legitimate unbounded common fluid. No external theorem,
floating computation, geometry scan, or new model role is used.
