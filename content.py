# Talentful case study: Principal GTM Recruiter. Used by app.py (Streamlit) and build_preview.py.
INK, CORAL, LILAC, MINT, PALE = "#000000", "#C9A646", "#8C6D1F", "#E6C766", "#141414"
COLS = ["ink", "coral", "lilac", "mint"]
HEX = {"ink": INK, "coral": CORAL, "lilac": LILAC, "mint": MINT}

CSS = f"""
.cs {{ font-family:'Helvetica Neue', Arial, sans-serif; color:#1F1E2E; max-width:1150px; margin:0 auto; }}
.cs p, .cs li {{ line-height:1.6; color:#1F1E2E; }}
.cs .banner {{ background:{INK}; border-radius:14px 14px 0 0; padding:1.9rem 2.2rem 1.6rem; position:relative; overflow:hidden; }}
.cs .stripe {{ height:6px; background:linear-gradient(90deg,#8C6D1F,#E6C766,#8C6D1F); border-radius:0 0 14px 14px; margin-bottom:1.2rem; }}
.cs .tag {{ display:inline-block; background:#7C3AED; color:#FFFFFF; font-weight:800; font-size:0.95rem; letter-spacing:0.06em; text-transform:uppercase; padding:0.35rem 0.8rem; border-radius:6px; }}
.cs .btitle {{ color:#FFFFFF; font-size:2.1rem; font-weight:800; margin:0.8rem 0 0.4rem; line-height:1.2; max-width:680px; }}
.cs .btitle .co {{ color:#C4B5FD; }}
.cs .bsub {{ color:#D6CCF2; font-size:1.05rem; max-width:660px; }}
.cs .by {{ color:#FFFFFF; margin-top:1rem; font-size:0.95rem; }}
.cs .by a {{ color:#C4B5FD; text-decoration:none; font-weight:700; }}
.cs .orbs {{ position:absolute; right:30px; top:26px; width:280px; height:150px; }}
.cs .orb {{ position:absolute; border-radius:50%; }}
.cs .kpis {{ display:grid; grid-template-columns:repeat(4,1fr); gap:0.9rem; margin:0 0 1.2rem; }}
.cs .kpi {{ background:{PALE}; border-top:6px solid {CORAL}; border-radius:8px; padding:0.9rem 1rem; }}
.cs .kpi .v {{ font-size:1.7rem; font-weight:800; color:{INK}; }}
.cs .kpi .l {{ font-size:0.85rem; color:#5A5870; }}
.cs .nav {{ display:flex; flex-wrap:wrap; gap:0.45rem; margin:0 0 1.4rem; }}
.cs .nav a {{ text-decoration:none; font-weight:700; font-size:0.86rem; padding:0.5rem 0.85rem; border-radius:8px; color:#FFFFFF; }}
.cs .c-ink {{ background:{INK}; color:#FFFFFF; }} .cs .c-coral {{ background:{CORAL}; color:#FFFFFF; }}
.cs .c-lilac {{ background:{LILAC}; color:#FFFFFF; }} .cs .c-mint {{ background:{MINT}; color:#FFFFFF; }}
.cs .nav a.c-ink, .cs .nav a.c-coral, .cs .nav a.c-lilac, .cs .nav a.c-mint {{ color:#FFFFFF; }}
.cs .block {{ border:1px solid #E4DCFA; border-radius:12px; overflow:hidden; margin:0 0 1.6rem; background:#FFFFFF; scroll-margin-top:70px; }}
.cs .bh {{ padding:0.7rem 1.1rem; font-weight:800; font-size:1.05rem; color:#FFFFFF; }}
.cs .bh small {{ display:block; font-weight:700; font-size:0.72rem; letter-spacing:0.12em; opacity:0.85; }}
.cs .bb {{ padding:1rem 1.2rem 1.1rem; }}
.cs .cards {{ display:grid; grid-template-columns:repeat(3,1fr); gap:0.8rem; margin:0.4rem 0 0.9rem; }}
.cs .cards.two {{ grid-template-columns:repeat(2,1fr); }}
.cs .cards.four {{ grid-template-columns:repeat(4,1fr); }}
.cs .card {{ background:#FFFFFF; border:1px solid #ECEAF5; border-top:5px solid {LILAC}; border-radius:8px; padding:0.8rem 0.9rem; }}
.cs .card.t-coral {{ border-top-color:{CORAL}; }} .cs .card.t-mint {{ border-top-color:{MINT}; }} .cs .card.t-ink {{ border-top-color:{INK}; }}
.cs .card h4 {{ margin:0 0 0.35rem; font-size:0.98rem; color:{INK}; }}
.cs .card div, .cs .card li {{ font-size:0.9rem; color:#3D3B52; }}
.cs .card ul {{ margin:0; padding-left:1.1rem; }}
.cs table.t {{ width:100%; border-collapse:collapse; margin:0.3rem 0 0.9rem; font-size:0.92rem; }}
.cs table.t th {{ background:{INK}; color:#FFFFFF; text-align:left; padding:0.55rem 0.7rem; }}
.cs table.t td {{ border-bottom:1px solid #EEE; padding:0.55rem 0.7rem; vertical-align:top; color:#1F1E2E; }}
.cs table.t tr:nth-child(even) td {{ background:{PALE}; }}
.cs .note {{ background:#F1EBFF; border-left:5px solid {CORAL}; padding:0.75rem 1rem; border-radius:6px; margin:0.5rem 0 0; color:#3B1A72; }}
.cs .code {{ background:#F7F6FC; border:1px solid #E4DCFA; border-radius:6px; padding:0.6rem 0.8rem; font-family:Menlo,Consolas,monospace; font-size:0.82rem; color:#2A2548; white-space:pre-wrap; margin:0.3rem 0 0.8rem; }}
.cs .lbl {{ font-weight:800; font-size:0.85rem; color:{LILAC}; margin-top:0.4rem; }}
.cs .bars {{ margin:0.4rem 0 0.9rem; }}
.cs .brow {{ display:grid; grid-template-columns:170px 1fr 70px; gap:0.6rem; align-items:center; margin:0.3rem 0; font-size:0.9rem; }}
.cs .btrack {{ background:#ECE6FB; border-radius:6px; height:20px; overflow:hidden; }}
.cs .bfill {{ height:20px; border-radius:6px; background:linear-gradient(90deg,{LILAC},{CORAL}); }}
.cs .flow {{ display:flex; flex-wrap:wrap; gap:0.4rem; align-items:center; margin:0.4rem 0 0.9rem; }}
.cs .step {{ background:{PALE}; border:1px solid #D9CCF8; border-radius:8px; padding:0.45rem 0.7rem; font-weight:700; font-size:0.86rem; color:{INK}; }}
.cs .arr {{ color:{CORAL}; font-weight:800; }}
.cs .pb {{ background:{INK}; border-radius:10px; padding:1rem 1.2rem; color:#FFFFFF; margin:0.3rem 0 0.9rem; }}
.cs .pb b, .cs .pb li, .cs .pb p {{ color:#FFFFFF; }}
.cs .pb a {{ color:#C4B5FD; font-weight:800; text-decoration:none; }}
.cs .footer {{ background:{INK}; color:#D6CCF2; text-align:center; font-size:0.85rem; padding:0.8rem; border-radius:10px; margin-top:0.6rem; }}
.cs .footer a {{ color:#C4B5FD; text-decoration:none; }}
@media (max-width:800px) {{ .cs .kpis, .cs .cards, .cs .cards.four {{ grid-template-columns:repeat(2,1fr); }} .cs .orbs {{ display:none; }} .cs .btitle {{ font-size:1.6rem; }} .cs .brow {{ grid-template-columns:110px 1fr 55px; }} }}
"""


