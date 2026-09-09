# Actual outgoing solution operator: exact imported scope

The Borel proof imports one direct-problem regularity theorem relevant to
the present application: Dalla Riva, Luzzini and Musolino,
*Multi-parameter analysis of the obstacle scattering problem*,
[arXiv:2110.05393v2](https://arxiv.org/pdf/2110.05393v2), Theorem 4.1.

I read its already downloaded primary text at the geometry assumptions
(1), definition of the class of boundary maps, Theorem 2.3 and its
real-positive-k injectivity argument, Propositions 3.1--3.4 with their
proofs, and the complete Theorem 4.1 proof and Remark 4.2. No new source
was downloaded for this application. The exact local primary files are
bound in SOURCE_BINDING.json; PDFs and complete extracted paper text are
not copied into this public application directory.

The imported conclusion, in the specialization used here, is as follows.
Fix 0<alpha<1 and a bounded connected C^(1,alpha) reference domain Omega
with connected exterior. Let phi range over the open class of injective
C^(1,alpha) boundary maps with injective differential. Choose a bounded
open Omega0 whose closure is contained in the corresponding exterior.
For fixed real k>0 and boundary data g in C^(1,alpha)(partial Omega),
the unique outgoing exterior Dirichlet solution, with physical data
g composed with phi inverse, restricted to closure(Omega0), depends
jointly real analytically on (phi,k,g), with values in C^2(closure(Omega0)).
The source gives the wider k-half-plane statement and explains local
analytic continuation at its boundary; this application needs only
the fixed real value k=1.

The source's layer formulation uses a combined operator
-I/2+W+(1-i Re k)V. Its invertibility is proved for the full specified
k-half-plane, not only away from interior Dirichlet eigenfrequencies.
For real positive k, the imaginary part of its Green identity directly
forces a kernel density to vanish. The analytic operator inversion in
Propositions 3.2--3.4 and the fixed-domain potential formula prove
Theorem 4.1. Thus the resonant radii a,b of the current auxiliary
construction do not violate this exterior theorem.

For the application, choose Omega=B_R, R=a or b, and identify its
boundary with S^2. The maps

    phi_t(R theta)=(R+H_R(t,theta))theta

are C-infinity curves into the required Banach space. Their positive
radii make them injective immersions; their exterior is connected by
radial paths to a sufficiently large sphere. Choose Omega0 to be a
fixed open annulus with closure strictly outside all graphs in the
common small parameter interval. All assumptions are thereby met.

The solution map is linear in g. Its partial derivative with respect
to g is therefore the corresponding bounded linear operator, independent
of g. Differentiability of the analytic map implies analytic dependence
of this operator in operator norm. Composition with the C-infinity curve
phi_t yields locally bounded derivatives of every fixed finite order.

On a fixed sphere inside the annulus, the exterior Green far-field
formula is a bounded linear map from C^2 of the annulus into C^m of
the observation sphere for every fixed m: differentiating its two
exponential kernels any fixed number of times is uniformly bounded
on the compact integration sphere. This promotes the source's
fixed-spatial C^2 conclusion to the exact observation topology needed
here. It imports neither an inverse-problem uniqueness theorem nor
analytic dependence of the Borel parameter curve.

The primary PDF SHA256 is
f13763dad51aaf9b68cc5349ff0448f9d9ea2e6ce8a1d343994f4a661cec97e4;
the existing extracted text SHA256 is
ec14c38e616f13f710092a3f4a7c4bb0c874d625824b473db9b033edf987cc24.
The relevant printed pages are 2 and 7--11. The mathematical import is
Theorem 4.1 under the assumptions just enumerated. No other result from
the source is being used to infer inverse obstacle uniqueness.
