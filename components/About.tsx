"use client";

import { motion } from "framer-motion";

const skills = [
  "Node.js",
  "AWS",
  "MySQL",
  "Python",
  "Agentic AI",
  "Voice Agents",
  "RAG Systems",
  "LangGraph",
  "Langfuse",
  "Flutter / Dart",
  "FlutterFlow",
  "Clean Architecture",
  "BLoC",
];

export default function About() {
  return (
    <section id="about" className="border-b border-[var(--border)] py-32 md:py-44">
      <div className="mx-auto max-w-6xl px-6 md:px-10">
        <div className="grid gap-16 md:grid-cols-[0.9fr_1.1fr]">
          <motion.div
            initial={{ opacity: 0, y: 12 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true, margin: "-80px" }}
            transition={{ duration: 0.6 }}
          >
            <h2 className="font-[var(--font-display)] text-3xl tracking-tight text-[var(--text)] md:text-4xl">
              About
            </h2>
          </motion.div>
          <motion.div
            initial={{ opacity: 0, y: 12 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true, margin: "-80px" }}
            transition={{ duration: 0.6, delay: 0.1 }}
            className="space-y-6"
          >
            <p className="text-[17px] leading-relaxed text-[var(--text-muted)]">
              I&apos;m a backend developer at Aeologic Technologies in Noida. Since May 2024 I&apos;ve worked on the Node.js backend of SetNest, a live property rental platform: maintaining APIs, handling auth with Amazon Cognito, and tuning the MySQL queries behind property search to cut database cost.
            </p>
            <p className="text-[17px] leading-relaxed text-[var(--text-muted)]">
              Before that, from 2021 to 2024, I was a Flutter engineer. I owned the architecture of Omgiva (Clean Architecture and BLoC) and built Librish in FlutterFlow. Alongside that I build generative AI and agentic systems: voice agents with LangGraph and Qdrant RAG, Langfuse observability, Ragas evaluation and red-teaming, plus autonomous game NPCs (Hearsay) and wearables.
            </p>
            <div className="flex flex-wrap gap-2 pt-2">
              {skills.map((s) => (
                <span
                  key={s}
                  className="rounded-full border border-[var(--border)] bg-[var(--bg-elevated)] px-3.5 py-1.5 text-sm text-[var(--text)]"
                >
                  {s}
                </span>
              ))}
            </div>
          </motion.div>
        </div>
      </div>
    </section>
  );
}
