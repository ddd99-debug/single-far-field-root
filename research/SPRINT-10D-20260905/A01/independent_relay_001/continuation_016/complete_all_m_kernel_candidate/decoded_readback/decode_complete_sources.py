"""Decode complete M105 source bytes, never execute a mathematical program.

Usage: python -X utf8 -B decode_complete_sources.py request.json SOURCE_BYTES.json out
Readable mathematics and arithmetic code are exact spans of request text.
Only full numerical-report/explicit mechanical-history bytes may be compressed.
"""
from pathlib import Path, PurePosixPath
import base64, hashlib, json, sys, zlib

def sha(b):
    return hashlib.sha256(b).hexdigest()

def scalar_leaves(value):
    if isinstance(value, dict):
        return sum(scalar_leaves(x) for x in value.values())
    if isinstance(value, list):
        return sum(scalar_leaves(x) for x in value)
    return 1

def restore_readable(text, entry):
    assert '\r' not in text
    raw = text.encode('utf8')
    assert sha(raw) == entry['normalized_utf8_sha256']
    assert len(raw) == entry['normalized_utf8_bytes']
    indices = entry['original_crlf_newline_indices']
    assert indices == sorted(set(indices))
    parts = text.split('\n')
    assert all(type(i) is int and 0 <= i < len(parts)-1 for i in indices)
    crlf = set(indices)
    restored = ''.join(part + (('\r\n' if i in crlf else '\n')
                              if i < len(parts)-1 else '')
                       for i, part in enumerate(parts)).encode('utf8')
    assert type(entry['original_utf8_bom']) is bool
    return (b'\xef\xbb\xbf' if entry['original_utf8_bom'] else b'') + restored

def decode(request, archive):
    assert archive['format'] == 'M105_COMPLETE_READABLE_SOURCES_AND_RAW_REPORT_BYTES_V1'
    assert set(request) == {'statement','proof'}
    assert all(type(request[k]) is str for k in request)
    prefix = request['proof'][:archive['proof_prefix_characters']]
    assert sha(prefix.encode('utf8')) == archive['proof_prefix_utf8_sha256']
    restored = {}
    rows = []
    for entry in archive['sources']:
        identity = entry['id']
        assert identity not in restored
        encoding = entry['encoding']
        if encoding == 'complete_readable_text_span':
            field = entry['request_field']
            assert field in ('statement','proof')
            start, end = entry['start_character'], entry['end_character_exclusive']
            assert type(start) is int and type(end) is int
            assert 0 <= start <= end <= len(request[field])
            if field == 'proof':
                assert end <= archive['proof_prefix_characters']
            data = restore_readable(request[field][start:end], entry)
        elif encoding == 'complete_raw_report_zlib_base64':
            assert entry['content_class'] in ('complete_numeric_report',
                                             'explicit_mechanical_history')
            packed = base64.b64decode(entry['payload_base64'], validate=True)
            assert len(packed) == entry['compressed_bytes']
            assert sha(packed) == entry['compressed_sha256']
            stream = zlib.decompressobj()
            data = stream.decompress(packed, entry['bytes']+1)
            assert len(data) <= entry['bytes'] and not stream.unconsumed_tail
            data += stream.flush()
            assert stream.eof and not stream.unused_data and not stream.unconsumed_tail
        elif encoding == 'exact_identical_source_bytes':
            assert entry['same_as_id'] in restored
            data = restored[entry['same_as_id']]
        else:
            raise AssertionError('Unknown source representation: '+encoding)
        assert len(data) == entry['bytes'] and sha(data) == entry['sha256']
        restored[identity] = data
        row = {'id':identity, 'bytes':len(data), 'sha256':sha(data),
               'restore_path':entry['restore_path'], 'encoding':encoding}
        if entry.get('json_complete_value'):
            value = json.loads(data)
            row['complete_json_scalar_leaves'] = scalar_leaves(value)
            row['complete_json_value_type'] = type(value).__name__
        rows.append(row)
    return restored, rows

def main():
    assert len(sys.argv) == 4
    request = json.loads(Path(sys.argv[1]).read_bytes())
    archive = json.loads(Path(sys.argv[2]).read_bytes())
    output = Path(sys.argv[3]).resolve()
    assert not output.exists(), 'Use a fresh isolated output directory'
    restored, rows = decode(request, archive)
    output.mkdir(parents=True)
    used = set()
    for entry in archive['sources']:
        relative = PurePosixPath(entry['restore_path'])
        assert not relative.is_absolute() and '..' not in relative.parts
        assert '\\' not in entry['restore_path'] and ':' not in entry['restore_path']
        target = (output / relative).resolve()
        assert target.is_relative_to(output) and target not in used
        used.add(target)
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open('xb') as handle:
            handle.write(restored[entry['id']])
        assert target.read_bytes() == restored[entry['id']]
    receipt = {'status':'COMPLETE_BYTE_RESTORATION_ONLY', 'sources':rows,
               'mathematical_program_executed':False,
               'scope':'Every byte and complete JSON restored. This is not an analytic proof, numerical check, fresh verdict, QTAIL conclusion or original-problem solution.'}
    with (output/'RESTORATION_RECEIPT.json').open('xb') as handle:
        handle.write((json.dumps(receipt,ensure_ascii=False,indent=2)+'\n').encode())
    print(json.dumps({'status':receipt['status'],'sources':len(rows),
                      'complete_json_scalar_leaves':sum(x.get('complete_json_scalar_leaves',0) for x in rows)},indent=2))

if __name__ == '__main__':
    main()
