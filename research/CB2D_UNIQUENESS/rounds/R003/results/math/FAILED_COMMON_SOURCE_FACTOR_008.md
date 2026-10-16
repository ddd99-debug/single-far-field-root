# M / R003 / failed closure at nonisolated common source zeros

RH_MODE=RETHLAS_ONLY. Complete failed-method draft. This is NOT an obstacle construction, changed physical illumination, or physical counterexample search. It tests the specific implication needed after M_ISOLATED_SOURCE_BARRIER_007: whether entire Helmholtz/Herglotz structure alone excludes a nonisolated simultaneous zero of the two reflected source transforms.

## 1. The intended original-source inference

For the original actual source,
  H(z,w)=-integral_Gamma J((z-a)(w-conj(a)))q(a)ds,
and H# is its reflected physical conjugate. M007 excludes isolated joint zeros as accumulation points of unbounded actual sheets. To close the remaining corner-only case by that route one would need to rule out the surviving NONISOLATED joint-zero set for these particular transforms of the fixed-plane density q.

The attempted weaker inference is:
  an entire Helmholtz wave with a smooth Herglotz density
  and its reflected phase have only isolated common complex zeros.
This implication is false, as the exact function-theoretic calculation below shows. It does not settle the actual-q implication.

## 2. Exact Herglotz diagnostic

Use characteristic variables z=x+iy, w=x-iy and the entire one-variable function
  h(t)=sum_{j>=0} (-1)^j k^(2j+1)t^j/[2^(2j+1) j! (j+1)!].
Define
  H0(z,w)=z h(zw), H0#(z,w)=w h(zw).                  (2.1)
The coefficients are real. On the physical slice w=conj(z),
  H0=J1(kr) exp(i theta), H0#=J1(kr) exp(-i theta),
with their entire values at r=0. Hence they are reflected phases of one field, not independent choices.

Direct differentiation of the series gives
  4 partial_z partial_w H0+k^2 H0=0
and the same for H0#. Equivalently h satisfies
  t h''+2h'+(k^2/4)h=0.
The coefficient recurrence verifies this also at t=0.

They are smooth-density Herglotz waves:
  H0(x,y)=(1/(2pi i)) integral_0^(2pi)
       exp(ik(x cos phi+y sin phi)) exp(i phi) dphi,
  H0#(x,y)=(1/(2pi i)) integral_0^(2pi)
       exp(ik(x cos phi+y sin phi)) exp(-i phi) dphi.   (2.2)
For a direct proof, write the plane exponential as
  exp[(ik/2)(z exp(-i phi)+w exp(i phi))]
and multiply its two absolutely convergent power series. The first integral selects powers with the z exponent one larger than the w exponent, giving precisely z h(zw); the second selects the reversed exponents. The factors 1/(2pi i), all powers of k/2 and all factorials in (2.1) follow directly. No Jacobi-Anger identity is imported without proof.

There exists t0>0 with h(t0)=0. Here is the exact paid source route for this fact. Nemes arXiv:1606.07961, theorem 1.5 and appendix A, read in the same primary-source ranges as A_SOURCE_GROWTH_FOLLOWUP_003, applies with order nu=1 and truncation m=1, since 1<1+1/2. Its coefficient is a1(1)=3/8 and terminant order is 1. On the imaginary axes of the K argument, appendix B (B.1) bounds that terminant by one. The two Hankel connections and J1=(H1_1+H2_1)/2 give, for real r>0,
  J1(r)=sqrt(2/(pi r))[cos(r-3pi/4)+e(r)],
  |e(r)|<=3/(8r).                                    (2.3)
The original full K remainder theorem has |arg zeta|<3pi/2, real nu with |nu|<m+1/2, and the displayed coefficient/terminant bound. Thus both zeta=plus or minus i r satisfy every condition; no large-order assertion is used. The source's printed reversed remainder-difference equation (3.7) is not used.

At r_j=3pi/4+j pi with r_j>3/8, the bracket in (2.3) has sign (-1)^j. Continuity gives a positive zero r_* between two successive such values. Set t0=(r_*/k)^2. Then h(t0)=0, and the entire complex curve
  z w=t0
is contained in the common zero set of H0,H0#. It is nonisolated. The fields are not constant multiples: on the physical plane away from their zeros their ratio is exp(2i theta).

On that curve the two complex gradients are respectively
  z h'(t0)(w,z), w h'(t0)(w,z),
so their Jacobian determinant vanishes. The same conclusion holds if h'(t0)=0. Thus the derivative-degeneracy restriction alone does not eliminate this diagnostic either.

## 3. What the diagnostic does and does not establish

The calculation defeats the stated weaker entire-Helmholtz plus smooth-Herglotz implication. It retains fixed k, two reflected phases and a smooth angular density. It does NOT make this density the far field or normal trace of an original sound-soft obstacle illuminated by the fixed coefficient-one p. No obstacle, second wall, actual q, equality of scattering data, or outgoing total-field experiment is constructed or optimized.

The missing original information is precisely the coupled pair
  U=p-Sq, U|Gamma=0, s outgoing,
  H=-integral J q,
with q from that same physical solution. A freely specified Herglotz density cannot replace it. This failed implication therefore cannot refute the target and cannot authorize an auxiliary-illumination project.

## 4. Why division by a common factor has not closed the actual route

Suppose locally the actual H,H# share a holomorphic factor K:
  H=K h1, H#=K h2.
The actual determinant factors as
  V H#-V# H=K(V h2-V# h1).
The selected actual component is not declared to be K=0: its starting physical germ has H!=0. Away from K=0 it belongs to the residual equation
  V h2-V# h1=0,
and its actual logarithm remains
  R=4pi V/(K h1)
where the denominator is nonzero.

Dividing the determinant does not remove K from the full source equations or from R. It also does not make V,V# holomorphic through an arbitrary smooth source wall. Their full characteristic source jumps survive in the residual expression. No estimate bounds the residual quotient or proves legal continuation across the nonisolated joint-zero source set. Treating that set as a removable interior divisor would confuse a source-boundary limit with an interior point of Omega; M004's interior pole removal does not pay this boundary step.

The path-to-anchor argument in M007 genuinely fails here at a specified line: every small full sphere around a nonisolated joint zero can meet the joint-zero set, so the positive minimum m used there is no longer supplied. Choosing a different sphere or deleting the common factor does not prove that the actual path crosses a positive-joint-source barrier.

## 5. Decision and reproduction

The new source-specific attack has reached a precise boundary. M007 removes isolated joint-source zeros by global connectedness. Entire/Herglotz structure alone cannot remove the remaining nonisolated set, and factor division does not preserve a positive barrier. No displayed argument uses the original fixed-plane source to repair either failure.

First open arrow:
  the COMPLETE original-source equations and common action exclude the surviving mixed-collar / nonisolated-joint-source-zero arrival alternative for the actual N2 component.

Reproduce the absolutely convergent Fourier power-series selection in (2.2), the scalar h recurrence, the order-one remainder conditions and sign change in (2.3), then inspect the exact residual source equations after dividing K. This is a preserved failed closure, not a new calibration theorem claimed as the main deliverable. Terminal status for the original problem: CHECKPOINT.

