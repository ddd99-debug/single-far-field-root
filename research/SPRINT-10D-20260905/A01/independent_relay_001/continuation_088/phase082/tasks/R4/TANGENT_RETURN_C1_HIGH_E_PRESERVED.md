# No differentiable single-plane return from the exact radial same-data seed

AUTHOR_RESEARCH. RH_MODE=RETHLAS_ONLY. New history-aware C088 R4 context. This is a complete scoped candidate, not an original uniqueness proof and not independently verified.

## 1. Exact selected statement

Fix the original k>0 and d in S². Define dimensionless constants

    L=2pi,
    s=(-15+sqrt(40L²-375))/4,
    A=(-L+sqrt(L²+4s))/2,  B=A+L,

and physical radii a=A/k, b=B/k. Put D1(0)=B_a(0), D2(0)=B_b(0), and I0(x)=sqrt(4pi) j0(k|x|). The full Dirichlet eigenspace at k² on this reference shell has dimension AT LEAST EIGHT: the radial mode and all seven degree-three angular modes. Consider the specified incident homotopy

    I_t=(1-t) I0+t exp(ik x·d).

There is no right-C1 family of pairs of smooth sound-soft obstacles D1(t),D2(t), for 0<=t<epsilon, starting at these two balls, whose boundaries are C1 curves of smooth real normal graphs over the two reference spheres and whose complete complex far fields agree for every t. Here C1 means at least C1 in a fixed C^m boundary topology with m sufficiently large for classical first shape derivatives (m>=5 is more than needed). Both walls may move by arbitrary real smooth velocities, with no symmetry condition on those velocities.

The same conclusion holds for any common incident family with I_0 as above and derivative I'_0=beta exp(ik x·d)+Hg, where beta!=0 and g is smooth on S². Here the incident family is C1 in C^m on every fixed compact set (and its derivative is an entire Helmholtz field); this is not a merely pointwise derivative. No extra measured illumination is assumed: I_t is an auxiliary construction path being tested. The terminal prescribed incident field occurs at t=1 in the displayed affine path, but the obstruction already occurs at its initial derivative.

## 2. Dependencies and exact physical seed

Carrying exterior facts are reconstructed in C087 REQ3, `staged_continuation/terminal_stage_20260927b/C087/phase081/SUBMITTED_PROOF_REQ3.md`, Appendix A, read in full: smooth exterior Dirichlet well-posedness, outgoing far-field expansion, Rellich, full spherical harmonic expansion, smooth-boundary regularity. The radial resonance is that proof's section 6, specialized here. No acceptance verdict is used as a premise.

For every r>a set

    U0(r)=sqrt(4pi) exp(-iA) sin(kr-A)/(kr),
    s0(r)=-sqrt(4pi) exp(-iA) sin(A) exp(ikr)/(kr).

Then U0=I0+s0 by expanding sin(kr-A) and using exp(-iA)(cos A+i sin A)=1. The field solves Helmholtz on r>0, s0 is outgoing, and U0(a)=U0(b)=0. Below, 0<A<5/6 is proved, so sin A>0 and the shared scatter is NONZERO. Exterior uniqueness identifies U0 as the actual total field for BOTH reference obstacles. The singularity at the origin is inside both actual materials. It is not a freely imposed source in any fluid region.

The complete physical normal derivatives are

    q_a=partial_r U0(a)=sqrt(4pi) exp(-iA)/a,
    q_b=partial_r U0(b)=sqrt(4pi) exp(-iA)/b.

Thus exp(iA)q_a and exp(iA)q_b are real, nonzero constants. The shell Omega={a<r<b} is the actual reference fluid region of D1 lying in D2. There are no hidden common-fluid components in this exact seed. The result remains explicitly restricted to this seed; it never replaces an arbitrary original pair by balls or by a surrogate shell.

### Exact high-multiplicity calibration

The constants are positive and finite. Since pi>3, 40L²-375>1065>225, hence s>0. Since pi<22/7 implies pi²<10, 40L²-375<1225=35², hence s<5. The positive root A satisfies A(A+L)=s, so 0<A<s/L<5/6 and B<44/7+5/6=299/42. In particular B²<56.

