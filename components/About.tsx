"use client";

import { motion } from "framer-motion";

const stats = [
  { value: "5 yrs", label: "Full stack: mobile, backend and GenAI" },
  { value: "4", label: "Apps live on the App Store & Google Play" },
  { value: "0.889", label: "Ragas faithfulness on Otto AI" },
];

const strengths = [
  "End-to-end feature ownership",
  "Mobile & web frontends",
  "Backend APIs & query optimisation",
  "Production AI agents & RAG",
  "LLM evaluation & red-teaming",
];

const skillGroups = [
  { label: "Languages", items: ["Dart", "Node.js", "Python"] },
  { label: "Frontend & Mobile", items: ["Flutter", "React", "FlutterFlow", "BLoC", "Clean Architecture", "RevenueCat"] },
  { label: "Backend", items: ["Node.js", "REST APIs", "FastAPI", "Firebase", "Query optimisation"] },
  { label: "Databases", items: ["MySQL", "MongoDB", "PostgreSQL", "SQLite", "Qdrant"] },
  { label: "Cloud & Deployment", items: ["AWS", "Amazon Cognito", "Docker", "CI/CD", "GitHub Actions", "App Store & Google Play releases"] },
  { label: "GenAI & Agentic", items: ["LangGraph", "LangChain", "RAG", "Multi-agent orchestration", "Voice agents", "Ollama / on-device LLMs"] },
  { label: "AI Quality & Observability", items: ["Langfuse", "Ragas", "DeepTeam", "Promptfoo", "PyRIT"] },
  { label: "Realtime, Testing & Tools", items: ["WebSockets", "LiveKit", "Stream Chat", "Testing", "Code review", "Git", "Sentry"] },
];

const fade = {
  initial: { opacity: 0, y: 12 },
  whileInView: { opacity: 1, y: 0 },
  viewport: { once: true, margin: "-80px" },
};

export default function About() {
  return (
    <section id="about" className="border-b border-[var(--border)] py-32 md:py-44">
      <div className="mx-auto max-w-6xl px-6 md:px-10">
        <div className="grid gap-16 md:grid-cols-[0.9fr_1.1fr]">
          <motion.div {...fade} transition={{ duration: 0.6 }}>
            <h2 className="font-[var(--font-display)] text-3xl tracking-tight text-[var(--text)] md:text-4xl">
              About
            </h2>
            <ul className="mt-10 space-y-5">
              {stats.map((s) => (
                <li key={s.label} className="flex items-baseline gap-4">
                  <span className="min-w-[5.5rem] font-[var(--font-display)] text-3xl text-[var(--accent)]">
                    {s.value}
                  </span>
                  <span className="text-sm text-[var(--text-muted)]">{s.label}</span>
                </li>
              ))}
            </ul>
          </motion.div>

          <motion.div {...fade} transition={{ duration: 0.6, delay: 0.1 }} className="space-y-6">
            <p className="text-[17px] leading-relaxed text-[var(--text-muted)]">
              I&apos;m a full stack software developer with five years of experience building and shipping production systems end to end: Flutter and React frontends, Node.js and MySQL backends on AWS, Docker-based deployments, and AI and agentic systems on top. I&apos;m comfortable owning a feature from the UI through the API and database to deployment.
            </p>
            <p className="text-[17px] leading-relaxed text-[var(--text-muted)]">
              At Aeologic Technologies in Noida I work on SetNest, a property listing and rental platform live on the App Store and Google Play, fixing and optimising Node.js APIs and MySQL queries and helping bring down database costs. I&apos;ve shipped production apps to both stores, including Omgiva in Flutter and Librish in FlutterFlow, and fixed a crash-causing memory leak with Dart isolates. In AI I build voice agents, RAG pipelines and multi-agent systems with observability, evaluation and security baked in from the start.
            </p>
            <ul className="flex flex-wrap gap-2 pt-1">
              {strengths.map((s) => (
                <li
                  key={s}
                  className="rounded-full border border-[var(--accent)]/40 bg-[var(--accent-soft)] px-3.5 py-1.5 text-sm text-[var(--text)]"
                >
                  {s}
                </li>
              ))}
            </ul>
          </motion.div>
        </div>

        <motion.div
          {...fade}
          transition={{ duration: 0.6 }}
          className="mt-20 grid gap-x-10 gap-y-7 sm:grid-cols-2"
        >
          {skillGroups.map((g) => (
            <div key={g.label}>
              <p className="mb-3 text-xs uppercase tracking-[0.2em] text-[var(--text-muted)]">
                {g.label}
              </p>
              <div className="flex flex-wrap gap-2">
                {g.items.map((s) => (
                  <span
                    key={s}
                    className="rounded-full border border-[var(--border)] bg-[var(--bg-elevated)] px-3 py-1 text-sm text-[var(--text)]"
                  >
                    {s}
                  </span>
                ))}
              </div>
            </div>
          ))}
        </motion.div>
      </div>
    </section>
  );
}
