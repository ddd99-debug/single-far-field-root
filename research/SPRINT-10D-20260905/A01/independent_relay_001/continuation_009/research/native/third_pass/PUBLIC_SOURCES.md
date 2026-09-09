# Public primary-source index

The proof packets give complete imported statements, definitions and applicability checks. This is an index, not a list of additional black-box assumptions.

| Primary source | Use and limitation | New local path below the reference root |
|---|---|---|
| [Dalla Riva, Luzzini, Musolino, *Multi-parameter analysis of the obstacle scattering problem*, arXiv:2110.05393v2](https://arxiv.org/abs/2110.05393v2) | Theorem 4.1 and its layer-operator proof; analytic direct scattering dependence, used for actual differentiated flat far-field transfer on the auxiliary deformed balls. Does not prove inverse uniqueness | borel/2110.05393v2.pdf and .txt |
| [Haddad, Montenegro, *The C^r dependence problem of eigenvalues of the Laplace operator on domains in the plane*, arXiv:1505.02453v4](https://arxiv.org/abs/1505.02453v4) | Complete Theorem 1 and proof via Theorem 3 read. Pulled-back forms and boundary variation inform the independently derived cluster/Hadamard proof. Its simple-root eigenbranch hypothesis is not imposed or used for the double-eigenvalue repair | lead_sources/hadamard_1505_02453.pdf and .txt |
| [Barcelo et al., *The Fourier extension operator of distributions in Sobolev spaces of the sphere and the Helmholtz equation*, arXiv:2004.01508](https://arxiv.org/abs/2004.01508) | Equations 21,22,25 and local definitions; polynomial distribution coefficients and regular-wave expansion, also rederived in FC1. Additional weighted estimates are not imported | flat_correction/2004.01508.pdf and .txt |
| [NIST DLMF §10.19](https://dlmf.nist.gov/10.19) | Fixed-positive-argument large-order Bessel asymptotics; the retained whole-series proof also supplies the required instance | flat_correction/DLMF_10_19.html and .txt |
| [NIST DLMF §14.7](https://dlmf.nist.gov/14.7) | Equation 14.7.19, Legendre generating function; closed form for a range countertest whose proof may also use its convergent series directly | flat_correction/DLMF_14_7.html and .txt |

The root reference directory is `data/relay001/continuation_009_third_pass.refs`. Native theorem search and web fallback were used before importing mathematical support. Irrelevant results, including changes of boundary condition, scattering medium, measurement type or already stronger topology assumptions, were not imported. Other downloaded exploratory sources are documented in acquisition logs; download alone is not mathematical reliance. Retrieval failure was not treated as falsity.
