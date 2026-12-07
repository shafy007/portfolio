import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Shafquat Majid — Full Stack Developer",
  description:
    "Full Stack Developer with 5 years shipping production systems end to end: Flutter and React frontends, Node.js and MySQL backends on AWS, Docker deployments, and generative AI and agentic systems. Founder of shafyworks, publisher of Wristdex and Hands:Off. Based in Noida, India.",
  metadataBase: new URL("https://portfolio-personal-d79c.vercel.app"),
  openGraph: {
    title: "Shafquat Majid — Full Stack Developer",
    description:
      "Full Stack Developer: Flutter, React, Node.js, AWS, Docker and MySQL, plus generative AI and agentic systems.",
    type: "website",
  },
};

export default function RootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body className="antialiased">{children}</body>
    </html>
  );
}
