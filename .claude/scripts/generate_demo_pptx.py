#!/usr/bin/env python3
"""
Generate 10x Team Demo PPTX Presentation
Shows skills, commands, mock placeholders, and file structures
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor as RgbColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# Output path
OUTPUT_DIR = r"C:\Users\Anit\Downloads\MasterClass-January\Demo"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "10x-Team-Demo-v3.pptx")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Colors - Matching user's slide designs
DARK = RgbColor(0x1b, 0x18, 0x1a)       # #1b181a - Dark background
CREAM = RgbColor(0xf6, 0xe7, 0xd8)      # #f6e7d8 - Cream/beige light background
ORANGE = RgbColor(0xf1, 0x72, 0x16)     # #f17216 - Orange accent
WHITE = RgbColor(255, 255, 255)         # #ffffff - White text
BLACK = RgbColor(0, 0, 0)               # #000000 - Black text
GRAY = RgbColor(0xd9, 0xd9, 0xd9)       # #d9d9d9 - Light gray
PRIMARY = ORANGE  # Accent color

# Skills data
SKILLS = [
    {
        "name": "Content Marketing",
        "skill_file": "content-marketing",
        "subtitle": "Plan and create high-vibe content consistently",
        "commands": ["/content:good <topic>", "/content:fast <topic>", "/write:blog <topic>"],
        "main_command": "/content:good \"AI-Powered Marketing Strategies\"",
        "what_it_does": [
            "Content strategy and editorial calendars",
            "Topic cluster mapping for SEO",
            "50+ writing styles from copywriting skill",
            "Blog post templates and structures"
        ],
        "agents_used": ["content-creator", "copywriter", "seo-specialist"],
        "speaker_intro": "Let me show you how 10x Team handles content creation. With a single command, we activate the content-marketing skill which orchestrates multiple agents to produce high-quality, brand-aligned content. Watch how it pulls from your brand guidelines automatically.",
        "speaker_command": "I'm running the content good command now. Notice how it reads your brand voice from the guidelines file, applies proven copywriting formulas, and structures the content for maximum engagement. This would normally take hours - we'll have it in seconds.",
        "speaker_mock": "Here's the actual output from the command. Notice the professional structure, SEO optimization, and how it matches your brand voice perfectly. You can see the headlines follow proven formulas like AIDA and PAS.",
        "speaker_agents": "Behind the scenes, 10x Team uses specialized agents. The content-creator agent handles strategy, the copywriter agent applies formulas, and the seo-specialist ensures search visibility. Each agent is defined in the .claude/agents folder.",
        "speaker_subagents": "These agents can spawn sub-agents for specific tasks. For example, the content-creator might spawn a researcher to gather trends, or a headline-generator for A/B test variants. This is the power of agentic workflows."
    },
    {
        "name": "SEO Optimization",
        "skill_file": "seo-optimization",
        "subtitle": "Drive targeted traffic through search that converts",
        "commands": ["/seo:keywords <niche>", "/seo:audit <url>", "/seo:pseo <template>"],
        "main_command": "/seo:keywords \"SaaS marketing automation\"",
        "what_it_does": [
            "Keyword research via ReviewWeb.site API",
            "Google Search Console integration",
            "Technical SEO audits",
            "JSON+LD schema generation",
            "Programmatic SEO templates"
        ],
        "agents_used": ["seo-specialist", "attraction-specialist", "analytics-analyst"],
        "speaker_intro": "Now let's look at SEO - the foundation of organic growth. 10x Team's seo-optimization skill connects to real APIs for actual keyword data, not just AI guesses. It integrates with Google Search Console for your real performance metrics.",
        "speaker_command": "Running the keywords command now. This connects to ReviewWeb.site API to pull actual search volume, keyword difficulty, and CPC data. No more guessing - you get real market intelligence.",
        "speaker_mock": "Look at this keyword research output. Real search volumes, difficulty scores, and CPC estimates. The skill also suggests related keywords and content gaps your competitors are missing.",
        "speaker_agents": "The SEO workflow uses the seo-specialist for technical audits, attraction-specialist for content gaps, and analytics-analyst for performance tracking. These agents work together seamlessly.",
        "speaker_subagents": "Sub-agents handle specialized tasks like schema generation, sitemap analysis, and Core Web Vitals measurement. The system scales to handle enterprise-level SEO requirements."
    },
    {
        "name": "Landing Page",
        "skill_file": "landing-page",
        "subtitle": "Build conversion-optimized pages with multi-agent workflow",
        "commands": ["/lp <product>", "/landing-page <product>"],
        "main_command": "/lp \"10x Team - AI Marketing Automation\"",
        "what_it_does": [
            "6-agent coordinated workflow",
            "Discovery, Copywriting, Design agents",
            "Frontend code generation",
            "Project Manager quality review",
            "Brand-aligned output"
        ],
        "agents_used": ["discovery-agent", "copywriting-agent", "design-agent", "frontend-agent", "pm-agent"],
        "speaker_intro": "This is where 10x Team really shines - the landing page skill. It's not just one AI writing copy. It's a coordinated team of 6 specialized agents working together, each with expertise in their domain.",
        "speaker_command": "Watch what happens when I run the LP command. First, the Discovery Agent analyzes requirements. Then Copywriting creates headlines and CTAs. Design handles visual layout. Frontend outputs production code. And the PM reviews everything.",
        "speaker_mock": "Here's the complete landing page output. Notice the hero section, benefits, social proof, FAQ, and CTA - all structured for maximum conversion. The HTML, CSS, and JavaScript are production-ready.",
        "speaker_agents": "The landing-page skill orchestrates 5 specialized agents: Discovery analyzes your market, Copywriting applies proven formulas, Design creates visual hierarchy, Frontend codes it, and the PM ensures quality.",
        "speaker_subagents": "Each agent can spawn sub-agents. The Copywriting agent might spawn a headline-tester for variants. The Design agent might spawn a color-optimizer. This is true agentic AI at work."
    },
    {
        "name": "Campaign Management",
        "skill_file": "campaign-management",
        "subtitle": "Run cohesive campaigns across email, ads, and social",
        "commands": ["/campaign:create <name>", "/campaign:email <sequence>", "/email:sequence <topic>"],
        "main_command": "/campaign:create \"Q1 Product Launch\"",
        "what_it_does": [
            "End-to-end campaign planning",
            "Multi-channel coordination",
            "Email drip sequences",
            "Budget allocation frameworks",
            "Performance tracking"
        ],
        "agents_used": ["campaign-manager", "email-wizard", "social-media-manager", "analytics-analyst"],
        "speaker_intro": "Marketing campaigns require coordination across multiple channels. 10x Team's campaign-management skill handles the entire workflow - from brief to execution to analytics. One command orchestrates everything.",
        "speaker_command": "Creating a campaign now. The system generates a comprehensive brief, email sequences, social content calendar, ad copy variants, and budget allocation - all coordinated for maximum impact.",
        "speaker_mock": "Look at this campaign output. You get a complete brief, 7-email drip sequence, social posts for 4 weeks, ad copy variants, and a budget breakdown. Everything aligned to your goals.",
        "speaker_agents": "Campaign orchestration uses campaign-manager for planning, email-wizard for sequences, social-media-manager for content, and analytics-analyst for tracking. They share context automatically.",
        "speaker_subagents": "Sub-agents handle channel-specific tasks. The email-wizard spawns subject-line-optimizer and send-time-predictor. The social-media-manager spawns platform-adapters for each network."
    },
    {
        "name": "Copywriting",
        "skill_file": "copywriting",
        "subtitle": "A/B test and iterate on messaging rapidly",
        "commands": ["/write:fast <message>", "/write:good <message>", "/content:cro <page>"],
        "main_command": "/write:fast \"Launch announcement for AI marketing tool\"",
        "what_it_does": [
            "50+ writing styles catalog",
            "AIDA, PAS, BAB, 4Ps formulas",
            "Headline templates",
            "Email copy patterns",
            "Style extraction from your docs"
        ],
        "agents_used": ["copywriter", "content-creator", "funnel-architect"],
        "speaker_intro": "Finally, let's look at rapid iteration. The copywriting skill gives you 50 writing styles and proven formulas. You can generate dozens of variants in seconds for A/B testing.",
        "speaker_command": "Running write fast now. Watch how quickly it generates multiple headline variants using different formulas - AIDA for attention, PAS for problem-solving, 4Us for urgency.",
        "speaker_mock": "Here are 10+ headline variants, each using a different copywriting formula. You also get CTA variations, email subject lines, and social hooks. Ready for A/B testing immediately.",
        "speaker_agents": "The copywriter agent applies formulas, content-creator handles structure, and funnel-architect optimizes for conversion. Together they produce high-converting copy at scale.",
        "speaker_subagents": "Sub-agents include headline-generator, cta-optimizer, and style-extractor. The style-extractor can analyze your existing content and replicate your brand voice exactly."
    }
]


# ============================================================
# INTRO SLIDES - Arjun's Introduction (8 slides)
# ============================================================

def add_intro_title_slide(prs):
    """Slide 1: Arjun Introduction Title"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # Dark background
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = DARK
    bg.line.fill.background()

    # Name
    title = slide.shapes.add_textbox(Inches(0.5), Inches(2.2), Inches(9), Inches(1.2))
    tf = title.text_frame
    p = tf.paragraphs[0]
    p.text = "Arjun"
    p.font.size = Pt(72)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    # Title
    sub = slide.shapes.add_textbox(Inches(0.5), Inches(3.5), Inches(9), Inches(0.8))
    tf = sub.text_frame
    p = tf.paragraphs[0]
    p.text = "Founder, OpenAnalyst"
    p.font.size = Pt(28)
    p.font.color.rgb = ORANGE
    p.alignment = PP_ALIGN.CENTER

    # Tagline
    tag = slide.shapes.add_textbox(Inches(0.5), Inches(4.5), Inches(9), Inches(0.6))
    tf = tag.text_frame
    p = tf.paragraphs[0]
    p.text = "15+ Years in MarTech | Data | Automation"
    p.font.size = Pt(20)
    p.font.color.rgb = GRAY
    p.alignment = PP_ALIGN.CENTER

    # Speaker notes
    notes = slide.notes_slide
    notes.notes_text_frame.text = """Hello everyone, I'm Arjun, Founder of OpenAnalyst.

Over the past 15+ years, I've been deeply involved in marketing technology, data analytics, and automation.

My journey started with search engines and Google, and today I'm going to share how that experience has led to something truly exciting - AI-powered marketing automation that turns data into dollars in real-time."""


