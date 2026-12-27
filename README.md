# python-stories-beginner-2027

Twelve Python stories for beginners in grades 5 to 8. Each story builds one program a step at a
time. Every step fixes a problem and leads to the next one. Mini lessons follow every story except Pet.
At the end, students plan and build a program of their own.

## The website

https://silvermanjonathan.github.io/python-stories-beginner-2027/beginner_stories_hub.html

There is no `index.html`, so the bare site address shows nothing. Use the link above.
The stories go in order, because each one uses ideas from the ones before it.

## What is here

| Place | What it holds |
|---|---|
| `beginner_stories_hub.html` | Course home. |
| `step_*.html` | One page for each story: what to teach first, the story, the new ideas, the program, and changes to try. |
| `make_your_own.html` | A page where students plan, build and explain a program of their own. |
| `stories/` | The stories that stop at each question and wait for an answer. The mini lessons open from their own link on the story's page. They have no sound. |
| `videos/` | The same stories as videos, with a voice that reads the words. The mini lessons are not in them. |
| `programs/` | Each finished program, the program after each step, and a starter file with blanks to fill in during the video. `broken.py` is the program with one mistake to find. `own/` has the starter file for students' own programs. |
| `build/` | What writes the pages. |

## Changing the pages

The words are in `build/beginner.py`, and those of the "Make your own program" page are in `build/own.py`. Change them there, not in the `.html` files, then run:

```
python3 build/build.py
python3 build/validate.py
```

The blanks and the step sentences of the starter files are in `build/starters.py`. `build.py` makes each starter file from them and the step files.

`validate.py` needs pygame. It checks every link, runs every finished program, and runs every change on the
"Change the program" lists. It also fills in every starter file and checks that it matches the step files after every step.
The build also writes the `broken.py` files and `programs/own/`, so do not edit those by hand.
