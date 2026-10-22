"""Read-only, local Pharos status viewer. No models, assignments or restarts."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import json
import os
from pathlib import Path
import re
import shutil
import signal
import sqlite3
import subprocess
import sys
import time
import unicodedata
import urllib.request
from zoneinfo import ZoneInfo

ROOT = Path('/home/ddd/src/Pharos')
SPECS = [('三维', 'cb-uniqueness-20261010t153933z'), ('二维', 'sff2d-connected')]
ANSI = re.compile(r'\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)|\x1b\[[0-?]*[ -/]*[@-~]|\x1b[@-_]')
CONTROL = re.compile(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]')


def clean(text):
    text = CONTROL.sub('', ANSI.sub('', str(text)))
    text = re.sub(r'\bsk-[A-Za-z0-9_-]{12,}', '[redacted]', text)
    text = re.sub(r'(?i)(Bearer\s+)[A-Za-z0-9._-]{15,}', r'\1[redacted]', text)
    return text


def clip(text, width):
    text = clean(text).replace('\r', ' ').replace('\n', ' ')
    result, used = [], 0
    for c in text:
        size = 0 if unicodedata.combining(c) else (2 if unicodedata.east_asian_width(c) in 'WF' else 1)
        if used + size > max(0, width - 2):
            return ''.join(result) + '..'
        result.append(c)
        used += size
    return ''.join(result)


def pad(text, width):
    text = clip(text, width)
    used = sum(0 if unicodedata.combining(c) else (2 if unicodedata.east_asian_width(c) in 'WF' else 1) for c in text)
    return text + ' ' * max(0, width - used)


def read_json(path):
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def mtime(path):
    try:
        return path.stat().st_mtime
    except OSError:
        return None


def bounded_text(path, size=16000, head=False):
    try:
        with path.open('rb') as f:
            if not head:
                f.seek(max(0, os.fstat(f.fileno()).st_size - size))
            return clean(f.read(size).decode('utf-8', errors='replace'))
    except OSError:
        return ''


def newest(directory, pattern='*'):
    try:
        return max((p for p in directory.glob(pattern) if p.is_file()), key=lambda p: mtime(p) or 0, default=None)
    except OSError:
        return None


def session_activity(home):
    """Metadata only: never read conversation content or authentication."""
    best = mtime(home / 'history.jsonl')
    try:
        for day in sorted((home / 'sessions').glob('*/*/*'), reverse=True):
            stamps = [mtime(p) for p in day.iterdir() if p.is_file()]
            stamps = [s for s in stamps if s is not None]
            if stamps:
                best = max([best or 0, *stamps])
                break
    except OSError:
        pass
    return best


def run(args):
    try:
        p = subprocess.run(args, capture_output=True, text=True, timeout=2)
        return p.returncode, clean(p.stdout)
    except (OSError, subprocess.TimeoutExpired):
        return -1, ''


def proc_snapshot(projects):
    """Count model homes once; exclude zombies, shell commands and unrelated PIDs."""
    records = {}
    try:
        candidates = list(Path('/proc').iterdir())
    except OSError:
        return records
    for p in candidates:
        if not p.name.isdigit():
            continue
        try:
            cwd = (p / 'cwd').resolve(strict=True)
            if not any(cwd == project or project in cwd.parents for project in projects):
                continue
            state = (p / 'stat').read_text().rsplit(')', 1)[1].strip().split()[0]
            if state in ('Z', 'X'):
                continue
            argv = [s.decode(errors='replace') for s in (p / 'cmdline').read_bytes().split(b'\0') if s]
            if not argv:
                continue
            is_model = Path(argv[0]).name in ('codex', 'codex.exe') or any(
                arg.endswith('/codex.js') for arg in argv[:3])
            records[int(p.name)] = {'cwd': str(cwd), 'argv': argv, 'model': is_model}
        except (OSError, ValueError, IndexError):
            pass
    return records


def model_homes(records, project, lane):
    homes = {}
    for pid, rec in records.items():
        if not rec['model']:
            continue
        try:
            parts = Path(rec['cwd']).relative_to(project).parts
        except ValueError:
            continue
        if len(parts) >= 2 and parts[0] == lane:
            homes.setdefault(parts[1], []).append(pid)
    return homes


def owned_worker_loop(records, pid, worker):
    rec = records.get(pid)
    if not rec:
        return False
    args = rec['argv']
    return 'pharos.execution' in args and str(worker) in args


def main_state(pane, exists):
    if not exists:
        return '会话停止'
    footer = ' '.join(pane.splitlines()[-14:]).lower()
    if 'goal paused' in footer:
        return '已暂停'
    if 'goal stalled' in footer:
        return 'Goal停滞'
    if any(x in footer for x in ('goal completed', 'goal achieved', 'goal complete')):
        return 'Goal已返回*'
    if 'pursuing goal' in footer:
        return '持续Goal'
    if 'our systems are thinking a bit more' in '\n'.join(pane.splitlines()[-24:]).lower():
        return '等待模型响应'
    if re.search(r"(?:you.ve hit your usage limit|usage limit reached|rate limit exceeded)", footer):
        return '额度受限'
    if re.search(r'(?:working|thinking)\s*\(', footer):
        return '处理中'
    return '会话在/待确认'


def shell_activity(command):
    command = ' '.join(command.split())
    if re.search(r'\b(?:curl|wget)\b', command):
        return '获取文献/来源原件'
    if 'pharos assign' in command or 'pharos start' in command:
        return '配置/启动证明工人'
    if 'pharos sub' in command:
        return '配置/启动研究助手'
    if 'git ' in command and ' show ' in command:
        return '核对固定提交的历史原件'
    if re.search(r'\b(?:cat|sed|tail|head|rg)\b', command):
        return '阅读/核对材料：' + clip(command, 90)
    if re.search(r'\b(?:ps|stat|ls|pharos status)\b', command):
        return '检查任务/进程状态'
    return '执行项目工具：' + clip(command, 90)


def pane_activity(pane):
    if main_state(pane, True) == '等待模型响应':
        return '模型服务响应较慢，继续等待；无需选择其他模型'
    lines = pane.splitlines()
    for i in range(len(lines) - 1, -1, -1):
        match = re.match(r'^\s*[•◦]\s+(.+)', lines[i])
        if not match:
            continue
        value = match.group(1).strip()
        if re.match(r'(?:Working|Thinking|Waiting|Searching the web)\s*\(', value):
            continue
        if value.startswith('Ran '):
            return shell_activity(value[4:])
        if value.startswith('Called'):
            function = re.search(r'pharos\.[a-z_]+', ' '.join(lines[i:i+3]))
            return '调用工具 ' + (function.group() if function else value[6:])
        if value.startswith('Searched the web for '):
            return '文献检索：' + value[21:]
        if value.startswith('Searching the web'):
            return '检索文献'
        if value.startswith('Explored'):
            following = ' '.join(s.strip(' └│') for s in lines[i+1:i+3])
            return '阅读/浏览：' + following
        if value.startswith('Edited '):
            return '更新公开研究记录：' + value[7:]
        if value.startswith('Added '):
            return '新增研究记录：' + value[6:]
        return value
    return '暂无可提取的公开活动；可进入main会话查看'


def log_activity(text):
    """Read section markers, never display a thinking/reasoning body."""
    lines = text.splitlines()
    for i in range(len(lines) - 1, -1, -1):
        value = lines[i].strip()
        if value == 'thinking' or value.startswith('reasoning'):
            return '推理中（日志更新）'
        if value == 'exec':
            return shell_activity(lines[i+1] if i+1 < len(lines) else '')
        if value == 'codex':
            return '输出进度/报告'
        if value.startswith('web search'):
            return '检索/阅读文献'
        if value.startswith('tool '):
            function = re.search(r'pharos\.[a-z_]+', value)
            return '调用工具 ' + (function.group() if function else '')
        if value == 'tokens used':
            return '本次调用已返回（不等于数学验证完成）'
    return '日志有记录；最近动作未解析'


def task_title(text):
    lines = text.splitlines()
    for line in lines:
        if re.match(r'^#{1,3}\s+', line):
            title = re.sub(r'^#+\s*', '', line).strip()
            if title.lower() not in ('task', '任务'):
                return title
    for line in lines:
        match = re.match(r'\s*(?:独立有界问题|具体问题|Question|任务|目标)\s*[:：]\s*(.+)', line)
        if match:
            return match.group(1)
    return next((x.strip() for x in lines if x.strip() and not x.startswith('#')), '尚未分配任务')


def helper_task(log):
    head = bounded_text(log, 12000, head=True) if log else ''
    prompt = head.split('\nuser\n', 1)[-1] if '\nuser\n' in head else ''
    prompt = re.split(r'\n(?:warning:|codex|exec|thinking|mcp:)', prompt, maxsplit=1)[0]
    return task_title(prompt) if prompt else '任务见该助手公开日志'


def worker_state(loop_live, model_live, assigned, task_stamp, recorded):
    if loop_live:
        return '运行'
    if model_live:
        return '模型仍在/循环停止'
    if not assigned:
        return '未运行'
    started = recorded.get('round_started_at') or 0
    if started < task_stamp - 1:
        return '待启动'
    return {'max_rounds': '轮次上限/已返回', 'stopped': '已停止', 'terminated': '已终止',
            'deadline': '截止退出', 'error': '错误退出', 'idle': '本轮已返回'}.get(
                recorded.get('state'), '进程停止/记录未更新')


def health(project, port):
    if not isinstance(port, int):
        return {'state': '未配置', 'busy': False}
    try:
        with urllib.request.urlopen(f'http://127.0.0.1:{port}/health', timeout=0.8) as r:
            data = json.loads(r.read(65536))
        pf = ROOT / 'runtime/run' / f'verify-{project}.pid'
        expected = int(pf.read_text().strip())
        return {'state': '正常' if data.get('pid') == expected else '端口归属异常', 'port': port}
    except (OSError, ValueError, TypeError):
        return {'state': '不可达', 'port': port}


def goal_timing(project, now, model_live, state):
    """Read native Goal counters only; never read objectives or conversations.

    Each project's main home owns its native Goal counters. Sum the persisted
    counters across its recorded Goals, then extrapolate only the current
    running Goal from its last native update. Historical/paused Goals stay fixed.
    """
    unavailable = {'available': False, 'total_seconds': None, 'current_seconds': None,
                   'basis': 'native_main_goal_counters', 'recorded_goal_count': 0}
    db = project / '.codex-home/goals_1.sqlite'
    if not db.is_file():
        return unavailable
    try:
        with sqlite3.connect(db.resolve().as_uri() + '?mode=ro', uri=True, timeout=0.2) as con:
            rows = con.execute(
                'SELECT status,time_used_seconds,created_at_ms,updated_at_ms '
                'FROM thread_goals ORDER BY created_at_ms DESC,updated_at_ms DESC').fetchall()
        if not rows:
            return unavailable
        values = [max(0, int(row[1])) for row in rows]
        status, _, created, updated = rows[0]
        extra = 0
        if status == 'active' and model_live and state in ('持续Goal', '处理中', '等待模型响应'):
            # Native updates persist completed intervals. Advance the ongoing
            # interval only while this project's actual main model is alive.
            extra = min(max(0, now - float(updated) / 1000),
                        max(0, now - float(created) / 1000 - values[0]))
        return {'available': True, 'total_seconds': int(sum(values) + extra),
                'current_seconds': int(values[0] + extra),
                'recorded_seconds': sum(values), 'live_estimate_seconds': int(extra),
                'current_status': status, 'recorded_goal_count': len(rows),
                'basis': 'native_main_goal_counters', 'updated_at_ms': updated}
    except (OSError, sqlite3.Error, ValueError, TypeError, OverflowError):
        return unavailable


def duration(seconds):
    if seconds is None:
        return '未记录'
    seconds = max(0, int(seconds))
    days, seconds = divmod(seconds, 86400)
    hours, seconds = divmod(seconds, 3600)
    minutes, seconds = divmod(seconds, 60)
    clock = f'{hours:02d}:{minutes:02d}:{seconds:02d}'
    return f'{days}d {clock}' if days else clock


def collect(root=ROOT):
    now = time.time()
    projects = [root / 'runtime/projects' / name for _, name in SPECS]
    processes = proc_snapshot(projects)
    _, sessions_text = run(['tmux', 'list-sessions', '-F', '#{session_name}'])
    sessions = set(sessions_text.splitlines())
    result = {'checked_at': datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(timespec='seconds'),
              'now': now, 'projects': [], 'read_only': True}
    with ThreadPoolExecutor(max_workers=2) as pool:
        requests = {}
        for p in projects:
            meta = read_json(p / 'project.json')
            requests[p.name] = pool.submit(health, p.name, meta.get('verify_port'))
        for (dimension, name), p in zip(SPECS, projects):
            meta = read_json(p / 'project.json')
            launch = read_json(p / 'LAUNCH_20261021.json')
            try:
                since = datetime.fromisoformat(launch['configured_at_utc']).timestamp()
            except (KeyError, ValueError, TypeError):
                since = now - 86400
            session = 'pharos-v3-' + str(meta.get('tag') or name)
            exists = session in sessions
            _, pane = run(['tmux', 'capture-pane', '-p', '-J', '-t', session, '-S', '-180']) if exists else (1, '')
            main_status = main_state(pane, exists)
            main_model_live = any(rec['model'] and Path(rec['cwd']) == p for rec in processes.values())
            timing = goal_timing(p, now, exists and main_model_live, main_status)
            helpers_live = model_homes(processes, p, 'subagents')
            workers_models = model_homes(processes, p, 'workers')
            helpers = []
            for s in (p / 'subagents').glob('sub*'):
                if not s.is_dir():
                    continue
                log = newest(s / 'logs', '*.log')
                stamp = mtime(log) if log else None
                live = s.name in helpers_live
                if not live and (stamp is None or stamp < since):
                    continue
                tail = bounded_text(log) if log else ''
                returned = bool(re.search(r'(?m)^tokens used\s*$', tail))
                helpers.append({'name': s.name, 'alive': live, 'state': '运行' if live else ('已返回' if returned else '进程结束*'),
                                'pids': helpers_live.get(s.name, []), 'last_activity': stamp,
                                'task': helper_task(log), 'activity': log_activity(tail)})
            helpers.sort(key=lambda x: (x['alive'], x['last_activity'] or 0), reverse=True)
            workers = []
            for w in (p / 'workers').iterdir() if (p / 'workers').is_dir() else []:
                if not w.is_dir():
                    continue
                st = read_json(w / '.status.json')
                try:
                    pid = int((w / '.pid').read_text().strip())
                except (OSError, ValueError):
                    pid = None
                loop_live = owned_worker_loop(processes, pid, w)
                model_live = w.name in workers_models
                log = newest(w / 'logs', 'round_*.log')
                task_stamp = mtime(w / 'TASK.md') or 0
                task = task_title(bounded_text(w / 'TASK.md', 8000, head=True))
                assigned = task_stamp >= since and 'unassigned' not in task.lower()
                state = worker_state(loop_live, model_live, assigned, task_stamp, st)
                workers.append({'name': w.name, 'alive': loop_live or model_live, 'loop_alive': loop_live,
                                'state': state, 'recorded_state': st.get('state'), 'round': st.get('round', 0),
                                'pid': pid, 'last_activity': mtime(log) if log else None,
                                'task': task, 'assigned_this_launch': assigned,
                                'activity': log_activity(bounded_text(log)) if log else '尚无轮次日志'})
            workers.sort(key=lambda x: (x['alive'], x['assigned_this_launch'], x['last_activity'] or 0), reverse=True)
            verifier_models = any(rec['model'] and (Path(rec['cwd']) == p/'verifier' or p/'verifier' in Path(rec['cwd']).parents)
                                  for rec in processes.values())
            service = requests[name].result()
            service['busy'] = verifier_models
            result['projects'].append({'dimension': dimension, 'name': name, 'model': meta.get('model', '?'),
                'timing': timing,
                'main': {'session': session, 'alive': exists, 'state': main_status,
                         'last_activity': session_activity(p / '.codex-home'), 'activity': pane_activity(pane)},
                'helpers': helpers, 'workers': workers, 'verifier': service,
                'error': None if meta else '项目配置缺失或正在写入，请等下次刷新'})
    return result


def ago(stamp, now):
    if not stamp:
        return '无记录'
    seconds = max(0, int(now - stamp))
    if seconds < 60:
        return f'{seconds}秒前'
    if seconds < 3600:
        return f'{seconds//60}分前'
    return f'{seconds//3600}时前'


def render(data, interval, width=110, height=40):
    width = max(40, width)
    compact = height < 35
    lines = [f"Pharos 实时状态 | {data['checked_at']} 香港 | 每{interval:g}秒刷新",
             'Ctrl+C 退出查看，研究继续后台运行。以下是进程与公开日志状态。']
    if not compact:
        lines.append('')
    lines.append(pad('项目', 8) + pad('main', 16) + pad('累计研究', 16)
                 + pad('助手运行', 10) + pad('工人运行', 10) + '验证服务')
    for p in data['projects']:
        helpers = sum(x['alive'] for x in p['helpers'])
        workers = sum(x['alive'] for x in p['workers'])
        service = p['verifier']['state'] + ('/验证中' if p['verifier']['busy'] else '/空闲')
        timing = p.get('timing', {})
        lines.append(pad(p['dimension'], 8) + pad(p['main']['state'], 16)
                     + pad(duration(timing.get('total_seconds')), 16) + pad(str(helpers), 10)
                     + pad(f"{workers}/{len(p['workers'])}", 10) + service)
    for p in data['projects']:
        main = p['main']
        if not compact:
            lines.append('')
        current_time = duration(p.get('timing', {}).get('current_seconds'))
        lines += [f"[{p['dimension']}] {p['name']} | 当前Goal {current_time}",
                  f"  main | {main['state']} | {ago(main['last_activity'], data['now'])}有记录 | {main['activity']}"]
        live = [x for x in p['helpers'] if x['alive']]
        show = live + ([] if compact else [x for x in p['helpers'] if not x['alive']][:1])
        for h in show:
            lines.append(f"  助手 {h['name']} | {h['state']} | {ago(h['last_activity'], data['now'])} | {h['task']}")
            if h['alive'] and not compact:
                lines.append('    最近：' + h['activity'])
        if not show and not compact:
            lines.append('  助手：当前无运行进程')
        active = [x for x in p['workers'] if x['alive']]
        finished = [x for x in p['workers'] if not x['alive'] and x['assigned_this_launch']]
        active += finished[:1] if compact and not active and not live else ([] if compact else finished)
        for w in active:
            lines.append(f"  工人 {w['name']} | {w['state']} | 第{w['round']}轮 | {w['task']}")
            if w['alive'] and not compact:
                lines.append(f"    {ago(w['last_activity'], data['now'])}有记录 | {w['activity']}")
        if not active and not compact:
            lines.append(f"  证明工人：0运行 / {len(p['workers'])}登记；当前尚未启动")
        elif not compact:
            idle = sum(not x['alive'] for x in p['workers'])
            lines.append(f'  未运行工人：{idle}；旧状态文件不作为当前存活证据')
        if main['last_activity'] and data['now'] - main['last_activity'] > 1800 and main['alive']:
            lines.append('  提示：main超过30分钟无新记录，可检查其会话；可能在等待或长时间推理。')
        if p['error']:
            lines.append('  注意：' + p['error'])
    if not compact:
        lines.append('')
    lines.append('时:分:秒，d=天；累计含本项目旧Goal，不叠加并行角色。')
    lines.append('* 会话停止/助手返回不表示原题已解决；完成以完整证明和独立验证报告为准。')
    if not compact and len(lines) >= height:
        return render(data, interval, width, min(34, height))
    return '\n'.join(clip(line, width) for line in lines)


def main():
    parser = argparse.ArgumentParser(description='二维/三维 Pharos 只读实时状态查看；不调用模型、不修改研究。')
    parser.add_argument('--once', action='store_true', help='只显示一次')
    parser.add_argument('--interval', type=float, default=5, help='刷新间隔秒数，默认5，至少2')
    parser.add_argument('--json', action='store_true', help='输出一次JSON，供诊断使用')
    parser.add_argument('--no-clear', action='store_true', help='按次追加输出，兼容不支持清屏的终端')
    args = parser.parse_args()
    if args.interval < 2:
        parser.error('--interval 至少为2秒')
    interactive = sys.stdout.isatty() and not args.no_clear and not args.once and not args.json
    if interactive:
        print('\x1b[?1049h\x1b[?25l', end='', flush=True)
    def stop(_signum, _frame):
        raise KeyboardInterrupt
    signal.signal(signal.SIGTERM, stop)
    try:
        while True:
            started = time.monotonic()
            try:
                data = collect()
                terminal = shutil.get_terminal_size(fallback=(110, 40))
                output = json.dumps(data, ensure_ascii=False, indent=2) if args.json else render(
                    data, args.interval, terminal.columns, terminal.lines)
            except (OSError, ValueError, RuntimeError) as exc:
                if args.once or args.json:
                    print('状态读取失败：' + clean(exc), file=sys.stderr)
                    return 1
                output = '状态读取失败，将继续刷新：' + clean(exc)
            if interactive:
                print('\x1b[H\x1b[2J', end='')
            print(output, flush=True)
            if args.once or args.json:
                return 0
            time.sleep(max(0.2, args.interval - (time.monotonic() - started)))
    except KeyboardInterrupt:
        return 0
    finally:
        if interactive:
            print('\x1b[?25h\x1b[?1049l', end='', flush=True)


if __name__ == '__main__':
    raise SystemExit(main())