def add_journey_slide(prs):
    """Slide 2: 15+ Years MarTech Journey"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # Cream background
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = CREAM
    bg.line.fill.background()

    # Orange accent bar
    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(0.3))
    accent.fill.solid()
    accent.fill.fore_color.rgb = ORANGE
    accent.line.fill.background()

    # Title
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.8), Inches(9), Inches(0.8))
    tf = title.text_frame
    p = tf.paragraphs[0]
    p.text = "The Journey"
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = BLACK

    # Timeline items
    timeline = slide.shapes.add_textbox(Inches(0.5), Inches(2), Inches(9), Inches(4.5))
    tf = timeline.text_frame
    tf.word_wrap = True

    milestones = [
        ("Search Engines & Google", "Where it all began - understanding user intent"),
        ("Marketing Technology", "Building systems that connect data to decisions"),
        ("Multiple Tech Companies", "Scaling automation across industries"),
        ("AI & Automation", "The convergence of data science and marketing"),
        ("Today: OpenAnalyst", "Turning 15+ years into actionable intelligence")
    ]

    for title_text, desc in milestones:
        p = tf.add_paragraph()
        p.text = f"-> {title_text}"
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = ORANGE
        p.space_before = Pt(12)

        p = tf.add_paragraph()
        p.text = f"   {desc}"
        p.font.size = Pt(14)
        p.font.color.rgb = BLACK

    notes = slide.notes_slide
    notes.notes_text_frame.text = """My journey in marketing technology spans over 15 years.

