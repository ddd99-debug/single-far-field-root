"""Persist the independent textual-order proof checks, without model helpers."""
from review_c157 import record, OUT, PACKET
import json

CHECKS=[
('Statement: frozen hypotheses and quantifiers',[
 'The target is the original smooth quartic in three dimensions, closed rho interval [19/25,77/100], closed k interval [16,65/4], direction e1 and incident coefficient one.',
 'The observation is the positive axis point x0=r_* e2, fixed independently of parameter variation. rho<1 makes it a genuine exterior evaluation point for rho K.',
 'The smaller stated box lies strictly in this box and 701/1000>469/1000; the global CB problem is not a consequence.']),
('C152 physical foundation §1: modes, radiation and uniqueness',[
 'The outgoing fundamental solution has distributional source -delta. Sphere representation supplies far-field and differentiated asymptotics for the actual solution.',
 'Complete spherical-harmonic expansion and the outgoing radial ODE select h_l^(1) in every channel; zero full far field annihilates every coefficient.',
 'The imaginary part of the truncated exterior Green identity with homogeneous Dirichlet data yields k times the far-field L2 norm squared equal to zero.',
 'Connected-exterior unique continuation then gives uniqueness at every positive k without interior spectral exclusions.',
 'exp(kt)u is harmonic when (Delta+k^2)u=0, justifying analyticity/UCP. Zero value and normal traces permit distributional zero extension and Cauchy uniqueness.']),
('C152 physical foundation §2: combined field',[
 'The stated trace jumps use the obstacle outward normal consistently. Smooth-surface single and double layers are order -1 and compact on each fixed H^s.',
 'B(k)=I/2+K-i eta S is Fredholm index zero. A kernel density bootstraps to smoothness.',
 'Exterior uniqueness makes its exterior potential zero. Jumps give interior value -phi and interior derivative -i eta phi=i eta v_int.',
 'The interior Green identity forces eta times the boundary value norm squared to vanish. Cauchy uniqueness gives phi=0; Fredholm surjectivity constructs the field.',
 'Only smooth plane-wave data are subsequently needed; no unsupported uniform bound for a complex-frequency inverse is used.']),
('C152 physical foundation §3: complete far-field analyticity',[
 'On a fixed compact smooth boundary, the exponential series gives operator-holomorphic dependence in k. The singular leading part is k-independent.',
 'The local inverse Neumann series at a positive real k0 is legitimate by real-frequency invertibility.',
 'The far-field kernel of D-i eta S is (-ik theta.nu-i eta) exp(-ik theta.y)/(4pi). The displayed formula preserves all angles and modes.']),
('C152 physical foundation §4: scaling',[
 'Rescaling x=rho y changes frequency to kappa=rho k and preserves the original coefficient-one incident plane wave.',
 'The 3D far-field amplitude gains rho from inverse distance, whereas the total-field identity has no prefactor.',
 'A one-frequency equality cannot be iterated as a frequency identity; the proof does not do so.']),
('PHYSICAL_PREPARATION §1: geometry and trace/far-field equivalence',[
 'The defining polynomial has positive Hessian and a nonzero gradient on level one, hence smooth strictly convex boundary and connected exterior.',
 'Equality of full complex far fields gives equality of scattered and total fields outside K by Rellich/UCP.',
 'Continuity at Sigma then gives U_D|Sigma=0. Conversely that zero trace makes U_D solve the same K exterior Dirichlet problem, giving equality by uniqueness.']),
('PHYSICAL_PREPARATION §2: physical density representation',[
 'Extending the zero-Dirichlet total field by zero gives source gamma delta_Sigma. Adding S gamma cancels it because Phi has source -delta.',
 'The resulting entire outgoing homogeneous correction vanishes, giving U=p-S gamma.',
 'Normal derivative rho^-1, surface measure rho^2 and kernel rho^-1 cancel exactly in the scaled layer formula.']),
('PHYSICAL_PREPARATION §3: quartic radii and separation',[
 't^2/3<=sum x_j^4<=t^2 gives the stated inner and outer squared radii. Axis and diagonal equality cases verify sharpness.',
 'Convexity and the inscribed ball imply y.nu>=r_*. Supporting-plane separation at x gives |x/rho-y|>=(rho^-1-1)r_*.',
 'The radial formula is the positive quadratic root and is positive smooth on S2.']),
('PHYSICAL_PREPARATION §4: coercivity specialization',[
 'The target-normal D prime, physical dS, outward normal and eta=kappa|y|+i coincide with the primary paper; reference verification is recorded separately.',
 'The quartic satisfies the positive radial Lipschitz assumption. Coercivity constant r_*/2 yields a lower bound on A and on A adjoint; closed and dense range imply an inverse bounded by 2/r_*.',
 'The incident right side is exactly [1+i kappa(y.d-|y|)]exp(i kappa d.y). The coercivity result alone is not used to assert positive response.']),
('PHYSICAL_PREPARATION §5: primal-dual and point observation',[
 'With inner product linear in the first slot, gamma-gamma_h=A^-1 r and H-H_h=-<A^-1 r,s>; the correction sign is correct.',
 'Cauchy-Schwarz with the inverse norm gives the product residual bound.',
 'Point evaluation is an L2 source-space functional represented by conjugate(Phi), bounded using positive source/observation separation, rather than a wall delta in L2.']),
('PHYSICAL_PREPARATION §6: outgoing error and multiplier bound',[
 'u_h-U_K is outgoing and homogeneous throughout the exterior because both fields have the same incident term and all sources are interior.',
 'Smooth boundary data and smooth boundary regularity justify applying the integrated multiplier identity on a truncated exterior.',
 'The exterior normal on Sigma is -nu. Zero outer flux and nonnegative volume give integral Q<=0 with the displayed sign.',
 'Decompose grad w=nu q+t. Bound the cross term by 2(R T+sqrt(1+(kappa R)^2)G)X and drop the nonnegative kappa^2 term.',
 'Solve the quadratic to obtain (6.1). Exterior Green is Dg-Sq; differentiating Phi yields both kappa/r and 1/r^2 terms in (6.2).',
 'The rational weakenings X<=31G+3.4T and |w|<60G+5T were independently checked, with kappa<13 and delta>.234.']),
('PHYSICAL_PREPARATION §7: frozen-family subbox variation',[
 'Differentiate the exact finite field with source positions and coefficients fixed. The kernel frequency derivative loses its 1/r denominator.',
 'Differentiating the spatial kernel gradient gives -kappa exp(i kappa r)grad r/(4pi), as claimed.',
 'Boundary area bounds turn the uniform derivatives into G and T Lipschitz constants 470 and 6100. The observation incident term is identically one.',
 'Coordinate separation from alpha K pays distance>.4; chain rule for x0/rho pays the stated rho derivative bound 7500.',
 'The product-frequency variation is <=k0 dr+rho0 dk+dr dk. The independent Fraction anchor enclosure verifies the required finite value>.9.']),
('PHYSICAL_PREPARATION §8: scope',[
 'This preparatory text makes its positive margin conditional; the later executed assembly resolves that condition. Its prior live status is not a contradictory final claim.']),
('SURFACE_CERTIFICATE_PROOF §1: exact input and interior sources',[
 'float.hex inputs define exact dyadic source and coefficient values; a floating fit is not a proof premise.',
 'Exact quartic tests and integer-square-root upper bounds independently reproduce source inclusion, sum|c|<1640 and component sum<2320.',
 'The convex Minkowski inclusion alpha K+(1-alpha)B_r* subset K gives continuous source separation>.196.']),
('SURFACE_CERTIFICATE_PROOF §2: atlas and physical norms',[
 'The positive root s^2=2/(b+sqrt(b^2+4a)) puts each face on the exact quartic. Six signed maximal-coordinate faces cover Sigma up to measure-zero seams.',
 'Orthogonal projection to (epsilon,u,v) perpendicular eliminates the derivative of s and gives the singular-value lower bound s/sqrt(b)>=R/3.',
 'The metric formula therefore bounds the physical gradient by 3/R times the parameter derivative norm.',
 'The divergence theorem with y.nu>=r_* gives area<=4pi R^3/r_* and sqrt(area)<3.4, retaining physical measure.']),
('SURFACE_CERTIFICATE_PROOF §3: one-coordinate complex charts',[
 'A/(1-A)^2=a0/b0^2 in [1/3,1] gives .2<A<.382. Binomial expansion with the stated real-coordinate inequalities pays da and db.',
 'Expansion in zeta gives linear coefficient 2+2A>=12/5 and the stated remainder terms. The strict Rouche gap was recomputed exactly.',
 'The unperturbed root s0 is the only root in the .07-relative disc. Rouche counts one with multiplicity, hence a simple root and holomorphic local continuation.',
 'The .105 displacement follows from .07*.89+1.07*.787*.05. Strict inequalities give neighborhoods of closed contours.',
 'The explicit F_s lower bound pays both parameter derivatives at slice points; the implicit function theorem permits the other partial derivative locally without requiring a full two-variable polydisc.']),
('SURFACE_CERTIFICATE_PROOF §4: complex kernels',[
 'For real d and complex e=a+ib, completing the square gives Re((d+e).(d+e))>=D^2/2-epsilon^2>.09^2.',
 'The positive-real square-root branch is holomorphic. The ratio (D+epsilon)/sqrt(D^2/2-epsilon^2) is decreasing for D>=.196 and is<3.4 at the endpoint.',
 'Cauchy-Schwarz in the real and imaginary parts of r^2 gives |Im r|<=|Im y|. The exact exponential majorant bounds the kernel.',
 'Chain-rule derivative factors |r_u|,|r_v|<13.6 give the displayed M0 and M1.']),
('SURFACE_CERTIFICATE_PROOF §5: interpolation and full coverage',[
 'Discrete cosine orthogonality gives the cardinal polynomial formula. |T_k prime|<=k^2 gives Lipschitz constant 2480 for the Lebesgue sum.',
 'The independently reproduced mesh maximum, proved arithmetic allowance and nearest-node distance give Lambda16<3.',
 'The monic nodal polynomial numerator is bounded by h^n 2^(1-n); its contour denominator is at least (tau-h)^n, giving (5.1).',
 'Tensor telescoping uses only one complex coordinate at a time. The error factor is 1+Lambda16<=4; nodal interpolation norm is <=9.',
 'Every closed square, endpoint and seam is covered, not merely sampled nodes.']),
('SURFACE_CERTIFICATE_PROOF §6: arithmetic graph',[
 'The IEEE relative-plus-absolute operation model is explicit. B addition, multiplication, division and square-root recurrences correctly propagate uniform errors and round radii upwards.',
 'Analytic clips constrain the intended exact ranges and leave propagated errors untouched. The real chart derivative sharpening follows from bc<=2 and is valid for both coordinates.',
 'The Taylor trig routine uses fixed dyadic pi/2, exact integer quadrant decisions, and checked reduced arguments; Machin plus arithmetic and Taylor remainders pay its 2^-40 error.',
 'The weighted-first derivative graph in audit002 matches the evaluator. Each coefficient is treated exactly, and reductions are bounded for arbitrary binary association.',
 'The actual kappa rounding, incident additions, absolute values, l1 additions and underflow terms are included.',
 'Exact rerun reproduces value error<1.577e-7 and derivative error<3.628e-5, sufficient for the tighter adopted allowances. Superseded audit001 is not an accepted dependency.']),
('SURFACE_CERTIFICATE_PROOF §7: execution coverage',[
 'The merged anchor contains exactly the 384 expected triples. Its 83 preserved cumulative-max records and 301 serial records match their source logs.',
 'Cumulative face maxima are conservative for individual old stripes. Code/input bindings and no use of the refused parallel operation are consistent.',
 'Completion stated at the end resolves the earlier in-progress passage. This review did not rerun all 6291456 anchor nodes.']),
('WEIGHTED_SURFACE_AND_KERNEL_PROOF: weighted interpolation',[
 '|P|^2 is a real polynomial in the real chart coordinates of separate degree<=2n-2, including for complex-valued P.',
 'Product Gauss-Chebyshev quadrature is exact to separate degree 2n-1 and the weight>=1 controls the unweighted integral.',
 'The chart Jacobian<=smax^2 and patch scaling give squared L2 bound 6*smax^2*pi^2*m^2; the rational factor6.1 is valid.',
 'Minkowski in the product derivative Hilbert space and the metric bound give the stated G,T formulas without differentiating the piecewise interpolant.',
 'For each real frequency |T_l(zeta)|<=1; uniform coefficient l1 nodal bounds therefore apply to the same spatial argument.']),
('WEIGHTED_SURFACE_AND_KERNEL_PROOF: observation kernels',[
 'The exact radial area factor is r^3/(y.nu)<.9. Uniform Z>1.02 and r<.89 give distance squared>a+b(1-mu), with a=.0169,b=1.6.',
 'Angular integration yields the stated I2 and I4 formulas. The positive exponential partial sum proves the logarithmic comparison; all rational inequalities were recomputed.',
 'Kernel and source-normal derivative L2 norms are bounded by11/30 and6 respectively. The derivative bound retains both inverse-distance terms.',
 'Combining with X<=31G+3.4T gives the continuous physical error<17.5G+1.25T for every parameter in the original box.']),
('FREQUENCY_CERTIFICATE_PROOF §1: changed exact family',[
 'The frozen J5 input contains2564 exact dyadic sources and six coefficient arrays. Exact inclusion and coefficient-norm audit gives sum_sj|a_sj|<1820.',
 'The interval endpoints give |(kappa-kappa0)/h|<1. Frequency-dependent coefficients are constants with respect to the spatial PDE, so the exact finite field solves that PDE at each real kappa.',
 'The incident wave and observation are unchanged; the anchor point enclosure is not reused for this different family.']),
('FREQUENCY_CERTIFICATE_PROOF §2: residual polynomial and tails',[
 'Multiplication of the degree-five coefficient polynomial with the Q8 kernel expansion gives degree13; the incident expansion is included through degree8.',
 '(Q+1+r)!>=(Q+1)!r! gives the exponential tail. Spatial differentiation produces the Q-1 tail as well as the original-kernel derivative term.',
 'The displayed B_sq derivative has factor i kappa0+(q-1)/r, and the incident derivative recurrence includes the preceding coefficient.',
 'Real source separation, upper distance and chart derivative bounds give V,W; exact recomputation matches the stored rational bounds.']),
('FREQUENCY_CERTIFICATE_PROOF §3: Chebyshev conversion',[
 'Pairing powers of exp(i theta) gives the stated dyadic nonnegative weights, including the half-weight constant coefficient.',
 'Each power row sums to one. The evaluator forms complex power coefficients before applying the conversion, preserving cancellations before absolute values.',
 'The nonnegative conversion has l1 operator norm one, and its floating dot-product error is separately counted.']),
('FREQUENCY_CERTIFICATE_PROOF §4: vector interpolation',[
 'The previously proved one-coordinate neighborhoods yield |r|>.09, |r|<1.665 and the required derivative factors.',
 'Positive exponential majorants bound the sum of the finite coefficient and derivative magnitudes by9200 and3000000.',
 'For |z/hp|=1.6, the Joukowski relation implies |w|>=1.6+sqrt(1.6^2-1)>71/25. The reverse triangle inequality bounds |T24| below.',
 'The contour estimate extends to the finite l1 vector by summing beneath the integral. Tensor telescoping needs only individual slices.',
 'The Lambda24 mesh and arithmetic proof reran identically. Its error factor1+16/5 yields the exact E0,E1; frequency tails remain separate.']),
('FREQUENCY_CERTIFICATE_PROOF §5: evaluator and full physical norms',[
 'The actual q-kernel, derivative, six real coefficient dot products, power accumulations, conversion and final l1 operations match the rational error graph.',
 'The dot-product gamma_(2N) path bound accommodates arbitrary association and fused products/additions under the explicitly stated basic-arithmetic premise; additive underflow is retained.',
 'Audit rerun gives value error2.3360779214158664e-7 and derivative error4.979241084065581e-5, below the adopted1e-6 and1e-4 allowances.',
 'The full log contains exactly192 stripes. The reused first stripe has all72 batches with the correct indices and maxima.',
 'Independent replay of all18432 nodes of that stripe differs by less than7e-15 per batch, consistent with the allowed association changes. This is a replay cross-check, not the continuous bound.',
 'The weighted G,T formulas include nodal allowances, spatial interpolation error and frequency tails. The remaining191 stripes were reviewed from complete bound logs and code, not independently recomputed.']),
('FREQUENCY_CERTIFICATE_PROOF §6: entire point rectangle',[
 'The source e2-coordinate bound gives real separation>.4; radius sums give the upper bound1.704.',
 'A complex-rho slice stays away from rho=0 and displaces the observation by<.073. Completing the square pays the square-root branch and kernel bound.',
 'A complex-kappa slice gives |zeta|<1.3 and the coefficient/exponential majorants. The common holomorphic bound10000 is conservative.',
 'One rho interval and32 kappa intervals with16 nodes each cover the rectangle, including endpoints. Tensor interpolation pays EP.',
 'The tensor DCT range lower bound c00 minus the absolute sum of remaining coefficients is valid on the real rectangle. Its node-error amplification is961.',
 'Corrected audit003 counts4N+10 absolute operations for the weighted sum and pays the two DCT products and final absolute summation. Exact node and DCT error reruns are below the adopted allowances.',
 'All32 saved coefficient arrays and interval endpoints were checked. Independent exact-dyadic summation agrees with each saved raw lower within3.04e-16.',
 'All8192 point nodes were reevaluated; every DCT coefficient matched bit-for-bit. Corrected certificate002 recombines the same data and has lower bound>.880719>4/5.']),
('FREQUENCY_CERTIFICATE_PROOF §7 and actual final assembly',[
 'The product map sends the original closed box into [304/25,1001/80]; both extrema occur at its retained corners.',
 'Independent rational assembly exactly matches the stored full G,T and margin rationals: G<2967/1000000 and T<582/15625.',
 'The simpler displayed bounds already give4/5-(35/2)*(2967/1000000)-(5/4)*(582/15625)=.7015175>.701.',
 'Using the full rational bounds gives margin approximately.7015273436984076. Strict point lower and error upper bounds prove the claimed strict inequality uniformly.',
 'Scaling returns the same physical rho K field. Nonzero trace at x0 excludes equality of the complete far fields by the established equivalence.']),
('Submission artifacts and full dependency record',[
 'All131 frozen manifest entries matched size and SHA256. Hashes establish byte identity only; mathematical and arithmetic reasoning were checked separately.',
 'C156/C155 historical comparisons and earlier fits are expressly non-carrying and are not promoted or reused.',
 'Runtime/library metadata identifies NumPy/OpenBLAS but is not a hardware or compiled-binary proof. Acceptance retains the explicit IEEE round-to-nearest/basic-operation/sqrt, gradual-underflow, no-overflow and classical-real-dot-product premises.',
 'No formalization, model helper, second native request, root-state edit or unrelated parameter search was performed.',
 'The generic complete-original-box claim and retained subbox are local certified claims; neither global CB completion nor root adjudication follows.'])
]

