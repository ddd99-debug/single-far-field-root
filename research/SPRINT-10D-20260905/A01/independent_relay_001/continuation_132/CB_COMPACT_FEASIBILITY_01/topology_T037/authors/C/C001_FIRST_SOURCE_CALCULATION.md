# C001 — first independent actual-source calculation

AUTHOR_RESEARCH. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE, current packet plus targeted predecessors. Requested gpt-6-astra/ultra; backend UNKNOWN. No descendants. No mathematical acceptance inherited.

All twelve T037 reference_path files and the complete wrapper/binding have been read before this calculation. Local hash receipt is INPUT_READ_RECEIPT.json. Memory service NOT_INITIALIZED: current user prohibits retries of historical denials. This directory is the sole new-write destination.

## Exact object and normalization

Fix coefficient-one p=exp(ik d.x), k>0. Set mu=d.omega. On the sphere r=x/k the actual outgoing scattered field is

 s(R,mu)=-sum_l (2l+1)i^l j_l(x) h_l(kR)/h_l(x) P_l(mu).

With h_l(t)~(-i)^(l+1)e^(it)/t and FF4, its Legendre far-field coefficient is

 F_l(x)=4pi i(2l+1) j_l(x)/(k h_l(x)).

The entire plane and all angular degrees remain in this identity. Rotational invariance and own-exterior uniqueness set nonaxial m to zero physically.

h_0(x)=-i e^(ix)/x, h_1(x)=-e^(ix)(x+i)/x^2, hence

 F_0(x)=-(4pi/k)e^(-ix)sin x.

At a=n pi, b=(n+1)pi, n a fixed positive integer, F_0(a)=F_0(b)=0, and j_1(x)/h_1(x)=x/(x+i). Consequently

 H_1=F_1(a)-F_1(b)=12pi^2/[k(a+i)(b+i)] !=0.

Signs in J037/v1 agree. This is degree-zero matching only, not a small full residual or new full-data state.

## Real wall controls: first nonautomatic finite-output calculation

For physical radial speed h(mu), the Euler derivative has whole wall trace -h q, where

 q_l=-(2l+1)i^(l+1) k/[x^2 h_l(x)].

Indeed j_l h_l'-j_l' h_l=i/x^2, obtained from the radial ODE and l=0 normalization. This gives the stated negative sign. The outgoing derivative multiplier is

 dot F_l=-(4pi/k)(-i)^(l+1)(hq)_l/h_l(x).

For h=P_0 and h=P_1, at x an integer multiple of pi, divide dot F by 4pi. The two complex-output columns (degree0,degree1) are

 c0(x)=(-1, A(x)), A(x)=3x^2/(x+i)^2,
 c1(x)=(x/(x+i), B(x)), B(x)=-3x(x^2+i x-1)/[(x+i)(x^2+3i x-3)].

This uses (mu q)_0=q_1/3 and (mu q)_1=q_0+2q_2/5, with q_0=k e^(-ix)/x, q_1=-3k e^(-ix)/(x+i), q_2=5k x e^(-ix)/(x^2+3i x-3). The finitely many coefficients enter by exact product selection; the forward field and derivative are still complete.

Let u_a,u_b be physical P0 speeds and v_a,v_b physical P1 speeds. Im dot H0=Re dot H0=0 holds exactly iff, for a real parameter t,

 v_a=(a^2+1)t/a, v_b=(b^2+1)t/b, u_b=u_a+(b-a)t.

On this real kernel the surviving complex tangent is

 dot H1/(4pi)=[A(a)-A(b)]u_a+
 {[(a^2+1)/a]B(a)-[(b^2+1)/b]B(b)-(b-a)A(b)}t.

Thus any alleged rank defect must be tested against these actual rational functions; the radial auxiliary-incidence optical row is not automatically a defect here. Exact determinant and forced-speed costs are the next calculation.

## Scope and first open arrow

No inverse/nonlinear radius has been supplied. A real tangent right inverse, even if shown below, will not imply that the finite residual lies within its nonlinear image. No n-dependent support escape or vanishing pair-distinctness can pay the common compact-family requirement. CB and SC remain unresolved.

## Reproducibility

Start from the displayed h0,h1 and h2=(3/x)h1-h0. Use the Wronskian, mu P_l=[(l+1)P_(l+1)+l P_(l-1)]/(2l+1), and ordinary complex rational algebra. No scattering discretization or float computation was used.
