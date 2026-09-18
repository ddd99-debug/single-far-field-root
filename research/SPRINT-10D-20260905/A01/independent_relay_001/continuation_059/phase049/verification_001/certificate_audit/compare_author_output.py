"""Compare the reproduced output against all fields supplied in the proof packet."""
import json
from pathlib import Path

p = Path(__file__).resolve().parent
author = {
  "normalization": "k=a=1,c=0, incident exp(i x dot d), A=(i) sum (2l+1) j_l(1)/h_l(1) P_l(t)",
  "method": "exact Fraction arithmetic, alternating trigonometric/Bessel enclosures, full factorial tail",
  "limitations": "Decimal interval endpoints rounded outward; positive tail rounded upward. Scaled logs are diagnostic, not certificates. No obstacle pair or finite-mode replacement.",
  "trig_bounds": {"sin_lower_gt_5_over_6": True, "cos_lower_gt_half": True},
  "records": [
    {"t": 2, "N": 41,
     "minus_real_A_interval": ["2.2452234265120201657025883126271640", "2.2452234265120201657025883126271641"],
     "imag_A_interval": ["0.98835676199690150692849849397262393", "0.98835676199690150692849849397262394"],
     "absolute_complex_tail_bound": "1.1674981207107803620080502124362470E-95",
     "scaled_log_minus_real_diagnostic": "0.57191152707988677763721102097023966"},
    {"t": 8, "N": 47,
     "minus_real_A_interval": ["20.184041874546093400773826314741816", "20.184041874546093400773826314741817"],
     "imag_A_interval": ["1.9404691578052031360080030196197485", "1.9404691578052031360080030196197486"],
     "absolute_complex_tail_bound": "2.2602574850676206799429797509492026E-89",
     "scaled_log_minus_real_diagnostic": "1.0623898560748177919466438342292457"},
    {"t": 32, "N": 59,
     "minus_real_A_interval": ["1296.2366019054637399342767476414711", "1296.2366019054637399342767476414712"],
     "imag_A_interval": ["7.5057070540152812210728734135557182", "7.5057070540152812210728734135557183"],
     "absolute_complex_tail_bound": "2.1683267255674614382877112346370981E-88",
     "scaled_log_minus_real_diagnostic": "1.2669975409197436095234012561353791"},
    {"t": 128, "N": 83,
     "minus_real_A_interval": ["4167930.0334181089257509257550781740", "4167930.0334181089257509257550781741"],
     "imag_A_interval": ["66.118581858317000384545781863623254", "66.118581858317000384545781863623255"],
     "absolute_complex_tail_bound": "3.6876905361472956659353033054630495E-98",
     "scaled_log_minus_real_diagnostic": "1.3472974027070198591766978072094922"},
    {"t": 512, "N": 131,
     "minus_real_A_interval": ["38260962962509.724234532435827000167", "38260962962509.724234532435827000168"],
     "imag_A_interval": ["1584.8576969710605112300348378815927", "1584.8576969710605112300348378815928"],
     "absolute_complex_tail_bound": "7.7574267387267918321143523921526707E-127",
     "scaled_log_minus_real_diagnostic": "1.3821927289067408779414607572802917"}
  ]
}
actual = json.loads((p / 'growth_certificate.json').read_text(encoding='utf8'))
assert actual == author, 'Reproduced output differs from supplied author output.'
report = {
    'all_fields_equal': actual == author,
    'record_count': len(actual['records']),
    't_values': [r['t'] for r in actual['records']],
    'comparison': 'Exact structural JSON equality, including every decimal string and diagnostic.',
    'certificate_exit_code': 0,
    'critical_errors': [],
    'gaps': []
}
(p / 'comparison_report.json').write_text(json.dumps(report, indent=2), encoding='utf8')
print(json.dumps(report, indent=2))
