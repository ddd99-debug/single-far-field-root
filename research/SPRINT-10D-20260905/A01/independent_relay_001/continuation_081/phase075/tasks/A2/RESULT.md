# C081 A2 bounded author result

Terminal verdict: CHECKPOINT

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Requested mathematical model gpt-6-astra/ultra; backend identity UNVERIFIED. Original whole problem remains unresolved. No verifier call or independent acceptance is claimed.

The new mechanism is a real nonaxisymmetric quadrupole on the actual second Bernstein walls:

    rσ,t=rσ,beta2+t(omega1²-omega2²)Aσ(omega3),
    A+=(59P0-42P1+19P2+P3-11P4)/100,
    A-=(-59P0+39P1+24P2-78P3+35P4)/100.

The exact beta2 strings are preserved in every computation. `PROOF.md` gives the full new argument, dependencies actually read, rejected extrapolations and reproduction commands.

The exact geometry computation proves that |t|<=2 gives analytic admissible distinct obstacles, fixed exclusive balls, support B10, reach>1/60 and additional maximum-material-speed cost<501/250 along 0<=t<=2. This family can leave the old auxiliary core constraints; it retains the original admissibility conditions. Its current physical derivative is -v U_r on each own wall, with second source -2v w_r-v²U_rr. The old spherical curvature identity is explicitly replaced by the actual r',r'',q' identity.

The exact phase result is stronger than an optimized scalar: actual rotation alpha of one wall controls its entire mode2a through cos(2a alpha). The axisymmetric mismatch is invariant under that rotation, and generated modes cannot be assigned independent complex phases. First-order nonzonal response is orthogonal to the current mismatch; zero-mode correction begins quadratically while m=2 radiation begins linearly. A further exact argument excludes irrational alpha/pi at every nonzero amplitude; outside a finite unlocated amplitude set, exact equality requires alpha to be a multiple of pi/2. The aligned and sign-reversed cases remain open.

Executed binary64 diagnostics find a current-direction Hessian approximately -46.15585 when aligned, versus +1.28259 after rotating one quadrupole by pi/2. These signs have not received whole-wall/all-mode enclosures. Order-eight finite outgoing trials fail a hostile moved-wall check at t=1 (minus trace about1.224), despite an attractive trial far-field norm14.6153. An independent direct whole-wall collocation repair reduces that trace to about5.45e-4. Coarse t=2 fitting is decisively unreliable: weighted fitting residual0.000362 versus independent wall sample494.41. Neither favorable finite trial norms nor a small training residual is promoted.

The M48/Q128/m<=20 direct repair reduces the t=1 minus sampled defect to2.3781e-4, but worsens the t=1.5 defect to1.37168 while its trial norm agrees to roughly five decimal places. Increasing azimuthal collocation instead, from24 to60 at M40/Q96/m<=16, reduces the t=1.5 defect to0.00400769. The final M48/Q128/m<=20 solve with72 azimuthal nodes completed: trial full norm14.4571114331, plus sampled defect6.0321e-6, minus1.04990e-3. It took about375seconds for the two sides. This is a completed numerical repair, still without a whole-wall physical certificate. No processes remain in flight.

An exact outward dyadic certificate upgrades the coarse-fit hostile test: the frozen decimal-rational t=2 trial has trace magnitude strictly between450 and460 at mu=-3/8,phi=0 on its own admissible minus wall. This bound concerns that rejected outgoing trial, not the unknown physical field. `HOSTILE_POINT_CERTIFICATE.json` retains the integer endpoints and checks.

First open arrow: certify the frozen current-wall quadrupole trial against the complete physical response using a whole-wall value/tangential-gradient enclosure and full angular error bound.

Even closing this arrow yields a finite physical step. It does not solve the accumulated real two-wall matching constraints or the original arbitrary-obstacle alternative. A tiny scalar improvement is not an endpoint.

A guaranteed physical Hessian or finite-step certificate executable within20minutes is not ready. For the Hessian, current q/q-prime and derivative-feedback errors remain to be enclosed; the old beta2 response certificate does not supply them. A finite-step certificate at t=1/8 or1/4 is a more concrete target using the saved order-eight field, but its necessary two-variable whole-wall interval enclosure is not implemented. No further large computational campaign is proposed here.
