# Algebra audit of the endpoint-preserving dipole tilt

Terminal verdict: PROVED.

Scope: the exact conditional algebra and sector statements below. RH_MODE=RETHLAS_ONLY; required gpt-6-astra/ultra, effective backend identity UNVERIFIED. No verifier was called. No smooth second-order range result or original obstacle conclusion is asserted.

## Hypotheses and definitions

Use the exact first-order solution and notation in RESULT.md. In particular G=sum G_l P_l, G_0=G_1=0, H_j=sum_(n>=j,n=j mod2)G_n, t_l=h_l(b)/h_l(a), I_l=Im(t_l), c_l=l(l-1)/(2l+1), and

sum_(n>=l+2,n=l mod2)(t_n-conjugate(t_l))G_n
 -i c_l I_l G_l = F_l,
F_l=(i/2)(-i)^l I_l h_l(a).                       (1)

The complete first-order range relation, not a finite truncation, is assumed. G,H rapidly decay. On R=a,b, f_R=s²g_R with conjugate(g_R)=(T_R G)'', where T_a is identity and T_b has multipliers t_l.

Let c be an arbitrary complex constant and Z=j1(r)c mu. Consider the entire incident path

q_t=(1-t)[q0+t Z]+t p
   =q0+t(p-q0+Z)-t²Z.                            (2)

It has q_0=q0, q_1=p exactly, q'_0=p-q0+Z, and q''_0=-2Z. Since Z vanishes on both base spheres, W_new=W+Z satisfies the same first-order wall equations with exactly the same real velocity rho_R. This is an allowed change of the incident path, not an outgoing homogeneous first-order field for the original affine incidence path.

## 1. Extra self forcing and normalization

The new first-field radial derivative differs by gamma_R c mu. Thus the full second-order forcing H=-2rho_R W'_R changes by

Delta H_R=-2rho_R gamma_R c mu.

With rho_R=-(s/gamma_R)[g_R exp(-i phi)+conjugate(g_R)exp(i phi)], its m=1 coefficient is

Delta H_R,1=2s c mu conjugate(g_R).

Consequently, if h_R=Im(H_R,1)=s e_R,

Delta e_R=2mu Im[c conjugate(g_R)]
         =2mu Im[c (T_R G)''].                    (3)

There is no missing gamma factor or additional factor two: the derivatives use U=q0+tW+(t²/2)V and r=R+t rho+(t²/2)eta.

Differentiate the exact Legendre identity
mu P_n'=nP_n+sum_(j<n,n-j even)(2j+1)P_j. This gives

mu P_n''=(n-1)P_n'
 +sum_(j<n,n-j even)(2j+1)P_j'.                  (4)

For l>=1 define

Q_l(a)=(l-1)G_l+(2l+1)H_(l+2),
Q_l(b)=(l-1)t_lG_l+(2l+1)sum_(n>=l+2,n=l mod2)t_nG_n.

Since P_l^1=-sP_l', equations (3)-(4) yield the exact coefficient sign

Delta h_R,l=-2 Im[c Q_l(R)].                    (5)

## 2. The outgoing second trace and the exact shift of x_l

Although the total second derivative V_new has incident part -2Z, the field V_new+2Z is outgoing and has exactly the same traces as V_new on both spheres. Therefore the outgoing trace propagation used in the self rows is still valid after this subtraction. This does not mean V_new itself is outgoing.

Put r_l=Re(t_l). Equation (1) gives

Q_l(b)-r_lQ_l(a)
 =i I_l[(l²-1)G_l-(2l+1)H_(l+2)]+(2l+1)F_l
 =i I_l[D_l+(2l+1)(-i)^l h_l(a)/2],

where D_l=(l²-1)G_l-(2l+1)H_(l+2). Indeed the G_l coefficient is (l-1)+l(l-1)=l²-1, and the H coefficient comes from conjugate(t_l)-r_l=-iI_l.

Thus

Delta R_l=Delta h_b,l-r_lDelta h_a,l
 =-2 I_l Re[c D_l]
  -I_l Re[c(2l+1)(-i)^l h_l(a)].

For every l with I_l!=0, the necessary real inner coefficient changes by exactly

Delta x_l=
 -Re[c(2l+1)(-i)^l h_l(a)]
 -2Re[c((l²-1)G_l-(2l+1)H_(l+2))].             (6)

This confirms the proposed sign and normalization.

At l=1, I_1=0. The undivided row still has Delta R_1=0, consistent with exact flux cancellation. The value of x_1 remains free. Formula (6) must not be stated as a forced value of Delta x_1 by division through I_1. Under the separate nonresonance argument it applies to every l>=2.

## 3. Two explicit real large-order directions modulo rapid decay

D_l rapidly decays, so the last term in (6) is rapidly decaying for every fixed c. The regular spherical-Bessel sequence (2l+1)j_l(a) also rapidly decays. Write c=u+iv, u,v real, and h_l=j_l+i y_l. Then the nonrapid parts of (6) are

l even:
Delta x_l = v(2l+1)(-1)^(l/2)y_l(a) + a rapidly decaying remainder;

l odd:
Delta x_l = -u(2l+1)(-1)^((l-1)/2)y_l(a) + a rapidly decaying remainder.  (7)

Thus this axial dipole path freedom supplies precisely two real Neumann/Hankel large-order sequences modulo rapid decay, one on each parity. This is a finite-dimensional description of the available repair, not proof that the baseline forcing lies outside or inside the resulting affine smooth range.

For a single degree with K_l:=(2l+1)(-i)^l h_l(a)+2D_l nonzero, choosing c=x_l conjugate(K_l)/|K_l|² gives Delta x_l=-x_l. K_l is nonzero for every sufficiently large l because the Hankel factor grows factorially while D_l rapidly decays. Hence any one sufficiently high finite row can be cancelled by a suitable choice of path tilt. The same c must satisfy every other row, so this observation does not repair the infinite tail.

In particular the finite magnitude certificate for the affine path q0+t(p-q0) must not be presented as invariant under every endpoint-preserving incident path.

## 4. Transverse dipoles have no self-phase contribution

For arbitrary complex c_x,c_y, a transverse dipole is

Z_perp=j1(r)s[c_x cos(phi)+c_y sin(phi)]
      =j1(r)s[d_+ exp(i phi)+d_- exp(-i phi)],

d_+=(c_x-i c_y)/2, d_-=(c_x+i c_y)/2.

It again vanishes on both basewalls, so rho is unchanged. Multiplication of its radial derivative by rho, whose azimuthal orders are -1 and +1, produces only orders -2,0,+2. Therefore Delta H has no m=1 coefficient at all. In particular transverse dipoles do not change any self-phase x_l row through this mechanism. They can change other second-order paired sectors, so they are not globally irrelevant.

The corresponding second incident derivative -2Z_perp also has zero traces. Adding it back to V produces an outgoing second field with the same traces, exactly as in Section 2.

## Dependencies, limits, and first missing implication

The only imported mathematical data are the explicitly assumed exact first-order row (1), smoothness, and elementary spherical/Legendre conventions already grounded in RESULT.md. Every tilt identity above follows by differentiation, Fourier-sector multiplication, and direct substitution. No external paper theorem or finite-mode approximation is used.

The next open arrow is whether a single complex c can make the complete second-order self sequence rapidly decaying and simultaneously satisfy all paired and polar conditions. Equations (6)-(7) specify the allowed axial repair exactly. They do not decide that arrow, nonlinear continuation, or the original target.

