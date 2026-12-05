"use client";

import { motion, useScroll, useTransform } from "framer-motion";
import { useRef } from "react";

export default function AmbientField() {
  const ref = useRef<HTMLDivElement>(null);
  const { scrollYProgress } = useScroll({
    target: ref,
    offset: ["start start", "end start"],
  });
  const y1 = useTransform(scrollYProgress, [0, 1], [0, 160]);

  return (
    <div ref={ref} className="absolute inset-0 overflow-hidden pointer-events-none">
      <motion.div
        style={{
          y: y1,
          background:
            "radial-gradient(circle at 50% 40%, var(--accent) 0%, transparent 68%)",
        }}
        initial={{ opacity: 0, scale: 0.8 }}
        animate={{
          opacity: 0.4,
          scale: [1, 1.08, 1],
          x: [0, 30, -10, 0],
        }}
        transition={{
          opacity: { duration: 1.8, ease: [0.16, 1, 0.3, 1] },
          scale: { duration: 14, repeat: Infinity, ease: "easeInOut" },
          x: { duration: 18, repeat: Infinity, ease: "easeInOut" },
        }}
        className="absolute -top-52 left-1/2 h-[720px] w-[720px] -translate-x-1/2 rounded-full blur-[130px]"
      />
      <motion.div
        style={{
          background:
            "radial-gradient(circle at 60% 40%, var(--warm) 0%, transparent 70%)",
        }}
        initial={{ opacity: 0, scale: 0.85 }}
        animate={{
          opacity: 0.16,
          scale: [1, 1.15, 1],
          x: [0, -40, 20, 0],
          y: [0, 20, -10, 0],
        }}
        transition={{
          opacity: { duration: 2.2, delay: 0.3, ease: [0.16, 1, 0.3, 1] },
          scale: { duration: 16, repeat: Infinity, ease: "easeInOut" },
          x: { duration: 20, repeat: Infinity, ease: "easeInOut" },
          y: { duration: 22, repeat: Infinity, ease: "easeInOut" },
        }}
        className="absolute bottom-[-10%] right-[8%] h-[480px] w-[480px] rounded-full blur-[110px]"
      />
      {/* radial vignette wash — draws the eye to center, cinematic */}
      <div
        className="absolute inset-0"
        style={{
          background:
            "radial-gradient(ellipse 70% 55% at 50% 38%, transparent 0%, var(--bg) 78%)",
        }}
      />
      <div
        className="absolute inset-0 opacity-[0.05]"
        style={{
          backgroundImage:
            "linear-gradient(var(--border) 1px, transparent 1px), linear-gradient(90deg, var(--border) 1px, transparent 1px)",
          backgroundSize: "56px 56px",
          maskImage:
            "radial-gradient(ellipse 90% 70% at 50% 20%, black 0%, transparent 72%)",
        }}
      />
    </div>
  );
}
