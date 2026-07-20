#!/usr/bin/env python3
"""
Shared lab plotting helper for weekly reports.

Turns a small JSON plot spec into a house-styled PNG that the weekly report can
embed via a {"type":"figure", ...} block. Keeps every member's plots in the same
visual language (Stanford cardinal palette, clean axes) so they read uniformly.

Usage:
    python plot_data.py plot_spec.json out.png

Plot spec:
{
  "kind": "bar" | "grouped_bar" | "line" | "scatter",
  "title": "Transduction efficiency by condition",
  "xlabel": "Condition",
  "ylabel": "% reporter+ (flow)",
  "x": ["No additive", "Polybrene", "LentiBOOST", "Spin+LB"],
  "series": [
    {"name": "Full-length vector", "y": [4.1, 9.8, 18.2, 27.5]},
    {"name": "Control vector",     "y": [22.0, 34.5, 41.0, 52.3]}
  ]
}
For a single series, one entry in "series" is fine (legend is hidden then).
"""
import sys, json, os

try:
    import matplotlib
except ImportError:
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "--break-system-packages",
                    "-q", "matplotlib"], check=True)
    import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# House palette (matches build_docx.py accent family)
PALETTE = ["#8C1515", "#2E5E8C", "#5A8C2E", "#C77D26", "#6A4C93", "#B0B0B0"]
INK = "#1A1A1A"


def _style(ax, spec):
    ax.set_title(spec.get("title", ""), fontsize=11, color=INK, fontweight="bold", pad=10)
    ax.set_xlabel(spec.get("xlabel", ""), fontsize=9, color=INK)
    ax.set_ylabel(spec.get("ylabel", ""), fontsize=9, color=INK)
    ax.tick_params(labelsize=8, colors=INK)
    ax.spines[["top", "right"]].set_visible(False)


def main(spec_path, out_path):
    with open(spec_path) as f:
        spec = json.load(f)
    kind = spec.get("kind", "bar")
    x = spec.get("x", [])
    series = spec.get("series", [])
    fig, ax = plt.subplots(figsize=(6.2, 3.4), dpi=150)

    if kind in ("bar", "grouped_bar"):
        n = len(series)
        idx = np.arange(len(x))
        width = min(0.8 / max(n, 1), 0.6)
        for i, s in enumerate(series):
            off = (i - (n - 1) / 2) * width
            ax.bar(idx + off, s.get("y", []), width=width,
                   label=s.get("name", f"series {i+1}"),
                   color=PALETTE[i % len(PALETTE)], edgecolor="white")
        ax.set_xticks(idx)
        ax.set_xticklabels(x, rotation=0 if len(x) <= 5 else 30, ha="center" if len(x) <= 5 else "right")
    elif kind == "line":
        for i, s in enumerate(series):
            ax.plot(x, s.get("y", []), marker="o", linewidth=2,
                    label=s.get("name", f"series {i+1}"), color=PALETTE[i % len(PALETTE)])
    elif kind == "scatter":
        for i, s in enumerate(series):
            ax.scatter(x, s.get("y", []), label=s.get("name", f"series {i+1}"),
                       color=PALETTE[i % len(PALETTE)], s=36)
    else:
        raise SystemExit(f"Unknown kind: {kind}")

    _style(ax, spec)
    if len(series) > 1:
        ax.legend(fontsize=7, frameon=False, loc="best")
    plt.tight_layout()
    plt.savefig(out_path, bbox_inches="tight")
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python plot_data.py plot_spec.json out.png")
        sys.exit(1)
    main(sys.argv[1], sys.argv[2])
