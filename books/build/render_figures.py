# -*- coding: utf-8 -*-
"""运行 books/*/code/chNN/figures.py，生成各书 images/NN/ 下的插图。"""
import argparse
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[2]
parser = argparse.ArgumentParser()
parser.add_argument("--book", help="只生成指定 slug 的插图")
args = parser.parse_args()
base = ROOT / "books" / "code"
def collect(slug_dir):
    scripts = sorted(slug_dir.glob("ch*/figures.py"))
    single = slug_dir / "figures.py"
    if single.is_file():
        scripts.append(single)
    return scripts

if args.book:
    scripts = collect(base / args.book)
else:
    scripts = []
    for d in sorted(p for p in base.iterdir() if p.is_dir()):
        scripts.extend(collect(d))
if not scripts:
    if args.book:
        print(f"{args.book} 没有插图脚本，跳过。")
        raise SystemExit(0)
    raise SystemExit("没有找到 books/*/code/figures.py")

for script in scripts:
    print(f"· {script.relative_to(ROOT)}")
    subprocess.run([sys.executable, str(script)], check=True)
print(f"完成：{len(scripts)} 个章节插图已更新到各自 images/")
