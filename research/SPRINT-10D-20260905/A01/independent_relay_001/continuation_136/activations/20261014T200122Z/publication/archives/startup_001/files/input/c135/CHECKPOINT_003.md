# Actual two-wall approximation and the projection defect

Author research checkpoint. This is a mechanism test for the SAME T_N, not a different target or an asserted nonunique pair.

## Carrying question and new derived estimate

Could complete two-wall source continuity, followed by projection onto the full shell eigenspace, produce the missing angular rank bound? A quantitative test is available on EVERY fixed allowed geometry.

Let P_N be the standard spherical harmonic projection through degree N, and define

alpha_N^+=(I-P_N)delta_d, alpha_N^-=(I-P_N)delta_-d.

Each is one atom plus a smooth correction. Their two atomic coefficient columns are exactly (1,0),(0,1), independently of N. They converge to zero as distributions and their entire fields are superfactorially small on every fixed ball. More explicitly, for |beta|=m<=N, R>0,

sup_(|x|<=R) |partial^beta H alpha_N^±(x)|
 <= (N+2) k^m exp(kR) (kR)^(N-m+1)/(N-m+1)!.

Proof: alpha_N annihilates every restriction of an angular polynomial of degree <=N. Subtract from (ik omega)^beta exp(ik omega.x) its exponential Taylor polynomial through degree N-m. The remainder has the displayed exponential-tail bound. The projector kernel has L1 norm <=N+1 by Cauchy--Schwarz and its diagonal (N+1)^2/(4pi), so alpha_N has action bounded by (N+2) times the sup remainder. No Bessel truncation or numerical tail claim is involved.

For the actual scattering problems on both fixed obstacles, bounded outgoing solution/normal maps therefore make every fixed finite set of wall Sobolev norms, local fluid norms, and far-field smooth norms tend to zero at this same factorial type of rate (with finitely many extra derivative orders). These are actual responses to a common auxiliary incidence on the two original obstacles, not freely chosen sources. However their far fields need not agree exactly. This distinction is essential.

## Full two-wall identity, including the missing term

For any entire incident f=H alpha, let U_- and U_+ be its actual total fields on the two original obstacles. Put w=U_-|Omega, t=U_-|Gamma_+, q=partial_nu- U_-, r=partial_nu+ U_+, and tilde r=partial_nu+ U_- on Gamma_+. The difference U_--U_+ is outgoing on G_+ with trace t. Hence

tilde r=r+Lambda_+^out t.

The full shell representation is

w=S_+ tilde r-S_-q-D_+ t on Omega,

where D_+t=integral_Gamma+ partial_nu_y Phi(x,y)t(y)dS_y. The same signed layer combination is zero off the closed shell. In particular one may not drop D_+t or replace tilde r by r before proving t=0.

For every z in the WHOLE E, Green's identity gives integral_Gamma+ t conjugate(r_z)=0. Let H_E t be the unique homogeneous shell solution with traces (0,t), L2-orthogonal to E (defined only for these compatible t). Full Fredholm solvability retains all resonance modes; define H_E by a trace lift and the reduced inverse, not by inverting on E. Then

w=e+H_E t, e=Pi_E w,

g_e=f+S_+(Lambda_+^out t-r_(H_E t)) on D_+.

The last equation follows from r_e=tilde r-r_(H_E t) and the actual outer-obstacle identity S_+r=f inside D_+. It uses BOTH complete walls, the same w, and the actual exterior DtN map. It is an exact projection-repair identity. The correction is a smooth local Helmholtz germ in D_+; its entire tempered continuation is not guaranteed.

## First failed implication exposed

For alpha_N^±, t_N, e_N and the displayed germ correction all become factorially small in fixed finite norms, but the atomic coefficient determinant stays one. Thus no estimate controlling atomic rank by such norms can hold on all approximate two-wall responses with a modulus tending to zero at zero. The first invalid line of that proposed route is 'small full trace/normal defect, or projection to E, preserves the incident singular class while making an exact E_ent element'. Projection produces the explicit correction above and gives neither E_ent membership nor preservation of atoms. Exact compatibility t=0 remains indispensable.

This does NOT disprove T_rank: alpha_N^± are not asserted to be in K, and N indexes different smooth corrections. For each fixed N, a later angular cutoff L must tend to infinity before its Gram asymptotic is invoked. No remainder uniform in N is asserted.

## Next direct test

Derive the exact two-field flux identity for atoms plus smooth corrections and retain its radiation compensation. Compare its signed form with the positive critical Gram. This will decide whether the exact-kernel route gains a rank restriction that the approximation route lacks. Also check the zero-arc assumption with a genuine smooth compatible spherical mode, without treating that changed incident field as p.