It started with search engines and Google - understanding how people search, what they want, and how to connect them with solutions.

From there, I moved through multiple tech companies, each time building systems that turned raw data into actionable marketing decisions.

The common thread? Automation. Finding ways to make data work for you, not the other way around.

Today at OpenAnalyst, we're taking everything I've learned and applying it to AI-powered marketing."""


def add_data_to_dollars_slide(prs):
    """Slide 3: Data to Dollars Philosophy"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # Dark background
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = DARK
    bg.line.fill.background()

    # Main statement
    title = slide.shapes.add_textbox(Inches(0.5), Inches(2), Inches(9), Inches(1.5))
    tf = title.text_frame
    p = tf.paragraphs[0]
    p.text = "Data"
    p.font.size = Pt(60)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    # Arrow
    arrow = slide.shapes.add_textbox(Inches(0.5), Inches(3.2), Inches(9), Inches(0.8))
    tf = arrow.text_frame
    p = tf.paragraphs[0]
    p.text = "------>"
    p.font.size = Pt(40)
    p.font.color.rgb = ORANGE
    p.alignment = PP_ALIGN.CENTER

    # Dollars
    dollars = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(9), Inches(1.5))
    tf = dollars.text_frame
    p = tf.paragraphs[0]
    p.text = "Dollars"
    p.font.size = Pt(60)
    p.font.bold = True
    p.font.color.rgb = ORANGE
    p.alignment = PP_ALIGN.CENTER

    # Subtitle
    sub = slide.shapes.add_textbox(Inches(0.5), Inches(5.5), Inches(9), Inches(0.6))
    tf = sub.text_frame
    p = tf.paragraphs[0]
    p.text = "In Real-Time"
    p.font.size = Pt(24)
    p.font.color.rgb = GRAY
    p.alignment = PP_ALIGN.CENTER

    notes = slide.notes_slide
    notes.notes_text_frame.text = """This is the core philosophy that drives everything I do.

Data to Dollars. In real-time.

Every data point your business collects is an opportunity. An opportunity to understand your customer better. An opportunity to take action. An opportunity to generate revenue.

But here's the key - it has to happen in real-time. The moment between when a customer shows intent and when you respond to that intent is where money is made or lost.

Let me show you what I mean with a real example..."""


