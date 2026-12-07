"use client";

import { motion } from "framer-motion";
import AmbientField from "./AmbientField";

const ease = [0.16, 1, 0.3, 1] as const;

export default function Hero() {
  return (
    <section
      id="top"
      className="relative flex min-h-screen items-center justify-center overflow-hidden border-b border-[var(--border)] py-32"
    >
      <AmbientField />
      <div className="group relative z-10 mx-auto flex w-full max-w-5xl flex-col items-center px-6 text-center md:px-10">
        <motion.p
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.7, ease }}
          className="mb-8 text-sm tracking-wide text-[var(--text-muted)]"
        >
          Full Stack Developer · Founder of shafyworks · Noida, India
        </motion.p>

        <motion.h1
          initial={{ opacity: 0, y: 22 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 1, ease, delay: 0.12 }}
          className="font-[var(--font-display)] tracking-tight text-[var(--text)] transition-all duration-700 hover:drop-shadow-[0_0_20px_var(--accent-soft)]"
          style={{
            fontSize: "clamp(2.75rem, 7vw, 5.75rem)",
            lineHeight: 1.04,
          }}
        >
          Mobile apps that ship.
          <br />
          <span className="text-transparent bg-clip-text bg-gradient-to-r from-[var(--text)] to-[var(--text-muted)] group-hover:from-[var(--accent)] group-hover:to-[var(--warm)] transition-colors duration-500">
            Agents that think.
          </span>
        </motion.h1>

        <motion.p
          initial={{ opacity: 0, y: 16 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.9, ease, delay: 0.32 }}
          className="mt-8 max-w-lg text-[17px] leading-relaxed text-[var(--text-muted)]"
        >
          Full stack developer across Flutter, React, Node.js, AWS, Docker and MySQL, with generative AI and agentic systems on top: voice agents, RAG and LangGraph. Five years at Aeologic, from the UI through the API and database to deployment.
        </motion.p>

        <motion.div
          initial={{ opacity: 0, y: 16 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.9, ease, delay: 0.48 }}
          className="mt-10 flex flex-wrap items-center justify-center gap-4"
        >
          <a
            href="#work"
            className="group relative overflow-hidden rounded-full bg-[var(--accent)] px-7 py-3 text-[15px] font-medium text-white shadow-[0_0_40px_-8px_var(--accent)] transition-transform duration-300 hover:scale-[1.04]"
          >
            See the work
          </a>
          <a
            href="#contact"
            className="rounded-full border border-[var(--border)] px-7 py-3 text-[15px] text-[var(--text)] transition-colors duration-300 hover:border-[var(--accent)] hover:text-[var(--accent)]"
          >
            Get in touch
          </a>
        </motion.div>
      </div>

      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ duration: 1, delay: 1 }}
        className="absolute bottom-10 left-1/2 z-10 -translate-x-1/2"
      >
        <motion.div
          animate={{ y: [0, 8, 0] }}
          transition={{ duration: 2, repeat: Infinity, ease: "easeInOut" }}
          className="h-9 w-[22px] rounded-full border border-[var(--border)]"
        >
          <motion.div
            animate={{ y: [4, 14, 4], opacity: [1, 0.3, 1] }}
            transition={{ duration: 2, repeat: Infinity, ease: "easeInOut" }}
            className="mx-auto mt-2 h-1.5 w-1.5 rounded-full bg-[var(--accent)]"
          />
        </motion.div>
      </motion.div>
    </section>
  );
}
