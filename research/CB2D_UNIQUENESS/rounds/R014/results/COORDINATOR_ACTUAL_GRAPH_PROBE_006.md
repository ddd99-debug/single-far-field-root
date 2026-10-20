# R014 coordinator 006 — fixed actual graph linear diagnostic

2026-10-20 UTC. AUTHOR_DIAGNOSTIC / UNCERTIFIED_NUMERICAL.
Same activation and deadline; the Hong Kong calendar changing to October 21
does not restart this round. No nonlinear geometry optimization was run.

Object: precisely C001's original-plane disk trial k=1, d=e₁, amplitude one,
inner a=1 and trial outer b=4. Arbitrary preassigned k,d can be recovered by
the already stated scaling/rotation; this numerical diagnostic itself uses
those normalized coordinates. There is one fixed geometry, not a shape scan.

The actual full formulas used are

    q_n=−2 i i^n/(π H_n(1)),
    T_n=i^n[J_n(4)−J_n(1) H_n(4)/H_n(1)],
    b_n=i^n[J_n'(4)−J_n(1) H_n(4)/H_n(1) · H_n'(4)/H_n(4)],
    (W_h)_n=−H_n(4)/H_n(1) · (h q)_n.

We solve finite REAL least-squares systems for W_h+gb=−T, using constants,
cosines and sines through N=4,8,12,16 for each h and g. Both signs of the
Fourier index and both phases are retained. The source is the actual
original disk q; no independently prescribed physical complex density occurs.

Each fit used output modes through 48 and independently through 72.
The resulting step was reevaluated through 80 modes with independently
computed higher-precision Bessel coefficients. Integer J/Y convergent
series were evaluated with Decimal 50 and 70 digits, using 150 series terms.
The coefficients agreed after conversion to float64. The linear algebra
itself uses NumPy float64 SVD; it is NOT arbitrary-precision or interval SVD.
The script, full coefficients, results and actual runtime/version are saved
in runtime/probe_actual_joint_graph.py and
coordinator_probe_006/ACTUAL_JOINT_LINEAR_PROBE.json.

The Rethlas venv and bundled Python lacked SciPy/mpmath; no dependency was
installed and no shared environment changed. The bundled Python's existing
NumPy 2.3.5 plus the explicitly saved series code were used.

The original trace's tested L²(ds on radius 4) norm was approximately 4.73529.
The second output resolution gave:

| N | checked linear residual | sampled range of h | sampled range of g |
|---|---:|---:|---:|
| 4 | 2.97854 | −6.049 to 6.226 | −1.383 to 2.655 |
| 8 | 1.72153 | −1989.31 to 1850.46 | −1.095 to 7.942 |
| 12 | 0.347001 | −192984 to 184066 | −0.587 to 17.235 |
| 16 | 0.104933 | −2.64220e6 to 2.63206e6 | −0.673 to 17.974 |

The tested matrix condition numbers grew from about 46 to 9.96e8.
Changing the output fit from 48 to 72 modes changed the N=16 coefficient
vector by about 0.0376 in Euclidean norm, against its million-scale inner
control. The checked modes 49–80 contribute roughly 2.36e−28 to its L²
residual; this is a computed finite-tail check, not a bound for every
omitted mode or floating-point cancellation.

The unit Euler steps shown here do not fit C's proposed small graph chart:
their sampled inner radii and radial gaps become negative. These calculations
therefore provide no admissible Newton step, positive reach, protected
non-diagonal near root, or nonlinear contraction. Reducing the linear
residual while allowing huge controls is not a physical construction.

No conclusion about ALL real analytic controls, the actual infinite-system
range, a damped or different nonlinear method, or any other geometry follows
from this experiment. In particular it is not a lower bound on the best
infinite control cost, and not a new general exclusion. It is evidence that
this particular finite-resolution least-squares approach has not supplied
the missing small real correction for the chosen a=1,b=4 trial.

Next use: give these exact formulas and saved arrays to the mathematical
confluence if needed. A claimed executable inverse for this seed must
explain its actual control norm and the complete tail/nonlinear costs.
Do not upgrade this file to N or B, or substitute it for the current
authors' full-function analysis.
