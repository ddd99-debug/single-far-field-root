# Vekua source audit

Round R002, role X1, RH_MODE=RETHLAS_ONLY. Source diagnostic; no enlargement of the endpoint lemma's domain.

Moiola--Hiptmair--Perugia, *Vekua theory for the Helmholtz operator*, ZAMP 62 (2011), 779--807, DOI 10.1007/s00033-011-0142-3. Accepted author manuscript downloaded from https://centaur.reading.ac.uk/28022/2/Vekua-Zamp-Final.pdf and extracted locally. No arXiv identifier was established.

Theorem 2.5 states that the displayed radial operators V_1,V_2 invert each other on continuous functions and interchange harmonic functions with Helmholtz solutions. Assumption 2.1 requires an open bounded domain star-shaped about the origin and containing a ball there; Remark 2.7 removes boundedness and the interior-ball quantitative condition but retains radial accessibility. The complete proof, including the inverse-kernel identity, was read at extracted lines 182--553. The proof uses only points on [0,x].

For dimension two its inverse kernel yields

    V_2 u(x)=u(x)+sum_{j>=1} c^j |x|^(2j)/[(j-1)!j!]
                 integral_0^1 (1-t)^(j-1)t^(j-1)u(tx)dt,
    c=k^2/4.

This corroborates the independently derived radial inverse in draft 006. Our vertex is a boundary point; its smooth flat extension is handled by that draft's explicit Volterra proof, not by silently invoking the paper's interior-origin hypothesis. The source supplies no theorem authorizing radial integration through an omitted curved material sector. Unused remarks are not imported.
