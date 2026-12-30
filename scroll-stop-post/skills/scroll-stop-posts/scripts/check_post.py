#!/usr/bin/env python3
"""Count and lint drafts for a free X account (280 per post) and for Threads.

Usage: python check_post.py {x|threads} FILE
FILE holds one post, or several separated by a line containing only ---
Exit code 1 means at least one post is over its limit.
"""
import re
import sys
import unicodedata

URL_RE = re.compile(
    r"https?://\S+|\b(?:[a-z0-9-]+\.)+(?:com|org|net|io|ai|dev|app)\b(?:/\S*)?",
    re.IGNORECASE,
)

PICT = ("[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\u231A\u231B"
        "\u23E9-\u23F3\u23F8-\u23FA]")
MOD = "(?:\uFE0F|[\U0001F3FB-\U0001F3FF])*"
EMOJI_RE = re.compile(
    "[\U0001F1E6-\U0001F1FF]{2}|[0-9#*]\uFE0F?\u20E3|"
    + PICT + MOD + "(?:\u200D" + PICT + MOD + ")*"
)

# Code point ranges that X counts as 1; everything else counts as 2.
X_LIGHT = ((0, 4351), (8192, 8205), (8208, 8223), (8242, 8247))

STOCK = [
    r"game[- ]chang", r"revolutioni[sz]", r"revolutionary", r"mind[- ]blow",
    r"let that sink in", r"you won'?t believe", r"in today'?s", r"fast[- ]paced",
    r"\bdelv", r"\bunlock", r"\bunleash", r"supercharg", r"harness the power",
    r"buckle up", r"here'?s the thing", r"the future is here",
    r"changed everything", r"(?:nobody|no one) is talking about", r"\bseamless",
    r"cutting[- ]edge", r"\bleverag",
]
BAIT = [
    r"like (?:and|&) (?:repost|retweet|share)", r"(?:repost|retweet|share|like) if",
    r"comment [\"']?\w+[\"']? (?:below|to get|and i)", r"follow (?:me )?for more",
    r"tag (?:a friend|someone)", r"(?:bookmark|save) this",
    r"\bthoughts\?\s*$", r"\bagree\?\s*$",
]


def x_length(text):
    urls = URL_RE.findall(text)
    text = URL_RE.sub("", text)
    emoji = EMOJI_RE.findall(text)
    text = EMOJI_RE.sub("", text)
    chars = sum(1 if any(a <= ord(c) <= b for a, b in X_LIGHT) else 2 for c in text)
    return 23 * len(urls) + 2 * len(emoji) + chars


def threads_length(text):
    emoji = EMOJI_RE.findall(text)
    return len(EMOJI_RE.sub("", text)) + sum(len(e.encode("utf-8")) for e in emoji)


def warnings_for(platform, text, index):
    found = []
    low = text.lower().replace("\u2019", "'")
    for pattern in STOCK:
        match = re.search(pattern, low)
        if match:
            found.append(f"stock or hype phrase: '{match.group(0)}'")
    for pattern in BAIT:
        match = re.search(pattern, low)
        if match:
            found.append(f"engagement bait or generic ending: '{match.group(0).strip()}'")
    tags = re.findall(r"(?<!\w)#[A-Za-z]\w*", text)
    if tags:
        found.append(f"hashtags in the text: {' '.join(tags)}")
    links = URL_RE.findall(text)
    if index == 0 and links:
        found.append("link in the first post; move it to the last post or a reply")
    if platform == "threads" and len(links) > 5:
        found.append("more than 5 links; Threads rejects the post")
    lines = [ln for ln in text.splitlines() if ln.strip()]
    if index == 0 and lines and len(lines[0]) > 100:
        found.append(f"first line is {len(lines[0])} characters; make sure it reads at a glance")
    if any(len(ln) > 140 for ln in lines):
        found.append("a line is over 140 characters; it may hold two ideas")
    return found


def main():
    args = sys.argv[1:]
    if len(args) != 2 or args[0] not in ("x", "threads"):
        sys.exit(__doc__)
    platform, path = args
    limit = 500 if platform == "threads" else 280
    with open(path, encoding="utf-8") as handle:
        raw = unicodedata.normalize("NFC", handle.read())
    posts = [p.strip() for p in re.split(r"(?m)^---\s*$", raw) if p.strip()]
    if not posts:
        sys.exit("No post text found.")
    measure = x_length if platform == "x" else threads_length
    over = False
    for i, post in enumerate(posts):
        size = measure(post)
        status = "OK" if size <= limit else f"OVER by {size - limit}"
        over = over or size > limit
        print(f"post {i + 1}/{len(posts)}: {size}/{limit} {status}")
        for warning in warnings_for(platform, post, i):
            print(f"  warn: {warning}")
    if platform == "x" and len(posts) > 7:
        print("warn: thread is longer than 7 posts")
    sys.exit(1 if over else 0)


if __name__ == "__main__":
    main()