def add_amazon_case_slide(prs):
    """Slide 4: Amazon Cart Abandonment Case Study"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # Cream background
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = CREAM
    bg.line.fill.background()

    # Orange accent bar
    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(0.3))
    accent.fill.solid()
    accent.fill.fore_color.rgb = ORANGE
    accent.line.fill.background()

    # Title
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.6), Inches(9), Inches(0.8))
    tf = title.text_frame
    p = tf.paragraphs[0]
    p.text = "The Amazon Example"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = BLACK

    # The number
    big_num = slide.shapes.add_textbox(Inches(0.5), Inches(1.8), Inches(9), Inches(1.5))
    tf = big_num.text_frame
    p = tf.paragraphs[0]
    p.text = "$0.5 Billion"
    p.font.size = Pt(72)
    p.font.bold = True
    p.font.color.rgb = ORANGE
    p.alignment = PP_ALIGN.CENTER

    # Explanation
    exp = slide.shapes.add_textbox(Inches(0.5), Inches(3.5), Inches(9), Inches(0.6))
    tf = exp.text_frame
    p = tf.paragraphs[0]
    p.text = "from Cart Abandonment Emails"
    p.font.size = Pt(24)
    p.font.color.rgb = BLACK
    p.alignment = PP_ALIGN.CENTER

    # Details
    details = slide.shapes.add_textbox(Inches(0.5), Inches(4.5), Inches(9), Inches(2))
    tf = details.text_frame
    tf.word_wrap = True

    points = [
        "Customer adds item to cart",
        "Customer leaves without buying",
        "Data point captured in real-time",
        "Automated email triggered",
        "Customer returns and completes purchase"
    ]

    for i, point in enumerate(points, 1):
        p = tf.add_paragraph()
        p.text = f"{i}. {point}"
        p.font.size = Pt(16)
        p.font.color.rgb = BLACK
        p.space_before = Pt(6)

    notes = slide.notes_slide
    notes.notes_text_frame.text = """Amazon. Half a billion dollars. From a simple email.

Here's what happens: A customer adds something to their cart, then leaves. That's a data point. Amazon captures it in real-time.

Within minutes, an automated email goes out - "You left something in your cart."

That simple action - turning a data point into an automated response - generates over $500 million in recovered revenue for Amazon.

This is what I mean by Data to Dollars in real-time. The data point is worthless unless you act on it. The action is worthless unless it's automated. The automation is worthless unless it's immediate.

And this is exactly what we're going to show you today with 10x Team - how to build these kinds of automated, data-driven marketing workflows."""


def add_martech_evolution_slide(prs):
    """Slide 5: MarTech Evolution"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # Dark background
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = DARK
    bg.line.fill.background()

    # Title
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.8))
    tf = title.text_frame
    p = tf.paragraphs[0]
    p.text = "The Evolution of MarTech"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = WHITE

    # Evolution timeline
    evo = slide.shapes.add_textbox(Inches(0.5), Inches(1.8), Inches(9), Inches(5))
    tf = evo.text_frame
    tf.word_wrap = True

    stages = [
        ("2000s", "Search Engines", "Keywords, rankings, manual optimization"),
        ("2010s", "Marketing Automation", "Email platforms, CRMs, basic triggers"),
        ("2020s", "AI Marketing", "Predictive analytics, personalization"),
        ("NOW", "Agentic AI", "Autonomous workflows, real-time decisions")
    ]

    for era, title_text, desc in stages:
        p = tf.add_paragraph()
        p.text = f"{era}: {title_text}"
        p.font.size = Pt(22)
        p.font.bold = True
        p.font.color.rgb = ORANGE
        p.space_before = Pt(16)

        p = tf.add_paragraph()
        p.text = f"     {desc}"
        p.font.size = Pt(16)
        p.font.color.rgb = WHITE

    notes = slide.notes_slide
    notes.notes_text_frame.text = """I've lived through every stage of this evolution.

In the 2000s, it was all about search engines. Google changed everything. We learned to optimize for keywords, build links, chase rankings.

The 2010s brought marketing automation. Email platforms, CRMs, basic triggers. "If customer does X, send email Y."

The 2020s introduced AI marketing. Predictive analytics. Personalization at scale. Machine learning models predicting customer behavior.

But NOW - we're entering the age of Agentic AI. This is fundamentally different. We're not just predicting what customers will do. We're building autonomous systems that take action on their own.

AI Agents that research, plan, create, and execute - without waiting for human input at every step.

This is what gets me excited. This is what I've been building toward for 15 years."""


