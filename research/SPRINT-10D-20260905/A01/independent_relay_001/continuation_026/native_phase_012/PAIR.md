# Downstream real-two-frame check

Author derivation while req2 runs; NOT included in either submitted request and not accepted as a carrying theorem. It tests whether the conjugate physical field supplies new information to the actual-source attack. No changed original incidence is allowed.

For a real analytic basis psi_j of the real shell eigenspace, write the regular outer source q_j=C_j+i B_j, where C_j is its cosine-kernel layer and B_j its sine-kernel layer. The latter is globally entire: sin(sqrt(z dot z))/sqrt(z dot z) has an entire power series, integrated over the actual compact source with its real density. Thus if q_phi=sum c_j q_j is entire for real t, then the regular source associated to the conjugate shell field is

 q_conjphi=sum conjugate(c_j) q_j
           =conjugate(q_phi)+2i sum conjugate(c_j) B_j

on real space and is entire as well. The first conjugation denotes conjugation of a function on real space, which extends by coefficient conjugation. This is precisely the real-two-frame constraint; the outgoing kernel itself is not conjugated in q_conjphi. For analytic t choices all coefficient conjugations are reflected holomorphic series c#(t), not anti-holomorphic functions of t.

The full first field satisfies W=p-u_0+S_1. Expand the actual S_1=sum b_lm h_l^(1)(r)Y_lm. Its canonical factorial coefficients are retained. Put

 J#=sum conjugate(b_lm) j_l(r) conjugate(Y_lm),
 S#=sum conjugate(b_lm) h_l^(1)(r) conjugate(Y_lm).

Then conjugate(S_1)=2J#-S# on real r, by h_l^(2)=2j_l-h_l^(1). The canonical full tail makes J# entire and S# outgoing. Therefore the actual regular first source for conjugate(phi) is

 q'_conjphi=exp(-iz)-conjugate(u_0)+2J#,

and the outgoing first source is -S#. This follows from the same exact Green representation and full moving-wall first data, not from conjugating an outgoing field into an outgoing one. The plane term exp(-iz) here is forced by conjugation; it does NOT change the original fixed plane exp(iz) or provide an original counterpair. J# has a smooth Herglotz density since its harmonic coefficients decay rapidly; it cannot remove that plane atom merely by being grouped with it.

I examined the positive-azimuth scaling of this second actual field. Let its projection on (e_+,e_-,e_z) be (c_+(t),c_-(t),c_z(t)). At zero it is (0,1,0). The full material first derivative is conjugate(W)+h partial_r conjugate(u_0), with h(r,theta)=[(b-r)v_a+(r-a)v_b]/(b-a). Its azimuthal orders are -2,-1,0, so c_+'(0)=0. Write

 c_+(t)=alpha t^2+O(t^3), c_-(t)=1+O(t), c_z(t)=beta_0 t+O(t^2),
 beta_0=<conjugate(W)+h partial_r conjugate(u_0),e_z>_L2/||e_z||_L2^2.

Unlike the first field, this one is normalized by lambda, with lambda=w/t. Its projected coefficients become (lambda^2 c_+,c_-,lambda c_z), so the same strong complemented limit would give

 fhat_-(w)+beta_0 w fhat_z(w)+alpha w^2 fhat_+(w).

The original first-field constraint is essential for eliminating an otherwise divergent linear c_+ term. If an analytic physical entire path exists, the common-disk argument applied to q_conjphi would make this second limiting regular field entire too. Since the first limiting regular field would already be entire, subtracting alpha w^2 times it removes the unknown second finite gauge. This suggests the additional necessary actual source fhat_-+beta_0 w fhat_z. Its m=0 first regular coefficient retains the reflected plane expression above. No approximation replaces the whole W in beta_0.

Downstream test: these are two independent normalized kernel directions, but neither the existence of two entire regular candidates nor their first coefficient identities presently continues either actual outgoing source to the complex stationary points. The characteristic source/transport conditions apply to each field separately and do not produce a sign or a nonzero scalar amplitude. No estimate relating their two unknown densities was obtained. This additional direction therefore did not repair the signed-tail or global contour gap in this run. It is retained as an unaccepted derivation to check if it becomes useful; no third-member argument, pure-plane endpoint, smooth-to-analytic selection theorem or new original closure is inferred.
