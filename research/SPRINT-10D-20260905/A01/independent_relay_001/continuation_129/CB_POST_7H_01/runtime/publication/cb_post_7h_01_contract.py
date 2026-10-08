"""Private CB-POST-7H-01 guard helpers. Importing this file performs no I/O."""

from pathlib import Path

from datetime import datetime

import json, re



BASE = 'b745d6a2764287594f39b27269f88a81f9a5359c'

STAGE = 'continuation_129/CB_POST_7H_01'



def approval_guard(p, home, expected=None):

    ready_raw = (home/'FINAL_SCOPE_READY.json').read_bytes()

    approval_raw = (home/'ROOT_APPROVAL_PIN.json').read_bytes()

    approval = json.loads(approval_raw)

    p.need(approval.get('schema') == 'cb-post-7h-01-root-approval-pin-v1'

           and approval.get('status') == 'APPROVED_FOR_EXACT_ARCHIVE'

           and approval.get('reviewed_by') == 'root_adjudicator',

           'Missing explicit root approval of exact final scope')

    p.need(approval.get('baseline') == BASE and approval.get('stage') == STAGE

           and approval.get('final_scope_ready_sha256') == p.sha(ready_raw),

           'Root approval pin does not bind these exact final sources/documents')

    p.need(approval.get('source_privacy_reviewed') is True

           and approval.get('complete_evidence_and_failure_history_reviewed') is True

           and approval.get('minimal_historical_dependencies_reviewed') is True,

           'Root final source/privacy/dependency review is incomplete')

    digest = p.sha(approval_raw)

    if expected is not None:

        p.need(digest == expected, 'Root approval pin changed after curation')

    return digest



def privacy_guard(p, file, raw):

    low = file.name.lower()

    p.need(file.suffix.lower() not in {'.jsonl', '.toml', '.ini', '.env', '.bin'}

           and not low.startswith(('root_control', 'config.', 'config_', 'settings.', 'http_'))

           and low not in {'config', 'auth.json', 'accounts.json', 'credentials.json',

                           'remote_snapshot.json', 'snapshot.json', 'local_status.z'},

           'Private configuration/transcript/root-control source is excluded: '+str(file))

    p.need(not re.search(rb'"(?:account_id|chatgpt_account_id|access_token|refresh_token|api_key|authorization|reasoning_content|chain_of_thought|model_reasoning)"\s*:', raw, re.I),

           'Private account, credential, or model reasoning field: '+str(file))



def whitespace_guard(p, home, rec, allow):

    """Validate only root's exact current diagnostic adjudication; never issue one."""

    p.need(rec['policy_exit'] == 0, 'Unchanged cumulative policy did not pass')

    if rec['diff_exit'] == 0:

        return

    white = p.load(home/'WHITESPACE_RECEIPT.json')

    p.need(white.get('schema') == 'cb-post-7h-01-whitespace-adjudication-v1'

           and white.get('reviewed_by') == 'root_adjudicator'

           and white.get('head') == rec['head']

           and white.get('decision') == 'PRESERVE_EXACT_FROZEN_WHITESPACE'

           and white.get('reason')

           and white.get('other_diagnostic_count') == 0

           and white.get('actual_diff_exit') == rec['diff_exit']

           and white.get('actual_policy_exit') == 0,

           'Actual CB-POST-7H-01 diagnostics require a new exact root adjudication')

    operation = Path(rec['operation_dir']).resolve()

    p.need(operation.is_relative_to(home.resolve()), 'Diagnostic receipt outside current private home')

    stdout = (operation/'DIFF_CHECK.stdout.txt').read_bytes()

    stderr = (operation/'DIFF_CHECK.stderr.txt').read_bytes()

    p.need(not stderr and p.sha(stdout) == white.get('diff_stdout_sha256')

           and p.sha(stderr) == white.get('diff_stderr_sha256'),

           'Whitespace adjudication does not pin actual current diagnostics')

    by_path = {row['path']: row for row in allow['files']}

    parsed = []

    previous_kind = None

    # Git diagnoses LF-delimited source lines. Frozen comparison evidence may

    # contain CRCRLF; str.splitlines() would invent blank diagnostics. Preserve

    # all context CR bytes and remove only one output terminator CR.

    lines = stdout.decode('utf-8').split('\n')

    p.need(lines[-1] == '', 'Current diff output missing its final LF')

    for raw_line in lines[:-1]:

        line = raw_line.removesuffix('\r')

        match = re.fullmatch(r'(.+):(\d+): (new blank line at EOF|trailing whitespace)\.', line)

        if match:

            path, number, kind = match.groups()

            p.need(path in by_path, 'Whitespace diagnostic outside current archive')

            parsed.append({'path': path, 'line': int(number), 'kind': kind,

                           'archive_sha256': by_path[path]['sha256']})

            previous_kind = kind

        else:

            p.need(previous_kind == 'trailing whitespace' and line.startswith('+'),

                   'Unrecognized current diff diagnostic; root must inspect')

            previous_kind = None

    p.need(parsed and white.get('rows') == parsed

           and white.get('diagnostic_count') == len(parsed),

           'Root adjudication does not enumerate every exact current diagnostic')

