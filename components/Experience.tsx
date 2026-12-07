"use client";

import { motion } from "framer-motion";

const roles = [
  {
    title: "Full Stack Developer",
    company: "Aeologic Technologies",
    meta: "Noida, India · On-site",
    period: "May 2024 – Present",
    summary:
      "Junior backend developer on SetNest, a property listing and rental platform live on the App Store and Google Play, working under a senior backend developer to fix, maintain and optimise the Node.js backend, with hands-on experience from APIs and authentication to database performance and cost.",
    points: [
      "Handle and maintain the Node.js APIs behind the product.",
      "Work on the MySQL search queries, fixing and tuning them.",
      "Help optimise slow queries and database access, contributing to lower database costs.",
      "Use AWS and Amazon Cognito, and work with MySQL and MongoDB, on a live production backend.",
    ],
    tags: ["Node.js", "MySQL", "MongoDB", "AWS", "Amazon Cognito"],
  },
  {
    title: "Software Engineer",
    company: "Aeologic Technologies",
    meta: "Noida, India · Remote",
    period: "Dec 2021 – May 2024",
    summary:
      "Worked across the full stack on production apps, from Flutter frontends and Firebase and Cloud Functions backends to App Store and Google Play releases, and built production AI agents, working with international clients to turn business requirements into technical specifications.",
    points: [
      "Built Librish (FlutterFlow) end to end, from the FlutterFlow and custom Dart frontend to the Firebase backend, Cloud Functions and an AI recommendation engine, and owned the Flutter architecture of Omgiva; both are live on the App Store and Google Play.",
      "Delivered FlutterFlow apps including Nett Dating, a Norwegian dating app live on the Play Store, and an NFC jewellery app with custom Dart and native code.",
      "Applied Clean Architecture and BLoC across the team's apps, and mentored junior developers through code reviews.",
      "Fixed a crash-causing memory leak in Omgiva with Dart isolates and added a Google ML Kit shot-framing pipeline.",
      "Designed Otto AI, a voice operations agent: LangGraph, Qdrant RAG, Langfuse observability and cost tracking, a Ragas faithfulness score of 0.889, and DeepTeam/Promptfoo red-teaming.",
    ],
    tags: ["Flutter", "FlutterFlow", "BLoC", "LangGraph", "Qdrant", "Langfuse"],
  },
  {
    title: "Flutter Developer Intern",
    company: "Simba Developers",
    meta: "Remote",
    period: "Jul 2021 – Dec 2021",
    summary:
      "Learned Flutter and Dart from the ground up and worked on a PDF and invoice generation app.",
    points: [],
    tags: ["Flutter", "Dart"],
  },
];

const openSource = [
  {
    title: "vin_scanner",
    text: "Published on pub.dev. Fixes a device-orientation barcode bug and is used in production apps.",
    href: "https://pub.dev/packages/vin_scanner",
    label: "pub.dev",
  },
  {
    title: "custom_calendar",
    text: "A calendar component published on the FlutterFlow Marketplace.",
    label: "FlutterFlow Marketplace",
  },
  {
    title: "AI proofs of concept",
    text: "Inventory demand prediction and an AI chatbot on Streamlit Cloud, presented in a roadmap for Aeologic's AI transformation initiative.",
    label: "Streamlit",
  },
  {
    title: "Technical writing",
    text: "Articles on BLoC architecture, Dart isolates and state management.",
    href: "https://medium.com/@shafquat786",
    label: "Medium",
  },
];

const fade = {
  initial: { opacity: 0, y: 12 },
  whileInView: { opacity: 1, y: 0 },
  viewport: { once: true, margin: "-80px" },
};

