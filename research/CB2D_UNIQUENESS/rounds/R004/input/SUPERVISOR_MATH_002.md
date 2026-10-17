# A concrete same-data calculation to consider after the initial reconstruction

This is a supervisor author calculation, not an independently checked theorem and not an instruction to manufacture another invariant. All initial R004 restrictions and the unchanged clock remain authoritative. Main should use this only if it supplies executable information about the actual K constant; A and C may reconstruct or reject it. B's mixed-source obligation remains independent.

There is a way to compute the already existing entire primitive T directly from the FULL ORIGINAL far field F. It does not introduce a physical incident wave. Write

    lambda_t=(ik/2)exp(-it), mu_t=(ik/2)exp(it),
    H(z,w)=(1/(2pi)) integral F(t) exp(lambda_t z+mu_t w) dt,
    H#(z,w)=(1/(2pi)) integral conjugate(F(s))
                                 exp(-lambda_s z-mu_s w) ds.

These are the actual Herglotz representation already proved in R002 M004, not a choice of density. Put E_ts=exp((lambda_t-lambda_s)z+(mu_t-mu_s)w). The candidate normalized entire primitive is

    T0(z,w)=(1/(4pi^2)) integral integral
      F(t) conjugate(F(s)) i cot((t-s)/2) (E_ts-1) dt ds.       (S1)

The apparent diagonal singularity is removable: lambda_t-lambda_s and mu_t-mu_s are O(t-s), while (exp(v)-1)/v is entire. The integrand and every field derivative are uniformly bounded on compact field sets after this cancellation, so ordinary compact dominated differentiation applies with the actual smooth F. There is no principal-value integral in (S1). Direct differentiation uses

    i cot((t-s)/2)(lambda_t-lambda_s)=lambda_t+lambda_s,
    i cot((t-s)/2)(mu_t-mu_s)=-(mu_t+mu_s)

to give dT0=alpha(H,H#), with T0(0,0)=0. Swap t,s and conjugate to check T0#=T0. This only identifies the existing primitive; it does NOT fix the invariant offset K=T0-C, or make K nonzero on any common component. Do not claim (S1) itself as principal progress.

The potentially substantive calculation is the remaining constant C from the ACTUAL deck integral. For a large z-loop with w fixed in the original source-separated domain, the two terms involving the original p,p# in gamma=alpha(U,H#)-alpha(U#,H) have zero integral: those terms are entire closed forms. Thus its deck constant can be evaluated using only the actual outgoing scattered field s=U-p and its reflected field, both already determined by F. No extra illumination is solved. One can use the full convergent outgoing multipole expansion outside a circle enclosing the original D, retaining every signed mode. With F(theta)=sum F_m exp(im theta), the conventions suggest

    H=sum i^m F_m J_m(kr) exp(im theta),
    s=(i/4) sum i^m F_m H_m^(1)(kr) exp(im theta),

which should be rechecked against the project's exp(i*pi/4)/sqrt(8*pi*k*r) radiation normalization before use. A positive z deck at fixed w is the half-turn in sqrt(zw), including the angular factor: it yields Delta s=-iH/2. This could determine C in terms of the original full far-field coefficients rather than leave an unnamed source-loop constant. It is an actual-source computation, but no favorable sign or source-exclusion consequence is claimed. Avoid termwise loop integration until convergence on the chosen fixed loop is justified.

Useful negative test: even a definite value or ambient nontriviality of C is insufficient unless it controls K on the relevant common H/H# components or prevents their access by the same S. A physical-diagonal sign is not an off-diagonal sign. If the whole calculation just re-expresses the known balanced identity with no new control, freeze it as such and do not expand it into a default endpoint. No new physical scattering or parameter matching is authorized.

Operational note: actual continuation is now workspace-write under the supported :workspace profile. Native Horizon permissions returned allow_launch_tasks=false, allow_launch_runs=false, max_parallel_sessions=0, accounts=[]; therefore no Horizon formalization is available/authorized in this round. Rethlas health is separate. No shared configuration was changed.
