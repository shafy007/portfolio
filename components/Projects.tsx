"use client";

import { motion } from "framer-motion";
import ProjectCard from "./ProjectCard";

const categories = [
  {
    name: "Flutter",
    projects: [
      {
        title: "Omgiva",
        badge: "Aeologic",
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
        badge: "Aeologic",
        hook: "A property listing and rental platform, live on the App Store and Google Play, covering houses, hostels & PGs, and commercial spaces. Owners, hostel providers and brokers advertise vacancies; renters search on a map and book online with DigiLocker-verified users, secure payments and easy refunds. I work on the API and database layer: Node.js APIs, Amazon Cognito auth, and the MySQL search queries, where tuning slow queries helped lower database costs.",
        tags: ["Flutter", "Node.js", "MySQL", "MongoDB", "AWS Cognito"],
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
        badge: "Aeologic",
        hook: "An AI book tracking app live on both stores, built end to end: a FlutterFlow and custom Dart frontend, a Firebase backend with Cloud Functions, and an AI recommendation engine.",
        tags: ["FlutterFlow", "Firebase", "Cloud Functions", "AI"],
        links: [
          { label: "App Store", url: "https://apps.apple.com/ci/app/librish-book-tracker-tbr/id6503983793" },
          { label: "Play Store", url: "https://play.google.com/store/apps/details?id=app.librish.books&hl=en_IN" },
        ],
        image: "/projects/librish_icon.png",
      },
      {
        title: "Nett Dating",
        badge: "Aeologic",
        hook: "A Norwegian dating app, live on the Play Store, built in FlutterFlow for Android and iOS and localized in English, Norwegian, Swedish and Danish. I handle releases, in-app billing with RevenueCat and platform compliance, including the Play billing and target-SDK requirements and the iOS 16.4 minimum for card checkout.",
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
        badge: "Aeologic",
        hook: "An agentic AI security SDK: a safety and monitoring layer for agents that take real actions, covering red-teaming and jailbreak testing, guardrails and audit trails. It records what an agent intended, whether it was allowed, whether it actually happened and whether the agent told the truth. I built on the Python SDK, the FastAPI/PostgreSQL collector with an append-only ledger and eleven detectors, and the dashboard, including action guardrails, false-claim detection, tamper-evident memory and a PyRIT red-team lab with a CI command.",
        tags: ["Python", "FastAPI", "PostgreSQL", "PyRIT", "Presidio"],
        linkLabel: "Built at Aeologic",
        image: "/projects/throughline_logo.svg",
        imageFit: "contain" as const,
      },
      {
        title: "Otto AI",
        badge: "Aeologic",
        hook: "A voice-first operations agent with LangGraph orchestration, Qdrant RAG and LiveKit voice, plus durable conversation recording. Instrumented with Langfuse tracing and cost-tracked observability, evaluated with Ragas (faithfulness 0.889) and red-teamed with DeepTeam and Promptfoo.",
        tags: ["LangGraph", "Qdrant", "LiveKit", "Langfuse", "Ragas"],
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
        badge: "Personal",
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
        badge: "shafyworks",
        hook: "A sci-fi scanner for your Wear OS watch, built with Flutter Flame, Flutter's game engine, for the animated radar. Scan a random Pokémon, search by name, save favorites, and read base stats, abilities and full evolution chains, all with rotating-bezel scrolling and data cached after first load.",
        tags: ["Flutter Flame", "Wear OS"],
        links: [
          { label: "Get it on Google Play", url: "https://play.google.com/apps/testing/com.shafyworks.pokedex" },
          { label: "Website", url: "https://wristdex-app.web.app" },
        ],
        image: "/projects/wristdex_logo.png",
        imageFit: "contain" as const,
      },
      {
        title: "hands:off",
        badge: "shafyworks",
        hook: "Approve your coding agent's permission prompts from your wrist. When Claude Code, Codex, Cursor or Antigravity asks to run something, your watch buzzes and you tap Approve or Deny. Requests are end-to-end encrypted, and no answer never means yes.",
        tags: ["Wear OS", "Kotlin", "Node.js", "E2E Encryption"],
        links: [
          { label: "Get it on Google Play", url: "https://play.google.com/apps/testing/com.shafyworks.handsoff.wear" },
          { label: "Website", url: "https://hands-off-6e643.web.app" },
        ],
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
        <p className="-mt-10 mb-16 max-w-2xl text-[17px] leading-relaxed text-[var(--text-muted)]">
          Professional products I have built at Aeologic, alongside personal projects and the apps I publish under my own studio, shafyworks.
        </p>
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
