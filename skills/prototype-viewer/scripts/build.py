#!/usr/bin/env python3
"""Put a screens file into the prototype shell and check it.

    python3 build.py screens.html -o prototype.html

Local images (<img src="shot.png">, url(shot.png)) are inlined, so the result is one file.
Errors stop the build. Warnings do not.
"""
import argparse, base64, html, json, mimetypes, pathlib, re, sys

ap = argparse.ArgumentParser()
ap.add_argument("screens")
ap.add_argument("-o", "--out", default="prototype.html")
a = ap.parse_args()

src_path = pathlib.Path(a.screens)
src = src_path.read_text(encoding="utf-8")
shell = (pathlib.Path(__file__).resolve().parent.parent / "assets" / "shell.html").read_text(encoding="utf-8")
errors, warns = [], []

m = re.search(r'<script[^>]*id="config"[^>]*>(.*?)</script>', src, re.S)
if not m:
    sys.exit('error: no <script type="application/json" id="config">')
try:
    cfg = json.loads(m.group(1))
except ValueError as e:
    sys.exit(f"error: config is not valid JSON: {e}")
for k in ("id", "title"):
    if not cfg.get(k):
        errors.append(f'config needs "{k}"')

attr = lambda tag, k: (re.search(rf'\b{k}="([^"]*)"', tag) or [None, None])[1]
screens = [(attr(t, "data-screen"), t, body) for t, body in re.findall(r"(<template\b[^>]*>)(.*?)</template>", src, re.S)]
ids = [s[0] for s in screens]
if not screens:
    errors.append("no <template data-screen> blocks")
for i in {i for i in ids if ids.count(i) > 1}:
    errors.append(f"duplicate screen id: {i}")
if cfg.get("start") and cfg["start"] not in ids:
    errors.append(f'start screen "{cfg["start"]}" does not exist')
linked = {cfg.get("start") or (ids[0] if ids else None)}
for sid, tag, body in screens:
    if not attr(tag, "data-title"):
        warns.append(f"{sid}: no data-title")
    over = attr(tag, "data-over")
    if over and over not in ids:
        errors.append(f'{sid}: data-over="{over}" does not exist')
    for t in re.findall(r'data-go="([^"]*)"', body):
        linked.add(t)
        if t not in ids:
            errors.append(f'{sid}: data-go="{t}" does not exist')
    if len(re.findall(r'data-name="', body)) < 2:
        warns.append(f"{sid}: fewer than 2 data-name blocks, focus and comments will be vague")
linked |= set(re.findall(r"""\.go\(['"]([^'"]+)""", src))
for i in ids:
    if i not in linked:
        warns.append(f"{i}: nothing leads to this screen")

css = "".join(re.findall(r"<style[^>]*>(.*?)</style>", src, re.S))
if re.search(r"(^|[\s,}])(:root|html|body)\b[^;{}]*\{", css):
    warns.append("css uses :root, html or body, which do not match inside a screen. Use :host")
if "dark" in cfg.get("themes", []) and len(cfg["themes"]) > 1 and "data-theme" not in css:
    warns.append('themes lists dark, but the css has no :host([data-theme="dark"])')
if re.search(r'<img[^>]+src="https?:', src) or re.search(r"url\(['\"]?https?:", css):
    warns.append("remote images do not load in a published artifact. Download them next to the screens file")


def inline(ref):
    p = src_path.parent / ref
    if not p.is_file():
        errors.append(f"image not found: {ref}")
        return ref
    mime = mimetypes.guess_type(p.name)[0] or "image/png"
    return f"data:{mime};base64,{base64.b64encode(p.read_bytes()).decode()}"


skip = r"(?!data:|https?:|#|var\()"
src = re.sub(rf'(<img[^>]*\ssrc=")({skip}[^"]+)"', lambda m: f'{m[1]}{inline(m[2])}"', src)
src = re.sub(rf"url\((['\"]?)({skip}[^)'\"]+)\1\)", lambda m: f"url({inline(m[2])})", src)
src = re.sub(r"<style\b", '<style data-screens media="not all"', src, count=1)

for w in warns:
    print("warning:", w)
if errors:
    sys.exit("\n".join("error: " + e for e in errors))
out = shell.replace("{{TITLE}}", html.escape(cfg["title"]))
out = out.replace("{{DESCRIPTION}}", html.escape(cfg.get("description") or f'Clickable prototype "{cfg["title"]}" with a flow map, device mockups, block focus and comments.'))
frames = pathlib.Path(__file__).resolve().parent.parent / "assets" / "frames"
sizes = json.loads((frames / "frames.json").read_text())
pics = "\n".join(f".f-{k}{{background-image:url(data:image/webp;base64,{base64.b64encode((frames / (k + '.webp')).read_bytes()).decode()})}}" for k in sizes)
out = out.replace("/*FRAMES*/", pics).replace("{{FRAMES}}", json.dumps(sizes))
out = out.replace("<!--SCREENS-->", src)
pathlib.Path(a.out).write_text(out, encoding="utf-8")
print(f"{a.out}: {len(ids)} screens, {len(out) // 1024} KB")
