"use client";
import { useEffect, useState } from "react";
import { fetchPortfolioOverview } from "@/lib/api";

type Skill = { category: string; name: string; proficiency: number };
type Exp = { item_type: string; organization: string; title: string; period: string; description: string };
type Project = { title: string; summary: string; tech_stack: string[]; demo_url: string };
type Profile = {
  full_name: string;
  headline: string;
  bio: string;
  location: string;
  email: string;
  phone: string;
  linkedin_url: string;
  youtube_url: string;
};

export default function HomePage() {
  const [data, setData] = useState<{
    profile: Profile;
    skills: Skill[];
    experiences: Exp[];
    projects: Project[];
  } | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    fetchPortfolioOverview()
      .then(setData)
      .catch((e) => setError(e.message));
  }, []);

  if (error) {
    return (
      <main className="max-w-4xl mx-auto p-10 text-center">
        <h1 className="text-2xl font-bold text-red-400">Could not reach backend API</h1>
        <p className="text-slate-400 mt-2">Make sure FastAPI is running on http://127.0.0.1:8000</p>
      </main>
    );
  }

  if (!data) {
    return (
      <main className="max-w-4xl mx-auto p-10 text-center text-cyan-400">
        Loading Reth Roth&apos;s portfolio...
      </main>
    );
  }

  const { profile, skills, experiences, projects } = data;
  const work = experiences.filter((e) => e.item_type === "work");
  const edu = experiences.filter((e) => e.item_type === "education");
  const certs = experiences.filter((e) => e.item_type === "certification");

  return (
    <main className="max-w-5xl mx-auto px-6 py-10 space-y-8">
      <section className="rounded-2xl border border-cyan-500/30 bg-[#0b1628] overflow-hidden shadow-xl">
        <div className="h-40 md:h-48 w-full overflow-hidden border-b border-cyan-500/20 bg-slate-900">
          <img
            src="/cover.jpg"
            alt="Cover Banner"
            className="w-full h-full object-cover object-center"
          />
        </div>
        <div className="p-6 md:p-8 -mt-12 flex flex-col md:flex-row md:items-end justify-between gap-6">
          <div>
            <img
              src="/profile.jpg"
              alt={profile.full_name}
              className="w-24 h-24 md:w-28 md:h-28 rounded-full object-cover object-center border-4 border-[#0b1628] ring-2 ring-cyan-400 bg-slate-900"
            />
            <h1 className="text-3xl md:text-4xl font-bold text-white mt-4">{profile.full_name}</h1>
            <p className="text-cyan-300 mt-1 text-sm md:text-base">{profile.headline}</p>
            <p className="text-slate-400 text-sm mt-1">{profile.location} • {profile.phone} • {profile.email}</p>
          </div>
          <div className="flex flex-wrap gap-3">
            <a
              href={profile.linkedin_url}
              target="_blank"
              className="px-4 py-2 rounded-lg bg-cyan-500 text-slate-950 font-semibold text-sm hover:bg-cyan-400 transition"
            >
              LinkedIn
            </a>
            <a
              href={profile.youtube_url}
              target="_blank"
              className="px-4 py-2 rounded-lg border border-cyan-500/40 text-cyan-200 font-semibold text-sm hover:bg-cyan-500/10 transition"
            >
              YouTube @rethroth
            </a>
            <button
              onClick={() => window.print()}
              className="px-4 py-2 rounded-lg border border-slate-600 text-slate-200 font-semibold text-sm hover:bg-slate-800 transition"
            >
              Print / PDF
            </button>
          </div>
        </div>
      </section>

      <section className="rounded-2xl border border-slate-800 bg-[#0b1628] p-6 md:p-8">
        <h2 className="text-xl font-bold text-white mb-3">About & Summary</h2>
        <p className="text-slate-300 leading-relaxed">{profile.bio}</p>
      </section>

      <section className="rounded-2xl border border-slate-800 bg-[#0b1628] p-6 md:p-8">
        <h2 className="text-xl font-bold text-white mb-5">Professional Experience</h2>
        <div className="space-y-5">
          {work.map((item, i) => (
            <div key={i} className="border-l-2 border-cyan-500/60 pl-4">
              <div className="flex flex-wrap justify-between gap-2">
                <h3 className="text-lg font-semibold text-white">{item.title}</h3>
                <span className="text-xs px-2.5 py-1 rounded-full bg-cyan-500/10 text-cyan-300 border border-cyan-500/30">
                  {item.period}
                </span>
              </div>
              <p className="text-cyan-400 text-sm font-medium mt-0.5">{item.organization}</p>
              <p className="text-slate-300 text-sm mt-2 leading-relaxed">{item.description}</p>
            </div>
          ))}
        </div>
      </section>

      <div className="grid md:grid-cols-2 gap-8">
        <section className="rounded-2xl border border-slate-800 bg-[#0b1628] p-6 md:p-8">
          <h2 className="text-xl font-bold text-white mb-5">Core Technical Skills</h2>
          <div className="space-y-4">
            {skills.map((s, i) => (
              <div key={i}>
                <div className="flex justify-between text-sm mb-1">
                  <span className="text-slate-200 font-medium">{s.category}</span>
                  <span className="text-cyan-400">{s.proficiency}%</span>
                </div>
                <p className="text-xs text-slate-400 mb-1.5">{s.name}</p>
                <div className="w-full h-2 rounded-full bg-slate-800 overflow-hidden">
                  <div className="h-full bg-gradient-to-r from-cyan-500 to-teal-400" style={{ width: `${s.proficiency}%` }} />
                </div>
              </div>
            ))}
          </div>
        </section>

        <section className="rounded-2xl border border-slate-800 bg-[#0b1628] p-6 md:p-8">
          <h2 className="text-xl font-bold text-white mb-5">Hands-On Labs & Projects</h2>
          <div className="space-y-4">
            {projects.map((p, i) => (
              <div key={i} className="p-4 rounded-xl bg-slate-900/70 border border-slate-800">
                <h3 className="font-semibold text-white">{p.title}</h3>
                <p className="text-sm text-slate-300 mt-1">{p.summary}</p>
                <div className="flex flex-wrap gap-2 mt-3">
                  {p.tech_stack.map((t, j) => (
                    <span key={j} className="text-xs px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-300 border border-cyan-500/20">
                      {t}
                    </span>
                  ))}
                </div>
              </div>
            ))}
          </div>
        </section>
      </div>

      <div className="grid md:grid-cols-2 gap-8">
        <section className="rounded-2xl border border-slate-800 bg-[#0b1628] p-6 md:p-8">
          <h2 className="text-xl font-bold text-white mb-4">Education</h2>
          <div className="space-y-4">
            {edu.map((e, i) => (
              <div key={i}>
                <h3 className="font-semibold text-white">{e.organization}</h3>
                <p className="text-cyan-400 text-sm">{e.title}</p>
                <p className="text-slate-400 text-xs mt-0.5">{e.period}</p>
                <p className="text-slate-300 text-sm mt-1">{e.description}</p>
              </div>
            ))}
          </div>
        </section>

        <section className="rounded-2xl border border-slate-800 bg-[#0b1628] p-6 md:p-8">
          <h2 className="text-xl font-bold text-white mb-4">Certifications</h2>
          <div className="space-y-3">
            {certs.map((c, i) => (
              <div key={i} className="p-4 rounded-xl bg-slate-900/70 border border-slate-800">
                <h3 className="font-semibold text-white text-sm">{c.title}</h3>
                <p className="text-slate-400 text-xs mt-1">{c.description}</p>
              </div>
            ))}
          </div>
        </section>
      </div>

      <footer className="text-center text-slate-500 text-xs py-4">
        © 2026 {profile.full_name} • Phnom Penh, Cambodia
      </footer>
    </main>
  );
}