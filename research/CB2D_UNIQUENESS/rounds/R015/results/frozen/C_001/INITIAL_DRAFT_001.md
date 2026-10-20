# C_001 independent construction draft

RH_MODE = RETHLAS_ONLY. History visibility: this C workspace's supplied packet and historical references only. No current P/R draft received. Requested model/effort gpt-6-astra/ultra; backend weights UNKNOWN. This is an author draft, not an accepted theorem. It is frozen separately before cross-author exchange. Stage completion does not stop the round.

## Physical normalization

Set y=k O^T x, O e_1=d. In y coordinates p=e^{iy_1}, with coefficient one. Materials are sent back by x=k^{-1}Oy; F_physical(theta)=F_normalized(O^T theta) in the supplied normalization. All lengths below divide by k on restoration.

## Mechanism 1: nonnested reflection pair with protected asymmetry

Let S(x,y)=(x,-y), D a positive smooth radial graph r=r(theta), and D^S=SD. Since p(Sx)=p(x), exterior uniqueness gives U_{D^S}(x)=U_D(Sx), q_{D^S}(Sx)=q_D(x), and F_{D^S}(theta)=F_D(S theta). The exact nonlinear equation is therefore

    E(D)=F_D(theta)-F_D(-theta)=0 in L^2(S^1;C).

This computes both actual original responses by a physical symmetry, not by identifying off-root fields. The trial uses mean radius 3.5 and a fixed coefficient 0.35 sin(3 theta). Other low cosine and sine modes may vary within a bounded coefficient budget. Reflection changes the sign of every sine coefficient, so the fixed third sine coefficient prevents diagonal collapse. Both positive radial graphs contain a protected disk and have connected exteriors; their union/intersection are radial, so this chosen family introduces no hidden fluid. The construction covers only this family, not arbitrary original pairs.

For a real radial perturbation delta r, the actual normal speed is h=delta r*r/sqrt(r^2+r'^2). The true Eulerian derivative solves LW=0, W=-h q_D on the complete wall, W outgoing; DE=W^infinity(theta)-W^infinity(-theta). Neither q_D nor its zero points are independently adjustable. Numerical discovery will solve the original Dirichlet condition afresh for each geometry using a finite outgoing expansion, and explicitly record its nonzero boundary defect and uncomputed actual response error.

## Mechanism 2: double-eigenvalue shell with an exact outgoing source class

Choose the base radii a=j_{1,1}, b=j_{1,2}, the first two positive zeros of J_1. This is a spectral design, not a radius scan: J_1(r)cos(theta) and J_1(r)sin(theta) are independent real Dirichlet eigenfunctions of the annulus at eigenvalue 1. They are diagnostic shell functions, never substituted for p.

Let r_1=a+h_1(theta), r_2=b+h_2(theta), with real finite trigonometric h_j and sum of absolute coefficients at most 0.65 on each wall. The gap is at least b-a-1.3. Take the exact restricted field

    V_c(r,theta)=exp(i r cos(theta))
      + sum_{n=-M}^M c_n H_{|n|}^{(1)}(r)/H_{|n|}^{(1)}(a) exp(i n theta).

All singularities are at the origin, in both material interiors. The finite sum DEFINES this restricted class. Its omitted outgoing modes are exactly zero, while its plane wave is not truncated. Its full far field is -4i sum c_n exp(-i|n|pi/2)/H_{|n|}(a) exp(i n theta). Representation coefficients are not physical q.

The nonlinear equations are E_j(h_1,h_2,c)=V_c(r_j(theta),theta)=0 for every theta and both phases. At a root, both restrictions solve the complete original exterior Dirichlet problems, so exterior uniqueness closes physical realization. Off a root, neither trial is an actual sound-soft field. A least-squares elimination of c is only a finite discovery device and does not solve the remaining wall compatibility or supply a full-space split.

Any exact nested endpoint requires eigenvalue 1 of the shell to have real multiplicity at least two. Indeed Re U and Im U satisfy both Dirichlet walls. If a real nontrivial combination vanished in the shell, analytic unique continuation in the inner material's connected exterior would make the same combination of the full U vanish everywhere. The same combination of exp(ix) has order-one values on arbitrarily distant points, whereas s decays, a contradiction. Thus both shell phases are independent. The circular double eigenvalue meets this necessary spectral condition only; it does not match the incoming plane or its infinite angular content. The nonlinear calculation must test that additional compatibility.

## Output and error discipline

For mechanism 1, Fourier coefficient sums compute the complete L^2 far-field norm of each finite representation exactly at the algebraic level; the actual forward error remains unvalidated. For mechanism 2, dense boundary evaluations approximate a fixed parameter-space L^2 trace norm; continuous quadrature and roundoff errors remain unvalidated. Both probes will reevaluate the full nonlinear finite field after each accepted real geometry step, retaining the linear prediction and nonlinear remainder separately. No finite descent will be labelled a near-root or physical root.

First open arrow: obtain a protected, non-diagonal zero of the complete original nonlinear equations, with the forward/truncation, nonlinear remainder, and continuous-wall errors paid in one norm.

No U, B, N or complete general branch is currently established. The two mechanisms above, their actual computations, failures and reading scope will be preserved in the stage package.
