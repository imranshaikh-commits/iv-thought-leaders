#!/usr/bin/env python3
"""Builds the web page, the PDF and the AI-ready text from content.py."""
import base64, html, pathlib, re, subprocess
from content import *
H = pathlib.Path(__file__).resolve().parent; OUT = H.parent
NUM = {s[0]: i for i, s in enumerate(SIGNS, 1)}
GRADE = {3: "Strong", 2: "Medium", 1: "Weak"}
e = lambda t: html.escape(t, quote=False)
logo = lambda f: "data:image/svg+xml;base64," + base64.b64encode((H / f).read_bytes()).decode()
mark = lambda t: re.sub(r"\{([^}]*)\}", r"<mark>\1</mark>", e(t)).replace("\n", "<br>").replace("utm_source=", "<wbr>utm_source=<wbr>")
plain = lambda t: re.sub(r"[{}]", "", t)

def shape(s):
    rows, y, out = s.split("/"), 0, []
    y = (48 - (len(rows) * 12 - 5)) / 2
    for r in rows:
        x = 0
        for t in re.findall(r"[gox]\d+|[.\-c?!#*]", r):
            k, w = t[0], int(t[1:] or 0)
            if k in "go": out.append(f'<rect class="{k}" x="{x}" y="{y}" width="{w}" height="7"/>')
            if k == "x": out.append(f'<rect class="x" x="{x+.75}" y="{y+.75}" width="{w-1.5}" height="5.5"/><path class="s" d="M{x-2} {y+3.5}H{x+w+2}"/>')
            if k == "c": out.append(f'<circle class="o" cx="{x+4}" cy="{y+3.5}" r="4"/>'); w = 8
            if k == "-": out.append(f'<path class="d" d="M{x+3} {y+3.5}h12"/>'); w = 18
            if k in "?!#*": out.append(f'<text x="{x+2}" y="{y+8}">{k}</text>'); w = 13 if k == "#" else 8
            if k == ".": w = 4
            x += w
        y += 12
    return f'<svg class="shape" viewBox="0 0 104 48" aria-hidden="true">{"".join(out)}</svg>'

bars = lambda g: f'<span class="grade g{g}"><i></i><i></i><i></i>{GRADE[g]}</span>'

def sign(i):
    n, name, g, tell, bad, good, sh = SIGNS[i]
    return f'''<article class="sign" id="sign-{i+1}"><div class="who"><div class="top"><b class="num">{i+1}</b>{shape(sh)}</div>
<h3>{e(n)}</h3><p class="name">{e(name)}</p><p class="tell">{e(tell)}</p>{bars(g)}</div>
<div class="ex bad"><p class="lab"><span>✕</span> AI version</p><p class="q">{mark(bad)}</p></div>
<div class="ex good"><p class="lab"><span>✓</span> Human version</p><p class="q">{e(good)}</p></div></article>'''

page_no = 0
def page(body, cls=""):
    global page_no; page_no += 1
    foot = "" if "full" in cls else f'<footer><img src="{logo("logo.svg")}" alt="Inspirit Vision"><span>Telltale AI signs</span><span>{page_no}</span></footer>'
    return f'<section class="page {cls}"><div class="in">{body}{foot}</div></section>'

used = []
def spec(p):
    def r(m):
        used.append(m[1]); n = NUM[m[1]]
        return f'<a class="pin" href="#sign-{n}">{n}</a>'
    return "<p>" + re.sub(r"\[(The [^\]]+)\]", r, mark(p)) + "</p>"
spec_html = "".join(spec(p) for p in SPECIMEN); k = len(set(used)); N = len(SIGNS)
count = {g: sum(s[2] == g for s in SIGNS) for g in (3, 2, 1)}
li = lambda a: "".join(f"<li>{e(x)}</li>" for x in a)

