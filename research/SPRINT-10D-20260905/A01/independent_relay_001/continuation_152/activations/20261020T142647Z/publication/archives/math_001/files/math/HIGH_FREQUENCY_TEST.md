# Complete physical high-frequency mechanism: conditional source gate

AUTHOR_RESEARCH. Derived independently from coordinator007. This file
does NOT yet assert unconditional high-frequency exclusion.

## Exact conditional input

For the fixed original K and fixed delta, suppose its actual unfiltered
Dirichlet far field, normalized by u^s(r theta)=e^(ikr) A(theta;k,delta)/r
+O(r^-2), obeys, for every fixed theta!=delta,

    A(theta;k,delta)=a(theta) exp(i k phi(theta))+O_theta(k^-1).

Here a(theta)!=0, phi is real continuous on S^2 minus {delta}, and phi
is not constant. One sufficient geometric phase is

    n=(theta-delta)/|theta-delta|,
    phi(theta)=-|theta-delta| h_K(n),
    h_K(n)=max_{x in Kbar} n.x.

It tends to zero as theta tends to delta and equals -2h_K(-delta)<0
at theta=-delta. Either consistent common sign is sufficient. No
derivative of the remainder and no uniform forward estimate are assumed.

## Conditional theorem and proof

Under this input, there exists k_high(delta)<infinity such that no
0<rho<1 has the original unit-plane-wave physical collision at k>k_high.

Otherwise choose exact collisions (rho_j,k_j) with k_j->infinity.
The separately derived small-radius exclusion gives rho_j>rho_0>0.
Scale covariance of the SAME physical experiment gives

    A(theta;k_j,delta)=rho_j A(theta;rho_j k_j,delta).

At one fixed angle theta_b=-delta the conditional asymptotic and the
reverse triangle inequality imply

    (1-rho_j)|a(theta_b)|<=2C_b/k_j

for all sufficiently large j. Thus c_j=k_j(1-rho_j) is bounded above.
The complete real shell eigenfunction forced by collision and the
radial Poincare inequality give c_j>=pi/R_max>0. Pass to a subsequence
with c_j->c_*>0; then rho_j->1 and rho_j k_j->infinity.

For EACH fixed theta!=delta, divide the exact equality by
a(theta) exp(i k_j phi(theta)). Both error terms tend to zero, whence

    exp(-i c_* phi(theta))=1.

The subsequence was selected using the real numbers c_j alone and works
for every fixed theta; no diagonal extraction over angles is required.
Continuity on the connected punctured sphere would put phi in a single
value of (2pi/c_*) Z. This contradicts its nonconstancy. QED, conditional
on the displayed ACTUAL scattering asymptotic.

This is a full-angle physical contradiction, not an iteration of a
one-frequency identity. It allows both rho and k to vary along the
hypothetical sequence. If the analytic joint-collision finiteness theorem
is established, it combines with this result and low-frequency exclusion
to leave finitely many possible collision pairs over all positive k,
for fixed delta. It does not decide any isolated remaining pair.

## Actual primary-source audit to date

Read the problem conventions, Theorem3.1 and discussion through its
attribution/proof explanation in Li--Liu--Shi, arXiv:2505.11850v1:
https://arxiv.org/html/2505.11850v1 .
It reports the actual O(1/k) expansion and attributes the 3D proof to
Majda, CPAM29 (1976),261--291, DOI10.1002/cpa.3160290303, especially
its approximate-to-exact estimate Lemma2.2. Its later multifrequency
inverse theorem is NOT an input here.

There is a convention issue in the displayed restatement: with its
e^(ik delta.x) incident wave and outgoing e^(ikr) convention, exact
translation covariance is

    A_{D+c}(theta;k,delta)
      =exp(i k (delta-theta).c) A_D(theta;k,delta).

The printed phase y^+.(theta-delta) changes with the opposite sign.
Thus that printed formula cannot be imported verbatim without correcting
conventions. The conditional proof above deliberately states the needed
input with the physical translation sign; its logical contradiction
would also survive the other consistent sign.

The publisher PDF link redirected to the abstract; the complete original
Majda proof has not been read. The public PNAS announcement repository
encountered a browser challenge and the publisher a cookie page. No
access control was bypassed. The theorem is consequently a PROMISING
UNPAID EXTERNAL INPUT, not a theorem paid by bibliographic attribution.
No computed numerical k_high is claimed and no unknown constant is
relabeled a certified threshold.

## First unpaid arrow for this branch

Supply and check the original complete 3D Dirichlet unfiltered
high-frequency theorem/proof, including its exact normalization,
curvature hypotheses and O(k^-1) approximate-to-exact error. K has
analytic boundary and positive definite Hessian, hence positive principal
curvatures; no geometrical obstruction to these hypotheses is currently
seen. The source gate, rather than a false mathematical conclusion,
is what remains in this conditional branch.

## Weaker sufficient input assessed at closeout

Coordinator008 proposes the actual asymptotic with remainder o_theta(1)
in place of O_theta(1/k). The following conditional argument verifies that
relaxation, but does not supply the missing scattering theorem.
Assume also that phi is smooth on some angular patch with grad phi!=0
and a is nonzero there; the displayed support phase has such a patch.
At any fixed nonzero-amplitude angle, the exact collision equality and
rho_j>=rho_0 give rho_j->1 by taking absolute values. For each fixed
angle in the patch the same equality then gives

    exp(-i c_j phi(theta))->1, c_j=k_j(1-rho_j)>=pi/R_max.

If c_j has a bounded subsequence, its positive limit contradicts
nonconstant phi exactly as above. Otherwise choose a subsequence tending
to infinity. Take a smooth compactly supported density chi on that patch,
with integral chi=1. Dominated convergence gives

    int chi(theta) exp(-i c_j phi(theta)) dtheta -> 1.

Integration by parts with the smooth vector field
grad phi/|grad phi|^2 on the support of chi gives instead a bound C/c_j,
and hence limit zero. This is a contradiction. No uniform asymptotic
remainder in theta and no derivative of that remainder is used; the
bounded integrand supplies dominated convergence.

Thus actual pointwise o(1) with that phase patch would suffice for
eventual high-frequency exclusion. It still requires the unfiltered
physical far field, unchanged incidence, correct normalization and
complete source theorem/proof. Coordinator008's reports concerning
Stefanov notes and a filtered-kernel source were read as reports;
those source proofs were not read by this author and are not premises.
No such input was paid in this activation. This entire file remains
conditional and outside review001; global-in-frequency finiteness
remains unproved. The time-reversal alternative does not repair this
source gap or the separate isolated-survivor value.
