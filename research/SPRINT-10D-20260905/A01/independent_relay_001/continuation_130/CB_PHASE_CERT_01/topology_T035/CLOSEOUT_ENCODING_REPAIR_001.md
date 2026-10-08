# Closeout-only encoding repair

The first build_closeout_records.py returned exit1 with a GBK UnicodeDecodeError while reading a UTF-8 normal-close receipt. It failed before writing its output records. Its source/request/actual return remain immutable. This is a metadata read error, not a mathematical computation or rejection.

The separately saved v2 changes only Path.read_text calls to explicit encoding='utf-8'. No source mathematics, frozen packet, numerical return or role receipt is changed. No installation, config or locale change is performed.
