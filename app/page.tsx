import Nav from "@/components/Nav";
import Grain from "@/components/Grain";
import Hero from "@/components/Hero";
import Projects from "@/components/Projects";
import Shafyworks from "@/components/Shafyworks";
import About from "@/components/About";
import Experience from "@/components/Experience";
import Contact from "@/components/Contact";
import Footer from "@/components/Footer";

export default function Home() {
  return (
    <>
      <Grain />
      <Nav />
      <main>
        <Hero />
        <Projects />
        <Shafyworks />
        <About />
        <Experience />
        <Contact />
      </main>
      <Footer />
    </>
  );
}
