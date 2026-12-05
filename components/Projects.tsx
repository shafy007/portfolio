"use client";

import { motion } from "framer-motion";
import ProjectCard from "./ProjectCard";

const categories = [
  {
    name: "Flutter",
    projects: [
      {
        title: "Omgiva",
        hook: "An enterprise video storytelling platform. I led the Flutter app on Clean Architecture + BLoC, tracked down a Dart-isolate memory leak that was crashing recordings, and added a Google ML Kit shot-framing pipeline that holds steady across 100K+ recordings.",
        tags: ["Flutter", "BLoC", "Dart Isolates", "ML Kit", "Firebase"],
        links: [
          { label: "App Store", url: "https://apps.apple.com/us/app/omgiva/id1533527585" },
          { label: "Play Store", url: "https://play.google.com/store/apps/details?id=com.omgiva.android&hl=en_IN" },
        ],
        image: "/projects/omgiva_icon.png",
      },
      {
        title: "SetNest",
        hook: "A one-stop platform for hassle-free property listing and renting across houses, hostels & PGs, and commercial spaces. Owners, hostel providers and brokers advertise vacancies; renters search on a map, book online and keep deposits safe until move-out, with DigiLocker-verified users, secure payments and easy booking refunds. I work on the Node.js backend: APIs, Amazon Cognito auth, and the MySQL queries behind property search, cutting slow queries and database cost.",
        tags: ["Flutter", "Node.js", "MySQL", "AWS Cognito"],
        href: "https://in.setnest.com/",
        linkLabel: "Visit SetNest",
        image: "/projects/setnest_logo.png",
        imageFit: "contain" as const,
      },
    ],
  },
  {
    name: "FlutterFlow",
    projects: [
      {
        title: "Librish",
        hook: "An AI book tracker live on both stores. Built in FlutterFlow with a Firebase backend, Cloud Functions, custom Dart platform code and an AI recommendation engine.",
        tags: ["FlutterFlow", "Firebase", "Cloud Functions", "AI"],
        links: [
          { label: "App Store", url: "https://apps.apple.com/ci/app/librish-book-tracker-tbr/id6503983793" },
          { label: "Play Store", url: "https://play.google.com/store/apps/details?id=app.librish.books&hl=en_IN" },
        ],
        image: "/projects/librish_icon.png",
      },
      {
        title: "Nett Dating",
        hook: "A FlutterFlow dating app I worked on for Android and iOS, localized in English, Norwegian, Swedish and Danish. I handle releases, in-app billing (RevenueCat) and platform compliance, including the Play billing and target-SDK requirements and the iOS 16.4 minimum for card checkout.",
        tags: ["FlutterFlow", "Firebase", "RevenueCat", "i18n"],
        linkLabel: "Production release",
        image: "/projects/nett_logo.png",
        imageFit: "contain" as const,
      },
    ],
  },
  {
    name: "AI",
    projects: [
      {
        title: "Throughline",
        hook: "A control and evidence layer for AI agents that take real actions. It records what an agent intended, whether it was allowed, whether it actually happened and whether the agent told the truth. I built on the Python SDK, the FastAPI/PostgreSQL collector with an append-only ledger and eleven detectors, and the dashboard, including action guardrails, false-claim detection, tamper-evident memory and a PyRIT red-team lab with a CI command.",
        tags: ["Python", "FastAPI", "PostgreSQL", "PyRIT", "Presidio"],
        linkLabel: "Built at Aeologic",
        image: "/projects/throughline_logo.svg",
        imageFit: "contain" as const,
      },
      {
        title: "Otto AI",
        hook: "A production voice operations agent with LangGraph orchestration and Qdrant RAG. Instrumented with Langfuse tracing and cost/quality observability, evaluated with Ragas (faithfulness 0.889) and red-teamed with DeepTeam and Promptfoo.",
        tags: ["LangGraph", "Qdrant", "Langfuse", "Ragas"],
        image: "/projects/otto_logo.svg",
        imageFit: "contain" as const,
      },
    ],
  },
  {
    name: "Game",
    projects: [
      {
        title: "Hearsay (2D & 3D)",
        hook: "A Generative-Agents sandbox where LLM-driven NPCs exhibit memory, reflection, and planning at zero inference cost. The 2D version was built entirely with Flutter & Flame, alongside a rich 3D iteration.",
        tags: ["Flutter Flame", "Generative AI", "LLM Agents"],
        href: "https://github.com/shafy007",
        linkLabel: "View on GitHub",
        image: "/projects/hearsay_logo.png",
        imageFit: "contain" as const,
      },
    ],
  },
  {
    name: "Wear OS",
    projects: [
      {
        title: "Wristdex",
        hook: "A sci-fi scanner for your Wear OS watch, built with Flutter Flame, Flutter's game engine, for the animated radar. Scan a random Pokémon, search by name, save favorites, and read base stats, abilities and full evolution chains, all with rotating-bezel scrolling and data cached after first load.",
        tags: ["Flutter Flame", "Wear OS"],
        image: "/projects/wristdex_logo.png",
        imageFit: "contain" as const,
      },
      {
        title: "hands:off",
        hook: "Approve your coding agent's permission prompts from your wrist. When Claude Code, Codex, Cursor or Antigravity asks to run something, your watch buzzes and you tap Approve or Deny. Requests are end-to-end encrypted, and no answer never means yes.",
        tags: ["Wear OS", "Kotlin", "Node.js", "E2E Encryption"],
        href: "https://hands-off-6e643.web.app/start",
        linkLabel: "Setup guide",
        image: "/projects/handsoff_logo.png",
        imageFit: "contain" as const,
      },
    ],
  },
];

export default function Projects() {
  return (
    <section id="work" className="border-b border-[var(--border)] py-32 md:py-44">
      <div className="mx-auto max-w-6xl px-6 md:px-10">
        <motion.h2
          initial={{ opacity: 0, y: 12 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-80px" }}
          transition={{ duration: 0.6 }}
          className="mb-16 font-[var(--font-display)] text-3xl tracking-tight text-[var(--text)] md:text-4xl"
        >
          Selected work
        </motion.h2>
        <div className="space-y-20">
          {categories.map((c) => (
            <div key={c.name}>
              <motion.h3
                initial={{ opacity: 0, y: 12 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true, margin: "-80px" }}
                transition={{ duration: 0.5 }}
                className="mb-6 text-sm uppercase tracking-[0.2em] text-[var(--text-muted)]"
              >
                {c.name}
              </motion.h3>
              <div className="grid gap-5 md:grid-cols-2">
                {c.projects.map((p, i) => (
                  <ProjectCard key={p.title} p={p} delay={(i % 2) * 0.1} />
                ))}
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
