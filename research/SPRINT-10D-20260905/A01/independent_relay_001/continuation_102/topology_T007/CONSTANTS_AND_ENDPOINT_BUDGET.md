# Constants, actual costs and endpoint obligations

## Norms and fixed data

Normalized y=k O^T x with Oe3=d; return x=O y/k. No frequency, incidence
direction or final plane amplitude is adjusted. All modes are retained.
For normalized zonal harmonics the old squared norm is
sum e^(2 sigma n)(n+1)^(1/2)|h_n|^2. For Legendre P_n coefficients it is
equivalent to sum e^(2 sigma n)(n+1)^(-1/2)|h_n|^2.
The scalar output width is sigma+log(1/Q), with rows n+3 matched to n.

## Provenance of available constants

- 70, 20000, 20 and .04 belong to the old seed recurrence and full forcing
  tail. They do not control arbitrary changed geometry.
- The old full finite preconditioner certificate covers [.08,.09] and has
  q<.288140, Pnorm<5.623. Endpoint compatibility determinants are nonzero
  with opposite signs. These are read exact historical data, not new runs.
- The old Newton iteration uses a prechosen analytic width reserve and
  twelve geometry derivatives. Its constants require every stated local
  phase, flux, modulus, forward-inverse and embedding bound.
- Author B's late-tail norm bound <=4 results from a specified local
  perturbation (<1/4) of the old weighted tail (<1/2). It is a local
  existence of constants, not a certified new numerical radius or tube.
- Author A's L2 phase bound depends explicitly on t0, auxiliary density,
  physical area, radial envelope and normal norm. It gives no complex
  reciprocal or tail inverse bound.
- Author C's far-field current bound is an observable identity, with the
  actual auxiliary source pairing retained. It is not a wall-speed estimate.

## Separate budgets

| Quantity | What is controlled here | Beyond old local SECTION |
|---|---|---|
| Real inner/outer normal speeds | Old local augmented tangent; author B reconstructs O(1) analytic norms | UNPROVED |
| True two control speeds | O(t) on the selected local zero set with t< t0<1/2 | No zero-control tangent or integrated cancellation proved |
| Source center | Exact barycenter row, all tail feedback, coordinate speed recovered | No cumulative bound or new geometric compactness |
| lambda speeds | Complete true columns retained | No lower-rank estimate, simple root or integrable choice |
| Angular widths | Positive old final width with a fixed reserve | No uniform restart/total new width budget |
| Projection and flux | Old complex b_R and physical flux locally protected; lawful local chart test | No protected global complex chart |
| Gap/embedding/topology | Old small nested analytic-ball neighborhood | No nonclosing gap, channels, support or distinct limit proved |
| Full tail and nonlinear remainder | All old rows retained and old analytic-scale estimates | No new nonlinear Psi or moved-state self-map theorem |

For the task's actual source H=q_z+c1Q1,z+c2Q2,z, the endpoint requires
epsilon H ->0 in the actual source topology, with epsilon=1-t. Keeping
individual parameter or normal norms finite is not by itself this condition.
At every step all derivatives of H, including controlled z/lambda derivatives,
must be retained. No extra independent endpoint loading is allowed.

The final materials must be different lawful smooth CB/SC objects, all of
their physical walls zero for U=p+w and w outgoing on their complete
exteriors. Finite deformation length does not ensure a positive gap, and a
C2 limit alone is not a C-infinity endpoint. None of these global endpoint
obligations has been discharged in this stage.
