# S4/001: complete finite radius derivative on both actual arrays

AUTHOR S4, SAME T033/CB-7H-01; requested gpt-6-astra/ultra,
fork_context=false, no descendants. Backend UNKNOWN. This is author research,
not a review or an acceptance. RH_MODE=RETHLAS_ONLY. Visibility is the assigned
task and explicitly read mathematical sources, recorded in READ_SCOPE.json.
No Goal, Git, service, account, memory/search retry, floating scan or verifier
action is used. Only the assigned S4 directory is writable by this role.

## Objects and exact conventions

The coefficient-one incident plane p(x)=exp(ik d.x) and both old backgrounds
D_j are fixed. Let G_j=Phi+R_j be each background's complete outgoing
Dirichlet Green kernel. All centers x_i=-Rd+z_i and sphere collars are in
genuine common remote fluid. Write

    b_ji(t)=h^2(sigma_i+t eta_ji),  beta_ji=h^2 eta_ji,
    y_ji(xi,t)=x_i+b_ji(t)xi,  r_ji=beta_ji/b_ji.

The profiles eta_1 and eta_2 are independently REAL. Common profiles are
eta_1=eta_2; they are not the only admissible controls. At t=0 the baseline
radii are common. Centers and the set of cells do not move. Each radius is
uniform on its own sphere but may vary arbitrarily between spheres.

On the complete sphere spaces X=H^(-1/2), Y=H^(1/2), with weights (2l+1)^-1
and (2l+1), set v_ji=sqrt(b_ji) tau_ji. The physical layer density is
v_ji/b_ji^(3/2); the actual area element is b_ji^2 dS. Thus the representation
weight is sqrt(b_ji), not b_ji or b_ji^2. Let

    A_j v_j=g_j,  g_ji=sqrt(b_ji) U_j(y_ji),
    A_j,ii=S_(k b_ji)+b_ji R_j(y_ji(.),y_ji(.)),
    A_j,il=sqrt(b_ji b_jl)G_j(y_ji(.),y_jl(.)) (i!=l),
    Q_j v(theta)=sum_i sqrt(b_ji) int U_j(y_ji(omega);-theta)v_i(omega)dS,
    H(t)=F_1-F_2-Q_1 v_1+Q_2 v_2.

U_j in these kernels is the complete OLD physical field, evaluated only in
its own actual fluid. The layer representation imposes zero on all old and
new walls; v_j is solved, not selected. All density harmonics and output
angles are retained.

## First derivative: exact at every legal positive radius

In one j block abbreviate b_i, beta_i, r_i. On an off-diagonal kernel define
D_il=beta_i xi.grad_x+beta_l omega.grad_y. Then

    dot A_il=sqrt(b_i b_l){(r_i+r_l)G_j/2+D_il G_j}.

On the diagonal put rho=|xi-omega| and
D_ii=beta_i(xi.grad_x+omega.grad_y). The exact formula is

    dot A_ii(xi,omega)
      =ik beta_i exp(ik b_i rho)/(4pi)
        +beta_i R_j+b_i D_ii R_j.

The free diagonal term extends continuously through rho=0. The other terms
use the smooth reflected kernel, including all return scattering.

    dot g_i=sqrt(b_i){r_i U_j/2+beta_i xi.grad U_j},
    dot Q_j v=sum_i sqrt(b_i) int
       {r_i U_j(y_i;-theta)/2+beta_i omega.grad U_j(y_i;-theta)}v_i dS,
    dot v_j=A_j^(-1)(dot g_j-dot A_j v_j),
    dot H=-dot Q_1 v_1-Q_1 dot v_1+dot Q_2 v_2+Q_2 dot v_2.       (1)

The inverse in (1) is the complete finite forward inverse; its coercivity
and the variable-profile realization are addressed in S4/002. Equation (1)
already shows why differentiating only the scalar alpha loses terms.
The derivative of the physical area is 2r_i times that area; the derivative
of b_i^(-3/2) contributes -3r_i/2 to the pulled-back physical density.
Together they give precisely r_i/2 in the representation, plus dot v_i.

## Second derivative and a finite nonlinear cost

These are linear radius paths, so beta_i is constant. Direct differentiation
gives, for i!=l,

    ddot A_il=sqrt(b_i b_l){D_il^2 G_j+(r_i+r_l)D_il G_j
                                      -(r_i-r_l)^2 G_j/4},
    ddot A_ii=-k^2 beta_i^2 rho exp(ik b_i rho)/(4pi)
                                      +2beta_i D_ii R_j+b_i D_ii^2 R_j,
    ddot g_i=sqrt(b_i){-r_i^2 U_j/4+r_i beta_i xi.grad U_j
                                          +beta_i^2(xi.grad)^2 U_j}.

The formula for ddot Q is obtained by replacing U_j in ddot g by
U_j(.;-theta), multiplying by v_i and integrating. Also

    ddot v_j=A_j^(-1)(ddot g_j-ddot A_j v_j-2dot A_j dot v_j),
    ddot H=-ddot Q_1 v_1-2dot Q_1 dot v_1-Q_1 ddot v_1
             +ddot Q_2 v_2+2dot Q_2 dot v_2+Q_2 ddot v_2.        (2)

Every norm here is of a specified actual kernel or its displayed derivative.
For a legal interval with inverse bound kappa define finite suprema
a_m=max_j sup||partial_t^m A_j||, g_m=max_j sup||partial_t^m g_j||,
q_m=max_j sup||partial_t^m Q_j||. Then

    V0=kappa g_0,
    V1=kappa(g_1+a_1 V0),
    V2=kappa(g_2+a_2 V0+2a_1 V1),
    ||H(t)-H(0)-t dot H(0)|| <= t^2(q_2 V0+2q_1 V1+q_0 V2).  (3)

This follows from the integral Taylor remainder and (2), with two backgrounds.
The constants are finite for the stated finite separated geometry; they are
not asserted uniform in R or a CB strong geometry norm.

## Legal interval and scope

If 0<sigma_-<=sigma_i<=sigma_+ and E=max_ji|eta_ji|, take |t|E<=sigma_-/2,
h^2(sigma_++|t|E)<h/4, k h^2(sigma_++|t|E)<=1/4, and retain clearance from
both old materials. Then the speed on the actual sphere is beta_ji in the
solid-outward normal direction. All radii remain positive and the spheres
remain disjoint. The materials still have disconnected components.
Small speed does not provide uniform curvature control:

    partial_t(1/b_ji)=-eta_ji/(h^2(sigma_i+t eta_ji)^2).

Shared radii preserve common sphere walls; differential radii need not.
Neither case supplies any connected-material realization.

Reproduction: differentiate the three exact finite operators above, solve
the displayed full linear equations, and use the coercivity norm rather
than a free large row-sum norm. No numerical computation is asserted.

First open arrow at this initial save: determine the all-angle real range
and useful source-specific cost of (1), including both common and
differential profiles. Subsequent files address this arrow at sheet level
and prove the return to positive-radius wall speeds.
