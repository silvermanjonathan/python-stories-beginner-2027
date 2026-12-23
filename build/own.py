"""The "Make your own program" page: plan a program, build it in six steps, explain it.

Both courses share this file. The beginner program keeps its things in a list of small
lists. The advanced one uses classes, and adds a test with a partner.

A line of a program that ends with #@ is in only some steps: #@3 means from step 3 on,
and #@0-2 means steps 0 to 2. Step 0 is the starter file.
"""
import difflib
import html
import re

from style import code_block, pick_block, toggle

PLAN = """# My program
# The idea:
# There are many:
# There is one:
# At the edge:
# When they touch:
"""

LISTS = '''
import random
import pygame

WIDTH = 800
HEIGHT = 600
BG = (47, 79, 79)
ORANGE = (255, 165, 0)
WHITE = (255, 255, 255)
THING_COUNT = 20
PLAYER_R = 25  #@5
PLAYER_SPEED = 5  #@5

X = 0
Y = 1
SIZE = 2
SPEED = 3  #@2


def distance(ax, ay, bx, by):  #@6
    return ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5  #@6
  #@6
  #@6
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My program")
clock = pygame.time.Clock()

things = []
for i in range(THING_COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.randint(10, 30)
    speed = random.randint(1, 5)  #@2
    things.append([x, y, size])  #@0-1
    things.append([x, y, size, speed])  #@2

player = [400, 300]  #@5
score = 0  #@6

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    for thing in things:
        thing[X] = thing[X] + 0  #@0-2
        thing[X] = thing[X] + thing[SPEED]  #@3
        if thing[X] > WIDTH:  #@4
            thing[X] = 0  #@4
        gap = distance(thing[X], thing[Y], player[X], player[Y])  #@6
        if gap < thing[SIZE] + PLAYER_R:  #@6
            score = score + 1  #@6
            print(f"score: {score}")  #@6
            thing[X] = -100  #@6

    keys = pygame.key.get_pressed()  #@5
    if keys[pygame.K_LEFT]:  #@5
        player[X] = player[X] - PLAYER_SPEED  #@5
    if keys[pygame.K_RIGHT]:  #@5
        player[X] = player[X] + PLAYER_SPEED  #@5
    if keys[pygame.K_UP]:  #@5
        player[Y] = player[Y] - PLAYER_SPEED  #@5
    if keys[pygame.K_DOWN]:  #@5
        player[Y] = player[Y] + PLAYER_SPEED  #@5
  #@5
    # draw
    screen.fill(BG)
    for thing in things:
        pygame.draw.circle(screen, ORANGE, (thing[X], thing[Y]), thing[SIZE])
    pygame.draw.circle(screen, WHITE, (player[X], player[Y]), PLAYER_R)  #@5
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
'''

CLASSES = '''
import random
import pygame

WIDTH = 800
HEIGHT = 600
BG = (47, 79, 79)
ORANGE = (255, 165, 0)
WHITE = (255, 255, 255)
THING_COUNT = 20


class Thing:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(0, HEIGHT)
        self.size = random.randint(10, 30)
        self.speed = random.randint(1, 5)  #@2

    def step(self):
        self.x = self.x + 0  #@0-2
        self.x = self.x + self.speed  #@3
        if self.x > WIDTH:  #@4
            self.x = 0  #@4

    def draw(self):
        pygame.draw.circle(screen, ORANGE, (self.x, self.y), self.size)


class Player:  #@5
    def __init__(self):  #@5
        self.x = 400  #@5
        self.y = 300  #@5
        self.size = 25  #@5
        self.speed = 5  #@5
  #@5
    def step(self, keys):  #@5
        if keys[pygame.K_LEFT]:  #@5
            self.x = self.x - self.speed  #@5
        if keys[pygame.K_RIGHT]:  #@5
            self.x = self.x + self.speed  #@5
        if keys[pygame.K_UP]:  #@5
            self.y = self.y - self.speed  #@5
        if keys[pygame.K_DOWN]:  #@5
            self.y = self.y + self.speed  #@5
  #@5
    def touches(self, thing):  #@6
        gap = ((self.x - thing.x) ** 2 + (self.y - thing.y) ** 2) ** 0.5  #@6
        return gap < self.size + thing.size  #@6
  #@6
    def draw(self):  #@5
        pygame.draw.circle(screen, WHITE, (self.x, self.y), self.size)  #@5
  #@5
  #@5
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My program")
clock = pygame.time.Clock()

things = []
for i in range(THING_COUNT):
    things.append(Thing())

player = Player()  #@5
score = 0  #@6

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    for thing in things:
        thing.step()

    player.step(pygame.key.get_pressed())  #@5
  #@5
    for thing in things:  #@6
        if player.touches(thing):  #@6
            score = score + 1  #@6
            print(f"score: {score}")  #@6
            thing.x = -100  #@6
  #@6
    screen.fill(BG)
    for thing in things:
        thing.draw()
    player.draw()  #@5
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
'''


