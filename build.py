#!/usr/bin/env python3
"""Assemble the offline deck using only Python's standard library.

Edit slides/<folder>/slide.html, styles.css and script.md, then run:
    python build.py
    python build.py --check
    python build.py --dist
"""

import argparse
import html
import json
import posixpath
import re
import shutil
import sys
from html.parser import HTMLParser
from pathlib import Path
from textwrap import indent
from urllib.parse import urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parent
SLIDES = ROOT / "slides"
SHARED = ROOT / "shared"
TOKEN = re.compile(r"\{\{([a-z_]+(?::[a-z-]+)?)\}\}")


def read(path):
    return path.read_text(encoding="utf-8")


def render(template, values, source):
    """Replace explicit placeholders; fail on typos instead of shipping them."""
    def replace(match):
        key = match.group(1)
        if key not in values:
            raise ValueError(f"{source}: unknown placeholder {match.group(0)}")
        return values[key]

    return TOKEN.sub(replace, template)


def speaker_notes(script, source):
    match = re.search(
        r"^### Speaker Script\s*\n([\s\S]*?)(?=^### |\Z)",
        script,
        flags=re.MULTILINE,
    )
    if not match or not match.group(1).strip():
        raise ValueError(f"{source}: missing Speaker Script")
    paragraphs = re.split(r"\n\s*\n", match.group(1).strip())
    return "\n".join(f"  <p>{html.escape(p.strip())}</p>" for p in paragraphs)


def markdown_for_root(markdown, source):
    """Keep local links valid in the generated, combined script.md."""
    source_dir = source.parent.relative_to(ROOT).as_posix()

    def replace(match):
        url = urlsplit(match.group(1))
        if url.scheme or url.netloc or not url.path or url.path.startswith("/"):
            return match.group(0)
        path = posixpath.normpath(f"{source_dir}/{url.path}")
        return "](" + urlunsplit(("", "", path, url.query, url.fragment)) + ")"

    return re.sub(r"\]\(([^\s)]+)\)", replace, markdown)


class SlideMarkup(HTMLParser):
    """Read the few structural fields needed by the assembler."""

    def __init__(self, markup):
        super().__init__()
        self.sections = []
        self.ids = []
        self.classes = []
        self.feed(markup)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        self.classes.extend(attrs.get("class", "").split())
        if tag == "section":
            self.sections.append(attrs)

    handle_startendtag = handle_starttag


