import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Shafquat Majid — Backend Developer",
  description:
    "Backend Developer working in Node.js, AWS, MySQL and Python, with generative AI and agentic systems. 5+ years at Aeologic, from production Flutter apps to live backends. Based in Noida, India.",
  metadataBase: new URL("https://shafquat.dev"),
  openGraph: {
    title: "Shafquat Majid — Backend Developer",
    description:
      "Backend Developer working in Node.js, AWS, MySQL and Python, with generative AI and agentic systems.",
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
