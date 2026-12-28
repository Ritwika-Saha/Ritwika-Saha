import os, re

user = os.environ["GB_USER"]
if not re.fullmatch(r"[A-Za-z0-9-]{1,39}", user):
    raise SystemExit(0)

start, end = "<!-- GUESTBOOK:START -->", "<!-- GUESTBOOK:END -->"
text = open("README.md", encoding="utf-8").read()
head, rest = text.split(start, 1)
body, tail = rest.split(end, 1)
names = re.findall(r"\[@([A-Za-z0-9-]+)\]", body)
names = [user] + [n for n in names if n != user]
line = " · ".join(f"[@{n}](https://github.com/{n})" for n in names[:30])
open("README.md", "w", encoding="utf-8").write(f"{head}{start}\n\n{line}\n\n{end}{tail}")
