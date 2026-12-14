# Why minimizing harmonic extension separately on the two walls loses the incident test

This is an exclusion of one inference, using the notation of the intrinsic travel and capacitary manuscripts. It is not an original-pair construction. Take **any** nonzero smooth complex Dirichlet shell mode \(v\) at \(k^2\) in the smooth connected gap \(W=B\setminus\bar A\), for an arbitrary direction \(d\), and \(q_A,q_B\) in material-outward directions. For any intrinsic one-Lipschitz function \(h\) on \(\bar W\), put
\[
 P=(\nabla-ikd)v,\qquad Y=e^{-ikh}P,\qquad u_D=e^{-ikh}q_D .
\]
Let \(V_D\) be the decaying exterior harmonic vector with boundary value \(u_D\nu_D\). Write
\[
 {\cal E}_{A,B}(h)=2k^2\left(C_A-C_B-\int_{\Gamma_A}h b_A+\int_{\Gamma_B}h b_B\right)
                    -\mathcal B_A(u_A)+\mathcal B_B(u_B).
\]
There is no far field in this quantity. One has
\[
 \mathcal E_{A,B}(h)
   =\int_{G_A}|\nabla(Z-V_A)|^2
      + k^2\int_W(1-|\nabla h|^2)|P|^2
      >0,\qquad
 Z=\begin{cases}Y&\text{in }W,\\ V_B&\text{in }G_B.\end{cases}
\]
Indeed the identities for the shell stress and current express the parenthesis as \(\int_W(\rho-\nabla h\cdot j)\). The pointwise curl and divergence computation applied in the gap, followed by integration by parts with its two opposite orientations, expresses twice \(k^2\) times this integral as
\[
 \int_W|\nabla Y|^2
 -\int_{\Gamma_A}H_A|u_A|^2+\int_{\Gamma_B}H_B|u_B|^2
 + k^2\int_W(1-|\nabla h|^2)|P|^2.
\]
Subtracting and adding the two boundary forms cancels both curvature terms. The full vector traces agree at \(B\). Thus \(Z\) has finite homogeneous energy and lies in \(L^6\) on \(G_A\), giving exactly the claimed decomposition by harmonic projection. If equality held, \(Z=V_A\). In the shell each component of \(Y\) would then be harmonic. Hence \(\Delta |P|^2=2|\nabla Y|^2\) there. The identities below rule out equality without assuming regular rays for \(h\).

On \(G_B\), equality gives a harmonic field \(V_A\) normal at \(\Gamma_B\), matching \(Y\) from the gap. The modulus \(|V_A|^2\) is smooth through that wall. From the gap, \(\partial_{\nu_B}|V_A|^2=-2H_B|q_B|^2\) by the zero-wall Hessian formula for \(P\), since multiplication by the scalar phase leaves the modulus unchanged. Integrating the harmonic equation in \(G_B\) gives
\(\int_{G_B}|\nabla V_A|^2=\int_{\Gamma_B} H_B|q_B|^2\), the sphere term tending to zero. Thus the exterior field has zero curl and divergence by the boundary identity, and both vanish throughout \(G_A\) by harmonic continuation. In the gap the pointwise curl and divergence formula and the zero second integral then give \(\rho=\nabla h\cdot j\) almost everywhere. This contradicts \(\int_W(\rho-|j|)>0\) for every nonzero shell mode.

Consequently strict positivity of this difference, even simultaneously for every admissible shell weight, does not distinguish the incident atom. Imposing the full complex outgoing Cauchy condition on the individual outer wall would be additional information. The argument uses no assertion about the extendibility of an arbitrary mode and makes no subtraction across an unmatched hidden chamber.