def stage(n, advanced):
    """The program after step n."""
    out = []
    for line in (CLASSES if advanced else LISTS).lstrip("\n").split("\n"):
        m = re.match(r"(.*?)\s*#@(\d)(?:-(\d))?$", line)
        if m:
            if not int(m[2]) <= n <= int(m[3] or 9):
                continue
            line = m[1].rstrip()
        out.append(line)
    text = PLAN + "\n" + "\n".join(out)
    return re.sub(r"\n{4,}", "\n\n\n", text)


FISH_PLAN = """# Fish tank
# The idea: a diver says hello to the fish in a tank.
# There are many: fish. Each one has an x, a y, a size and a speed.
# There is one: a diver. The arrow keys move the diver.
# At the edge: a fish that leaves on the right comes back on the left.
# When they touch: 1 more hello, and the fish starts again on the left.
"""
FISH_CHANGES = """#
# Changes after testing
# 1. My partner held the left arrow key, and the diver left the window.
#    I made the diver stop at all four edges.
"""


def fish(advanced):
    """The fish tank: the finished program with new names, colors and a tail."""
    t = stage(6, advanced).replace(PLAN, FISH_PLAN + (FISH_CHANGES if advanced else ""))
    swaps = [("things", "school"), ("Thing", "Fish"), ("thing", "fish"), ("THING", "FISH"), ("Player", "Diver"), ("player", "diver"), ("PLAYER", "DIVER"),
             ("score", "hellos"), ("My program", "Fish tank"), ("BG = (47, 79, 79)", "BG = (20, 90, 140)"), ("WHITE = (255, 255, 255)", "YELLOW = (255, 255, 0)"),
             ("WHITE", "YELLOW"), ("COUNT = 20", "COUNT = 12"), ("randint(10, 30)", "randint(10, 25)")]
    for a, b in swaps:
        t = t.replace(a, b)
    if advanced:
        body = "        pygame.draw.circle(screen, ORANGE, (self.x, self.y), self.size)\n"
        tail = ("        tail = self.x - 2 * self.size\n"
                "        pygame.draw.polygon(screen, ORANGE, [(self.x, self.y), (tail, self.y - self.size), (tail, self.y + self.size)])\n")
        edge = "            self.y = self.y + self.speed\n"
        stop = ("        if self.x < 0:\n            self.x = 0\n        if self.x > WIDTH:\n            self.x = WIDTH\n"
                "        if self.y < 0:\n            self.y = 0\n        if self.y > HEIGHT:\n            self.y = HEIGHT\n")
        assert t.count(edge) == 1
        t = t.replace(edge, edge + stop)
    else:
        body = "        pygame.draw.circle(screen, ORANGE, (fish[X], fish[Y]), fish[SIZE])\n"
        tail = ("        tail = fish[X] - 2 * fish[SIZE]\n"
                "        pygame.draw.polygon(screen, ORANGE, [(fish[X], fish[Y]), (tail, fish[Y] - fish[SIZE]), (tail, fish[Y] + fish[SIZE])])\n")
    assert t.count(body) == 1
    return t.replace(body, body + tail)


