# Scope and metadata distinctions

1. independent_checks.py deliberately imports the unchanged base Joint response model. Its report.geometry field therefore prints the old ENCLOSING-SPHERE sufficient bound, which is negative at the final axial-repair trial. This does not report actual contact. tangent_c's actual search uses the separately recorded axial support-plane bound, which is positive. Both raw values and their formulas remain; no output is silently replaced.

2. Optimization uses cosine-distributed target nodes; independent report target_rms uses uniform-mu nodes. These are different sampled averages, not contradictory evaluations of a certified surface L2 norm. The reported target maxima use their respective stated samples. Neither is a supremum theorem.

3. The constrained mass/volume equations use16x4 radial quadrature; the independent reports use32x8. Differences between the numbers are retained. Claims of exact physical mass preservation would be false. The implemented constraints and their nonlinear finite evaluations are all that is claimed.

4. Pointwise target radial correction divides by the sampled complex radial derivative only above its explicit threshold. Large corrections and negative proposed gaps are retained, not clipped and called walls. These pointwise data do not constitute a smooth admissible corrected surface.

5. Native theorem search returned no useful complete implication; the actual complete return objects are saved. Public web search and PDF preview responses were viewed but not captured as exact raw JSON objects; LITERATURE and the fetched exact PDF/extracted text record what was actually used. No reconstructed web prose is labeled a contemporaneous raw response.

6. No package availability tests or installations were rerun. All new scripts use the existing standard-library interpreter. No mathematical service rejection, operational execution error or resubmission occurred in this phase at this record; the numerical step rejections are logged separately.