DARK = """
.cs { color:#E5E4E2; }
.cs p, .cs li, .cs div { color:#E5E4E2; }
.cs b, .cs strong { color:#FFFFFF; }
.cs .banner { background:radial-gradient(ellipse at top right,#1A1A1A 0%,#000000 60%); border:1px solid #3B3320; border-bottom:none; }
.cs .tag { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%) !important; color:#1A1200 !important; }
.cs .btitle { color:#FFFFFF; }
.cs .btitle .co { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .bsub { color:#C9C9CC; } .cs .by, .cs .by b { color:#F4F4F6; } .cs .by a { color:#E8C872; }
.cs .stripe { background:linear-gradient(90deg,#AA771C,#FCF6BA,#B38728,#E5E4E2,#C0C0C4,#FBF5B7,#AA771C) !important; height:6px; }
.cs .kpi { background:#0E0E0E; border:1px solid #2A2A2A; border-top:4px solid #BF953F; }
.cs .kpi:nth-child(even) { border-top-color:#C0C0C4; }
.cs .kpi .v { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .kpi:nth-child(even) .v { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .kpi .l { color:#B4B5B9; }
.cs .nav a { color:#111111 !important; font-weight:800; border:none; }
.cs .nav a.c-ink, .cs .nav a.c-lilac { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); }
.cs .nav a.c-coral, .cs .nav a.c-mint { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); }
.cs .block { background:#0A0A0A; border:1px solid #2B2618; }
.cs .bh, .cs .bh small { color:#111111; }
.cs .bh.c-coral, .cs .bh.c-mint { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); }
.cs .bh.c-ink, .cs .bh.c-lilac { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); border-bottom:none; }
.cs .card { background:#121212; border:1px solid #2A2A2A; border-top:3px solid #BF953F; }
.cs .card:nth-child(even) { border-top-color:#C0C0C4; }
.cs .card h4 { color:#E8C872; } .cs .card:nth-child(even) h4 { color:#E5E4E2; }
.cs .card div, .cs .card li { color:#D4D4D6; }
.cs table.t thead tr { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); }
.cs table.t th { background:transparent; color:#1A1200; }
.cs table.t td { color:#E5E4E2; border-bottom:1px solid #26231A; background:#0A0A0A; }
.cs table.t tr:nth-child(even) td { background:#141414; }
.cs .note { background:#141109; border-left:4px solid #BF953F; color:#F3E3B0; }
.cs .code { background:#111111; border:1px solid #3A3A3E; color:#E5E4E2; }
.cs .lbl { color:#C0C0C4; }
.cs .step { background:#141414; border:1px solid #BF953F; color:#F4F4F6; } .cs .arr { color:#E8C872; }
.cs .pb { background:#0E0E0E; border:1px solid #C0C0C4; } .cs .pb a { color:#E8C872; }
.cs .footer { background:#000000; border:1px solid #3B3320; color:#B4B5B9; } .cs .footer a { color:#E8C872; }
.cs .orb { opacity:0.95; }
.cs .btitle .pl { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .card h4 { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .card:nth-child(even) h4 { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .lbl { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .stripe { background:linear-gradient(90deg,#AA771C,#FCF6BA,#B38728,#70737A,#FFFFFF,#8D9096,#FBF5B7,#AA771C) !important; }
.cs .kpi:nth-child(even) { border-top-color:#A7A9AE; }
.cs .card:nth-child(even) { border-top-color:#A7A9AE; }
.cs .ctag { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%) !important; color:#111 !important; margin-top:8px; font-size:0.85rem; }
.cs .letter { background:#0D0D0D; border:1px solid #2B2618; border-left:4px solid #BF953F; border-radius:6px; padding:1.1rem 1.3rem; font-family:Georgia,"Times New Roman",serif; font-size:0.95rem; line-height:1.6; color:#E5E4E2; white-space:pre-wrap; margin:0.3rem 0 0.9rem; }
.cs .chartgrid { display:grid; gap:14px; margin:0.6rem 0 1rem; }
.cs .chartgrid.c2 { grid-template-columns:1fr 1fr; } .cs .chartgrid.c1 { grid-template-columns:1fr; }
.cs .chartgrid.c1 svg { max-width:620px; display:block; }
.cs .chart { background:#0E0E0E; border:1px solid #2B2618; border-radius:10px; padding:14px 16px 10px; }
.cs .chart .ct { font-weight:800; font-size:0.98rem; margin-bottom:8px; background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .chart .cs-src { font-size:0.72rem; color:#8D9096; margin-top:6px; }
.cs .stats { display:grid; grid-template-columns:repeat(4,1fr); gap:12px; margin:0.6rem 0 1rem; }
.cs .stat { background:#0E0E0E; border:1px solid #2A2A2A; border-top:3px solid #BF953F; border-radius:10px; padding:14px; }
.cs .stat:nth-child(even) { border-top-color:#A7A9AE; }
.cs .stat .sv { font-size:2rem; font-weight:900; background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .stat:nth-child(even) .sv { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .stat .sl { color:#E5E4E2; font-size:0.86rem; margin-top:2px; } .cs .stat .ss { color:#8D9096; font-size:0.7rem; margin-top:6px; }
@media (max-width:800px) { .cs .chartgrid.c2 { grid-template-columns:1fr; } .cs .stats { grid-template-columns:repeat(2,1fr); } }
.cs .btrack { background:#161616 !important; } .cs .bfill { background:linear-gradient(90deg,#8A6418,#BF953F,#FCF6BA) !important; } .cs .brow { color:#E5E4E2; }
.cs .orb.og { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%) !important; } .cs .orb.op { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%) !important; }
.cs .orb.rg { border-color:#BF953F !important; } .cs .orb.rp { border-color:#C8CACE !important; }
.cs .orbs { width:320px !important; height:230px !important; top:14px !important; right:28px !important; }
.cs .ag-flow { animation:agflow 1.2s linear infinite; }
@keyframes agflow { to { stroke-dashoffset:-18; } }
.cs .ag-orbit { transform-origin:160px 100px; animation:agspin 24s linear infinite; }
@keyframes agspin { to { transform:rotate(360deg); } }
.cs .ag-pulse { transform-origin:160px 100px; animation:agpulse 3s ease-in-out infinite; }
@keyframes agpulse { 0%,100% { opacity:.55; transform:scale(.92); } 50% { opacity:1; transform:scale(1.08); } }
.cs .ag-cap { text-align:center; font-size:.68rem; letter-spacing:.14em; text-transform:uppercase; font-weight:700; color:#C8CACE; margin-top:2px; }
"""
CSS = CSS + DARK.replace("{","{").replace("}","}")