def add_ai_revolution_slide(prs):
    """Slide 6: AI Marketing Revolution"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # Cream background
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = CREAM
    bg.line.fill.background()

    # Orange accent bar
    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(0.3))
    accent.fill.solid()
    accent.fill.fore_color.rgb = ORANGE
    accent.line.fill.background()

    # Title
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.6), Inches(9), Inches(0.8))
    tf = title.text_frame
    p = tf.paragraphs[0]
    p.text = "AI Marketing = Automation at Scale"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = BLACK

    # Comparison
    comp = slide.shapes.add_textbox(Inches(0.5), Inches(1.8), Inches(4), Inches(4))
    tf = comp.text_frame

    p = tf.paragraphs[0]
    p.text = "Before:"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = BLACK

    before = ["Manual content creation", "One campaign at a time", "Hours per blog post", "Reactive decisions", "Human bottlenecks"]
    for item in before:
        p = tf.add_paragraph()
        p.text = f"X  {item}"
        p.font.size = Pt(14)
        p.font.color.rgb = BLACK
        p.space_before = Pt(6)

    # After column
    comp2 = slide.shapes.add_textbox(Inches(5), Inches(1.8), Inches(4.5), Inches(4))
    tf = comp2.text_frame

    p = tf.paragraphs[0]
    p.text = "After:"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = ORANGE

    after = ["AI-generated content", "Parallel campaign execution", "Minutes per blog post", "Proactive automation", "Agents work 24/7"]
    for item in after:
        p = tf.add_paragraph()
        p.text = f"->  {item}"
        p.font.size = Pt(14)
        p.font.color.rgb = BLACK
        p.space_before = Pt(6)

    notes = slide.notes_slide
    notes.notes_text_frame.text = """The AI marketing revolution isn't about replacing marketers. It's about removing the bottlenecks.

Before: You'd spend hours writing one blog post. Run one campaign at a time. Make reactive decisions based on yesterday's data.

After: AI agents generate content in minutes. Multiple campaigns run in parallel. Proactive automation responds to data in real-time.

And the biggest shift? Agents work 24/7. They don't sleep. They don't take breaks. They don't forget to follow up.

This is what we're going to demonstrate today."""


def add_last_12_months_slide(prs):
    """Slide 7: Last 12 Months Excitement"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # Dark background
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = DARK
    bg.line.fill.background()

    # Title
    title = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(1))
    tf = title.text_frame
    p = tf.paragraphs[0]
    p.text = "The Last 12 Months"
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    # Excitement
    exc = slide.shapes.add_textbox(Inches(0.5), Inches(2.8), Inches(9), Inches(1))
    tf = exc.text_frame
    p = tf.paragraphs[0]
    p.text = "The Most Exciting Time in My Career"
    p.font.size = Pt(28)
    p.font.color.rgb = ORANGE
    p.alignment = PP_ALIGN.CENTER

    # What changed
    changes = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(9), Inches(2.5))
    tf = changes.text_frame
    tf.word_wrap = True

    items = [
        "Claude Code + AI Agents emerged",
        "Skills became programmable workflows",
        "Automation reached a new level",
        "Data to Dollars became instant"
    ]

    for item in items:
        p = tf.add_paragraph()
        p.text = f"->  {item}"
        p.font.size = Pt(18)
        p.font.color.rgb = WHITE
        p.space_before = Pt(10)
        p.alignment = PP_ALIGN.CENTER

    notes = slide.notes_slide
    notes.notes_text_frame.text = """The last 12 months have been the most exciting time in my 15+ year career.

Why? Because everything I've been working toward finally came together.

Claude Code emerged as a platform for building AI agents. Not just chatbots - actual agents that can research, plan, create, and execute.

Skills became programmable. You can now define exactly how an AI agent should approach a task, what tools it should use, what quality standards to apply.

Automation reached a new level. We're not talking about "if X then Y" anymore. We're talking about agents that reason, adapt, and improve.

And Data to Dollars? It became instant. Real-time. Automatic.

This is what I've been building. This is what I want to show you."""


def add_enter_skills_slide(prs):
    """Slide 8: Enter Skills - Bridge to Demo"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # Cream background
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = CREAM
    bg.line.fill.background()

    # Orange accent bar
    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(0.3))
    accent.fill.solid()
    accent.fill.fore_color.rgb = ORANGE
    accent.line.fill.background()

    # Title
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.6), Inches(9), Inches(0.8))
    tf = title.text_frame
    p = tf.paragraphs[0]
    p.text = "Enter: Skills"
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = BLACK

    # Subtitle
    sub = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(0.6))
    tf = sub.text_frame
    p = tf.paragraphs[0]
    p.text = "How to Set Up AI-Powered Marketing Workflows"
    p.font.size = Pt(20)
    p.font.color.rgb = ORANGE

    # What we'll cover
    content = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(4))
    tf = content.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "What I'm going to show you:"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = BLACK
    p.space_after = Pt(16)

    demos = [
        ("Content Marketing", "Create high-quality content in seconds"),
        ("SEO Optimization", "Real keyword data and technical audits"),
        ("Landing Pages", "6-agent workflow for conversion"),
        ("Campaign Management", "Multi-channel orchestration"),
        ("Copywriting", "50+ formulas, instant A/B variants")
    ]

    for skill_name, desc in demos:
        p = tf.add_paragraph()
        p.text = f"->  {skill_name}: {desc}"
        p.font.size = Pt(16)
        p.font.color.rgb = BLACK
        p.space_before = Pt(8)

    notes = slide.notes_slide
    notes.notes_text_frame.text = """Now let me show you how this all comes together.

