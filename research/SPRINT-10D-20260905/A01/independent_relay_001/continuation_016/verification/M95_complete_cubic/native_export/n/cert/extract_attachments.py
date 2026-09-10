from pathlib import Path
import hashlib
import json

base = Path(__file__).resolve().parent
packet = base.parent / 'prompt.md'
raw = packet.read_bytes()
prefixes = {
    'certify_blocks.py': 'a2be3d3d92ab4ca24a957beed23229958e3d090ffbd5db90b33a8f578d32d4ae',
    '01_block_02_certificate.json': '9046ea6418d53377758682e1db39c8c20ceb012434b9720c3ea5e07074ccb33f',
    '02_block_13_certificate.json': '64359658bb7667cc8199a710a0a17486428c506a7c3ca289b1bc3c5032c3480f',
    '03_block_24_certificate.json': 'da0b1bf9a9e751b33517676ba72e05619fbc86821ed1513c995f2556db06c4cf',
    '04_block_35_certificate.json': '1507eeff0e1368dad6e9e6076d57062c63677104129f457d196c30aa62cc489d',
}
receipts = []
for name, expected in prefixes.items():
    marker = ('# Complete accompanying file: ' + name).encode()
    p = raw.index(marker)
    fence = raw.index(b'```', p + len(marker))
    start = raw.index(b'\n', fence) + 1
    end = raw.index(b'\n```', start)
    body = raw[start:end]
    # Markdown transport adds a blank line before its closing fence. Select
    # only an endpoint-newline representation matching the supplied digest.
    variants = [body, body + b'\n', body.rstrip(b'\r\n') + b'\n',
                body.rstrip(b'\r\n') + b'\r\n',
                body.replace(b'\r\n', b'\n'),
                body.replace(b'\r\n', b'\n').rstrip(b'\r\n') + b'\n']
    matches = [v for v in variants if hashlib.sha256(v).hexdigest() == expected]
    if not matches:
        raise ValueError((name, [(len(v), hashlib.sha256(v).hexdigest()) for v in variants]))
    data = matches[0]
    if name.endswith('.py'):
        dest = base / 'root/results/relay001/continuation_016_quadratic_continue' / name
        assert len(data) == 8671
    else:
        dest = base / 'submitted' / name
        json.loads(data)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    receipts.append({'attachment': name, 'packet_content_start_byte': start,
                     'packet_fence_preceding_newline_byte': end,
                     'saved_path': str(dest.relative_to(base)), 'bytes': len(data),
                     'sha256': hashlib.sha256(data).hexdigest(),
                     'matches_packet_claimed_digest': True})
(base / 'root/logs/relay001/continuation_016_quadratic_continue').mkdir(parents=True, exist_ok=True)
(base / 'extraction_receipt.json').write_text(json.dumps({
    'source': 'current submitted prompt.md only', 'packet_sha256': hashlib.sha256(raw).hexdigest(),
    'scope': 'Attachment extraction only; mathematical proof not parsed into statements by code.',
    'attachments': receipts}, indent=2) + '\n', encoding='utf-8')
print(json.dumps(receipts, indent=2))
