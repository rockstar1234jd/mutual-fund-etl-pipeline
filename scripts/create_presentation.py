"""
create_presentation.py
----------------------
Creates a clean, professional 12-slide PowerPoint presentation for the
Bluestock Mutual Fund Analytics Platform capstone project.

Usage:
    python scripts/create_presentation.py
    
Output:
    reports/Bluestock_MF_Final_Presentation.pptx
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
import os


def add_title_slide(prs):
    """Slide 1: Title Slide"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
    
    # Background
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(10, 41, 79)  # Navy
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(11.33), Inches(1.5))
    text_frame = title_box.text_frame
    text_frame.word_wrap = True
    
    p = text_frame.paragraphs[0]
    p.text = "Mutual Fund Analytics Platform"
    p.font.size = Pt(48)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER
    
    # Subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(3.8), Inches(11.33), Inches(0.8))
    text_frame = subtitle_box.text_frame
    
    p = text_frame.paragraphs[0]
    p.text = "End-to-End FinTech Analytics Capstone"
    p.font.size = Pt(24)
    p.font.color.rgb = RGBColor(245, 166, 35)  # Gold
    p.alignment = PP_ALIGN.CENTER

    
    # Presenter info
    presenter_box = slide.shapes.add_textbox(Inches(4.5), Inches(5), Inches(4.33), Inches(1))
    text_frame = presenter_box.text_frame
    
    p = text_frame.paragraphs[0]
    p.text = "Presented by: Aditya Sah\nData Analytics  |  FinTech Domain"
    p.font.size = Pt(18)
    p.font.color.rgb = RGBColor(200, 200, 200)
    p.alignment = PP_ALIGN.CENTER
    
    # Footer
    footer = slide.shapes.add_textbox(Inches(1), Inches(7), Inches(11.33), Inches(0.3))
    text_frame = footer.text_frame
    p = text_frame.paragraphs[0]
    p.text = "Python  •  Pandas  •  SQLite  •  Power BI  •  7-Day Capstone Workflow"
    p.font.size = Pt(12)
    p.font.color.rgb = RGBColor(150, 150, 150)
    p.alignment = PP_ALIGN.CENTER


def add_objective_slide(prs):
    """Slide 2: Project Objective"""
    slide = prs.slides.add_slide(prs.slide_layouts[1])  # Title and Content
    
    title = slide.shapes.title
    title.text = "Project Objective"
    title.text_frame.paragraphs[0].font.size = Pt(32)
    title.text_frame.paragraphs[0].font.bold = True
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Build a comprehensive mutual fund analytics platform that transforms raw data into actionable investment intelligence"
    
    for bullet_text in [
        "Consolidate 10+ fragmented mutual fund datasets into one unified platform",
        "Build automated ETL pipeline for data cleaning and standardization",
        "Design SQLite database for structured storage and fast querying",
        "Calculate risk-adjusted performance metrics (CAGR, Sharpe, Alpha, Beta)",
        "Create interactive Power BI dashboard for business insights",
        "Implement advanced analytics: CVaR, Rolling Sharpe, HHI, Fund Recommender",
        "Deliver professional report and presentation for academic evaluation"
    ]:
        p = tf.add_paragraph()
        p.text = bullet_text
        p.level = 1
        p.font.size = Pt(16)


def add_datasets_slide(prs):
    """Slide 3: Dataset Overview"""
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    
    title = slide.shapes.title
    title.text = "Dataset Overview"
    title.text_frame.paragraphs[0].font.size = Pt(32)
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "10 Core Datasets + 6 Live NAV Feeds"
    
    datasets = [
        "01. Fund Master — 40 schemes, 10 fund houses, risk & expense data",
        "02. NAV History — Daily NAV time-series (~46,000 rows)",
        "03. AUM by Fund House — Asset trends across fund houses",
        "04. Monthly SIP Inflows — Recurring investment patterns",
        "05. Category Inflows — Inflow/outflow by fund category",
        "06. Industry Folio Count — Investor participation metrics",
        "07. Scheme Performance — CAGR, Alpha, Beta, Sharpe, Drawdown",
        "08. Investor Transactions — 32,778 records with demographics",
        "09. Portfolio Holdings — Sector & stock allocations",
        "10. Benchmark Indices — Nifty 50 & other index series (8,050 rows)",
        "  + 6 Live NAV Feeds — Fetched via MFAPI for major bluechip funds"
    ]
    
    for ds in datasets:
        p = tf.add_paragraph()
        p.text = ds
        p.level = 1
        p.font.size = Pt(14)