10x Team is built on a concept called Skills. Each skill is a specialized AI workflow designed for a specific marketing task.

Today I'm going to demonstrate 5 key skills:

1. Content Marketing - Watch an AI agent create high-quality, brand-aligned content in seconds.

2. SEO Optimization - Real keyword data from actual APIs. Not AI guessing - real market intelligence.

3. Landing Pages - This is where it gets exciting. A team of 6 AI agents working together to create conversion-optimized pages.

4. Campaign Management - Multi-channel orchestration. Email, social, ads - all coordinated automatically.

5. Copywriting - 50+ proven formulas. Generate dozens of A/B test variants instantly.

For each skill, I'll show you:
- What it does
- The command to run it
- The actual output
- The agents working behind the scenes

Let's get started."""


def add_title_slide(prs):
    """Add the opening title slide"""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    # Background - Dark (#1b181a)
    background = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(7.5))
    background.fill.solid()
    background.fill.fore_color.rgb = DARK
    background.line.fill.background()

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "10x Team"
    p.font.size = Pt(60)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    # Subtitle - Orange accent
    sub_box = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(9), Inches(1))
    tf = sub_box.text_frame
    p = tf.paragraphs[0]
    p.text = "AI-Powered Marketing Automation Toolkit"
    p.font.size = Pt(28)
    p.font.color.rgb = ORANGE
    p.alignment = PP_ALIGN.CENTER

    # Tagline - Gray
    tag_box = slide.shapes.add_textbox(Inches(0.5), Inches(5), Inches(9), Inches(0.5))
    tf = tag_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Developed by 10x.in"
    p.font.size = Pt(18)
    p.font.color.rgb = GRAY
    p.alignment = PP_ALIGN.CENTER

    # Speaker notes
    notes_slide = slide.notes_slide
    notes_slide.notes_text_frame.text = """Welcome everyone. Today I'm going to show you 10x Team - a comprehensive AI-powered marketing automation toolkit.

What makes 10x Team different? It's not just another AI tool. It's an entire system of specialized agents, skills, and workflows that work together autonomously.

Think of it as having a full marketing team at your fingertips - content creators, SEO specialists, copywriters, campaign managers - all powered by AI and coordinated by Claude Code.

Let me show you what this looks like in practice."""


def add_skill_intro_slide(prs, skill):
    """Add skill introduction slide - Cream background"""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    # Background - Cream (#f6e7d8)
    background = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(7.5))
    background.fill.solid()
    background.fill.fore_color.rgb = CREAM
    background.line.fill.background()

    # Orange accent bar at top
    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(0.3))
    accent.fill.solid()
    accent.fill.fore_color.rgb = ORANGE
    accent.line.fill.background()

    # Skill name - Black text
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.8), Inches(9), Inches(1))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = skill["name"]
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = BLACK

    # Subtitle - Orange
    sub_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.6), Inches(9), Inches(0.5))
    tf = sub_box.text_frame
    p = tf.paragraphs[0]
    p.text = skill["subtitle"]
    p.font.size = Pt(20)
    p.font.color.rgb = ORANGE

    # What it does
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(4))
    tf = content_box.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "What This Skill Does:"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = BLACK
    p.space_after = Pt(12)

    for item in skill["what_it_does"]:
        p = tf.add_paragraph()
        p.text = f"-> {item}"
        p.font.size = Pt(16)
        p.font.color.rgb = BLACK
        p.space_before = Pt(8)

    # Skill file reference - Gray
    ref_box = slide.shapes.add_textbox(Inches(0.5), Inches(6.5), Inches(9), Inches(0.5))
    tf = ref_box.text_frame
    p = tf.paragraphs[0]
    p.text = f"Skill: .claude/skills/{skill['skill_file']}/SKILL.md"
    p.font.size = Pt(12)
    p.font.color.rgb = GRAY

    # Speaker notes
    notes_slide = slide.notes_slide
    notes_slide.notes_text_frame.text = skill["speaker_intro"]


