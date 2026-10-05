# Final bounded actual-state follow-through

AUTHOR_RESEARCH. This completes the specific final test requested by the
lead. It does not open a branch, create a packet for acceptance, or claim
a new full real correction estimate. Files001–003 are preserved.

## 1. What the old full inverse plus the new tail rate really proves

Use002's actual fixed-state notation

    Lcal=P(I+Ecal), T=I+Ecal,
    ||Q_N Ecal||<=epsilon_N=C_E/(N+1).

Let M_old be a valid bound for the OLD full augmented inverse in these
EXACT normalized coordinates at S0, including finite-coordinate norm
conversion. U1/U11 supply such a bound by the old seed Neumann argument.
Let P0 be the actual upper bound

    P0=max(1,||Lambda||_infinity),
    M_T=M_old P0.

Because T^-1=Lcal^-1 P, one has ||T^-1||<=M_T. This is an explicitly
INHERITED inverse bound, even though P0 is evaluated on the current
symbol. It is not an independent current-state lower bound.

For epsilon_N<1, the full tail D_N=I+Q_N Ecal Q_N is invertible. Block
elimination of T then gives the exact Schur matrix

    S_N=A_N-B_N D_N^-1 C_N,
    S_N^-1=Pi_N T^-1 Pi_N.

The second equality follows by solving T(x,y)=(f,0): the tail equation
gives y=-D_N^-1 C_N x, and the head equation gives S_N x=f. Therefore

    ||S_N^-1||<=M_T,
    ||S_N v||>=M_T^-1 ||v||.                         (4.1)

This IS a correct lower bound for the complete actual finite Schur
feedback, but its only lower-bound input is the old full inverse. It
does not pay the requested new premise. Calling (4.1) a new source-
specific estimate would conceal its dependency.

Similarly define F_N=I+Pi_N Ecal. Since T-F_N=Q_N Ecal, if
M_T epsilon_N<1 then

    ||F_N^-1||<=M_T/(1-M_T epsilon_N).

Relative to head and tail, F_N=[[A_N,B_N],[0,I]]. Its inverse has upper
left block A_N^-1, so

    ||A_N^-1||<=M_T/(1-M_T epsilon_N).                (4.2)

If E0 is any actual upper bound for ||Ecal||, sufficient purely algebraic
conditions for002's q_N<1/2 are

    epsilon_N < min{1/2, 1/(2M_T), 1/[8M_T(1+E0)]}.

Indeed (4.2) gives ||A_N^-1||<=2M_T, ||B_N||<=E0 and
(1-epsilon_N)^-1<=2, hence q_N<=4M_T E0 epsilon_N<1/2.
Finite C_E ensures that some sufficiently large integer N meets these
inequalities. This is an EXISTENCE OF A SUFFICIENTLY LARGE HEAD derived
from the inherited inverse. It neither evaluates a cutoff nor supplies
a noninherited sign/singular-value estimate for the actual feedback.
No such N has been selected, scanned or represented as measured data.

## 2. Why the actual source columns do not supply a new lower bound here

The physical controls are the actual complete F_j responses. Their high
and low rows remain in Lcal, Ecal, A_N,B_N,C_N and S_N. The full source
column estimates proved below are UPPER bounds. An upper bound cannot
exclude cancellation after the exact tail feedback in S_N.

At S0 the old high inverse defines the two-row physical response matrix

    K_Q=[C_S(Q_1,z0),C_S(Q_2,z0)],
    C_S(f)=L_low B_S^-1 q_high(f)-q_low(f).

Its old invertibility and its near-seed estimate K_Q=-I+O(epsilon) both
already use the complete old real operator bound. C111's separate
normalized parameter matrix D_lambda d is tied to it by

    C_S(f_lambda)=-t0 K_Q D_lambda d.

That identity contains B_S^-1 inside every C_S column. Thus the C111
bound for D_lambda d cannot be substituted for the inverse of A_N or
the lower singular value of S_N without reusing the very full inverse
that this trial was supposed to replace. The parameters u,chi also
change the actual source; they are not two arbitrary boundary loads.

