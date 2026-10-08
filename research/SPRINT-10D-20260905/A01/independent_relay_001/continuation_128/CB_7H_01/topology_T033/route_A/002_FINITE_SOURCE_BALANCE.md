# A002 — cancel the plane atom before the whole-source balance

AUTHOR_RESEARCH. This calculation follows A001 and the lead's M002 warning.
It does not count the standard source-domain exclusion or covariance as a
new physical bridge. The finite cancellation below is the substantive test.

## Objects and domains

Use A001's J033-N, c=k/(16 pi^2), F=F_A-F_B and the minus-sign convention

    H_g(x)=integral exp(-ik theta.x)g(theta)dtheta,
    N_j g=normal of the complete zero-wall response to H_g,
    T_j z(theta)=integral q_j^(-theta)(x)z(x)dS_x.

The inner product is conjugate linear in the first argument. Normals and
the 4pi far-field normalization are unchanged. Thus N_j=T_j^t (bilinear
transpose). Green flux and bilinear reciprocity give

    K_j=Im Lambda_j=c T_j* T_j=c N_j N_j*.                 (2.1)

Here Im Lambda is the real symmetric smoothing operator
(Lambda-bar(Lambda))/(2i). Indeed Lambda^t=Lambda, so its Hilbert imaginary
part is the same operator. Green flux gives the first equality. Taking
complex conjugates and using K_j real gives the second. These statements
use the full exterior Dirichlet map, never an interior layer inverse.

N_j is injective: zero total normal plus the zero whole trace annihilates
the response by Cauchy uniqueness; the entire incident would then be
outgoing, hence zero; Fourier uniqueness annihilates g. N_j has dense range
because N_j* z=bar(T_j bar(z)), and outgoing uniqueness makes T_j injective.
These maps are considered between L2(S2) and L2(Gamma_j), with their smooth
kernels; density statements do not identify an exact range with its closure.

Put H_j=Range(K_j^(1/2)), with norm

    ||z||_Hj=||K_j^(-1/2)z||_L2(Gamma_j).

The polar decomposition N_j=c^(-1/2)K_j^(1/2)W_j has W_j unitary. This
proves directly, rather than assuming an inverse on all smooth functions,

    Range(N_j)=H_j,   ||N_j g||_Hj^2=||g||_L2(S2)^2/c.

The exact same-incident relation Q N_B=N_A proves

    Q K_B Q*=K_A,
    Q:H_B -> H_A is an onto isometry.                     (2.2)

Each spectrum is complete and all multiplicities remain. The polar
decomposition is functional analysis of the full operators, not a mode
truncation. The plane normals q_j and bar(q_j) are NOT in H_j. The q_j
assertion is M002's actual plane-atom argument. For bar(q_j), compare a
putative L2 Herglotz response with bar(U_j). The first tends to zero at
infinity, whereas bar(U_j)=bar(p)+O(1/r). To justify the first assertion,
approximate an L2 density in L1 by smooth sphere densities: the smooth
Fourier integrals decay uniformly and the remainder is uniformly bounded
by its L1 norm. Hence equality of the two Cauchy data is impossible.

## Exact norm of the finite source completion

Set

    b_j=-i a_j=N_j[-i bar(F)],
    d_A=bar(q_A)-Q bar(q_B)=2c b_A,
    f=U_A|Gamma_B,
    d_B=-2i K_B bar(f)=2c b_B.

A001 and M006 give Qd_B=d_A. These are always defined, including normal
zeros, and before any stationarity hypothesis. Therefore

    ||b_A||_HA^2=||b_B||_HB^2=||F||^2/c,
    ||d_A||_HA^2=||d_B||_HB^2=4c||F||^2.                 (2.3)

For any L2 test pair z_A,z_B, the common angular source also gives

 |<z_A,b_A>+<z_B,b_B>|^2 <= (||F||^2/c)
   [<z_A,K_A z_A>+2 Re<z_A,Q K_B z_B>+<z_B,K_B z_B>].   (2.4)

