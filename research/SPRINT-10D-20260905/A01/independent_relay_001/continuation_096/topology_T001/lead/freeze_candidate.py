from pathlib import Path
import hashlib, json, datetime

root=Path(__file__).resolve().parents[1]
dest=root/'evidence'/'submission01'
dest.mkdir(parents=True,exist_ok=True)
statement='''# C096 complete scoped candidate: nested shared-wall rigidity and empty physical port intersection

Fix k>0, d∈S² and the unchanged incident field p(x)=exp(ik d·x), coefficient one. Let D1,D2 be nonempty bounded connected open subsets of R³ with smooth one-sided C∞ boundaries and connected own exteriors Gj=R³\\cl(Dj). Let Uj=p+sj be their actual sound-soft total fields: (Δ+k²)Uj=0 throughout Gj, Tr Uj=0 on the complete boundary ∂Dj, sj outgoing, and sj(rθ)=exp(ikr)fj(θ)/(4πr)+O(r^−2).

(T) If D1⊂D2 and ∂D1∩∂D2 contains a nonempty relatively open subset of ∂D1, then equality f1=f2 on all of S² implies D1=D2. C∞ nonanalytic seams and interior resonances are allowed.

(P) Suppose further that D1 is a proper subset of D2 and the two materials coincide near and outside a sphere Σ=∂Bσ crossing material transversely. Suppose the two interior fluid domains Ωj=Bσ\\cl(Dj) and the common exterior fluid domain E=(R³\\cl(Bσ))\\cl(Dj) are connected Lipschitz domains. Let S=Σ\\cl(Dj) be the actual edged fluid port, Wj=∂Ωj\\S and WE=∂E\\S. Let X be the quotient trace space on S of H¹(Ωj) functions zero on Wj; it is the zero-extension H^(1/2) space, with the extra edge integral ∫S|v|²/distS(x,∂S). Define Cj⊂X×X* to be the full weak Helmholtz Cauchy relation with zero real walls Wj, including all zero-Dirichlet eigenmodes. Define Ep⊂X×X* to be the actual affine exterior Cauchy relation with zero WE and incident p plus outgoing remainder, using outward-from-E conormal. Then

    {(v,η): (v,η)∈Ep, (v,−η)∈C1∩C2}=∅.

More precisely the displayed full relation system is equivalent to existence of actual same-data fields; gluing is valid in H¹ including the edge and retains all real wall sources. Thus this emptiness is unchanged by interior resonance, admissible retuning that preserves the hypotheses, or any exact elimination of port variables. The exterior affine forcing is that of the same original p and is not freely chosen.

(G) In this embedded smooth category, connected material and connected exterior imply connected boundary. SC (simply connected material with connected exterior) is exactly the class of interiors of smoothly embedded closed 3-balls and is a proper subclass of CB (connected material and boundary with connected exterior). A tree joining ball nodes and m solid-torus nodes by disjoint positive-radius 1-handles is a genus-m handlebody with π1=F_m, hence CB and SC exactly if m=0.

(F) The explicit finite profile/cylinder family in the proof provides applications of (P) with positive final radius ε: nested central ball-like nodes of radii a<b, the same material cylinder crossing Σ, and either the same remote ball (both SC) or the same remote solid torus (both CB, not SC). The equatorial point of radius (a+b)/2 is a non-diagonal witness. In both cases the full physical port intersection is empty at every admissible fixed positive ε and every k>0.

This is a complete scoped obstruction, not a proof or disproof of the full original CB or SC target. Both original targets remain UNRESOLVED. The first unsupported extension is exact full-plane matching or a general obstruction outside the nested shared-wall class. No worldwide novelty or Lean formalization is asserted.
'''
parts=[root/'authors/TOPOLOGY/PROOF.md',root/'lead/PORT_BRIDGE_PROOF.md',root/'lead/GEOMETRY.md']
proof='# Complete scoped proof — C096 submission 01\n\nThe statement being verified is the complete scoped T/P/G/F statement, not the unresolved original CB/SC problem. The author theorem is reproduced exactly, followed by the lead-owned full physical bridge and explicit finite geometry. Old acceptance labels are not premises.\n\n'
for i,p in enumerate(parts):
    proof+='\n\n---\n\n# Component '+str(i+1)+': '+str(p.relative_to(root)).replace('\\','/')+'\n\n'+p.read_text(encoding='utf-8')
proof+='''

## Source identifiers and primary public links

Hatcher_AT, Algebraic Topology, Theorem1.20 and MV §2.2: https://pi.math.cornell.edu/~hatcher/AT/AT.pdf . Hatcher_3M, Notes on Basic 3-Manifold Topology, §1.1 Theorem1.1: https://pi.math.cornell.edu/~hatcher/3M/3M.pdf . Souza et al., arXiv:1110.5961v1, Lemma2.3: https://arxiv.org/abs/1110.5961 . Garofalo–Lin1986, DOI10.1512/iumj.1986.35.35015, Theorem1.2(i), full original article: https://sites.math.washington.edu/~blwilson/Nodal/garafalolin86.pdf . Behrndt–terElst2015, arXiv:1403.3167, Proposition4.1/Lemma4.2: https://arxiv.org/abs/1403.3167 . Complete used statements, expanded definitions, proofs or applicability checks occur above. The source PDFs, extracted texts, and source-reading record are preserved locally; no unavailable source is a premise.

# Final scoped theorem

## statement
'''+statement+'''
## proof

Component1 proves G and T, including the contact selection, full fluid normal segments, boundary regularity, harmonic lift and weak reflection required by the cited GL86 theorem. Component2 P1–P4 derives the exact energy-space relations and proves their equivalence with actual same-data fields, without discarding hidden modes; P5 applies T to prove P. Component3 supplies the positive-dimension geometry and non-diagonal witness, and G certifies its topology, proving F. None of these implications uses a comparison-domain regularity assumption or a uniform inverse. This proves the entire scoped statement. It does not prove the original unrestricted CB/SC targets.
'''
for name,body in [('STATEMENT.md',statement),('PROOF.md',proof)]:
    (dest/name).write_text(body,encoding='utf-8',newline='\n')
binding={'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'complete scoped T/P/G/F; CB and SC unresolved','files':{},'inputs':{}}
for p in dest.glob('*.md'): binding['files'][p.name]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
for p in parts: binding['inputs'][str(p.relative_to(root)).replace('\\','/')]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
request={'statement':statement,'proof':proof}
(dest/'REQUEST.json').write_text(json.dumps(request,ensure_ascii=False,indent=2),encoding='utf-8',newline='\n')
binding['request_sha256']=hashlib.sha256((dest/'REQUEST.json').read_bytes()).hexdigest()
binding['native_timeout_seconds']=3600
binding['timeout_evidence']='mcp/server.py uses timeout=3600; wrapper has only statement/proof parameters'
(dest/'BINDING.json').write_text(json.dumps(binding,ensure_ascii=False,indent=2),encoding='utf-8',newline='\n')
print(json.dumps(binding,ensure_ascii=False,indent=2))
