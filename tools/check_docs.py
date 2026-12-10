"""Offline public-document checks; external HTTP and Gitleaks are separate."""
from pathlib import Path
from urllib.parse import unquote
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def files():
    raw = subprocess.check_output(["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"], cwd=ROOT)
    return sorted({ROOT / p.decode() for p in raw.split(b"\0") if p and (ROOT / p.decode()).is_file()})


def anchors(path):
    result, seen = set(re.findall(r'\bid=["\']([^"\']+)["\']', path.read_text())), {}
    for line in path.read_text().splitlines():
        if re.match(r"^#{1,6} ", line):
            value = re.sub(r"[^\w -]", "", re.sub(r"^#{1,6} +", "", line).lower()).replace(" ", "-")
            count = seen.get(value, 0)
            seen[value] = count + 1
            result.add(value if count == 0 else f"{value}-{count}")
    return result


def check():
    errors, count = [], 0
    for path in files():
        if path.suffix not in {".md", ".svg", ".py", ".mjs", ".json", ".yml", ".yaml"}:
            continue
        content = path.read_text()
        relative = path.relative_to(ROOT)
        count += 1
        for pattern in [r"/" + r"Users/[^\s]+", r"/" + r"home/[^\s]+",
                        r"https?://" + r"(?:10\.|192\.168\.|172\.(?:1[6-9]|2\d|3[01])\.)",
                        r"-----BEGIN " + r"(?:RSA |EC |OPENSSH )?PRIVATE KEY-----"]:
            if re.search(pattern, content):
                errors.append(f"Disclosure indicator: {relative}")
        if path.suffix == ".md":
            if len(re.findall(r"^```", content, re.M)) % 2:
                errors.append(f"Unclosed Markdown fence: {relative}")
            links = re.findall(r"!?\[[^\]]*\]\(([^\s)]+)\)", content)
            links += re.findall(r'(?:src|srcset|href)="([^\"]+)"', content)
            for link in links:
                if re.match(r"^(?:https?://|mailto:)", link):
                    continue
                target, _, fragment = unquote(link).partition("#")
                destination = (path.parent / target).resolve() if target else path
                if not destination.is_relative_to(ROOT) or not destination.exists():
                    errors.append(f"Broken/escaping link: {relative} -> {link}")
                elif fragment and destination.suffix == ".md" and fragment not in anchors(destination):
                    errors.append(f"Broken anchor: {relative} -> {link}")
        if path.suffix == ".svg":
            try:
                document = ET.fromstring(content)
                if not document.tag.endswith("svg") or "viewBox" not in document.attrib:
                    errors.append(f"Invalid SVG: {relative}")
                for element in document.iter():
                    if element.tag.split("}")[-1] in {"script", "foreignObject"}:
                        errors.append(f"Active SVG content: {relative}")
                    for name, value in element.attrib.items():
                        if name.lower().startswith("on") or (name.endswith("href") and not value.startswith("#")):
                            errors.append(f"Active/external SVG reference: {relative}")
            except ET.ParseError:
                errors.append(f"Unparseable SVG: {relative}")
    return count, errors


if __name__ == "__main__":
    count, errors = check()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        sys.exit(1)
    print(f"PASS: {count} public text/diagram files; local links, anchors, fences and disclosure/SVG checks")
