#!/usr/bin/env python3
"""List surface signs of AI writing in a LinkedIn draft read from stdin.

Usage: scan.py < draft.txt      Self-check: scan.py --test
"""
# ponytail: English regex only. It finds candidates; the skill judges meaning and context.
import re
import sys

WORDS = (
    r"additionally|moreover|furthermore|align(?:s|ed|ing)? with|boasts?|bolster(?:s|ed|ing)?|crucial|"
    r"deep dives?|delv(?:e|es|ed|ing)|emphasi[sz]ing|enduring|enhanc(?:e|es|ed|ing)|foster(?:s|ed|ing)?|"
    r"garner(?:s|ed|ing)?|highlight(?:s|ed|ing)|interplay|intricate|intricacies|landscape|"
    r"leverag(?:e|es|ed|ing)|meticulous(?:ly)?|multifaceted|pivotal|quietly|robust|seamless(?:ly)?|"
    r"showcas(?:e|es|ed|ing)|tapestry|testament|underscor(?:e|es|ed|ing)|universally|valuable|vibrant|"
    r"holistic|cutting-edge|game-?changer|groundbreaking|transformative|unlock(?:s|ed|ing)?|"
    r"empower(?:s|ed|ing)?|navigat(?:e|es|ed|ing)|realm|ever-evolving|"
    r"challenges?|clearer|dependable|echoed|matters|practical|prioriti[sz](?:e|es|ed|ing)|steady"
)
PATTERNS = [
    # "isn't X, it's Y", "wasn't just X. It was Y", "aren't X — they're Y"
    ("Not X but Y", r"(?:\b(?:is|are|was|were) not|\b(?:is|are|was|were)n['’]t|['’](?:s|re) not)\b[^.!?\n]*?(?:\s*[,;:—–]\s*|\s+-+\s+|[.!?]\s+)(?:it|this|that|they|we)(?:['’]s|['’]re| is| are| was| were)\b[^.!?\n]*"),
    ("Not X but Y", r"(?:\bnot|n['’]t) (?:just|only|merely|simply)\b[^.!?\n]*(?:,|;|—|–|\bbut\b)[^.!?\n]*"),
    ("Not X but Y", r"\bnot (?:a|an|the|because|about)\b[^.!?\n,]*,? but\b[^.!?\n]*"),
    ("Y rather than X", r"\brather than\b[^.!?\n]*"),
    ("No X, no Y, just Z", r"\bno [^.,!?\n]+[.,]\s*no [^.,!?\n]+[.,]\s*(?:just|only)\b[^.!?\n]*"),
    ("Rule of three (check)", r"\b[\w'’-]+(?: [\w'’-]+){0,2}, [\w'’-]+(?: [\w'’-]+){0,2},? and [\w'’-]+"),
    ("Shallow -ing ending", r", (?:\w+ )?(?:highlight|underscor|emphasi[sz]|ensur|reflect|symboli[sz]|contribut|foster|cultivat|enhanc|showcas|enabl|empower|driv|reinforc)ing\b[^.!?\n]*"),
    ("Avoiding is/has", r"\b(?:serv|stand|act|function|operat)(?:e?s|ed)? as\b|\brepresents? an?\b"),
    ("Inflated importance", r"\b(?:key|major) turning point|\bmark(?:s|ed|ing) a\b|\bsetting the stage|\bevolving (?:\w+ )?landscape|\bnow more than ever|\bin today['’]s\b[^.,!?\n]*"),
    ("Vague authority", r"\b(?:experts|studies|research|reports|analysts|observers|many leaders) (?:say|show|shows|argue|agree|suggest|suggests|believe|indicate)\b"),
    ("Staged reveal", r"\b(?:here['’]s (?:the thing|what|why|the truth)|let that sink in|read that again|let['’]s (?:dive|unpack|break)|the (?:result|truth|reality|lesson|takeaway)\s*[?:])"),
    ("Template announcement", r"\b(?:thrilled|excited|delighted|proud|humbled|honou?red)\b[^.!?\n]{0,25}\b(?:to (?:announce|share)|and (?:humbled|honou?red))"),
    ("Summary or bright-future ending", r"\b(?:in conclusion|in summary|ultimately|the future (?:is|looks) bright|exciting times)\b|^overall,"),
    ("Reflexive hedge", r"\bit(?:['’]s| is) (?:important|worth|crucial) (?:to note|noting|to remember)"),
    ("Engagement bait", r"\b(?:thoughts|agree|sound familiar)\?|\btag someone|\bcomment (?:yes|below)|\bdrop a\b"),
    ("Chatbot leftover", r"\b(?:i hope this helps|here(?:['’]s| is) (?:a|your) (?:\w+ )?(?:linkedin )?(?:post|draft|version)|would you like me to)\b|^(?:certainly|of course|sure)!|\[(?:your|insert|company|name)[^\]]*\]|utm_source=(?:chatgpt|openai|copilot)[\w.]*"),
    ("Markdown left in text", r"\*\*[^*\n]+\*\*|^#{1,6} "),
    ("Em or en dash", r"\S*\s*(?:—|(?<!\d)–|\s--\s)\s*\S*"),
    ("AI word", r"\b(?:" + WORDS + r")\b"),
    ("Symbol at start of line", r"^\s*[←-⇿☀-➿\U0001F300-\U0001FAFF][^\n]{0,40}"),
    ("Curly quotes", r"[“”]"),
]