No actual signed pairing, exact Schur determinant enclosure, coercive
quadratic form, or new source-column separation was obtained in this
lane. The old full inverse plus002 therefore gives no NONINHERITED
lower bound of the requested kind. This is a failed route to a new
premise, not a refutation of the actual operator's invertibility.

## 3. Precise short-collar qualification for002 section2

The collar assertion uses strict retained margins at the prescribed S0.
In detail, fix a real-state forward neighborhood on a retained annulus
where S0 is strictly inside the actual old coefficient/variational
inverse bounds. Choose sigma and eta so H+6eta is strictly below that
retained width, with the actual a,b,bR^-1,M,J and branch margins there.
Only then choose delta>0 so H+6eta+2delta remains inside the same
retained annulus and the rescaled coefficient and conormal differences
remain inside their strict forward allowances.

Continuity at delta=0 gives such a delta at THIS old small state. This
uses the actual strict allowances supplied by C105's construction of
S0, not merely positive real A–B separation. If those allowances were
absent for a different state, the short-collar premise would be open.
No claim that every real smooth geometry has this analytic collar is
made. In particular the much longer C109 domain/far-level condition is
neither automatic nor invoked. This qualification controls every use
of 'the old strict neighborhood permits a collar' in002.

The rescaled level is an auxiliary fluid interface for A's actual field.
Its ordinary complete exterior solver uses the exact outgoing spherical
DtN; the finite low Hankel denominators and all high radial estimates
retain their margins under the sufficiently short rescaling. It is not
a new obstacle zero wall or a shell Dirichlet spectral inverse.

## 4. Explicitly paid source-column H1 bound

Here is a direct spare-width version of002 section6; it avoids inferring
angular regularity from an H1 physical solution. Use the larger fixed
pair sigma+3eta and H+3eta inside the margins just declared. The entire
actual Q_j,z0 inputs and their compositions with the actual inner/outer
charts are holomorphic with one further reserve on the fixed old input
compact. They consequently have finite A_(sigma+3eta)^p and
A_(H+3eta)^p norms, by the full ellipse coefficient bound (or the exact
X_L derivative bound). Translation by the recovered z0 is included.

The complete actual forward operator at this larger width gives

    F_j=e^(-i chi0)[Q_j,z0|B0-E(Q_j,z0|A0)]
          in A_(H+3eta)^p.

Its gauge factors and the actual operator norm, including every mode,
enter this bound. The multiplier J_b has the actual bR reciprocal on
the larger domain. Restricting once to H+2eta therefore gives a finite
actual constant

    B_j=||G_j||_(H+2eta,p), G_j=c0 J_b F_j.

B_j is bounded by the actual full response norms and the complete scalar
multiplier sums, not by replacing G_j with P_j. Cauchy/spare-width
weight comparison now gives

    ||G_j||_(H,p+1) <= C_eta B_j,
    C_eta=sup_(n>=0)(n+1)exp(-2eta n)
           <=1+1/(2e eta).

Using the exact row factors r_n of002 and the backward shift on H1,

    ||W_sigma N_high G_j||_H1 <= Rmax C_eta B_j.       (4.3)

Thus one may take C_controls=Rmax C_eta sqrt(B_1^2+B_2^2).
All widths and the full source feedback have now been paid. These
constants are finite actual upper bounds with existential domains;
their numerical values have not been calculated. They do not imply
independence or a positive lower bound for the two returned core columns.

## 5. Final mathematical classification and one first open arrow

002 is AUTHOR_RESEARCH, NONCARRYING_STRUCTURAL_ESTIMATE. Its output-
tail bound is useful quantitative structure relative to the inspected
C108 compactness proof, but it is not the requested new complete real
correction estimate. No lower theorem or new review packet is being
offered merely to obtain acceptance. There is no new local chart, new
protected region, or original-plane contribution claimed.

The exact first failed arrow is:

    actual S0 source/normal coefficients and the complete tail bound
       => a NONINHERITED quantitative lower bound for S_N
          (or a paid equivalent defect inequality (2.18)/(2.19)).

The preceding algebra proves only the version that imports M_old. The
lane closes at this concrete mechanism boundary with that distinction
explicit. No further mathematical requests are pending.
