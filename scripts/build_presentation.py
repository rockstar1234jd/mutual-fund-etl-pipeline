"""
build_presentation.py
---------------------
Generates the 12-slide Bluestock MF presentation as a .pptx file.

Usage (from project root):
    python scripts/build_presentation.py

Output:
    reports/Bluestock_MF_Presentation.pptx
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
import os

# ── Brand colours ─────────────────────────────────────────────────────────────
NAVY   = RGBColor(0x0A, 0x29, 0x4F)   # slide background / header fills
BLUE   = RGBColor(0x1F, 0x77, 0xB4)   # accent / divider
GOLD   = RGBColor(0xF5, 0xA6, 0x23)   # highlight / KPI colour
WHITE  = RGBColor(0xFF, 0xFF, 0xFF)
LGRAY  = RGBColor(0xF2, 0xF2, 0xF2)   # body background
DKGRAY = RGBColor(0x33, 0x33, 0x33)   # body text

SLIDE_W = Inches(13.33)
SLIDE_H = Inches(7.5)

REPORTS = "reports"
OUTPUT  = os.path.join(REPORTS, "Bluestock_MF_Presentation.pptx")


# ── Helper utilities ──────────────────────────────────────────────────────────

def blank_slide(prs):
    """Add a completely blank slide (layout 6)."""
    layout = prs.slide_layouts[6]
    return prs.slides.add_slide(layout)


def fill_bg(slide, colour):
    """Fill slide background with a solid colour."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = colour


