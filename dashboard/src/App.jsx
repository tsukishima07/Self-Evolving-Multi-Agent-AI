import { useEffect, useState } from "react";

const API = "http://127.0.0.1:8000";

const css = `
:root{color-scheme:light dark;--bg:#f7f9fc;--ink:#172033;--line:#cfd8e8;--pass:#1f7a4d;--fail:#c2323b;--pen:#2447b3}
@media(prefers-color-scheme:dark){:root{--bg:#141a27;--ink:#e8edf7;--line:#33405a;--pass:#58c48c;--fail:#ff7b82;--pen:#8fabff}}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif}
main{max-width:760px;margin:auto;padding:24px}
button,select{font:inherit;padding:6px 12px;margin-right:8px}
section{border-top:1px solid var(--line);margin-top:24px}
.marks{display:flex;flex-wrap:wrap;gap:4px}
.marks i{width:18px;height:18px;border-radius:3px;background:var(--fail)}
.marks i.ok{background:var(--pass)}
.kept{color:var(--pen);font-weight:600}
pre{white-space:pre-wrap}
`;

async function get(path, options) {
  const r = await fetch(API + path, options);
  const body = await r.json();
  if (!r.ok) throw new Error(body.detail || r.statusText);
  return body;
}

export default function App() {
  const [runs, setRuns] = useState([]);
  const [picked, setPicked] = useState(null);
  const [events, setEvents] = useState([]);
  const [message, setMessage] = useState("");
  const id = picked ?? runs[0]?.id;

  useEffect(() => {
    let live = true;
    setEvents([]);
    async function load() {
      try {
        const list = await get("/runs");
        const current = picked ?? list[0]?.id;
        const ev = current ? await get(`/runs/${current}/events`) : [];
        if (live) { setRuns(list); setEvents(ev); setMessage(""); }
      } catch (e) {
        if (live) setMessage(`Can't reach the server: ${e.message}`);
      }
    }
    load();
    const timer = setInterval(load, 3000);
    return () => { live = false; clearInterval(timer); };
  }, [picked]);

  async function start() {
    try {
      const { run_id } = await get("/runs", { method: "POST" });
      setPicked(run_id);
    } catch (e) {
      setMessage(e.message);
    }
  }

  const of = (kind) => events.filter((e) => e.kind === kind).map((e) => e.data);
  const attempts = of("attempt");
  const run = runs.find((r) => r.id === id);

  return (
    <main>
      <style>{css}</style>
      <h1>Agent practice sheet</h1>
      <button onClick={start}>Start new run</button>
      <select value={id ?? ""} onChange={(e) => setPicked(Number(e.target.value))}>
        {runs.map((r) => <option key={r.id} value={r.id}>Run {r.id}: {r.status}</option>)}
      </select>
      <p role="status">{message || (run ? `Run ${run.id} is ${run.status}.` : "No runs yet.")}</p>

      <section>
        <h2>Answers checked: {attempts.length}</h2>
        <div className="marks">
          {attempts.map((a, i) => (
            <i key={i} className={a.passed ? "ok" : ""} title={`${a.passed ? "Passed" : "Failed"}: ${a.task.slice(0, 200)}`} />
          ))}
        </div>
      </section>

      <section>
        <h2>Scores</h2>
        {of("round").map((r, i) => <p key={i}>Round {r.round}: {r.score}/{r.total} with {r.lessons.length} lessons</p>)}
        {of("unseen").map((u, i) => <p key={i}>New questions, {u.setup}: {u.score}/{u.total}</p>)}
      </section>

      <section>
        <h2>Lessons</h2>
        {of("lesson").map((l, i) => (
          <details key={i}>
            <summary className={l.kept ? "kept" : ""}>{l.kept ? "Kept" : "Rejected"} ({l.score} passed): {l.lesson}</summary>
            <pre>{l.review}</pre>
          </details>
        ))}
        {of("lesson").length === 0 && <p>No lessons tried yet. They appear after a failed answer.</p>}
      </section>

      {of("error").map((e, i) => <pre key={i}>{e.message}</pre>)}
    </main>
  );
}