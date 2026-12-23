"""python3 build/validate.py : check this course. Every link leads somewhere, every program runs,
every "Change the program" edit runs without an error, and every broken program can be started. Needs pygame; opens no window."""
import importlib
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
C = importlib.import_module((HERE / "course.txt").read_text().strip())
bad = []

pages = list(ROOT.glob("*.html"))
for page in pages:
    text = page.read_text()
    for ref in re.findall(r'(?:href|src|poster)="([^"#]+)"', text):
        if not ref.startswith("http") and not (ROOT / ref.split("?")[0]).exists():
            bad.append(f"{page.name}: {ref} is missing")
    if "\u2014" in text:
        bad.append(f"{page.name}: has an em dash")
for page in (ROOT / "stories").glob("*.html"):
    for ref in re.findall(r'<a [^>]*href="([^"#]+)"', page.read_text()):
        if not ref.startswith("http") and not (page.parent / ref).exists():
            bad.append(f"stories/{page.name}: {ref} is missing")

# pygame programs loop until the window closes, so a stand-in clock closes it after 200 frames
SHIM = """
import builtins, sys
moves = iter(sys.argv[2].split())
builtins.input = lambda prompt="": next(moves)
try:
    import pygame
    real, count = pygame.time.Clock, [0]
    class Clock:
        def __init__(self): self.c = real()
        def tick(self, fps=0):
            count[0] += 1
            if count[0] == 200: pygame.event.post(pygame.event.Event(pygame.QUIT))
    pygame.time.Clock = Clock
except ImportError:
    pass
exec(compile(open(sys.argv[1]).read(), sys.argv[1], "exec"), {"__name__": "__main__"})
"""


def run(code, label, typed="1 9 2 8 3", may_fail=False):
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "shim.py").write_text(SHIM)
        (Path(d) / "prog.py").write_text(code)
        env = dict(os.environ, SDL_VIDEODRIVER="dummy", PYGAME_HIDE_SUPPORT_PROMPT="1")
        try:
            r = subprocess.run([sys.executable, "shim.py", "prog.py", typed], cwd=d, env=env, capture_output=True, text=True, timeout=60)
        except subprocess.TimeoutExpired:
            bad.append(f"{label}: did not stop")
            return ""
    if r.returncode and not may_fail:
        bad.append(f"{label}: {r.stderr.strip().splitlines()[-1]}")
    return r.stdout


runs = 0
for group in C.GROUPS:
    for s in group["stories"]:
        if not s.get("tries"):
            continue
        code = (ROOT / "programs" / s["id"] / f"Jonathan_{s['id']}.py").read_text()
        typed = [s["typed"]] if s.get("typed") else []
        out = {"as written": run(code, s["id"], *typed)}
        for old, new, _ in s["tries"]:
            assert code.count(old) == 1, (s["id"], old)
            out[new] = run(code.replace(old, new), f"{s['id']} with {new!r}", *typed)
        if s.get("bug"):
            out["broken"] = run((ROOT / "programs" / s["id"] / "broken.py").read_text(), f"{s['id']} broken", *typed, may_fail=True)
        runs += len(out)
        if "-v" in sys.argv:
            for k, v in out.items():
                print(f"--- {s['id']}: {k}\n{v[-420:]}")
for path in sorted((ROOT / "programs" / "own").glob("*.py")):
    run(path.read_text(), f"own/{path.name}")
    runs += 1
print("\n".join(bad) or f"ok: {len(pages)} pages, {runs} program runs")
sys.exit(bool(bad))