def assemble():
    order = json.loads(read(SLIDES / "manifest.json"))
    if not isinstance(order, list) or not order or len(set(order)) != len(order):
        raise ValueError("slides/manifest.json must be a nonempty list of unique folders")

    fragments = []
    stylesheets = []
    scripts = []
    total_duration = 0

    for number, folder in enumerate(order, 1):
        if not isinstance(folder, str) or not re.fullmatch(r"[0-9]{2}-[a-z0-9-]+", folder):
            raise ValueError(f"Invalid slide folder: {folder!r}")
        directory = SLIDES / folder
        source = directory / "slide.html"
        script_source = directory / "script.md"
        markup = read(source).strip()
        script = read(script_source).strip()
        css = directory / "styles.css"
        read(css)  # Require a local styling file, including for slides with no overrides.

        parsed = SlideMarkup(markup)
        if len(parsed.sections) != 1 or "deck-slide" not in parsed.sections[0].get("class", "").split():
            raise ValueError(f"{source}: expected exactly one section.deck-slide")
        slide_id = parsed.sections[0].get("id")
        if not slide_id:
            raise ValueError(f"{source}: the slide needs a stable id")
        duration = int(parsed.sections[0].get("data-duration", 0))
        if duration < 0 or (duration == 0 and parsed.sections[0].get("data-cover") != "true"):
            raise ValueError(f"{source}: use positive seconds, or zero for the opening cover")
        total_duration += duration
        for placeholder in ("speaker_notes", "slide_number", "slide_count"):
            if markup.count("{{" + placeholder + "}}") != 1:
                raise ValueError(f"{source}: expected one {{{{{placeholder}}}}} placeholder")

        notes_language = parsed.sections[0].get("data-notes-lang", "vi")
        if notes_language not in ("en", "vi"):
            raise ValueError(f"{source}: unsupported notes language")
        values = {
            "speaker_notes": '<aside class="notes" lang="' + notes_language + '">\n' + speaker_notes(script, script_source) + '\n</aside>',
            "slide_number": f"{number:02}",
            "slide_count": f"{len(order):02}",
        }

        # Reveal stages and reading cues stay beside each slide, without runtime fetch.
        cue_source = directory / "animation.json"
        cues = json.loads(read(cue_source))
        stages = sorted({int(value) for value in re.findall(r'data-fragment-index="(\d+)"', markup)})
        if stages != list(range(len(stages))):
            raise ValueError(f"{source}: fragment indices must be consecutive from zero")
        if len(cues) != len(stages) + 1:
            raise ValueError(f"{cue_source}: expected one initial cue and one cue per reveal")
        paragraph_count = speaker_notes(script, script_source).count("<p>")
        for cue in cues:
            if not cue.get("cue") or not cue.get("paragraphs"):
                raise ValueError(f"{cue_source}: each stage needs a reading cue and paragraphs")
            if any(not 1 <= p <= paragraph_count for p in cue["paragraphs"]):
                raise ValueError(f"{cue_source}: paragraph index outside Speaker Script")
        encoded_cues = json.dumps(cues, ensure_ascii=False).replace("<", "\\u003c")
        markup = markup.replace("{{speaker_notes}}", '<script type="application/json" class="animation-cues">'
                                + encoded_cues + '</script>\n  {{speaker_notes}}')

        # Only slide 07 currently has measured chart paths. Keep its data with that slide.
        data_source = directory / "data" / "cost-fig2-memory.json"
        if data_source.exists():
            data = json.loads(read(data_source))
            for curve in data["curves"]:
                values["curve:" + curve["css_class"]] = html.escape(curve["svg_path"], quote=True)

        fragments.append(render(markup, values, source))
        stylesheets.append(f'  <link rel="stylesheet" href="slides/{folder}/styles.css">')
        # Per-slide source keeps a simple title; the combined view receives the display order.
        script = re.sub(r"^# .*", f"## Slide {number:02} — " + script.splitlines()[0][2:], script, count=1)
        scripts.append(markdown_for_root(script, script_source))

    template = read(SHARED / "layout.html")
    page = render(template, {
        "svg_defs": read(SHARED / "svg-defs.svg").strip(),
        "slides": indent("\n\n".join(fragments), "          "),
        "slide_stylesheets": "\n".join(stylesheets),
    }, SHARED / "layout.html")

    ids = SlideMarkup(page).ids
    duplicates = sorted({item for item in ids if ids.count(item) > 1})
    if duplicates:
        raise ValueError(f"Duplicate HTML/SVG ids: {', '.join(duplicates)}")

    combined_script = (
        "<!-- Generated by build.py. Edit slides/<folder>/script.md. -->\n\n"
        + markdown_for_root(read(SHARED / "script-intro.md").strip(), SHARED / "script-intro.md")
        + "\n\n" + "\n\n".join(scripts)
        + "\n\n" + markdown_for_root(read(SHARED / "references.md").strip(), SHARED / "references.md")
        + "\n"
    )
    return {ROOT / "index.html": page, ROOT / "script.md": combined_script}, len(order), total_duration


def export_static():
    """Copy the presentation's runtime files into the publish directory."""
    destination = ROOT / "dist"
    # Never follow a redirected output folder when cleaning a previous build.
    if destination.is_symlink() or destination.resolve() != destination:
        raise ValueError("dist must be a regular directory inside the project")
    if destination.exists():
        shutil.rmtree(destination)
    destination.mkdir()

    for filename in ("index.html", "styles.css", "presentation.js", "part3-scenes.js"):
        shutil.copy2(ROOT / filename, destination / filename)
    for folder in ("assets", "vendor"):
        shutil.copytree(ROOT / folder, destination / folder)

    # Keep relative stylesheet/image URLs intact without publishing slide sources.
    for source in sorted(SLIDES.rglob("*")):
        relative = source.relative_to(SLIDES)
        if source.is_file() and (source.suffix == ".css" or "assets" in relative.parts):
            target = destination / "slides" / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)

    count = sum(path.is_file() for path in destination.rglob("*"))
    print(f"Static site ready: dist/ ({count} files). Publish directory: dist")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Check generated files without writing them")
    mode.add_argument("--dist", action="store_true", help="Build the deck and export a static site to dist/")
    args = parser.parse_args()
    try:
        outputs, count, duration = assemble()
        stale = [p for p, content in outputs.items() if not p.exists() or read(p) != content]
        if args.check:
            if stale:
                print("Out of date: " + ", ".join(p.name for p in stale) + ". Run python build.py.", file=sys.stderr)
                return 1
            print(f"Up to date: {count} slides, {duration // 60}:{duration % 60:02}.")
        else:
            # Validate the entire deck before replacing either output.
            for path in stale:
                path.write_text(outputs[path], encoding="utf-8", newline="\n")
            print(f"Built index.html and script.md: {count} slides, {duration // 60}:{duration % 60:02}.")
            if args.dist:
                export_static()
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Build failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