def add_rect(slide, l, t, w, h, colour, alpha=None):
    """Add a coloured rectangle shape."""
    from pptx.util import Emu
    shape = slide.shapes.add_shape(
        1,  # MSO_SHAPE_TYPE.RECTANGLE
        Inches(l), Inches(t), Inches(w), Inches(h)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = colour
    shape.line.fill.background()
    return shape


def add_text(slide, text, l, t, w, h,
             size=18, bold=False, colour=WHITE,
             align=PP_ALIGN.LEFT, wrap=True):
    """Add a text box."""
    txBox = slide.shapes.add_textbox(
        Inches(l), Inches(t), Inches(w), Inches(h)
    )
    tf = txBox.text_frame
    tf.word_wrap = wrap
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = colour
    return txBox


def add_img(slide, path, l, t, w, h=None):
    """Add an image if the file exists."""
    if not os.path.isfile(path):
        return
    if h:
        slide.shapes.add_picture(path, Inches(l), Inches(t),
                                 Inches(w), Inches(h))
    else:
        slide.shapes.add_picture(path, Inches(l), Inches(t), Inches(w))


def header_bar(slide, title, subtitle=None):
    """Dark navy header bar across the top of a content slide."""
    add_rect(slide, 0, 0, 13.33, 1.1, NAVY)
    add_text(slide, title, 0.3, 0.1, 10, 0.65,
             size=28, bold=True, colour=WHITE, align=PP_ALIGN.LEFT)
    if subtitle:
        add_text(slide, subtitle, 0.3, 0.72, 10, 0.35,
                 size=13, bold=False, colour=GOLD, align=PP_ALIGN.LEFT)
    # Gold accent line
    add_rect(slide, 0, 1.08, 13.33, 0.05, GOLD)


def bullet_col(slide, items, l, t, w, h, title=None, title_col=GOLD):
    """Render a list of bullet items inside an optional titled box."""
    if title:
        add_rect(slide, l, t, w, 0.38, BLUE)
        add_text(slide, title, l+0.1, t+0.04, w-0.2, 0.32,
                 size=13, bold=True, colour=WHITE, align=PP_ALIGN.LEFT)
        t += 0.38
        h -= 0.38
    add_rect(slide, l, t, w, h, LGRAY)
    y = t + 0.12
    for item in items:
        add_text(slide, f"▸  {item}", l+0.15, y, w-0.25, 0.38,
                 size=12, bold=False, colour=DKGRAY, align=PP_ALIGN.LEFT)
        y += 0.38


def kpi_card(slide, label, value, l, t, w=2.8, h=1.15):
    """Small KPI card with NAVY background."""
    add_rect(slide, l, t, w, h, NAVY)
    add_rect(slide, l, t+h-0.07, w, 0.07, GOLD)
    add_text(slide, value, l+0.1, t+0.1, w-0.2, 0.55,
             size=26, bold=True, colour=GOLD, align=PP_ALIGN.CENTER)
    add_text(slide, label, l+0.1, t+0.62, w-0.2, 0.42,
             size=11, bold=False, colour=WHITE, align=PP_ALIGN.CENTER)


def footer(slide, note):
    """Small grey footer at the bottom of the slide."""
    add_text(slide, note, 0.2, 7.2, 12.9, 0.25,
             size=9, bold=False, colour=RGBColor(0x99,0x99,0x99),
             align=PP_ALIGN.LEFT)


# ── Slide builders ────────────────────────────────────────────────────────────

def slide_01_title(prs):
    """Slide 1 — Title."""
    s = blank_slide(prs)
    fill_bg(s, NAVY)
    # Gold top stripe
    add_rect(s, 0, 0, 13.33, 0.18, GOLD)
    # Blue accent band
    add_rect(s, 0, 3.55, 13.33, 0.06, BLUE)
    # Main title
    add_text(s, "Mutual Fund Analytics Platform",
             0.6, 1.1, 12.1, 1.1,
             size=42, bold=True, colour=WHITE, align=PP_ALIGN.CENTER)
    # Subtitle
    add_text(s, "End-to-End FinTech Analytics Capstone  |  Bluestock Fintech",
             0.6, 2.25, 12.1, 0.55,
             size=20, bold=False, colour=GOLD, align=PP_ALIGN.CENTER)
    # Tag line
    add_text(s,
             "Python  ·  Pandas  ·  SQLite  ·  Power BI  ·  7-Day Capstone Workflow",
             0.6, 2.85, 12.1, 0.55,
             size=15, bold=False, colour=RGBColor(0xCC,0xCC,0xCC),
             align=PP_ALIGN.CENTER)
    # Presenter block
    add_rect(s, 4.4, 3.9, 4.5, 1.55, RGBColor(0x10,0x35,0x65))
    add_text(s, "Presented by", 4.6, 4.0, 4.1, 0.38,
             size=11, colour=RGBColor(0xCC,0xCC,0xCC), align=PP_ALIGN.CENTER)
    add_text(s, "Aditya Sah", 4.6, 4.32, 4.1, 0.5,
             size=22, bold=True, colour=WHITE, align=PP_ALIGN.CENTER)
    add_text(s, "Data Analytics  ·  FinTech Domain", 4.6, 4.82, 4.1, 0.35,
             size=12, colour=GOLD, align=PP_ALIGN.CENTER)
    # Bottom note
    add_text(s, "© 2026  Bluestock Fintech Internship Project",
             0.4, 7.1, 12.5, 0.3,
             size=10, colour=RGBColor(0x88,0x88,0x88), align=PP_ALIGN.CENTER)


def slide_02_objective(prs):
    """Slide 2 — Project Objective."""
    s = blank_slide(prs)
    fill_bg(s, LGRAY)
    header_bar(s, "Project Objective",
               "Why this platform was built — and what it solves")

    objectives = [
        "Consolidate 10+ fragmented mutual fund datasets into one analytics platform",
        "Build a reproducible ETL pipeline for automated data ingestion & cleaning",
        "Design a SQLite database for structured storage and fast SQL querying",
        "Measure fund performance using risk-adjusted metrics (CAGR, Sharpe, Alpha)",
        "Visualise insights through an interactive Power BI dashboard",
        "Support investment decisions with advanced risk & portfolio analytics",
        "Deliver a professional-grade report and presentation for academic review",
    ]
    bullet_col(s, objectives, 0.4, 1.3, 8.6, 5.85,
               title="  Core Objectives")

    # Right info box
    add_rect(s, 9.3, 1.3, 3.7, 2.6, NAVY)
    add_text(s, "Project Scope", 9.5, 1.38, 3.3, 0.4,
             size=13, bold=True, colour=GOLD)
    for i, (lbl, val) in enumerate([
        ("Duration", "7-Day Capstone"),
        ("Domain",   "FinTech / Analytics"),
        ("Datasets", "10 core + 6 live NAV"),
        ("Schemes",  "40 mutual fund schemes"),
        ("Records",  "~107 K rows in SQLite"),
    ]):
        y = 1.9 + i * 0.38
        add_text(s, lbl, 9.5, y, 1.4, 0.35, size=11, colour=GOLD)
        add_text(s, val, 11.0, y, 1.8, 0.35, size=11, colour=WHITE)

    add_rect(s, 9.3, 4.1, 3.7, 3.05, RGBColor(0x12,0x3A,0x6A))
    add_text(s, "Tech Stack", 9.5, 4.18, 3.3, 0.4,
             size=13, bold=True, colour=GOLD)
    for i, tool in enumerate(["Python 3.13  ·  Pandas  ·  NumPy",
                               "Matplotlib  ·  Seaborn  ·  Plotly",
                               "SQLite  ·  SQLAlchemy",
                               "Jupyter Notebook",
                               "Power BI Desktop",
                               "GitHub  ·  MFAPI"]):
        add_text(s, tool, 9.5, 4.65 + i*0.37, 3.3, 0.34,
                 size=11, colour=WHITE)
    footer(s, "Slide 2 of 12  |  Bluestock MF Analytics Platform")


def slide_03_datasets(prs):
    """Slide 3 — Dataset Overview."""
    s = blank_slide(prs)
    fill_bg(s, LGRAY)
    header_bar(s, "Dataset Overview",
               "10 core datasets + 6 live NAV feeds — 107 K+ rows in SQLite")

    rows = [
        ("01", "Fund Master",           "40 schemes, 10 fund houses, risk & expense data"),
        ("02", "NAV History",           "Daily NAV time-series for 40 schemes (~46 K rows)"),
        ("03", "AUM by Fund House",     "90 records — AUM trend across fund houses"),
        ("04", "Monthly SIP Inflows",   "48 records — recurring investment trend data"),
        ("05", "Category Inflows",      "144 records — inflow/outflow by fund category"),
        ("06", "Industry Folio Count",  "21 records — total investor folio participation"),
        ("07", "Scheme Performance",    "40 records — CAGR, Alpha, Beta, Sharpe, Drawdown"),
        ("08", "Investor Transactions", "32,778 rows — demographics, KYC, amounts"),
        ("09", "Portfolio Holdings",    "322 records — sector & stock-level allocations"),
        ("10", "Benchmark Indices",     "8,050 rows — Nifty 50 & other index series"),
        ("+6", "Live NAV (MFAPI)",      "Axis, HDFC, ICICI, Kotak, Nippon, SBI bluechip"),
    ]

    # Header row
    add_rect(s, 0.3, 1.25, 0.7,  0.38, BLUE)
    add_rect(s, 1.0, 1.25, 3.2,  0.38, BLUE)
    add_rect(s, 4.2, 1.25, 8.83, 0.38, BLUE)
    for txt, lx, lw in [("#", 0.3, 0.7), ("Dataset", 1.0, 3.2),
                        ("Description", 4.2, 8.83)]:
        add_text(s, txt, lx+0.05, 1.28, lw-0.1, 0.32,
                 size=11, bold=True, colour=WHITE)

    for i, (num, name, desc) in enumerate(rows):
        y = 1.63 + i * 0.44
        bg = LGRAY if i % 2 == 0 else RGBColor(0xE4,0xEA,0xF2)
        add_rect(s, 0.3, y, 0.7,  0.42, bg)
        add_rect(s, 1.0, y, 3.2,  0.42, bg)
        add_rect(s, 4.2, y, 8.83, 0.42, bg)
        add_text(s, num,  0.32, y+0.06, 0.6,  0.32, size=10, colour=NAVY, bold=True)
        add_text(s, name, 1.05, y+0.06, 3.1,  0.32, size=10, colour=NAVY, bold=True)
        add_text(s, desc, 4.25, y+0.06, 8.73, 0.32, size=10, colour=DKGRAY)

    footer(s, "Slide 3 of 12  |  Bluestock MF Analytics Platform")


def slide_04_etl(prs):
    """Slide 4 — ETL & Data Cleaning."""
    s = blank_slide(prs)
    fill_bg(s, LGRAY)
    header_bar(s, "ETL Pipeline & Data Cleaning",
               "Extract → Transform → Load  |  scripts/run_pipeline.py")

    # 3 stage boxes
    stages = [
        ("① EXTRACT", NAVY,
         ["Read 16 raw CSV files", "Profile shape & dtypes",
          "Check missing values", "Identify duplicates"]),
        ("② TRANSFORM", RGBColor(0x1A,0x5F,0x9E),
         ["Parse date columns", "Remove duplicates",
          "Validate NAV > 0 & amount > 0", "Standardise text labels",
          "Coerce numeric columns"]),
        ("③ LOAD", RGBColor(0x0D,0x47,0x7A),
         ["Write to data/processed/", "Load into SQLite via SQLAlchemy",
          "16 tables — replace strategy", "Verify row counts"]),
    ]
    for i, (title, col, pts) in enumerate(stages):
        lx = 0.3 + i * 4.35
        add_rect(s, lx, 1.25, 4.1, 0.48, col)
        add_text(s, title, lx+0.1, 1.3, 3.9, 0.38,
                 size=14, bold=True, colour=WHITE)
        add_rect(s, lx, 1.73, 4.1, len(pts)*0.44+0.2, LGRAY)
        for j, pt in enumerate(pts):
            add_text(s, f"▸  {pt}", lx+0.15, 1.82+j*0.44, 3.8, 0.38,
                     size=11, colour=DKGRAY)
        if i < 2:
            add_text(s, "→", lx+4.1, 2.8, 0.3, 0.4,
                     size=22, bold=True, colour=BLUE, align=PP_ALIGN.CENTER)

    # Quality controls bar
    add_rect(s, 0.3, 4.45, 12.73, 0.38, NAVY)
    add_text(s, "  Quality Controls Applied Across All Datasets",
             0.4, 4.5, 12.5, 0.3, size=12, bold=True, colour=GOLD)
    qc = ["Duplicate detection",
          "Schema type checks",
          "Range validation (expense 0.1–2.5%)",
          "AMFI code cross-validation (40/40 matched)",
          "KYC status standardisation"]
    for i, pt in enumerate(qc):
        lx = 0.4 + i * 2.55
        add_text(s, f"✔  {pt}", lx, 4.92, 2.5, 0.38,
                 size=10, colour=DKGRAY)

    # Database stat strip
    add_rect(s, 0.3, 5.55, 12.73, 1.62, RGBColor(0x0A,0x29,0x4F))
    add_text(s, "Final Database — data/db/bluestock_mf.db",
             0.5, 5.62, 8.0, 0.38, size=12, bold=True, colour=GOLD)
    for i, (lbl, val) in enumerate([
        ("Tables", "16"), ("Fund Records", "40"),
        ("NAV Rows", "46,000"), ("Transactions", "32,778"),
        ("Benchmark Rows", "8,050"), ("Live NAV Rows", "~19,798"),
    ]):
        lx = 0.5 + i * 2.1
        add_text(s, val, lx, 6.1, 2.0, 0.45,
                 size=22, bold=True, colour=WHITE, align=PP_ALIGN.CENTER)
        add_text(s, lbl, lx, 6.55, 2.0, 0.35,
                 size=10, colour=RGBColor(0xAA,0xCC,0xFF), align=PP_ALIGN.CENTER)

    footer(s, "Slide 4 of 12  |  Bluestock MF Analytics Platform")


def slide_05_eda1(prs):
    """Slide 5 — EDA Highlights (AUM & SIP)."""
    s = blank_slide(prs)
    fill_bg(s, LGRAY)
    header_bar(s, "EDA Highlights — Industry & Fund Trends",
               "AUM distribution · SIP inflows · Category analysis")

    # Left: top10 AUM chart
    img_aum = os.path.join(REPORTS, "top10_funds_aum.png")
    add_img(s, img_aum, 0.3, 1.25, 6.5, 4.4)
    add_text(s, "Top 10 Fund Houses by AUM",
             0.3, 5.72, 6.5, 0.35, size=11, bold=True,
             colour=NAVY, align=PP_ALIGN.CENTER)

    # Right: key findings
    bullet_col(s, [
        "HDFC, SBI, ICICI dominate with largest AUM share",
        "Equity category commands highest AUM concentration",
        "SIP inflows grew consistently over the analysis period",
        "Debt & liquid categories show stability in inflows",
        "Category inflows reflect investor risk-appetite shifts",
        "Folio count growth signals rising retail participation",
    ], 7.05, 1.25, 6.0, 3.9, title="  Key EDA Findings")

    # Stat row
    for i, (lbl, val) in enumerate([
        ("Fund Houses", "10"), ("Categories", "5"),
        ("Transactions", "32,778"), ("SIP Records", "48 months"),
    ]):
        kpi_card(s, lbl, val, 7.05 + i*1.55, 5.35, w=1.45, h=1.0)

    footer(s, "Slide 5 of 12  |  Bluestock MF Analytics Platform")


def slide_06_eda2(prs):
    """Slide 6 — EDA Highlights (Investor Behaviour)."""
    s = blank_slide(prs)
    fill_bg(s, LGRAY)
    header_bar(s, "EDA Highlights — Investor Behaviour",
               "Demographics · Transaction patterns · KYC segmentation")

    # Left findings
    bullet_col(s, [
        "30,146 KYC Verified  vs  2,632 KYC Pending (92% verified)",
        "Tier-1 cities account for the majority of transaction volume",
        "25–35 age group is the most active SIP investor cohort",
        "Lumpsum investments peak in Q4 — tax-saving season effect",
        "Male investors represent ~62% of total transaction count",
        "High-income segments prefer Direct plan & large-cap funds",
        "SIP continuity > 12 months seen in ~55% of active investors",
    ], 0.3, 1.25, 6.5, 4.6, title="  Investor Behaviour Insights")

    # Right: benchmark comparison chart
    img_bm = os.path.join(REPORTS, "benchmark_comparison.png")
    if os.path.isfile(img_bm):
        add_img(s, img_bm, 7.0, 1.25, 6.1, 4.6)
        add_text(s, "NAV vs Benchmark Comparison",
                 7.0, 5.88, 6.1, 0.35, size=11, bold=True,
                 colour=NAVY, align=PP_ALIGN.CENTER)
    else:
        bullet_col(s, [
            "NAV trends compared against Nifty 50 benchmark",
            "Most schemes outperformed benchmark over 3 years",
            "Direct plans consistently beat Regular plan returns",
        ], 7.0, 1.25, 6.1, 3.0, title="  Benchmark Context")

    footer(s, "Slide 6 of 12  |  Bluestock MF Analytics Platform")


def slide_07_performance1(prs):
    """Slide 7 — Performance Metrics."""
    s = blank_slide(prs)
    fill_bg(s, LGRAY)
    header_bar(s, "Performance Analytics — Metrics & Methodology",
               "CAGR · Sharpe Ratio · Alpha · Beta · Max Drawdown · VaR")

    # Metric cards (2 rows × 3)
    metrics = [
        ("CAGR",         "Compound Annual Growth Rate\nLong-term return measurement\nRange: 1.2% – 32.8%"),
        ("Sharpe Ratio", "Risk-adjusted return (return/σ)\nHighest: 1.45  |  Avg: 0.72\nPositive = rewarded for risk"),
        ("Alpha",        "Excess return vs benchmark\nAll 40 funds show positive α\nRange: 0.032 – 0.296"),
        ("Beta",         "Market sensitivity coefficient\nNear-zero β → fund-specific driver\nNot index-driven returns"),
        ("Max Drawdown", "Largest peak-to-trough decline\nWorst: -51.7%  |  Best: -0.1%\nKey downside risk indicator"),
        ("VaR 95%",      "Value at Risk (daily, 95% CI)\nWorst daily VaR: -2.69%\nAvg VaR: -1.2% per day"),
    ]
    for i, (title, desc) in enumerate(metrics):
        col = i % 3
        row = i // 3
        lx = 0.3 + col * 4.35
        ty = 1.35 + row * 2.3
        add_rect(s, lx, ty, 4.1, 2.1, NAVY)
        add_rect(s, lx, ty, 4.1, 0.45, BLUE)
        add_text(s, title, lx+0.12, ty+0.06, 3.86, 0.36,
                 size=14, bold=True, colour=WHITE)
        for j, line in enumerate(desc.split("\n")):
            add_text(s, line, lx+0.15, ty+0.55+j*0.45, 3.8, 0.42,
                     size=11, colour=RGBColor(0xCC,0xDD,0xFF))

    footer(s, "Slide 7 of 12  |  Bluestock MF Analytics Platform")


def slide_08_performance2(prs):
    """Slide 8 — Fund Scorecard & Top Performers."""
    s = blank_slide(prs)
    fill_bg(s, LGRAY)
    header_bar(s, "Fund Scorecard — Top Performers",
               "Composite score: Return + Sharpe + Alpha + Low Expense + Low Drawdown")

    # Top-5 chart on left
    img = os.path.join(REPORTS, "top10_fund_score.png")
    add_img(s, img, 0.3, 1.25, 6.5, 4.35)
    add_text(s, "Top 10 Funds by Composite Score",
             0.3, 5.65, 6.5, 0.35, size=11, bold=True,
             colour=NAVY, align=PP_ALIGN.CENTER)

    # Scorecard table on right
    add_rect(s, 7.05, 1.25, 6.0, 0.38, BLUE)
    for txt, lx in [("Fund", 7.1), ("CAGR", 10.1),
                    ("Sharpe", 10.9), ("Score", 11.9)]:
        add_text(s, txt, lx, 1.3, 0.9, 0.3, size=10, bold=True, colour=WHITE)

    top_funds = [
        ("120505  Small Cap Fund",   "32.8%", "1.18", "86.5"),
        ("119598  Mid Cap Fund",     "32.4%", "0.95", "81.6"),
        ("149324  Flexi Cap Fund",   "32.3%", "0.95", "80.7"),
        ("148567  Multi Cap Fund",   "30.9%", "1.45", "79.3"),
        ("100033  Large Cap Fund",   "30.1%", "1.09", "78.3"),
        ("120843  Equity Hybrid",    "30.9%", "1.31", "78.0"),
        ("149322  ELSS Fund",        "13.4%", "0.46", "38.4"),
        ("100016  Debt Short Term",  "2.6%",  "—",    "19.6"),
    ]
    for i, (name, cagr, sharpe, score) in enumerate(top_funds):
        ty = 1.63 + i * 0.46
        bg = LGRAY if i % 2 == 0 else RGBColor(0xE0,0xEA,0xF5)
        add_rect(s, 7.05, ty, 6.0, 0.44, bg)
        add_text(s, name,   7.1,  ty+0.06, 2.9, 0.35, size=10, colour=NAVY)
        add_text(s, cagr,   10.1, ty+0.06, 0.75, 0.35, size=10, colour=DKGRAY)
        add_text(s, sharpe, 10.9, ty+0.06, 0.9, 0.35, size=10, colour=DKGRAY)
        sc_col = GOLD if float(score) > 75 else DKGRAY
        add_text(s, score,  11.9, ty+0.06, 0.9, 0.35, size=10,
                 bold=(float(score) > 75), colour=sc_col)

    add_text(s,
             "Scoring weights: Return 30% · Sharpe 25% · Alpha 20% · Expense 15% · Drawdown 10%",
             7.05, 5.35, 6.0, 0.35, size=9,
             colour=RGBColor(0x66,0x66,0x66), align=PP_ALIGN.LEFT)

    footer(s, "Slide 8 of 12  |  Bluestock MF Analytics Platform")


def slide_09_dashboard(prs):
    """Slide 9 — Power BI Dashboard Overview."""
    s = blank_slide(prs)
    fill_bg(s, NAVY)
    header_bar(s, "Power BI Dashboard — Overview",
               "4 interactive report pages  |  dashboard/bluestock_mf_dashboard.pbix")
    # Override header bg already set; just add a contrasting body area
    add_rect(s, 0, 1.13, 13.33, 6.37, RGBColor(0xF5,0xF7,0xFA))

    pages = [
        ("🏭  Industry Overview",
         ["Total AUM KPI card", "AUM by fund house bar chart",
          "Category distribution pie", "Folio count trend line"]),
        ("📈  Fund Performance",
         ["Scheme ranking table", "CAGR & Sharpe column chart",
          "Max drawdown heat strip", "Alpha vs Beta scatter"]),
        ("👥  Investor Analytics",
         ["Age group bar chart", "City-tier donut chart",
          "Gender split KPI", "Income segment filter"]),
        ("💰  SIP & Market Trends",
         ["Monthly SIP inflow line", "Category inflow waterfall",
          "NAV trend overlay", "Benchmark comparison"]),
    ]
    for i, (title, pts) in enumerate(pages):
        col = i % 2
        row = i // 2
        lx = 0.35 + col * 6.55
        ty = 1.25 + row * 2.9
        add_rect(s, lx, ty, 6.25, 0.5, NAVY)
        add_text(s, title, lx+0.12, ty+0.08, 6.0, 0.36,
                 size=14, bold=True, colour=GOLD)
        add_rect(s, lx, ty+0.5, 6.25, 2.25, LGRAY)
        for j, pt in enumerate(pts):
            add_text(s, f"▸  {pt}", lx+0.2, ty+0.62+j*0.48, 5.9, 0.42,
                     size=11, colour=DKGRAY)

    # Feature strip
    add_rect(s, 0.3, 7.1, 12.73, 0.3, BLUE)
    add_text(s,
             "Features:  KPI Cards  ·  Slicers (Category, Fund House, Risk, Period)  "
             "·  Drill-down  ·  Cross-filter  ·  Executive layout",
             0.4, 7.12, 12.5, 0.25, size=9, colour=WHITE, align=PP_ALIGN.CENTER)

    footer(s, "Slide 9 of 12  |  Bluestock MF Analytics Platform")


def slide_10_advanced(prs):
    """Slide 10 — Advanced Analytics."""
    s = blank_slide(prs)
    fill_bg(s, LGRAY)
    header_bar(s, "Advanced Analytics",
               "CVaR · Rolling Sharpe · Cohort Analysis · HHI · Recommender")

    modules = [
        ("📉  Historical VaR & CVaR",
         "95% confidence level\nCVaR avg ~25% worse than VaR\nWorst daily loss: –2.69% (AMFI 119599)",
         NAVY),
        ("📊  Rolling 90-Day Sharpe",
         "Time-varying risk efficiency\nIdentifies consistency vs one-off peaks\nKey signal for fund manager skill",
         RGBColor(0x1A,0x5F,0x9E)),
        ("👥  Investor Cohort Analysis",
         "Grouped by joining period\nRetention & SIP continuity measured\nBehavioural segmentation by quarter",
         RGBColor(0x0D,0x47,0x7A)),
        ("🏭  HHI Sector Concentration",
         "Herfindahl-Hirschman Index\nDiversified (HHI < 0.20): 17 funds\nConcentrated (HHI ≥ 0.20): 17 funds",
         RGBColor(0x08,0x3A,0x6A)),
        ("⭐  Fund Recommender",
         "Rule-based tiered shortlist\nLow / Moderate / High risk tiers\nSorted by 3-yr return + Sharpe",
         RGBColor(0x0B,0x32,0x5C)),
        ("📈  SIP Continuity",
         "~55% investors active > 12 months\nHigh continuity = disciplined investing\nCohort dropout analysis included",
         NAVY),
    ]
    for i, (title, desc, col) in enumerate(modules):
        c = i % 3
        r = i // 3
        lx = 0.3 + c * 4.35
        ty = 1.35 + r * 2.7
        add_rect(s, lx, ty, 4.1, 0.45, col)
        add_text(s, title, lx+0.1, ty+0.06, 3.9, 0.36,
                 size=12, bold=True, colour=WHITE)
        add_rect(s, lx, ty+0.45, 4.1, 2.12, LGRAY)
        for j, line in enumerate(desc.split("\n")):
            add_text(s, f"▸  {line}", lx+0.15, ty+0.57+j*0.5, 3.8, 0.44,
                     size=11, colour=DKGRAY)

    footer(s, "Slide 10 of 12  |  Bluestock MF Analytics Platform")


def slide_11_findings(prs):
    """Slide 11 — Key Findings & Recommendations."""
    s = blank_slide(prs)
    fill_bg(s, LGRAY)
    header_bar(s, "Key Findings & Recommendations",
               "Evidence-backed conclusions from performance, risk & investor analysis")

    # Findings column
    findings = [
        "Risk-adjusted metrics reveal performance truth — raw CAGR alone is misleading",
        "All 40 funds generated positive alpha vs their benchmark",
        "Top fund (AMFI 120505): CAGR 32.8%, Sharpe 1.18, Score 86.5",
        "~50% of funds are 'Highly Concentrated' (HHI ≥ 0.20) — sector risk exists",
        "Worst max drawdown: –51.7% — critical for risk-averse investors",
        "92% KYC compliance (30,146 / 32,778 transactions verified)",
        "Tier-1 city investors dominate volume; Tier-2/3 show growth potential",
    ]
    bullet_col(s, findings, 0.3, 1.25, 6.5, 4.85, title="  Key Findings")

    # Recommendations column
    recs = [
        "Always compare Sharpe Ratio & Alpha alongside return figures",
        "Monitor HHI to avoid hidden sector concentration risk",
        "SIP investors should track 90-day rolling Sharpe for consistency",
        "Prefer low-expense Direct plans for long-term wealth creation",
        "Use the fund recommender to shortlist schemes by risk tier",
        "Dashboard slicers should be used together — avoid single-metric bias",
        "Extend analysis with macroeconomic indicators for fuller context",
    ]
    bullet_col(s, recs, 7.0, 1.25, 6.0, 4.85, title="  Recommendations")

    # KPI strip at bottom
    kpis = [
        ("Best Score",    "86.5"),
        ("Best CAGR",     "32.8%"),
        ("Best Sharpe",   "1.45"),
        ("Best Alpha",    "0.296"),
        ("Funds Scored",  "40"),
    ]
    for i, (lbl, val) in enumerate(kpis):
        kpi_card(s, lbl, val, 0.3 + i * 2.6, 6.2, w=2.45, h=1.0)

    footer(s, "Slide 11 of 12  |  Bluestock MF Analytics Platform")


def slide_12_conclusion(prs):
    """Slide 12 — Conclusion & Future Scope."""
    s = blank_slide(prs)
    fill_bg(s, NAVY)
    add_rect(s, 0, 0, 13.33, 0.18, GOLD)
    add_rect(s, 0, 7.32, 13.33, 0.18, GOLD)

    add_text(s, "Conclusion & Future Scope",
             0.5, 0.3, 12.3, 0.85,
             size=32, bold=True, colour=WHITE, align=PP_ALIGN.CENTER)
    add_rect(s, 1.5, 1.18, 10.33, 0.05, BLUE)

    # Conclusion box
    add_rect(s, 0.3, 1.4, 6.35, 5.2, RGBColor(0x0D,0x3A,0x6A))
    add_rect(s, 0.3, 1.4, 6.35, 0.42, BLUE)
    add_text(s, "  Project Conclusion", 0.4, 1.46, 6.1, 0.32,
             size=13, bold=True, colour=WHITE)
    conclusions = [
        "Built a complete end-to-end mutual fund analytics platform",
        "Integrated ETL, SQL, Python, and Power BI into one workflow",
        "Delivered actionable risk-adjusted investment intelligence",
        "Produced professional-grade report (17 sections, 15–20 pp)",
        "Created a reusable, reproducible analytics foundation",
        "All 40 AMFI codes validated — zero data integrity gaps",
        "v1.0 tagged and pushed to GitHub",
    ]
    for i, c in enumerate(conclusions):
        add_text(s, f"✔  {c}", 0.45, 1.95+i*0.53, 6.05, 0.46,
                 size=11, colour=RGBColor(0xCC,0xDD,0xFF))

    # Future scope box
    add_rect(s, 6.9, 1.4, 6.1, 5.2, RGBColor(0x0D,0x3A,0x6A))
    add_rect(s, 6.9, 1.4, 6.1, 0.42, RGBColor(0xD4,0x88,0x10))
    add_text(s, "  Future Scope", 7.0, 1.46, 5.9, 0.32,
             size=13, bold=True, colour=WHITE)
    future = [
        "Predictive NAV forecasting (LSTM / Prophet)",
        "Live market data feed with auto-refresh pipeline",
        "ML-based fund recommender (collaborative filtering)",
        "Cloud deployment — Power BI Service / Tableau Public",
        "Scenario analysis & portfolio allocation optimiser",
        "Macroeconomic feature integration (CPI, rates, FII)",
        "Mobile-friendly investor dashboard",
    ]
    for i, f in enumerate(future):
        add_text(s, f"➜  {f}", 6.95, 1.95+i*0.53, 5.9, 0.46,
                 size=11, colour=RGBColor(0xCC,0xDD,0xFF))

    # Final tagline
    add_rect(s, 0.3, 6.78, 12.73, 0.45, RGBColor(0x10,0x40,0x80))
    add_text(s,
             "Thank You  ·  Questions Welcome  ·  "
             "github.com/rockstar1234jd/mutual-fund-etl-pipeline",
             0.4, 6.83, 12.5, 0.36,
             size=13, bold=True, colour=GOLD, align=PP_ALIGN.CENTER)


# ── Main ──────────────────────────────────────────────────────────────────────

def build():
    prs = Presentation()
    prs.slide_width  = SLIDE_W
    prs.slide_height = SLIDE_H

    print("Building slides...")
    slide_01_title(prs);         print("  ✔ Slide 1  — Title")
    slide_02_objective(prs);     print("  ✔ Slide 2  — Project Objective")
    slide_03_datasets(prs);      print("  ✔ Slide 3  — Dataset Overview")
    slide_04_etl(prs);           print("  ✔ Slide 4  — ETL & Cleaning")
    slide_05_eda1(prs);          print("  ✔ Slide 5  — EDA: Industry Trends")
    slide_06_eda2(prs);          print("  ✔ Slide 6  — EDA: Investor Behaviour")
    slide_07_performance1(prs);  print("  ✔ Slide 7  — Performance Metrics")
    slide_08_performance2(prs);  print("  ✔ Slide 8  — Fund Scorecard")
    slide_09_dashboard(prs);     print("  ✔ Slide 9  — Power BI Dashboard")
    slide_10_advanced(prs);      print("  ✔ Slide 10 — Advanced Analytics")
    slide_11_findings(prs);      print("  ✔ Slide 11 — Findings & Recommendations")
    slide_12_conclusion(prs);    print("  ✔ Slide 12 — Conclusion & Future Scope")

    prs.save(OUTPUT)
    print(f"\n✅  Saved → {OUTPUT}")


if __name__ == "__main__":
    build()
