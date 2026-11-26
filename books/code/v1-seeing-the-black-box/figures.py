# -*- coding: utf-8 -*-
"""《打开黑箱》全部插图。运行后输出到 books/v1-seeing-the-black-box/images/chNN/。"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch, Polygon, Arc, Wedge
from common.figstyle import *

set_book("v1-seeing-the-black-box")

RNG = np.random.default_rng(7)


def grid(ax, x, y, w, h, n=6, seed=0, cmap="Greys", lo=0.06, hi=0.95, ec="white"):
    rng = np.random.default_rng(seed)
    vals = rng.random((n, n)) * (hi - lo) + lo
    cw, ch = w / n, h / n
    cm = plt.get_cmap(cmap)
    for i in range(n):
        for j in range(n):
            ax.add_patch(Rectangle((x + j * cw, y + (n - 1 - i) * ch), cw, ch,
                                   fc=cm(vals[i, j]), ec=ec, lw=0.5))
    ax.add_patch(Rectangle((x, y), w, h, fc="none", ec=INK, lw=0.9))


def caption(ax, text, y=3):
    ax.text(50, y, text, fontsize=8.0, color=GRAY, ha="center", va="center")


# ---------------- 第 1 章 ----------------
def f01_neuron():
    fig, ax = canvas(3.0)
    xs = [12, 12, 12]
    ys = [76, 50, 24]
    labels = ["$x_1$", "$x_2$", "$x_3$"]
    ws = ["$w_1$", "$w_2$", "$w_3$"]
    for x, y, lab, w in zip(xs, ys, labels, ws):
        ax.add_patch(Circle((x, y), 4.6, fc="white", ec=INK, lw=1.0, zorder=3))
        ax.text(x, y, lab, fontsize=10, ha="center", va="center", zorder=4)
        tgt = {76: (36.0, 55.2), 50: (33.8, 50.0), 24: (36.0, 44.8)}[y]
        arrow(ax, (x + 4.8, y), tgt, color=GRAY, lw=1.0)
        ax.text(x + 9.5, y + (2.5 if y == 24 else -2.5), w, fontsize=8.6, color=ACCENT2,
                ha="center", va="center")
    ax.add_patch(Circle((40, 50), 6.2, fc=LIGHT, ec=INK, lw=1.1, zorder=3))
    ax.text(40, 50, "Σ", fontsize=15, ha="center", va="center", zorder=4)
    ax.text(40, 39.5, "+ b", fontsize=8.4, color=GRAY, ha="center")
    arrow(ax, (46.4, 50), (58, 50))
    box(ax, 58, 41, 16, 18, "阶跃\n函数", fc="#eef1f5", fs=9.0)
    arrow(ax, (74, 50), (88, 50))
    ax.text(91, 50, "$y$", fontsize=11, ha="center", va="center")
    ax.text(50, 79, "输入乘权重求和，超过阈值就输出 1", fontsize=9.4, ha="center", color=INK)
    ax.text(50, 16, "$y = 1\\;\\;\\mathrm{if}\\;\\; w\\cdot x + b > 0$", fontsize=11, ha="center")
    save(fig, "ch01-neuron.png")


def f01_xor():
    fig, ax = canvas(3.3)
    pts = {"00": (24, 24, "0", ACCENT2, "o"), "11": (76, 76, "0", ACCENT2, "o"),
           "01": (24, 76, "1", ACCENT, "s"), "10": (76, 24, "1", ACCENT, "s")}
    for k, (x, y, c, col, m) in pts.items():
        ax.scatter([x], [y], s=110, marker=m, facecolor="white", edgecolor=col, lw=1.6, zorder=3)
        ax.text(x + (4 if x < 50 else -4), y + (4 if y < 50 else -4), f"({k[0]},{k[1]})",
                fontsize=8.2, color=GRAY, ha="left" if x < 50 else "right")
    ax.plot([10, 90], [42, 58], ls="--", lw=1.2, color="#999999")
    ax.plot([14, 86], [86, 14], ls="--", lw=1.2, color="#999999")
    ax.text(50, 94, "任何一条直线都分不开两组点", fontsize=9.4, ha="center")
    ax.text(50, 8, "蓝圆为一类，红方为另一类；异或要求把对角线上的同类连起来。",
            fontsize=8.2, ha="center", color=GRAY)
    save(fig, "ch01-xor.png")


# ---------------- 第 2 章 ----------------
def f02_backprop():
    fig, ax = canvas(3.4)
    xs = [8, 31, 54, 77]
    names = ["输入", "隐藏层 1", "隐藏层 2", "输出"]
    for x, n in zip(xs, names):
        box(ax, x, 36, 15, 28, n, fc="#f2f4f7", fs=9.0)
    for i in range(3):
        arrow(ax, (xs[i] + 15.2, 57), (xs[i + 1] - 0.4, 57), color=ACCENT2)
        arrow(ax, (xs[i + 1] - 0.4, 43), (xs[i] + 15.2, 43), color=ACCENT, ls="--")
    ax.text(50, 66, "前向：逐层计算并保存激活", fontsize=9.2, color=ACCENT2, ha="center")
    ax.text(50, 31, "反向：从损失回传，逐层算梯度", fontsize=9.2, color=ACCENT, ha="center")
    ax.text(84, 74, "损失 $L$", fontsize=9.6, ha="center")
    arrow(ax, (84, 71), (84, 65), color=INK)
    ax.text(50, 16, "每个参数的梯度 = 本层输入 × 从下游传回的误差信号",
            fontsize=9.0, ha="center", color=GRAY)
    save(fig, "ch02-backprop.png")


# ---------------- 第 3 章 ----------------
def f03_conv():
    fig, ax = canvas(3.5)
    grid(ax, 3, 50, 20, 20, n=8, seed=1, cmap="Greys")
    ax.text(13, 45, "输入图像", fontsize=8.4, ha="center", color=GRAY)
    box(ax, 28, 62, 8.5, 8.5, "", fc="white", ec=ACCENT, lw=1.3)
    for i in range(3):
        for j in range(3):
            ax.add_patch(Rectangle((28 + j * 2.83, 62 + i * 2.83), 2.83, 2.83,
                                   fc=plt.get_cmap("Reds")(0.25 + 0.15 * (i + j)), ec="white", lw=0.4))
    ax.text(32.2, 74, "卷积核", fontsize=8.2, ha="center", color=ACCENT)
    arrow(ax, (23.6, 60), (27.6, 66), color=GRAY)
    arrow(ax, (37.0, 66), (43, 66), color=GRAY)
    for k in range(3):
        grid(ax, 44 + k * 0.9, 52 + k * 0.9, 17, 17, n=7, seed=3 + k, cmap="Oranges")
    ax.text(54, 46, "特征图", fontsize=8.4, ha="center", color=GRAY)
    stages = ["边缘", "纹理", "部件", "物体"]
    fors = ["#eef1f5", "#e8ecef", "#e2e7ea", "#dde3e8"]
    for i, (s, fc) in enumerate(zip(stages, fors)):
        box(ax, 66, 66 - i * 15, 24, 11, s, fc=fc, fs=9.2)
        if i < 3:
            arrow(ax, (78, 65.6 - i * 15), (78, 62.4 - i * 15), color=GRAY, lw=0.9)
    ax.text(78, 90, "逐层组合", fontsize=9.0, ha="center", color=GRAY)
    save(fig, "ch03-conv.png")


# ---------------- 第 4 章 ----------------
def f04_deconv():
    fig, ax = canvas(3.5)
    for k in range(3):
        grid(ax, 6 + k * 2.2, 58 + k * 2.2, 16, 16, n=7, seed=11 + k, cmap="Blues")
    ax.text(14, 54, "深层激活", fontsize=8.4, ha="center", color=GRAY)
    arrow(ax, (28, 66), (42, 66), color=ACCENT, lw=1.2)
    ax.text(35, 70, "反卷积", fontsize=8.4, ha="center", color=ACCENT)
    grid(ax, 46, 52, 30, 30, n=10, seed=21, cmap="Greys")
    ax.text(61, 48, "投回输入空间", fontsize=8.4, ha="center", color=GRAY)
    layers = [("第 1 层", "边缘、颜色"), ("第 2 层", "纹理"), ("第 3 层", "部件"), ("第 4 层", "物体")]
    for i, (a, b) in enumerate(layers):
        y = 82 - i * 17
        box(ax, 80, y - 6, 18, 12, "", fc="#f4f5f7", ec="#c9c9c4")
        ax.text(89, y + 1.6, a, fontsize=8.4, ha="center", va="center", fontweight="bold")
        ax.text(89, y - 2.6, b, fontsize=7.4, ha="center", va="center", color=GRAY)
    save(fig, "ch04-deconv.png")


# ---------------- 第 5 章 ----------------
def f05_actmax():
    fig, ax = canvas(3.2)
    box(ax, 4, 46, 20, 16, "随机噪声\n或真实图片", fc="#f3f4f6", fs=8.4)
    box(ax, 30, 46, 18, 16, "固定网络", fc="#e7ebf0", fs=9.0, bold=True)
    box(ax, 54, 46, 20, 16, "目标单元\n激活值", fc="#f7efe9", fs=8.4)
    box(ax, 76, 46, 18, 16, "梯度上升\n改输入", fc="#f7efe9", fs=8.4)
    arrow(ax, (24.4, 54), (29.6, 54), color=GRAY)
    arrow(ax, (48.4, 54), (53.6, 54), color=GRAY)
    arrow(ax, (74.4, 54), (75.6, 54), color=GRAY)
    arrow(ax, (85, 45.6), (85, 30), color=ACCENT)
    ax.plot([85, 14], [30, 30], color=ACCENT, lw=1.1)
    arrow(ax, (14, 30), (14, 45.6), color=ACCENT)
    ax.text(50, 26, "重复几百步，噪声逐渐长出网络偏好的结构", fontsize=8.6, ha="center", color=ACCENT)
    ax.text(50, 74, "激活最大化：让输入自己去找最能点燃这个单元的样子",
            fontsize=9.4, ha="center")
    ax.text(50, 15, "生成的图像是网络的“理想输入”，不一定是自然图像。", fontsize=8.2,
            ha="center", color=GRAY)
    save(fig, "ch05-actmax.png")


# ---------------- 第 6 章 ----------------
def f06_saliency():
    fig, ax = canvas(3.2)
    grid(ax, 4, 40, 26, 26, n=9, seed=31, cmap="Greys")
    ax.text(17, 35, "输入图片", fontsize=8.4, ha="center", color=GRAY)
    arrow(ax, (31, 53), (38, 53), color=GRAY)
    grid(ax, 39, 40, 26, 26, n=9, seed=32, cmap="RdBu_r")
    ax.text(52, 35, "梯度绝对值", fontsize=8.4, ha="center", color=GRAY)
    arrow(ax, (66, 53), (73, 53), color=GRAY)
    grid(ax, 74, 40, 22, 22, n=9, seed=31, cmap="Greys")
    for i in range(9):
        for j in range(9):
            if (i * 3 + j) % 5 == 0:
                ax.add_patch(Rectangle((74 + j * 2.44, 40 + i * 2.44), 2.44, 2.44,
                                       fc=ACCENT, ec="none", alpha=0.35))
    ax.text(85, 35, "高亮区域", fontsize=8.4, ha="center", color=GRAY)
    ax.text(50, 78, "显著性图：把每个像素对分数的贡献画成热度", fontsize=9.4, ha="center")
    ax.text(50, 70, "$\\mathrm{saliency}_i = \\left|\\partial y / \\partial x_i\\right|$",
            fontsize=11, ha="center")
    ax.text(50, 15, "梯度大只说明局部斜率大，不等于这个像素在因果上重要。", fontsize=8.2,
            ha="center", color=GRAY)
    save(fig, "ch06-saliency.png")


# ---------------- 第 7 章 ----------------
def f07_cam():
    fig, ax = canvas(3.3)
    for k in range(4):
        grid(ax, 4 + k * 1.2, 50 + k * 1.2, 15, 15, n=6, seed=41 + k, cmap="Oranges")
    ax.text(10, 46, "最后一层特征图", fontsize=8.2, ha="center", color=GRAY)
    for k in range(4):
        ax.text(30, 76 - k * 9, f"$\\alpha_{k+1}$", fontsize=10, color=ACCENT2, ha="center")
        arrow(ax, (27, 75 - k * 9), (36, 66), color="#b9c6d4", lw=0.9, rad=0.0)
    box(ax, 37, 52, 20, 22, "加权求和\n+ ReLU", fc="#eef1f5", fs=8.8)
    arrow(ax, (57.4, 63), (68, 63), color=GRAY)
    grid(ax, 69, 48, 24, 24, n=8, seed=45, cmap="Greys")
    for i in range(8):
        for j in range(8):
            if 2 <= i <= 5 and 2 <= j <= 6:
                ax.add_patch(Rectangle((69 + j * 3, 48 + i * 3), 3, 3,
                                       fc=ACCENT, ec="none", alpha=0.3))
    ax.text(81, 43, "类别热力图", fontsize=8.4, ha="center", color=GRAY)
    ax.text(50, 88, "Grad-CAM：用梯度给每个通道定权重，再加权求和", fontsize=9.4, ha="center")
    ax.text(50, 14, "热力图指出模型看了哪里，不说明它看到了什么。", fontsize=8.2,
            ha="center", color=GRAY)
    save(fig, "ch07-cam.png")


# ---------------- 第 8 章 ----------------
def f08_lime():
    fig, ax = plt.subplots(figsize=(6.6, 3.2))
    fig.subplots_adjust(left=0.06, right=0.98, top=0.88, bottom=0.14)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis("off")
    rng = np.random.default_rng(3)
    ax.plot([0, 3.2, 5.0, 7.0, 10], [0.8, 1.5, 3.2, 4.6, 5.4], color=INK, lw=1.8)
    ax.fill_between([0, 3.2, 5.0, 7.0, 10], [0, 0.7, 2.4, 3.8, 4.6],
                    [2, 2.6, 4.2, 5.4, 6], color=ACCENT, alpha=0.06)
    pts = rng.random((40, 2)) * [10, 6]
    for x, y in pts:
        pred = y > np.interp(x, [0, 3.2, 5, 7, 10], [0.8, 1.5, 3.2, 4.6, 5.4])
        ax.scatter([x], [y], s=16, c=("#c05a5a" if pred else "#4a6f9c"), alpha=0.7, edgecolors="none")
    ax.scatter([5.2], [3.4], s=150, marker="*", c="#e0a33a", edgecolors=INK, lw=0.8, zorder=5)
    ax.text(5.45, 3.55, "被解释的样本", fontsize=9, color=INK)
    ax.plot([3.0, 7.4], [2.2, 4.6], ls="--", lw=1.4, color=ACCENT3)
    ax.text(7.5, 4.2, "局部线性替代模型", fontsize=8.6, color=ACCENT3)
    ax.text(1.2, 5.55, "复杂模型的决策边界", fontsize=9, color=INK)
    ax.text(0.4, 0.25, "只在这个样本附近采样，用简单模型模仿，解释不能外推太远。",
            fontsize=8.2, color=GRAY)
    ax.set_title("LIME：在样本附近拟合一个可读的替代品", fontsize=11, pad=6)
    save(fig, "ch08-lime.png")


# ---------------- 第 9 章 ----------------
def f09_tcav():
    fig, ax = canvas(3.3)
    rng = np.random.default_rng(5)
    for _ in range(26):
        x, y = 30 + rng.normal(0, 6), 34 + rng.normal(0, 5)
        ax.scatter([x], [y], s=18, c="#4a6f9c", alpha=0.65, edgecolors="none")
    for _ in range(26):
        x, y = 58 + rng.normal(0, 6), 63 + rng.normal(0, 5)
        ax.scatter([x], [y], s=18, c="#c05a5a", alpha=0.65, edgecolors="none")
    arrow(ax, (36, 40), (56, 57), color=ACCENT3, lw=1.6)
    ax.text(47, 53, "概念方向（条纹）", fontsize=8.4, color=ACCENT3, ha="center")
    arrow(ax, (40, 55), (56, 45), color=ACCENT2, lw=1.6)
    ax.text(42, 59, "类别方向（斑马）", fontsize=8.4, color=ACCENT2, ha="center")
    ax.add_patch(Arc((52, 48), 20, 20, theta1=200, theta2=330, color=GRAY, lw=1.0))
    ax.text(60, 41, "夹角越小，\\n概念越相关", fontsize=8.0, color=GRAY, ha="left", va="top")
    ax.text(50, 90, "TCAV：概念在激活空间里是一个方向", fontsize=9.4, ha="center")
    ax.text(50, 12, "用两组样本训练线性分类器，法向量就是概念激活向量。", fontsize=8.2,
            ha="center", color=GRAY)
    save(fig, "ch09-tcav.png")


# ---------------- 第 10 章 ----------------
def f10_probe():
    fig, ax = canvas(3.2)
    xs = [6, 30, 54, 78]
    for i, x in enumerate(xs):
        box(ax, x, 30, 16, 24, f"第 {i+1} 层", fc="#f2f4f7", fs=8.8)
    arrow(ax, (22.4, 42), (29.6, 42), color=GRAY)
    arrow(ax, (46.4, 42), (53.6, 42), color=GRAY)
    arrow(ax, (70.4, 42), (77.6, 42), color=GRAY)
    box(ax, 47, 66, 26, 14, "线性分类器", fc="#f7efe9", ec=ACCENT, fs=8.8)
    arrow(ax, (22, 54.4), (47, 72), color=ACCENT, ls="--", rad=-0.15)
    ax.text(31, 70, "读取这一层", fontsize=8.2, color=ACCENT, ha="center")
    ax.text(60, 84, "标签：时态 / 词性 / 情感……", fontsize=8.2, ha="center", color=GRAY)
    ax.text(50, 18, "探针只能证明信息存在，不能证明模型在用。", fontsize=8.6,
            ha="center", color=GRAY)
    save(fig, "ch10-probe.png")


# ---------------- 第 11 章 ----------------
def f11_sanity():
    fig, ax = canvas(3.2)
    grid(ax, 6, 40, 30, 30, n=10, seed=55, cmap="Greys")
    ax.text(21, 35, "原模型", fontsize=9.0, ha="center")
    grid(ax, 64, 40, 30, 30, n=10, seed=55, cmap="Greys")
    ax.text(79, 35, "参数随机化后的模型", fontsize=9.0, ha="center")
    arrow(ax, (36.6, 55), (63.4, 55), color=GRAY)
    ax.text(50, 59, "重新生成", fontsize=8.0, ha="center", color=GRAY)
    ax.text(50, 82, "两张解释几乎一模一样，说明方法没有看模型", fontsize=9.4, ha="center")
    ax.text(50, 22, "如果一个解释对模型参数不敏感，它解释的就不是这个模型。", fontsize=8.4,
            ha="center", color=GRAY)
    save(fig, "ch11-sanity.png")


# ---------------- 第 12 章 ----------------
def f12_circuits():
    fig, ax = canvas(3.4)
    box(ax, 4, 44, 15, 14, "边缘", fc="#eef1f5", fs=9.2)
    box(ax, 27, 58, 16, 14, "曲线", fc="#e8eef4", fs=9.2)
    box(ax, 27, 28, 16, 14, "车窗", fc="#eef3ec", fs=9.2)
    box(ax, 52, 58, 16, 14, "车身", fc="#e8eef4", fs=9.2)
    box(ax, 52, 28, 16, 14, "车轮", fc="#eef3ec", fs=9.2)
    box(ax, 77, 43, 17, 14, "汽车", fc="#f7efe9", ec=ACCENT, fs=10.2, bold=True)
    arrow(ax, (19.4, 52), (26.6, 62), color=GRAY)
    arrow(ax, (19.4, 50), (26.6, 36), color=GRAY)
    arrow(ax, (43.4, 65), (51.6, 65), color=GRAY)
    arrow(ax, (43.4, 35), (51.6, 35), color=GRAY)
    arrow(ax, (68.4, 65), (76.6, 52), color=ACCENT2)
    arrow(ax, (68.4, 35), (76.6, 48), color=ACCENT2)
    ax.text(40, 14, "一条电路：特征通过权重连成路径，最后汇入类别判断", fontsize=8.2,
            ha="center", color=GRAY)
    ax.text(40, 84, "特征不是神经元，而是激活空间里的方向", fontsize=9.4, ha="center")
    save(fig, "ch12-circuits.png")


# ---------------- 第 13 章 ----------------
def f13_superposition():
    fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.2))
    fig.subplots_adjust(left=0.04, right=0.98, top=0.86, bottom=0.08, wspace=0.18)
    for ax in axes:
        ax.set_xlim(-1.35, 1.35)
        ax.set_ylim(-1.25, 1.35)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.add_patch(Circle((0, 0), 1.0, fc="none", ec="#d5d3cb", lw=0.9, ls=":"))
    ax = axes[0]
    ang = [90, 210, 330]
    cols = [ACCENT, ACCENT2, ACCENT3]
    names = ["苹果", "橘子", "香蕉"]
    for a, c, n in zip(ang, cols, names):
        x, y = np.cos(np.deg2rad(a)), np.sin(np.deg2rad(a))
        ax.annotate("", xy=(x, y), xytext=(0, 0),
                    arrowprops=dict(arrowstyle="-|>", color=c, lw=1.8))
        ax.text(x * 1.16, y * 1.16, n, color=c, fontsize=9, ha="center", va="center")
    ax.set_title("三个方向挤在两个维度里", fontsize=9.8)
    ax.text(0, -1.42, "彼此夹角 120°，每个方向都混入另外两个的分量", fontsize=8.0,
            color=GRAY, ha="center")
    ax = axes[1]
    ax.add_patch(Circle((0, 0), 0.06, fc=INK, ec="none", zorder=5))
    for a, c, n in zip(ang, cols, names):
        x, y = np.cos(np.deg2rad(a)), np.sin(np.deg2rad(a))
        ax.annotate("", xy=(x, y), xytext=(0, 0),
                    arrowprops=dict(arrowstyle="-|>", color=c, lw=1.4, alpha=0.45))
    ax.annotate("", xy=(0.5, 0.866), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=ACCENT, lw=2.2))
    ax.plot([0.5, 0.5], [0, 0.866], ls="--", lw=0.8, color=GRAY)
    ax.plot([-0.25, 0.5], [0.433, 0.433], ls=":", lw=0.8, color=GRAY)
    ax.text(0.56, 0.26, "投影分量" + chr(10) + "= 干扰", fontsize=7.8, color=GRAY, ha="left", va="center")
    ax.set_title("读一个方向，会读到别人的分量", fontsize=9.8)
    ax.text(0, -1.42, "稀疏性让这种重叠很少真正发生", fontsize=8.0, color=GRAY, ha="center")
    save(fig, "ch13-superposition.png")


# ---------------- 第 14 章 ----------------
def f14_sae():
    fig, ax = canvas(3.2)
    box(ax, 3, 42, 16, 18, "激活\n$x \in \mathbb{R}^d$", fc="#f2f4f7", fs=8.8)
    box(ax, 25, 42, 18, 18, "编码器\n$W_e$", fc="#e8eef4", fs=9.0)
    box(ax, 49, 42, 20, 18, "稀疏码\n$f \in \mathbb{R}^m$", fc="#f7efe9", ec=ACCENT, fs=9.0)
    box(ax, 75, 42, 18, 18, "解码器\n$W_d$", fc="#e8eef4", fs=9.0)
    arrow(ax, (19.4, 51), (24.6, 51), color=GRAY)
    arrow(ax, (43.4, 51), (48.6, 51), color=GRAY)
    arrow(ax, (69.4, 51), (74.6, 51), color=GRAY)
    ax.text(59, 66, "只有少数几个非零", fontsize=8.2, color=ACCENT, ha="center")
    arrow(ax, (59, 63), (59, 60.4), color=ACCENT, lw=0.9)
    ax.text(50, 32, "重建 $\hat{x}$，损失 = 重建误差 + $\lambda\|f\|_1$", fontsize=9.0, ha="center")
    ax.text(50, 82, "稀疏自编码器：学一本过完备的字典", fontsize=9.4, ha="center")
    ax.text(50, 16, "字典的每一列是一个特征方向，比原空间更宽，所以能拆开叠加。", fontsize=8.2,
            ha="center", color=GRAY)
    save(fig, "ch14-sae.png")


# ---------------- 第 15 章 ----------------
def f15_attribution():
    fig, ax = canvas(3.4)
    box(ax, 4, 44, 16, 12, "达拉斯", fc="#eef1f5", fs=8.8)
    box(ax, 30, 62, 18, 12, "得克萨斯", fc="#e8eef4", fs=8.8)
    box(ax, 30, 26, 18, 12, "首府", fc="#eef3ec", fs=8.8)
    box(ax, 57, 44, 18, 12, "奥斯汀", fc="#f7efe9", ec=ACCENT, fs=9.2, bold=True)
    box(ax, 82, 44, 14, 12, "输出", fc="#f2f4f7", fs=8.8)
    arrow(ax, (20.4, 52), (29.6, 66), color=ACCENT2)
    arrow(ax, (20.4, 48), (29.6, 34), color=ACCENT3)
    arrow(ax, (48.4, 66), (56.6, 52), color=ACCENT2)
    arrow(ax, (48.4, 32), (56.6, 46), color=ACCENT3)
    arrow(ax, (75.4, 50), (81.6, 50), color=GRAY)
    ax.text(24, 63, "城市→州", fontsize=7.6, color=ACCENT2, ha="center")
    ax.text(24, 33, "州→首府", fontsize=7.6, color=ACCENT3, ha="center")
    ax.text(50, 84, "归因图：节点是特征，边是影响", fontsize=9.4, ha="center")
    ax.text(50, 14, "模型在回答之前，内部已经走了几步；图把这些步骤显式地画出来。", fontsize=8.2,
            ha="center", color=GRAY)
    save(fig, "ch15-attribution.png")


# ---------------- 第 16 章 ----------------
def f16_induction():
    fig, ax = canvas(3.4)
    toks = ["A", "1", "B", "2", "C", "3", "A"]
    xs = [10 + i * 12 for i in range(len(toks))]
    for x, t in zip(xs, toks):
        box(ax, x - 4, 52, 8, 11, t, fc="white", fs=9.4, round=0.3)
    for i in range(len(toks) - 1):
        arrow(ax, (xs[i] + 4, 70), (xs[i + 1] - 0.2, 70), color="#b9c6d4", lw=0.9, rad=-0.25)
    ax.text(50, 80, "前一个词头：每个位置记住“我前面是谁”", fontsize=8.4, ha="center",
            color="#7d94ab")
    arrow(ax, (xs[6], 52), (xs[1], 52), color=ACCENT, lw=1.4, rad=0.28)
    ax.text(56, 37, "归纳头：找到前面同样的 A，复制它后面的 1", fontsize=8.4, ha="center",
            color=ACCENT)
    ax.text(50, 22, "两个头配合，完成“匹配并复制”，这是上下文学习的一个具体回路。", fontsize=8.2,
            ha="center", color=GRAY)
    save(fig, "ch16-induction.png")


# ---------------- 第 17 章 ----------------
def f17_othello():
    fig, ax = canvas(3.4)
    n = 8
    x0, y0, s = 10, 24, 6.0
    for i in range(n):
        for j in range(n):
            fc = "#4d7a58" if (i + j) % 2 == 0 else "#6b9675"
            ax.add_patch(Rectangle((x0 + j * s, y0 + i * s), s, s, fc=fc, ec="#e8ece6", lw=0.6))
    discs = [(2, 3, "b"), (2, 4, "w"), (3, 3, "w"), (3, 4, "b"), (4, 2, "b"), (5, 5, "w")]
    for i, j, c in discs:
        ax.add_patch(Circle((x0 + j * s + s / 2, y0 + i * s + s / 2), s * 0.36,
                            fc="#1c1c1c" if c == "b" else "#f6f6f2", ec=INK, lw=0.7))
    ax.text(34, 80, "只看落子序列，内部重建棋盘", fontsize=9.4, ha="center")
    box(ax, 64, 46, 28, 14, "线性探针\n读出每个格子的状态", fc="#f7efe9", ec=ACCENT, fs=8.4)
    arrow(ax, (57, 52), (63.4, 54), color=ACCENT, ls="--")
    box(ax, 64, 24, 28, 14, "修改激活中的棋盘\n预测随之改变", fc="#eef3ec", fs=8.2)
    arrow(ax, (78, 45.4), (78, 38.4), color=ACCENT3)
    ax.text(76, 14, "干预验证：模型在用这个棋盘" + chr(10) + "而不只是记住序列", fontsize=7.4,
            ha="center", color=GRAY)
    save(fig, "ch17-othello.png")


# ---------------- 第 18 章 ----------------
def f18_debate():
    fig, ax = canvas(3.2)
    cols = [("神经元", "激活模式单一？", "9 成？", "#eef1f5"),
            ("特征", "方向是否正交？", "叠加还在？", "#e8eef4"),
            ("电路", "角色是否单一？", "仍可能多角色", "#eef3ec")]
    for i, (a, b, c, fc) in enumerate(cols):
        x = 6 + i * 31
        box(ax, x, 42, 24, 26, "", fc=fc, ec="#c9c9c4")
        ax.text(x + 12, 61, a, fontsize=10.2, ha="center", fontweight="bold")
        ax.text(x + 12, 54, b, fontsize=8.2, ha="center", color=GRAY)
        ax.text(x + 12, 47, c, fontsize=8.2, ha="center", color=ACCENT)
    arrow(ax, (6, 30), (94, 30), color=GRAY)
    ax.text(8, 26, "更靠近零件", fontsize=8.0, color=GRAY, ha="left")
    ax.text(92, 26, "更靠近功能", fontsize=8.0, color=GRAY, ha="right")
    ax.text(50, 84, "“清晰”取决于你选哪个单位来观察", fontsize=9.6, ha="center")
    ax.text(50, 14, "同一个网络，用神经元看可能很干净，用电路看可能很纠缠。", fontsize=8.2,
            ha="center", color=GRAY)
    save(fig, "ch18-debate.png")


# ---------------- 第 19 章 ----------------
def f19_map():
    fig, ax = canvas(3.6)
    rows = [
        ("输入归因", "显著性图 · CAM · LIME · SHAP · 积分梯度", "2013–2017", "#eef1f5"),
        ("概念与探针", "TCAV · 概念瓶颈 · 线性探针", "2016–2020", "#e9eef4"),
        ("表征几何", "CKA · 本征维度 · 概念几何", "2017–2024", "#e6ecef"),
        ("电路与特征", "电路 · 叠加 · 稀疏自编码器 · 归因图", "2020–2025", "#e3eae6"),
    ]
    for i, (name, body, years, fc) in enumerate(rows):
        y = 76 - i * 19
        box(ax, 3, y, 17, 14, name, fc=fc, fs=8.8, bold=True)
        box(ax, 21, y, 60, 14, "", fc="white", ec="#d5d3cb")
        ax.text(22.5, y + 7, body, fontsize=8.0, ha="left", va="center")
        ax.text(83.5, y + 7, years, fontsize=7.4, ha="left", va="center", color=GRAY)
    ax.text(3, 92, "解释深度 ↑", fontsize=8.0, color=ACCENT, ha="left", va="center")
    ax.text(62, 94, "四层问题，四种工具，越往下越贵也越接近机制", fontsize=9.4, ha="center")
    ax.text(62, 8, "同一层里，方法之间常常互补，而不是互相替代。", fontsize=8.2,
            ha="center", color=GRAY)
    save(fig, "ch19-map.png")


if __name__ == "__main__":
    for fn in [f01_neuron, f01_xor, f02_backprop, f03_conv, f04_deconv, f05_actmax,
               f06_saliency, f07_cam, f08_lime, f09_tcav, f10_probe, f11_sanity,
               f12_circuits, f13_superposition, f14_sae, f15_attribution,
               f16_induction, f17_othello, f18_debate, f19_map]:
        fn()
