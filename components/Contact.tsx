"use client";

import { motion } from "framer-motion";

const links = [
  { label: "Email", href: "mailto:shafquatali93@gmail.com", value: "shafquatali93@gmail.com" },
  { label: "GitHub", href: "https://github.com/shafy007", value: "github.com/shafy007" },
  {
    label: "LinkedIn",
    href: "https://linkedin.com/in/shafquat-majid-b469b01b3",
    value: "linkedin.com/in/shafquat-majid-b469b01b3",
  },
  { label: "Medium", href: "https://medium.com/@shafquat786", value: "medium.com/@shafquat786" },
];

export default function Contact() {
  return (
    <section id="contact" className="py-32 md:py-44">
      <div className="mx-auto max-w-6xl px-6 md:px-10">
        <motion.h2
          initial={{ opacity: 0, y: 12 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-80px" }}
          transition={{ duration: 0.6 }}
          className="max-w-xl font-[var(--font-display)] text-3xl leading-tight tracking-tight text-[var(--text)] md:text-4xl"
        >
          Open to full stack and software engineering roles across mobile, backend and AI.
        </motion.h2>
        <motion.p
          initial={{ opacity: 0, y: 12 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-80px" }}
          transition={{ duration: 0.6, delay: 0.1 }}
          className="mt-4 max-w-xl text-[17px] leading-relaxed text-[var(--text-muted)]"
        >
          The fastest way to reach me is email. I typically reply
          within a day.
        </motion.p>
        <div className="mt-10 grid gap-4 sm:grid-cols-2">
          {links.map((l) => (
            <a
              key={l.label}
              href={l.href}
              target={l.label !== "Email" ? "_blank" : undefined}
              rel="noopener noreferrer"
              className="group flex items-center justify-between rounded-xl border border-[var(--border)] bg-[var(--bg-elevated)] px-5 py-4 transition-colors hover:border-[var(--accent)]/50"
            >
              <span>
                <span className="block text-xs text-[var(--text-muted)]">
                  {l.label}
                </span>
                <span className="text-[15px] text-[var(--text)]">
                  {l.value}
                </span>
              </span>
              <span className="text-[var(--accent)] transition-transform group-hover:translate-x-1">
                →
              </span>
            </a>
          ))}
        </div>
      </div>
    </section>
  );
}