def add_command_slide(prs, skill):
    """Add command execution slide - Dark background"""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    # Background - Dark (#1b181a)
    background = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(7.5))
    background.fill.solid()
    background.fill.fore_color.rgb = DARK
    background.line.fill.background()

    # Title - White
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Running the Command"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = WHITE

    # Command box - slightly lighter dark with orange border
    cmd_bg = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(1.8), Inches(9), Inches(1.2))
    cmd_bg.fill.solid()
    cmd_bg.fill.fore_color.rgb = RgbColor(0x2a, 0x26, 0x28)  # Slightly lighter than DARK
    cmd_bg.line.color.rgb = ORANGE

    cmd_box = slide.shapes.add_textbox(Inches(0.7), Inches(2.1), Inches(8.6), Inches(0.8))
    tf = cmd_box.text_frame
    p = tf.paragraphs[0]
    p.text = f"$ {skill['main_command']}"
    p.font.size = Pt(20)
    p.font.name = "Consolas"
    p.font.color.rgb = ORANGE  # Orange for command

    # Available commands
    avail_box = slide.shapes.add_textbox(Inches(0.5), Inches(3.5), Inches(9), Inches(3))
    tf = avail_box.text_frame

    p = tf.paragraphs[0]
    p.text = "Available Commands:"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.space_after = Pt(16)

    for cmd in skill["commands"]:
        p = tf.add_paragraph()
        p.text = cmd
        p.font.size = Pt(16)
        p.font.name = "Consolas"
        p.font.color.rgb = GRAY  # Gray for secondary commands
        p.space_before = Pt(8)

    # Speaker notes
    notes_slide = slide.notes_slide
    notes_slide.notes_text_frame.text = skill["speaker_command"]


def add_mock_slide(prs, skill):
    """Add mock placeholder slide - Cream background"""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    # Background - Cream (#f6e7d8)
    background = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(7.5))
    background.fill.solid()
    background.fill.fore_color.rgb = CREAM
    background.line.fill.background()

    # Title - Black
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = f"{skill['name']} - Output"
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = BLACK

    # Mock placeholder box - White with orange border
    mock_bg = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(1.2), Inches(9), Inches(5.5))
    mock_bg.fill.solid()
    mock_bg.fill.fore_color.rgb = WHITE
    mock_bg.line.color.rgb = ORANGE
    mock_bg.line.width = Pt(2)

    # Insert mocks text - Orange
    mock_text = slide.shapes.add_textbox(Inches(0.5), Inches(3.5), Inches(9), Inches(1))
    tf = mock_text.text_frame
    p = tf.paragraphs[0]
    p.text = "INSERT MOCKS HERE"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = ORANGE
    p.alignment = PP_ALIGN.CENTER

    # Instruction - Gray
    inst_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.5), Inches(9), Inches(0.5))
    tf = inst_box.text_frame
    p = tf.paragraphs[0]
    p.text = "(Add screenshot of command output here)"
    p.font.size = Pt(14)
    p.font.color.rgb = GRAY
    p.alignment = PP_ALIGN.CENTER

    # Speaker notes
    notes_slide = slide.notes_slide
    notes_slide.notes_text_frame.text = skill["speaker_mock"]


def add_agents_slide(prs, skill):
    """Add agents file structure slide - Cream background"""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    # Background - Cream (#f6e7d8)
    background = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(7.5))
    background.fill.solid()
    background.fill.fore_color.rgb = CREAM
    background.line.fill.background()

    # Orange accent bar
    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(0.3))
    accent.fill.solid()
    accent.fill.fore_color.rgb = ORANGE
    accent.line.fill.background()

    # Title - Black
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.6), Inches(9), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Agents Behind the Scenes"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = BLACK

    # Agents list
    agents_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.8), Inches(4), Inches(4))
    tf = agents_box.text_frame

    p = tf.paragraphs[0]
    p.text = "Agents Used:"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = BLACK
    p.space_after = Pt(12)

    for agent in skill["agents_used"]:
        p = tf.add_paragraph()
        p.text = f"[+] {agent}"
        p.font.size = Pt(16)
        p.font.color.rgb = ORANGE  # Orange accent
        p.space_before = Pt(8)

    # File structure
    struct_box = slide.shapes.add_textbox(Inches(5), Inches(1.8), Inches(4.5), Inches(4))
    tf = struct_box.text_frame

    p = tf.paragraphs[0]
    p.text = "File Structure:"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = BLACK
    p.space_after = Pt(12)

    structure = [
        ".claude/",
        "  agents/",
        f"    {skill['agents_used'][0]}.md",
        f"    {skill['agents_used'][1] if len(skill['agents_used']) > 1 else '...'}.md",
        "    ...",
        "  skills/",
        f"    {skill['skill_file']}/",
        "      SKILL.md",
        "      references/",
        "      scripts/"
    ]

    for line in structure:
        p = tf.add_paragraph()
        p.text = line
        p.font.size = Pt(14)
        p.font.name = "Consolas"
        p.font.color.rgb = BLACK
        p.space_before = Pt(4)

    # Speaker notes
    notes_slide = slide.notes_slide
    notes_slide.notes_text_frame.text = skill["speaker_agents"]


