# Integrated whole-wall norm repair on the same geometries

For the zonal radial surface X=c+r(mu)omega, set s=sqrt(r²+(1−mu²)r_mu²). Its surface measure after azimuthal integration is2pi r s dmu. On the full box, r s <=(39/5)sqrt((39/5)²+64)<128. For a zonal composed trace b(mu), the exact metric gives

||b||²_(L²Gamma)=2pi integral r s |b|² dmu <=256pi integral |b|²dmu,

||grad_Gamma b||²=2pi integral [r(1−mu²)/s]|b_mu|²dmu <=2pi integral (1−mu²)|b_mu|²dmu.

The entire-wall Taylor-jet certificate gives valid cellwise upper bounds vb,db on |b|,|b_mu|. A cell centered at x0 of half-width delta=1/512 has integrals2delta and2delta(1−x0²−delta²/3) for these two weights. Summing their products with vb²,db² and using pi<22/7 yields the exact outward squared upper bounds in whole_trace_refined.py. Outward integer square roots give q>=||b||₂ and G>=||grad_Gamma b||₂. The two polar cells are included, and the angular metric suppresses their derivative weight exactly; no caps are removed.

The already proved full outgoing multiplier gives ||partial_nu e||₂<=8G+7q, and because partial_r e=(omega·nu)partial_nu e+omega_T·grad_Gamma b, also ||partial_r e||₂<=9G+7q. These are complete physical feedback bounds. The complete signed Green far-field estimate in current f normalization is

||f_e||₂<=sqrt(4pi A)[8G+8q]< (8448/7)(G+q),

because A<512pi, sqrt(2048)=32sqrt2<48 and pi<22/7. This direct estimate needs no new reciprocal theorem. Its pointwise companion is |f_e(hat x)|<=sqrt(A)[8G+8q]<328(G+q), since A<512pi<41². Thus point errors can be enclosed without applying point evaluation to an arbitrary L² function.

All these inequalities apply to each entire actual exterior separately. They add no smallness, auxiliary-incidence or nonresonance assumption, and do not turn a trial normal derivative into the actual q. Their q/G bounds are the input to A1's explicit source correction for the actual real shape derivative.