def add_etl_slide(prs):
    """Slide 4: ETL Pipeline"""
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    
    title = slide.shapes.title
    title.text = "ETL Pipeline & Data Cleaning"
    title.text_frame.paragraphs[0].font.size = Pt(32)
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Extract → Transform → Load"
    tf.paragraphs[0].font.size = Pt(20)
    tf.paragraphs[0].font.bold = True
    
    stages = [
        ("EXTRACT", ["Read 16 raw CSV files", "Profile data types & missing values",
                     "Identify duplicates and anomalies"]),
        ("TRANSFORM", ["Parse date columns to datetime", "Remove duplicate rows",
                       "Validate NAV > 0 and amounts > 0", "Standardize text labels",
                       "Convert numeric columns"]),
        ("LOAD", ["Save cleaned files to data/processed/",
                  "Load into SQLite via SQLAlchemy", "16 tables with 107K+ total rows",
                  "Verify integrity with check_db.py"])
    ]
    
    for stage_name, stage_items in stages:
        p = tf.add_paragraph()
        p.text = stage_name
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = RGBColor(31, 119, 180)
        
        for item in stage_items:
            p = tf.add_paragraph()
            p.text = item
            p.level = 1
            p.font.size = Pt(14)


def add_eda_slide(prs):
    """Slide 5: EDA Highlights"""
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    
    title = slide.shapes.title
    title.text = "Exploratory Data Analysis — Key Findings"
    title.text_frame.paragraphs[0].font.size = Pt(32)
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Industry & Market Trends"
    tf.paragraphs[0].font.bold = True
    
    findings = [
        "HDFC, SBI, and ICICI dominate with largest AUM share",
        "Equity category commands highest AUM concentration",
        "SIP inflows grew consistently — disciplined investing behavior",
        "92% KYC compliance rate (30,146 verified / 32,778 total)",
        "Tier-1 cities account for majority of transaction volume",
        "25-35 age group is the most active SIP investor cohort",
        "High-income segments prefer Direct plans over Regular plans"
    ]
    
    for finding in findings:
        p = tf.add_paragraph()
        p.text = finding
        p.level = 1
        p.font.size = Pt(16)



def add_performance_slide(prs):
    """Slide 6: Performance Analytics"""
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    
    title = slide.shapes.title
    title.text = "Performance Analytics — Metrics"
    title.text_frame.paragraphs[0].font.size = Pt(32)
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Risk-Adjusted Performance Measurement"
    tf.paragraphs[0].font.bold = True
    
    metrics = [
        "CAGR — Compound Annual Growth Rate (Range: 1.2% to 32.8%)",
        "Sharpe Ratio — Risk-adjusted return metric (Best: 1.45 | Avg: 0.72)",
        "Alpha — Excess return vs benchmark (All 40 funds positive α)",
        "Beta — Market sensitivity coefficient (Near-zero indicates fund-specific drivers)",
        "Max Drawdown — Largest peak-to-trough decline (Worst: -51.7% | Best: -0.1%)",
        "VaR 95% — Value at Risk at 95% confidence (Avg daily VaR: -1.2%)",
        "Fund Scorecard — Composite score combining all metrics"
    ]
    
    for metric in metrics:
        p = tf.add_paragraph()
        p.text = metric
        p.level = 1
        p.font.size = Pt(15)


def add_scorecard_slide(prs):
    """Slide 7: Fund Scorecard"""
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    
    title = slide.shapes.title
    title.text = "Fund Scorecard — Top Performers"
    title.text_frame.paragraphs[0].font.size = Pt(32)
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Top 5 Mutual Funds by Composite Score"
    tf.paragraphs[0].font.bold = True
    
    top_funds = [
        "🥇  AMFI 120505 — Score: 86.5 | CAGR: 32.8% | Sharpe: 1.18",
        "🥈  AMFI 119598 — Score: 81.6 | CAGR: 32.4% | Sharpe: 0.95",
        "🥉  AMFI 149324 — Score: 80.7 | CAGR: 32.3% | Sharpe: 0.95",
        "      AMFI 148567 — Score: 79.3 | CAGR: 30.9% | Sharpe: 1.45 (Highest)",
        "      AMFI 100033 — Score: 78.3 | CAGR: 30.1% | Sharpe: 1.09"
    ]
    
    for fund in top_funds:
        p = tf.add_paragraph()
        p.text = fund
        p.level = 1
        p.font.size = Pt(16)
    
    p = tf.add_paragraph()
    p.text = " "
    p = tf.add_paragraph()
    p.text = "Scoring Formula: Return Rank (30%) + Sharpe Rank (25%) + Alpha Rank (20%) + Low Expense (15%) + Low Drawdown (10%)"
    p.level = 1
    p.font.size = Pt(12)
    p.font.italic = True