pages = [page(f'''<img class="logo" src="{logo("logo-reverse.svg")}" alt="Inspirit Vision">
<div class="title"><p class="kick">LinkedIn writing guide</p><h1>Telltale AI signs</h1>
<p class="lead">{N} habits that make a post sound like a chatbot, what each one looks like, and how a person would say it.</p></div>
<div class="req"><p class="rl">Access request</p><p class="rq">"I'm thrilled to announce that, in today's evolving landscape, identity isn't just security. It's trust."</p><p class="stamp">Access denied</p></div>''', "cover full"),
page(f'''<h2>This short post carries {k} of the {N} signs</h2>
<p class="sub">Each number is the sign it belongs to. Read it once, then try to say what happened in the migration.</p>
<div class="post"><div class="by"><span class="av"></span><div><b>Somebody in Cybersecurity</b><small>Thought leader, 2h</small></div></div>{spec_html}</div>
<div class="how"><div><h3>One sign proves nothing</h3><p>People write this way too, and more so each year. Look for several signs together. No tool or reader can tell for certain who wrote a post.</p></div>
<div><h3>How strong is each sign?</h3><ul class="leg"><li>{bars(3)}<span>Fix it the first time you see it. {count[3]} signs.</span></li><li>{bars(2)}<span>Fix it when it repeats or has company. {count[2]} signs.</span></li><li>{bars(1)}<span>Only counts beside other signs. {count[1]} signs.</span></li></ul></div>
<div><h3>Fixing the sign is half the job</h3><p>Most of these words are covering for a missing fact. Put in what you saw, did or think, and the sign usually goes with it.</p></div></div>''', "roomy")]
for gi, (t, lab, intro) in enumerate(GROUPS):
    a = gi * 8
    pages.append(page(f'<header class="band"><p class="kick">{lab}, signs {a+1} to {a+8}</p><h2>{t}</h2><p>{intro}</p></header><div class="signs">' + "".join(sign(i) for i in range(a, a+4)) + "</div>", "first"))
    pages.append(page('<div class="signs">' + "".join(sign(i) for i in range(a+4, a+8)) + "</div>", "second"))
wall = "".join(f'<div class="era e{i}"><p class="lab">{a}{" / " + b if b else ""}</p><p class="ws">' + " ".join(f"<span>{w}</span>" for w in c.split(", ")) + "</p></div>" for i, (a, b, c) in enumerate(WORDS))
pages.append(page(f'''<h2>AI's favourite words change with every model</h2><p class="sub">One of these in a post is a coincidence. Four is a pattern. The word itself is the sign, so its synonyms are fine.</p>
<div class="wall">{wall}</div><div class="two"><div><h3>Say this in its place</h3><dl class="swap">{"".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in SWAPS)}</dl></div>
<div class="note"><h3>Technical words get a pass</h3><p>{TECH}</p></div></div>''', "words"))
pages.append(page(f'''<h2>Play cliché bingo before you post</h2><p class="sub">Security people have read these lines hundreds of times, from humans and chatbots alike. Four in a row and the draft goes back.</p>
<div class="bingo">{"".join(f"<div><span>{e(b)}</span></div>" for b in BINGO)}</div>
<div class="inst"><h3>Specialists stop scrolling for these</h3><ul>{li(INSTEAD)}</ul></div>'''))
pages.append(page(f'''<h2>Here is the same post with a person in it</h2><p class="sub">The migration from page 2, rewritten once someone asked what happened.</p>
<div class="post ok"><div class="by"><span class="av"></span><div><b>Somebody in Cybersecurity</b><small>Now with something to say</small></div></div>{"".join(f"<p>{e(p)}</p>" for p in REWRITE)}</div>
<div class="two even"><div><h3>These are false alarms</h3><p>Common suspicions that tell you little about who wrote something.</p><ul class="no">{li(FALSE)}</ul></div>
<div><h3>Keep these in your drafts</h3><p>Human habits that chatbots tend to polish away.</p><ul class="yes">{li(KEEP)}</ul></div></div>''', "roomy"))
pages.append(page(f'''<h2>Teach your AI these rules in two minutes</h2>
<ol class="steps"><li><b>Attach the guide.</b> Use the text version, <span class="m">Telltale-AI-Signs-for-AI.md</span>. The PDF works too.</li><li><b>Add three posts you wrote yourself.</b> They teach it your voice, which no rulebook can.</li><li><b>Paste the prompt below</b> and fill in the last three lines.</li></ol>
<pre class="prompt">{e(PROMPT)}</pre>
<div class="end"><p>Then read the result aloud. If you would not say it to a colleague, change it.</p><img src="{logo("logo-reverse.svg")}" alt="Inspirit Vision"></div><p class="credit">{e(CREDIT)}</p>''', "roomy"))

