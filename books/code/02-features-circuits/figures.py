# -*- coding: utf-8 -*-
"""《特征、电路与叠加》全部插图。"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon, FancyBboxPatch, Arc
from common.figstyle import *

set_book("02-features-circuits")


def f01_levels():
    fig, ax = canvas(3.4)
    rows = [("计算层", "要解决什么问题？\n损失函数在优化什么", "最抽象，容易空洞"),
            ("算法层", "用什么表示和步骤？\n中间量代表什么", "机制解释的主战场"),
            ("实现层", "权重、矩阵、浮点运算\n具体怎么落地", "最具体，容易琐碎")]
    for i, (a, b, c) in enumerate(rows):
        y = 72 - i * 24
        box(ax, 6, y, 18, 16, a, fc="#eef1f5", fs=9.4, bold=True)
        box(ax, 28, y, 36, 16, b, fc="white", ec="#d5d3cb", fs=8.0)
        ax.text(68, y + 8, c, fontsize=7.8, color=GRAY, va="center")
    save(fig, "ch01-levels.png")


def f02_direction():
    fig, ax = canvas(3.3)
    ax.annotate("", xy=(86, 30), xytext=(10, 30), arrowprops=dict(arrowstyle="-|>", color="#b9b5ac", lw=1.0))
    ax.annotate("", xy=(10, 88), xytext=(10, 18), arrowprops=dict(arrowstyle="-|>", color="#b9b5ac", lw=1.0))
    ax.text(88, 26, "维度 1", fontsize=8.0, color=GRAY)
    ax.text(6, 91, "维度 2", fontsize=8.0, color=GRAY)
    rng = np.random.default_rng(2)
    for _ in range(22):
        x = 26 + rng.normal(0, 5)
        y = 40 + 0.45 * (x - 26) + rng.normal(0, 4)
        ax.scatter([x], [y], s=16, c="#4a6f9c", alpha=0.55, edgecolors="none")
    for _ in range(22):
        x = 55 + rng.normal(0, 5)
        y = 53 + 0.45 * (x - 55) + rng.normal(0, 4)
        ax.scatter([x], [y], s=16, c="#c05a5a", alpha=0.55, edgecolors="none")
    arrow(ax, (30, 44), (72, 62), color=ACCENT3, lw=1.8)
    ax.text(75, 65, "概念方向", fontsize=8.4, color=ACCENT3)
    ax.plot([40, 40], [20, 49], ls=":", color=GRAY, lw=0.9)
    ax.plot([40, 47], [49, 49], ls=":", color=GRAY, lw=0.9)
    ax.text(41, 22, "投影长度 = 概念强度", fontsize=7.8, color=GRAY)
    save(fig, "ch02-direction.png")


def f03_superposition():
    fig, ax = canvas(3.2)
    ax.add_patch(Circle((34, 52), 22, fc="none", ec="#d5d3cb", ls=":", lw=0.9))
    ang = [90, 210, 330]
    cols = [ACCENT, ACCENT2, ACCENT3]
    for a, c in zip(ang, cols):
        x, y = 34 + 22 * np.cos(np.deg2rad(a)), 52 + 22 * np.sin(np.deg2rad(a))
        ax.annotate("", xy=(x, y), xytext=(34, 52), arrowprops=dict(arrowstyle="-|>", color=c, lw=1.8))
    ax.text(33, 80, "三个特征，两个维度", fontsize=9.0, ha="center")
    ax.text(34, 52, " ", fontsize=1)
    for i, (lab, c) in enumerate(zip(["苹果", "橘子", "香蕉"], cols)):
        x = 70
        y = 72 - i * 12
        ax.add_patch(Rectangle((x, y - 3.5), 4, 7, fc=c, ec="none"))
        ax.text(x + 6, y, lab, fontsize=8.4, va="center", color=c)
        ax.plot([x + 20, x + 20 + (1 - 0.5 * i) * 12], [y, y], color=c, lw=2.0)
        ax.text(x + 34, y, "干扰", fontsize=7.6, color=GRAY, va="center")
    ax.text(72, 42, "稀疏时干扰很少发生", fontsize=8.0, color=GRAY)
    ax.text(72, 36, "密集时叠加不划算", fontsize=8.0, color=GRAY)
    save(fig, "ch03-superposition.png")


def f04_phase():
    fig, ax = plt.subplots(figsize=(6.6, 3.4))
    fig.subplots_adjust(left=0.1, right=0.98, top=0.9, bottom=0.16)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.set_xlabel("稀疏度（越往右越稀疏）", fontsize=9)
    ax.set_ylabel("特征数 / 维度数", fontsize=9)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.add_patch(Rectangle((0.2, 0.3), 4.4, 2.2, fc="#e8eef4", ec="none"))
    ax.add_patch(Rectangle((4.6, 0.3), 5.2, 2.2, fc="#eef1f5", ec="none"))
    ax.add_patch(Rectangle((4.6, 2.5), 5.2, 3.2, fc="#f7efe9", ec="none"))
    ax.add_patch(Rectangle((0.2, 2.5), 4.4, 3.2, fc="#eef3ec", ec="none"))
    ax.text(2.4, 1.4, "无叠加\n正交表示", fontsize=9, ha="center", color=INK)
    ax.text(7.2, 1.4, "只保留重要特征\n其余丢弃", fontsize=9, ha="center", color=INK)
    ax.text(2.4, 4.1, "部分叠加\n特征挤在一起", fontsize=9, ha="center", color=INK)
    ax.text(7.2, 4.1, "完全叠加\n特征多、干扰小", fontsize=9, ha="center", color=INK)
    ax.axhline(2.4, color="#c9c9c4", lw=0.8, ls="--")
    ax.axvline(4.6, color="#c9c9c4", lw=0.8, ls="--")
    ax.annotate("相变\n边界突变", xy=(4.6, 2.4), xytext=(5.1, 3.7),
                arrowprops=dict(arrowstyle="-|>", color=ACCENT, lw=1.0),
                fontsize=8.0, color=ACCENT)
    save(fig, "ch04-phase.png")


def f05_sae():
    fig, ax = canvas(3.1)
    box(ax, 3, 40, 16, 20, "激活\n$x$", fc="#f2f4f7", fs=9.0)
    box(ax, 26, 40, 18, 20, "编码器\n$W_e x$", fc="#e8eef4", fs=8.8)
    box(ax, 51, 40, 20, 20, "ReLU\n稀疏码 $f$", fc="#f7efe9", ec=ACCENT, fs=8.8)
    box(ax, 78, 40, 16, 20, "解码器\n$W_d f$", fc="#e8eef4", fs=8.8)
    arrow(ax, (19.4, 50), (25.6, 50), color=GRAY)
    arrow(ax, (44.4, 50), (50.6, 50), color=GRAY)
    arrow(ax, (71.4, 50), (77.6, 50), color=GRAY)
    ax.text(61, 68, "只保留少数非零", fontsize=8.2, color=ACCENT, ha="center")
    arrow(ax, (61, 65), (61, 60.4), color=ACCENT, lw=0.9)
    ax.text(50, 28, "目标：$\\hat{x} \\approx x$，且 $\\|f\\|_0$ 很小", fontsize=9.4, ha="center")
    save(fig, "ch05-sae.png")


def f06_absorption():
    fig, ax = canvas(3.2)
    box(ax, 6, 52, 26, 14, "高层特征：法律", fc="#f7efe9", ec=ACCENT, fs=9.4, bold=True)
    for i, t in enumerate(["合同", "法规", "判决"]):
        box(ax, 44 + i * 17, 34, 14, 12, t, fc="#eef1f5", fs=8.8)
        arrow(ax, (44 + i * 17 + 7, 46.4), (30, 52), color=GRAY, lw=0.8)
    ax.text(50, 74, "字典只学出了碎片，没学出整体", fontsize=9.2, ha="center")
    ax.text(50, 20, "单个碎片都很干净，合起来却缺少统一表示。", fontsize=8.2, ha="center", color=GRAY)
    save(fig, "ch06-absorption.png")


def f07_crosslayer():
    fig, ax = canvas(3.3)
    box(ax, 4, 58, 24, 14, "第 $l$ 层激活", fc="#f2f4f7", fs=8.8)
    box(ax, 36, 58, 24, 14, "稀疏特征", fc="#f7efe9", ec=ACCENT, fs=8.8)
    box(ax, 68, 58, 24, 14, "第 $l+1$ 层", fc="#e8eef4", fs=8.8)
    arrow(ax, (28.4, 65), (35.6, 65), color=GRAY)
    arrow(ax, (60.4, 65), (67.6, 65), color=GRAY)
    ax.text(50, 82, "转码器：学“这一层到下一层”的变化", fontsize=8.8, ha="center")
    box(ax, 4, 28, 24, 14, "模型 A 激活", fc="#f2f4f7", fs=8.8)
    box(ax, 68, 28, 24, 14, "模型 B 激活", fc="#f2f4f7", fs=8.8)
    box(ax, 36, 28, 24, 14, "共享稀疏码", fc="#eef3ec", fs=8.8)
    arrow(ax, (28.4, 35), (35.6, 35), color=GRAY)
    arrow(ax, (60.4, 35), (67.6, 35), color=GRAY)
    ax.text(50, 18, "交叉编码器：把两个模型拉到同一本字典上比较", fontsize=8.8, ha="center")
    save(fig, "ch07-crosslayer.png")


def f08_qkov():
    fig, ax = canvas(3.3)
    box(ax, 2, 52, 20, 16, "查询 $Q$\n键 $K$", fc="#eef1f5", fs=8.8)
    box(ax, 30, 52, 22, 16, "$QK^T$\n注意力权重", fc="#f7efe9", ec=ACCENT, fs=8.6)
    box(ax, 60, 52, 20, 16, "值 $V$\n输出 $W_O$", fc="#eef3ec", fs=8.6)
    box(ax, 30, 24, 22, 14, "加权求和", fc="#f2f4f7", fs=8.8)
    box(ax, 64, 24, 26, 14, "写回残差流", fc="#e8eef4", fs=8.8)
    arrow(ax, (22.4, 60), (29.6, 60), color=GRAY)
    arrow(ax, (52.4, 58), (59.6, 58), color=GRAY)
    arrow(ax, (41, 51.6), (41, 38.4), color=ACCENT)
    arrow(ax, (70, 51.6), (70, 38.4), color=ACCENT3)
    ax.text(43, 45, "决定“看哪里”", fontsize=7.8, color=ACCENT)
    ax.text(72, 45, "决定“取出什么”", fontsize=7.8, color=ACCENT3)
    ax.text(50, 82, "一个注意力头 = QK 路由 + OV 内容", fontsize=9.0, ha="center")
    save(fig, "ch08-qkov.png")


def f09_induction():
    fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.0), gridspec_kw={"width_ratios": [1.35, 1]})
    fig.subplots_adjust(left=0.04, right=0.98, top=0.86, bottom=0.14, wspace=0.22)
    ax = axes[0]
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    toks = ["A", "1", "B", "2", "A", "1"]
    xs = [10, 26, 42, 58, 74, 90]
    for x, t in zip(xs, toks):
        box(ax, x - 5, 50, 10, 14, t, fc="white", fs=9.0, round=0.3)
    for i in range(5):
        ax.annotate("", xy=(xs[i + 1] - 5, 72), xytext=(xs[i] + 5, 74),
                    arrowprops=dict(arrowstyle="-|>", color="#b9c6d4", lw=0.8))
    ax.plot([xs[4], xs[4], xs[1], xs[1]], [50, 34, 34, 50], color=ACCENT, lw=1.2)
    ax.annotate("", xy=(xs[1], 50), xytext=(xs[1], 36),
                arrowprops=dict(arrowstyle="-|>", color=ACCENT, lw=1.2))
    ax.text(50, 82, "匹配前面的 A，复制它后面的 1", fontsize=7.8, ha="center", color=ACCENT)
    ax.text(50, 28, "前一个词头（灰） + 归纳头（红）", fontsize=8.0, ha="center", color=GRAY)
    ax = axes[1]
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.set_xticks([])
    ax.set_yticks([])
    x = np.linspace(0.5, 9.5, 200)
    y = 4.6 / (1 + np.exp(-(x - 5.2) * 2.2)) + 0.4
    ax.plot(x, y, color=ACCENT, lw=2.0)
    ax.axvline(5.2, ls="--", color=GRAY, lw=0.8)
    ax.text(5.35, 1.0, "相变点", fontsize=8.0, color=GRAY)
    ax.set_xlabel("训练步数", fontsize=8.4)
    ax.set_ylabel("上下文学习准确率", fontsize=8.4)
    save(fig, "ch09-induction.png")


def f10_pipeline():
    fig, ax = canvas(3.2)
    steps = ["完整模型", "逐边消融", "保留必要子图", "人工解释"]
    for i, s in enumerate(steps):
        box(ax, 3 + i * 24, 46, 18, 14, s, fc="#eef1f5" if i < 3 else "#f7efe9",
            ec=ACCENT if i == 3 else "#c9c9c4", fs=8.2)
        if i < 3:
            arrow(ax, (21.4 + i * 24, 53), (26.6 + i * 24, 53), color=GRAY)
    ax.text(50, 74, "自动发现给出候选，人负责命名和判断", fontsize=8.8, ha="center")
    ax.text(50, 30, "剪枝阈值越高，电路越小，也越容易漏掉补偿路径。", fontsize=8.0, ha="center", color=GRAY)
    save(fig, "ch10-pipeline.png")


def f11_ablation():
    fig, ax = canvas(3.0)
    cases = [("置零", "0"), ("均值", "$\\bar{h}$"), ("重采样", "$h'$")]
    for i, (name, val) in enumerate(cases):
        x = 6 + i * 31
        box(ax, x, 52, 14, 16, "层", fc="#eef1f5", fs=8.6)
        box(ax, x + 17, 54, 9, 12, val, fc="#f7efe9", ec=ACCENT, fs=9.0)
        ax.text(x + 12, 44, name, fontsize=8.6, ha="center")
    ax.text(50, 80, "同一个组件，三种“拿掉”的方式", fontsize=9.0, ha="center")
    ax.text(50, 28, "置零可能落到分布外；均值更自然；重采样保留方差。", fontsize=8.0,
            ha="center", color=GRAY)
    save(fig, "ch11-ablation.png")


def f12_autograph():
    fig, ax = canvas(3.4)
    box(ax, 4, 50, 16, 12, "输入 token", fc="#f2f4f7", fs=8.4)
    box(ax, 28, 66, 18, 12, "特征 A", fc="#eef1f5", fs=8.6)
    box(ax, 28, 34, 18, 12, "特征 B", fc="#eef3ec", fs=8.6)
    box(ax, 54, 50, 18, 12, "中间特征", fc="#f7efe9", ec=ACCENT, fs=8.6)
    box(ax, 80, 50, 14, 12, "输出", fc="#f2f4f7", fs=8.6)
    arrow(ax, (20.4, 56), (27.6, 68), color=GRAY)
    arrow(ax, (20.4, 54), (27.6, 40), color=GRAY)
    arrow(ax, (46.4, 70), (53.6, 56), color=ACCENT2)
    arrow(ax, (46.4, 38), (53.6, 50), color=ACCENT3)
    arrow(ax, (72.4, 56), (79.6, 56), color=GRAY)
    ax.text(50, 84, "归因图：保留贡献大的边，丢掉弱连接", fontsize=8.8, ha="center")
    ax.text(50, 22, "图是假设，关键边要用干预验证。", fontsize=8.0, ha="center", color=GRAY)
    save(fig, "ch12-autograph.png")


def f13_open():
    fig, ax = canvas(3.4)
    items = ["特征定义", "组合规则", "评价基准", "普适性", "语义与机制"]
    for i, t in enumerate(items):
        x = 6 + (i % 3) * 31
        y = 58 if i < 3 else 30
        box(ax, x, y, 24, 16, t, fc="#eef1f5", ec="#c9c9c4", fs=9.0)
    ax.text(50, 84, "五个还没解决的问题", fontsize=9.4, ha="center")
    ax.text(50, 16, "它们互相牵连：定义不清，评价就没有基准；评价没有基准，普适性就无法比较。",
            fontsize=8.0, ha="center", color=GRAY)
    save(fig, "ch13-open.png")


if __name__ == "__main__":
    for fn in [f01_levels, f02_direction, f03_superposition, f04_phase, f05_sae,
               f06_absorption, f07_crosslayer, f08_qkov, f09_induction, f10_pipeline,
               f11_ablation, f12_autograph, f13_open]:
        fn()
