# -*- coding: utf-8 -*-
"""《解释的边界》全部插图。"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon, FancyBboxPatch
from common.figstyle import *

set_book("04-limits-of-explanation")


def f01_properties():
    fig, ax = canvas(3.2)
    ax.add_patch(Circle((50, 50), 12, fc="#f7efe9", ec=ACCENT, lw=1.2))
    ax.text(50, 50, "解释", fontsize=10, ha="center", va="center", fontweight="bold")
    items = [("忠实", "改掉它，行为会变吗", 50, 84),
             ("合理", "人看了觉得对吗", 16, 50),
             ("充分", "能复现判断吗", 50, 16),
             ("稳定", "换个种子还一样吗", 84, 50)]
    for name, q, x, y in items:
        box(ax, x - 13, y - 8, 26, 16, name, fc="#eef1f5", fs=9.0)
        ax.text(x, y - 14, q, fontsize=7.2, ha="center", color=GRAY)
    for x, y in [(50, 72), (28, 50), (50, 28), (72, 50)]:
        arrow(ax, (x, y), (50 + (x - 50) * 0.35, 50 + (y - 50) * 0.35), color="#c9c9c4", lw=0.9)
    save(fig, "ch01-properties.png")


def f02_curve():
    fig, ax = plt.subplots(figsize=(6.6, 3.0))
    fig.subplots_adjust(left=0.1, right=0.98, top=0.86, bottom=0.18)
    x = np.linspace(0, 1, 100)
    dele = 0.95 - 0.55 * x ** 0.6
    ins = 0.15 + 0.8 * (1 - (1 - x) ** 1.8)
    ax.plot(x, dele, color=ACCENT, lw=1.8, label="删除重要部分")
    ax.plot(x, ins, color=ACCENT2, lw=1.8, label="只保留重要部分")
    ax.set_xlabel("按解释的重要性排序，逐步操作", fontsize=8.6)
    ax.set_ylabel("模型输出 / 准确率（示意）", fontsize=8.6)
    ax.set_xticks([]); ax.set_yticks([])
    ax.legend(frameon=False, fontsize=8, loc="center right")
    ax.text(0.02, 0.05, "曲线越陡，解释越能把重要和不重要分开。", fontsize=7.8, color=GRAY,
            transform=ax.transAxes)
    save(fig, "ch02-curve.png")


def f03_sae():
    fig, ax = canvas(3.1)
    items = [("死特征", "从不激活，白占容量"), ("特征吸收", "整体被拆成碎片"), ("解释错觉", "名字合理，机制不对")]
    for i, (a, b) in enumerate(items):
        x = 4 + i * 32
        box(ax, x, 46, 28, 20, "", fc="#eef1f5", ec="#c9c9c4")
        ax.text(x + 14, 58, a, fontsize=9.2, ha="center", fontweight="bold")
        ax.text(x + 14, 51, b, fontsize=7.6, ha="center", color=GRAY)
    ax.text(50, 80, "训练指标好看，不代表特征好", fontsize=9.0, ha="center")
    save(fig, "ch03-sae.png")


def f04_audit():
    fig, ax = canvas(3.2)
    steps = [("形成假设", 12, 70), ("搜索证据", 78, 70), ("干预验证", 78, 28), ("形成报告", 12, 28)]
    for a, x, y in steps:
        box(ax, x - 13, y - 8, 26, 16, a, fc="#eef1f5", fs=8.8)
    arrow(ax, (25, 70), (64, 70), color=ACCENT2)
    arrow(ax, (78, 62), (78, 36), color=ACCENT2)
    arrow(ax, (64, 28), (25, 28), color=ACCENT2)
    arrow(ax, (12, 36), (12, 62), color=ACCENT2)
    ax.text(50, 50, "工具辅助\n人做判断", fontsize=8.2, ha="center", color=GRAY)
    save(fig, "ch04-audit.png")


def f05_monitor():
    fig, ax = canvas(3.1)
    steps = [("请求", 3), ("模型", 22), ("探针", 43), ("阈值", 62), ("处置", 81)]
    for name, x in steps:
        box(ax, x, 48, 14, 14, name, fc="#eef1f5", fs=8.4)
        if x < 81:
            arrow(ax, (x + 14.4, 55), (x + 18.6, 55), color=GRAY)
    ax.text(69, 72, "放过 / 复核 / 拦截", fontsize=7.6, ha="center", color=ACCENT)
    ax.text(43, 30, "每一层都不完美，多层叠加降低整体风险。", fontsize=8.0, ha="center", color=GRAY)
    save(fig, "ch05-monitor.png")


def f06_deception():
    fig, ax = canvas(3.2)
    layers = [("输出层", "看得见，但可以被控制", "#eef1f5"),
              ("思维链", "看起来像推理，不一定忠实", "#e8eef4"),
              ("内部状态", "较难伪造，但也难读", "#f7efe9")]
    for i, (a, b, fc) in enumerate(layers):
        y = 66 - i * 20
        box(ax, 10, y, 46, 15, a, fc=fc, fs=8.8)
        ax.text(60, y + 7.5, b, fontsize=7.8, color=GRAY, va="center")
    ax.annotate("", xy=(8, 88), xytext=(8, 30), arrowprops=dict(arrowstyle="-|>", color=ACCENT))
    ax.text(38, 92, "越往下，越接近真实计算，也越难获取", fontsize=8.6, ha="center")
    save(fig, "ch06-deception.png")


def f07_unlearn():
    fig, ax = canvas(3.2)
    nodes = {"巴黎": (50, 78), "法国": (30, 52), "首都": (64, 52),
             "埃菲尔铁塔": (16, 26), "欧洲": (48, 24), "城市": (80, 26)}
    edges = [("巴黎", "法国"), ("巴黎", "首都"), ("法国", "欧洲"),
             ("巴黎", "埃菲尔铁塔"), ("巴黎", "城市"), ("法国", "首都")]
    for a, b in edges:
        ax.plot([nodes[a][0], nodes[b][0]], [nodes[a][1], nodes[b][1]], color="#c9c9c4", lw=1.0, ls="--")
    for k, (x, y) in nodes.items():
        fc = "#f7efe9" if k == "巴黎" else "white"
        ec = ACCENT if k == "巴黎" else "#c9c9c4"
        box(ax, x - 10, y - 5, 20, 10, k, fc=fc, ec=ec, fs=8.2, round=0.5)
    ax.text(46, 92, "删掉一个节点，边还连着", fontsize=7.6, color=ACCENT, ha="left")
    ax.text(50, 10, "知识是纠缠的，精准遗忘很难不伤到邻居。", fontsize=8.0, ha="center", color=GRAY)
    save(fig, "ch07-unlearn.png")


def f08_trust():
    fig, ax = plt.subplots(figsize=(6.6, 3.0))
    fig.subplots_adjust(left=0.1, right=0.98, top=0.86, bottom=0.18)
    x = np.linspace(0, 1, 100)
    ax.plot(x, x, color="#c9c9c4", ls="--", lw=1.0)
    ax.plot(x, np.clip(x + 0.28 * np.sin(np.pi * x), 0, 1), color=ACCENT, lw=1.8)
    ax.fill_between(x, x, np.clip(x + 0.28 * np.sin(np.pi * x), 0, 1), color=ACCENT, alpha=0.08)
    ax.text(0.52, 0.86, "过度信任", fontsize=8.2, color=ACCENT, transform=ax.transAxes)
    ax.text(0.08, 0.12, "校准线", fontsize=8.2, color=GRAY, transform=ax.transAxes)
    ax.set_xlabel("模型可靠程度", fontsize=8.6)
    ax.set_ylabel("人的信任程度", fontsize=8.6)
    ax.set_xticks([]); ax.set_yticks([])
    save(fig, "ch08-trust.png")


def f09_stack():
    fig, ax = canvas(3.1)
    layers = [("界面 / 报告", "#eef1f5"), ("工具 / API", "#e8eef4"),
              ("字典 / 电路", "#e2eaf1"), ("模型 / 检查点", "#dde6ef")]
    for i, (a, fc) in enumerate(layers):
        y = 22 + i * 17
        box(ax, 20, y, 60, 13, a, fc=fc, fs=8.8)
    ax.text(50, 92, "产品是四层堆起来的，任何一层变了，上面都要跟着变", fontsize=8.6, ha="center")
    save(fig, "ch09-stack.png")


def f10_regulation():
    fig, ax = canvas(3.2)
    ax.add_patch(Polygon([[50, 88], [20, 58], [80, 58]], closed=True, fc="#e8eef4", ec="#b9b5ac"))
    ax.add_patch(Polygon([[50, 58], [28, 34], [72, 34]], closed=True, fc="#eef1f5", ec="#b9b5ac"))
    ax.add_patch(Polygon([[50, 34], [34, 14], [66, 14]], closed=True, fc="#f7f7f5", ec="#b9b5ac"))
    ax.text(50, 68, "法规：必须做什么", fontsize=8.2, ha="center")
    ax.text(50, 43, "标准：建议怎么做", fontsize=8.2, ha="center")
    ax.text(50, 21, "治理：内部流程", fontsize=8.2, ha="center")
    ax.text(50, 94, "越往上越强制，越往下越具体", fontsize=8.6, ha="center")
    save(fig, "ch10-regulation.png")


def f11_roadmap():
    fig, ax = canvas(3.3)
    tracks = ["规模化", "智能体监控", "特征控制", "评价标准"]
    for i, t in enumerate(tracks):
        y = 72 - i * 17
        ax.text(19, y, t, fontsize=8.4, ha="right", va="center")
        ax.plot([22, 94], [y, y], color="#ecebe6", lw=6, solid_capstyle="round")
        ax.plot([22, 22 + [55, 35, 42, 25][i]], [y, y], color=[ACCENT2, ACCENT3, ACCENT, "#8a6f9c"][i],
                lw=6, solid_capstyle="round")
        ax.text(96, y, ["已开始", "早期", "探索", "缺口"][i], fontsize=7.2, color=GRAY, va="center")
    ax.text(58, 94, "四条线，成熟度不同（定性）", fontsize=9.0, ha="center")
    save(fig, "ch11-roadmap.png")


if __name__ == "__main__":
    for fn in [f01_properties, f02_curve, f03_sae, f04_audit, f05_monitor,
               f06_deception, f07_unlearn, f08_trust, f09_stack, f10_regulation,
               f11_roadmap]:
        fn()
