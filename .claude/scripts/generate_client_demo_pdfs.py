#!/usr/bin/env python3
"""
Generate Client Demo PDFs for 10x-Team Toolkit
Shows HOW clients use specific skills/commands to achieve outcomes
"""

import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from xml.sax.saxutils import escape

# Output directory
OUTPUT_DIR = r"C:\Users\Anit\Downloads\MasterClass-January\Demo"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Colors
PRIMARY = HexColor("#6366F1")  # Indigo
DARK = HexColor("#1F2937")
GRAY = HexColor("#6B7280")
LIGHT_BG = HexColor("#F3F4F6")

def get_styles():
    """Custom styles for the PDF"""
    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name='MainTitle',
        fontSize=24,
        fontName='Helvetica-Bold',
        textColor=PRIMARY,
        spaceAfter=20,
        alignment=1  # Center
    ))

    styles.add(ParagraphStyle(
        name='Subtitle',
        fontSize=12,
        fontName='Helvetica',
        textColor=GRAY,
        spaceAfter=30,
        alignment=1
    ))

    styles.add(ParagraphStyle(
        name='SectionHead',
        fontSize=14,
        fontName='Helvetica-Bold',
        textColor=DARK,
        spaceBefore=20,
        spaceAfter=10
    ))

    styles.add(ParagraphStyle(
        name='BodyContent',
        fontSize=10,
        fontName='Helvetica',
        textColor=DARK,
        spaceAfter=8,
        leading=14
    ))

    styles.add(ParagraphStyle(
        name='CommandStyle',
        fontSize=10,
        fontName='Courier',
        textColor=PRIMARY,
        backColor=LIGHT_BG,
        spaceAfter=6,
        leftIndent=10,
        rightIndent=10
    ))

    styles.add(ParagraphStyle(
        name='StepText',
        fontSize=10,
        fontName='Helvetica',
        textColor=DARK,
        spaceAfter=4,
        leftIndent=20
    ))

    return styles


def create_pdf(filename, title, subtitle, skills, commands, workflow_steps, example_output):
    """Create a single demo PDF"""
    filepath = os.path.join(OUTPUT_DIR, filename)
    doc = SimpleDocTemplate(filepath, pagesize=letter,
                           topMargin=0.75*inch, bottomMargin=0.75*inch,
                           leftMargin=0.75*inch, rightMargin=0.75*inch)

    styles = get_styles()
    story = []

    # Header
    story.append(Paragraph("10x Team Toolkit", styles['Subtitle']))
    story.append(Paragraph(title, styles['MainTitle']))
    story.append(Paragraph(subtitle, styles['Subtitle']))
    story.append(Spacer(1, 20))

    # Skills Used Section
    story.append(Paragraph("SKILLS ACTIVATED", styles['SectionHead']))
    for skill in skills:
        story.append(Paragraph(f"[OK] {skill['name']} - {skill['desc']}", styles['BodyContent']))
    story.append(Spacer(1, 10))

    # Commands Section
    story.append(Paragraph("COMMANDS TO EXECUTE", styles['SectionHead']))
    for cmd in commands:
        story.append(Paragraph(f"$ {escape(cmd['cmd'])}", styles['CommandStyle']))
        story.append(Paragraph(f"   {escape(cmd['desc'])}", styles['StepText']))
    story.append(Spacer(1, 10))

    # Workflow Section
    story.append(Paragraph("WORKFLOW (Step-by-Step)", styles['SectionHead']))
    for i, step in enumerate(workflow_steps, 1):
        story.append(Paragraph(f"Step {i}: {step}", styles['BodyContent']))
    story.append(Spacer(1, 10))

    # Example Output Section
    story.append(Paragraph("EXAMPLE OUTPUT", styles['SectionHead']))
    story.append(Paragraph(example_output, styles['BodyContent']))

    # Footer
    story.append(Spacer(1, 30))
    story.append(Paragraph("Developed by 10x.in | https://10x.in", styles['Subtitle']))

    doc.build(story)
    print(f"[OK] Created: {filepath}")
    return filepath


