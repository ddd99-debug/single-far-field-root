# Exact actual-defect countertests at the complex dipole base

Set k=1,d=e_z and let a,b be the first two positive j_1 roots in
(4.493,4.494) and (7.725,7.726). Use the canonical exact infinite
first-order plane direction S,Y from the complete accompanying M33
proof, including its finite interval inverse and analytic infinite tail.
This is a carrying proof, not a previous verdict. Let h_l=j_l+i y_l,
τ_l=h_l(b)/h_l(a), κ_R=j_1'(R), α_a=Y and α_b=τY.

Define B by

    (Bu)_j=−j(j−1)u_j+2(2j+1)Σ_(l>j,l≡j mod 2)u_l.

At R=a,b define the exact entire boundary functions

    K_R=Σ α_R,lP_l'',
    L_R=Σ [h_l'(R)/h_l(R)]α_R,lP_l'',
    P_R=Σ { [h_l'(R)/h_l(R)](B bar(α_R))_l
                         −i(2l+1)i^l/[R²h_l(R)] }P_l.

For F#(t)=bar(F(bar(t))) set

    q_R=−[K_RP_R+(1−t²)K_R#L_R
                 −K_R#P_R#−(1−t²)K_RL_R#]/(2iκ_R),
    q_R=Σ_(l≥1)q_R,lP_l',
    n_l=Re(τ_l)q_a,l−q_b,l,
    C_l=n_l/Im(τ_l), l≥2,
    m_l=(−1)^floor(l/2)n_l(2l−1)!!/b^l.

All products are completed before applying the output τ multiplier.
The complete M34 proof identifies this q as the physical central
quadratic load and proves Im τ_l>0 for l≥2.

For this exact infinite field the following statements hold:

1. q_a,75>0, q_b,75>0 and Re τ_75>0. Therefore the two actual
   contributions Re τ_75 q_a,75 and −q_b,75 have opposite signs,
   so a universal termwise-reinforcement rule beginning at degree
   40 is false.
2. m_77>0 while m_79<0. In particular the proposed fixed-phase
   inequality m_l>0 for every l≥40 is false. This does not disprove
   every possible eventual phase rule with a later threshold.
3. |C_40|>10^41, |C_60|>10^70 and |C_80|>10^102.
4. For this canonical first derivative, under either specified
   linear incident path U_0+ε plane or (1−ε)U_0+ε plane, any
   smooth purely outgoing coefficient Z of ε² satisfying the
   complete second-order boundary problem must satisfy
   ||Z(a·)||_(L²(S²,dΩ))>10^103.

The complete full-tail error proof and the actual v3 Arb/Acb output
are parts of this computer-assisted statement. The finite matrix
or the earlier uncorrected v1/v2 outputs alone are not premises.

These finite but infinite-tail-certified conclusions do not prove
failure of rapid decrease of C_l, a positive-type lower bound for N,
nonexistence of a smooth second-order continuation, a nonlinear
family reaching one coefficient-one plane, or original obstacle
uniqueness. The original Goal remains outside this auxiliary theorem.


# Second complete theorem in this request

# Exact standing interpolation and a precise Mellin obstruction

For R>0 and integer l≥0 let u_l(R)=−R^(l+1)y_l(R)/(2l−1)!!,
with (−1)!!=1. Define

    A_R(w)=∫_0^∞ exp(−v)(v²+R²)^w dv,
    B_R(w)=R^(2w+1)∫_0^1 sin(Rv)(1−v²)^w dv,

using the real logarithms of the positive bases. Then A_R is entire,
B_R is holomorphic on Re w>−1, and for every integer l≥0,

    u_l(R)=[A_R(l)−B_R(l)]/(2l)!.

The positive part A_R(l)/(2l)! is the finite sum in equation (2)
of the complete proof. The normalized finite-segment correction
has bound R^(2l+1)/(2l)!; it must not be silently omitted.

With a_l=(1/2)_l/l!, the exact generating function is

    Σ_(l≥0)a_lu_l(R)z^l=cos(R sqrt(1−z))/sqrt(1−z), |z|<1.

For every integer L≥0, there is no complex finite-order distribution
μ supported in [0,1] whose moments satisfy

    u_(n+L)(R)=⟨μ,x^n⟩ for every integer n≥0.

For the fixed a,b of the complete first-order construction, equations
(3),(4) in the proof give an explicit meromorphic interpolation on
Re w>1 of the high-degree standing sequences S_l^0,Y_l^0, via the
displayed A_R,B_R and the explicit regular j integral. No pole or
vertical-growth bound for that quotient is asserted.

This rules out the specified compact finite-order scalar Mellin
model for normalized Neumann factors. It does not rule out all
integral representations for their quotient ν_l, infinite-order
analytic functionals, other complex-order contours, or a successful
Borel argument for the full physical N. It is not an original-goal
uniqueness result.