def orb(x, y, d, cls, ring=False):
    s = "border:5px solid;background:transparent;" if ring else ""
    return f'<div class="orb {cls}" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;{s}"></div>'

ORBS = ("<div class=\"orbs\">"
 '<svg viewBox="0 0 320 210" width="320" height="210" xmlns="http://www.w3.org/2000/svg">'
 '<defs>'
 '<linearGradient id="gG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#AA771C"/><stop offset=".25" stop-color="#BF953F"/><stop offset=".5" stop-color="#FCF6BA"/><stop offset=".75" stop-color="#B38728"/><stop offset="1" stop-color="#FBF5B7"/></linearGradient>'
 '<linearGradient id="gP" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#70737A"/><stop offset=".3" stop-color="#A7A9AE"/><stop offset=".5" stop-color="#FFFFFF"/><stop offset=".75" stop-color="#8D9096"/><stop offset="1" stop-color="#F2F3F5"/></linearGradient>'
 '<radialGradient id="gGlow"><stop offset="0" stop-color="#FCF6BA" stop-opacity=".45"/><stop offset="1" stop-color="#BF953F" stop-opacity="0"/></radialGradient>'
 '</defs>'
 '<circle cx="160" cy="100" r="62" fill="url(#gGlow)" class="ag-pulse"/>'
 '<circle cx="160" cy="100" r="48" fill="none" stroke="url(#gP)" stroke-width="1" stroke-dasharray="2 6" class="ag-orbit"/>'
 + "".join(f'<line x1="160" y1="100" x2="{x}" y2="{y}" stroke="url(#gG)" stroke-width="1.6" stroke-dasharray="4 5" class="ag-flow"/>' for x,y in [(48,34),(272,34),(298,140),(160,188),(22,140)])
 + "".join(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#A7A9AE" stroke-opacity=".35" stroke-width="1"/>' for a,b,c,d in [(48,34),(272,34)] and [(48,34,272,34),(272,34,298,140),(298,140,160,188),(160,188,22,140),(22,140,48,34)])
 + "".join(f'<g><circle cx="{x}" cy="{y}" r="21" fill="url(#gP)" stroke="#000" stroke-width="1.5"/><text x="{x}" y="{y+3}" text-anchor="middle" font-size="7.6" font-weight="800" fill="#111" font-family="Inter,Arial,sans-serif" letter-spacing=".4">{t}</text></g>' for x,y,t in [(48,34,"MAP"),(272,34,"SOURCE"),(298,140,"SCREEN"),(160,188,"ENGAGE"),(22,140,"BRIEF")])
 + '<polygon points="160,68 188,84 188,116 160,132 132,116 132,84" fill="url(#gG)" stroke="#000" stroke-width="2"/>'
 '<text x="160" y="98" text-anchor="middle" font-size="9" font-weight="900" fill="#1A1200" font-family="Inter,Arial,sans-serif" letter-spacing=".6">HUMAN</text>'
 '<text x="160" y="110" text-anchor="middle" font-size="7" font-weight="700" fill="#1A1200" font-family="Inter,Arial,sans-serif">DECIDES</text>'
 '</svg>'
 '<div class="ag-cap">Human-led &middot; agent-powered</div>'
 "</div>")

def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{v}</td>" for v in row) + "</tr>" for row in rows)
    return f'<table class="t"><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table>'

def cards(items, cls=""):
    tc = ["t-lilac", "t-coral", "t-mint", "t-ink"]
    return f'<div class="cards {cls}">' + "".join(
        f'<div class="card {tc[i % 4]}"><h4>{t}</h4><div>{b}</div></div>' for i, (t, b) in enumerate(items)) + "</div>"

def ul(items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def note(t): return f'<div class="note">{t}</div>'
def p(t): return f"<p>{t}</p>"
def letter(label, t): return f'<div class="lbl">{label}</div><div class="letter">{t}</div>'
def code(label, t): return f'<div class="lbl">{label}</div><div class="code">{t}</div>'
def flow(steps): return '<div class="flow">' + '<span class="arr">→</span>'.join(f'<span class="step">{s}</span>' for s in steps) + "</div>"
def bars(rows): return '<div class="bars">' + "".join(
    f'<div class="brow"><div>{l}</div><div class="btrack"><div class="bfill" style="width:{w}%"></div></div><div><b>{v}</b></div></div>' for l, w, v in rows) + "</div>"

# ---------- charts (pure SVG, gold and platinum) ----------
_GDEF = ('<defs><linearGradient id="cg{n}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#8A6418"/><stop offset=".45" stop-color="#BF953F"/><stop offset=".8" stop-color="#FCF6BA"/><stop offset="1" stop-color="#D9B45A"/></linearGradient>'
         '<linearGradient id="cp{n}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#5E6168"/><stop offset=".5" stop-color="#A7A9AE"/><stop offset=".85" stop-color="#FFFFFF"/><stop offset="1" stop-color="#C8CACE"/></linearGradient>'
         '<linearGradient id="hg{n}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8A6418"/><stop offset=".6" stop-color="#BF953F"/><stop offset="1" stop-color="#FCF6BA"/></linearGradient>'
         '<linearGradient id="hp{n}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5E6168"/><stop offset=".6" stop-color="#A7A9AE"/><stop offset="1" stop-color="#F4F4F6"/></linearGradient></defs>')
_cid = [0]
def _n():
    _cid[0] += 1; return _cid[0]
_FONT = 'font-family="Inter,Arial,sans-serif"'

def chart(title, svg, source):
    return (f'<div class="chart"><div class="ct">{title}</div>{svg}'
            f'<div class="cs-src">Source: {source}</div></div>')

def charts(*items, cols=2):
    return f'<div class="chartgrid c{cols}">' + "".join(items) + "</div>"

def vbar(data, unit="", fmt="{:.2f}", dashed_last=False, w=520, h=260):
    n = _n(); pad_l, pad_b, pad_t = 20, 40, 30
    mx = max(v for _, v in data) * 1.15
    bw = (w - pad_l * 2) / len(data)
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n)]
    for g in range(1, 4):
        y = pad_t + (h - pad_t - pad_b) * g / 4
        out.append(f'<line x1="{pad_l}" y1="{y:.0f}" x2="{w-pad_l}" y2="{y:.0f}" stroke="#2A2A2A" stroke-width="1"/>')
    for i, (lab, v) in enumerate(data):
        bh = (h - pad_t - pad_b) * v / mx; x = pad_l + i * bw + bw * 0.18; y = h - pad_b - bh
        last = dashed_last and i == len(data) - 1
        fill = f'url(#cp{n})' if last else f'url(#cg{n})'
        dash = ' stroke="#F4F4F6" stroke-dasharray="5 4" stroke-width="1.5" fill-opacity=".55"' if last else ''
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{bw*0.64:.0f}" height="{bh:.0f}" rx="4" fill="{fill}"{dash}/>')
        out.append(f'<text x="{x+bw*0.32:.0f}" y="{y-8:.0f}" text-anchor="middle" font-size="15" font-weight="800" fill="#F4F4F6" {_FONT}>{unit}{fmt.format(v)}</text>')
        out.append(f'<text x="{x+bw*0.32:.0f}" y="{h-pad_b+20:.0f}" text-anchor="middle" font-size="12.5" fill="#B4B5B9" {_FONT}>{lab}</text>')
    out.append(f'<line x1="{pad_l}" y1="{h-pad_b}" x2="{w-pad_l}" y2="{h-pad_b}" stroke="#55565B"/>')
    return "".join(out) + "</svg>"

