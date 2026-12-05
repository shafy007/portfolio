export default function Footer() {
  return (
    <footer className="border-t border-[var(--border)] py-8">
      <div className="mx-auto flex max-w-6xl flex-col items-center justify-between gap-3 px-6 text-sm text-[var(--text-muted)] sm:flex-row md:px-10">
        <span>© {new Date().getFullYear()} Shafquat Majid</span>
        <span>Built with Next.js, deployed on Vercel</span>
      </div>
    </footer>
  );
}
