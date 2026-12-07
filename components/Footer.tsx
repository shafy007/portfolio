const links = [
  { label: "Resume", href: "/resume.pdf" },
  { label: "shafyworks", href: "#shafyworks" },
  { label: "Privacy policy", href: "https://hands-off-6e643.web.app/privacy" },
  { label: "Contact", href: "mailto:shafquatali93@gmail.com" },
];

export default function Footer() {
  return (
    <footer className="border-t border-[var(--border)] py-8">
      <div className="mx-auto flex max-w-6xl flex-col items-center justify-between gap-4 px-6 text-sm text-[var(--text-muted)] md:flex-row md:px-10">
        <span>
          © {new Date().getFullYear()} Shafquat Majid · Founder of shafyworks
        </span>
        <nav className="flex flex-wrap items-center justify-center gap-x-6 gap-y-2">
          {links.map((l) => (
            <a
              key={l.label}
              href={l.href}
              {...(l.href.startsWith("http") || l.href.endsWith(".pdf")
                ? { target: "_blank", rel: "noopener noreferrer" }
                : {})}
              className="transition-colors hover:text-[var(--text)]"
            >
              {l.label}
            </a>
          ))}
        </nav>
      </div>
    </footer>
  );
}