def changes(n, advanced):
    """What to type in step n: each new block, with the line above it as a landmark."""
    old, new = stage(n - 1, advanced).split("\n"), stage(n, advanced).split("\n")
    program, out = "\n".join(new), []
    for op, a, b, c, d in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        while d - 1 > c and not new[d - 1].strip():
            d -= 1
        while c < d and not new[c].strip():
            c += 1
        gone = [x for x in old[a:b] if x.strip()]
        k = c - 1
        while not new[k].strip():
            k -= 1
        name = lambda t: f"<code>{html.escape(t.strip())}</code>"
        if gone:
            assert len(gone) == 1
            say = f"Change {name(gone[0])} to:"
        else:
            say = f"Under {name(new[k])}, add:"
            if re.match("(class|def) ", new[c]):
                say = f"Under {name(new[k])}, leave two empty lines. Start at the left edge and add:"
            elif new[c - 1].strip() == "":
                say = f"Under {name(new[k])}, leave an empty line and add:"
        out.append(f"<p>{say}</p>" + code_block("\n".join(new[c:d]), context=program))
    return "".join(out)


def think(i, q, a, show="Show the answer"):
    return f'<div class="predict"><p class="q">{q}</p>' + toggle(i, show, "Hide the answer", f"<p>{a}</p>") + "</div>"


def choose(i, q, right, wrong, why):
    return pick_block(i, dict(q=q), dict(text=True, right=right, wrong=wrong, why=why), None, "Check.")


def ul(items, tag="ul"):
    return f"<{tag}>" + "".join(f"<li>{x}</li>" for x in items) + f"</{tag}>"


def write_programs(folder, advanced):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "my_program_starter.py").write_text(stage(0, advanced))
    for n in range(1, 7):
        (folder / f"step_{n}.py").write_text(stage(n, advanced))
    (folder / "Jonathan_fish_tank.py").write_text(fish(advanced))


