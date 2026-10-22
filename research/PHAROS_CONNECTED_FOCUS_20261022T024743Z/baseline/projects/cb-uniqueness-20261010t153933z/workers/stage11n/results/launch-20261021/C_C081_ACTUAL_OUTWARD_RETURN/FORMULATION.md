# Physical formulation and precommitted finite diagnostic

Use the geometry, fixed source and band of SCOPE.md. Write Gamma=partial A,
nu for its normal into its own complete exterior G, U=p_0+s for its
actual sound-soft field, q=partial_nu U, and
Phi(x,y)=exp(i|x-y|)/(4 pi |x-y|). The complete actual equations are

  U(x)=p_0(x)-integral_Gamma Phi(x,y) q(y) dS_y, x in G;
  S_Gamma q=p_0 on Gamma;
  F(omega)=-integral_Gamma exp(-i omega.y)q(y)dS_y.

These conventions are the accepted part 1 of fact edce6d1507222d53.
At a resonant interior frequency the displayed single-layer equation
alone is not inverted or used to select q. q is the actual outgoing
Dirichlet source, equivalently partial_nu p_0-Lambda_G(p_0|Gamma).
No mode, wall patch or zero of q is discarded.

For each n=(64,20) and (80,24), take its full tensor grid of phi,theta
and put one source at X_{(2/5)a}(phi,theta), strictly inside A.
Solve the square complex collocation system

  sum_j Phi(X_a(phi_i,theta_i),y_j)c_j=-p_0(X_a(phi_i,theta_i)).

The resulting V_N=p_0+sum c_j Phi is exactly outgoing after subtracting
the original unit plane and solves Helmholtz on the whole own exterior
when the mathematical coefficients/coordinates are fixed. Its full
wall residual r_N=V_N|Gamma is retained. If E_G[f] is the actual full
outgoing exterior Dirichlet response, then exactly

  U=V_N+E_G[-r_N], q=q_N+Lambda_G[-r_N],
  F=F_N+F_{E_G[-r_N]}, F_N=sum_j c_j exp(-i omega.y_j).

There is no freely tunable incoming amplitude or physical density.
The finite-source systems are an approximation device for this one U.

The derivatives used in the computation are analytic:

  grad_x Phi=Phi(i-1/R)(x-y)/R, R=|x-y|;
  partial_r U_N = i(d_0.e_r)p_0 + sum c_j grad Phi.e_r,
  e_r=(cos(theta)cos(phi),cos(theta)sin(phi),sin(theta)).

Full wall normals and angular tangents come from differentiating the
exact a(phi,theta), not finite differences. Dense wall residual and its
two parameter derivatives, and q_N on that entire grid, are recorded.

Fixed finite sampling, not an optimization:

* Both source resolutions: same complete 64 x 32 angular grid and 65
  affine radial levels from a+1/5 to14/5. Retain full complex V_N and
  radial derivatives at all 133120 points per resolution.
* Independent wall check: 160 x64 tensor samples shifted by (1/3,1/5)
  of a cell. This is neither a supremum nor an inverse estimate.
* Fine source system only: an independently shifted 32 x16 x65 grid
  over the same complete band, to expose angular-grid dependence.
* Four predetermined side fibers (phi,theta)=(pi/2,0),(pi/2,pi),
  (3pi/2,0),(3pi/2,pi), each with1025 radial levels, both systems.
  These are additional witnesses, not a replacement for the full band.
* For every negative-to-positive sampled radial bracket on the main
  angular grid,16 bisections using the same finite source field; record
  the entire collection of roots, radial derivatives and imaginary
  residuals. Also count negative crossings and missing fibers. No
  single-root-per-fiber assumption is imposed.
* Full sphere diagnostic:64 Gauss-Legendre latitudes x128 longitudes,
  both systems, retaining the full complex finite-source far field.

No new geometry or phase is selected after seeing the output. The
run has one CPU, default2G/10min cap, at most the two specified dense
linear solves, bounded evaluation batches, and no subprocesses. Scripts,
arrays, coefficients, raw summaries and logs are under
../../computation/stage11n_c081_outward_20261022/ from this worker.

The anticipated numerical answer is deliberately weaker than a proof.
For the actual band values and derivatives the missing quantities are
delta_j=||E_G[-r_N]||_{C^j(K)}, j=0,1,2, together with validated
finite-sum evaluation and complete-cell coverage errors. If one fiber
has a certified finite-source positive lower bound m and delta_0<m,
that fiber cannot meet ANY scalar zero graph for this fixed zeta.
If a complete strip has margins c_0,c_1, transfer requires the value
error below c_0 and radial-derivative error below c_1 everywhere.
The full inverse and the omitted tail cannot be replaced by agreement
of these two solves. ERROR_AND_TAIL.md gives the precise obligations.

Post-run amendment, preserving the original plan above: the proposed
half-cell-shift32x16 angular grid is exactly the odd-index subset of
the64x32 grid, so its intended independent angular coverage was not
achieved. It is reported only as a duplicated subsample in RESULT.md.
No extra computation was launched. The160x64 wall-residual grid has
different noncollocation shifts and does supply a separate wall sample
set, still without any continuum or full-inverse certification.
