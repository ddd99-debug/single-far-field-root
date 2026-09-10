# Native nonlinear continuation

Terminal verdict: **CHECKPOINT**.

The full original fixed-plane inverse obstacle problem remains unresolved.
This lane supplies author proofs and exact computational evidence for new
infinite-dimensional steps; independent controller verification is pending.

The actual coupled quadratic M13 system is solved in every degree, including
its low equations and polar conditions. Together with the explicitly entire
J correction, it gives a full real second wall jet. The proof uses a bounded
infinite inverse with a uniform tail estimate, not a finite harmonic match.

The nonlinear continuation was then carried further:

- On I2=(1-eps)U0+eps p+eps²(1-eps)J/2, the cubic scalar outgoing
  coefficients must be 3r_l+6i s_l. Thus the old QTAIL returns exactly.
- On the further explicit path I3=I2+eps³(1-eps)J, a complete real cubic
  wall jet exists. Both paths have precisely p=exp(ik x·d) at eps=1.
  The constructed common Helmholtz field has an O(eps⁴) boundary residual
  in every C^m norm on actual admissible small deformations. That residual
  does not make it a physical sound-soft solution.
- For fixed I3 and this selected cubic jet, every noncentral fourth-order
  block is solved. The scalar degree-one compatibility is automatic by
  the current identity on the actual moving shell. The full smooth
  exterior fourth trace-jet equations reduce to one exact scalar tail
  criterion, QTAIL4, for their actual infinite source.

The one active first open arrow is:

> The actual fourth source f_r=24 Im J1−Im(Q4)_1 on fixed I3 satisfies QTAIL4.

Here Q4=4H T'+6K Z'+6H² Z''+4M F'+12HK F''+4H³ F''', and QTAIL4 is
the rapidity of

    h_l(a) [y_l(a) f_(b,l)-y_l(b) f_(a,l)] /
           [y_l(a)j_l(b)-y_l(b)j_l(a)], l>=2.

This is missing evidence, not a false-claim finding. Neither QTAIL4 nor
the old actual QTAIL was decided. Even a fourth trace jet would leave
inward extension where needed, exact nonlinear integration, and continuation
to admissible distinct obstacles at eps=1 to be established.

Exact integer interval executions certify principal inverse bounds below
13, 4.184, 1.750 and 1.173 for M02, M13, M24 and M35, respectively.
The analytic unsampled tail has operator bound below 10^-100, so the safe
finite inverse bound 10^6 yields a Neumann product below 10^-94. The
factorial actual-source estimates and reconstruction from infinity are
separate proof steps. Rounded N40/N60 computations reproduce the selected
first derivative and compute actual finite quadratic sources and M13 traces;
they are labelled diagnostic throughout.

Read `blueprint.md` for the assembled proof packet and original complete
target, `PROOF.md` for coupled inverses and quadratic sources, `GEOMETRY.md`
for real heights and cubic equations, and `FOURTH_ORDER.md` for the exact
next scalar criterion. `RESUME.md` contains reproducible commands and the
frozen continuation input. `CHECKSUMS.sha256` binds the artifacts.

RH_MODE=RETHLAS_ONLY; history visibility=original first, matching selected
A references second, then public primary sources and this lane only. One
bounded gpt-6-astra/ultra geometry helper was used. Effective backend identity
is unverified. No B, Git, Goal, shared configuration, service, runtime or
package changes were made. No duplicate verifier was called and no
`blueprint_verified.md` or fabricated verification JSON was produced.
