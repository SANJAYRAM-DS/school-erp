import { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import "./styles.css";

type Status = "checking" | "ready" | "unavailable";
type Language = "en" | "ta";

const labels = {
  en: { title: "School ERP", checking: "Checking service…", ready: "Service ready", unavailable: "Service unavailable", retry: "Check again" },
  ta: { title: "பள்ளி ERP", checking: "சேவையைச் சரிபார்க்கிறது…", ready: "சேவை தயாராக உள்ளது", unavailable: "சேவை கிடைக்கவில்லை", retry: "மீண்டும் சரிபார்க்கவும்" },
};

function ServiceStatus() {
  const [language, setLanguage] = useState<Language>("en");
  const [status, setStatus] = useState<Status>("checking");
  const [attempt, setAttempt] = useState(0);
  const copy = labels[language];

  useEffect(() => {
    document.documentElement.lang = language;
    document.title = copy.title;
  }, [language, copy.title]);

  useEffect(() => {
    const controller = new AbortController();
    fetch("/api/v1/health/ready", { signal: controller.signal, cache: "no-store" })
      .then(async (response) => {
        if (!response.ok) return "unavailable";
        const body = await response.json();
        return body.status === "ready" ? "ready" : "unavailable";
      })
      .then((nextStatus) => {
        if (!controller.signal.aborted) setStatus(nextStatus);
      })
      .catch(() => {
        if (!controller.signal.aborted) setStatus("unavailable");
      });
    return () => controller.abort();
  }, [attempt]);

  return (
    <main className="mx-auto max-w-2xl px-6 py-16 text-slate-900">
      <div className="mb-8 flex flex-wrap items-center justify-between gap-4">
        <h1 className="text-3xl font-semibold">{copy.title}</h1>
        <div className="flex gap-3">
          <button lang="en" aria-pressed={language === "en"} onClick={() => setLanguage("en")}>English</button>
          <button lang="ta" aria-pressed={language === "ta"} onClick={() => setLanguage("ta")}>தமிழ்</button>
        </div>
      </div>
      <section className="rounded-lg border border-slate-300 p-6">
        <p role="status">{copy[status]}</p>
        <button className="mt-4 rounded bg-slate-900 px-4 py-2 text-white disabled:opacity-50" disabled={status === "checking"} onClick={() => {
          setStatus("checking");
          setAttempt((previous) => previous + 1);
        }}>{copy.retry}</button>
      </section>
    </main>
  );
}

createRoot(document.getElementById("root")!).render(<ServiceStatus />);
