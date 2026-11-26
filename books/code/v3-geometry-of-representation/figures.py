# -*- coding: utf-8 -*-
"""《表征的几何》全部插图。"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon, Arc, Wedge, Ellipse
from common.figstyle import *

set_book("v3-geometry-of-representation")


def f01_manifold():
    fig, ax = canvas(3.2)
    t = np.linspace(0, 1, 100)
    x = 8 + 80 * t
    y = 38 + 22 * np.sin(2.2 * t * np.pi) + 8 * t
    ax.plot(x, y, color=ACCENT2, lw=2.2)
    rng = np.random.default_rng(4)
    for _ in range(40):
        i = rng.integers(0, 100)
        ax.scatter([x[i] + rng.normal(0, 1.2)], [y[i] + rng.normal(0, 1.2)],
                   s=12, c=INK, alpha=0.45, edgecolors="none")
    ax.text(50, 88, "数据集中在一个低维曲面上", fontsize=9.0, ha="center")
    ax.text(50, 12, "高维环境空间很大，真正有数据的只有薄薄一层。", fontsize=8.2,
            ha="center", color=GRAY)
    save(fig, "ch01-manifold.png")


def f02_probe():
    fig, ax = canvas(3.2)
    rng = np.random.default_rng(5)
    for _ in range(20):
        ax.scatter([28 + rng.normal(0, 5)], [34 + rng.normal(0, 5)], s=18,
                   c="#4a6f9c", alpha=0.6, edgecolors="none")
    for _ in range(20):
        ax.scatter([58 + rng.normal(0, 5)], [66 + rng.normal(0, 5)], s=18,
                   c="#c05a5a", alpha=0.6, edgecolors="none")
    ax.plot([12, 82], [78, 20], color=ACCENT3, lw=1.6, ls="--")
    ax.text(66, 36, "探针找到的分界面", fontsize=8.2, color=ACCENT3)
    ax.text(50, 86, "线性探针：在激活空间里找一条分界线", fontsize=9.0, ha="center")
    ax.text(50, 10, "分得开只说明信息存在，不说明模型在做判断时用了它。", fontsize=8.2,
            ha="center", color=GRAY)
    save(fig, "ch02-probe.png")


def f03_similarity():
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 3.0), gridspec_kw={"width_ratios": [1, 1.1]})
    fig.subplots_adjust(left=0.06, right=0.98, top=0.84, bottom=0.14, wspace=0.3)
    ax = axes[0]
    vals = np.array([[1.0, .82, .55, .31],
                     [.82, 1.0, .61, .36],
                     [.55, .61, 1.0, .72],
                     [.31, .36, .72, 1.0]])
    im = ax.imshow(vals, cmap="Blues", vmin=0, vmax=1)
    ax.set_xticks(range(4)); ax.set_yticks(range(4))
    ax.set_xticklabels(["L1", "L2", "L3", "L4"], fontsize=8)
    ax.set_yticklabels(["L1", "L2", "L3", "L4"], fontsize=8)
    for i in range(4):
        for j in range(4):
            ax.text(j, i, f"{vals[i,j]:.2f}", ha="center", va="center", fontsize=7.2,
                    color="white" if vals[i, j] > 0.6 else INK)
    ax.set_title("层间相似度矩阵", fontsize=9.4)
    ax = axes[1]
    rng = np.random.default_rng(8)
    pts = rng.random((10, 2))
    d = np.linalg.norm(pts[:, None, :] - pts[None, :, :], axis=2)
    im = ax.imshow(d, cmap="Oranges_r")
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title("样本间距离矩阵（RDM）", fontsize=9.4)
    save(fig, "ch03-similarity.png")


def f04_dimension():
    fig, ax = plt.subplots(figsize=(6.6, 3.0))
    fig.subplots_adjust(left=0.09, right=0.98, top=0.88, bottom=0.16)
    layers = np.arange(1, 13)
    idv = np.array([3, 4, 6, 9, 13, 17, 20, 22, 21, 17, 12, 7])
    ax.plot(layers, idv, marker="o", ms=3.5, color=ACCENT, lw=1.6)
    ax.set_xlabel("层数", fontsize=8.8)
    ax.set_ylabel("估计的本征维度", fontsize=8.8)
    ax.set_xticks([]); ax.set_yticks([])
    ax.axvspan(4.5, 8.5, color="#eef1f5", alpha=0.8)
    ax.text(6.5, 20.5, "中间层维度最高", fontsize=8.2, ha="center", color=GRAY)
    ax.text(11.2, 9, "顶层被压回类别", fontsize=8.2, ha="center", color=GRAY)
    save(fig, "ch04-dimension.png")


def f05_cone():
    fig, ax = canvas(3.2)
    apex = (18, 50)
    ax.add_patch(Polygon([[18, 50], [76, 82], [76, 18]], closed=True, fc="#eef1f5", ec="#b9b5ac", lw=1.0))
    ax.add_patch(Polygon([[18, 50], [58, 68], [58, 32]], closed=True, fc="#e8eef4", ec="#b9b5ac", lw=0.9))
    ax.add_patch(Polygon([[18, 50], [44, 60], [44, 40]], closed=True, fc="#dde7f0", ec="#b9b5ac", lw=0.9))
    ax.text(74, 86, "父概念：动物", fontsize=8.4, ha="center")
    ax.text(56, 70, "子概念：哺乳动物", fontsize=8.0, ha="center")
    ax.text(40, 62, "更细：猫", fontsize=8.0, ha="center")
    ax.text(50, 12, "概念占据一个锥形区域，而不是一条线。", fontsize=8.2, ha="center", color=GRAY)
    save(fig, "ch05-cone.png")


def f06_tracing():
    fig, ax = canvas(3.3)
    rows = [("正常输入", 78, "clean", "#e8eef4"),
            ("损坏输入", 52, "corrupt", "#f7efe9"),
            ("逐层恢复", 26, "restore", "#eef3ec")]
    for name, y, tag, fc in rows:
        ax.text(12, y + 7, name, fontsize=8.6, ha="center")
        for i in range(5):
            box(ax, 24 + i * 14, y, 11, 13, "", fc=fc, ec="#c9c9c4")
    for i in range(4):
        arrow(ax, (35.4 + i * 14, 84.5), (37.6 + i * 14, 84.5), color=GRAY, lw=0.8)
    ax.text(50, 94, "把正常激活一块一块放回损坏模型，看答案何时恢复", fontsize=8.8, ha="center")
    ax.text(50, 12, "恢复得最明显的位置，就是因果追踪找到的关键站点。", fontsize=8.2,
            ha="center", color=GRAY)
    save(fig, "ch06-tracing.png")


def f07_othello():
    fig, ax = canvas(3.2)
    n = 8
    x0, y0, s = 6, 26, 5.5
    for i in range(n):
        for j in range(n):
            fc = "#4d7a58" if (i + j) % 2 == 0 else "#6b9675"
            ax.add_patch(Rectangle((x0 + j * s, y0 + i * s), s, s, fc=fc, ec="#e8ece6", lw=0.5))
    for i, j, c in [(2, 3, "b"), (2, 4, "w"), (3, 3, "w"), (3, 4, "b"), (4, 2, "b")]:
        ax.add_patch(Circle((x0 + j * s + s / 2, y0 + i * s + s / 2), s * 0.36,
                            fc="#1c1c1c" if c == "b" else "#f6f6f2", ec=INK, lw=0.6))
    box(ax, 62, 58, 30, 13, "探针读出棋盘", fc="#f7efe9", ec=ACCENT, fs=8.4)
    box(ax, 62, 38, 30, 13, "改激活，预测变", fc="#eef3ec", fs=8.4)
    arrow(ax, (58, 56), (61.4, 63), color=ACCENT, ls="--")
    arrow(ax, (77, 57.4), (77, 51.6), color=ACCENT3)
    ax.text(77, 26, "读得出 + 改得动" + chr(10) + "才说明模型在用这个状态", fontsize=7.6, ha="center", color=GRAY)
    save(fig, "ch07-othello.png")


def f08_spacetime():
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 3.0))
    fig.subplots_adjust(left=0.08, right=0.98, top=0.84, bottom=0.16, wspace=0.3)
    ax = axes[0]
    ax.set_xlim(0, 10); ax.set_ylim(0, 6)
    ax.set_xlabel("经度方向", fontsize=8.2); ax.set_ylabel("纬度方向", fontsize=8.2)
    ax.set_xticks([]); ax.set_yticks([])
    pts = np.array([[1.5, 1.2], [2.2, 1.6], [3.0, 2.0], [4.0, 2.6], [5.0, 3.0],
                    [5.8, 3.6], [6.8, 4.0], [7.6, 4.5], [8.4, 5.0]])
    ax.plot(pts[:, 0], pts[:, 1], color=ACCENT2, lw=1.4)
    ax.scatter(pts[:, 0], pts[:, 1], s=22, c=ACCENT2, zorder=3)
    ax.set_title("空间：相邻地点在激活里也相邻", fontsize=8.8)
    ax = axes[1]
    ax.set_xlim(0, 10); ax.set_ylim(0, 6)
    ax.set_xlabel("时间方向", fontsize=8.2); ax.set_yticks([])
    ax.set_xticks([])
    for i, x in enumerate(np.linspace(1, 9, 8)):
        ax.scatter([x], [3], s=26, c=ACCENT3 if i < 6 else "#c9c9c4", zorder=3)
    ax.annotate("", xy=(9.2, 3), xytext=(0.8, 3),
                arrowprops=dict(arrowstyle="-|>", color=ACCENT3, lw=1.2))
    ax.set_title("时间：事件沿一个方向排列", fontsize=8.8)
    save(fig, "ch08-spacetime.png")


def f09_syntax():
    fig, ax = canvas(3.3)
    nodes = {"S": (50, 82), "NP": (30, 62), "VP": (70, 62), "D": (18, 42),
             "N": (38, 42), "V": (62, 42), "NP2": (82, 42)}
    edges = [("S", "NP"), ("S", "VP"), ("NP", "D"), ("NP", "N"), ("VP", "V"), ("VP", "NP2")]
    for a, b in edges:
        ax.plot([nodes[a][0], nodes[b][0]], [nodes[a][1], nodes[b][1]], color="#b9b5ac", lw=1.0)
    for k, (x, y) in nodes.items():
        box(ax, x - 5, y - 4, 10, 8, k, fc="white", fs=8.0, round=0.4)
    for x, t in [(18, "the"), (38, "cat"), (62, "saw"), (82, "it")]:
        ax.text(x, 28, t, fontsize=8.4, ha="center")
    ax.plot([18, 38], [20, 20], color=ACCENT, lw=1.2)
    ax.text(28, 15, "词距 ≈ 树距", fontsize=7.8, color=ACCENT, ha="center")
    ax.text(50, 94, "结构探针：让词向量的距离去拟合句法树的距离", fontsize=8.6, ha="center")
    save(fig, "ch09-syntax.png")


def f10_clip():
    fig, ax = canvas(3.3)
    box(ax, 3, 60, 18, 16, "图像编码器", fc="#e8eef4", fs=8.6)
    box(ax, 3, 26, 18, 16, "文本编码器", fc="#eef3ec", fs=8.6)
    ax.add_patch(Ellipse((52, 51), 44, 70, fc="#f7f7f5", ec="#c9c9c4", ls="--"))
    ax.text(52, 90, "共享嵌入空间", fontsize=8.6, ha="center")
    rng = np.random.default_rng(9)
    for k in range(5):
        x = 40 + k * 6 + rng.normal(0, 1)
        y = 40 + k * 5 + rng.normal(0, 1)
        ax.scatter([x], [y], s=22, c="#4a6f9c", zorder=3)
        ax.scatter([x + 4], [y + 2], s=22, c="#c05a5a", marker="s", zorder=3)
        ax.plot([x, x + 4], [y, y + 2], color="#c9c9c4", lw=0.7, ls=":")
    box(ax, 82, 44, 15, 14, "对齐", fc="#f7efe9", ec=ACCENT, fs=8.8)
    arrow(ax, (74.4, 51), (81.6, 51), color=ACCENT)
    ax.text(90, 34, "配对样本靠近，" + chr(10) + "不配对的远离", fontsize=7.6, ha="center", color=GRAY)
    save(fig, "ch10-clip.png")


def f11_universal():
    fig, ax = canvas(3.0)
    cols = ["#2f5d8a", "#4a6f9c", "#6b89a8", "#8aa0b4", "#c9a58f", "#c98b8b", "#b06a6a", "#a83232"]
    for i in range(8):
        box(ax, 4 + i * 12, 44, 10, 14, f"L{i+1}", fc=cols[i], ec="white", fs=8.6, tc="white")
    arrow(ax, (2, 32), (98, 32), color=GRAY)
    ax.text(8, 24, "底层：跨模型更相似", fontsize=8.0, color=ACCENT2, ha="left")
    ax.text(92, 24, "高层：任务相关，开始分化", fontsize=8.0, color=ACCENT, ha="right")
    ax.text(50, 72, "普适性随层数变化", fontsize=9.2, ha="center")
    ax.text(50, 62, "越靠底层，不同模型学到的结构越像；越靠顶层，越依赖训练目标。", fontsize=8.0,
            ha="center", color=GRAY)
    save(fig, "ch11-universal.png")


if __name__ == "__main__":
    for fn in [f01_manifold, f02_probe, f03_similarity, f04_dimension, f05_cone,
               f06_tracing, f07_othello, f08_spacetime, f09_syntax, f10_clip,
               f11_universal]:
        fn()
