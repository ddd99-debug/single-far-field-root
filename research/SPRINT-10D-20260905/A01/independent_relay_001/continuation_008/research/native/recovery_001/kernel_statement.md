# Complete relative-kernel classification for the exact obstacle pairs

Fix k>0. Set N=128, theta_a=(a+1/2)pi/N for 0≤a<N, phi_b=(b+1/2)pi/N for 0≤b<2N, omega_ab=(sin(theta_a)cos(phi_b),sin(theta_a)sin(phi_b),cos(theta_a)), and w_ab=pi sin(theta_a)/(4N²). Let mu=Σ_(a,b)w_ab delta_(omega_ab) and V(y)=∫exp(iy·omega)dmu(omega). Thus mu has exactly32768 positive antipodally symmetric atoms and V is real on real space.

For c∈{0,1/100}, put

    lambda_c=mu+(ic/(4pi))dS,
    v_c(x)=V(kx)+ic sin(k|x|)/(k|x|),
    s_c(x)=−c exp(ik|x|)/(k|x|),
    W_c(y)=V(y)−c cos(|y|)/|y|  (y≠0).

The sinc term is extended analytically at zero. Let rho_(j,c)(eta) be the unique root of W_c(r eta) in (jpi−1/4,jpi+1/4), j=1,2; define

    D_(j,c)={0}∪{x≠0:k|x|<rho_(j,c)(x/|x|)}.

These exact roots exist and are real analytic. The two obstacles are bounded, have one-sided real-analytic complete boundaries and connected exteriors, and closure(D_(1,c))⊂D_(2,c). For incidence v_c their actual scattered fields are exactly s_c and their common complex far field is −c/k.

Let E_k be the complex vector space of all globally defined C∞ solutions h of (Delta+k²)h=0 on R³, with no Herglotz, boundedness or growth assumption. For each h, let F_(j,c)[h] be the outgoing sound-soft scattered far field of D_(j,c), with incident h and zero total field on its whole boundary. Then the exact equivalence is

    F_(1,c)[h]=F_(2,c)[h]  if and only if  h∈C v_c.               (K)

For every finite complex Borel measure sigma on S², write H_sigma(x)=∫exp(ikx·omega)dsigma(omega). The corresponding measure version is

    F_(1,c)[H_sigma]=F_(2,c)[H_sigma]  iff  sigma∈C lambda_c.     (M)

Consequently, for either c, every coefficient-one single plane exp(ikx·d), d∈S², distinguishes these exact two obstacles at this same k. Their relative far-field map is injective on all L¹(S²) incident densities, hence on L² and smooth densities. For c=0 its kernel on measures contains the explicit nonzero purely atomic mu. For c=1/100 its kernel contains the explicit mixed measure lambda_c with nonzero common scattering, but contains no nonzero purely singular measure and no nonzero absolutely continuous measure. In particular every nonzero finite sum of incident planes distinguishes the c=1/100 pair.

This theorem classifies the exact ambiguity of these constructed actual obstacles. It disproves unrestricted incoming-density regularization even with nonzero common far field, and proves explicitly why these constructions do not furnish an original single-plane pair. It does not prove uniqueness for arbitrary original obstacles or exclude their complex sign-changing zero regions. The original full goal remains unresolved.
