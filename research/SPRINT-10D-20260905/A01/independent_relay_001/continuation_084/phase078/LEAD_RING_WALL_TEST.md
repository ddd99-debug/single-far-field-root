# Lead complete-wall test for a compact branch ring

AUTHOR_RESEARCH, new complete derivation under review; explicitly an auxiliary global realization ansatz, not an actual sound-soft field. Fixed original k>0, d unit and coefficient-one p=e^{ik d dot x}. Let a>0, R=s+it be any locally analytic nonzero square-root branch of rho^2+(z-ia)^2, and W=p+c e^{ikR}/R with c nonzero constant. Conjecture proved below at the algebra/local-surface level: W has no nonempty C1 surface patch of zeros wherever the branch is smooth. Thus this bounded-singularity outgoing ansatz cannot produce even one complete sound-soft wall. Domain/branch source details are complementary R2 work.

Off the axis and s=0 plane, (s,t,phi) are coordinates with z=-st/a and rho^2=(s^2+a^2)(1-t^2/a^2). Here |t|<a, s!=0. The modulus equation W=0 is A=log(s^2+t^2)/2+kt-log|c|=0, with A_s=s/(s^2+t^2)!=0. A zero surface patch must be open in this regular amplitude surface. This is a genuine dimension argument via local submanifold charts, not an assumption of rotational symmetry.

Rotate only coordinates about the fixed ring axis so d=(d_perp,0,d_z). On the amplitude surface, a local phase equation is B=ks-k d_z z-k d_perp rho cos(phi)-arg(s+it)+arg c = pi mod2pi. If d_perp!=0, its phi derivative k d_perp rho sin(phi) cannot vanish on an open amplitude-surface patch. Thus no open zero surface occurs for nonaligned incidence.

If d is aligned, d_z=sigma=+1 or -1. Then B=ks(1+sigma t/a)-arg(s+it)+constant. Put Q=s^2+t^2. Along the amplitude curve s=s(t), constancy of B requires

  Q(A_s B_t-A_t B_s)
   = Q(sigma k/a-k^2-sigma k^2 t/a)
       -2 sigma k t^2/a-2kt-1 =0.

On A=0, Q=|c|^2 exp(-2kt). An open patch yields an interval of t, so the real-analytic entire function

 H(t)=|c|^2 exp(-2kt)(sigma k/a-k^2-sigma k^2 t/a)
       -2 sigma k t^2/a-2kt-1

would vanish identically on R. Letting t tend to +infinity contradicts its nonzero quadratic term. This continuation is of an explicit scalar analytic identity; it does NOT continue a physical field through a solid.

Exceptional sets: a C1 embedded two-surface cannot lie in the one-dimensional axis or ring. If a surface patch lies in s=0 (the branch disk interior), then R=it with t nonzero and the amplitude relation is log|t|+kt=log|c|. It cannot hold on an open planar patch because t=+/-sqrt(a^2-rho^2) varies there and derivative 1/t+k vanishes at at most one value. If no open patch lies in the exceptional set, some point off it gives the preceding contradiction. A surface intersecting the ring cannot support a finite smooth Dirichlet trace because c/R is singular there; this is not healed by the bounded plane.

For a=0, modulus forces |x|=|c| and any C1 zero patch must be open on that sphere. The phase k|x|-k d dot x-arg|x|+arg c cannot be constant on an open sphere patch for k>0,d unit. So the real-source limit does not supply an escape. For c=0, p is nowhere zero. A real translation of the source center only introduces a fixed unimodular factor in the analysis and never changes the prescribed original incoming amplitude.

Independent hostile check of the Jacobian: expand A_s=s/Q,A_t=t/Q+k,B_s=k(1+sigma t/a)+t/Q,B_t=sigma ks/a-s/Q. Multiplying the determinant by Q gives exactly the displayed expression. Do not treat a stationary phase point as an interval, or a nodal curve as a wall.

Physical payoff/limit: a compact branch locus avoids the old infinite-ray defect, and the outgoing branch has full finite far field. Nevertheless the same exact unit plane cannot cancel this single global response on any open material face. This rules out this ansatz for every smooth obstacle, not merely a preselected target. It does not exclude arbitrary physical scattered fields, sums of different sources, or original same-data pairs. Free coefficient c is allowed here solely to make the negative test stronger; no source is claimed as an admissible original control.
