"""python3 film.py stills 1,2,3  |  python3 film.py video desde hasta salida.mp4"""
import base64, sys, subprocess, threading, http.server, functools, time, os
from playwright.sync_api import sync_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory="."))
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    pg = b.new_page(viewport={"width": 1280, "height": 1280})
    pg.on("console", lambda m: print("[web]", m.text[:300]) if m.type == "error" else None)
    pg.on("pageerror", lambda e: print("[err]", str(e)[:500]))
    pg.goto(f"http://127.0.0.1:{srv.server_port}/{os.environ.get("PAG","full.html")}?q={os.environ.get("Q","1")}&v={os.environ.get("V","0")}")
    pg.wait_for_function("window.ready", timeout=60000)
    shot = lambda t: base64.b64decode(pg.evaluate("t=>jpg(t)", t).split(",")[1])
    if sys.argv[1] == "mini":
        for k in (0, 1): open(f"miniatura-{k+1}.jpg", "wb").write(base64.b64decode(pg.evaluate("k=>mini(k)", k).split(",")[1]))
    elif sys.argv[1] == "planos":
        ps = pg.evaluate("PLANOS"); sel = [int(x) for x in sys.argv[3].split("-")]; n = 0
        for j, (i, a, z) in enumerate(ps):
            if not sel[0] <= j < sel[1]: continue
            s = time.time(); open(f"p{n:02d}.jpg", "wb").write(shot(a + (z - a) * float(sys.argv[2]))); n += 1; print(j, "frase", i, round(a, 1), round(z - a, 1), "s; dibujo", round(time.time() - s, 2))
    elif sys.argv[1] == "stills":
        for i, t in enumerate(sys.argv[2].split(",")):
            s = time.time(); open(f"s{i:02d}.jpg", "wb").write(shot(float(t))); print(t, round(time.time() - s, 2), "s")
    else:
        a, z, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        tmp = out.replace(".mp4", ".tmp.mp4")
        f = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "24", "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", "24", tmp], stdin=subprocess.PIPE)
        for i in range(round(a * 24), round(z * 24)): f.stdin.write(shot(i / 24))
        f.stdin.close()
        if f.wait() == 0: os.rename(tmp, out); print("ok", out)
    b.close()
