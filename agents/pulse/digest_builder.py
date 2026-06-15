"""
Digest builder for PULSE.
Formats Etsy + Meta stats into a daily email digest (Markdown + HTML).
"""

from datetime import datetime


def build_digest(date: str, etsy: dict, meta: dict) -> tuple[str, str]:
    """
    Build the daily digest in both Markdown and HTML.
    Returns (markdown_str, html_str).
    """
    etsy_err = etsy.get("error")
    meta_err = meta.get("error")

    md_lines = [
        f"# 📊 PULSE Daily Digest — {date}",
        f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M CT')}",
        "",
        "---",
        "",
        "## 🛍️ Etsy Performance",
        "",
    ]

    if etsy_err:
        md_lines.append(f"⚠️ **Error fetching Etsy stats:** {etsy_err}")
    else:
        md_lines += [
            f"| Metric | Value |",
            f"|---|---|",
            f"| Orders | {etsy.get('orders', 0)} |",
            f"| Revenue | ${etsy.get('revenue', 0):.2f} |",
            f"| Views | {etsy.get('views', 0):,} |",
            f"| Visits | {etsy.get('visits', 0):,} |",
            f"| Conversion Rate | {etsy.get('conversion_rate', 0):.1f}% |",
        ]

    md_lines += [
        "",
        "---",
        "",
        "## 📱 Meta Ads Performance",
        "",
    ]

    if meta_err and meta.get("spend", 0) == 0:
        md_lines.append("ℹ️ **No active Meta Ads campaigns** — or Meta Business Suite not yet configured.")
        md_lines.append("See SETUP-GUIDE.md → Step 2 to connect Meta.")
    else:
        md_lines += [
            f"| Metric | Value |",
            f"|---|---|",
            f"| Spend | ${meta.get('spend', 0):.2f} |",
            f"| Impressions | {meta.get('impressions', 0):,} |",
            f"| Clicks | {meta.get('clicks', 0):,} |",
            f"| CTR | {meta.get('ctr', 0):.2f}% |",
            f"| CPC | ${meta.get('cpc', 0):.2f} |",
            f"| Purchases | {meta.get('purchases', 0)} |",
            f"| ROAS | {meta.get('roas', 0):.2f}x |",
        ]

    # Net summary
    etsy_rev = etsy.get("revenue", 0)
    meta_spend = meta.get("spend", 0)
    net = etsy_rev - meta_spend

    md_lines += [
        "",
        "---",
        "",
        "## 💰 Net Summary",
        "",
        f"| | |",
        f"|---|---|",
        f"| Etsy Revenue | ${etsy_rev:.2f} |",
        f"| Meta Spend | -${meta_spend:.2f} |",
        f"| **Net** | **${net:.2f}** |",
        "",
        "---",
        "",
        "_Next digest: Tomorrow 7 AM CT_",
        "_Sent by PULSE v1.0 | FocusFlow Marketing Suite_",
    ]

    md = "\n".join(md_lines)

    # Simple HTML wrapper
    html = f"""
    <html><body style="font-family:Arial,sans-serif;max-width:600px;margin:auto;padding:20px;">
    <pre style="white-space:pre-wrap;font-size:14px;">{md}</pre>
    </body></html>
    """

    return md, html
