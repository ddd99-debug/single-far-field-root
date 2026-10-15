# Exact small-parameter countertest to an axial-current sign shortcut

Status: AUTHOR_RESEARCH. This is a symbolic asymptotic countertest for the actual full sphere field, not floating-point scattering or a parameter scan. It does not refute T_sph.

## Proposed sufficient claim under test

If the axial current Im(conjugate(V) partial_z V) had one strict sign throughout 0<r<a, integrating div(z J)=J_z over a hypothetical zero-wall shell would exclude that shell. The claimed global sign is false already in the small-ka regime.

## Exact expansion and remainder scope

Put s=r/a in a fixed compact subinterval of (0,1), mu=z/r and A=ka. The C059 power series and finite Hankel formula, with the same factorial majorants, give in C1 on such compact punctured annuli as A tends to zero

    V=F+iA[-F+(s-s^(-2))mu]+O(A^2),
    F=1-s^(-1).

The l=0 contribution is exactly exp(-iA) sin(A(s-1))/(As). The l=1 contribution to first order is iA(s-s^(-2))mu. All l>=2 terms begin at order A^2 with their complete locally summable derivative tail. Thus this is an all-mode asymptotic statement, not replacement of the field by two modes.

The constant-phase contribution -iA F cancels from the leading current. Equivalently use f=1-a/r and g=k z(1-a^3/r^3) for its first-order coefficient. Put b=a/r>1. Direct differentiation gives

    J_z/k=(b-1)^2[(b^2+b+1)-b(2b+1)mu^2]+O(A),       (1)

where the remainder is uniform on each fixed compact s interval after the displayed scaling (a is fixed).

At mu=0 the leading coefficient is strictly positive. At mu=1 it is

    (b-1)^2(1-b^2)<0.

For example, any fixed s=1/2 therefore has opposite signs on the axis and equator for all sufficiently small positive A, by the uniform expansion. No numerical value or scan is used to establish that existence statement.

## Stream function survives this countertest

For the orientation dPsi=rho J_z d rho-rho J_rho dz, normalized to zero on r=a and on the axis, the same expansion gives

    Psi=(k/2)r^2(1-mu^2)(1-b)^3(1+b)+O(kA)             (2)

on fixed compact annuli. The leading term is strictly negative for 0<r<a and |mu|<1. Axial-current positivity and stream-function negativity are different proposed statements; (1) refutes the former but does not refute the latter. A global all-A sign for Psi remains unproved.

## First false and first open lines

False line: the actual full field has a one-signed axial current throughout the punctured ball.

Open line for the distinct stream route: prove an exact all-parameter sign or an equally strong topological obstruction for Psi, with all cross-degree terms retained. The low-A expansion is diagnostic and cannot carry T_sph.