def add_dashboard_slide(prs):
    """Slide 8: Power BI Dashboard"""
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    
    title = slide.shapes.title
    title.text = "Power BI Dashboard — Interactive Analytics"
    title.text_frame.paragraphs[0].font.size = Pt(32)
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "4 Report Pages with Interactive Visuals"
    tf.paragraphs[0].font.bold = True
    
    pages = [
        ("Industry Overview", ["Total AUM KPI card", "AUM by fund house bar chart",
                               "Category distribution pie", "Folio count trend"]),
        ("Fund Performance", ["Scheme ranking table", "CAGR & Sharpe comparison",
                              "Max drawdown heat map", "Alpha vs Beta scatter"]),
        ("Investor Analytics", ["Age group segmentation", "City-tier analysis",
                                "Gender split visualization", "Income bracket filters"]),
        ("SIP & Market Trends", ["Monthly SIP inflow trends", "Category inflow waterfall",
                                 "NAV trend overlay", "Benchmark comparison"])
    ]
    
    for page_name, features in pages:
        p = tf.add_paragraph()
        p.text = f"{page_name}"
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = RGBColor(31, 119, 180)
        
        for feature in features:
            p = tf.add_paragraph()
            p.text = feature
            p.level = 1
            p.font.size = Pt(13)


def add_advanced_slide(prs):
    """Slide 9: Advanced Analytics"""
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    
    title = slide.shapes.title
    title.text = "Advanced Analytics"
    title.text_frame.paragraphs[0].font.size = Pt(32)
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Deep Dive Risk & Portfolio Intelligence"
    tf.paragraphs[0].font.bold = True
    
    modules = [
        "Historical VaR & CVaR — 95% confidence level downside risk estimation",
        "Rolling 90-Day Sharpe Ratio — Time-varying risk-adjusted performance tracking",
        "Investor Cohort Analysis — Retention & SIP continuity by joining period",
        "HHI Sector Concentration — Herfindahl index (50% funds are concentrated)",
        "Fund Recommender — Rule-based tiered shortlist by risk appetite",
        "SIP Continuity Analysis — 55% investors active > 12 months",
        "Max Drawdown Analysis — Identifies peak-to-trough risk exposure"
    ]
    
    for module in modules:
        p = tf.add_paragraph()
        p.text = module
        p.level = 1
        p.font.size = Pt(15)



def add_findings_slide(prs):
    """Slide 10: Key Findings"""
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    
    title = slide.shapes.title
    title.text = "Key Findings"
    title.text_frame.paragraphs[0].font.size = Pt(32)
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Evidence-Backed Investment Insights"
    tf.paragraphs[0].font.bold = True
    
    findings = [
        "✓  Risk-adjusted metrics (Sharpe, Alpha) are more reliable than CAGR alone",
        "✓  All 40 funds generated positive alpha vs their benchmarks",
        "✓  Best performing fund: AMFI 120505 (Score 86.5, CAGR 32.8%, Sharpe 1.18)",
        "✓  50% of funds are 'Highly Concentrated' (HHI ≥ 0.20) — sector risk exists",
        "✓  Worst max drawdown was -51.7% — critical for risk assessment",
        "✓  92% KYC compliance indicates strong regulatory adherence",
        "✓  Tier-1 cities dominate volume, but Tier-2/3 show growth potential"
    ]
    
    for finding in findings:
        p = tf.add_paragraph()
        p.text = finding
        p.level = 1
        p.font.size = Pt(15)


