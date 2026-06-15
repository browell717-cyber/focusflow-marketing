"""
Report builder for SCOUT.
Takes raw research data and formats it as a clean Markdown report.
"""

from datetime import datetime


def build_report(week: str, research: dict) -> str:
    """Build the weekly SCOUT research report as Markdown."""

    lines = [
        f"# ⚡ SCOUT Weekly Report — {week}",
        f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M CT')}",
        f"**Agent:** SCOUT v1.0 | FocusFlow Marketing Suite",
        "",
        "---",
        "",
        "## Executive Summary",
        "",
        "Keyword research across Etsy, Pinterest, and Google Trends.",
        "Top opportunities sorted by competition gap and demand signal.",
        "",
        "---",
        "",
    ]

    for niche, data in research.items():
        lines.append(f"## 🔍 Niche: {niche}")
        lines.append("")

        # ── Etsy ──
        etsy = data.get("etsy") or []
        lines.append("### Etsy — Top Listings")
        if etsy:
            lines.append("| Title | Price | Views | Favorites |")
            lines.append("|---|---|---|---|")
            for item in etsy[:5]:
                title = item["title"][:50].replace("|", "-")
                lines.append(
                    f"| [{title}]({item['url']}) | ${item['price']:.2f} "
                    f"| {item['views']:,} | {item['favorites']:,} |"
                )
            avg_price = sum(i["price"] for i in etsy) / len(etsy)
            lines.append(f"\n**Avg price:** ${avg_price:.2f} | "
                         f"**Top favorites:** {max(i['favorites'] for i in etsy):,}")
        else:
            lines.append("_No Etsy data — API may need attention._")
        lines.append("")

        # ── Pinterest ──
        pins = data.get("pinterest") or []
        lines.append("### Pinterest — Top Pins")
        if pins:
            lines.append("| Title | Saves |")
            lines.append("|---|---|")
            for pin in pins[:5]:
                title = (pin["title"] or pin["description"][:40]).replace("|", "-")
                lines.append(f"| {title} | {pin['save_count']:,} |")
        else:
            lines.append("_No Pinterest data — API may need attention._")
        lines.append("")

        # ── Google Trends ──
        google = data.get("google") or {}
        lines.append("### Google Trends")
        rising = google.get("rising_queries", [])
        top = google.get("top_queries", [])
        if rising:
            lines.append(f"**Rising:** {', '.join(rising)}")
        if top:
            lines.append(f"**Top:** {', '.join(top)}")
        if not rising and not top:
            lines.append("_No Google Trends data — check SERPAPI_KEY._")
        lines.append("")
        lines.append("---")
        lines.append("")

    lines += [
        "## Action Items",
        "",
        "Based on this week's research, CREATOR agent will prioritize:",
        "",
        "- [ ] Generate content for highest-save Pinterest niches",
        "- [ ] Update Etsy tags to match rising Google queries",
        "- [ ] Create new product variants in top-performing niches",
        "",
        "_Next report: Next Monday 6 AM CT_",
    ]

    return "\n".join(lines)
