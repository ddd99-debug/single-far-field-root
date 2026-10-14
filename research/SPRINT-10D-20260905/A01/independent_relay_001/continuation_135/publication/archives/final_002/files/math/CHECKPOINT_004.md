# Exact-compatible hostile test: two real dipole incidences on one fixed pair

This checkpoint follows the user steering archived externally as input/prompt_lineage/STEER_001.md. The approximate test in checkpoint 003 is NOT membership in K_d, is NOT the main outcome, and is not used to infer rank. Same T0, same T_N, no new actors or verifier dispatch.

## Carrying exact relation under test

For two exact compatible real fields, their shell Wronskian current W=e_1 grad e_2-e_2 grad e_1 is divergence free and vanishes on BOTH original walls. It has zero first normal derivative there. A possible route would treat these complete zero-wall identities as forcing W=0, or as forcing the whole singular angular quotient to have complex dimension at most one. The following actual E_ent example tests that inference. It does not yet test the order-zero restriction in T_rank.

## Constructed profiles and complete derivation

Choose coordinates (x_1,x_2,z) with z-axis d. Let X_j=(omega.d) v_j-(omega.v_j)d be the rotation vector field on S^2, acting on distributions by <X_j mu,phi>=-<mu,X_j phi>. Its divergence with respect to area is zero. Write R_j=z partial_(x_j)-x_j partial_z. Direct differentiation of the exponential gives H(X_j mu)=R_j(H mu).

Choose the caps in task 3.1 axisymmetric about d. Set mu=delta_d-delta_-d, mu_epsilon=eta_(epsilon,d)-eta_(epsilon,-d),

beta_j=(i/(2k)) X_j mu,
alpha_(j,epsilon)= -i(omega.v_j)/(4pi) + beta_j -(i/(2k))X_j mu_epsilon.

Then H beta_j=x_j cos(kz), since Hmu=2i sin(kz). Also

H[-i(omega.v_j)/(4pi)]=x_j j_1(k|x|)/|x|,
j_1(t)=sin(t)/t^2-cos(t)/t.

Because Hmu_epsilon=i M_epsilon, where M_epsilon is a real smooth axisymmetric function, odd in z, the two fields have a COMMON real factor:

H alpha_(j,epsilon)=x_j V_epsilon,
V_epsilon=j_1(k|x|)/|x|+cos(kz)-W_epsilon,
W_epsilon=[partial_z M_epsilon-z (partial_r M_epsilon)/r]/(2k),
r=sqrt(x_1^2+x_2^2).

At r=0 the quotient is its smooth extension. Axisymmetry gives partial_(x_1) M=x_1 (partial_r M)/r; Hadamard's formula writes this quotient as integral_0^1 partial_(x_1)^2 M(t x_1,x_2,z)dt. Thus its fixed C^m norm is controlled by a fixed C^(m+2) norm of M. The cap estimates give M_epsilon ->2 sin(kz), hence W_epsilon ->cos(kz), and V_epsilon ->V_0=j_1(k|x|)/|x| in every fixed compact C^m norm.

Let t_1 and t_2 be the roots of tan t=t in (pi,3pi/2) and (2pi,5pi/2), respectively. They exist, are unique in those intervals, and are simple: tan t-t has derivative tan^2 t>0 inside, changes from negative to positive, and j_1'(t_j)=j_0(t_j)!=0. Hence V_0 has two simple positive radial zero spheres |x|=t_j/k. The same uniform-transversality argument as in checkpoint 002 gives, for one sufficiently small FIXED epsilon>0, two complete axisymmetric smooth radial zero graphs of V_epsilon. They bound legal strictly nested CB obstacles D_-,D_+, with connected materials, walls and exteriors.

For j=1,2 let e_j=x_j V_epsilon on this full shell. Each is an entire real Helmholtz field restricted to the shell, is nonzero, and vanishes on both walls. The actual incident fields are x_j V_epsilon and the actual scattered fields are zero on BOTH obstacles. Therefore e_j belongs to E_ent for this SAME geometry, and its profile is exactly alpha_(j,epsilon). The correlated normals are

q_j=x_j partial_(nu_-) V_epsilon, r_j=x_j partial_(nu_+) V_epsilon

on the respective walls. Green's identity on each full obstacle gives S_-q_j=H alpha_j inside D_-, S_+r_j=H alpha_j inside D_+, and both corresponding layers zero in their own exteriors. All source and radiation identities are exact.

The singular parts beta_1,beta_2 are complex-linearly independent modulo C^infinity. Test in a small chart near d: their leading parts are nonzero multiples of the independent first derivatives partial_(omega.v_1)delta_d and partial_(omega.v_2)delta_d. A nonzero such distribution cannot be smooth. Consequently this actual compatible space has a singular quotient of dimension at least two. Its Wronskian is explicitly

W=V_epsilon^2(x_1 v_2-x_2 v_1),

which is nonzero on an open shell set, divergence free by axisymmetry, and vanishes quadratically on both full walls. Thus those exact complete-wall current identities do NOT force proportionality or a rank-one singular quotient.

## Exact scope and the remaining order-zero question

These spectra contain FIRST DERIVATIVES of deltas. Neither profile belongs to K_d of task 3.2, and no nonzero combination removes all derivative terms. Therefore T_rank and T_N are NOT refuted. This is an exact-compatible E_ent hostile test of a stronger geometric rank inference, unlike the approximate test in checkpoint 003. It uses the same actual q/r for every field and both complete original walls.

This result was not in the supplied scalar cap test or C134's abstract smoothing model; that is only a scoped comparison with supplied inputs. No primary-literature novelty certificate or new N coverage is claimed. Before freezing, recheck the rotation signs, the common-factor regularity at the axis, and the normal/Green constants.

## Why lowering to literal atoms is not free

Differentiation partial_(x_1)(x_1 V_epsilon) has a literal cos(kz) leading incidence, but on a zero wall its trace is x_1 partial_(x_1)V_epsilon, generally nonzero. Dividing by x_1 produces V_epsilon, but L V_epsilon=-2(partial_r V_epsilon)/r, not zero. Thus either proposed lowering operation loses an exact hypothesis (wall trace or PDE). This is the concrete next arrow to analyze, not an asserted way to create a pure plane compatible field.
