from pathlib import Path
A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_155/activations/20261020T201109Z')
s=Path('G:/c154_bind_native_review_001.py').read_text(encoding='utf8')
s=s.replace('continuation_154/activations/20261020T180002Z','continuation_155/activations/20261020T201109Z').replace('results/c154','results/c155')
a=s.index(' "accepted_if_correct":[');b=s.index(' "HORIZON_LEAN_VERIFIED":',a)
s=s[:a]+''' "accepted_if_correct":[
   "For actual original K and rho K plane-wave normal density, all harmonic rows satisfy C sqrt(2l+1)(rho b0)^l, with explicit b0 and no assumed W/DC.",
   "Original physical noncollision for every k,d and 0<rho<=rho_new; actual proof also works whenever rho b0<rc. Full-ratio corollary 0<k<=k_new uses the complete unchanged C154 energy theorem.",
   "Explicit full-operator joint dual tests and rigorously bounded infinite inner tail, paying the combined DC estimate in the new declared range; no polynomial-degree complexity bound.",
   "Strict actual Green pairing and pairwise positive distance from the complete shell normal-trace image in either exclusion range, all multiplicities retained."
 ],
 "not_accepted":[
   "Global W/DC or noncollision throughout the remaining curved homothetic parameter region",
   "Coordinator post-freeze uniform cross-chord followthrough and other author research outside the submitted four claims",
   "General nonhomothetic T_QN, general CB, or a new Xi interval or middle arrival",
   "C153 high-frequency theorem, a frequency-independent exact radius, or a general arbitrary-incidence result",
   "Literature/world priority, formal Lean proof, numerical scattering or provider backend attestation"
 ],
''' +s[b:]
p=A/'runtime/bind_c155_native_001.py';assert not p.exists();p.write_text(s,encoding='utf8',newline='\n')
print(p)
