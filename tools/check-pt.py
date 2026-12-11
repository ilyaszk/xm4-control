import re
from pathlib import Path

html = Path("src/Xm4Control.App/Web/index.html").read_text(encoding="utf-8")
missing = []
for m in re.finditer(r"<[^>]+>", html):
    tag = m.group(0)
    if "data-en=" in tag and "data-pt=" not in tag:
        missing.append(tag[:160])
    for name in ["aria-label", "alt"]:
        if f'{name}="' in tag and f"data-en-{name}" in tag and f"data-pt-{name}" not in tag:
            missing.append("attr " + tag[:160])
print("missing", len(missing))
for x in missing:
    print(x)