def main():
    """Generate all 5 demo PDFs"""

    # PDF 1: High-Vibe Content Creation
    create_pdf(
        "01-High-Vibe-Content-With-10x-Team.pdf",
        "High-Vibe Content Creation",
        "Plan and create engaging content consistently (3x/week)",
        skills=[
            {"name": "content-marketing", "desc": "Content strategy, editorial calendars, topic clusters"},
            {"name": "copywriting", "desc": "50+ writing styles, AIDA/PAS formulas, headlines"},
            {"name": "ai-multimodal", "desc": "AI image/video generation with Gemini"},
        ],
        commands=[
            {"cmd": "/content:good <topic>", "desc": "Generate high-quality content with brand voice"},
            {"cmd": "/content:fast <topic>", "desc": "Quick content drafts for rapid iteration"},
            {"cmd": "/write:blog <topic>", "desc": "SEO-optimized blog posts with structure"},
            {"cmd": "/design:generate <prompt>", "desc": "AI-generated images for content"},
        ],
        workflow_steps=[
            "Run /plan to create a content calendar for the week",
            "Use content-marketing skill to map topic clusters",
            "Execute /content:good for each piece with brand guidelines",
            "Generate visuals with /design:generate",
            "Review with /review:codebase for quality check",
            "Schedule via social-media skill for distribution"
        ],
        example_output="Output: 3 blog posts/week with matching social posts, images, and email snippets. All following your brand voice extracted from docs/brand-guidelines.md"
    )

    # PDF 2: Intent-Driven SEO
    create_pdf(
        "02-Intent-Driven-SEO-With-10x-Team.pdf",
        "Intent-Driven SEO",
        "Drive targeted traffic through search that actually converts",
        skills=[
            {"name": "seo-optimization", "desc": "Keyword research via ReviewWeb.site API, GSC integration"},
            {"name": "content-marketing", "desc": "Topic clusters, content audit, pillar pages"},
            {"name": "analytics", "desc": "Performance tracking, attribution modeling"},
        ],
        commands=[
            {"cmd": "/seo:keywords <niche>", "desc": "Research keywords with volume, difficulty, CPC"},
            {"cmd": "/seo:audit <url>", "desc": "Technical SEO audit with actionable fixes"},
            {"cmd": "/seo:pseo <template>", "desc": "Programmatic SEO page generation"},
            {"cmd": "/analyze:report", "desc": "Generate SEO performance reports"},
        ],
        workflow_steps=[
            "Run /seo:keywords to find high-intent keywords",
            "Use seo-optimization skill scripts for GSC data",
            "Execute /seo:audit for technical issues",
            "Create content with /content:good targeting keywords",
            "Generate JSON+LD schema via skill references",
            "Track with /analyze:report for conversion data"
        ],
        example_output="Output: Keyword research report, technical audit, optimized content, JSON+LD schemas, and GSC performance tracking. All exportable to CSV/JSON."
    )

    # PDF 3: Landing Pages That Convert
    create_pdf(
        "03-Landing-Pages-With-10x-Team.pdf",
        "Landing Pages That Convert",
        "Build conversion-optimized landing pages with multi-agent workflow",
        skills=[
            {"name": "landing-page", "desc": "6-agent coordinated workflow for LP creation"},
            {"name": "copywriting", "desc": "Headlines, CTAs, social proof, objection handling"},
            {"name": "ui-ux-pro-max", "desc": "Design system, responsive layouts, animations"},
            {"name": "frontend-design", "desc": "Production-ready HTML/CSS/JS output"},
        ],
        commands=[
            {"cmd": "/lp <product>", "desc": "Launch full landing page workflow"},
            {"cmd": "/landing-page <product>", "desc": "Same as /lp with more options"},
            {"cmd": "/copy:formula AIDA <offer>", "desc": "Generate copy using proven formulas"},
            {"cmd": "/design:good <style>", "desc": "Create immersive page design"},
        ],
        workflow_steps=[
            "Run /lp to start the multi-agent workflow",
            "Discovery Agent analyzes your requirements",
            "Copywriting Agent generates headlines, CTAs, body",
            "Design Agent creates visual layout",
            "Frontend Agent outputs production code",
            "Project Manager reviews against requirements",
            "Output: Complete landing page ready to deploy"
        ],
        example_output="Output: Full landing page with hero, benefits, social proof, FAQ, CTA sections. Includes HTML/CSS/JS, copy document, and design specs. Conversion-optimized structure."
    )

    # PDF 4: End-to-End Campaigns
    create_pdf(
        "04-End-to-End-Campaigns-With-10x-Team.pdf",
        "End-to-End Campaigns",
        "Run cohesive marketing campaigns across email, ads, and social",
        skills=[
            {"name": "campaign-management", "desc": "Campaign briefs, timelines, budget allocation"},
            {"name": "email-marketing", "desc": "Drip sequences, automation flows, A/B testing"},
            {"name": "ads-management", "desc": "Google Ads, Meta Ads campaign setup"},
            {"name": "social-media", "desc": "Multi-platform content, scheduling"},
            {"name": "analytics", "desc": "Cross-channel attribution, ROI tracking"},
        ],
        commands=[
            {"cmd": "/campaign:create <name>", "desc": "Create comprehensive campaign plan"},
            {"cmd": "/campaign:email <sequence>", "desc": "Build email drip sequence"},
            {"cmd": "/email:sequence <topic>", "desc": "Generate complete email flow"},
            {"cmd": "/social:schedule <content>", "desc": "Schedule social posts"},
            {"cmd": "/analyze:report", "desc": "Campaign performance dashboard"},
        ],
        workflow_steps=[
            "Run /campaign:create to generate campaign brief",
            "Use campaign-management skill for timeline/budget",
            "Execute /email:sequence for nurture emails",
            "Create ad copy with /content:fast",
            "Schedule social with /social:schedule",
            "Launch via workflow-engine for coordination",
            "Track with /analyze:report for optimization"
        ],
        example_output="Output: Campaign brief, email sequences (5-7 emails), ad copy variants, social posts calendar, budget allocation, and unified analytics dashboard."
    )

    # PDF 5: Adaptive Messaging
    create_pdf(
        "05-Adaptive-Messaging-With-10x-Team.pdf",
        "Adaptive Messaging",
        "A/B test and iterate on messaging rapidly",
        skills=[
            {"name": "copywriting", "desc": "50 writing styles, formula variations, headlines"},
            {"name": "analytics", "desc": "A/B test analysis, conversion tracking"},
            {"name": "content-marketing", "desc": "Content performance, iteration workflows"},
        ],
        commands=[
            {"cmd": "/write:fast <message>", "desc": "Quick copy variations for testing"},
            {"cmd": "/write:good <message>", "desc": "High-quality copy with brand voice"},
            {"cmd": "/content:cro <page>", "desc": "Conversion rate optimization analysis"},
            {"cmd": "/write:audit <content>", "desc": "Audit copy against best practices"},
        ],
        workflow_steps=[
            "Run /write:fast to generate 5-10 headline variants",
            "Use copywriting skill formulas (AIDA, PAS, 4Us)",
            "Execute /content:cro for current page analysis",
            "Create test variants with different styles",
            "Track with analytics skill A/B frameworks",
            "Iterate using /write:audit for optimization",
            "Deploy winning variants across channels"
        ],
        example_output="Output: 10+ headline variants, 5 CTA variations, copy audit report, A/B test framework, and iteration recommendations. Rapid testing cycle in hours, not weeks."
    )

    print(f"\n[OK] All 5 demo PDFs created in: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
