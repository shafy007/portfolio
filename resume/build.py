#!/usr/bin/env python3
"""Builds three tailored one-page resumes (HTML -> PDF with headless Chrome).

    python3 resume/build.py

Outputs resume/pdf/<name>.pdf. Edit the data below, rerun, and check each is one page.
"""
import html
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "pdf"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORTFOLIO = "portfolio-personal-d79c.vercel.app"

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: -apple-system, "Helvetica Neue", Arial, sans-serif; color: #1f2937; font-size: 8.8pt; line-height: 1.32; width: 210mm; height: 297mm; padding: 10.5mm 13mm 8mm; }
h1 { font-size: 22pt; letter-spacing: -0.4px; color: #0f172a; line-height: 1.05; }
.role { color: #15803d; font-weight: 700; font-size: 10.5pt; margin-top: 2px; }
.contact { color: #475569; font-size: 8.3pt; margin-top: 3px; }
.contact b { color: #1f2937; font-weight: 600; }
h2 { font-size: 8.7pt; letter-spacing: 1.3px; text-transform: uppercase; color: #15803d; border-bottom: 1.2px solid #15803d; padding-bottom: 1.5px; margin: 7px 0 3.5px; }
p { margin-bottom: 2px; }
.venture { border: 1.2px solid #15803d; background: #f0fdf4; border-radius: 4px; padding: 5px 9px 4px; margin-top: 7px; }
.venture h3 { font-size: 10.3pt; color: #14532d; display: flex; justify-content: space-between; align-items: baseline; }
.venture h3 span { font-size: 7.8pt; font-weight: 600; color: #15803d; letter-spacing: .4px; }
.venture .prod { margin-top: 2.5px; }
.venture .prod b, .row b, .skills p b, li b { color: #0f172a; }
.row { display: flex; justify-content: space-between; align-items: baseline; margin-top: 3.5px; }
.row b { font-size: 9.3pt; }
.row span { color: #475569; font-size: 8.2pt; white-space: nowrap; }
ul { padding-left: 12px; margin-top: 1px; }
li { margin-bottom: 1px; }
.cols { display: flex; gap: 14px; }
.cols > div { flex: 1; }
"""

CONTACT = (
    f'Noida, India | +91 7004937299 | <b>shafquatali93@gmail.com</b> | <b>{PORTFOLIO}</b><br>'
    "linkedin.com/in/shafquat-majid-b469b01b3 | github.com/shafy007 | medium.com/@shafquat786"
)

# Reused experience blocks -------------------------------------------------

def role(title, meta, bullets):
    lis = "".join(f"<li>{b}</li>" for b in bullets)
    return f'<div class="row"><b>{title}</b><span>{meta}</span></div><ul>{lis}</ul>'

INTERN = '<div class="row"><b>Flutter Developer Intern — Simba Developers</b><span>Remote | Jul 2021 – Dec 2021</span></div>'

EDU = """<div><h2>Education</h2>
<div class="row" style="margin-top:2px"><b>B.Tech, Computer Science Engineering</b><span>2017 – 2021</span></div>
<p>Dr. APJ Abdul Kalam Technical University (AKTU), Uttar Pradesh</p></div>"""


def venture(title, tag, prods):
    ps = "".join(f'<p class="prod">{p}</p>' for p in prods)
    return f'<div class="venture"><h3>{title} <span>{tag}</span></h3>{ps}</div>'


def skills(rows):
    return '<div class="skills">' + "".join(f"<p><b>{k}:</b> {v}</p>" for k, v in rows) + "</div>"


def bullets(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def proj(title, stack, where, points):
    lis = "".join(f"<li>{x}</li>" for x in points)
    return (f'<div class="proj"><div class="row"><b>{title}</b><span><i>{stack}</i> | {where}</span></div><ul>{lis}</ul></div>')


def page(role_line, summary, body, extra_css=""):
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Shafquat Majid — Resume</title><style>{CSS}{extra_css}</style></head><body>
<h1>Shafquat Majid</h1><div class="role">{role_line}</div><div class="contact">{CONTACT}</div>
<h2>Professional Summary</h2><p>{summary}</p>
{body}
</body></html>"""

WEAR = [
    "<b>Wristdex</b> (Wear OS, Flutter Flame): a sci-fi Pokémon scanner for the watch with search, favorites, stats and evolution chains, bezel scrolling and cached PokéAPI data. In closed testing on Google Play.",
    "<b>Hands:Off</b> (Wear OS + developer tools): approve your coding agent's permission prompts from your wrist. Kotlin Wear OS app, Node.js relay with end-to-end encrypted requests, adapters for Claude Code, Codex, Cursor and Antigravity, and VS Code and JetBrains extensions. In closed testing on Google Play.",
]

# --------------------------------------------------------------------------
# 1. Flutter
# --------------------------------------------------------------------------
CHIPS_CSS = """
.chips { display: flex; gap: 6px; margin-top: 7px; }
.chips div { flex: 1; border: 1px solid #bbf7d0; background: #f0fdf4; border-radius: 4px; padding: 3px 7px; font-size: 8.4pt; color: #14532d; text-align: center; line-height: 1.25; }
.chips b { display: block; font-size: 11pt; color: #15803d; }
"""

AI_CSS = """
body { font-size: 9.5pt; line-height: 1.38; }
h2 { margin: 8px 0 3.5px; }
.row { margin-top: 5px; }
li { margin-bottom: 1.5px; }
"""

PORT_CSS = CHIPS_CSS + """
body { font-size: 9.75pt; line-height: 1.42; }
h2 { margin: 10px 0 4px; }
.row { margin-top: 5px; }
li { margin-bottom: 2px; }
"""

FLUTTER_CSS = """
body { font-size: 9.05pt; line-height: 1.35; padding-top: 10.5mm; padding-bottom: 6mm; }
h2 { margin: 8px 0 3.5px; }
.row { margin-top: 4.5px; }
.proj .row span i { color: #15803d; font-style: normal; font-weight: 600; }
.chips { display: flex; gap: 6px; margin-top: 7px; }
.chips div { flex: 1; border: 1px solid #bbf7d0; background: #f0fdf4; border-radius: 4px; padding: 3px 7px; font-size: 8.4pt; color: #14532d; text-align: center; line-height: 1.25; }
.chips b { display: block; font-size: 11pt; color: #15803d; }
.skills p { margin-bottom: 2.5px; }
"""

flutter = page(
    "Flutter &amp; FlutterFlow Developer | Production Mobile Apps",
    "Flutter developer with 5 years of experience shipping production apps to the App Store and Google Play. Builds on Clean Architecture and BLoC, designs Firebase and Cloud Functions backends, and writes custom Dart and native platform code where the framework runs out. Owns an app from architecture to store release, and goes full stack with React, Node.js and AWS when a project needs it. Founder of <b>shafyworks</b>.",
    "".join([
        "<h2>Flutter Skills</h2>",
        skills([
            ("Core", "Flutter, Dart, FlutterFlow, BLoC, Clean Architecture, Dart isolates, custom platform code, Flutter Flame (2D games)"),
            ("Device &amp; ML", "Google ML Kit, camera and recording pipelines, NFC, Wear OS (Flutter and Kotlin)"),
            ("Backend &amp; services", "Firebase (Firestore, FCM, Cloud Functions, Crashlytics, Analytics), RevenueCat, WebSockets, LiveKit, Stream Chat"),
            ("Quality &amp; delivery", "Unit, widget and integration testing, code review, Git, CI/CD, GitHub Actions, Sentry, store releases"),
        ]),
        "<h2>Flutter &amp; FlutterFlow Projects</h2>",
        proj("Omgiva", "Flutter · BLoC · Firebase · ML Kit", "App Store · Google Play", [
            "Enterprise video storytelling app for planning, recording, editing and sharing short videos. Owned the Flutter architecture with Clean Architecture and BLoC.",
            "Tracked down a crash-causing memory leak and fixed it with Dart isolates; rebuilt the recording pipeline to stay stable across 100K+ recordings.",
            "Added a Google ML Kit shot-framing pipeline that gives real-time framing assistance while recording.",
        ]),
        proj("Librish", "FlutterFlow · Custom Dart · Firebase", "App Store · Google Play", [
            "AI book tracking app built end to end: FlutterFlow and custom Dart frontend, Firebase backend, Cloud Functions and an AI recommendation engine.",
        ]),
        proj("Nett Dating", "FlutterFlow · Firebase · RevenueCat", "Google Play · iOS", [
            "Norwegian dating app localized in English, Norwegian, Swedish and Danish. Handle releases and in-app billing with RevenueCat.",
            "Kept the app compliant with store rules: Play billing 8.0 and target SDK 36 on Android, and a raised iOS 16.4 minimum so the card-checkout form works.",
        ]),
        proj("Hearsay", "Flutter Flame · LLMs", "personal project", [
            "Generative-agents sandbox in Flutter Flame, 2D and 3D versions: LLM-driven villagers with memory, reflection and planning at zero inference cost.",
        ]),
        proj("ThroughLine", "Python · PyRIT · FastAPI", "AI security SDK", [
            "Safety and monitoring layer for AI agents that take real actions: red-teaming and jailbreak testing, guardrails and audit trails.",
        ]),
        venture("shafyworks — Founder &amp; Developer", "OWN VENTURE", [
            "<b>Wristdex</b> (Flutter Flame, Wear OS): a radar-style Pokémon scanner for the watch with search, favorites, stats, evolution chains and bezel scrolling. <b>Hands:Off</b> (Kotlin, Wear OS): approve coding-agent prompts from your wrist, with an end-to-end encrypted Node.js relay. Both in closed testing on Google Play.",
        ]),
        "<h2>Experience</h2>",
        role("Full Stack Developer — Aeologic Technologies Pvt. Ltd.", "Noida · On-site | May 2024 – Present", [
            "Junior backend developer on SetNest, a property rental platform live on both stores: Node.js APIs, MySQL search queries and database cost reduction, with AWS and Amazon Cognito.",
        ]),
        role("Software Engineer — Aeologic Technologies Pvt. Ltd.", "Remote | Dec 2021 – May 2024", [
            "Worked across the full stack on production apps, from Flutter frontends and Firebase / Cloud Functions backends to App Store and Google Play releases; shipped Omgiva, Librish, Nett Dating and an NFC jewellery app with custom Dart and native code.",
            "Applied Clean Architecture and BLoC across the team's apps and mentored junior developers through code reviews; turned requirements from international clients into technical specifications.",
        ]),
        INTERN,
        '<div class="cols"><div><h2>Open Source &amp; Writing</h2>',
        bullets([
            "<b>vin_scanner</b> on pub.dev: fixed a device-orientation barcode bug used in production apps.",
            "<b>custom_calendar</b> on the FlutterFlow Marketplace.",
            "Medium articles on BLoC, Dart isolates and state management.",
        ]),
        "</div>", EDU, "</div>",
    ]),
    FLUTTER_CSS,
)

# --------------------------------------------------------------------------
# 2. Python & AI
# --------------------------------------------------------------------------
ai = page(
    "Backend &amp; AI Engineer | Python, Node.js, Generative AI &amp; Agentic Systems",
    "Software engineer with 5 years of experience across backend, generative AI and mobile. Builds production voice agents, RAG pipelines and multi-agent systems with LangGraph, Qdrant and Langfuse, evaluated and red-tested from the start, and works on a live Node.js and MySQL backend on AWS. Author of an agentic AI security SDK in Python. Founder of <b>shafyworks</b>.",
    "".join([
        "<h2>Technical Skills</h2>",
        skills([
            ("GenAI &amp; Agentic", "LangGraph, LangChain, RAG, multi-agent orchestration, voice agents (LiveKit), Ollama and on-device LLMs, Qdrant"),
            ("AI Quality &amp; Security", "Langfuse, Ragas, DeepTeam, Promptfoo, PyRIT, Presidio, guardrails, jailbreak and prompt-injection testing"),
            ("Backend", "Python, FastAPI, Node.js, REST APIs, WebSockets, query optimisation, Firebase Cloud Functions"),
            ("Databases", "MySQL, PostgreSQL, MongoDB, SQLite, Qdrant (vector database)"),
            ("Cloud &amp; Tools", "AWS, Amazon Cognito, Docker, CI/CD, GitHub Actions, Git, Sentry, unit and integration testing"),
            ("Also", "Dart, Flutter, FlutterFlow, React, Kotlin (Wear OS)"),
        ]),
        "<h2>Professional Experience</h2>",
        role("Full Stack Developer — Aeologic Technologies Pvt. Ltd.", "Noida · On-site | May 2024 – Present", [
            "Junior backend developer on <b>SetNest</b>, a property listing and rental platform live on the App Store and Google Play, working under a senior backend developer on the Node.js backend.",
            "Maintain Node.js APIs and tune MySQL property-search queries; helped lower database costs by optimising slow queries and database access.",
            "Work on a live production backend with AWS, Amazon Cognito, MySQL and MongoDB.",
        ]),
        role("Software Engineer — Aeologic Technologies Pvt. Ltd.", "Remote | Dec 2021 – May 2024", [
            "Designed <b>Otto AI</b>, a voice operations agent: LangGraph orchestration, Qdrant RAG, Langfuse tracing and cost tracking, Ragas faithfulness 0.889, DeepTeam / Promptfoo red-teaming.",
            "Built an AI recommendation engine for Librish on Firebase with Cloud Functions; worked across the full stack on production Flutter and FlutterFlow apps released to both stores.",
            "Turned business requirements from international clients into technical specifications; mentored junior developers through code reviews.",
        ]),
        INTERN,
        "<h2>Key Projects</h2>",
        bullets([
            "<b>ThroughLine</b> (Python, FastAPI, PostgreSQL, PyRIT, Presidio): control and evidence layer for AI agents that take real actions. SDK, collector with an append-only ledger and eleven detectors, and a dashboard; action guardrails, false-claim detection, tamper-evident memory and a PyRIT red-team lab with a CI command that fails on any breach.",
            "<b>Otto AI</b> (LangGraph, Qdrant, Langfuse, LiveKit): voice-first agent with RAG, durable conversation recording and cost-tracked observability; Ragas faithfulness 0.889.",
            "<b>SetNest</b> (Node.js, MySQL, MongoDB, AWS Cognito): API and database layer of a live rental platform, including search queries and query optimisation.",
            "<b>Hearsay</b> (LLMs, Flutter Flame): village of LLM-driven NPCs with memory, reflection and planning at zero inference cost.",
        ]),
        venture("shafyworks — Founder &amp; Developer", "OWN VENTURE", [
            "<b>Hands:Off</b>: approve coding-agent permission prompts from a Wear OS watch. Node.js and SQLite relay with end-to-end encrypted requests, adapters for Claude Code, Codex, Cursor and Antigravity. <b>Wristdex</b>: Wear OS Pokémon scanner. Both in closed testing on Google Play.",
        ]),
        '<div class="cols"><div><h2>Achievements</h2>',
        bullets([
            "Raised a RAG voice agent to Ragas faithfulness 0.889 and hardened it with red-teaming.",
            "Built demand-prediction and AI chatbot proofs of concept on Streamlit Cloud for Aeologic's AI roadmap.",
            "Technical articles on Medium; <b>vin_scanner</b> published on pub.dev.",
        ]),
        "</div>", EDU, "</div>",
    ]),
    AI_CSS,
)

# --------------------------------------------------------------------------
# 3. Portfolio / independent developer
# --------------------------------------------------------------------------
portfolio = page(
    "Independent Developer | Founder of shafyworks | Full Stack, Wear OS &amp; AI",
    "Full stack developer with 5 years of experience who builds and ships products end to end: Flutter and React frontends, Node.js and MySQL backends on AWS, and AI and agentic systems. Founder of <b>shafyworks</b>, an independent studio that designs, builds and publishes its own apps, with two Wear OS products in closed testing on Google Play. Full project write-ups, store links and contact details are at <b>" + PORTFOLIO + "</b>.",
    "".join([
        venture("shafyworks — Founder &amp; Developer", "OWN VENTURE", WEAR),
        "<h2>Selected Work</h2>",
        bullets([
            "<b>Omgiva</b> (Flutter, frontend; live on both stores): enterprise video storytelling app. Led the Flutter architecture with Clean Architecture and BLoC, fixed a crash-causing memory leak with Dart isolates and added a Google ML Kit shot-framing pipeline.",
            "<b>SetNest</b> (Node.js, MySQL, AWS; backend; live on both stores): property listing and rental platform. Worked on the API and database layer, tuning MySQL search queries to help lower database costs, with Amazon Cognito and MongoDB.",
            "<b>Hearsay</b> (Flutter Flame, LLMs; personal project): a sandbox of LLM-driven NPCs with memory, reflection and planning at zero inference cost.",
            "<b>ThroughLine</b> (Python, FastAPI, PyRIT): agentic AI security SDK with red-teaming and jailbreak testing, guardrails and audit trails.",
        ]),
        "<h2>Technical Skills</h2>",
        skills([
            ("Frontend &amp; Mobile", "Flutter, Dart, Flutter Flame, FlutterFlow, React, BLoC, Clean Architecture, Kotlin (Wear OS)"),
            ("Backend &amp; Cloud", "Node.js, Python, FastAPI, REST APIs, WebSockets, AWS, Amazon Cognito, Firebase, Docker, CI/CD"),
            ("Databases", "MySQL, MongoDB, PostgreSQL, SQLite, Qdrant"),
            ("GenAI &amp; Agentic", "LangGraph, LangChain, RAG, voice agents, Langfuse, Ragas, DeepTeam, Promptfoo, PyRIT"),
        ]),
        "<h2>Professional Experience</h2>",
        role("Full Stack Developer — Aeologic Technologies Pvt. Ltd.", "Noida · On-site | May 2024 – Present", [
            "Junior backend developer on SetNest under a senior backend developer: Node.js APIs, MySQL search queries and query optimisation, AWS and Amazon Cognito.",
            "Helped lower database costs by tuning slow queries and database access on a live production backend.",
        ]),
        role("Software Engineer — Aeologic Technologies Pvt. Ltd.", "Remote | Dec 2021 – May 2024", [
            "Shipped Omgiva (Flutter), Librish and Nett Dating (FlutterFlow) to the App Store and Google Play, and built the AI recommendation engine for Librish on Firebase.",
            "Designed Otto AI, a voice operations agent (LangGraph, Qdrant RAG, Langfuse, Ragas faithfulness 0.889, red-teamed).",
            "Mentored junior developers through code reviews and turned requirements from international clients into technical specifications.",
        ]),
        INTERN,
        '<div class="cols"><div><h2>Open Source &amp; Writing</h2>',
        bullets([
            "<b>vin_scanner</b> on pub.dev, used in production apps.",
            "<b>custom_calendar</b> on the FlutterFlow Marketplace.",
            "Technical articles on Medium: BLoC, Dart isolates, state management.",
        ]),
        "</div>", EDU, "</div>",
    ]),
    PORT_CSS,
)

DOCS = {
    "Shafquat_Majid_Resume_Flutter": flutter,
    "Shafquat_Majid_Resume_Python_AI": ai,
    "Shafquat_Majid_Resume_Portfolio": portfolio,
}

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, doc in DOCS.items():
        h = OUT / f"{name}.html"
        h.write_text(doc, encoding="utf-8")
        pdf = OUT / f"{name}.pdf"
        subprocess.run(
            [CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
             f"--print-to-pdf={pdf}", h.as_uri()],
            check=True, capture_output=True, timeout=90,
        )
        count = pdf.read_bytes().count(b"/Type /Page\n") + pdf.read_bytes().count(b"/Type /Page ")
        pages = pdf.read_bytes().split(b"/Count ")[1].split()[0].decode() if b"/Count " in pdf.read_bytes() else "?"
        print(f"{pdf.name}: {pages} page(s)")