The radial Dirichlet mode sin(k(r-a))/r has two half-wavelengths in the shell and is not its first radial mode. The outgoing degree-three spherical Hankel function is

    h3(t)=exp(it)[t³+6it²-15t-15i]/t⁴.

This follows directly from h0=-i exp(it)/t, h1=-exp(it)(1+i/t)/t and h_(l+1)=(2l+1)h_l/t-h_(l-1). Put P(t)=t³+6it²-15t-15i. Direct polynomial expansion gives

    Im(P(B) conjugate(P(A)))
      =-(B-A)[6(AB)²+45AB+225-15(B-A)²].          (2.1)

By AB=s, B-A=L and 2s²+15s+75-5L²=0, the bracket vanishes exactly. Also exp(i(B-A))=1, so Im(h3(B)conjugate(h3(A)))=0. Write h3=j3+i y3. The nonzero radial solution

    R3(r)=j3(kr)y3(A)-y3(kr)j3(A)

therefore vanishes at both radii. It is nonzero because the Wronskian j3 y3'-j3' y3=1/t² never vanishes; this identity follows from the radial ODE and its far-radius sine/cosine normalization. Multiplying R3 by any of the seven independent real degree-three spherical harmonics gives seven independent full shell eigenfunctions, independent also of the radial mode. No assertion that these exhaust E is made. In particular the proof below is not a renamed simple-eigenvalue/constant-phase obstruction.

## 3. Differentiating the actual problem

Primary source for this step: Andreas Kirsch, *The domain derivative and two applications in inverse scattering theory*, Inverse Problems 9 (1993), 81–96, DOI 10.1088/0266-5611/9/1/005; paper_id `Kirsch1993DomainDerivative`; theorem_id `Theorem 2.1 and following Remarks (a),(b)`; arXiv id not applicable. The exact theorem states that, for a C2 boundary of a bounded connected obstacle in dimension two or three, a real C2 boundary deformation vector field, fixed k>0 and fixed plane incidence, the boundary-to-far-field map has a domain derivative. That derivative is the far field of the outgoing exterior Helmholtz solution with boundary value minus the deformation's normal component times the original total-field normal derivative. The proof also yields local exterior convergence of the field difference quotients; the following remarks give the corresponding Frechet form. Its complete proof in section 2 was downloaded, extracted and read. The source's proof pulls a truncated exterior variational problem to the fixed domain, differentiates its coefficients, then subtracts the transport derivative. Its geometry and real deformation conventions agree with the present spheres.

The present radial Herglotz incidence is a smooth sphere integral of planes. Integrating the derivative formula is valid because the original and differentiated exterior solution maps are bounded and their incident angular dependence is smooth on the compact sphere. Finally changing incidence adds the actual linear response to I'_0: write U(D_j(t),I_t)=U(D_j(t),I0)+t U(D_j(t),I'_0)+o(t). Continuity of the latter response supplies its limit at t=0. That added total response has zero reference-wall trace, so (3.1) is unchanged while the incident part of v_j becomes I'_0. No derivative theorem for a different boundary condition is imported.

Suppose the claimed family exists. The strict reference separation b-a>0 persists for small t, so D1(t) remains strictly inside D2(t). Write h_j for the real outward normal velocity of the jth actual wall. Let v_j be the Eulerian derivative of its complete physical total field on the reference exterior G_j(0).

The standard derivative here can also be obtained directly from the carrying combined-layer construction. Pull the boundary integral equation for the scattered field back to the fixed reference sphere using the real C1 graph parametrization. The surface Jacobian, unit normal and pulled-back kernel are C1 in t. Their weak singularities remain of the same integrable order after the diagonal difference of the deformation is factored; tangential differentiation uses the same localized singular-integral estimates as the original smooth layer bounds. The combined operator is invertible at t=0 by exterior uniqueness. The identity A_t^{-1}-A_0^{-1}=A_t^{-1}(A_0-A_t)A_0^{-1} and the Neumann-series argument in a small operator-norm neighborhood yield a C1 inverse. Differentiating the pulled-back density and the fixed exterior potential yields v_j, including its outgoing scattered derivative. On each compact exterior set it is a classical Helmholtz solution. Smooth boundary regularity and differentiation of U_j(t,X_j(t,s))=0 give

    v_j|Gamma_j=-h_j q_j.                         (3.1)

