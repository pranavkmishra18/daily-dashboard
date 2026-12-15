#!/usr/bin/env python3
"""Run daily.py and publish its terminal output as a responsive HTML dashboard."""
from datetime import datetime
from html import escape
from pathlib import Path
import subprocess
import sys
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "docs" / "index.html"


def main():
    result = subprocess.run(
        [sys.executable, str(ROOT / "daily.py")],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if result.returncode:
        details = (result.stdout or "") + "\n" + (result.stderr or "")
        raise SystemExit("daily.py failed; no new page was published.\n" + details[-6000:])

    dashboard_text = result.stdout.strip()
    if not dashboard_text:
        raise SystemExit("daily.py returned no output.")

    timestamp = datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%d %b %Y, %I:%M %p IST")
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#faf7f0">
<meta name="description" content="Personal daily markets, portfolio and global indicators dashboard.">
<title>Pranav | Daily Dashboard</title>
<style>
:root{{--bg:#faf7f0;--panel:#fffdf8;--surface:#f3ede0;--line:#ddd6c7;--text:#111111;--muted:#4a4a4a;--accent:#1f4e79}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--text);font-family:Inter,ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;min-height:100vh}}
.wrap{{width:min(1600px,calc(100% - 36px));margin:auto;padding:34px 0 52px}}
.top{{display:flex;align-items:center;justify-content:space-between;gap:18px;flex-wrap:wrap;margin-bottom:22px}}
.eyebrow{{color:var(--accent);text-transform:uppercase;letter-spacing:.16em;font-size:12px;font-weight:750}}
h1{{margin:6px 0 5px;font-size:clamp(30px,4vw,44px);letter-spacing:-.04em;color:var(--text)}}
.sub{{color:var(--muted);font-size:15px}}
.stamp{{border:1px solid var(--line);background:var(--surface);padding:11px 15px;border-radius:12px;color:var(--muted);font-size:11px;letter-spacing:.08em}}
.stamp strong{{color:var(--text);display:block;font-size:14px;letter-spacing:0;margin-top:4px}}
.notice{{border:1px solid var(--line);background:var(--surface);border-radius:12px;padding:13px 16px;color:#2b2b2b;font-size:14px;line-height:1.55;margin-bottom:18px}}
.panel{{border:1px solid var(--line);background:var(--panel);border-radius:16px;overflow:hidden;box-shadow:0 8px 28px rgba(0,0,0,.06)}}
.panel-head{{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:16px 20px;border-bottom:1px solid var(--line);background:var(--surface)}}
.panel-head h2{{margin:0;font-size:14px;letter-spacing:.08em;color:var(--text)}}
.status{{color:#1b7a43;font-size:12px;font-weight:700;letter-spacing:.1em}}
.scroll{{overflow-x:auto;padding:20px 22px 24px}}
pre{{margin:0;color:#111111;font:15px/1.75 ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace;white-space:pre}}
footer{{color:var(--muted);font-size:13px;margin-top:18px;line-height:1.6}}
@media(max-width:650px){{.wrap{{width:calc(100% - 20px);padding-top:22px}}.scroll{{padding:14px 12px 18px}}pre{{font-size:12.5px;line-height:1.65}}.panel-head{{padding:14px}}}}
</style>
</head>
<body>
<main class="wrap">
<header class="top">
<div><div class="eyebrow">Personal intelligence</div><h1>Daily Dashboard</h1><div class="sub">Markets · Portfolio · Commodities · Global indicators</div></div>
<div class="stamp">LAST GENERATED<strong>{escape(timestamp)}</strong></div>
</header>
<div class="notice">This is a manually refreshed daily snapshot, not a real-time trading terminal. Quotes and indicators depend on third-party data providers and may be delayed or unavailable.</div>
<section class="panel">
<div class="panel-head"><h2>DAILY MARKET &amp; WORLD BRIEFING</h2><span class="status">● GENERATED</span></div>
<div class="scroll"><pre>{escape(dashboard_text)}</pre></div>
</section>
<footer>Refresh manually from the GitHub Actions tab. Verify prices with your broker before making investment decisions.</footer>
</main>
</body>
</html>
"""
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(page, encoding="utf-8")
    print(f"Created {OUTPUT}")


if __name__ == "__main__":
    main()
