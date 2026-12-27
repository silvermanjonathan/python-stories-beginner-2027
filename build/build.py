"""python3 build/build.py : write every page of this course into the folder above build/.

The words are in the course file (beginner.py or advanced.py) and in own.py. The stories,
videos, pictures and programs are already in stories/, videos/, img/ and programs/. The build
also writes programs/<story>/broken.py and the files in programs/own/.
"""
import html
import importlib
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import own
from figures import FIGURES
from style import code_block, link, out_block, page, toggle

ROOT = HERE.parent
NAME = (HERE / "course.txt").read_text().strip()
C = importlib.import_module(NAME)
COURSE, GROUPS = C.COURSE, C.GROUPS

EXTRA = """<style>
.shot{display:block;width:100%;max-width:636px;height:auto;border:2px solid var(--rule);border-radius:5px;margin:0 0 16px}
video{display:block;width:100%;height:auto;background:#0A3A3E;border-radius:5px;margin:0 0 16px}
a.btn.big{font-size:22px;padding:16px 28px}
.sessionlist li{flex-wrap:wrap}
.sessionlist li>div{flex:1 1 300px;min-width:0}
.sessionlist img{width:200px;height:auto;border-radius:4px;flex:none}
.sessionlist p{margin:4px 0 0}
.wait{color:var(--ink-soft);font-weight:700;font-size:19px}
li code,p code,h2 code{overflow-wrap:anywhere}
.shot.own{max-width:560px}
svg.fig{display:block;width:100%;max-width:620px;height:auto;margin:4px 0 14px}
.choices .rev{white-space:normal;text-align:left}
</style>
"""


def slug(group, n, story):
    return f"{group['key']}_{n}_{story['page']}"


def top(eyebrow, title, sub, pills):
    ps = "".join(f'<span class="pill"><b>{a}</b> {b}</span>' for a, b in pills)
    return (f'<header class="top"><div class="wrap"><p class="eyebrow">{eyebrow}</p><h1>{title}</h1>'
            f'<p class="sub">{sub}</p><div class="dates">{ps}</div></div></header>')


def footer():
    return (f'<footer><div class="wrap"><a href="{link(COURSE["hub"])}">{COURSE["title"]}</a>, 2027. '
            'Written for grades 5 to 8. The programs use pygame, or print in the terminal.</div></footer>')


def length(s):
    if s.get("slot"):
        return "Coming soon"
    out = f"{s['mins']} minutes"
    if s.get("questions"):
        out += f", {s['questions']} questions"
        if s["lessons"]:
            out += f", {s['lessons']} mini lessons"
    elif s.get("student"):
        out += ", video, from a student project"
    return out


