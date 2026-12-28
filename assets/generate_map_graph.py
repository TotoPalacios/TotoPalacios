#!/usr/bin/env python3
"""Generate a customizable Project Map SVG for GitHub READMEs."""

from __future__ import annotations

import argparse
import base64
import html
import json
import math
import mimetypes
import re
import urllib.request
from pathlib import Path
from typing import Any


def esc(value: Any) -> str:
    return html.escape(str(value), quote=True)


def load_avatar_data_uri(avatar_source: str, fallback_svg: Path | None = None) -> str | None:
    if not avatar_source:
        return None
    if avatar_source.startswith("data:"):
        return avatar_source
    if avatar_source.startswith(("http://", "https://")):
        try:
            req = urllib.request.Request(avatar_source, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                data = resp.read()
                mime = resp.headers.get_content_type() or "image/png"
            return f"data:{mime};base64,{base64.b64encode(data).decode('ascii')}"
        except Exception:
            if fallback_svg and fallback_svg.exists():
                match = re.search(r'href="(data:image/[^"]+)"', fallback_svg.read_text(encoding="utf-8", errors="ignore"))
                if match:
                    return match.group(1)
            return None
    local_path = Path(avatar_source)
    if local_path.exists():
        mime = mimetypes.guess_type(local_path.name)[0] or "image/png"
        return f"data:{mime};base64,{base64.b64encode(local_path.read_bytes()).decode('ascii')}"
    return None


def resolve_node_xy(project: dict[str, Any], cx: float, cy: float) -> tuple[float, float]:
    if "x" in project and "y" in project:
        return float(project["x"]), float(project["y"])
    angle_rad = math.radians(float(project.get("angle_deg", 0.0)))
    distance = float(project.get("distance", 160.0))
    return round(cx + distance * math.cos(angle_rad), 1), round(cy + distance * math.sin(angle_rad), 1)


def quadratic_control_point(x1: float, y1: float, x2: float, y2: float, offset: float) -> tuple[float, float]:
    mx, my = (x1 + x2) / 2.0, (y1 + y2) / 2.0
    dx, dy = x2 - x1, y2 - y1
    length = math.hypot(dx, dy) or 1.0
    return round(mx + (-dy / length) * offset, 1), round(my + (dx / length) * offset, 1)


def render_svg(config: dict[str, Any], theme_name: str | None = None) -> str:
    chosen_theme = theme_name or config.get("theme", "default")
    t = config["themes"][chosen_theme]
    canvas = config.get("canvas", {})
    width, height = int(canvas.get("width", 960)), int(canvas.get("height", 600))
    animate = bool(canvas.get("animate", True))
    header = config.get("header", {})
    user = config.get("user", {})
    cx, cy = float(user.get("center_x", 450)), float(user.get("center_y", 335))
    av_r, pulse_r = float(user.get("avatar_radius", 34)), float(user.get("pulse_radius", 44))
    username = str(user.get("username", "user"))
    display_name = str(user.get("display_name", username))

    projects, ordered_projects = {}, []
    for p in config.get("projects", []):
        px, py = resolve_node_xy(p, cx, cy)
        r = float(p.get("radius", 11.5))
        item = {
            "id": str(p["id"]),
            "label": str(p.get("label", p["id"])),
            "x": px,
            "y": py,
            "r": r,
            "halo_r": round(r * 1.55, 1),
            "color": str(p.get("color") or t.get("node_default", "#E2211C")),
        }
        projects[item["id"]] = item
        ordered_projects.append(item)

    clip_id = f"av-{re.sub(r'[^a-zA-Z0-9_-]', '-', username)}-{chosen_theme}"
    blur_id = f"lbl-blur-{re.sub(r'[^a-zA-Z0-9_-]', '-', username)}-{chosen_theme}"
    avatar_uri = load_avatar_data_uri(str(user.get("avatar", "")), fallback_svg=Path("assets/map-graph-original.svg"))

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="A map of {len(ordered_projects)} projects by {esc(display_name)}">',
        "  <style>",
    ]
    if animate:
        lines.extend([
            "    .draw { stroke-dasharray: 1; stroke-dashoffset: 1; animation: draw 1.2s ease-out forwards; }",
            "    @keyframes draw { to { stroke-dashoffset: 0; } }",
            "    .pop { transform: scale(0); animation: pop .6s cubic-bezier(.2,1.4,.4,1) forwards; }",
            "    @keyframes pop { to { transform: scale(1); } }",
            "    .pulse { animation: pulse 3s ease-out infinite; }",
            "    @keyframes pulse { from { transform: scale(.8); opacity: .9; } to { transform: scale(1.5); opacity: 0; } }",
            "    @media (prefers-reduced-motion: reduce) { .draw { stroke-dashoffset: 0; } .pop { transform: none; } * { animation: none !important; } }",
        ])
    lines.extend([
        "  </style>",
        "  <defs>",
        f'    <clipPath id="{esc(clip_id)}"><circle cx="{cx:g}" cy="{cy:g}" r="{av_r:g}" /></clipPath>',
        f'    <filter id="{esc(blur_id)}" x="-25%" y="-40%" width="150%" height="180%">',
        '      <feGaussianBlur stdDeviation="6" />',
        "    </filter>",
        "  </defs>",
    ])
    bg = str(t.get("background", "#0D1117"))
    border = str(t.get("border", "#161B22"))
    if bg and bg.lower() != "transparent":
        lines.append(
            f'  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="12" fill="{esc(bg)}" stroke="{esc(border)}" stroke-width="2" />'
        )

    lines.extend([
        f'  <text x="24" y="34" font-family="ui-monospace,SFMono-Regular,\'SF Mono\',Menlo,Consolas,monospace" font-size="12" letter-spacing=".14em" fill="{esc(t.get("accent", "#E2211C"))}">{esc(header.get("eyebrow", "PROJECT MAP"))}</text>',
        f'  <text x="24" y="64" font-family="-apple-system,BlinkMacSystemFont,\'Segoe UI\',\'Helvetica Neue\',sans-serif" font-size="26" font-weight="700" letter-spacing="-.02em" fill="{esc(t.get("title", "#FFFFFF"))}">{esc(header.get("title", ""))}</text>',
        f'  <text x="24" y="88" font-family="-apple-system,BlinkMacSystemFont,\'Segoe UI\',\'Helvetica Neue\',sans-serif" font-size="14" fill="{esc(t.get("subtitle", "#8B949E"))}">{esc(header.get("subtitle", ""))}</text>',
    ])

    spoke_color = esc(t.get("spoke", "#8B949E"))
    for idx, p in enumerate(ordered_projects):
        lines.append(f'  <line x1="{cx:g}" y1="{cy:g}" x2="{p["x"]:g}" y2="{p["y"]:g}" stroke="{spoke_color}" stroke-opacity=".35" stroke-width="1.3" class="draw" pathLength="1" style="animation-delay:{idx * 0.04:.2f}s" />')

    for idx, edge in enumerate(config.get("edges", [])):
        src, dst = projects.get(edge["from"]), projects.get(edge["to"])
        if not src or not dst:
            continue
        edge_id = f"e{idx}-{re.sub(r'[^a-zA-Z0-9_-]', '-', username)}-{chosen_theme}"
        qcx, qcy = quadratic_control_point(src["x"], src["y"], dst["x"], dst["y"], float(edge.get("curve_offset", -18.0)))
        edge_color = esc(edge.get("color") or t.get("edge_default", "#E2211C"))
        lines.append(f'  <path id="{esc(edge_id)}" d="M{src["x"]:g},{src["y"]:g} Q{qcx:g},{qcy:g} {dst["x"]:g},{dst["y"]:g}" fill="none" stroke="{edge_color}" stroke-opacity=".65" stroke-width="1.6" class="draw" pathLength="1" style="animation-delay:{0.60 + idx * 0.05:.2f}s" />')
        if animate:
            lines.append(f'  <circle r="3" fill="{edge_color}"><animateMotion dur="{esc(edge.get("dur", "4.0s"))}" begin="{esc(edge.get("begin", f"{1.5 + idx * 0.4:.1f}s"))}" repeatCount="indefinite"><mpath href="#{esc(edge_id)}" /></animateMotion></circle>')

    title_color = esc(t.get("title", "#FFFFFF"))
    pill_color = esc(t.get("label_backdrop", "#000000"))
    for idx, p in enumerate(ordered_projects):
        label_text = p["label"]
        box_w = max(84.0, len(label_text) * 7.4 + 22.0)
        box_h = 24.0
        box_x = round(p["x"] - box_w / 2.0, 1)
        label_y = round(p["y"] + p["r"] + 21.0, 1)
        box_y = round(label_y - 16.0, 1)
        lines.extend([
            f'  <g class="pop" style="animation-delay:{0.20 + idx * 0.05:.2f}s;transform-origin:{round(p["x"])}px {round(p["y"])}px">',
            f'    <circle cx="{p["x"]:g}" cy="{p["y"]:g}" r="{p["halo_r"]:g}" fill="{esc(p["color"])}" opacity=".18" />',
            f'    <circle cx="{p["x"]:g}" cy="{p["y"]:g}" r="{p["r"]:g}" fill="{esc(p["color"])}" />',
            f'    <rect x="{box_x:g}" y="{box_y:g}" width="{box_w:g}" height="{box_h:g}" rx="8" fill="{pill_color}" fill-opacity=".45" filter="url(#{esc(blur_id)})" />',
            f'    <text x="{p["x"]:g}" y="{label_y:g}" font-family="-apple-system,BlinkMacSystemFont,\'Segoe UI\',\'Helvetica Neue\',sans-serif" font-size="12.5" font-weight="600" fill="{title_color}" text-anchor="middle">{esc(label_text)}</text>',
            "  </g>",
        ])

    lines.append(f'  <circle cx="{cx:g}" cy="{cy:g}" r="{pulse_r:g}" fill="none" stroke="{esc(t.get("pulse", "#E2211C"))}" stroke-opacity=".55" class="pulse" style="transform-origin:{cx:g}px {cy:g}px" />')
    if avatar_uri:
        lines.append(f'  <image href="{esc(avatar_uri)}" x="{cx - av_r:g}" y="{cy - av_r:g}" width="{av_r * 2:g}" height="{av_r * 2:g}" clip-path="url(#{esc(clip_id)})" preserveAspectRatio="xMidYMid slice" />')

    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate customizable Project Map SVG.")
    parser.add_argument("--config", default="assets/map-graph.config.json")
    parser.add_argument("--output", default="assets/map-graph.svg")
    parser.add_argument("--theme", default=None)
    args = parser.parse_args()

    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    svg = render_svg(config, theme_name=args.theme)
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(svg, encoding="utf-8")
    print(f"Generated {out} ({len(svg.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