def add_subagents_slide(prs, skill):
    """Add sub-agents explanation slide - Dark background"""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    # Background - Dark (#1b181a)
    background = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(7.5))
    background.fill.solid()
    background.fill.fore_color.rgb = DARK
    background.line.fill.background()

    # Title - White
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Sub-Agent Orchestration"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = WHITE

    # Diagram description
    desc_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5))
    tf = desc_box.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "How Agents Spawn Sub-Agents:"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = ORANGE  # Orange accent
    p.space_after = Pt(20)

    # Flow diagram as text - White with orange highlights
    flow = [
        f"Main Skill: {skill['skill_file']}",
        "        |",
        "        v",
        f"Primary Agent: {skill['agents_used'][0]}",
        "        |",
        "   +---------+---------+",
        "   |         |         |",
        "   v         v         v",
        "Sub-Agent  Sub-Agent  Sub-Agent",
        "(Research) (Generate) (Optimize)"
    ]

    for line in flow:
        p = tf.add_paragraph()
        p.text = line
        p.font.size = Pt(16)
        p.font.name = "Consolas"
        p.font.color.rgb = WHITE
        p.space_before = Pt(4)

    # Key insight - Gray
    insight_box = slide.shapes.add_textbox(Inches(0.5), Inches(6.2), Inches(9), Inches(0.8))
    tf = insight_box.text_frame
    p = tf.paragraphs[0]
    p.text = "\"Autonomous workflows that scale without human intervention\""
    p.font.size = Pt(16)
    p.font.italic = True
    p.font.color.rgb = GRAY
    p.alignment = PP_ALIGN.CENTER

    # Speaker notes
    notes_slide = slide.notes_slide
    notes_slide.notes_text_frame.text = skill["speaker_subagents"]


def add_closing_slide(prs):
    """Add closing slide - Dark background"""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    # Background - Dark (#1b181a)
    background = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(7.5))
    background.fill.solid()
    background.fill.fore_color.rgb = DARK
    background.line.fill.background()

    # Title - White
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "10x Your Marketing"
    p.font.size = Pt(48)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    # Tagline - Orange
    tag_box = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(9), Inches(1))
    tf = tag_box.text_frame
    p = tf.paragraphs[0]
    p.text = "AI Agents. Autonomous Workflows. Real Results."
    p.font.size = Pt(24)
    p.font.color.rgb = ORANGE
    p.alignment = PP_ALIGN.CENTER

    # Contact - Gray
    contact_box = slide.shapes.add_textbox(Inches(0.5), Inches(5.5), Inches(9), Inches(1))
    tf = contact_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Developed by 10x.in | https://10x.in"
    p.font.size = Pt(18)
    p.font.color.rgb = GRAY
    p.alignment = PP_ALIGN.CENTER

    # Speaker notes
    notes_slide = slide.notes_slide
    notes_slide.notes_text_frame.text = """That's 10x Team - a complete marketing automation toolkit powered by AI agents.

What you've seen today:
- 5 core marketing skills
- Dozens of ready-to-use commands
- Autonomous agent orchestration
- Production-ready outputs

The future of marketing isn't about working harder. It's about building systems that work for you.

Questions? Let's discuss how 10x Team can transform your marketing workflow."""


def main():
    """Generate the presentation"""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # ============================================================
    # PART 1: INTRO SLIDES (8 slides about Arjun)
    # ============================================================
    add_intro_title_slide(prs)      # 1. Arjun intro
    add_journey_slide(prs)          # 2. 15+ years journey
    add_data_to_dollars_slide(prs)  # 3. Data -> Dollars
    add_amazon_case_slide(prs)      # 4. Amazon $0.5B case
    add_martech_evolution_slide(prs)  # 5. MarTech evolution
    add_ai_revolution_slide(prs)    # 6. AI Marketing revolution
    add_last_12_months_slide(prs)   # 7. Last 12 months excitement
    add_enter_skills_slide(prs)     # 8. Enter: Skills (bridge to demo)

    # ============================================================
    # PART 2: 10x TEAM DEMO
    # ============================================================
    # Title slide for demo section
    add_title_slide(prs)

    # Skills loop
    for skill in SKILLS:
        add_skill_intro_slide(prs, skill)
        add_command_slide(prs, skill)
        add_mock_slide(prs, skill)
        add_agents_slide(prs, skill)
        add_subagents_slide(prs, skill)

    # Closing slide
    add_closing_slide(prs)

    # Save
    prs.save(OUTPUT_FILE)
    print(f"[OK] Presentation created: {OUTPUT_FILE}")
    print(f"[OK] Total slides: {len(prs.slides)}")


if __name__ == "__main__":
    main()
