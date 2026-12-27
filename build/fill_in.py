"""Makes a starter file from a story's step files. Every line of every step is in it. The lines of later steps
have a # in front, so the program runs after START and after every step."""
import difflib
import re


def depth_of(line):
    return len(line) - len(line.lstrip())


def small_blocks(lines):
    """Where each short if, for or while starts and ends, with its elif and else. Short means 5 lines or fewer."""
    out = []
    for i, line in enumerate(lines):
        if not re.match(r" *(if|for|while) .*:$", line):
            continue
        j = i + 1
        while j < len(lines) and lines[j].strip() and (depth_of(lines[j]) > depth_of(line) or re.match(r"(elif .*|else):$", lines[j].strip()) and depth_of(lines[j]) == depth_of(line)):
            j += 1
        if j - i <= 5:
            out.append((i, j))
    return out


def hunks(old, new):
    """The changes from old to new, as [old start, old end, new start, new end]. When a line inside a short block
    is taken out, the whole block is taken out, and so is a line or two that is left alone between two changes.
    Then students always take out and put in whole pieces."""
    ops = [o for o in difflib.SequenceMatcher(None, old, new, False).get_opcodes() if o[0] != "equal"]
    spans, blocks = [[a, b] for _, a, b, _, _ in ops], small_blocks(old)
    moved = True
    while moved:
        moved = False
        for s in spans:
            for a, b in blocks:
                if s[1] > s[0] and a < s[1] and s[0] < b and (a < s[0] or s[1] < b):
                    s[0], s[1], moved = min(a, s[0]), max(b, s[1]), True
        joined = []
        for s in sorted(spans):
            if joined:
                p = joined[-1]
                gap = [l for l in old[p[1]:s[0]] if l.strip()]
                if s[0] < p[1] or p[1] > p[0] and s[1] > s[0] and len(gap) <= 1 or s[0] == p[1]:
                    p[1], moved = max(p[1], s[1]), True
                    continue
            joined.append(s)
        spans = joined
    out = []
    for a, b in spans:
        mine = [o for o in ops if a <= o[1] and o[2] <= b]
        out.append((a, b, mine[0][3] - (mine[0][1] - a), mine[-1][4] + (b - mine[-1][2])))
    return out


def statements(text):
    """The lines of a program, with a statement that runs over several lines kept in one piece."""
    out, depth = [], 0
    for line in text.rstrip("\n").split("\n"):
        if depth:
            out[-1] += "\n" + line
        else:
            out.append(line)
        bare = re.sub(r'"[^"]*"|#.*', "", line)
        depth += sum(bare.count(c) for c in "([{") - sum(bare.count(c) for c in ")]}")
    return out


def union(steps):
    """[text, step that puts it in, step that takes it out or None], in an order where the live lines of step k are step k."""
    rows = [[line, 0, None] for line in steps[0]]
    for k in range(1, len(steps)):
        live = [i for i, r in enumerate(rows) if r[2] is None]
        assert [rows[i][0] for i in live] == steps[k - 1]
        for a, b, c, d in reversed(hunks(steps[k - 1], steps[k])):
            for i in live[a:b]:
                rows[i][2] = k
            at = live[b - 1] + 1 if b > a else live[a] if a < len(live) else len(rows)
            if b == a and a:                 # new lines go right after the live line above them
                at = live[a - 1] + 1
            rows[at:at] = [[line, k, None] for line in steps[k][c:d]]
    return rows


def blanked(rows, plan):
    """Find the blanks. Returns {row: [(start, end)]} for the text of the rows."""
    spans = {}
    for k, (_, parts) in enumerate(plan):
        for part in parts:
            plain = part.replace("«", "").replace("»", "")
            hit = [i for i, r in enumerate(rows) if r[1] == k and plain in r[0]]
            assert hit, (k, plain)
            at, shift = rows[hit[0]][0].index(plain), 0
            for m in re.finditer("«(.*?)»", part):
                start = at + m.start() - shift
                spans.setdefault(hit[0], []).append((start, start + len(m[1])))
                shift += 2
    for i, found in spans.items():
        found.sort()
        assert all(a[1] <= b[0] for a, b in zip(found, found[1:])), rows[i]
    return spans


def many(n):
    return "this line" if n == 1 else f"these {n} lines"