def main():
    for i,(loc,steps) in enumerate(CHECKS,1):
        record('statement_checks',loc,order=i,status='checked',deduction_checks=steps,critical_errors=[],gaps=[])
    record('failed_checks','superseded artifacts',status='not_active_dependencies',issues=[
        'IEEE_AUDIT_FAILURE_001 exceeded the old derivative allowance; audit002 changes to the actual weighted-first graph and proves the adopted allowance.',
        'Point audit001 lacked the explicit conservative final-sum allowance; audit002 supplies it. Audit003 additionally corrects the absolute weighted-sum operation count.',
        'Preserved parallel/serialization failures supply no missing surface stripes; actual completed serial logs supply them.'],critical_errors=[],gaps=[])
    record('events','review execution limitations',status='completed',details=[
        'Initial replay launch with the numerical runtime could not import requests from the local memory server. No certificate ran in that failed launch; orchestrator and numerical runtime were separated and all later jobs completed.',
        'Historical coordinator-relative paths are absent from the frozen packet. Final exact assembly and anchor point were independently reconstructed rather than pretending to rerun the original combiners verbatim.',
        'Full frequency surface and full anchor surface were not independently reevaluated. Complete logs, coverage, bound sources and exact assembly were audited; one full frequency stripe and all point nodes were rerun.'])
    report='# Sequential verification record\n\n'
    for loc,steps in CHECKS:
        report+='## '+loc+'\n\n'+'\n'.join('- '+s for s in steps)+'\n\n'
    (OUT/'SEQUENTIAL_REVIEW.md').write_text(report,encoding='utf8')
    print(json.dumps(dict(statement_items=len(CHECKS),deductions=sum(len(x[1]) for x in CHECKS),critical_errors=0,gaps=0)))

if __name__=='__main__':main()
