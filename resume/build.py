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


def page(role_line, summary, body):
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Shafquat Majid — Resume</title><style>{CSS}</style></head><body>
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
flutter = page(
    "Flutter &amp; FlutterFlow Developer | Mobile Apps, Full Stack",
    "Flutter developer with 5 years of experience shipping production apps to the App Store and Google Play: Flutter and FlutterFlow on Clean Architecture and BLoC, Firebase and Cloud Functions backends, and custom Dart and native platform code. Also full stack across React, Node.js and AWS, and founder of <b>shafyworks</b>, with two Wear OS apps in closed testing on Google Play.",
    "".join([
        "<h2>Technical Skills</h2>",
        skills([
            ("Flutter &amp; Dart", "Flutter, Dart, FlutterFlow, BLoC, Clean Architecture, Flutter Flame, Dart isolates, Google ML Kit, custom platform code"),
            ("Services", "Firebase (Firestore, FCM, Cloud Functions, Crashlytics), RevenueCat, WebSockets, LiveKit, Stream Chat, Kotlin (Wear OS)"),
            ("Delivery &amp; Quality", "Unit, widget and integration testing, code review, Git, CI/CD, GitHub Actions, Sentry, App Store and Google Play releases"),
            ("Also", "Node.js, Python, React, AWS, Docker, MySQL, MongoDB, LangGraph, RAG, Langfuse"),
        ]),
        "<h2>Professional Experience</h2>",
        role("Software Engineer — Aeologic Technologies Pvt. Ltd.", "Remote | Dec 2021 – May 2024", [
            "Worked across the full stack on production apps, from Flutter frontends and Firebase / Cloud Functions backends to App Store and Google Play releases.",
            "Owned the Flutter architecture of <b>Omgiva</b> (Clean Architecture, BLoC); fixed a crash-causing memory leak with Dart isolates and added a Google ML Kit shot-framing pipeline.",
            "Built <b>Librish</b> (FlutterFlow) end to end: custom Dart frontend, Firebase backend, Cloud Functions and an AI recommendation engine.",
            "Delivered FlutterFlow apps including <b>Nett Dating</b>, a Norwegian dating app live on the Play Store, and an NFC jewellery app with custom Dart and native code.",
            "Applied Clean Architecture and BLoC across the team's apps and mentored junior developers through code reviews.",
        ]),
        role("Full Stack Developer — Aeologic Technologies Pvt. Ltd.", "Noida · On-site | May 2024 – Present", [
            "Junior backend developer on <b>SetNest</b>, a property rental platform live on the App Store and Google Play: Node.js APIs, MySQL search queries and database cost reduction, with AWS and Amazon Cognito.",
        ]),
        INTERN,
        "<h2>Key Projects</h2>",
        bullets([
            "<b>Omgiva</b> (Flutter, live on both stores): video story app. Clean Architecture, BLoC, Dart-isolate crash fix, ML Kit shot framing.",
            "<b>Librish</b> (FlutterFlow, live on both stores) and <b>Nett Dating</b> (FlutterFlow, live on the Play Store): Firebase, Cloud Functions, RevenueCat billing, four-language localization.",
            "<b>Hearsay</b> (Flutter Flame, LLMs): village of LLM-driven NPCs with memory, reflection and planning at zero inference cost.",
            "<b>ThroughLine</b> (Python, PyRIT): agentic AI security SDK with red-teaming and jailbreak testing, guardrails and audit trails.",
        ]),
        venture("shafyworks — Founder &amp; Developer", "OWN VENTURE", WEAR),
        '<div class="cols"><div><h2>Open Source &amp; Writing</h2>',
        bullets([
            "<b>vin_scanner</b> on pub.dev: fixed a device-orientation barcode bug used in production apps.",
            "<b>custom_calendar</b> component on the FlutterFlow Marketplace.",
            "Medium articles on BLoC, Dart isolates and state management.",
        ]),
        "</div>", EDU, "</div>",
    ]),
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
        ]),
        role("Software Engineer — Aeologic Technologies Pvt. Ltd.", "Remote | Dec 2021 – May 2024", [
            "Shipped Omgiva (Flutter), Librish and Nett Dating (FlutterFlow) to the App Store and Google Play, and built the AI recommendation engine for Librish on Firebase.",
            "Designed Otto AI, a voice operations agent (LangGraph, Qdrant RAG, Langfuse, Ragas faithfulness 0.889, red-teamed); mentored junior developers through code reviews.",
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
