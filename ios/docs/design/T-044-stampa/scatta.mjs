// Fotografa una pagina con Chrome senza finestra.  node scatta.mjs pagina.html uscita.png largo alto scala [t]     oppure  node scatta.mjs pagina.html film.mp4 largo alto scala --video fps secondi   (i quadri vanno dritti a ffmpeg: nessun file intermedio)
import { spawn } from "node:child_process"; import { mkdirSync, writeFileSync } from "node:fs";
const [, , pag, out, W, H, K, a5, fps, sec] = process.argv, U = "/Volumes/SSD/Temp/NEAT/t044/chrome"; mkdirSync(U, { recursive: true });
const porta = 9400 + Math.floor(process.pid % 500);
const c = spawn("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", ["--headless=new", "--hide-scrollbars", "--allow-file-access-from-files", "--no-first-run", "--disable-extensions", "--user-data-dir=" + U + "/" + (process.env.PROFILO || "u"), "--remote-debugging-port=" + porta, "--force-color-profile=srgb", "about:blank"], { stdio: "ignore" });
const dormi = ms => new Promise(r => setTimeout(r, ms)); let ok = 1;
try {
  let L; for (let i = 0; i < 100 && !L; i++) { try { L = (await (await fetch(`http://127.0.0.1:${porta}/json`)).json()).find(x => x.type == "page"); } catch { } if (!L) await dormi(150); }
  const ws = new WebSocket(L.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r); let id = 0; const att = {}, err = [];
  ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id) att[m.id]?.(m); else if (m.method == "Runtime.exceptionThrown") err.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text); };
  const cmd = (method, params = {}) => new Promise(r => { att[++id] = m => r(m.result ?? m); ws.send(JSON.stringify({ id, method, params })); });
  await cmd("Runtime.enable"); await cmd("Page.enable"); await cmd("Emulation.setDeviceMetricsOverride", { width: +W, height: +H, deviceScaleFactor: +K, mobile: false });
  await cmd("Page.navigate", { url: "file://" + pag }); 
  for (let i = 0; i < 200; i++) { const r = await cmd("Runtime.evaluate", { expression: "window.pronta===true" }); if (r.result?.value || err.length) break; await dormi(100); }
  if (err.length) { console.error(err.join("\n")); ok = 0; }
  const foto = async f => { const r = await cmd("Page.captureScreenshot", { format: f.endsWith("jpg") ? "jpeg" : "png", quality: f.endsWith("jpg") ? 96 : undefined }); writeFileSync(f, Buffer.from(r.data, "base64")); };
  if (a5 == "--video") {
    const n = Math.round(fps * sec), t0 = Date.now(), ff = spawn("/opt/homebrew/bin/ffmpeg", ["-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", fps, "-i", "-", "-vf", "crop=1178:2556:0:0,scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,format=yuv420p", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", out], { stdio: ["pipe", "inherit", "inherit"] }), fine = new Promise(r => ff.on("close", r));
    for (let i = 0; i < n; i++) { const e = await cmd("Runtime.evaluate", { expression: `disegna(${i / fps});new Promise(r=>requestAnimationFrame(()=>r(1)))`, awaitPromise: true }); if (e.exceptionDetails) { console.error("quadro " + i, e.exceptionDetails.exception?.description); ok = 0; break; } const q = await cmd("Page.captureScreenshot", { format: "jpeg", quality: 96 }); if (!ff.stdin.write(Buffer.from(q.data, "base64"))) await new Promise(r => ff.stdin.once("drain", r)); if (i % 60 == 0) console.log(i, ((Date.now() - t0) / 1000).toFixed(0) + "s"); }
    ff.stdin.end(); if (await fine) ok = 0;
  }
  else { if (a5 !== undefined) { const e = await cmd("Runtime.evaluate", { expression: `disegna(${a5})` }); if (e.exceptionDetails) { console.error(e.exceptionDetails.exception?.description); ok = 0; } } await dormi(250); await foto(out); }
  await cmd("Browser.close"); if (err.length) console.error(err.join("\n"));
} finally { await dormi(200); c.kill(); }
process.exit(ok ? 0 : 1);