def scan(text):
    hits = []
    for name, pattern in PATTERNS:
        for m in re.finditer(pattern, text, re.I | re.M):
            hits.append((text.count("\n", 0, m.start()) + 1, name, " ".join(m.group().split())))
    return hits


def rhythm(text):
    lines = [l for l in text.splitlines() if l.strip() and not re.fullmatch(r"(?:\s*#\w+)+\s*", l)]
    sentences = [s for l in lines for s in re.split(r"(?<=[.!?])\s+", l) if re.search(r"\w", s)]
    return [len(s.split()) for s in sentences], len(lines), len(text.split())


def main():
    sys.stdin.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    text = sys.stdin.read()
    if not text.strip():
        sys.exit("No draft received on stdin.")
    hits = scan(text)
    for line, name, quote in hits:
        print(f"line {line}: {name}: {quote}")
    print(f"\n{len(hits)} candidate signs. Judge each in context.")
    lengths, lines, words = rhythm(text)
    print(f"{words} words, {lines} text lines. Sentence lengths: {lengths}")
    if len(lengths) >= 5:
        mid = sum(8 <= n <= 20 for n in lengths)
        print(f"{mid} of {len(lengths)} sentences are 8 to 20 words." + (" Even rhythm: check." if mid / len(lengths) > 0.8 else ""))
    tags = re.findall(r"(?<!\w)#[A-Za-z]\w*", text)
    print(f"Hashtags: {len(tags)}")


def test():
    bad = {
        "It's not just a tool, it's a strategy.": "Not X but Y",
        "This isn’t about passwords. It’s about trust.": "Not X but Y",
        "Security is not a product but a habit.": "Not X but Y",
        "It wasn't just about technology. It was about trust.": "Not X but Y",
        "Access reviews aren't a checkbox — they're an enabler.": "Not X but Y",
        "We not only moved the apps but also the users.": "Not X but Y",
        "No passwords. No friction. Just access.": "No X, no Y, just Z",
        "We moved the bank — finally.": "Em or en dash",
        "It is secure, scalable, and fast.": "Rule of three (check)",
        "We shipped it, highlighting our focus.": "Shallow -ing ending",
        "Identity serves as the base.": "Avoiding is/has",
        "Experts agree on this.": "Vague authority",
        "Here's the thing: it broke.": "Staged reveal",
        "I am thrilled to announce a deal.": "Template announcement",
        "We delve into IGA.": "AI word",
        "🚀 Faster logins": "Symbol at start of line",
        "**Bold** claim": "Markdown left in text",
        "See https://x.com/?utm_source=chatgpt.com": "Chatbot leftover",
    }
    for text, want in bad.items():
        assert want in [h[1] for h in scan(text)], (text, want, scan(text))
    good = "We moved 40 apps to Okta in 2019–2020. Two broke on the first night. I was the one on call, and I still remember the login page."
    assert scan(good) == [], scan(good)
    assert scan("The server was not patched. We found out on Friday.") == []
    assert rhythm("One two. Three!\n#iam #okta")[0] == [2, 1]
    print("ok")


if __name__ == "__main__":
    test() if sys.argv[1:] == ["--test"] else main()