export default function Experience() {
  return (
    <section id="experience" className="border-b border-[var(--border)] py-32 md:py-44">
      <div className="mx-auto max-w-6xl px-6 md:px-10">
        <motion.h2
          {...fade}
          transition={{ duration: 0.6 }}
          className="mb-16 font-[var(--font-display)] text-3xl tracking-tight text-[var(--text)] md:text-4xl"
        >
          Experience
        </motion.h2>

        <div className="space-y-6">
          {roles.map((r, i) => (
            <motion.article
              key={r.title + r.period}
              {...fade}
              transition={{ duration: 0.6, delay: i * 0.05 }}
              className="grid gap-6 rounded-2xl border border-[var(--border)] bg-[var(--bg-elevated)] p-8 md:grid-cols-[0.8fr_1.2fr]"
            >
              <div>
                <p className="text-sm text-[var(--accent)]">{r.period}</p>
                <h3 className="mt-2 font-[var(--font-display)] text-2xl text-[var(--text)]">
                  {r.title}
                </h3>
                <p className="mt-1 text-[15px] text-[var(--text)]">{r.company}</p>
                <p className="text-sm text-[var(--text-muted)]">{r.meta}</p>
              </div>
              <div>
                <p className="text-[15px] leading-relaxed text-[var(--text-muted)]">
                  {r.summary}
                </p>
                {r.points.length > 0 && (
                  <ul className="mt-4 space-y-2.5">
                    {r.points.map((p) => (
                      <li
                        key={p}
                        className="flex gap-3 text-[15px] leading-relaxed text-[var(--text-muted)]"
                      >
                        <span className="mt-2.5 h-1 w-1 shrink-0 rounded-full bg-[var(--accent)]" />
                        <span>{p}</span>
                      </li>
                    ))}
                  </ul>
                )}
                <div className="mt-5 flex flex-wrap gap-2">
                  {r.tags.map((t) => (
                    <span
                      key={t}
                      className="rounded-full border border-[var(--border)] px-3 py-1 text-xs text-[var(--text-muted)]"
                    >
                      {t}
                    </span>
                  ))}
                </div>
              </div>
            </motion.article>
          ))}
        </div>

        <motion.h3
          {...fade}
          transition={{ duration: 0.5 }}
          className="mb-6 mt-20 text-sm uppercase tracking-[0.2em] text-[var(--text-muted)]"
        >
          Open source &amp; writing
        </motion.h3>
        <div className="grid gap-4 sm:grid-cols-2">
          {openSource.map((o, i) => {
            const body = (
              <>
                <div className="flex items-center justify-between gap-3">
                  <h4 className="font-[var(--font-display)] text-lg text-[var(--text)]">
                    {o.title}
                  </h4>
                  <span className="shrink-0 text-xs text-[var(--accent)]">
                    {o.label}
                    {o.href ? " →" : ""}
                  </span>
                </div>
                <p className="mt-2 text-[15px] leading-relaxed text-[var(--text-muted)]">
                  {o.text}
                </p>
              </>
            );
            const cls =
              "block rounded-xl border border-[var(--border)] bg-[var(--bg-elevated)] p-5 transition-colors hover:border-[var(--accent)]/50";
            return (
              <motion.div
                key={o.title}
                {...fade}
                transition={{ duration: 0.5, delay: (i % 2) * 0.08 }}
              >
                {o.href ? (
                  <a href={o.href} target="_blank" rel="noopener noreferrer" className={cls}>
                    {body}
                  </a>
                ) : (
                  <div className={cls}>{body}</div>
                )}
              </motion.div>
            );
          })}
        </div>

        <motion.div
          {...fade}
          transition={{ duration: 0.5 }}
          className="mt-16 flex flex-wrap items-baseline justify-between gap-2 border-t border-[var(--border)] pt-6"
        >
          <div>
            <p className="text-sm uppercase tracking-[0.2em] text-[var(--text-muted)]">
              Education
            </p>
            <p className="mt-2 text-[17px] text-[var(--text)]">
              B.Tech, Computer Science Engineering
            </p>
            <p className="text-[15px] text-[var(--text-muted)]">
              Dr. APJ Abdul Kalam Technical University (AKTU), Uttar Pradesh
            </p>
          </div>
          <p className="text-sm text-[var(--text-muted)]">2017 – 2021</p>
        </motion.div>
      </div>
    </section>
  );
}
