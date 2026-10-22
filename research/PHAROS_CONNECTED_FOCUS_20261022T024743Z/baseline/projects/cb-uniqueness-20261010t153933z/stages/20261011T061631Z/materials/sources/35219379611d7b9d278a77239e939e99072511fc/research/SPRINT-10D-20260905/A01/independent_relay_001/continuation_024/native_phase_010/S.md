# Exact physical test of automatic angular regularity

Fix any k>0 and d in S^2. For every real t with 0<|t|<=1/1000, there are two explicitly defined distinct nested bounded open one-sided real-analytic (hence C-infinity) obstacles D_1(t) and D_2(t) in R^3, each with connected exterior, with the following properties.

Write r=k|x|, z=k d dot x, j0(r)=sin(r)/r with its entire removable value. Set

 q_t(x)=(1-it) j0(k|x|)+t cos(k d dot x),
 s_t(x)=t exp(ik|x|)/(k|x|),
 V_t(x)=q_t(x)+s_t(x)=j0(r)+t cos(z)+t cos(r)/r.

The walls are the unique radial roots r=rho_n(t,theta) in |r-n*pi|<1/10, n=1,2, of V_t(r theta/k)=0, and D_n(t) consists of the origin and all x!=0 with k|x|<rho_n(t,x/|x|). The field q_t is globally entire, including holomorphic extension to C^3. The same s_t is the actual outgoing sound-soft scattered field for q_t on BOTH obstacles, the whole boundary traces vanish, and its common far field is the nonzero constant t/k. Its only real singularity is the origin, strictly inside both obstacles.

In the connected shell D_2(t) minus closure(D_1(t)), k^2 is the first Dirichlet eigenvalue and its entire complex eigenspace is exactly span_C(V_t). More strongly, the COMPLETE vector space of globally entire Helmholtz incidences q for which these two fixed obstacles have the same full complex scattered far field is exactly span_C(q_t). Here the far field may depend on q; no prescribed-value fiber is substituted.

No nonzero member of this one-dimensional incidence space has an L2(S^2) Herglotz angular density. In particular there is no nonzero L2-density incidence shared by the pair, even though their entire-incidence ambiguity space is nonzero. The unique finite-measure density of q_t is

 mu_t=(1-it)/(4*pi) dOmega + (t/2)(delta_d+delta_{-d}).

The original coefficient-one traveling plane exp(ik d dot x) does NOT belong to this space. Thus the construction refutes automatic L2 angular regularity under actual whole zero walls, globally entire incidence, nonzero outgoing scattering and a finite (indeed one-dimensional) shell kernel. It does not construct a same-single-plane counterpair or prove full-class uniqueness. It does not classify the prior canonical six-control families or their prescribed first field.
