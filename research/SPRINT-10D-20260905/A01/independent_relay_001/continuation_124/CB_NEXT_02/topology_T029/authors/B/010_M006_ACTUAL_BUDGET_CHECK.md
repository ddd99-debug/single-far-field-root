# 010. B's bounded check of M006's angular-variation budget

AUTHOR-side check, not a fresh nonauthor acceptance. Read lead/006_ACTUAL_ANGULAR_VARIATION_BUDGET_ATTEMPT.md FULL at the11:34Z checkpoint. Same actual normalized torus, original transverse plane and complete hypothetical matched graph. No new candidate, model, computation or generic estimate program was started.

## 1. Exact assumptions needed

The graph is smooth and COMPLETE, epsilon<=h(alpha,phi)<=2-eta with epsilon>0, eta>0, epsilon<2-eta. It is hypothesized that the SAME actual U vanishes on its WHOLE boundary. Thus r=1+h<3 and rho>=eta>0; the complete toroidal graph is embedded, lies in the actual torus exterior and strictly encloses A. The constants Kr,Kg are for this ONE fixed actual U on the closed compact collar1<=r<=3-eta, including its smooth first-wall limit. They are finite and positive, but not evaluated.

The proof uses a matched complex wall as a conditional hypothesis. It cannot be run on a mere Re(p^(-1)U)=0 wall, an arbitrary graph, or a guessed normal source. In particular the radial FTC identity requires the full endpoint U=0, not just a projected real trace.

## 2. Normal, indicator and trace check

At a point X(r0,alpha,phi0) of the candidate boundary, r0=1+h(alpha,phi0). For EVERY phi the reference point X(r0,alpha,phi) and the full radial segment to X(1+h(alpha,phi),alpha,phi) remain in K_eta and in true A-fluid. Therefore

U(X(r0,alpha,phi))=integral_(1+h(alpha,phi))^r0 partial_r U(X(t,alpha,phi))dt.

Either integration orientation is allowed. Its absolute value is bounded by Kr times |h(alpha,phi0)-h(alpha,phi)|, hence by Kr omega(h). No normal derivative is substituted for partial_r in this FTC step.

The zero extension w is continuous across Sigma because its actual U trace is zero there. Thus its angular Fourier projection has a well-defined continuous value on the candidate surface. Its integral includes the exact indicator of the inside of B. At any angle where that indicator is zero the integrand is zero; where it is one the preceding actual-field bound applies. Consequently |w_m(rho(x),z(x))|<=Kr omega(h) on the entire Sigma. No derivative of the indicator was needed for this value estimate. The derivative-generated normal layer remains in the separate weak equation.

For the physical normal, complete exterior uniqueness gives q_B[p]=partial_nu U on Sigma, with nu the unit normal pointing out of B. Hence |q_B[p]|<=Kg independently of how steep the graph is. The steepness is retained in the ACTUAL dS and in Area(Sigma); neither is replaced by parameter area. There is no division by q or by a directional derivative, so all normal zeros are permitted.

## 3. Mode normalization and sign check

With w_m=(1/(2pi))integral w exp(-im phi)dphi, testing the full weak equation with w_m exp(im phi) yields

a_m(w_m,w_m)=(1/(2pi))integral_Sigma q_B[p]exp(-im phi)conjugate(w_m)dS.

The sign is positive for the shell-side minus exterior-side normal jump of the auxiliary zero extension. The boundary A contributes no weak term because the container test functions have zero trace on that rotational first wall. It has not been removed from the physical problem.

The whole reference container has rho<=7; at k=1,m=8 the exact coercive coefficient is64/49-1=15/49. In the common inner collar1<r<1+epsilon, every angle lies in B, so w_m=U_m and its meridian mass is at least cm(epsilon). The measure rho d rho dz in cm has no factor2pi, matching a_m. Actual transverse incident forcing and meridian unique continuation show cm>0. This does not replace the remaining modes by a single mode.

Thus the source pairing is a real positive energy, and the correct inequality chain is

(15/49)cm <= a_m(w_m,w_m)
 = real part of [(1/(2pi))integral q_B[p]exp(-im phi)conjugate(w_m)dS]
 <= (Kg Kr/(2pi))omega(h)Area(Sigma).

The factor2pi and the sign in M6.1 are therefore correct. No optical phase is chosen to make the source positive; positivity comes from the exact high-mode variational identity.

## 4. Scaling check

M006 consistently uses dimensionless coordinates. If physical lengths are restored, the container radius is7/k and the coercive coefficient is15k^2/49. With cm^phys defined using physical rho d rho dz and Kg^phys,Kr^phys physical gradients, the same inequality is

omega_phys Area_phys >= 2pi(15k^2/49)cm^phys/(Kg^phys Kr^phys).

Both sides have length cubed. One must not copy15/49 into physical coordinates without the k^2 factor. This is a clarification of scaling, not an error in the normalized draft.

## 5. What the bound adds, and its present limit

No normal, indicator, trace, source, sign or normalization error was found under the complete matching hypotheses above. The inequality is a legitimate source-dependent necessary budget for this conditional class.

Its mathematical uniformity is worth stating precisely: for FIXED epsilon,eta and an imposed finite area ceiling Amax, it supplies a positive lower bound on angular oscillation that is uniform over this class, without a bound on higher graph derivatives. This is an organized quantitative form of the rotational obstruction; a local continuity statement around each fixed smooth rotational wall does not itself print that uniform constant. That observation is not a novelty certificate or an accepted protected-range claim.

At present cm/(Kg Kr) is not bounded numerically or by a usable explicit analytic estimate, no physical Amax has been supplied as part of a successful construction, and arbitrarily large-area corrugation remains allowed by the original CB target. The one inequality cannot determine the full complex phase or create a wall. It therefore gives no executable new matching-range certificate, controlled near-root or actual state gain in this stage. World/whole-corpus firstness remains UNKNOWN. It should not be selected merely to manufacture an easy successful theorem.

This check does not assert that all stronger estimates are impossible. The complete fixed-geometry source test in B008 already supplies ordinary strong forward control; a useful actual-source geometric phase estimate remains the unproved step.

Outcome: M006 can be retained as an author-grade bounded necessary-budget calculation with its stated limitations. No external review/service verdict is requested or inherited. No new source or physical model is introduced.
