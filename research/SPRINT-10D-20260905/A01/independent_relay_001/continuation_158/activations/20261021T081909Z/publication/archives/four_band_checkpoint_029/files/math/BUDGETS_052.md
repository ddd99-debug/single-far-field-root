# Actual analytic and arithmetic budgets for all six families

Every displayed decimal is an exact terminating rational rounded upward
from its stored Fraction bound. M0 and M1 are the exact integer ceilings.
The full rational values and bindings remain in the individual certificate
objects; this table is a readable consequence of those objects. It makes
no claim from sampled fitting. These budgets alone are not physical margins.

| Centre | Sum of coefficient moduli A, upper | M0 | M1 | Spatial E0, upper | Spatial E1, upper |
|---|---|---|---|---|---|
| 11 | 2737.064 | 34970 | 10575163 | 0.000002544403 | 0.000769444378 |
| 12 | 3577.002 | 45698 | 14431518 | 0.000003324968 | 0.001050031133 |
| 13 | 4864.281 | 62140 | 20456098 | 0.000004521281 | 0.001488377020 |
| 14 | 6615.898 | 84512 | 28952588 | 0.000006149058 | 0.002106578032 |
| 15 | 48080.244 | 431805 | 106954023 | 0.000031417949 | 0.007781929381 |
| 16 | 10871.093 | 138862 | 51288997 | 0.000010103541 | 0.003731765683 |

| Centre | Full frequency value tail V | Full derivative tail W | Surface value roundoff | Surface derivative roundoff | Point interpolation | Point node roundoff |
|---|---|---|---|---|---|---|
| 11 | 0.000000000047 | 0.000000000946 | 0.000000536154 | 0.000104202759 | 0.000120462604 | 0.000000018889 |
| 12 | 0.000000000062 | 0.000000001284 | 0.000000769656 | 0.000155800219 | 0.000163265845 | 0.000000027202 |
| 13 | 0.000000000084 | 0.000000001812 | 0.000001077856 | 0.000226880013 | 0.000216665301 | 0.000000038214 |
| 14 | 0.000000000113 | 0.000000002553 | 0.000001573623 | 0.000343907358 | 0.000299483555 | 0.000000055884 |
| 15 | 0.000000000685 | 0.000000015554 | 0.000007923402 | 0.001464312571 | 0.002144208112 | 0.000000421726 |
| 16 | 0.000000000186 | 0.000000004487 | 0.000002810985 | 0.000659526636 | 0.000487008999 | 0.000000100311 |

The first five-family source class has alpha=.750001,D=.196,Dc=.09;
centre15 alone has alpha=.700001,D=.235,Dc=.128. Its larger coefficient
budget is charged with that separately validated geometry. Every family
uses its own bound in the physical G,T formula, with both continuous tails
and both arithmetic allowances retained. No cancelled term or sampled
maximum is used to reduce any entry.

GRAPH_CONSISTENCY_048.json checks all42 actual source graphs against the
declared parameter substitutions. It does not import bounds across changed
coefficients. RUNTIME_OBSERVATION_051.json records reported runtime metadata
only; it is explicitly not compiler, library or hardware conformance proof.