def story_page(group, n, s, before, after):
    base = slug(group, n, s)
    pills = [("Length", f"{s['mins']} minutes")]
    if s.get("questions"):
        pills.append(("Questions", s["questions"]))
        if s["lessons"]:
            pills.append(("Mini lessons", s["lessons"]))
    b = []
    if s["before"]:
        b.append(f'<section class="opener"><h2>Teach this first</h2><p>{s["before"]}</p></section>')
    if s.get("student"):
        b.append(f'<section class="brief"><h2>Watch the story</h2><video controls preload="metadata" poster="img/{s["id"]}.jpg" src="videos/{s["id"]}.mp4"></video>'
                 '<p>The video has no sound, so read the words out loud together. When a question comes up, pause the video and let the class choose an answer. Mini lessons come after the story.</p>'
                 '<p class="note">This story was made from a student\'s project.</p></section>')
    else:
        after_story = "The mini lessons come after the story. " if s["lessons"] else "This story has no mini lessons. "
        video = "In the video, a voice reads the words out loud. " if s.get("narrated") else "The video shows the same thing without waiting: "
        video += "It gives you 12 seconds for each question." if s.get("narrated") else "it gives you 12 seconds for each question."
        b.append(f'<section class="brief"><h2>Play the story</h2><img class="shot" src="img/{s["id"]}.jpg" alt="The finished program: {html.escape(s["name"].lower())}" width="636" height="386">'
                 f'<div class="toolbar"><a class="btn big" href="stories/{s["id"]}.html">Play the story</a><a class="btn quiet" href="videos/{s["id"]}.mp4">Watch it as a video</a></div>'
                 f'<p>The story stops at each question and waits until the class has picked an answer. {after_story}{video}</p></section>')
    b.append('<section class="objectives"><h2>New ideas</h2><ul>' + "".join(f"<li>{i}</li>" for i in s["ideas"]) + '</ul></section>')
    if s.get("tries"):
        code = (ROOT / "programs" / s["id"] / f"Jonathan_{s['id']}.py").read_text()
        steps = sorted((ROOT / "programs" / s["id"]).glob("step_*.py"))
        rows = "".join(f'<li><a href="programs/{s["id"]}/{p.name}" download>{p.name}</a></li>' for p in steps)
        b.append(f'<section class="chunk"><h2>The finished program</h2><p>{s["run"]}</p>'
                 f'<div class="toolbar"><a class="btn" href="programs/{s["id"]}/Jonathan_{s["id"]}.py" download>Download the program</a></div>'
                 f'<p>Put your own first name at the start of the file name, in place of Jonathan.</p>'
                 + toggle("whole", "Show the whole program", "Hide the program", code_block(code.rstrip()))
                 + '<h3 style="margin-top:22px">The program after each step</h3><p>If you get lost while typing, open the file for the step you are on. <code>step_0.py</code> is the start of the story.</p><ul>' + rows + '</ul></section>')
        items = ""
        for i, (old, new, see) in enumerate(s["tries"], 1):
            assert code.count(old) == 1, (s["id"], old)
            full = lambda t: next_lines(code, old, t)
            items += (f'<h3>Change {i}</h3><p>Find:</p>' + code_block(full(old), context=code) + '<p>Change it to:</p>' + code_block(full(new), context=code)
                      + '<div class="predict"><p class="q">What will be different when you run it?</p>'
                      + toggle(f"try{i}", "Show the answer", "Hide the answer", f"<p>{see}</p>") + '</div>')
        b.append('<section class="extension"><h2>Change the program</h2><p>Make one change, say what you think will happen, and then run it. Undo the change before you try the next one.</p>' + items + '</section>')
    b += more_sections(s)
    nav = '<nav class="pager">' + (f'<a href="{link(before[0])}">Back: {before[1]}</a>' if before else f'<a href="{link(COURSE["hub"])}">Course home</a>')
    nav += (f'<a href="{link(after[0])}">Next: {after[1]}</a>' if after else f'<a href="{link(COURSE["hub"])}">Course home</a>') + '</nav>'
    eyebrow = f'Python stories &middot; {COURSE["level"]} &middot; {group["name"] if len(GROUPS) > 1 else "Story"} {n}'
    body = top(eyebrow, s["title"], s["story"], pills) + '<main><div class="wrap">' + "".join(b) + '</div></main>' + nav + footer()
    (ROOT / (base + ".html")).write_text(page(f'{s["name"]} | {COURSE["title"]}', body, head_extra=EXTRA))


def ask(idx, question, answer, figure=""):
    return f'<div class="predict"><p class="q">{question}</p>{figure}' + toggle(idx, "Show the answer", "Hide the answer", f"<p>{answer}</p>") + "</div>"


def more_sections(s):
    """The parts of a story page that only some stories have."""
    b, folder = [], ROOT / "programs" / s["id"]
    if s.get("bug"):
        bug, code = s["bug"], (folder / f"Jonathan_{s['id']}.py").read_text()
        assert code.count(bug["old"]) == 1, (s["id"], "bug")
        broken = code.replace(bug["old"], bug["new"])
        (folder / "broken.py").write_text(broken)
        show = lambda whole, part: code_block(next_lines(whole, part, part).rstrip("\n"), context=code)
        several = " or lines in the wrong order" if "\n" in bug["old"].strip() else ""
        b.append(f'<section class="chunk"><h2>Find the mistake</h2><p>This is the finished program with one mistake in it: one wrong line{several}.</p>'
                 f'<div class="toolbar"><a class="btn" href="programs/{s["id"]}/broken.py" download>Download the broken program</a></div>'
                 f'<p><b>What you see.</b> {bug["see"]}</p><p>Read the program and say what each line does, until you find a line that does not do its job. Fix it, and run the program again.</p>'
                 + toggle("look", "Show where to look", "Hide where to look", f'<p>{bug["look"]}</p>')
                 + '<div style="height:12px"></div>'
                 + toggle("fix", "Show the mistake", "Hide the mistake", "<p>The mistake:</p>" + show(broken, bug["new"]) + "<p>It should be:</p>" + show(code, bug["old"]) + f'<p>{bug["why"]}</p>')
                 + "</section>")
    if s.get("math"):
        b.append('<section class="chunk"><h2>The math in this program</h2>'
                 + "".join(ask(f"math{i}", m["q"], m["a"], FIGURES[m["figure"]]) for i, m in enumerate(s["math"], 1)) + "</section>")
    if s.get("limits"):
        x = s["limits"]
        code = (folder / f"{x['program']}.py").read_text()
        out = subprocess.run([sys.executable, str(folder / f"{x['program']}.py")], capture_output=True, text=True, check=True).stdout
        b.append('<section class="chunk"><h2>How safe is this code?</h2>' + "".join(f"<p>{t}</p>" for t in x["say"])
                 + f'<div class="toolbar"><a class="btn" href="programs/{s["id"]}/{x["program"]}.py" download>Download the thief\'s program</a></div>'
                 + toggle("thief", "Show the thief\'s program", "Hide the program", code_block(code.rstrip()))
                 + f'<div class="predict" style="margin-top:16px"><p class="q">{x["ask"]}</p>'
                 + toggle("thiefout", "Show the answer", "Hide the answer", "<p>It prints one keyword, and it takes less than a second.</p>" + out_block(out.rstrip(), "What it prints")) + "</div>"
                 + "".join(ask(f"safe{i}", q, a) for i, (q, a) in enumerate(x["questions"], 1)) + "</section>")
    if s.get("discuss"):
        b.append('<section class="chunk"><h2>Talk about it</h2>' + "".join(ask(f"talk{i}", q, a) for i, (q, a) in enumerate(s["discuss"], 1)) + "</section>")
    return b


