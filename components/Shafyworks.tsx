"use client";

import { motion } from "framer-motion";
import Image from "next/image";

const products = [
  {
    name: "Wristdex",
    kind: "Wear OS app",
    pkg: "com.shafyworks.pokedex",
    text: "A sci-fi scanner for your smartwatch. Scan a random Pokémon, search by name, save favorites, and read base stats, abilities and evolution chains, with rotating-bezel scrolling and data cached after first load. Built with Flutter Flame.",
    status: "Google Play listing in progress",
    logo: "/projects/wristdex_logo.png",
    links: [
      { label: "Website", url: "https://wristdex-app.web.app" },
      { label: "Privacy policy", url: "https://wristdex-app.web.app/privacy" },
    ],
  },
  {
    name: "Hands:Off",
    kind: "Wear OS app + developer tools",
    pkg: "com.shafyworks.handsoff.wear",
    text: "Approve your coding agent's permission prompts from your wrist. When Claude Code, Codex, Cursor or Antigravity asks to run something, your watch buzzes and you tap Approve or Deny. Requests are end-to-end encrypted, and no answer never means yes. Editor extensions for VS Code and JetBrains IDEs.",
    status: "Open testing on Google Play",
    logo: "/projects/handsoff_logo.png",
    links: [
      { label: "Get it on Google Play", url: "https://play.google.com/apps/testing/com.shafyworks.handsoff.wear" },
      { label: "Website", url: "https://hands-off-6e643.web.app" },
      { label: "Setup guide", url: "https://hands-off-6e643.web.app/start" },
      { label: "Privacy policy", url: "https://hands-off-6e643.web.app/privacy" },
      { label: "Delete your data", url: "https://hands-off-6e643.web.app/delete-account" },
    ],
  },
];

const fade = {
  initial: { opacity: 0, y: 12 },
  whileInView: { opacity: 1, y: 0 },
  viewport: { once: true, margin: "-80px" },
};

export default function Shafyworks() {
  return (
    <section id="shafyworks" className="border-b border-[var(--border)] py-32 md:py-44">
      <div className="mx-auto max-w-6xl px-6 md:px-10">
        <motion.p
          {...fade}
          transition={{ duration: 0.5 }}
          className="mb-4 text-sm uppercase tracking-[0.2em] text-[var(--accent)]"
        >
          My own venture
        </motion.p>
        <motion.h2
          {...fade}
          transition={{ duration: 0.6 }}
          className="font-[var(--font-display)] text-3xl tracking-tight text-[var(--text)] md:text-4xl"
        >
          shafyworks
        </motion.h2>
        <motion.p
          {...fade}
          transition={{ duration: 0.6, delay: 0.1 }}
          className="mt-5 max-w-2xl text-[17px] leading-relaxed text-[var(--text-muted)]"
        >
          shafyworks is my independent product studio. I design, build and publish its apps myself, from the Wear OS
          interface to the backend and the store listing. Wristdex and Hands:Off are its first two products.
        </motion.p>

        <div className="mt-12 grid gap-5 md:grid-cols-2">
          {products.map((p, i) => (
            <motion.article
              key={p.name}
              {...fade}
              transition={{ duration: 0.6, delay: i * 0.1 }}
              className="flex flex-col rounded-2xl border border-[var(--border)] bg-[var(--bg-elevated)] p-8 transition-colors hover:border-[var(--accent)]/50"
            >
              <div className="flex items-center gap-4">
                <Image
                  src={p.logo}
                  alt={`${p.name} icon`}
                  width={64}
                  height={64}
                  className="h-16 w-16 rounded-2xl border border-[var(--border)]"
                />
                <div>
                  <h3 className="font-[var(--font-display)] text-2xl text-[var(--text)]">{p.name}</h3>
                  <p className="text-sm text-[var(--text-muted)]">{p.kind}</p>
                </div>
              </div>
              <p className="mt-6 text-[15px] leading-relaxed text-[var(--text-muted)]">{p.text}</p>
              <dl className="mt-6 grid grid-cols-[auto_1fr] gap-x-4 gap-y-1.5 text-sm">
                <dt className="text-[var(--text-muted)]">Status</dt>
                <dd className="text-[var(--text)]">{p.status}</dd>
                <dt className="text-[var(--text-muted)]">Package</dt>
                <dd className="break-all font-mono text-[13px] text-[var(--text)]">{p.pkg}</dd>
                <dt className="text-[var(--text-muted)]">Developer</dt>
                <dd className="text-[var(--text)]">shafyworks · Shafquat Majid</dd>
              </dl>
              <div className="mt-auto flex flex-wrap gap-x-5 gap-y-2 pt-6">
                {p.links.map((l) => (
                  <a
                    key={l.url}
                    href={l.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="text-sm font-medium text-[var(--accent)] transition-transform duration-300 hover:translate-x-1"
                  >
                    {l.label} →
                  </a>
                ))}
              </div>
            </motion.article>
          ))}
        </div>

        <motion.div
          {...fade}
          transition={{ duration: 0.6 }}
          className="mt-5 flex flex-wrap items-center justify-between gap-4 rounded-2xl border border-[var(--border)] px-8 py-6"
        >
          <div>
            <p className="text-sm text-[var(--text-muted)]">Support &amp; developer contact</p>
            <a
              href="mailto:shafquatali93@gmail.com"
              className="text-[17px] text-[var(--text)] transition-colors hover:text-[var(--accent)]"
            >
              shafquatali93@gmail.com
            </a>
          </div>
          <p className="max-w-md text-sm leading-relaxed text-[var(--text-muted)]">
            Questions, bug reports or data requests for any shafyworks app: email me and I reply within a day.
          </p>
        </motion.div>
      </div>
    </section>
  );
}