Only the normal velocity contributes because all tangential derivatives of the original zero trace vanish. This is the physical shape derivative, not an arbitrary boundary density.

For the displayed incidence family,

    v_j=p_d-I0+s'_j,

where s'_j is outgoing with a smooth far field and uniform O(1/r) decay outside a containing sphere. One can see the outgoing property without interchanging a radiation limit: the differentiated exterior potential is an outgoing layer potential over the fixed compact reference wall with differentiated smooth kernels and densities. Its differentiated far-field kernel gives a smooth far field.

The assumed exact same-data relation for each t, together with Rellich in the actual common unbounded exterior, gives equality of the total fields there. On any fixed sufficiently far compact set this equality differentiates to v_1=v_2. Helmholtz continuation gives equality throughout r>b. Since v_1 is smooth across the sphere r=b, its trace there is the exterior trace of v_2. Consequently the single genuine field v=v_1 on r>a obeys

    v|r=a=-h_1 q_a,     v|r=b=-h_2 q_b.           (3.2)

This retains both original walls. It assumes no equality inside a solid and no deletion of an actual background.

## 4. The full resonant space is retained

Define the REAL field w=Im(exp(iA)v). Since exp(iA)q_a and exp(iA)q_b are real and h_1,h_2 are real, (3.2) gives w=0 on both complete reference spheres. Hence

    w|Omega belongs to E={u in H^1_0(Omega): (Delta+k²)u=0}.

This is the FULL shell Dirichlet eigenspace, not its radial line, and no nonradial resonance is projected away.

