# C152 restricted complete physical results for independent review

Activation C152_20261020T142647Z. AUTHOR_RESEARCH, no acceptance inherited.
Review mathematical correctness, dependency sufficiency, historical novelty
scope, physical contribution and every exclusion below. The coordinator
and author are both contributors; neither substitutes for native independent
verification. Requested model gpt-6-astra, ultra, priority; actual backend
attestation is UNKNOWN.

## Fixed hypotheses and definitions

K={x in R^3:sum_j(x_j^4+x_j^2)<1}, D_rho=rho K, 0<rho<1,
Omega_rho=K\overline{D_rho}. k>0 and delta in S^2 are real, and BOTH
obstacles use the SAME coefficient-one incident plane exp(ik delta.x).
U_B is the actual sound-soft total field outside B, with outgoing
scattered field and full far field A_B under the normalization
u_B^s(r theta)=e^(ikr) A_B(theta;k,delta)/r+O(r^-2).
g_K=partial_nuK U_K on the OUTER obstacle. E_rho,k is the complete complex
Dirichlet eigenspace at k^2 on Omega_rho and T_rho its outer normal trace.
Define a physical collision by g_K in T_rho E_rho,k; the proof establishes
its equivalence to A_Drho=A_K at ALL observation angles.

Write

    r_*^2=(sqrt(5)-1)/2, R_max^2=(sqrt(21)-3)/2,
    c_cube=pi^2/(4r_*^2), rho_0=sqrt(2)/(5r_*).

## Restricted claims submitted

1. The ordered shell eigenvalues, with all multiplicities, are continuous
   and strictly increasing in rho, approach lambda_n(K) as rho decreases
   to zero, and obey lambda_1>=pi^2/((1-rho)^2 R_max^2).
   Consequently the complete finite resonance list satisfies
   sum_{rho in R_k} dim E_rho,k=N_<(K;k^2). All multiplicities are retained.
   This is preparatory, not itself physical trace separation.

2. Let H be the 48 signed permutation matrices and O=H delta. At every
   physical collision there is an H-equivariant complex-linear injection

       C[O] direct-sum C[O] -> E_rho,k.

   Equivalently each irreducible sigma occurs at least
   2 dim(sigma^Stab(delta)) times. Every stabilizer type is included.
   Conjugate fields are incoming; they are not identified with outgoing
   opposite-direction fields. No accidental multiplicity bound is assumed.

3. For ALL 0<rho<1 and ALL delta, no physical collision is possible when
   k^2<=19 c_cube. For |delta_1|=|delta_2|=|delta_3|=1/sqrt(3) this extends
   to k^2<=24 c_cube. The interval 4c_cube<=k^2<=19c_cube contains actual
   shell resonance events for every k in it, so the exclusion range is not
   an empty-spectrum statement. No particular event passing an earlier
   filter is claimed to have been located.

4. For EVERY k>0, EVERY delta, and 0<rho<=rho_0, no physical collision
   is possible. More concretely, with the actual inner-obstacle field

       f_rho=U_Drho|partial K,
       ell_rho(h)=int_partialK conjugate(f_rho) h dS,

   one has ell_rho(T_rho E_rho,k)=0 and

       Im ell_rho(g_K)=-k||A_Drho-A_K||L2(S2)^2<0.

   Hence dist_L2(g_K,T_rho E)>=k||A_Drho-A_K||^2/||f_rho||>0.
   Strictness is independently proved by a fully paid principal-root
   source tube and explicit quartic path, not inferred from nonnegativity
   or from defining a residual.

5. For each FIXED delta and every compact positive frequency band
   [k_-,k_+], the set of ALL physical collision pairs (rho,k) with
   0<rho<1 and k in that band is finite, possibly empty. Thus continuous
   collision branches are excluded. The proof uses complete analytic
   spectral clusters at all multiplicities, a positive full Hadamard
   matrix, continuation to the independently excluded small-rho region,
   and the actual Banach-valued residual

       rho A_K(.;rho sqrt(lambda(rho)),delta)
         - A_K(.;sqrt(lambda(rho)),delta).

   It does not propagate an isolated one-frequency equality.

## Honest novelty and dependency scope

The gluing interface and single-wave real/imaginary independence are old.
C143 packet002 already contains the physical small-source continuation
method; claim4 is a specialized new explicit path/radius increment, not
a new general mechanism. C143 packet007 already implies finite-plane-sum
wall rigidity; our proof of that lemma is a shorter specialized derivation.
The doubled injection and exact sector consequences, and the joint physical
finiteness claim, are proposed increments within the supplied history.
The analytic isolation principle and foundational scattering theory are
classical. No worldwide firstness or independent acceptance is asserted.

The proof field contains every new carrying derivation and the complete
old C143 provenance bodies used for the novelty comparison. Old proof
verdicts are not premises. C150/C151 complex continuation is not used.

## Exclusions and first open arrow

Claims1--5 do NOT decide an isolated surviving collision at arbitrary
original fixed k, do not prove all-rho exclusion at all k, do not construct
a counterexample, and do not prove general T_QN or CB. No high-frequency
GO theorem, numerical certificate, Lean proof or formal verification is
claimed. The conditional high-frequency draft is OUTSIDE this packet.
The old Xi interval [b,b+s_tr] with C0!=0 is unchanged; the homothetic
coordinate support has C0=0 and consumes none of that transport theorem.

First open arrow for the main target: strict nonzero pairing of an actual
annihilator with g_K at the first COMPLETE surviving resonance block,
or exact matching there with all physical gluing conditions.
