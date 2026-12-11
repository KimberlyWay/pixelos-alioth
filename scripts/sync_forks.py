#!/usr/bin/env python3
"""Publish our commits and regenerate the list of our patches.

usage: GHTOK=<token> python3 scripts/sync_forks.py [--tag alioth-buildNN] [--dry-run]

For every project in forks.json:
  * our commits = commits on branch alioth-17 above the first commit not committed by us
    (our commits are committed as KimberlyWay <noreply>; set per project with
    `git config user.name KimberlyWay; git config user.email 185510499+KimberlyWay@users.noreply.github.com`);
  * refuses to publish if any of our commits carries another e-mail of ours or lacks the
    [alioth-local] label;
  * pushes alioth-17 (and the tag) to github.com/KimberlyWay/<fork>, or writes patches/ for
    projects without a fork;
then rewrites OUR_PATCHES.md and forks.json. The token is read from the environment only.
"""
import json, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TREE = os.environ.get('TREE', os.path.expanduser('~/android/pixelos'))
ME, NOREPLY, BR = 'KimberlyWay', '185510499+KimberlyWay@users.noreply.github.com', 'alioth-17'
args = sys.argv[1:]
TAG = args[args.index('--tag') + 1] if '--tag' in args else None
DRY = '--dry-run' in args


def git(path, *a, check=True, env=None):
    e = dict(os.environ); e.update(env or {})
    r = subprocess.run(['git', '-C', os.path.join(TREE, path)] + list(a), capture_output=True, text=True, env=e)
    if check and r.returncode:
        raise SystemExit(f'git {" ".join(a)} in {path}: {r.stderr.strip()}')
    return r.stdout.strip()


def ours(path):
    """Commits of ours on alioth-17, oldest first, and the upstream base below them."""
    cs = []
    for c in git(path, 'rev-list', '--first-parent', '-n', '200', BR).split():
        if git(path, 'log', '-1', '--format=%ce', c) != NOREPLY:
            return c, list(reversed(cs))
        cs.append(c)
    raise SystemExit(f'{path}: no upstream base within 200 commits')


forks = json.load(open(os.path.join(ROOT, 'forks.json')))
problems = []
for f in forks:
    f['base'], cs = ours(f['path'])
    f['tip'] = git(f['path'], 'rev-parse', BR)
    f['commits'] = []
    for c in cs:
        an, ae, subj, body = git(f['path'], 'log', '-1', '--format=%an%x00%ae%x00%s%x00%b', c).split('\0', 3)
        label = next((l for l in body.split('\n\n') if l.startswith('[alioth-local]')), '')
        if not label:
            problems.append(f'{f["path"]} {c[:9]}: no [alioth-local] label')
        if an == ME and ae != NOREPLY:
            problems.append(f'{f["path"]} {c[:9]}: author e-mail is not the noreply address')
        f['commits'].append(dict(sha=c, subject=subj, author=an,
                                 label=' '.join(label.replace('[alioth-local]', '').split())))
if problems:
    print('NOT PUBLISHED:\n  ' + '\n  '.join(problems)); sys.exit(1)

tok = os.environ.get('GHTOK')
if not DRY and not tok:
    sys.exit('set GHTOK (or use --dry-run)')
ask = None
if not DRY:
    ask = tempfile.NamedTemporaryFile('w', delete=False, suffix='.sh')
    ask.write('#!/bin/sh\necho "$GHTOK"\n'); ask.close(); os.chmod(ask.name, 0o700)
env = {'GIT_ASKPASS': ask.name if ask else '', 'GIT_TERMINAL_PROMPT': '0'}

for f in forks:
    if f['fork']:
        refs = [f'refs/heads/{BR}:refs/heads/{BR}']
        if TAG:
            git(f['path'], 'tag', '-f', TAG, BR)
            refs.append(f'+refs/tags/{TAG}:refs/tags/{TAG}')
        if DRY:
            print(f'would push {f["path"]} -> {ME}/{f["fork"]} {f["tip"][:9]} ({len(f["commits"])} ours)')
        else:
            r = subprocess.run(['git', '-C', os.path.join(TREE, f['path']), 'push', '-f',
                                f'https://github.com/{ME}/{f["fork"]}.git'] + refs,
                               capture_output=True, text=True, env={**os.environ, **env})
            print(f'{f["path"]}: {"OK" if r.returncode == 0 else "FAILED " + r.stderr.strip()[-200:]}')
    else:
        d = os.path.join(ROOT, 'patches', f['path'].replace('/', '_'))
        os.makedirs(d, exist_ok=True)
        for old in os.listdir(d):
            os.remove(os.path.join(d, old))
        git(f['path'], 'format-patch', '-q', '-o', d, f'{f["base"]}..{BR}')
if ask:
    os.remove(ask.name)

# OUR_PATCHES.md
total = sum(len(f['commits']) for f in forks)
L = ['# Наши правки поверх PixelOS / Our patches on top of PixelOS', '',
     f'Всего: **{total}** коммитов в **{len(forks)}** репозиториях. Каждый помечен `[alioth-local]` '
     'и говорит, когда его убрать. / Every commit is labelled `[alioth-local]` and says when to drop it.', '',
     'Сгенерировано `scripts/sync_forks.py`, руками не править. / Generated, do not edit.', '']
for f in forks:
    where = (f'[{ME}/{f["fork"]}](https://github.com/{ME}/{f["fork"]}/commits/{BR}) (ветка `{BR}`)'
             if f['fork'] else f'патчи в `patches/{f["path"].replace("/", "_")}/`')
    L += [f'## `{f["path"]}`', '', f'- Где: {where}',
          f'- Поверх: `{f["up"]}` {("ветка `" + f["upbranch"] + "`, ") if f.get("upbranch") else ""}коммит `{f["base"][:12]}`', '']
    for c in f['commits']:
        link = f'https://github.com/{ME}/{f["fork"]}/commit/{c["sha"]}' if f['fork'] else None
        sha = f'[`{c["sha"][:9]}`]({link})' if link else f'`{c["sha"][:9]}`'
        by = '' if c['author'] == ME else f' (автор: {c["author"]})'
        L.append(f'- {sha} **{c["subject"]}**{by}  \n  {c["label"]}')
    L.append('')
open(os.path.join(ROOT, 'OUR_PATCHES.md'), 'w').write('\n'.join(L))
for f in forks:
    f.pop('commits', None)
json.dump(forks, open(os.path.join(ROOT, 'forks.json'), 'w'), indent=1)
open(os.path.join(ROOT, 'forks.json'), 'a').write('\n')
print(f'OUR_PATCHES.md: {total} commits in {len(forks)} projects')
