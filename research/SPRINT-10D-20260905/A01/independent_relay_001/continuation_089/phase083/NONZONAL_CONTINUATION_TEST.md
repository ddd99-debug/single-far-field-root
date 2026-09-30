# Same-family nonzonal continuation: executed hostile test

Status: AUTHOR_RESEARCH, numerical values UNVALIDATED. Original UNRESOLVED.
This file is outside any fresh acceptance unless explicitly carried later.

## Object, incidence and geometric scope

The base is A2 UPDATE_02's proposed actual pair after three nonrigid steps,
with centers plus/minus 2e3 and the exact decimal beta strings saved in that
file. Both independently defined sound-soft direct problems use exp(iy3)
with coefficient one. Physical coordinates are y=k O^T x, Oe3=d;
physical f and lengths divide by k. Nothing changes the first-fixed k or d.

The finite perturbation is within the SAME frozen family:

    eta_plus(omega)=omega1/700,
    eta_minus(omega)=-omega1 P3(omega3)/700.

The weighted zeta budgets are 1/700 and 7/700=1/100. Both protected
exclusive balls remain protected by the whole-family geometric estimates;
this is not a translation, target merger, new family, or zero-wall assumption.

## Actual shape equations, not free modal loading

Write mu=omega3, phi the azimuth, a_j(mu)=sqrt(1-mu²) rho_j(mu),
eta_j=a_j cos(phi), and consider the genuine radial boundary r_j+t eta_j.
For each fixed smooth path, let U_j, w_j, z_j be its actual total field,
first Eulerian derivative, and second Eulerian derivative at t=0.
Differentiating the whole physical Dirichlet condition gives

    w_j|Gamma_j=-eta_j partial_r U_j,
    z_j|Gamma_j=-2 eta_j partial_r w_j-eta_j² partial_rr U_j.

Each derivative is outgoing on its OWN actual exterior. The radial velocity
has a tangential component, but these Cartesian radial-path equations
already include it; no normal-graph Hessian is substituted. The incident
plane is fixed and hence has zero Eulerian derivatives.

At this axisymmetric base, rotation invariance and uniqueness force
w_j=cos(phi) W_j(r,mu). The azimuthal zero component of z_j therefore has
complete actual boundary value

    (z_j)_0=-a_j partial_r W_j-(a_j²/2) partial_rr U_j.

For two radial amplitudes a,b, polarization replaces this by
-(a partial_r W_b+b partial_r W_a+ab partial_rr U)/2.
These fields are consequences of the actual same-plane response, not
arbitrarily selectable coefficients. Their numerical trial approximations
below have not yet been proved accurate enough to preserve their signs.

Let R be the current full difference and J the first derivative of that
difference. R is axisymmetric while J has azimuthal mode one, so the full
sphere pairing Re<R,J> is zero. This standard symmetry consequence is
method provenance, not a new exclusion. The squared norm's second derivative is

    2||J||²+2 Re<R,(z_plus-z_minus)_0>.

The nonzero azimuthal part of z is orthogonal to R. Thus the zero component
suffices for this Hessian pairing, but it is NOT the complete second field
and is never used as a finite nonlinear solve.

## Executed calculations and physical-return test

`nonzonal_second_order.py` builds the first outgoing mode-one responses and
the forced zero-mode second responses on BOTH complete current radial walls.
It tested 64 coordinate and signed coordinate-pair directions, scaled to
the frozen weighted zeta budget. No finite matrix eigenvector was promoted
to an all-control statement. L56/Q200 and L72/Q240 are binary64 diagnostics.
The tested best direction above gives an objective second derivative about
-0.012463030743 at unit path parameter; this is a sign to investigate,
not a rigorous sign certificate. Other tested directions are positive.

The return to finite geometry was actually executed by `nonzonal_resolve.py`.
It evaluates the complete boundary at r_j+eta_j, not a linearized wall.
On that NEW surface it repeatedly fits outgoing modes 0 through 4, using
the axisymmetric solve only as a numerical preconditioner. All trial
singularities stay at the fixed own solid center. The incident field and
all retained mode interactions are recomputed on the full new wall.
Neither old actual field is evaluated in its old solid. Both new direct
problems are treated separately; no trace of the crossing other wall is used.

At L72/Q240/32 azimuth points the computed trial full residual norm is
183.27941479382267, compared with base 183.27943179385608. The computed
change is about -0.00001700003341 in f normalization. This agrees in scale
with the second-order diagnostic. The m=1 contribution to squared residual
is about 0.011383; the complete zero-mode change must compensate it. Thus
independent phase generation alone is not evidence of useful cancellation.

Independent shifted holdout values are about 2.342e-9 and 1.097e-10.
L48 gives a similar norm but larger wall defects. These are samples, not
supremum bounds. No omitted Fourier tail, continuous two-angle wall bound,
rounding enclosure, or full exact norm enclosure was proved for this test.
Consequently there is NO certified actual nonzonal decrease here, even
though the outgoing trial solves and their full nonlinear boundary tests
were executed. This limitation is different from mathematical rejection.

## Consequence for this round

This small allowed nonzonal repair does not presently justify a continued
physical contraction scheme. Its predicted benefit is tiny compared with
the current residual, and its required certification is stricter than the
already useful zonal steps. We concentrate the bearing claim on the new
nonrigid complete-response steps and the independently derived all-real-
control cost test. No impossibility of nonzonal matching, larger legal
controls, isolated roots or the original full class follows.

First open arrow for THIS diagnostic: prove complete two-angle wall/tail
errors small enough to distinguish this tiny finite physical change.
Even that would not prove uniform continued control or a distinct zero endpoint.

## Reproduction

Use the existing installed interpreter, without installing anything:
run `nonzonal_second_order.py --L 72 --Q 240` and
`nonzonal_resolve.py --L 72 --Q 240 --M 4 --phi 32` from this workspace.
The scripts import only A2's current workspace solver and read its UPDATE_02.
The JSON records, source and raw resolve logs are retained. No tool or
service acceptance is inferred from exit code zero.
