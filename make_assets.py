"""Regenerate the original portfolio SVG artwork."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "assets"
NAVY = "#101d32"
WHITE = "#f8faff"
SLATE = "#bac8da"
BLUE = "#9fc3f1"
LINE = "#354963"
COVERS = {
    "revenue": ("Property performance", "Occupancy, room rates and operating margin", "revenue"),
    "distribution": ("Booking distribution", "Channel mix, cancellations and commissions", "distribution"),
    "housekeeping": ("Housekeeping", "Task mix, productive time and room readiness", "operations"),
    "forecast": ("Demand forecasting", "Room revenue and occupancy forecasts", "forecast"),
    "data-quality": ("Data quality", "Validation, reporting marts and automated tests", "data"),
    "business-analysis": ("Business analysis", "Requirements, acceptance and executive decisions", "analysis"),
}
MOTIFS = {
    "revenue": '<path d="M25 147V30m0 117h192M47 124l38-28 34 9 43-44 49-26"/><path d="M47 135v-11m39 11V96m33 39v-30m43 30V61m49 74V35" opacity=".45"/>',
    "distribution": '<path d="M31 34h44v30H31zm0 70h44v30H31zm133-35h44v30h-44zM75 49h38v70H75m38-35h51"/><circle cx="113" cy="84" r="6" fill="#101d32"/>',
    "operations": '<path d="M32 38h178v107H32zM32 61h178M88 61v84m62-84v84M32 103h178"/><path d="m49 79 6 6 13-14m37 52 6 6 13-14m44-36 6 6 13-14"/>',
    "forecast": '<path d="M25 147V30m0 117h192M42 126l30-21 25 11 28-34"/><path d="m125 82 29 14 23-35 34-20" stroke-dasharray="7 7"/><path d="M125 53v82" opacity=".45"/>',
    "data": '<ellipse cx="119" cy="43" rx="82" ry="21"/><path d="M37 43v83c0 28 164 28 164 0V43M37 84c0 28 164 28 164 0M37 105c0 28 164 28 164 0"/>',
    "analysis": '<path d="M55 24h92l36 36v95H55zm92 0v36h36M78 77h60m-60 23h82m-82 23h82"/>',
}
ICONS = {
    "python": '<path d="m9 6-5 6 5 6m6-12 5 6-5 6m-2-13-2 14"/>',
    "sql": '<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v12c0 4 14 4 14 0V6M5 12c0 4 14 4 14 0"/>',
    "pandas-numpy": '<path d="M4 4h16v16H4zm0 5h16M4 15h16M9 4v16m6-16v16"/>',
    "streamlit": '<path d="M4 5h16v14H4zm3 10 4-5 3 3 3-4"/>',
    "power-bi": '<path d="M4 19h16M6 15v-4m6 4V8m6 7V5"/>',
    "github-actions": '<path d="M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zm-4-9 3 3 5-6"/>',
}


def svg(path, width, height, content, title):
    path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img"><title>{escape(title)}</title>{content}</svg>\n')


def motif(name, at):
    return f'<g transform="{at}" fill="none" stroke="{BLUE}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{MOTIFS[name]}</g>'


def label(x, y, text, size, color, serif=False):
    family = "Georgia, serif" if serif else "Arial, sans-serif"
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" fill="{color}">{escape(text)}</text>'


def panel(w, h):
    return f'<rect width="{w}" height="{h}" fill="{NAVY}"/><rect x="16" y="16" width="{w-32}" height="{h-32}" fill="none" stroke="{LINE}"/>'


svg(ROOT / "profile-banner.svg", 1200, 300, panel(1200, 300)
    + '<path d="M64 76h54" stroke="#9fc3f1" stroke-width="2"/>'
    + label(64, 157, "Ram Prabhas Muppavarapu", 56, WHITE, True)
    + label(67, 215, "Business analysis, data engineering & business intelligence", 24, SLATE)
    + motif("revenue", "translate(892 54) scale(.94)"), "Ram Prabhas Muppavarapu")
for name, (title, subtitle, shape) in COVERS.items():
    svg(ROOT / "covers" / f"{name}.svg", 840, 360, panel(840, 360)
        + label(52, 91, "HOTEL REVENUE & OPERATIONS", 17, BLUE)
        + label(52, 177, title, 42, WHITE, True)
        + label(53, 222, subtitle, 19, SLATE)
        + motif(shape, "translate(550 117) scale(1.02)"), title)
for name, path in ICONS.items():
    svg(ROOT / "icons" / f"{name}.svg", 40, 40,
        f'<rect x="1" y="1" width="38" height="38" rx="8" fill="{NAVY}" stroke="{LINE}"/>'
        f'<g transform="translate(8 8)" fill="none" stroke="{BLUE}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{path}</g>',
        name.replace("-", " "))
for name, kicker, lines, subtitle, shape in [
    ("profile", "PORTFOLIO", ("Ram Prabhas", "Muppavarapu"), "Business analysis · Data engineering · BI", "analysis"),
    ("hotel-analytics", "SYNTHETIC ANALYTICS CASE STUDY", ("Hotel Revenue &", "Operations Analytics"), "Python, SQL, Streamlit and a Power BI implementation guide", "revenue"),
]:
    svg(ROOT / "social" / f"{name}.svg", 1280, 640, panel(1280, 640)
        + '<path d="M88 119h66" stroke="#9fc3f1" stroke-width="2"/>'
        + label(88, 168, kicker, 23, BLUE)
        + label(84, 299, lines[0], 75, WHITE, True)
        + label(84, 389, lines[1], 75, WHITE, True)
        + label(88, 481, subtitle, 28, SLATE)
        + motif(shape, "translate(900 191) scale(1.23)"), " ".join(lines))
svg(ROOT / "avatar.svg", 512, 512,
    f'<rect width="512" height="512" fill="{NAVY}"/><circle cx="256" cy="256" r="190" fill="none" stroke="{LINE}" stroke-width="3"/>'
    '<path d="M199 324h114" stroke="#9fc3f1" stroke-width="3"/>'
    + label(112, 286, "RPM", 130, WHITE, True), "RPM monogram")
