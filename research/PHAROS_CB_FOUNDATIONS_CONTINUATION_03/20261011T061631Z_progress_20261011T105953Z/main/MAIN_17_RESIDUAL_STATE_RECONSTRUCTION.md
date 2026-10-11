# A residual-state coordinate with a uniform finite reconstruction map

Main derivation, 2026-10-11 10:50UTC. UNVERIFIED exposed advice.
Same exact circular fourth/fifth-wall model, q in3N, q>=3. This is an
algebraic comparison of the two complete residual rows currently under
native max2 round13 audit, not a new submission or another task.
The source rows themselves must pass that recurrence audit. No general
X premise, arbitrary-input inverse or all-order estimate is asserted.

## 1. Keep the full unnormalized compatibility residual as a state

Use the operator two-block and constrained-old-load notes, both read in
full. Write A=A_q, B=A_(q+3), R=R_q^0, C=C_q^old, K=K_q, K+=K_(q+3),
T=L-lambda_q, T+=L-lambda_(q+3), Delta=lambda_q-lambda_(q+3).
These are the ACTUAL correlated inherited sources, not free inputs.
The proposed exact two rows are

       T A=-R/K,
       T+ B=H A-S R/K-C/K+,
       S=-a L+s I-gamma g.                                (1)

All coefficients a,s,gamma are as in the operator note; a,s,gamma are
constant in theta, whereas g is the full fifth-wall multiplier. Thus
the commutator [L,g] remains inside H. In particular

 a=3 kappa q(q+7)/[16(q+1)(q+2)(q+3)],
 K=sigma_q kappa zeta q/[8(q+1)(q+2)],
 H=f I+c_q[L,g]-gamma(k^2+lambda_q)g,
 gamma=4c_q/(q+1).

The previous coordinate Btilde=B-SA cancels S R/K and leaves the
second-order new-amplitude operator. Operator's newer note then uses
L A=lambda_q A-R/K once again, moving that order into C+beta R.
Neither operation justifies treating A as an independent homogeneous
kernel. The following equivalent coordinate retains R explicitly.

## 2. Direct cancellation of derivatives of R

Define

 alpha_q=a/K=3(q+7)/[2 sigma_q zeta(q+3)],
 Bhat=B-alpha_q R.                                        (2)

Since alpha_q has no theta dependence, T+(alpha_q R)=alpha_q T+R.
Subtract this from the second row of (1), WITHOUT invoking any
homogeneous equation for R:

 T+ Bhat=H A-C/K+ -[(S+a T+)/K]R.

The differential parts cancel IDENTICALLY:

 S+a T+=(-aL+s-gamma g)+a(L-lambda_(q+3))
             =s-gamma g-a lambda_(q+3).

Hence the full finite identity is

 T+ Bhat=H A-Cbar/K+,
 Cbar=C+(K+/K)(s-gamma g-a lambda_(q+3))R.                  (3)

Multiplication by g is in the printed order; no [L,g] has been dropped:
it remains in H A. No derivative of R appears explicitly in (3), but
R and C are full functions of all old coefficients and can contain
high derivatives themselves. This is NOT a first-order estimate on
the entire inherited state. It is a different bookkeeping of the same
two actual rows, with an explicit useful reconstruction constant.

For comparison with the operator's Chat=C+beta R, beta=(K+/K)a Delta,
put m=-a lambda_q+s-gamma g. Then Bhat=Btilde+m A by T A=-R/K, and

 Cbar=Chat+(K+/K)m R.

Thus both coordinates describe exactly the same complete residual
system. The apparent new-amplitude principal term can be moved into
correlated old data, as the operator cautioned; it cannot be used as an
actual lower bound or a no-cancellation conclusion.

## 3. A finite reconstruction bound that really is uniform in q

Since sigma_q=cos(q alpha)=+1 or -1 and q>=3,

              |alpha_q| <= 5/(2 zeta).                    (4)

Consequently, for any fixed normed scalar-function space on which these
three functions live (for example a fixed Fourier l1 strip norm),

 ||B|| <= ||Bhat||+[5/(2zeta)]||R||,
 ||Bhat|| <= ||B||+[5/(2zeta)]||R||.                       (5)

The triangular maps (B,R) <-> (Bhat,R), with the sum product norm, have
operator norms at most 1+5/(2zeta), uniformly in degree. There is NO
angular derivative or strip loss in this reconstruction. This contrasts
with bounding S on A alone: S still has O(q) envelope at |ell|~q.
The improvement has a precise cost: R must be controlled as a component
of the actual state. It cannot be replaced by an arbitrary small or zero
input. Equation (5) does not control R, Cbar, or the remaining polynomial
coefficients and therefore proves no analytic radius.

The explicit multiplying coefficient in Cbar still has growth. Indeed
a lambda_(q+3)= -3 kappa^3 b q(q+7)(q+4)(q+5)/
                    [16(q+1)(q+2)(q+3)] = O(q),
K+/K=eta(q+3)(q+1)(q+2)/[q(q+4)(q+5)]=O(1),
so the R coefficient in Cbar is generally O(q), and division by K+
costs another O(q). Growth of this envelope is not divergence and may
cancel against C on the actual older compatible list. The coherent next
object is the SINGLE complete Cbar, or equivalent Chat, evaluated on
that list. No row-by-row independent forcing estimate can certify it.

## 4. Scope and usage

This is a finite algebraic state choice worth checking inside the
existing two-block audit. It provides an exact uniform reconstruction
for one enlarged pair of state coordinates, which the Btilde-only
comparison did not supply. Full V reconstruction, all older residuals,
all actual kernels and a cutoff-independent state bound remain unpaid.
Do not replace max2's current requested expansion by just this identity.
There is no extra verification call or claimed accepted result.
