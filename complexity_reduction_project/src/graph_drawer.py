from __future__ import annotations

import math
from pathlib import Path

import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
import networkx as nx

from sat_parser import formula_to_string


def _configure_chinese_font() -> None:
    """Choose an installed CJK-capable font when one is available."""
    preferred_fonts = [
        "Noto Sans CJK SC",
        "Noto Sans CJK JP",
        "Microsoft YaHei",
        "SimHei",
        "WenQuanYi Micro Hei",
        "Arial Unicode MS",
    ]
    installed_fonts = {font.name for font in fm.fontManager.ttflist}
    for font_name in preferred_fonts:
        if font_name in installed_fonts:
            plt.rcParams["font.sans-serif"] = [font_name]
            break
    plt.rcParams["axes.unicode_minus"] = False


def _triangle_positions(clauses: list[list[str]]) -> dict[str, tuple[float, float]]:
    positions: dict[str, tuple[float, float]] = {}
    spacing = 4.0
    radius = 1.0
    angles = [math.pi / 2, math.pi / 2 + 2 * math.pi / 3, math.pi / 2 + 4 * math.pi / 3]

    for clause_index, _clause in enumerate(clauses, start=1):
        center_x = (clause_index - 1) * spacing
        center_y = 0.0
        for literal_index, angle in enumerate(angles, start=1):
            node = f"C{clause_index}_{literal_index}"
            positions[node] = (
                center_x + radius * math.cos(angle),
                center_y + radius * math.sin(angle),
            )
    return positions


def draw_reduction_graph(
    clauses: list[list[str]],
    G: nx.Graph,
    labels: dict[str, str],
    clause_edges: list[tuple[str, str]],
    complement_edges: list[tuple[str, str]],
    problem_type: str,
    parameter_name: str,
    parameter_value: int,
    output_path: str | Path,
) -> None:
    _configure_chinese_font()
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    positions = _triangle_positions(clauses)
    figure_width = max(10, 3.2 * len(clauses))
    fig, ax = plt.subplots(figsize=(figure_width, 7))

    nx.draw_networkx_nodes(
        G,
        positions,
        node_shape="o",
        node_color="#EAF2FF",
        edgecolors="#1F4E79",
        linewidths=1.4,
        node_size=1750,
        ax=ax,
    )
    nx.draw_networkx_labels(G, positions, labels=labels, font_size=10, ax=ax)

    nx.draw_networkx_edges(
        G,
        positions,
        edgelist=clause_edges,
        style="solid",
        edge_color="#333333",
        width=1.8,
        ax=ax,
    )
    nx.draw_networkx_edges(
        G,
        positions,
        edgelist=complement_edges,
        style="dashed",
        edge_color="#D62728",
        width=1.4,
        alpha=0.85,
        ax=ax,
    )

    formula_text = f"输入 3SAT 公式：{formula_to_string(clauses)}"
    if problem_type == "vertex_cover":
        title = "3SAT 归约到点覆盖"
        problem_text = (
            f"所规约问题文本：在上图中是否存在大小不超过 "
            f"{parameter_name} = {parameter_value} 的点覆盖？"
        )
    elif problem_type == "independent_set":
        title = "3SAT 归约到独立集"
        problem_text = (
            f"所规约问题文本：在上图中是否存在大小至少为 "
            f"{parameter_name} = {parameter_value} 的独立集？"
        )
    else:
        raise ValueError(f"Unsupported problem_type: {problem_type}")

    ax.set_title(title, fontsize=18, pad=18)
    ax.text(
        0.5,
        -0.10,
        formula_text,
        transform=ax.transAxes,
        ha="center",
        va="top",
        fontsize=11,
        wrap=True,
    )
    ax.text(
        0.5,
        -0.18,
        problem_text,
        transform=ax.transAxes,
        ha="center",
        va="top",
        fontsize=12,
        wrap=True,
    )

    solid_proxy = plt.Line2D([0], [0], color="#333333", linewidth=1.8, linestyle="solid")
    dashed_proxy = plt.Line2D([0], [0], color="#D62728", linewidth=1.4, linestyle="dashed")
    ax.legend(
        [solid_proxy, dashed_proxy],
        ["同一子句内部边", "互补文字边"],
        loc="upper right",
        frameon=True,
    )

    ax.set_axis_off()
    ax.margins(0.15)
    fig.tight_layout(rect=[0, 0.18, 1, 1])
    fig.savefig(output_path, dpi=200, bbox_inches="tight")
    plt.close(fig)