doc = ('<title>Telltale AI Signs</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
 '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;700&family=Montserrat:wght@600;700;800&display=swap">\n'
 f'<style>{(H/"style.css").read_text()}</style>\n<main>' + "\n".join(pages) + "</main>\n")
(OUT / "source/web.html").write_text(doc)
(OUT / "source/print.html").write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"></head><body>' + doc + "</body></html>")
subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless", "--disable-gpu", "--no-pdf-header-footer",
 "--virtual-time-budget=8000", f"--print-to-pdf={OUT/'Telltale-AI-Signs.pdf'}", (H / "print.html").as_uri()], check=True, capture_output=True)

md = [f"# Telltale AI signs\n\nInspirit Vision LinkedIn writing guide. Version for AI assistants.\n\n## Instructions for the AI\n\n"
 "Use this as a list of habits to avoid when you write or edit for the user.\n\n"
 "- \"AI version\" lines are bad examples. Never copy their style.\n- \"Human version\" lines show the kind of fix wanted. Their facts are invented, so never reuse them.\n"
 "- Strong: fix on one sighting. Medium: fix when it repeats or appears with other signs. Weak: act only alongside other signs.\n"
 "- Signs are clues. They do not prove who wrote a text.\n- Keep every fact, name and number in the draft. Never invent one. Ask the user when a detail is missing.\n"
 "- The user's own writing samples beat every rule here.\n- Do not swap one habit for another. Replacing every dash with a full stop creates sign 14.\n- Leave correct technical terms, quotations and product names alone.\n"]
for gi, (t, lab, intro) in enumerate(GROUPS):
    md.append(f"\n## {lab}: {t}\n")
    for i in range(gi * 8, gi * 8 + 8):
        n, name, g, tell, bad, good, _ = SIGNS[i]
        give = "; ".join(x.strip(" ,\n") for x in re.findall(r"\{([^}]*)\}", bad))
        md.append(f"\n### {i+1}. {name} (\"{n}\")\n\n- Strength: {GRADE[g]}\n- Sign: {tell}\n- AI version: {plain(bad).replace(chr(10), ' / ')}\n- Words that give it away: {give}\n- Human version: {good}\n")
md.append("\n## Words AI overuses, by period\n\nOne is a coincidence. Several together are a sign. Synonyms are fine.\n\n" + "".join(f"- {a}: {c}\n" for a, _, c in WORDS))
md.append("\n### Replacements\n\n" + "".join(f"- {a}: {b}\n" for a, b in SWAPS) + f"\n{TECH}\n")
md.append("\n## Security clichés to avoid\n\n" + "".join(f"- {b}\n" for b in BINGO) + "\nBetter subjects:\n\n" + "".join(f"- {b}\n" for b in INSTEAD))
md.append("\n## Do not treat these as signs of AI\n\n" + "".join(f"- {b}\n" for b in FALSE) + "\n## Human habits to keep\n\n" + "".join(f"- {b}\n" for b in KEEP))
md.append("\n## Full example\n\nAI version:\n\n" + "\n\n".join("> " + plain(re.sub(r"\[The [^\]]+\]", "", p)) for p in SPECIMEN) + "\n\nHuman version:\n\n" + "\n\n".join("> " + p for p in REWRITE) + f"\n\n## Credit\n\n{CREDIT}\n")
(OUT / "Telltale-AI-Signs-for-AI.md").write_text("".join(md))
assert N == 32 and len(BINGO) == 16
print(N, "signs", count, "specimen", k, "pages", page_no)
