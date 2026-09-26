# Exact next physical test (unproved)

Let D_0 be the analytic solid torus in PROOF.md Section1 with
 R=3, a=4/5, epsilon=3/20,
 h=1+(3/20)[sin(phi)+(37/100)sin(2phi+theta)+(23/100)cos(3phi-2theta)].
Let d_0=(sin(7/10),0,cos(7/10)). Let U_0 be the COMPLETE sound-soft exterior solution at k_0=1 with EXACT incident exp(i x dot d_0), and q_0=partial_nu U_0.

Candidate statement, NOT proved: on gamma(phi)=X(phi,51/32), 0<=phi<=2pi, q_0 is nonzero and has winding +1.

This is an exact question about one actual physical obstacle. It is not a pair, not a theorem about all tori, and not the original target. For arbitrary original fixed k,d, rotate by Q d_0=d and scale x=Q y/k as in PROOF.md. Then normal derivatives scale by k, a positive real factor, so the winding is unchanged.

The candidate has a concrete falsification/verification interface. Read finite coefficient data from fine80.json or torus_candidate.json as explicitly specified decimal coefficients and compute the associated exact outgoing field V_N. Its true residual is r_N=V_N|partial D_0. The actual q_0 differs from q_N by partial_nu E_D0[-r_N]. A validated sup bound for this correction strictly below the whole-loop minimum of |q_N|, along with certified loop sampling/roundoff, would establish the winding. A failure of this bound would only reject that certificate attempt, not refute the candidate.

The same finite-source candidate gives two approximate boundary-normal critical points:
 (phi,theta)~(.8781044469912114,1.5645884144599445),
 (phi,theta)~(5.51978387451844,1.6196902782260651).
Finite-difference Jacobian determinants are about-.3530968 and+.3845430. These are NOT certified actual zeros. Certifying q on small surrounding rectangles by a full residual-to-C1 response estimate is an alternative executable route to testing boundary critical zeros in the original incident class.

Even success would not close the original second-wall problem: differing longitude degrees force critical normal zeros somewhere, whereas the simple toroidal doublet model has nowhere-zero normal trace. General shells can have critical normal traces and are not excluded.
