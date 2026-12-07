"use client";

import { motion, useMotionValue, useSpring, useTransform } from "framer-motion";
import type { MouseEvent } from "react";
import Image from "next/image";

type ProjectLink = {
  url: string;
  label: string;
};

type Project = {
  title: string;
  hook: string;
  tags: string[];
  href?: string;
  linkLabel?: string;
  links?: ProjectLink[];
  image?: string | string[];
  imageFit?: "cover" | "contain";
  badge?: string;
};

export default function ProjectCard({ p, delay }: { p: Project; delay: number }) {
  const mx = useMotionValue(0.5);
  const my = useMotionValue(0.5);
  const rotateX = useSpring(useTransform(my, [0, 1], [5, -5]), {
    stiffness: 150,
    damping: 18,
  });
  const rotateY = useSpring(useTransform(mx, [0, 1], [-5, 5]), {
    stiffness: 150,
    damping: 18,
  });

  function onMouseMove(e: MouseEvent<HTMLElement>) {
    const rect = e.currentTarget.getBoundingClientRect();
    mx.set((e.clientX - rect.left) / rect.width);
    my.set((e.clientY - rect.top) / rect.height);
  }

  function onMouseLeave() {
    mx.set(0.5);
    my.set(0.5);
  }

  const className = "group relative flex flex-col justify-between overflow-hidden rounded-2xl border border-[var(--border)] bg-[var(--bg-elevated)] p-8 transition-[border-color,box-shadow] duration-300 hover:border-[var(--accent)]/50 hover:shadow-[0_0_60px_-15px_var(--accent)]";

  const renderImage = () => {
    if (!p.image) return null;

    if (Array.isArray(p.image)) {
      const images = p.image;
      return (
        <div className="relative w-full h-48 sm:h-56 overflow-hidden rounded-xl bg-[var(--bg)] border border-[var(--border)] flex items-center justify-center p-4">
          <div className="flex -space-x-8 md:-space-x-12 items-center justify-center transition-transform duration-700 group-hover:scale-105">
            {images.map((img, i) => (
              <div 
                key={i} 
                className="relative w-24 h-24 sm:w-32 sm:h-32 rounded-full overflow-hidden border-2 border-[var(--bg-elevated)] shadow-lg shadow-black/50"
                style={{ zIndex: images.length - i }}
              >
                <Image src={img} alt={`${p.title} screenshot ${i+1}`} fill className="object-cover" />
              </div>
            ))}
          </div>
        </div>
      );
    }

    return (
      <div className="relative w-full overflow-hidden rounded-xl bg-[var(--bg)] border border-[var(--border)]">
        <div className="aspect-video relative overflow-hidden">
          <Image 
            src={p.image as string} 
            alt={p.title}
            fill
            className={`${p.imageFit === "contain" ? "object-contain p-8" : "object-cover"} transition-transform duration-700 group-hover:scale-105 opacity-90 group-hover:opacity-100`}
          />
        </div>
      </div>
    );
  };

  const inner = (
    <>
      <div
        className="pointer-events-none absolute -right-16 -top-16 h-64 w-64 rounded-full opacity-0 blur-[90px] transition-opacity duration-500 group-hover:opacity-100"
        style={{
          background:
            "radial-gradient(circle, var(--accent) 0%, transparent 70%)",
        }}
      />
      
      <div className="relative flex flex-col gap-8 h-full" style={{ transform: "translateZ(30px)" }}>
        {renderImage()}
        
        <div>
          {p.badge && (
            <span
              className={`mb-3 inline-block rounded-full border px-2.5 py-0.5 text-[11px] uppercase tracking-wider ${
                p.badge === "shafyworks"
                  ? "border-[var(--accent)]/50 bg-[var(--accent-soft)] text-[var(--accent)]"
                  : "border-[var(--border)] text-[var(--text-muted)]"
              }`}
            >
              {p.badge}
            </span>
          )}
          <h3 className="mb-3 text-2xl md:text-[28px] font-[var(--font-display)] text-[var(--text)] transition-colors duration-300 group-hover:text-[var(--accent)]">
            {p.title}
          </h3>
          <p className="max-w-xl text-[15px] leading-relaxed text-[var(--text-muted)]">
            {p.hook}
          </p>
        </div>

        <div className="mt-auto flex flex-wrap items-center justify-between gap-4 pt-4">
          <div className="flex flex-wrap gap-2">
            {p.tags.map((t) => (
              <span
                key={t}
                className="rounded-full border border-[var(--border)] px-3 py-1 text-xs text-[var(--text-muted)]"
              >
                {t}
              </span>
            ))}
          </div>
          
          <div className="flex items-center gap-4 relative z-20">
            {p.links ? (
              p.links.map((link) => (
                <a 
                  key={link.url}
                  href={link.url}
                  target="_blank" 
                  rel="noopener noreferrer"
                  className="flex items-center gap-1 text-sm text-[var(--accent)] transition-transform duration-300 hover:translate-x-1.5 font-medium"
                >
                  {link.label} →
                </a>
              ))
            ) : p.href ? (
              <a
                href={p.href}
                target="_blank" 
                rel="noopener noreferrer"
                className="flex items-center gap-1 text-sm text-[var(--accent)] transition-transform duration-300 hover:translate-x-1.5 font-medium"
              >
                {p.linkLabel} →
              </a>
            ) : (
              <span className="text-sm text-[var(--text-muted)]">
                {p.linkLabel ?? "Production release"}
              </span>
            )}
          </div>
        </div>
      </div>
    </>
  );

  const motionProps = {
    onMouseMove,
    onMouseLeave,
    initial: { opacity: 0, y: 24 },
    whileInView: { opacity: 1, y: 0 },
    viewport: { once: true, margin: "-60px" },
    transition: { duration: 0.6, delay },
    style: { rotateX, rotateY, transformPerspective: 900 },
    className,
  };

  return <motion.div {...motionProps}>{inner}</motion.div>;
}