The cross term is essential. The block form is positive as c times the
covariance of (N_A,N_B); it is NOT a positive pointwise return kernel.
There is no coercive lower bound in a strong wall norm. Equations (2.3)
are exact all-tail identities for a finite completion, not finite norms
assigned to either singular plane normal.

## Actual plane cancellation and its finite signed content

Apply B001's source involution separately to each actual obstacle, without
assuming equal data. In our minus-sign convention the exact source
preimage of bar(q_j) is the distribution

    h_j=delta_d-2ic bar(F_j),    bar(q_j)=N_j h_j.          (2.5)

This is notation for an actual entire plane plus its forced Herglotz
completion, not an L2 density. In particular

    h_A-h_B=-2ic bar(F)=2c g,  g=-i bar(F).

Every pairing <h_j,g> is defined as distribution against a smooth angular
function. Define the finite source pairing

    P_j=c^(-1)<h_j,g>
       =-(i/c)bar(F(d))+2 integral F_j bar(F).            (2.6)

It is not the Hilbert inner product of two H_j vectors, since the first
source is outside H_j. The optical theorem in the current normalization
is Im F_j(d)=c||F_j||^2. It follows directly from outgoing flux of U_j
with the incoming plane cross term retained. Its difference gives

    Re P_A= ||F||^2,     Re P_B=-||F||^2,
    P_A-P_B=2||F||^2.                                   (2.7)

One can also obtain (2.7) without an infinite-minus-infinite expression:
approximate delta_-d by smooth real angular bumps g_e, apply the norm-
preserving source time reversal on each obstacle, and expand only

    2 Re<h_B,e,h_A,e-h_B,e>+||h_A,e-h_B,e||^2=0.

The difference converges smoothly to -2ic bar(F). Pairing its limit with
the common atom is legitimate. The divergent individual norms are never
taken as finite or subtracted after taking separate limits. Substitution
gives precisely the optical difference used in (2.7), not a new sign.

## Stationarity substitution and failed closure

At actual real stationarity Re(q_j a_j)=0, equivalently Im(q_j b_j)=0.
On nonzero-normal patches b_j=beta_j bar(q_j), with beta_j real. Thus the
finite pairings in (2.7) can formally be labeled pairings with a variable
multiplier, but they are NOT integrals of beta_j against the nonexistent
positive density |K_j^(-1/2)bar(q_j)|^2.

The tempting implication that the two opposite signs contradict the
oppositely monotone phase locks is unsupported. The signs in (2.7) are
exactly compatible with the optical chord. To use them as a new restriction
one would have to control the actual, generally unbounded conjugated
multiplier N_j^(-1) M_beta_j N_j on the distribution h_j. A smooth real
multiplier on the wall is not automatically a bounded or selfadjoint
multiplier in this angular-source norm. No such control has been proved.

For F=0, g=b_A=b_B=d_A=d_B=0 and all finite balances vanish. Nothing here
excludes an equal-data pair. For F!=0, (2.3)-(2.7) hold regardless of
stationarity, so by themselves they do not exclude a stationary pair.

## Evidence and first open arrow

FULL reads used: A001; M002; current B001; T032 B005/M006 and complete
candidate002; source-domain and reciprocity are reconstructed above.
No external paper is used as a premise. A generic public primary-source
search located Colton-Coyle-Monk, but the local body download was denied;
that failure is recorded and was not bypassed. No new novelty is claimed
for polar decomposition, the optical theorem or (2.1).

The resulting full-source norm is useful bookkeeping but NO_NEW_TERMINAL_BRIDGE.
Next actual test: use ordinary full-wall source products and Q's complete
kernel, where the plane sources do have finite norms, to constrain their
joint alignment without inserting an illegal inverse radiation norm.

Local terminal verdict: CHECKPOINT.