def hbar(data, suffix="", w=520, row=40, label_w=190):
    n = _n(); h = row * len(data) + 10; mx = max(v for _, v, *_ in data) * 1.08
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n)]
    for i, d in enumerate(data):
        lab, v = d[0], d[1]; plat = len(d) > 2 and d[2]
        y = 6 + i * row; bw = (w - label_w - 60) * v / mx
        out.append(f'<text x="0" y="{y+row*0.55:.0f}" font-size="12.5" fill="#E5E4E2" {_FONT}>{lab}</text>')
        out.append(f'<rect x="{label_w}" y="{y+6}" width="{w-label_w-60}" height="{row-16}" rx="4" fill="#161616"/>')
        out.append(f'<rect x="{label_w}" y="{y+6}" width="{bw:.0f}" height="{row-16}" rx="4" fill="url(#{"hp" if plat else "hg"}{n})"/>')
        out.append(f'<text x="{label_w+bw+8:.0f}" y="{y+row*0.6:.0f}" font-size="14" font-weight="800" fill="#F4F4F6" {_FONT}>{v:g}{suffix}</text>')
    return "".join(out) + "</svg>"

def growth_line(start_year, start_val, end_year, end_val, unit="$", suffix="bn", w=520, h=260):
    n = _n(); yrs = list(range(start_year, end_year + 1)); k = len(yrs) - 1
    r = (end_val / start_val) ** (1 / k)
    vals = [start_val * r ** i for i in range(k + 1)]
    pad_l, pad_r, pad_t, pad_b = 30, 30, 34, 36; mx = end_val * 1.12
    X = lambda i: pad_l + (w - pad_l - pad_r) * i / k
    Y = lambda v: h - pad_b - (h - pad_t - pad_b) * v / mx
    pts = " ".join(f"{X(i):.0f},{Y(v):.0f}" for i, v in enumerate(vals))
    area = f"{X(0):.0f},{h-pad_b} " + pts + f" {X(k):.0f},{h-pad_b}"
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n),
           f'<polygon points="{area}" fill="url(#cg{n})" fill-opacity=".22"/>',
           f'<polyline points="{pts}" fill="none" stroke="url(#hg{n})" stroke-width="3.5"/>']
    for i, v in enumerate(vals):
        out.append(f'<circle cx="{X(i):.0f}" cy="{Y(v):.0f}" r="4" fill="#FCF6BA"/>')
        out.append(f'<text x="{X(i):.0f}" y="{h-pad_b+20}" text-anchor="middle" font-size="12" fill="#B4B5B9" {_FONT}>{yrs[i]}</text>')
    for i in (0, k):
        out.append(f'<text x="{X(i):.0f}" y="{Y(vals[i])-12:.0f}" text-anchor="{'start' if i == 0 else 'end'}" font-size="15" font-weight="800" fill="#F4F4F6" {_FONT}>{unit}{vals[i]:.1f}{suffix}</text>')
    out.append(f'<line x1="{pad_l}" y1="{h-pad_b}" x2="{w-pad_r}" y2="{h-pad_b}" stroke="#55565B"/>')
    return "".join(out) + "</svg>"