def sections(advanced):
    A = lambda yes, no: yes if advanced else no
    b = []
    b.append('<section class="opener"><h2>How this page works</h2>'
             "<p>The stories gave you a program to build. Here you decide what the program is. You plan it, build it in six steps, "
             + A("test it with a partner, and then explain your choices to the class.</p>", "and then explain your choices to the class.</p>")
             + "<p>A program that fits this page has <b>many</b> of one thing, such as fish, and <b>one</b> thing that you move, such as a diver.</p></section>")

    # ------------------------------------------------ part 1
    b.append('<section class="chunk"><h2>Part 1. Plan one together: a fish tank</h2>'
             '<img class="shot" src="img/fish_tank.jpg" alt="Twelve orange fish swim to the right, and a yellow circle is the diver" width="636" height="477">'
             "<p>Fish swim across a tank. The yellow circle is a diver, and you move the diver with the arrow keys. When the diver touches a fish, the diver says hello, and the program counts it. "
             "Answer these five planning questions as a class. Say an answer before you click.</p>"
             + think("f1", "1. What is there many of, and what is there one of?",
                     A("There are many fish, so we write a class <code>Fish</code> and keep the objects in a list called <code>school</code>. There is one diver, made from a class <code>Diver</code>.",
                       "There are many fish, so the program keeps them in a list called <code>school</code>. There is one diver, so the diver is one small list, <code>[x, y]</code>."))
             + think("f2", "2. Which numbers does one fish need?",
                     A("Its <code>x</code>, its <code>y</code>, its size and its speed. Each one is an attribute, such as <code>self.speed</code>, and <code>__init__</code> sets it.",
                       "Its <code>x</code>, its <code>y</code>, its size and its speed. So one fish is a small list with four numbers: <code>[x, y, size, speed]</code>."))
             + think("f3", "3. What changes on every frame?", "Each fish moves to the right by its own speed. The diver moves while an arrow key is held down.")
             + think("f4", "4. What happens when a fish reaches the right edge?", "Its <code>x</code> goes back to 0, so it comes in again on the left.")
             + think("f5", "5. What happens when the diver touches a fish?", "The hello count goes up by 1, and the fish goes back to the left. Its <code>x</code> becomes -100, which is outside the window, so it swims in again.")
             + "<h3>Cut the program into small jobs</h3><p>A fish tank is too much to write at once. So we cut it into jobs that are small enough to finish and check one at a time.</p>"
             + think("f6", "Which jobs would you make, and which one comes first?",
                     "Here is one way to do it. After each job, we run the program and check it before we start the next one.</p>"
                     + ul(["<b>Show the fish.</b> Check: 12 fish are in the window, and they do not move.", "<b>Give each fish a speed.</b> Check: the program still runs, and it looks the same.",
                           "<b>Move the fish.</b> Check: some fish are faster than others.", "<b>Bring them back at the edge.</b> Check: after one minute there are still 12 fish.",
                           "<b>Add the diver.</b> Check: all four arrow keys work.", "<b>Count the hellos.</b> Check: one touch adds exactly 1."], "ol") + "<p>The fish come first, because the diver has nothing to touch without them.", "Show one way")
             + '<div class="toolbar"><a class="btn" href="programs/own/Jonathan_fish_tank.py" download>Download the fish tank</a></div>'
             + toggle("fishcode", "Show the fish tank program", "Hide the program", code_block(fish(advanced).rstrip()))
             + "</section>")

    # ------------------------------------------------ part 2
    b.append('<section class="chunk"><h2>Part 2. Plan your own</h2>'
             "<p>Pick an idea. If you cannot think of one, take one of these and change it:</p>"
             + ul(["Rain falls, and you move an umbrella.", "Balloons rise, and you move a pin that pops them.", "Rocks drift through space, and you steer a ship around them.",
                   "Leaves blow across a yard, and you move a rake.", "Coins fall, and you move a basket."])
             + "<p>Download the starter file. The first lines are comments with room for your plan. Python skips a comment, so you can write anything after the <code>#</code>.</p>"
             '<div class="toolbar"><a class="btn" href="programs/own/my_program_starter.py" download>Download the starter file</a></div>'
             + code_block(PLAN.rstrip())
             + "<p>Tell your partner your idea first. Then type your plan after each <code>#</code>.</p>"
             + toggle("planex", "Show the plan for the fish tank", "Hide the plan", code_block(FISH_PLAN.rstrip()))
             + choose("p1", "Your plan says that each balloon has a color, but no line of your program uses the color. What should you do?",
                      "Use the color in the line that draws the balloon, or take it out of the plan.",
                      [("Leave it. More numbers make a better program.", "A number that nothing uses does not change the program. It only makes it harder to read."),
                       ("Put the colors in a second list.", "Two lists that must stay level are easy to break, and the color would still not be used.")],
                      "Everything in the plan should have a job in the program.")
             + "<h3>Cut your program into jobs</h3><p>Say your own six jobs to your partner, in order. After each one, say what you will look at to know that it works.</p>"
             + think("p2", "Is every job small enough?", "A job is small enough if you can check it by running the program one time. “Make the game” is too big. “Bring the rain back to the top” is small enough.", "Show how to tell")
             + "</section>")

    # ------------------------------------------------ part 3
    thing = A("<code>Thing</code>, <code>thing</code> and <code>things</code>", "<code>thing</code> and <code>things</code>")
    steps = [
        ("Make it look like your idea", "Run the starter file. You will see 20 orange circles that do not move. Change <code>THING_COUNT</code>, the two colors, the sizes, and the title in <code>set_caption</code>. "
         f"If you like, change the words {thing} to the name of your thing. Change them everywhere, or the program stops with a NameError.",
         "The window has the right number of things, in your colors.",
         choose("c1", "You move the line that draws the circles above <code>screen.fill(BG)</code>. What do you see?", "Only the background.",
                [("The circles, on top of the background.", "Something drawn later covers something drawn earlier, and here the background is drawn later."), ("An error.", "Python can run the lines in either order, so there is no error.")],
                "The fill covers the whole window, so anything drawn before it disappears.")),
        ("Give each thing a speed", A("Each object needs a speed of its own. A new attribute goes in <code>__init__</code>.", "Each thing needs a speed of its own. It becomes the fourth number in the small list."),
         "The program runs without an error, and it looks the same as before. The things move in the next step.",
         A(choose("c2", "How many times does the line <code>self.speed = random.randint(1, 5)</code> run if there are 20 things?", "20 times.",
                  [("1 time.", "Then all the things would have the same speed."), ("60 times a second.", "<code>__init__</code> does not run on every frame. It runs when an object is made.")],
                  "<code>__init__</code> runs once for each new object, so each one gets its own speed."),
           choose("c2", "One thing is now <code>[x, y, size, speed]</code>. What is <code>thing[2]</code>?", "The size.",
                  [("The y.", "The <code>y</code> is <code>thing[1]</code>, because we count from 0."), ("The speed.", "The speed is <code>thing[3]</code>, because we count from 0.")],
                  "We count from 0, so 2 is the third number. That is why the program says <code>SIZE = 2</code>."))),
        ("Make them move", "The starter file adds 0, so nothing moves. Add the speed instead. To move things up or down, change the <code>y</code> in place of the <code>x</code>. In pygame, a bigger <code>y</code> is lower in the window.",
         "The things move, and some are faster than others.",
         choose("c3", "Your things should fall like rain. What do you add the speed to?", "The y.",
                [("The x.", "Adding to the <code>x</code> moves a thing to the right."), ("The size.", "Adding to the size makes a thing grow.")], "The top of the window is 0 and <code>y</code> gets bigger going down, so adding to <code>y</code> makes a thing fall.")),
        ("Decide what happens at the edge", "Now the things leave and do not come back. This check brings them back on the left. If your things leave by another edge, check that edge. They could also turn around.",
         "Wait one minute. The window still has all its things.",
         choose("c4", "Your rain falls out of the bottom of the window. Which check brings it back to the top?", "if y is more than HEIGHT, set y to 0",
                [("if x is more than WIDTH, set x to 0", "Rain does not move across, so its <code>x</code> never passes <code>WIDTH</code>."), ("if y is less than 0, set y to HEIGHT", "That is the top edge. Falling rain never gets above it.")],
                "The rain leaves where <code>y</code> is more than <code>HEIGHT</code>, and the top of the window is 0.")),
        ("Add the one thing you move", A("The player is a class too. Its <code>step</code> method needs to know which keys are held down, so the program sends <code>keys</code> to it.", "The player is one small list. Four checks look at the arrow keys on every frame."),
         "Hold down each arrow key, one at a time. The player goes the right way four times.",
         choose("c5", "You hold the up arrow key, and the player goes down. What is wrong?", "The up check adds the speed. It should subtract it.",
                [("The speed is too big.", "A smaller speed still goes the wrong way."), ("The player is drawn too late.", "The order of drawing changes what is on top, not which way things move.")],
                "In pygame <code>y</code> gets smaller going up, so the up arrow key has to subtract.")),
        ("Decide what happens when they touch", "Two circles touch when the distance between their centers is less than their two radii added together. After a touch, the thing goes back to the left, out of the window. The score prints in the terminal.",
         "Touch one thing. The score goes up by exactly 1.",
         choose("c6", "You take out the last line, which sets the <code>x</code> to -100. You touch one thing, and the score jumps by 20 or more. Why?", "The two are still touching on the next frame, and the next.",
                [("The score starts at 20.", "The score starts at 0."), ("There are 20 things, and all of them count.", "The check looks at each thing by itself, and only one is touching.")],
                "The check runs on every frame, about 60 times a second. Moving the thing away makes one touch count once.")),
    ]
    out = ""
    for n, (name, say, check, q) in enumerate(steps, 1):
        lines = ""
        if n > 1:
            lines = toggle(f"s{n}", "Show the lines for this step", "Hide the lines", changes(n, advanced))
        out += (f"<h3>Step {n}. {name}</h3><p>{say}</p>" + lines + f'<p style="margin-top:14px"><b>Run it and check.</b> {check}</p>' + q)
    files = ul([f'<a href="programs/own/step_{n}.py" download>step_{n}.py</a>' for n in range(1, 7)])
    b.append('<section class="chunk"><h2>Part 3. Build it in six steps</h2><p>The lines below are for the starter file. Change them to fit your plan. '
             "If your plan changes while you build, change the comments at the top too.</p>" + out
             + "<h3>If you get lost</h3><p>These files hold the starter program after each step.</p>" + files + "</section>")

    # ------------------------------------------------ test with a partner
    if advanced:
        b.append('<section class="chunk"><h2>Part 4. Test it with a partner</h2>'
                 "<p>You know how your program should be used, so you will not try the strange things. A partner will. Trade computers and follow these rules:</p>"
                 + ul(["The tester gets the arrow keys and no explanation.", "The programmer watches and does not help.",
                       "The tester says out loud what they are trying to do.", "The tester also tries to break it: hold a key for ten seconds, press two keys together, do nothing for a minute."], "ol")
                 + "<p>Then the tester answers three questions:</p>"
                 + ul(["What did you think you had to do?", "What surprised you?", "What is one thing you would change?"], "ol")
                 + "<h3>Decide what to change</h3><p>You do not have to do everything the tester says. Pick one thing, change it, and test it again. Then write it down as a comment under your plan: what the tester saw, and what you changed.</p>"
                 + think("t1", "In the fish tank, the tester held the left arrow key for ten seconds. What do you think happened?",
                         "The diver left the window and could not be seen. The programmer had never held the key that long. Here is the comment they wrote:</p>" + code_block(FISH_CHANGES.rstrip()) + "<p>And here is one of the four checks they added to the diver's <code>step</code> method:</p>"
                         + code_block("        if self.x < 0:\n            self.x = 0") + "<p>The fish tank you can download has all four.")
                 + choose("t2", "Your tester says, “I didn't know I could move.” What is the best change?", "Print the instructions when the program starts.",
                          [("Tell the next tester before they start.", "That helps one tester. The next person who runs the program still will not know."), ("Change nothing, because the keys work.", "The keys work, but a person who does not know about them cannot use them.")],
                          "The program should tell every person who runs it. One <code>print</code> line above the <code>while</code> loop does that.")
                 + "</section>")

    # ------------------------------------------------ explain
    example = [
        ("What did you decide, and what else could you have decided?", "“When a fish reaches the edge, it comes back on the left. It could have turned around. I chose this because the fish look like a line of new fish, and it needs only one check.”"),
        ("What went wrong, and how did you find the mistake?", "“One hello added 30 to the count. I read the lines under the touch check and saw that nothing moved the fish away, so it was still touching on the next frame.”"),
        ("Which lines are you using from a story?", "“The key checks are from " + A("Pinball with objects", "Snowfall") + ", and the distance is from Pinball. I changed the names.”"),
        ("What would you add next?", "“A shark that takes away a hello.”"),
    ]
    if advanced:
        example[1] = ("What did your tester find, and what did you change?", "“The diver could leave the window. I added a check for each edge. I did not add sound, which the tester also wanted, because the edges mattered more.”")
    b.append(f'<section class="chunk"><h2>Part {A(5, 4)}. Explain your program</h2><p>Run your program for the class and answer these four questions out loud. Each button shows what the person who made the fish tank could say.</p>'
             + "".join(think(f"e{i}", f"{i}. {q}", a, "Show an example") for i, (q, a) in enumerate(example, 1))
             + "<p>If you used lines from a story or from another person, say so. A comment is a good place for it: <code># The distance function is from Pinball.</code></p></section>")
    return "".join(b)
