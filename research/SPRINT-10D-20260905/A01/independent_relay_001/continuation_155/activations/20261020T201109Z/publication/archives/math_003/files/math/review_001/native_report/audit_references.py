from audit_support import append

records = [
 {
  'location':'Part A.3 and Sources used: Bernstein inequality',
  'referenced_statement':'For every trigonometric polynomial T of degree <=n, ||T-prime||infinity<=n||T||infinity. With x_r=(2r-1)pi/(2n), c_r=(-1)^(r+1)/(4n sin^2(x_r/2)), T-prime(t)=sum c_r T(t+x_r) and sum|c_r|=n.',
  'arxiv_search_status':'Attempted first through search_arxiv_theorems; blocked because MCP tool requires approval and approval policy is never. No search result was returned.',
  'arxiv_match_found':False, 'web_match_found':True,
  'source':'https://arxiv.org/pdf/1903.10801',
  'source_location':'Theorems 1.1 and 1.2; equations (1.6), (1.9), (1.10); printed pages 3-5',
  'context_expansion':'Degree is the maximum positive or negative Fourier frequency; the norm is the real-angle supremum. The formula has exactly the submitted nodes and coefficients.',
  'application_check':'A_t and its ambient tangent-gradient vector have degree <=4. Applying the scalar inequality to norm-one functionals gives the required vector bound; Taylor expansion is derived in the proof.',
  'critical_errors':[], 'gaps':[]
 },
 {
  'location':'Part A.5 and Sources used: regularized determinant',
  'referenced_statement':'For A in the Schatten ideal S_m, det_m(I+A)=det_F((I+A)exp(sum_{j=1}^{m-1}(-A)^j/j)); the argument differs from identity by a trace-class operator. For m=3 the exponent is -A+A^2/2. The determinant is zero exactly when I+A is not invertible.',
  'arxiv_search_status':'Attempted first through search_arxiv_theorems; the same approval-policy rejection returned no result.',
  'arxiv_match_found':False, 'web_match_found':True,
  'source':'https://arxiv.org/pdf/2202.12923v2',
  'source_location':'Sections 1.1-1.2, equations (1.1)-(1.5); Lemma 5 on printed page 7',
  'context_expansion':'The paper uses I+A and singular-value summability in a separable Hilbert space, matching the submitted sign convention and S3 hypothesis. Its Lemma 5 logarithmic series requires operator norm <1.',
  'application_check':'The proof does not apply the small-norm logarithm to arbitrary A_z. It constructs a trace-class entire regularization directly, and uses a small-norm tail only in the finite-block determinant argument. The extension to the holomorphic family is independently derived after S3 holomorphy.',
  'critical_errors':[], 'gaps':[]
 },
 {
  'location':'Parts A.7, B.1-B.2 and C.3: spherical Bessel/Hankel identities',
  'referenced_statement':'j_n(z)=z^n sum_j (-z^2/2)^j/[j!(2n+2j+1)!!]. The outgoing spherical Hankel function has its exact terminating exponential polynomial for every integer n>=0; W(j_n,h_n^(1))=i/z^2.',
  'arxiv_search_status':'These citations are to the NIST reference work, not an external-paper theorem; the cited primary reference pages were checked directly.',
  'web_match_found':True,
  'sources':['https://dlmf.nist.gov/10.47','https://dlmf.nist.gov/10.49#E6','https://dlmf.nist.gov/10.50#E1','https://dlmf.nist.gov/10.53#E1'],
  'context_expansion':'n is a nonnegative integer; h^(1)=j+i y is outgoing. The submitted H_n rescales it by i z^(n+1)/(2n-1)!!, not a cylindrical Hankel convention.',
  'application_check':'Reindexing the finite sum yields precisely b_nj=(1/j!) product 2(n-h)/(2n-h). The n=0 case is H_0=exp(iz). The J_n denominator gives the exp(|z|^2/6) bound. W(j,y)=z^-2 gives W(j,h^(1))=i z^-2.',
  'critical_errors':[], 'gaps':[]
 },
 {
  'location':'Parts B.1 and C.3-C.4: addition theorem and plane coefficients',
  'referenced_statement':'For real inner radius r<s, Phi_k(x-y)=ik sum_{n,nu} j_n(kr)h_n^(1)(ks)Y_nnu(yhat) conjugate(Y_nnu(xhat)); the plane expansion has coefficients 4pi i^n j_n(kr) conjugate(Y_nnu(d)).',
  'web_match_found':True,
  'sources':['https://dlmf.nist.gov/10.60#E1','https://dlmf.nist.gov/10.60#E2','https://dlmf.nist.gov/10.60#E7'],
  'context_expansion':'The addition formulas for cos(w)/w and sin(w)/w combine to the outgoing exponential; harmonic orthonormality is for area 4pi on S2.',
  'application_check':'The Legendre addition formula converts the scalar factor 2n+1 into 4pi times the full harmonic row. The required strict inner-radius condition holds as a/s_min=1/2. These standard identities do not themselves specify the omitted custom t^+, t^- and c_n definitions.',
  'critical_errors':[], 'gaps':[]
 }
]
for record in records: append('reference_checks',record)
append('events',{'event':'reference_checks_complete','primary_sources_matched':True,'arxiv_tool_unavailable':True,'unavailable_search_not_treated_as_false_reference':True})
print('Persisted four source checks; no false-reference finding inferred from blocked retrieval.')
