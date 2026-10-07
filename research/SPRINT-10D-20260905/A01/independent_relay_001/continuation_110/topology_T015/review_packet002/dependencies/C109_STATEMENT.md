# Non-small critical analytic propagation with an actual farther fluid level

## Complete declared validation object

This is a theorem about the **actual complex outgoing forward operator** on a specified axisymmetric geometric class. It is not an exact two-zero-wall construction, a real shape-control inverse, an enlarged zero-control branch, or a solution of either original CB/SC target.

Fix k>0, p=1/4, Q in (0,1), a=log Q=-D, sigma>0 and delta>0. Put H=sigma+D. Choose a far logarithmic level b>H+2delta and eta>0. The notation b in this theorem is a LOGARITHMIC LEVEL, not the dimensional radius in historical seed formulas.

Let Phi be a conjugation-real holomorphic meridian map on an open neighborhood of the closed annulus
 exp(-H-eta)<=|w|<=exp(b+eta).
For r=e^s define, by symmetric pole continuation,
 M_r=(Phi(r e^(i theta))-Phi(r e^(-i theta)))/(2i r sin theta),
 J_r=Phi'(r e^(i theta))Phi'(r e^(-i theta)),
 Z_r=(Phi(r e^(i theta))+Phi(r e^(-i theta)))/2,
 X_r=(r M_r sin theta cos phi,r M_r sin theta sin phi,Z_r).

Assume these REAL levels for a<=s<=b are a regular, outward-nested, smoothly embedded foliation of the actual exterior shell of their innermost material. Every level is a complete closed surface bounding a smooth bounded material D_s with connected exterior. Retain quantitative metric, inverse-chart and derivative bounds, regularity at both poles, and consistent positive-real branches of M and J. On the associated complex ellipses with the common eta margin assume M,J are nonzero with bounded reciprocals and the symmetric quotients are holomorphic; these are meridian coefficient/domain conditions. Global meridian univalence is a sufficient additional domain check when used, but outward real nesting is separately required.

Let P_s be the ACTUAL complete outgoing Helmholtz Dirichlet operator for D_s. Ordinary physical bounds mean bounds for P_s from the gauged H^(1/2) datum to H1 on a fixed TRUNCATED exterior containing the required real shell, with the exact whole outgoing spherical DtN. Such bounds expose the actual variational inverse and lifting norms. They do not assume an analytic forward inverse, C1 below, a real shape inverse, or a shell Dirichlet nonresonance. For the first conclusion retain the ordinary bound F_A for s=a; for the explicit inverse conclusion also retain the independent ordinary bound F_B for s=0. Uniform family conclusions require the corresponding ordinary bounds for that family.

Define A_tau^p by
 ||f||^2=sum_(l>=0)e^(2tau l)(l+1)^(2p)|f_l|^2
in normalized zonal harmonics Y_l0. All axial degrees are present. The outer spherical DtN defining the physical solver retains all l,m; no nonaxisymmetric shape inverse is asserted.

Then:

1. For the SAME actual outgoing field u=P_a[Q^(-1/2)M_Q^(-1/2)g], g in A_sigma^p, set y(s)=e^(s/2)sqrt(M_(e^s))u(X_(e^s)). There is an explicit finite constant, depending only on the declared geometric/coefficient bounds, k,Q,sigma,b,eta and F_A, such that
 sup_(a<=s<=delta)||y(s)||_(A_(sigma+s-a)^p)<=C_col||g||_(A_sigma^p).
There is **no angular-width loss and no closeness-to-sphere assumption**. The proof supplies a finite high-output absorption threshold, retains all lower modes through the actual physical norm, and takes a capped-weight limit without assuming the conclusion.

2. The actual normalized transfer
 K^+=Q^-N M_1^(1/2)(Tr_X1 P_a)Q^(-1/2)M_Q^(-1/2)
satisfies K^+=sqrt(Q)I+R^+, with R^+:A_sigma^p->A_sigma^(p+1) bounded. Its coefficient-reflected incoming companion has the same property. The remainder is compact on A_sigma^p; no gain of two orders or trace-class claim is made. The complete actual far-fluid trace is included.

3. The actual gauged DtN at level s is
 B(s)=1/2+M_s/(2M)+e^(-s)M^(-1/2)Lambda_s M^(-1/2),
 Lambda_s=e^(2s)M sqrt(J) T_s,
where T_s is the material-outward normal DtN. With A0=N+1/2, it is C1 as H^(m+2)_zon->H^m_zon for every integer m>=0 (with the corresponding finite smooth geometric bounds), while B:H^(m+1)_zon->H^m_zon is bounded and satisfies
 B'(s)+B(s)^2=A0^2-W(s),
 C'(s)-A0 C(s)-C(s)A0+C(s)^2=-W(s), C=B+A0,
 W=k^2 e^(2s)J+(J/M^2-1)/(4(1-mu^2)).
The identities are derived from the outgoing moving-domain problem, not used to choose a Riccati branch.

4. At any level c in [a,b] with positive width tau=H+c and b-c>tau, the same farther-level method and that material's OWN ordinary forward bound prove
 B(c)+A0:A_tau^p->A_tau^p
bounded, with the explicit constant in the proof. In particular at c=0 write its bound as c_B, derived from F_B and geometry. If M_- is the explicit complete multiplier bound of W(-x) on A_(H-x)^p for 0<=x<=D, then K^+ is a bounded isomorphism and
 ||(K^+)^-1|| <= (1+c_B)exp(D(1/2+M_-)).
This bound follows by a complete backward Volterra construction and matching BOTH physical Cauchy traces to the actual exterior of D_0. It never evaluates a previously defined exterior-D_0 field in its solid. All shell resonance relations are retained. The inverse remainder also maps A_sigma^p to A_sigma^(p+1).

5. The hypotheses admit genuinely non-small geometries: Phi(w)=B_scale(w+gamma/w), gamma/Q^2=1/2, with sigma+eta<(log 2)/2 and any finite b>H+2delta, gives nested prolate spheroids of inner axis ratio three. These materials are linear images of balls and have connected complete boundaries and exteriors. They are a forward-tool example, not two zero walls of the original plane.

The explicit constants may be large. None is a zero-control real-wall cost. No new interval of the C105 auxiliary branch, original-plane pair, near-root, or general uniqueness conclusion is asserted. The original fixed k,d are recovered by rotation/similarity x=Oy/k where a normalized convention is used; frequency and plane amplitude are not controls.