def add_recommendations_slide(prs):
    """Slide 11: Recommendations"""
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    
    title = slide.shapes.title
    title.text = "Recommendations"
    title.text_frame.paragraphs[0].font.size = Pt(32)
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Actionable Investment Guidelines"
    tf.paragraphs[0].font.bold = True
    
    recommendations = [
        "Always compare Sharpe Ratio & Alpha alongside CAGR for true performance",
        "Monitor HHI to avoid hidden sector concentration risk",
        "SIP investors should track rolling Sharpe for consistency signals",
        "Prefer low-expense Direct plans for long-term wealth creation",
        "Use the fund recommender to shortlist schemes by risk tier",
        "Dashboard slicers should be used together to avoid single-metric bias",
        "Extend analysis with macroeconomic indicators for fuller context"
    ]
    
    for rec in recommendations:
        p = tf.add_paragraph()
        p.text = rec
        p.level = 1
        p.font.size = Pt(15)



def add_conclusion_slide(prs):
    """Slide 12: Conclusion & Future Scope"""
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    
    title = slide.shapes.title
    title.text = "Conclusion & Future Scope"
    title.text_frame.paragraphs[0].font.size = Pt(32)
    
    # Left side: Conclusion
    left_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(6), Inches(5))
    tf = left_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "Project Conclusion"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = RGBColor(31, 119, 180)
    
    conclusions = [
        "✔  Built complete end-to-end analytics platform",
        "✔  Integrated ETL, SQL, Python, Power BI",
        "✔  Delivered risk-adjusted investment intelligence",
        "✔  Professional 17-section report (15-20 pages)",
        "✔  40/40 AMFI codes validated successfully",
        "✔  v1.0 tagged and pushed to GitHub"
    ]
    
    for conclusion in conclusions:
        p = tf.add_paragraph()
        p.text = conclusion
        p.font.size = Pt(14)
        p.space_before = Pt(6)
    
    # Right side: Future Scope
    right_box = slide.shapes.add_textbox(Inches(6.8), Inches(1.5), Inches(6), Inches(5))
    tf = right_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "Future Enhancements"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = RGBColor(245, 166, 35)
    
    future = [
        "➤  Predictive NAV forecasting (LSTM/Prophet)",
        "➤  Live market data feed with auto-refresh",
        "➤  ML-based fund recommender",
        "➤  Cloud deployment (Power BI Service)",
        "➤  Portfolio optimization algorithms",
        "➤  Macroeconomic feature integration",
        "➤  Mobile-friendly dashboard"
    ]
    
    for item in future:
        p = tf.add_paragraph()
        p.text = item
        p.font.size = Pt(14)
        p.space_before = Pt(6)
    
    # Footer
    footer_box = slide.shapes.add_textbox(Inches(1), Inches(7), Inches(11.33), Inches(0.3))
    tf = footer_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Thank You  •  Questions Welcome  •  github.com/rockstar1234jd/mutual-fund-etl-pipeline"
    p.font.size = Pt(12)
    p.font.color.rgb = RGBColor(100, 100, 100)
    p.alignment = PP_ALIGN.CENTER



def main():
    """Build the complete 12-slide presentation"""
    prs = Presentation()
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)
    
    print("Building presentation...")
    
    add_title_slide(prs)
    print("  ✓ Slide 1  — Title")
    
    add_objective_slide(prs)
    print("  ✓ Slide 2  — Project Objective")
    
    add_datasets_slide(prs)
    print("  ✓ Slide 3  — Dataset Overview")
    
    add_etl_slide(prs)
    print("  ✓ Slide 4  — ETL Pipeline")
    
    add_eda_slide(prs)
    print("  ✓ Slide 5  — EDA Highlights")
    
    add_performance_slide(prs)
    print("  ✓ Slide 6  — Performance Analytics")
    
    add_scorecard_slide(prs)
    print("  ✓ Slide 7  — Fund Scorecard")
    
    add_dashboard_slide(prs)
    print("  ✓ Slide 8  — Power BI Dashboard")
    
    add_advanced_slide(prs)
    print("  ✓ Slide 9  — Advanced Analytics")
    
    add_findings_slide(prs)
    print("  ✓ Slide 10 — Key Findings")
    
    add_recommendations_slide(prs)
    print("  ✓ Slide 11 — Recommendations")
    
    add_conclusion_slide(prs)
    print("  ✓ Slide 12 — Conclusion & Future Scope")
    
    output_file = "reports/Bluestock_MF_Final_Presentation.pptx"
    prs.save(output_file)
    
    print(f"\n✅  Presentation saved successfully!")
    print(f"    Location: {output_file}")
    print(f"    Slides: 12")
    print(f"\n    Open with: Microsoft PowerPoint, Google Slides, or LibreOffice Impress")


if __name__ == "__main__":
    main()
