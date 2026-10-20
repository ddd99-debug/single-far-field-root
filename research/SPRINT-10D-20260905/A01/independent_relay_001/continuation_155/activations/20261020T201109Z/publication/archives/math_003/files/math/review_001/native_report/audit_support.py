"""Workspace-local persistence for the independent sequential audit."""
from pathlib import Path
import importlib.util
import json

ROOT = Path(__file__).resolve().parents[2]
RUN = '20261020T205751Z_0013affa6dd8'
spec = importlib.util.spec_from_file_location('verification_local', ROOT / 'mcp/server.py')
api = importlib.util.module_from_spec(spec)
spec.loader.exec_module(api)

def append(channel, record):
    return api.memory_append(RUN, channel, record)

def check(location, steps, gaps=(), errors=(), dependencies=()):
    record = {'location': location, 'status': 'checked', 'steps': steps,
              'dependencies': list(dependencies),
              'critical_errors': [{'location': location, 'issue': x} for x in errors],
              'gaps': [{'location': location, 'issue': x} for x in gaps]}
    append('statement_checks', record)
    for kind in ('critical_errors', 'gaps'):
        for issue in record[kind]:
            append('failed_checks', {'kind': kind, **issue})

def phase_a():
    check('Statement: frozen hypotheses and scope', [
        'K is the precise real quartic sublevel, D=rho K with 0<rho<1; rho=1 is requested only for moment calibration.',
        'k>0 and a real unit d are fixed, with coefficient-one exp(ik d.x), obstacle-outward normals, full complex far field, and all harmonics retained.',
        'Claims 1 and 2 are unconditional in their specified parameters; Claim 3 is a conditional collision identity plus estimate; Claim 4 is restricted to either exclusion range.',
        'The statement does not promise the remaining full C155 conjecture. No historical acceptance, hidden W/DC assumption or formal proof is used.'
    ])
    check('Part A.1: actual density and moment pullback', [
        'Solving A R^4+R^2=1 gives R^2=2/(1+sqrt(1+4A)). The extrema A=1 and A=1/3 give the claimed radii.',
        'With g=J gamma, the factor rho^l and R^l J_l(k rho R) in the complete harmonic coefficient row follow directly by change of surface coordinates.',
        'Real smoothness of gamma is deferred to and subsequently checked in the supplied fixed physical foundation.'
    ])
    check('Part A.2: rotated and co-rotated charts', [
        'J_n is skew symmetric for the bilinear Euclidean dot product; exp(z J_n) has determinant one and preserves that dot product.',
        'H_t(theta) parametrizes the same wall at L_t theta; F_t is a real rotated copy used only for invariant kernel contractions.',
        'Differentiating the radial graph gives N=rho^2 R^2(theta-grad_S log R); N annihilates both tangents.',
        'The physical illumination and normal use H_z and L_z N_z, respectively. Replacing them by F_z would be incorrect, but is not done.'
    ])
    check('Part A.3: Bernstein bounds and global chord certificate', [
        'A_t-3/5 has degree at most four and sup norm at most 2/5. The tangent gradient is degree at most four and has squared norm 16(sum u_j^3-A^2)<=16(A-A^2)<=4.',
        'The interpolation derivative formula gives sum |c_r|=n; applying norm-one linear functionals proves the vector estimate without a dimension loss.',
        'Taylor expansion yields the exp(4 sigma)-1 differences; only even derivatives affect the real part, yielding the cosh bound.',
        'On the segment in the A plane, Re(1+4A)>=D0^2>0, so principal D and R exist, Re D>=D0 and |R|<=Rb.',
        'Direct differentiation gives R-prime=-R^3/(2D) and R-double-prime=3R^5/(4D^2)+R^3/D^3.',
        'The differential difference consists of the radial term (2/5)h C1 and gradient terms 2h C1+(4/5)h C2, hence the displayed D1.',
        'Shortest spherical arc length <=pi/2 times chord and the real radial-graph chord lower bound give |e|<=epsilon |a|.',
        'The bilinear chord square satisfies Re((a+e)^2)>|a|^2/25 when epsilon<2/5; Hermitian norms are used only for estimates.',
        'Tangent limits give a complex symmetric metric with positive definite real part. Its Hermitian part is its entrywise real part, so it is invertible even on complex vectors.',
        'The determinant of this metric is N.N. Its nonvanishing and the simply connected strip define the area square root, fixed positive on the real axis.',
        'Strict rational margins allow a slightly larger open strip, ensuring that Cauchy estimates and the closed-strip supremum are legitimate.',
        'The rational certificate is recomputed independently in exact_checks.py; no numerical scattering claim is inferred.'
    ], dependencies=['Bernstein primary-source check', 'exact rational audit'])
    check('Part A.4: operator and Schatten holomorphy', [
        'The double-layer term differentiates with source vector N and no extra area factor; the single-layer term includes J.',
        'CHORD controls inverse kernel distance. N(phi) annihilates the first-order source tangent displacement, giving a quadratic numerator and a 1/distance kernel bound.',
        'The same bounds on complex parameter circles plus Cauchy formula and Schur integration on S2 prove bounded-operator holomorphy.',
        'Cutting out distance<delta leaves Hilbert-Schmidt norm O(sqrt(1+|log delta|)); the deleted Schur norm is O(delta). Both estimates use the two-dimensional surface measure.',
        'Rank approximation of the Hilbert-Schmidt part bounds s_n by O((1+sqrt(log(n+1)))/sqrt(n)); thus S_p membership holds for p>2.',
        'For a deleted kernel the same singular-value estimate is uniform in its outer cutoff. Thus its S_(5/2) norm is uniformly bounded.',
        'Sum s_j^3<=||deleted||^(1/2) sum s_j^(5/2) gives convergence to zero in S3. Holomorphic Hilbert-Schmidt cutoffs converge locally uniformly in S3.',
        'The family retains exactly one-half identity; compactness alone is not substituted for the determinant-class argument.'
    ])
    check('Part A.5: real inverse and constant regularized determinant', [
        'For real t, changing variables by L_t gives B_t=U_t B_0 U_t^{-1} on the same unweighted L2(S2); U_t is unitary and real.',
        'Real weak-layer smoothing bootstraps an L2 kernel vector to a smooth density. The supplied foundation verifies the real H^s to H^(s+1) mapping.',
        'With exterior trace zero, exterior uniqueness gives the zero potential. Interior traces are v=-mu and normal v=-i eta mu=i eta v.',
        'The imaginary interior Green identity forces the boundary value to vanish; both Cauchy data then vanish and unique continuation gives mu=0.',
        'Compact Fredholm alternative on L2 proves real invertibility, without excluding interior eigenfrequencies.',
        'For A=2C in S3, (I+A)exp(-A+A^2/2)-I starts in degree three. Schatten Holder and local operator bounds give trace-norm holomorphy.',
        'The trace-class determinant is invariant under real unitary conjugacy and nonzero exactly at invertible I+A. The finite-block Schur argument supplied in the text covers nonnormal operators.',
        'The determinant is constant and nonzero on the real line, so the identity theorem extends this throughout the already established connected strip.',
        'This argument does not assume unitary conjugacy for nonreal z or extend the operator beyond its certified kernel domain.'
    ], dependencies=['embedded fixed physical foundation sections 1-2', 'regularized determinant primary-source check'])
    check('Part A.6: continuation of gamma times area', [
        'The distributional zero-extension identity has sign +gamma delta_Gamma for Delta+k^2. Since the fundamental solution has source -delta, it gives S gamma=p inside and u^s=-S gamma outside.',
        'The interior normal jump is +one-half plus K-prime, yielding the displayed GAMMA equation.',
        'Multiplying by J gives the bilinear transpose, not the Hilbert adjoint. For the transposed double layer the observation normal is J(theta)n(theta), as required.',
        'b_z includes both L_z N_z and the physical plane at H_z; for real t it is U_t b_0, so uniqueness gives g_t=U_t g_0.',
        'Bilinear transposition is complex linear on operators and preserves inversion; hence g_z is holomorphic.',
        'The kernel, area and datum vary continuously in the real rotation axis. Compact axes, periodic real angles and the closed inner strip give a finite inverse-data norm supremum for each fixed experiment.'
    ])
    check('Part A.7: all-degree harmonic row', [
        'The exact Bessel power series has denominator 2^j j! product(2l+2h+1), at least 6^j j!, proving the uniform exponential majorant.',
        'Multiplication by R_z^l costs Rb^l. The density-area bound remains independent of l and m.',
        'P_l commutes with real rotations; the vector-valued identity theorem therefore identifies the projected continuation with the complexified finite-dimensional rotation representation.',
        'The degree-l Hermitian generator has eigenvalues -l,...,l. Averaging exp(-2 sigma H_l(n)) over real axes commutes with SO(3).',
        'Irreducibility and trace give the scalar average. Keeping the extreme eigenvalue alone yields exp(2 sigma l)/(2l+1).',
        'Combining that lower bound with ||f_l,z||<=C0 Rb^l proves the complete row ROT, including l=0.',
        'Rb<25/28 and exp(-1/20)<20/21 imply b0<125/147; the comparison to sqrt(2)q reduces to the supplied rational square inequality.'
    ])
    check('Part A.8: ratio cutoff and calibration scope', [
        'sqrt(2)q>125/147 implies rho_new>rho_star. From s_star>5 one has r_c^2<1/sqrt(5)<1/2, so rho_new<1.',
        'At rho=rho_new, the strict b0<125/147 still gives rho b0<r_c. Hence the endpoint is not a limiting equality.',
        'The application to noncollision is deferred to Part B. The rho=1 estimate is a calibration only and does not imply noncollision.'
    ])
    print('Persisted frozen hypotheses and 8 ordered Part A checks.')

if __name__ == '__main__':
    phase_a()