def donut(parts, centre, sub, w=520, h=260):
    n = _n(); import math
    cx, cy, r, sw = 130, 130, 88, 34; tot = sum(v for _, v in parts); a = -math.pi / 2
    cols = [f"url(#cg{n})", f"url(#cp{n})", "#8A6418", "#70737A"]
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n)]
    for i, (lab, v) in enumerate(parts):
        b = a + 2 * math.pi * v / tot
        x1, y1, x2, y2 = cx + r * math.cos(a), cy + r * math.sin(a), cx + r * math.cos(b), cy + r * math.sin(b)
        big = 1 if b - a > math.pi else 0
        out.append(f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 {big} 1 {x2:.1f},{y2:.1f}" fill="none" stroke="{cols[i%4]}" stroke-width="{sw}"/>')
        ly = 80 + i * 56
        out.append(f'<rect x="270" y="{ly}" width="16" height="16" rx="3" fill="{cols[i%4]}"/>')
        out.append(f'<text x="296" y="{ly+13}" font-size="13" fill="#E5E4E2" {_FONT}>{lab}</text>')
        out.append(f'<text x="296" y="{ly+34}" font-size="17" font-weight="800" fill="#F4F4F6" {_FONT}>{v:g}%</text>')
        a = b
    out.append(f'<text x="{cx}" y="{cy+2}" text-anchor="middle" font-size="22" font-weight="900" fill="#F4F4F6" {_FONT}>{centre}</text>')
    out.append(f'<text x="{cx}" y="{cy+22}" text-anchor="middle" font-size="11" fill="#B4B5B9" {_FONT}>{sub}</text>')
    return "".join(out) + "</svg>"

CSS = CSS + " .cs .banner{padding-right:380px !important;} @media (max-width:1050px){ .cs .banner{padding-right:24px !important;} .cs .orbs{position:relative !important; right:auto !important; top:auto !important; margin:0 auto 10px !important; display:block !important; width:100% !important; max-width:320px !important; height:auto !important;} .cs .orbs svg{width:100% !important; height:auto !important;} }"

def stats(items):
    return '<div class="stats">' + "".join(
        f'<div class="stat"><div class="sv">{v}</div><div class="sl">{l}</div><div class="ss">{s}</div></div>' for v, l, s in items) + "</div>"

BANNER = (
    '<div class="banner">' + ORBS +
    '<span class="tag">Prepared for Praktika · GTM Recruiter</span><br>'
    '<span class="tag ctag">Sales · Partnerships · Growth &amp; UA · Marketing · Customer Success · UK, Europe &amp; US</span>'
    '<div class="btitle"><span class="pl">Building Praktika\'s GTM Team:</span> <span class="co">Sales, Partnerships, Growth &amp; Customer Success Hiring Plan</span></div>'
    '<div class="bsub">How I would headhunt the sellers, partnership leads, growth marketers and Customer Success people Praktika needs next: passive talent first, every seller tested on the evidence, and a lean, fast process that hiring managers trust</div>'
    '<div class="by"><b>Adam Baig</b> · GTM Recruiter · London · '
    '<a href="https://www.linkedin.com/in/adambaiguk">LinkedIn</a> · <a href="https://github.com/SkynetAI-Labs">GitHub</a> · <a href="https://peachbox-demo.streamlit.app">PeachBox. demo</a></div>'
    '</div><div class="stripe"></div>')

KPIS = '<div class="kpis">' + "".join(
    f'<div class="kpi"><div class="v">{v}</div><div class="l">{l}</div></div>' for v, l in [
        ("120+", "GTM hires, SDRs to CROs"), ("90–95%", "Offers accepted"),
        ("1–2 weeks", "Typical time to fill"), ("UK · Europe · US", "Markets hired across")]) + "</div>"

S = []

S.append(("Executive summary", p("Praktika has built one of the fastest-growing AI consumer apps in Europe with a very small team. The next stage needs a go-to-market team to match: sellers who can open new channels, partnership leads who can multiply reach, growth and user acquisition talent who can keep the subscriber engine compounding, and Customer Success people who keep users and partners for longer. This plan shows how I would hire them: headhunting passive talent first, testing every candidate on evidence rather than logos, and running a lean process that founders and hiring managers trust.")
 + cards([
    ("What Praktika needs", "A small number of exceptional GTM hires across sales, partnerships, growth and UA, marketing and Customer Success, each one able to own a number from day one."),
    ("Why it is hard", "The best people are already performing at Duolingo, Speak, Preply, Babbel and fast-growing consumer and AI apps. They are not applying for jobs; they have to be found and persuaded."),
    ("How I would deliver", "Market maps of every target team, direct and personal approaches, a scorecard for each role, evidence-based screening and weekly metrics, with offers closed carefully, including equity."),
 ])
 + stats([
    ("Week 1", "Intake", "Profiles, scorecards and interview plans agreed for each open role"),
    ("Weeks 2–3", "First shortlists", "Passive candidates mapped, approached and screened"),
    ("Weeks 4–6", "Offers", "First hires closed; weekly metrics live"),
    ("Every Friday", "Metrics", "Pipeline, conversion and time to hire on one page"),
 ])))

S.append(("The brief and how this plan responds", table(["What the role asks for", "How this plan delivers it", "Section"], [
    ["Full-cycle hiring for sales, partnerships, growth/UA, marketing and Customer Success", "Role scorecards for every GTM family and a lean end-to-end process", "§§[Role scorecards: what great looks like|My end-to-end hiring process]"],
    ["Work with hiring managers on profiles and interview plans", "A structured intake, interview plans by role and a clear way of working with founders and managers", "§§[Intake: profiles and interview plans|Working with founders and hiring managers]"],
    ["Source mostly passive candidates", "A tiered target-company map, search strings and an outreach approach built for people who are not looking", "§§[Where the talent is: target-company map|Sourcing playbook: passive first|PeachBox. in my sourcing workflow]"],
    ["Screen on sales track record; question a seller's numbers", "A seller screen that tests attainment, pipeline ownership, deal size and cycle, verified through references", "§[Questioning a seller's numbers]"],
    ["Keep the ATS current and report weekly metrics", "Teamtailor discipline and a weekly metrics pack", "§[ATS discipline and weekly metrics]"],
    ["Handle offers", "Offer management including pay, equity and counter-offers", "§[Offers and closing, including equity]"],
    ["Seed to Series B, UK, Europe and US markets", "A market plan by hub and phase, and a scale-up way of working", "§§[Market plan: hubs, phasing and off-limits|First 90 days]"],
 ])))

S.append(("What you'll bring: my evidence", table(["They ask for", "My evidence", "How I would show it in interview"], [
    ["3+ years recruiting, mostly sales and GTM", "15+ years and 120+ GTM hires across the UK, Europe and the US, from SDRs and AEs to VPs of Sales and CROs", "Walk through one full GTM team build from first hire to last"],
    ["Placing quota-carrying sellers at tech companies", "Hired SDRs, BDRs, AEs, Account Managers and sales leaders for technology companies, screened on quota evidence", "Show the seller screen in this plan and a real example of catching inflated numbers"],
    ["Strong headhunting skills", "Every hire I have made came from pipelines I built myself through headhunting, mapping and referrals", "Live: build a search string and market map for one Praktika role"],
    ["Sales, partnerships, growth/UA, marketing and CS roles", "Hired Partnerships Managers, Business Development Managers, User Acquisition and Performance Marketing Managers, Growth Marketers, PMMs, CSMs and Strategic CSMs", "Explain how I assess a UA manager differently from a seller"],
    ["Seed to Series B experience", "Helped scale two fast-growing businesses, from 1 to 11 and from 3 to about 23 people; one was backed by Hamilton Bradshaw, James Caan's private equity firm", "How I work at start-up pace: no wasted stages, decisions in 24 hours"],
    ["UK, European and US hiring", "UK & Ireland, DACH, France, the Netherlands, Southern Europe and the US", "How I cover US and European time zones from London"],
 ])))

S.append(("Who Praktika is", p("Praktika is an AI language-tutoring app. Learners practise speaking with lifelike AI avatar tutors that adapt each lesson to their goals, progress and mistakes. It was founded by Adam Turaev (CEO), Anton Marin (CTO) and Ilya Chernyakov (CPO), who previously built Cleverbots, a conversational AI business serving large enterprise clients. All three grew up adapting to new countries, which shapes the product's mission: helping people feel confident speaking a new language in real life.")
 + stats([
    ("$35.5M", "Series A", "Led by Blossom Capital, May 2024"),
    ("$50M", "ARR", "With almost half a million paying subscribers (CEO, Oct 2026)"),
    ("~40–50", "People", "Over $1M ARR per employee; profitable"),
    ("9", "Languages", "Millions of learners; more languages planned"),
 ])
 + table(["Recent milestone", "What it tells a recruiter"], [
    ["OpenAI customer story (Jan 2026): multi-agent tutors on GPT-5.2; 24% higher day-1 retention and revenue doubled within months of launch", "A product people stay with, which is a strong story for candidates from other apps"],
    ["Creator content took Praktika from about $1M to $12M ARR in one month", "Growth and creator partnerships are core to the business, so these hires carry real weight"],
    ["Strong traction in markets such as Brazil, positioning language as a route to a better job", "Market-specific growth and partnership talent, including Portuguese and Spanish speakers, will matter"],
    ["Profitable at around 40–50 people", "Every hire must add clear value; a lean, high-bar team"],
 ])
 + note("Sources: TechCrunch and Blossom Capital (May 2024), OpenAI customer story (Jan 2026), RevenueCat Sub Club podcast (Oct 2026). Public information only.")))

S.append(("The GTM team I would be hiring", p("Praktika's GTM roles fall into five families. Each needs a different profile and a different test, but all share one bar: the person must be able to own a number and move it.")
 + table(["Role family", "Example titles", "What they own"], [
    ["Sales", "Account Executive, Business Development Manager, Head of Sales", "New revenue channels and commercial deals"],
    ["Partnerships", "Partnerships Manager, Head of Partnerships, Creator Partnerships Manager", "Distribution, co-marketing and creator partnerships that multiply reach"],
    ["Growth and user acquisition", "User Acquisition Manager, Performance Marketing Manager, Growth Marketer", "Paid acquisition, creative testing, cost per install and payback"],
    ["Marketing", "Product Marketing Manager, Brand and Content Lead, Lifecycle Marketer", "Positioning, messaging, retention and conversion"],
    ["Customer Success", "Customer Success Manager, Partner Success Manager", "Onboarding, retention and expansion of partners and accounts"],
 ])
 + flow(["Creators and partners", "Paid acquisition", "Install", "Trial", "Paid subscriber", "Retention and referral"])))

S.append(("My end-to-end hiring process", p("A lean process with a clear owner and time standard at every step. Fast enough for a start-up, structured enough to keep the bar high.")
 + flow(["Intake", "Market map", "Approach", "Screen", "Interviews", "Debrief", "References", "Offer", "Onboard"])
 + table(["Stage", "What happens", "Owner", "Time standard"], [
    ["1. Intake", "Profile, scorecard, interview plan, pay range and target companies agreed", "Hiring manager and me", "Within 2 working days of the role opening"],
    ["2. Market map", "Target teams mapped; names, tenure and track record researched", "Me", "Within 5 working days"],
    ["3. Approach", "Personal outreach to passive candidates, plus referrals", "Me", "Responses chased across channels within 7 days"],
    ["4. Screen", "Motivation, track record, numbers, pay, notice and location", "Me", "Within 48 hours of interest"],
    ["5. Interviews", "Two to three stages, including a role exercise", "Hiring manager and panel", "Whole process within 2–3 weeks"],
    ["6. Debrief", "Scores in first, then a short debrief and a clear decision", "Hiring manager decides", "Within 24 hours of the last interview"],
    ["7. References", "Two references, including a former manager, focused on the numbers", "Me", "Within 2 working days"],
    ["8. Offer", "Pre-close, offer, equity explained, counter-offer plan", "Me with hiring manager", "Offer within 24 hours of the decision"],
    ["9. Onboard", "Weekly contact until start; 30-60-90 check-ins", "Hiring manager and me", "Until day 90"],
 ])))

S.append(("Intake: profiles and interview plans", p("Most slow hires are lost at intake. I would run a 30-minute intake for every role and send a one-page brief back the same day.")
 + table(["Question", "Why it matters"], [
    ["What must this person achieve in their first 90 days and first year?", "Defines success and the evidence to look for"],
    ["Which number will they own, and what is a good result?", "Sets the bar for the track-record screen"],
    ["Which companies have people who have done this before?", "Builds the target map"],
    ["What are the three must-haves, and what can we teach?", "Keeps the brief realistic and the pool wide enough"],
    ["Which markets and languages matter?", "Shapes sourcing by country"],
    ["What is the pay range and equity?", "Avoids late surprises at offer"],
    ["Who is on the panel, and what does each stage test?", "Keeps the process short and fair"],
    ["What would make you say no immediately?", "Saves everyone time"],
 ])
 + table(["Role family", "Stage 1", "Stage 2", "Stage 3"], [
    ["Sales", "Hiring manager: career and numbers walkthrough", "Discovery or pitch role-play", "Founder conversation"],
    ["Partnerships", "Hiring manager: deals they have closed and how", "Partnership plan for one target partner", "Founder conversation"],
    ["Growth and UA", "Hiring manager: campaigns, budgets and results", "Case: improve a campaign from sample data", "Founder conversation"],
    ["Marketing", "Hiring manager: portfolio and results", "Positioning or lifecycle exercise", "Team conversation"],
    ["Customer Success", "Hiring manager: retention and expansion stories", "Difficult-customer role-play", "Team conversation"],
 ])))

S.append(("Role scorecards: what great looks like", table(["Role", "Must-haves", "Evidence I look for"], [
    ["Account Executive / BDM", "New-business track record; self-generated pipeline; consultative selling", "Attainment over 2–3 years, share of pipeline self-sourced, deal size and cycle"],
    ["Partnerships Manager", "Has closed partnerships that drove measurable users or revenue", "Named deals (where shareable), the result each produced, and how they found the partner"],
    ["Creator Partnerships Manager", "Built and managed creator programmes at scale", "Number of creators managed, cost per acquisition, best-performing content and why"],
    ["User Acquisition Manager", "Ran paid acquisition on Meta, TikTok and Google for a mobile app", "Monthly budget managed, cost per install, trial-to-paid and payback period achieved"],
    ["Growth Marketer", "Ran experiments that moved conversion or retention", "Tests run, the winning ideas and the lift they produced"],
    ["Product Marketing Manager", "Positioning and launches for a consumer or AI product", "Launches led, messaging tested, conversion impact"],
    ["Customer Success Manager", "Retention and expansion of partners or accounts", "Retention rate, expansion revenue, how they rescued a failing account"],
 ])
 + note("Scorecards for discussion with each hiring manager at intake; must-haves are kept to three per role.")))

S.append(("Questioning a seller's numbers", p("Every seller looks good on a CV. I test the evidence behind the claims, so only proven performers reach the hiring manager.")
 + table(["What I check", "Questions I ask", "Red flags"], [
    ["Attainment", "What was your quota and your result for each of the last three years?", "Only one good year; vague answers; 'top performer' with no numbers"],
    ["Where the number came from", "How much was new business, and how much was inherited or inbound?", "Mostly inherited accounts or a single lucky deal"],
    ["Pipeline ownership", "What share of your pipeline did you create yourself, and how?", "Relied entirely on marketing or SDRs"],
    ["Deal quality", "Average deal size, sales cycle and win rate?", "Numbers that do not add up to the attainment claimed"],
    ["Ramp", "How long did it take you to close your first deal?", "No view of their own ramp"],
    ["Proof", "Can I speak to a former manager about these numbers?", "Reluctance to share a manager reference"],
 ])
 + table(["Growth and UA equivalent", "Questions I ask"], [
    ["Budget and scale", "What monthly budget did you manage, on which channels?"],
    ["Efficiency", "What cost per install and trial-to-paid rate did you achieve, and how did you improve them?"],
    ["Creative testing", "How many creatives a week did you test, and what won?"],
    ["Payback", "What was your payback period, and how did you measure it?"],
 ])))

S.append(("Where the talent is: target-company map", table(["Tier", "Companies", "Titles to approach", "How to approach"], [
    ["1. Language and learning apps", "Duolingo, Babbel, Busuu, Preply, Cambly, Speak, ELSA, italki, Lingoda, Memrise", "UA and Performance Marketing Managers, Partnerships Managers, Growth Marketers, PMMs, Sales and BD", "Direct and personal: they already understand the market; lead with Praktika's growth and AI product"],
    ["2. AI-first consumer apps", "Fast-growing AI apps in voice, avatars, wellness and productivity", "Growth and UA, creator partnerships, lifecycle marketing", "Lead with the AI tutor technology and the OpenAI partnership story"],
    ["3. Consumer subscription apps", "Health, fitness, wellbeing and entertainment subscription apps", "UA Managers, Growth Marketers, Lifecycle and Retention Marketers", "Lead with scale, profitability and equity upside"],
    ["4. EdTech, HR-tech and L&D", "Online learning platforms, corporate learning and HR-tech companies", "AEs, BDMs, Partnerships Managers, Customer Success Managers", "Lead with a mission-driven product and new channels to build"],
    ["5. Creator and performance agencies", "Influencer, creator and mobile performance agencies", "Creator Partnerships and UA specialists ready to move in-house", "Lead with ownership: running the strategy, not just the campaigns"],
 ])
 + note("Target list for discussion; refined at intake with each hiring manager.")))

S.append(("Market plan: hubs, phasing and off-limits", table(["Market", "Talent hubs", "Focus roles", "Phasing"], [
    ["UK", "London", "Partnerships, growth and UA, marketing and Customer Success", "Now: deepest pool for consumer-app growth talent"],
    ["Europe", "Berlin, Amsterdam, Barcelona, Lisbon, Warsaw", "UA and growth, partnerships, local-language marketing", "Now: remote hires in strong app ecosystems"],
    ["US", "New York, San Francisco, Austin and remote", "Sales and partnerships with US platforms and creators", "Next: as US revenue and partnerships grow"],
    ["Growth markets", "Brazil and Spanish-speaking Latin America", "Local growth, creator partnerships and community", "As needed: language-led markets with strong traction"],
 ])
 + table(["Off-limits check", "How I handle it"], [
    ["Investors' portfolio companies", "Check any agreements with Blossom Capital and other investors before approaching their portfolio"],
    ["Current partners and suppliers", "No direct approaches to partners' teams without the founders' agreement"],
    ["Former employees", "Check terms with HR before re-engaging anyone who has left recently"],
    ["Restrictive covenants", "Ask about non-competes and non-solicits at screen, especially for senior sellers"],
 ])))

S.append(("Sourcing playbook: passive first", p("The best GTM people are not applying for jobs. Every search starts with a market map and a direct, personal approach.")
 + table(["Step", "What I do"], [
    ["1. Map the market", "List every target team in the tiers above, with names, tenure and visible results"],
    ["2. Use signals", "Recent promotions, a manager leaving, funding changes, public wins and conference talks"],
    ["3. Ask for referrals", "From Praktika's team, my network and strong candidates who say no"],
    ["4. Approach personally", "Short messages built from each person's public track record, with follow-ups across LinkedIn and email"],
    ["5. Keep warm", "Strong people who are not ready now go into a talent pool for the next role"],
 ])
 + code("Sample LinkedIn search · User Acquisition Manager, Europe",
        '("user acquisition" OR "performance marketing" OR "paid acquisition" OR "growth marketing") AND ("mobile app" OR "subscription" OR "app") AND (Meta OR TikTok OR "Google Ads") NOT (agency OR intern)')
 + code("Sample X-ray search · Partnerships Manager in language and learning apps",
        'site:linkedin.com/in ("partnerships manager" OR "head of partnerships" OR "business development") (Duolingo OR Babbel OR Busuu OR Preply OR Cambly OR Speak)')))

PB = ("background:#0b0b0e;border-radius:12px;padding:16px 18px;color:#E8E8EE;font-family:'Helvetica Neue',Arial,sans-serif;margin:0.6rem 0 1rem;border:1px solid #2a2a33;")
def pb_panel():
    rows = [("A", "User Acquisition Manager · Language learning app · London", "Paid social", 93),
            ("B", "Performance Marketing Lead · Subscription app · Berlin", "Paid social", 90),
            ("C", "Growth Marketer · AI consumer app · Amsterdam", "Experiments", 86),
            ("D", "UA Manager · Mobile app agency · Barcelona", "Agency", 78)]
    r = "".join(f'<div style="display:flex;justify-content:space-between;align-items:center;background:#15151b;border:1px solid #26262f;border-radius:8px;padding:7px 10px;margin:5px 0;"><span><b style="color:#fff;">Candidate {a}</b> <span style="color:#a9a9b6;font-size:0.85rem;">{d}</span></span><span style="font-size:0.8rem;color:#7ee0a1;margin-left:8px;">{h}</span><b style="color:#FF9A84;font-size:1.1rem;margin-left:10px;">{s}</b></div>' for a, d, h, s in rows)
    return (f'<div style="{PB}">'
            '<div style="font-weight:800;font-size:1.3rem;color:#fff;">Peach<span style="background:linear-gradient(90deg,#FFB38A,#FF7A7A 45%,#E0479E);-webkit-background-clip:text;background-clip:text;color:transparent;">Box.</span> <span style="font-size:0.85rem;color:#a9a9b6;font-weight:600;">· Illustrative Praktika search · demo data</span></div>'
            '<div style="margin-top:10px;font-size:0.8rem;color:#a9a9b6;text-transform:uppercase;letter-spacing:0.05em;">Hiring manager brief</div>'
            '<div style="background:#15151b;border:1px solid #26262f;border-radius:8px;padding:9px 11px;margin:4px 0 10px;color:#E8E8EE;">User Acquisition Manager. Remote, Europe. Has scaled paid acquisition for a subscription mobile app on Meta and TikTok, with strong creative testing and proven payback.</div>'
            '<div style="font-size:0.85rem;color:#E8E8EE;margin-bottom:8px;"><b style="color:#FFB38A;">Criteria:</b> subscription app · paid social at scale · creative testing · payback evidence &nbsp; <b style="color:#FFB38A;">Weighting:</b> skills 40 · track record 30 · location 15 · availability 15</div>'
            '<div style="font-size:0.8rem;color:#a9a9b6;text-transform:uppercase;letter-spacing:0.05em;">Ranked shortlist</div>' + r +
            '<div style="font-size:0.8rem;color:#a9a9b6;text-transform:uppercase;letter-spacing:0.05em;margin-top:10px;">Outreach draft · needs my approval</div>'
            '<div style="background:#15151b;border:1px solid #26262f;border-radius:8px;padding:9px 11px;margin-top:4px;color:#E8E8EE;">Hi Candidate A, I noticed your work scaling paid acquisition for a language app. I am working on a confidential growth role at a fast-growing, profitable AI company and would value 15 minutes this week. <span style="color:#7ee0a1;font-weight:700;">· Approve</span> <span style="color:#a9a9b6;">· Edit</span></div>'
            '</div>')

S.append(("PeachBox. in my sourcing workflow", p('I built PeachBox., my own AI sourcing assistant, to understand how AI sourcing works under the hood and to speed up my own recruiting. For Praktika it would sit inside the sourcing stage: a hiring manager’s brief becomes weighted criteria, a ranked shortlist with the evidence behind each match, and outreach drafts that I approve before anything is sent. <a href="https://peachbox-demo.streamlit.app" target="_blank"><b>Watch the PeachBox. demo</b></a>.')
 + pb_panel()
 + table(["Stage", "How PeachBox. helps", "Human control"], [
    ["Intake", "Turns the brief into criteria and weightings to agree with the hiring manager", "Hiring manager signs off the criteria"],
    ["Market map", "Maps target teams by company, role and tenure", "I check every company and title"],
    ["Shortlist", "Scores candidates on skills, track record, location and availability, with reasons", "I review every profile before it reaches a manager"],
    ["Outreach", "Drafts personal messages from each candidate's public background", "Nothing is sent without my approval"],
 ])
 + note("Illustrative screen with demo data; no real candidates shown. PeachBox. is my own tool, used alongside the company's ATS.")))

S.append(("Working with founders and hiring managers", p("At a company of around 50 people, hiring managers are often founders or first leaders with no time to spare. I make their time count and give them honest advice.")
 + table(["I commit to", "I ask hiring managers to commit to"], [
    ["Intake within 2 working days", "30 minutes for intake, with the scorecard agreed"],
    ["First shortlist within 10 working days", "Feedback on every profile within 48 hours"],
    ["Prepared candidates and interview kits", "Interview slots held each week while a role is open"],
    ["A one-page update every Friday", "Scores submitted within 24 hours of each interview"],
    ["Honest market advice, even when unwelcome", "A clear yes or no at the debrief"],
 ])
 + table(["Situation", "How I handle it"], [
    ["The brief asks for a unicorn", "Show how many people fit and what they cost; offer two options: widen one must-have or raise the pay"],
    ["Feedback is slow", "Share the candidate at risk and book a 10-minute decision call"],
    ["The brief keeps changing", "Pause sourcing, re-run a short intake and agree the new brief in writing"],
    ["Every shortlist is rejected", "Run a calibration session with three real profiles"],
 ])))

S.append(("ATS discipline and weekly metrics", p("I would keep Teamtailor accurate every day, so the founders always see the real pipeline, and send one weekly metrics page.")
 + table(["Metric", "What it shows", "Target (for discussion)"], [
    ["Approaches and reply rate", "Is the outreach working?", "25–35% reply rate for passive approaches"],
    ["Screens to hiring manager", "Is the shortlist the right quality?", "50%+ of screened candidates go forward"],
    ["Interview to offer", "Is the process calibrated?", "1 offer for every 3–4 final-stage candidates"],
    ["Offer acceptance", "Are we closing well?", "90%+"],
    ["Time to hire", "Speed", "Under 30 days from intake to accepted offer"],
    ["Source of hire", "Where the best people come from", "Most from direct sourcing and referrals"],
    ["90-day performance", "Quality of hire", "New hires hitting their first goals"],
 ])
 + table(["Teamtailor standard", "Detail"], [
    ["Every candidate logged", "Source, stage and notes updated the same day"],
    ["Clear stages", "Stages match the process, so conversion data is accurate"],
    ["Templates", "Approved messages for updates and rejections, personalised for finalists"],
    ["GDPR", "Consent and retention handled for every passive candidate"],
 ])))

S.append(("Offers and closing, including equity", table(["Step", "What I do"], [
    ["From the first call", "Understand current pay, bonus, commission, equity, notice and what would make them move"],
    ["Pre-close", "Test the offer range before the final interview, so there are no surprises"],
    ["Explain the equity", "Explain stock options clearly: what they are, how they vest and why Praktika's growth makes them meaningful"],
    ["References", "Taken before the offer, focused on the numbers the candidate claimed"],
    ["Counter-offers", "Discuss early and plan for them; most strong candidates get one"],
    ["Resignation to start", "Weekly contact during notice; a call with the future manager; a clear first-week plan"],
 ])
 + note("My record: 90–95% of offers accepted.")))

S.append(("First 90 days", table(["Period", "Focus", "Deliverables"], [
    ["Days 1–30", "Learn the business and start hiring", "Intake for every open role; market maps built; first shortlists delivered"],
    ["Days 31–60", "Close the first hires", "First offers accepted; scorecards and interview kits in place for every role family"],
    ["Days 61–90", "Build the engine", "Talent pools for the next hires; referral programme; weekly metrics running"],
 ])
 + cards([
    ("Quick wins", "Shortlists for the most urgent roles within the first two weeks."),
    ("Repeatable process", "Scorecards and interview plans for sales, partnerships, growth and UA, marketing and Customer Success."),
    ("Future pipeline", "Warm talent pools so the next GTM hires start from a shortlist, not a blank page."),
 ])))

S.append(("Candidate approach and sample outreach", letter("Sample first approach · Head of Partnerships",
    "Hi [Name],<br><br>I have followed your work building partnerships in consumer learning, especially the distribution deals you have spoken about publicly.<br><br>I am working on a confidential partnerships role at a fast-growing, profitable AI company in the language space. It is a chance to build the function, with real ownership and equity.<br><br>Would you be open to a 15-minute conversation this week?<br><br>Best regards,<br>Adam")
 + note("First approaches never name the company, and only refer to what is public about the candidate.")))

S.append(("Risks and how I would manage them", table(["Risk", "How I would manage it"], [
    ["Top candidates are happy where they are", "Lead with ownership, impact and equity, and keep strong people warm for later"],
    ["Seller CVs overstate results", "The numbers screen and manager references before any offer"],
    ["Hiring managers are stretched", "Short intakes, held interview slots and decisions within 24 hours"],
    ["Competition for growth talent", "Move fast, sell Praktika's profitability and AI story, and close with care"],
    ["Hiring across countries", "Check employment set-up, pay norms and notice periods early for each market"],
 ])))

S.append(("Interview preparation: questions I expect and my answers", table(["Question", "My answer in short"], [
    ["How do you find sellers who are not looking?", "Map every target team, use signals such as promotions and manager changes, and send short, personal messages based on their public record."],
    ["How do you test a seller's numbers?", "Three years of attainment, the share of new business, pipeline they created, deal size and cycle, then a manager reference to confirm."],
    ["How is hiring a UA manager different from hiring a seller?", "Different evidence: budget managed, cost per install, trial-to-paid, payback and creative testing, tested with a case on sample data."],
    ["You have worked mostly agency-side. Why in-house?", "I have worked embedded in client teams and built businesses myself. In-house lets me build a team and see hires succeed long term."],
    ["How would you work with our founders?", "Short intakes, honest market advice, a weekly one-page update and no wasted interview stages."],
    ["What would you do in your first 30 days?", "Run intake for every open role, build market maps and deliver first shortlists for the most urgent roles."],
 ])))

S.append(("Summary of fit", cards([
    ("GTM hiring", "120+ GTM hires across the UK, Europe and the US, from SDRs and AEs to VPs of Sales and CROs."),
    ("Every GTM family", "Sales, partnerships, growth and user acquisition, marketing and Customer Success."),
    ("Headhunter first", "Every hire came from pipelines I built myself through headhunting, mapping and referrals."),
    ("Evidence-based", "Every seller tested on attainment, pipeline ownership and deal quality, confirmed by references."),
    ("Scale-up pace", "Helped scale two fast-growing businesses, one backed by Hamilton Bradshaw, James Caan's private equity firm."),
    ("Offers that close", "90–95% of offers accepted and a typical one-to-two-week time to fill."),
    ("AI-native", "Built PeachBox., my own AI sourcing assistant, and hold Google AI and Cloud certificates."),
    ("Ready now", "London-based, fully remote-ready, covering UK, European and US time zones, and available immediately."),
 ], "two")))

ORDER = [t for t, _ in S]
_num = {k: i + 1 for i, k in enumerate(ORDER)}
import re as _re
def _refs(s):
    s = _re.sub(r"§§\[([^\]]+)\]", lambda m: ", ".join(f"{n:02d}" for n in sorted(_num[x] for x in m.group(1).split("|"))), s)
    return _re.sub(r"§\[([^\]]+)\]", lambda m: f"{_num[m.group(1)]:02d}", s)
S = [(k, _refs(v)) for k, v in S]

def nav():
    return '<div class="nav">' + "".join(
        f'<a href="#s{i+1}" class="c-{COLS[i % 4]}">{i+1:02d} {t}</a>' for i, (t, _) in enumerate(S)) + "</div>"

def block(i):
    t, body = S[i]
    return (f'<div class="block" id="s{i+1}"><div class="bh c-{COLS[i % 4]}">'
            f'<small>SECTION {i+1:02d}</small>{t}</div><div class="bb">{body}</div></div>')

FOOTER = ('<div class="footer">Prepared by Adam Baig for Praktika (GTM Recruiter) · London, UK · Built on public information only</div>')

def full_html():
    return BANNER + KPIS + nav() + "".join(block(i) for i in range(len(S))) + FOOTER
