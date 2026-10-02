# C100 author C — concrete checkpoint 001

AUTHOR_RESEARCH; no reviewer or verifier acceptance. Requested Astra/ultra, backend UNKNOWN; no descendants. Written after reading the complete task, C099 baseline/scope notes, all seven requested C095 files, and the complete old T004 authors/B/PROOF.md at lead's explicit direction.

## Actual derivations communicated to lead

1. **Translation dedup and gauge test.** T004 B §4 already gives the exact joint translation kernel at an original-plane root. It is old. Lead's possible increment is the rate of degeneration for the affine auxiliary family, not the endpoint symmetry. Independently, the proposed shortcut of absorbing axial translation into the existing `(u,chi,c1,c2)` is impossible at the incident level: with `J_l=j_l(r)P_l(mu)`, `partial_3 J_3=(3/7)J_2-(4/7)J_4`, so `(i-partial_3)q0` has the nonzero `J_4` coefficient `-(4i/7)e^{i chi} zeta H_3(a)`. The lambda tangent has only degrees 0,3; the prescribed Q controls only 1,2. This is a full harmonic coefficient obstruction, not a finite collocation test.

   Centering the common pair **is** a legitimate gauge for the original-plane equality problem. It does not supply a uniform inverse for the original affine auxiliary problem. For a common translation `s e3`, the exact centered incident is `(1-t)e^{-is}q0(x+s e3)+t p`, and each control is `e^{-is}Q_j(x+s e3)`. All translated modes must remain. Adding this source-center coordinate retains a column of size `1-t`; discarding it before the endpoint changes the affine problem. Removing a domain direction also requires rebuilding the actual range/cokernel, rather than declaring the old inverse retained. Complete note in preparation.

2. **Actual seed vortices.** In the shell `a<r<b=a+2pi`, the exact physical auxiliary field has exactly three interior zero circles:

   `r=a+pi`, `mu=0, +sqrt(3/5), -sqrt(3/5)`.

   Here `phi0=-sin(r-a)/(ar)`. At `c=a+pi`,

   `phi3(c)=pi[15(a²+c²)-75ac-225-6a²c²]/(a⁴c⁴)<0`.

   The real two-component Jacobian in the ordered meridian coordinates `(r,mu)` is `phi0'(c)*(1/10)*phi3(c)*P3'(mu)`. Its signs are + at mu=0 and - at the other two roots. Thus these are regular vortices with nonzero local phase degree. Simple connectivity of the fluid shell does not allow a global phase across these zeros. A continuation can remove/change the links only through a nodal rank loss, boundary normal zero, or loss of the stated geometry/compactness; none is presently ruled out. No argument excludes such vortices for an actual plane-wave endpoint.

3. **Incoming-space countertest.** Exact finite spherical partial sums `p_N=sum_{l<=N}(2l+1)i^l j_l P_l` have smooth Herglotz densities of squared L2 norm `(N+1)^2/(4pi)`, yet `||p_N||_{X_L}=sum_{l<=N} L^l/(2l-1)!!` is bounded for every fixed L and converges to p in X_L. Consequently incoming-density concentration does not force a blowup in the local analytic input space. This explicitly blocks the source-space-only uniqueness shortcut. It does not produce walls for the approximants.

4. **Complete alternative input, not a solved return.** Set `p_tau=sum_{l>=0}e^{-tau l(l+1)}(2l+1)i^l j_l P_l`, `tau(t)=epsilon t(1-t)`, and `g_t=(1-t)q0+t p_tau(t)`. This keeps the exact endpoints and the straight path's first derivative at 0, has all angular orders, and has smooth incoming density for 0<t<1. Its X_L forcing and every fixed derivative are uniformly bounded. The actual equation remains `Z(Phi,g_t+c.Q)=0`; no geometric inverse, global boundary avoidance, or endpoint wall has been supplied. This is an explicit alternative for testing whether the alleged obstruction was merely the singular density, not a new bridge.

## Scope

CB/SC remain unresolved. No new global obstruction and no exact original-plane pair. No C095 carrying error found by these tests; this is not an independent acceptance of C095's entire chain. The positive-supersolution literature suggested by lead is optional calibration only and is not used as a premise.

First open arrow for C's mechanism: actual continuation of the complete real wall equation to a nondegenerate original-plane endpoint, after correctly accounting for symmetry and nodal/normal-zero events.
