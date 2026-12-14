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
<p>Dr. A.P.J. Abdul Kalam Technical University</p></div>"""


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
.proj .row span i { color: #15803d; font-style: normal; font-weight: 600; }
body { font-size: 10.3pt; line-height: 1.43; }
h2 { margin: 8px 0 3.5px; }
.row { margin-top: 5px; }
li { margin-bottom: 1.5px; }
"""

PORT_CSS = CHIPS_CSS + """
body { font-size: 10.2pt; line-height: 1.44; }
h2 { margin: 10px 0 4px; }
.row { margin-top: 5px; }
li { margin-bottom: 2px; }
"""

FLUTTER_CSS = """
body { font-size: 9.55pt; line-height: 1.4; padding-top: 10.5mm; padding-bottom: 6mm; }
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
    "Flutter developer with 5 years of experience shipping production apps to the App Store and Google Play. Builds on Clean Architecture and BLoC, designs Firebase backends and adds native integrations. Goes full stack with React, AWS and Node.js. Founder of <b>shafyworks</b>.",
    "".join([
        "<h2>Skills</h2>",
        skills([
            ("Mobile", "Flutter, Dart, FlutterFlow, BLoC, Clean Architecture, Dart isolates, Flutter Flame, Kotlin (Wear OS)"),
            ("Backend &amp; services", "Firebase (Firestore, FCM, Cloud Functions, Crashlytics), RevenueCat, Google ML Kit, WebSockets, LiveKit"),
            ("Delivery", "Unit, widget and integration testing, Git, CI/CD, GitHub Actions, Sentry, store releases"),
            ("Full stack", "React, AWS, Node.js, MySQL, MongoDB, Python"),
        ]),
        "<h2>Flutter &amp; FlutterFlow Projects</h2>",
        proj("Omgiva", "Flutter · BLoC · Firebase · ML Kit", "App Store · Google Play", [
            "Architected the Flutter app with Clean Architecture and BLoC for an enterprise video storytelling platform.",
            "Fixed a crash-causing memory leak with Dart isolates, keeping the app stable across 100K+ videos.",
            "Added a Google ML Kit pipeline guiding shot framing in real time.",
        ]),
        proj("Librish", "FlutterFlow · Custom Dart · Firebase", "App Store · Google Play", [
            "Built an AI book tracker end to end: FlutterFlow frontend, Firebase backend, Cloud Functions and a recommendation engine.",
        ]),
        proj("Nett Dating", "FlutterFlow · Firebase · RevenueCat", "Google Play · iOS", [
            "Delivered a Norwegian dating app in 4 languages with RevenueCat billing.",
            "Met Play billing 8.0 and target SDK 36 requirements, and raised the iOS minimum to 16.4 so card checkout works.",
        ]),
        proj("Hearsay", "Flutter Flame · LLMs", "personal project", [
            "Created a 2D and 3D sandbox where LLM-driven villagers remember, reflect and plan at zero inference cost.",
        ]),
        proj("ThroughLine", "Python · PyRIT · FastAPI", "AI security SDK", [
            "Built an SDK that red-teams AI agents, enforces guardrails and keeps audit trails, with eleven detectors.",
        ]),
        venture("shafyworks — Founder &amp; Developer", "OWN VENTURE", [
            "Launched two Wear OS apps in closed testing on Google Play: <b>Wristdex</b> (Flutter Flame), a Pokémon scanner, and <b>Hands:Off</b> (Kotlin), which approves coding-agent prompts from the wrist.",
        ]),
        "<h2>Experience</h2>",
        role("Full Stack Developer — Aeologic Technologies Pvt. Ltd.", "Noida · On-site | May 2024 – Present", [
            "Maintain Node.js APIs for SetNest, a property rental platform live on 2 stores.",
            "Tuned slow MySQL search queries and database access.",
            "Operated AWS and Amazon Cognito authentication for the backend.",
        ]),
        role("Software Engineer — Aeologic Technologies Pvt. Ltd.", "Remote | Dec 2021 – May 2024", [
            "Delivered 4 production apps in 2.5 years: Omgiva (stable across 100K+ videos), Librish, Nett Dating (4 languages) and an NFC jewelry app.",
            "Applied Clean Architecture and BLoC across the team's apps.",
            "Mentored junior developers and translated international client requirements into specifications.",
        ]),
        INTERN,
        '<div class="cols"><div><h2>Open Source &amp; Writing</h2>',
        bullets([
            "Published <b>vin_scanner</b> on pub.dev, fixing a barcode orientation bug used in production.",
            "Released <b>custom_calendar</b> to the FlutterFlow Marketplace.",
            "Wrote Medium articles on BLoC and Dart isolates.",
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
    "Software engineer with 5 years of experience across backend, generative AI and mobile. Builds production voice agents and RAG pipelines with LangGraph, Qdrant and Langfuse, tested and red-teamed from the start, and maintains a live MySQL backend on AWS. Python author of ThroughLine, a security layer for AI agents. Founder of <b>shafyworks</b>.",
    "".join([
        "<h2>Skills</h2>",
        skills([
            ("GenAI &amp; Agents", "LangGraph, LangChain, RAG, agent orchestration, voice agents (LiveKit), Ollama, on-device LLMs"),
            ("AI Quality &amp; Security", "Langfuse, Ragas, DeepTeam, Promptfoo, PyRIT, Presidio, guardrails, jailbreak testing"),
            ("Backend", "Python, FastAPI, Node.js, REST APIs, WebSockets, query optimisation"),
            ("Databases", "MySQL, PostgreSQL, MongoDB, SQLite, Qdrant"),
            ("Cloud &amp; Tools", "AWS, Amazon Cognito, Docker, CI/CD, GitHub Actions, Git, Sentry"),
        ]),
        "<h2>Backend &amp; AI Projects</h2>",
        proj("ThroughLine", "Python · FastAPI · PostgreSQL · PyRIT", "AI security SDK", [
            "Built an SDK, collector and dashboard of 25,000+ lines that verify what AI agents did.",
            "Delivered an append-only ledger, eleven detectors and 20 database migrations, with 768 of 774 tests passing (99.2%).",
        ]),
        proj("SetNest", "Node.js · MySQL · MongoDB · AWS Cognito", "App Store · Google Play", [
            "Maintained the APIs and tuned slow MySQL search queries of a live rental platform.",
        ]),
        proj("Hearsay", "LLMs · Flutter Flame", "personal project", [
            "Created a village of 6 LLM-driven NPCs that remember, reflect and plan at zero inference cost.",
        ]),
        venture("shafyworks — Founder &amp; Developer", "OWN VENTURE", [
            "Launched 2 Wear OS apps in closed testing on Google Play: <b>Hands:Off</b> sends prompts from 4 coding agents to your wrist through an end-to-end encrypted relay on SQLite and Node.js, and <b>Wristdex</b> is a Pokémon scanner.",
        ]),
        "<h2>Experience</h2>",
        role("Full Stack Developer — Aeologic Technologies Pvt. Ltd.", "Noida · On-site | May 2024 – Present", [
            "Maintain Node.js APIs for SetNest, a rental platform live on both stores.",
            "Tuned slow MySQL search queries and database access.",
            "Operate AWS and Amazon Cognito authentication for a live backend.",
        ]),
        role("Software Engineer — Aeologic Technologies Pvt. Ltd.", "Remote | Dec 2021 – May 2024", [
            "Delivered 4 production apps: Omgiva (Flutter) plus Librish, Nett Dating and an NFC jewelry app (FlutterFlow).",
            "Designed Otto AI, a voice agent with LangGraph and Qdrant RAG, reaching a Ragas faithfulness score of 0.889.",
            "Red-teamed Otto with DeepTeam and Promptfoo to harden prompts and tools.",
            "Built the Librish AI recommendation engine with Firebase Cloud Functions.",
            "Mentored junior developers and translated client requirements into specifications.",
        ]),
        INTERN,
        '<div class="cols"><div><h2>Open Source &amp; Writing</h2>',
        bullets([
            "Published <b>vin_scanner</b> on pub.dev, used in production apps.",
            "Built 2 proofs of concept, demand prediction and an AI chatbot, on Streamlit Cloud.",
            "Wrote Medium articles on BLoC and Dart isolates.",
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
    "Full stack developer with 5 years of experience building and shipping products end to end, from Flutter and React frontends to MySQL and Node.js backends on AWS, plus AI agent systems. Founder of <b>shafyworks</b>, an independent studio that designs, builds and publishes its own apps. Projects, store links and contact details: <b>" + PORTFOLIO + "</b>.",
    "".join([
        venture("shafyworks — Founder &amp; Developer", "OWN VENTURE", [
            "Launched two Wear OS apps, both in closed testing on Google Play.",
            "<b>Wristdex</b> (Flutter Flame): Designed a Pokémon scanner with search, favorites, stats, evolution chains and bezel scrolling.",
            "<b>Hands:Off</b> (Kotlin): Engineered an app that sends prompts from 4 coding agents (Claude Code, Codex, Cursor, Antigravity) to your wrist through an end-to-end encrypted relay running on SQLite and Node.js.",
        ]),
        "<h2>Projects</h2>",
        bullets([
            "<b>Omgiva</b> (Flutter, frontend): Led the Flutter architecture with Clean Architecture and BLoC, fixed a crash-causing memory leak with Dart isolates and added a Google ML Kit shot framing pipeline.",
            "<b>SetNest</b> (Node.js, MySQL, AWS): Maintained its APIs and tuned MySQL search queries, with Amazon Cognito and MongoDB.",
            "<b>Hearsay</b> (Flutter Flame, LLMs): Created a sandbox of LLM-driven NPCs that remember, reflect and plan at zero inference cost.",
            "<b>ThroughLine</b> (Python, FastAPI, PyRIT): Developed an SDK that tests AI agents for jailbreaks, enforces guardrails and keeps audit trails, with eleven detectors.",
        ]),
        "<h2>Skills</h2>",
        skills([
            ("Frontend &amp; Mobile", "Flutter, Dart, Flutter Flame, FlutterFlow, React, BLoC, Clean Architecture, Kotlin"),
            ("Backend &amp; Cloud", "Node.js, Python, FastAPI, REST APIs, WebSockets, AWS, Amazon Cognito, Firebase, Docker, CI/CD"),
            ("Databases", "MySQL, MongoDB, PostgreSQL, SQLite, Qdrant"),
            ("GenAI &amp; Agents", "LangGraph, LangChain, RAG, voice agents, Langfuse, Ragas, DeepTeam, Promptfoo, PyRIT"),
        ]),
        "<h2>Professional Experience</h2>",
        role("Full Stack Developer — Aeologic Technologies Pvt. Ltd.", "Noida · On-site | May 2024 – Present", [
            "Maintain Node.js APIs for SetNest, a rental platform live on both stores.",
            "Tuned slow MySQL search queries and database access.",
            "Operate AWS and Amazon Cognito authentication for a live backend.",
        ]),
        role("Software Engineer — Aeologic Technologies Pvt. Ltd.", "Remote | Dec 2021 – May 2024", [
            "Delivered 4 production apps: Omgiva (Flutter) plus Librish, Nett Dating and an NFC jewelry app (FlutterFlow).",
            "Designed Otto AI, a voice agent with LangGraph and Qdrant RAG, reaching a Ragas faithfulness score of 0.889.",
            "Developed the Librish AI recommendation engine with Firebase Cloud Functions.",
            "Mentored junior developers and translated client requirements into specifications.",
        ]),
        INTERN,
        '<div class="cols"><div><h2>Open Source &amp; Writing</h2>',
        bullets([
            "Published <b>vin_scanner</b> on pub.dev, used in production apps.",
            "Released <b>custom_calendar</b> to the FlutterFlow Marketplace.",
            "Wrote Medium articles on BLoC and Dart isolates.",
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