def next_lines(code, old, new):
    """The whole lines of code that hold old, with old swapped for new."""
    a = code.index(old)
    start, end = code.rfind("\n", 0, a) + 1, code.find("\n", a + len(old))
    end = len(code) if end < 0 else end
    return code[start:a] + new + code[a + len(old):end]


def own_page():
    advanced = NAME == "advanced"
    own.write_programs(ROOT / "programs" / "own", advanced)
    body = top(f'Python stories &middot; {COURSE["level"]} &middot; Your turn', "Make your own program",
               "Plan it, build it one small job at a time, and explain what you decided.",
               [("Steps", 6), ("Starts from", "a file that runs")])
    body += '<main><div class="wrap">' + own.sections(advanced) + "</div></main>"
    body += f'<nav class="pager"><a href="{link(COURSE["hub"])}">Course home</a></nav>' + footer()
    (ROOT / "make_your_own.html").write_text(page(f'Make your own program | {COURSE["title"]}', body, head_extra=EXTRA))


def hub():
    b = ['<section class="opener"><h2>How a story works</h2><p>A story starts with a tiny program. It works, but something is wrong with it, so you fix that, and the fix leads to the next problem. '
         'Before new code is typed, the story asks a multiple choice question. Read the words out loud, let the class vote, and then pick an answer.</p>'
         f'<p>{COURSE["need"]}</p></section>']
    total = 0
    for g in GROUPS:
        items = ""
        for n, s in enumerate(g["stories"], 1):
            if s.get("slot"):
                items += f'<li><span class="n">{n}</span><div><span class="wait">{s["name"]}</span><span class="meta">Coming soon</span><p>{s["story"]}</p></div></li>'
                continue
            total += s["mins"]
            items += (f'<li><span class="n">{n}</span><div><a href="{link(slug(g, n, s))}">{s["name"]}</a><span class="meta">{length(s)}</span><p>{s["story"]}</p></div>'
                      f'<img src="img/{s["id"]}.jpg" alt="" width="636" height="386" loading="lazy"></li>')
        mins = sum(s["mins"] for s in g["stories"])
        b.append(f'<section><h2>{g["name"]}</h2><p>{g["why"]} About {mins} minutes of stories.</p><ol class="sessionlist">{items}</ol></section>')
    b.append(f'<section><h2>Your own program</h2><p>{COURSE["own"]}</p><ol class="sessionlist"><li><div><a href="{link("make_your_own")}">Make your own program</a>'
             '<span class="meta">a starter file and six steps</span><p>You choose the idea. The page helps you plan it, build it and explain it.</p></div>'
             '<img src="img/fish_tank.jpg" alt="" width="636" height="477" loading="lazy"></li></ol></section>')
    b.append('<section class="brief"><h2>What the computers need</h2><p>Python 3, and pygame for the programs that open a window. To install pygame, type this in the terminal:</p>'
             '<pre><code>python3 -m pip install pygame</code></pre><p>The stories play in a web browser, so they need nothing installed.</p></section>')
    count = sum(1 for g in GROUPS for s in g["stories"] if not s.get("slot"))
    body = top(f'Python stories &middot; {COURSE["level"]} &middot; 2027', COURSE["title"], COURSE["sub"],
               [("Stories", count), ("Playing time", f"about {total} minutes"), ("Library", "pygame")]) + '<main><div class="wrap">' + "".join(b) + '</div></main>' + footer()
    (ROOT / (COURSE["hub"] + ".html")).write_text(page(COURSE["title"], body, head_extra=EXTRA))


def main():
    for old in ROOT.glob("*.html"):
        old.unlink()
    for g in GROUPS:
        real = [(slug(g, n, s), s["name"], n, s) for n, s in enumerate(g["stories"], 1) if not s.get("slot")]
        for i, (_, _, n, s) in enumerate(real):
            story_page(g, n, s, real[i - 1][:2] if i else None, real[i + 1][:2] if i + 1 < len(real) else None)
    own_page()
    hub()
    print(len(list(ROOT.glob("*.html"))), "pages")


main()
