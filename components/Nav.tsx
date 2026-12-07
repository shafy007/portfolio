import Link from "next/link";

const links = [
  { href: "#work", label: "Work" },
  { href: "#shafyworks", label: "shafyworks" },
  { href: "#about", label: "About" },
  { href: "#experience", label: "Experience" },
  { href: "#contact", label: "Contact" },
];

export default function Nav() {
  return (
    <header className="fixed top-0 z-50 w-full border-b border-[var(--border)] bg-[var(--bg)]/70 backdrop-blur-md">
      <nav className="mx-auto flex max-w-6xl items-center justify-between px-6 py-4 md:px-10">
        <Link
          href="#top"
          className="font-[var(--font-display)] text-[15px] font-semibold tracking-tight text-[var(--text)]"
        >
          Shafquat Majid
        </Link>
        <div className="flex items-center gap-6 md:gap-8">
          <div className="hidden items-center gap-8 sm:flex">
            {links.map((l) => (
              <a
                key={l.href}
                href={l.href}
                className="text-sm text-[var(--text-muted)] transition-colors hover:text-[var(--text)]"
              >
                {l.label}
              </a>
            ))}
          </div>
          <a
            href="/resume.pdf"
            target="_blank"
            rel="noopener noreferrer"
            className="rounded-full border border-[var(--border)] px-4 py-1.5 text-sm text-[var(--text)] transition-colors hover:border-[var(--accent)] hover:text-[var(--accent)]"
          >
            Resume
          </a>
        </div>
      </nav>
    </header>
  );
}
