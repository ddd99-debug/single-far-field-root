"""One new independent native review of the full T_sph packet, once frozen."""
from pathlib import Path
source=(Path(__file__).resolve().parent/'verify_packet_001.py').read_text(encoding='utf-8')
source=source.replace('_001','_002')
source=source.replace('COORDINATOR_VERIFIER_SLOT_BINDING.json','COORDINATOR_VERIFIER_SLOT_BINDING_002.json')
old='Check only the precise submitted mathematical scope and do not promote it to unrestricted T_sph, N or CB.'
assert source.count(old)==1
source=source.replace(old,'Independently check the complete submitted full T_sph proof, including the unrestricted smooth inner wall, the all-mode two-phase bounds, analytic-curve maximum arguments, center ends, and physical continuation. Prior packet001 acceptance does not cover these new steps. Do not promote T_sph to general N or CB. Do not assume the target must be true or false.')
anchor="    OUT.mkdir(exist_ok=False)"
assert source.count(anchor)==1
source=source.replace(anchor,"    assert (MATH/'review_001/ACTUAL_RESPONSE.json').is_file(), 'Prior review must have actually returned'\n"+anchor)
exec(compile(source,__file__,'exec'))