def starter(name, steps, plan, times):
    """The text of the starter file, what goes in its blanks from top to bottom, and the finished lines of each step."""
    steps, times = [statements(s) for s in steps], times.split(", ")
    assert len(steps) == len(plan) == len(times), name
    by_hand = {k for k, (_, parts) in enumerate(plan) if k and not parts}
    if by_hand and max(by_hand) < len(steps) - 1:      # a change made by hand and changed back
        lo, hi = min(by_hand), max(by_hand)
        assert steps[hi] == steps[lo - 1], name
        numbers = [k for k in range(len(steps)) if k not in by_hand]
    else:
        numbers = list(range(len(steps)))
    rows = union([steps[k] for k in numbers])
    for r in rows:
        r[1], r[2] = numbers[r[1]], None if r[2] is None else numbers[r[2]]
    rows = [[line, put, take] for text, put, take in rows for line in text.split("\n")]
    spans = blanked(rows, plan)
    fills = [rows[i][0][a:b] for i in sorted(spans) for a, b in spans[i]]
    answers = [[rows[i][0].strip() for i in sorted(spans) if rows[i][1] == k] for k in range(len(plan))]
    for i, found in spans.items():
        for a, b in reversed(found):
            rows[i][0] = rows[i][0][:a] + "____" + rows[i][0][b:]
    for r in rows:                           # a comment such as "# draw" stays in the file from the start
        if r[0].lstrip().startswith("#") and r[2] is None:
            r[1] = 0
    out = [f"# {name}: starter file", "#", "# Every ____ is a blank for you to fill in.",
           "# START: fill in the blanks that have no # in front of them, and run the program.",
           "# For each STEP, search this file for its number, such as STEP 1.",
           "#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.",
           "#             Then fill in the blanks.",
           "#   TAKE OUT: delete the lines.",
           "# Run the program after every step. The times show where each step is in the video.", "#"]
    for k, (goal, _) in enumerate(plan):
        out.append(f"# {'START ' if not k else f'STEP {k}'}  {times[k]}  {goal}")
    out.append("")
    i = 0
    while i < len(rows):
        if not rows[i][0].strip():
            out.append("")
            i += 1
            continue
        j = i
        while j < len(rows) and (rows[j][1:] == rows[i][1:] or not rows[j][0].strip()):
            j += 1
        while not rows[j - 1][0].strip():
            j -= 1
        block, (_, put, take) = [r[0] for r in rows[i:j]], rows[i]
        n = sum(bool(l.strip()) for l in block)
        pad = min(len(l) - len(l.lstrip()) for l in block if l.strip())
        room = " " * pad
        note = []
        if put:
            note.append(f"STEP {put}: PUT IN {many(n)}.")
        if take:
            note.append(f"STEP {take}: TAKE OUT {many(n)}.")
        if note:
            out.append(f"{room}# {'  '.join(note)}")
        for l in block:
            out.append(l if not put or not l.strip() else f"{room}# {l[pad:]}")
        i = j
    text = "\n".join(out)
    return re.sub(r"\n{4,}", "\n\n\n", text).rstrip() + "\n", fills, answers


def follow(text, fills, k):
    """Do what the file says, from START to step k, with the right answers in the blanks."""
    left = iter(fills)
    head, body = text.split("\n\n", 1)
    lines, out, i = re.sub("____", lambda m: next(left), body).split("\n"), [], 0
    while i < len(lines):
        put = re.match(r"( *)# STEP (\d+): PUT IN", lines[i])
        take = re.search(r"STEP (\d+): TAKE OUT", lines[i])
        if not put and not take:
            out.append(lines[i])
            i += 1
            continue
        count = int((re.search(r"these (\d+) lines", lines[i]) or [0, 1])[1])
        i += 1
        while count:
            line = lines[i]
            i += 1
            if not line.strip():
                continue
            count -= 1
            if put:
                assert line.startswith(put[1] + "# "), line
                line = put[1] + line[len(put[1]) + 2:]
            if (not put or int(put[2]) <= k) and (not take or k < int(take[1])):
                out.append(line)
    assert next(left, None) is None
    return code_only("\n".join(out))


def code_only(text):
    return [l for l in text.split("\n") if l.strip() and not l.lstrip().startswith("#")]