Nevertheless every member of E has finitely many spherical degrees, with an elementary explicit bound. Expand in the complete orthonormal spherical harmonics. For a degree-l radial coefficient R, the Dirichlet endpoints and its radial ODE give

    integral_a^b [r² |R'|²+l(l+1)|R|²] dr
       =k² integral_a^b r² |R|² dr
       <=k² b² integral_a^b |R|² dr.              (4.1)

If l(l+1)>k²b²=B², (4.1) forces R=0. Thus all degrees beyond a finite bound vanish. Since B²<56, every l>=7 is absent. Every possible degree l<=6 resonance is retained, including the seven degree-three modes proved above.

For each spherical harmonic degree above this bound, the coefficient of w vanishes on the open interval a<r<b. Its radial Helmholtz ODE in the connected interval r>a and uniqueness for that ODE show that it vanishes for ALL r>a. Therefore w outside the shell also has only finitely many spherical degrees. Each remaining radial coefficient is a linear combination of j_l(kr) and y_l(kr), and for fixed l both are O(1/r). Finite summation gives

    w(r theta)=O(1/r) uniformly in theta.          (4.2)

No outgoing condition has been imposed on the real or imaginary part of a total field. The decay in (4.2) follows from FINITE angular support of a real Helmholtz solution, allowing both incoming and outgoing radial functions.

## 5. Contradiction with the actual first incident direction

But v=p_d-I0+s'_1, and I0 and s'_1 are O(1/r), uniformly in angle. Therefore

    w(r theta)=Im(exp(iA) exp(ikr theta·d))+O(1/r)
              =sin(A+kr theta·d)+O(1/r).         (5.1)

Along x_n=((pi/2-A+2pi n)/k)d, the leading sine is one. Equations (4.2) and (5.1) contradict each other. This proves the selected assertion.

For a general derivative beta p_d+Hg with beta!=0, stationary phase, or two integrations in the polar variable, gives Hg=O(1/r) for smooth g. Replace the leading sine by Im(exp(iA) beta exp(ikr theta·d)). It has nonzero fixed amplitude |beta| and attains that amplitude on a sequence along the d-axis. The same contradiction proves the stated extension.

## 6. Independent all-mode calculation of the failed outgoing coefficients

This calculation checks that the finite-E argument does not silently throw away high modes of the plane wave. Average v about the axis d; this preserves outgoingness and the reference-sphere boundary conclusions. Use Legendre P_l with mu=theta·d. For l>=7, the incident derivative's radial I0 term is absent and

    v_l(r)=(2l+1)i^l j_l(kr)+t_l h_l^(1)(kr).

For the more general radial seed a>0, b=a+npi/k, the phase-normalized condition is Im(e^(ika) v_l)=0. Put C_l=(2l+1)e^(ika)i^l and A_l=e^(ika)t_l. Since h_l=j_l+i y_l and j_l,y_l are linearly independent real radial solutions, the condition

    Im[(C_l+A_l)j_l+i A_l y_l]=0

forces Re A_l=0 and Im A_l=-Im C_l. Thus

    t_l=-i e^(-ika)(2l+1) sin(ka+lpi/2).          (6.1)

For the present A=ka, sin(A+lpi/2) has squared magnitude sin² A on one parity and cos² A on the other. At least one is >=1/2. Thus on one infinite parity subsequence of nonresonant degrees, |t_l|²>=(2l+1)²/2. In THIS paragraph define the unnormalized amplitude a_infinity by s'=exp(ikr)a_infinity(theta)/r+O(r^-2); the C087-normalized F is 4pi a_infinity. For EACH FIXED spherical degree, projecting the outgoing solution first and then taking r to infinity gives the a_infinity coefficient (-i)^(l+1)t_l/k. This does not interchange an infinite angular sum with a far-radius limit. The Legendre norm integral_S2 |P_l|²=4pi/(2l+1) and Parseval would therefore force ||a_infinity||² to contain

    (4pi/k²) sum_(selected parity l>=7) |t_l|²/(2l+1)
       >=(2pi/k²) sum_(selected parity l>=7)(2l+1)=infinity. (6.2)

The actual outgoing shape derivative has a smooth, hence square-integrable far field. This independently contradicts (6.1), with the entire high-degree tail retained. It also proves the same obstruction for every positive radial seed a and gap npi/k, n>=1. The high-multiplicity seed above is selected to avoid a simple-E novelty collapse. This is not a finite-mode residual test.

## 7. Hostile checks and exact scope

* The original auxiliary seed is an exact physical same-data pair, and its common scattered field is NONZERO. No source has been placed in fluid.
* The obstruction requires a nonzero single-plane component in the first incident derivative. Keeping incidence radial can preserve same-data pairs, for example moving both concentric radii together while keeping b-a=2pi/k. Thus the proof does not incorrectly reject the seed or all paths.
* The wall velocities are arbitrary real smooth functions; the proof does not impose radial velocities or axisymmetric perturbed obstacles. Zonal averaging is used only after the actual first variation is formed.
* The entire shell eigenspace E is retained. Its finite ANGULAR support follows from the exact spherical shell, not from claiming that arbitrary defect eigenspaces have finite multipole expansions.
* No original same-data pair is assumed perturbable to or from this seed. The result only rejects this specified differentiable return mechanism. It gives neither unrestricted uniqueness nor an exact original-plane counterpair.
* Higher-order-flat, nonsmooth or distant disconnected continuation paths are not excluded. A different seed or incident path with zero first-order plane coefficient is outside the selected assertion.

## 8. Reproducibility and first remaining arrow

Read this proof with C087 REQ3's full foundation; check U0=I0+s0 and both q constants; check the exact degree-three determinant (2.1); differentiate BOTH true walls; apply (4.1) to every spherical mode; then compare (4.2) and (5.1). The optional exact arithmetic scripts check polynomial factors, degree bounds and tail algebra only; the proof does not depend on a floating computation. The earlier pi-gap/simple-E version and its exact arithmetic log are preserved as a rejected-for-novelty calibration, not silently overwritten.

First unproved arrow for the original problem: derive an incidence-specific static exclusion for an arbitrary unchanged same-data pair, or construct an exact admissible original-plane pair, without assuming a differentiable path from this special auxiliary seed. This candidate does not close that arrow.

Terminal verdict for the lane: CHECKPOINT.
