# Actual numerical search summary

All entries below are floating diagnostics, not exact original fields on zero walls. Different objective rows use different weights; compare whole trace diagnostics, not raw objectives across formulations. Exact rejection of two selected triples is separate S/P/certificate evidence.

|Case|Iterations|Objective|Inner sampled max|Outer sampled max|Shell mass quadrature|
|---|---:|---:|---:|---:|---:|
|a|32|0.685463563|0.533433845|1.298921066|1372.933044|
|a2|30|0.490608985|0.488567807|1.299368484|1558.428317|
|b|38|0.406283794|1.176177846|1.321372369|3161.569803|
|c|42|0.525293811|0.282381879|1.297834375|862.629469|
|ba|150|0.192677177|0.247910047|1.41418439|2779.800589|
|bb|150|0.155470468|0.536296929|1.451271618|2899.892996|
|bc|150|0.171182282|0.345139797|1.432371751|979.572721|
|ha|200|0.716556277|0.010479523|1.341094737|224.616595|
|hb|200|0.86332197|0.02046992|1.45373331|702.144544|
|hc|200|0.711516961|0.005411582|1.332104361|213.821444|
|pa|100|1.033137719|0.055318235|1.512944638|1128.759049|
|pb2|100|2.05875839|0.261940609|1.857631743|1566.48416|
|pa2|400|0.687908722|0.079494259|1.695253534|219.799011|
|pb3|400|1.907984872|0.169000352|1.87294869|1445.129222|

No run has a certified zero whole trace. Neither the iteration cap nor small objective change is a root criterion. Some runs stop on numerical stagnation under nearly saturated geometry; others stop at their declared iteration cap with positive residual and gradient. The source arrays, full iteration logs, analytic derivative checks, independent integration at up to960nodes and4097point trace grids are preserved.

Pole cases use four complex equations to eliminate low coefficients; the small pole residuals do not control any off-axis value. The exact coefficient-one plane appears throughout. No trial is identified with an earlier exact auxiliary family.
