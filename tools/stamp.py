#!/usr/bin/env python3
"""公開の前に動かす：HTML の ?v= と data-v、version.txt を同じ新しい版番号にそろえる。"""
import datetime, pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent
v = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%d%H%M%S')
for f in R.glob('*.html'):
    s = f.read_text(encoding='utf-8')
    s = re.sub(r'\?v=\w*', '?v=' + v, s)
    s = re.sub(r'<html lang="ja"(?: data-v="\w*")?>', f'<html lang="ja" data-v="{v}">', s)
    if 'fresh.js' not in s: s = re.sub(r'(<script src="(?:app|late)\.js)', rf'<script src="fresh.js?v={v}"></script>\n\1', s)
    f.write_text(s, encoding='utf-8')
(R / 'version.txt').write_text(v)
print(v)
