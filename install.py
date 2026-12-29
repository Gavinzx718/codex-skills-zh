"""Offline Codex skill copier. Python 3.9+. Preview by default. No downloads or shell commands."""
import argparse
import hashlib
import json
import os
import re
import stat
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
def check(value, msg):
    if not value:
        raise ValueError(msg)
def plain(path):
    # Never follow a symlink or Windows junction within the selected trees.
    if not os.path.lexists(path):
        return
    st = path.lstat()
    check(not stat.S_ISLNK(st.st_mode) and not (getattr(st, 'st_file_attributes', 0) & 0x400),
          'Link or junction, stopping / 遇到链接，已停止: ' + str(path))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument('--all', action='store_true', help='Select every folder')
    choice.add_argument('--group', nargs='+', type=int, help='One or more group numbers, e.g. 01 02')
    choice.add_argument('--name', nargs='+', help='Skill names, including nested skills')
    parser.add_argument('--project', type=Path, help='Existing project folder instead of the current user home')
    parser.add_argument('--install', action='store_true', help='Copy new folders. Existing names are skipped.')
    parser.add_argument('--list', action='store_true', help='List groups')
    args = parser.parse_args()
    info = json.loads((HERE/'manifest.json').read_text(encoding='utf-8'))
    skills = info['skills']
    if args.list or not (args.all or args.group or args.name):
        for g, label in info['groups'].items():
            ids = [k for k, v in skills.items() if v['group'] == int(g)]
            print(f'{int(g):02d}  {label} ({len(ids)})')
        print('预览第 1 组 / Preview: python -I install.py --group 01')
        print('确认后复制 / Copy:     python -I install.py --group 01 --install')
        return
    if args.group:
        check(all(str(g) in info['groups'] for g in args.group), 'Unknown group / 未知分类')
    if args.name:
        check(all(k in skills for k in args.name), 'Unknown skill / 请输入清单中的可安装技能名，不含 $')
    roots = {v['root'] for k, v in skills.items() if args.all or
             (args.group and v['group'] in args.group) or (args.name and k in args.name)}
    check(roots and all(re.fullmatch(r'[a-z0-9][a-z0-9-]*', r) for r in roots), 'Invalid selection')
    home = (args.project or Path.home()).expanduser().resolve(strict=True)
    check(home.is_dir(), 'Expected project directory / 需要已有的项目文件夹')
    target = home/'.agents'/'skills'
    source = HERE/'skills'
    plain(source)
    plain(target.parent)
    plain(target)
    check(source != target and source not in target.parents and target not in source.parents,
          'Choose a separate destination / 请将安装包和目标文件夹分开')
    print('目标 / Target:', target)
    pending = []
    for root in sorted(roots):
        dest = target/root
        if os.path.lexists(dest):
            print('保留原目录 / Skip:', root)
        else:
            pending.append(root)
    files = {r: [] for r in pending}
    known = set()
    inspected = set()
    for key, expected in info['files'].items():
        parts = key.split('/')
        if parts[0] not in files:
            continue
        check(len(parts) > 1 and all(x not in ('', '.', '..') and not re.search(r'[:\\\x00-\x1f<>|?*"]', x)
              and not x.endswith((' ', '.')) for x in parts), 'Invalid path in manifest')
        check(key.lower() not in known, 'Duplicate file')
        known.add(key.lower())
        f = source
        for part in parts:
            f = f/part
            if f not in inspected:
                plain(f)
                inspected.add(f)
        data = f.read_bytes()
        check(hashlib.sha256(data).hexdigest() == expected, 'File changed / 校验失败: '+key)
        files[parts[0]].append((parts[1:], data))
    for root in pending:
        check((root+'/skill.md') in known, 'Missing SKILL.md')
    n = sum(v['root'] in files for v in skills.values())
    print(f'新增目录 / New folders: {len(files)} · 技能 / Skills: {n} · 跳过 / Skipped: {len(roots)-len(files)}')
    if not args.install:
        print(' '.join(pending))
        print('仅预览，未写入。确认以上选择后，在同一命令末尾加 --install 即可复制。')
        return
    if not files:
        return
    target.mkdir(parents=True, exist_ok=True)
    for root, rows in files.items():
        folder = target/root
        folder.mkdir(exist_ok=False)
        for subpath, data in rows:
            f = folder.joinpath(*subpath)
            f.parent.mkdir(parents=True, exist_ok=True)
            with f.open('xb') as out:
                out.write(data)
            if os.name != 'nt' and f.suffix == '.sh':
                f.chmod(f.stat().st_mode | stat.S_IXUSR)
    print('复制完成。请在 Codex 中查看技能列表，必要时重启客户端。')
if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError) as exc:
        print('停止 / Stopped:', exc, file=sys.stderr)
        sys.exit(1)
