# 001. Complete sphere response and the exact source-range condition

Status: author derivation; no independent review or verifier submission.

## Hypotheses and notation

D=B_R(0), z=kR>0, d=e_3, and the normal points radially from material to fluid. Let Y_lm be a real orthonormal spherical-harmonic basis. For a smooth complex density g write g_lm=integral g Y_lm. All series retain every degree and order. Spherical Bessel functions j_l,y_l are the regular and irregular radial Helmholtz solutions; h_l=j_l+i y_l is outgoing.

## Exact response

The complete exterior response to H_g is

    V_g(r,n)=4pi sum_lm (-i)^l g_lm
       [j_l(kr)-j_l(z) h_l(kr)/h_l(z)] Y_lm(n).

Its wall value is zero. Its scattered part is outgoing; its incident part is precisely H_g. The real-axis Wronskian j_l h_l'-j_l' h_l=i/z^2 gives

    Q_l=k[j_l'(z)-j_l(z)h_l'(z)/h_l(z)]
       =-ik/[z^2 h_l(z)],
    (N_D g)_lm=4pi (-i)^l Q_l g_lm.                 (1)

The Wronskian also excludes h_l(z)=0 for positive real z. Consequently no multiplier Q_l vanishes, including at any interior j_l zero.

The coefficient-one plane p has the complete expansion

    q(t)=sum_l (2l+1) i^l Q_l P_l(t), t=d.n.       (2)

These formulas can be checked directly by substituting the radial ODE, wall value, Wronskian and outgoing asymptotic. No numerical radius choice is used.

## Exact range, without an unspecified inverse

For any candidate normal a with coefficients a_lm, there is an L2 source if and only if

    sum_lm |a_lm/(4pi Q_l)|^2 < infinity.          (3)

The source is then uniquely g_lm=i^l a_lm/(4pi Q_l). A smooth source is equivalent to finiteness of the same sum after multiplication by (1+l)^(2s), for every s>=0. This is an exact infinite-series range characterization, not a finite-mode test.

For fixed z, |Q_l| is asymptotic to k z^(l-1)/(2l-1)!! as l tends to infinity. Thus the source-range constraint is much stronger than ordinary smoothness or analyticity of a on the real wall.

## Phase locking and the complex-zero trap

On the real wall the identity is q a + conjugate(q) conjugate(a)=0; it is retained without division at zeros. In the zonal sector, q(t),a(t) extend to entire functions of the complex variable t for an L2 source, by the factorial multiplier decay and the polynomial bounds for P_l on compact complex sets. Write f^*(t)=conjugate(f(conjugate(t))). Then

    q a + q^* a^*=0                                      (4)

holds as an entire identity. Inferring that q^* divides a from (4) requires treatment of common complex zeros of q and q^*. At a common zero (4) does not force that divisibility. Even when a quotient is entire, its permitted growth must be established before it is called constant. Neither missing step is assumed here.

First open calculation: test an explicit complete phase-locked normal against (3), including possible cancellations supplied by common complex factors.
