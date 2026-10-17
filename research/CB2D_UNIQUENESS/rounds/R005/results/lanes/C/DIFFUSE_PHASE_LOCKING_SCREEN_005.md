# C / R005 / continuous-loss phase-locking screen

RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH. This records a distinct continuation of the actual-source growth route. The final local measure implication below is UNPROVED; it is not used in any result. No imported external theorem from search is used without its proof.

## 1. A paid bound for the actual-sheet logarithm

On the same cover put Q=1+R-2 log rho. Then Re Q>1. Its principal holomorphic logarithm C=log Q satisfies |Im C|<pi/2. Write C(zeta)=c0+sum_(n>=1)c_n zeta^n. Parseval applied separately to its real and imaginary parts gives equal variances for every circle:

    mean |Re(C-c0)|²=mean |Im(C-c0)|²
                   =(1/2)sum |c_n|² r^(2n).

Since Im C is uniformly bounded, these sums are uniformly bounded. Thus C belongs to H² and Re C is the Poisson integral of an L² boundary function. Moreover Re C=log|Q|>=0 and

    log(1+|R|)<=Re C+C0                                  (1)

for a fixed constant C0. Therefore the retained actual-sheet term has a positive harmonic majorant with absolutely continuous representing measure. This does not delete the sheet term pointwise and does not assert N is integrable.

## 2. What a relative-measure argument would yield

Let u=Re L_z, v=Re L_w, and let sigma_z,sigma_w be their positive representing measures. At a singular-measure point where a valid nontangential relative Fatou theorem gives

    u -> infinity,  v/u -> r<1,
    Re C/u ->0,                                         (2)

the full original-source inequality implies, throughout each sufficiently short Stolz cone,

    Re(lambda z)/|z| ->0.                                (3)

Indeed |w|/|z|=exp(v-u+O(1)) tends to zero, the square-root source bound divided by |z| does too, the polynomial logarithms are O(u+v), and (1)-(2) retain and control log(1+|R|). Thus

    cos(Im L_z+arg lambda) ->0.                          (4)

Connectedness of a truncated cone and continuity fix one integer branch once the cosine is sufficiently small. Consequently Im L_z would have a finite nontangential limit in the discrete set pi/2-arg lambda+pi Z. This is a stronger conclusion than an arbitrary radial small-cosine sequence.

The required relative Fatou statement is standard for positive Poisson integrals, but this draft has not imported it as a bearing result. A direct disk proof can be pursued by differentiating signed measures relative to sigma_z and comparing monotone radial Poisson-kernel envelopes on each fixed cone. Search located Wu, Annales de l'Institut Fourier 28(4) (1978), Theorem 3, DOI 10.5802/aif.719; the full local file/proof has not yet been acquired and read, so the theorem is only a retrieval lead here.

## 3. First unpaid implication

The intended closure would need the following precise assertion, or an appropriate actual-source substitute:

    If A is holomorphic with Re A>0 and sigma is its Herglotz measure,
    the singular part of sigma gives zero mass to the set where Im A
    has a finite nontangential limit.                       (OPEN)

No proof or valid counterexample to this exact statement has been obtained in this screen. The stronger requirement in (4) may be useful, but it is not automatically the atom phase-span argument: at a non-atomic point tA(1-t+ivt) tends to zero, and no nonzero 1/t phase coefficient remains.

Several tempting shortcuts fail to establish (OPEN). Radial boundedness of Im A is insufficient even at an atom: A=(1+zeta)/(1-zeta) has imaginary part zero along the radial approach to 1. A sawtooth domain on which Im A is bounded permits a Hardy-space statement after conformal pullback, but restriction to that domain can lose the original singular measure through infinite boundary derivatives. It does not identify its boundary measure with sigma|E. A logarithmic cusp A=log log(c/(1-zeta)), after choosing c and additive constants to ensure positive real part, has finite angular imaginary limit and unbounded real part at one point; its mass there is zero. This shows that pointwise blow-up alone cannot settle the measure assertion.

If (OPEN) were established with the needed scope, (2)-(4) would force sigma_z^s<=sigma_w^s and, by symmetry, equality. Under corner-only this would contradict the physical-period calculation in CORNER_DIFFUSE_LOSS_002. This is a proposed continuation, not a completed proof of C.

## Search boundary and reproduction

Native SEARCH_003 returned unrelated fractional calculus, derivative estimates and Levy-process results. Web searches located relative Fatou statements, Hilbert-transform tail papers and singular-inner restriction formulas, but no paper theorem has been imported into (OPEN). Exact visible search returns are preserved. The completed step is only the H² control (1) and the conditional algebra (2)--(4).

Reproduce Parseval for log Q and then divide the full source inequality by the dominant coordinate, retaining its actual R. The unresolved local measure assertion must be independently proved or falsified before this route can advance.
