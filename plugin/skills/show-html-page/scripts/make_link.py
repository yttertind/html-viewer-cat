#!/usr/bin/env python3
"""Makes a link to htmlviewercat.dev with a whole HTML page in it.

The page is compressed and written into the link itself, after the #. Browsers never send that part to a server, and
this script sends nothing either: it reads the page and the files it asks for, and writes the link.

    python3 make_link.py page.html [--open] [--copy] [--page-only | --email]
"""

import argparse
import base64
import gzip
import mimetypes
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
import webbrowser
from html.parser import HTMLParser

SITE = "https://htmlviewercat.dev"
# So that the site can count how many of these links are opened. It says nothing about the page or the person.
FROM = "?from=claude"
# Firefox refuses a longer address.
MAX_LINK_LENGTH = 1_000_000
# Longer than this, a link is easily written wrong by hand or cut off by an app, so it goes into a file.
MAX_PRINTED_LENGTH = 2000
# The only kinds of files that are put into a page.
PAGE_FILES = {
    ".css", ".js", ".mjs", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".avif", ".svg", ".ico",
    ".woff", ".woff2", ".ttf", ".otf", ".mp3", ".wav", ".ogg", ".mp4", ".webm",
}  # fmt: skip
CSS_IMPORT = re.compile(r"""@import\s+(?:url\(\s*)?["']?([^"')\s;]+)["']?\s*\)?\s*([^;]*);""", re.I)
CSS_ADDRESS = re.compile(r"""url\(\s*(["']?)([^"')]+)\1\s*\)""", re.I)


class Files:
    """The files that a page asks for, as long as they lie in the folder that is worked in."""

    def __init__(self, root):
        self.root = root
        self.added = []
        self.missing = []
        self.outside = []

    def find(self, address, folder):
        address = address.strip()
        if not address or re.match(r"[a-z][a-z0-9+.-]*:|//|#", address, re.I):
            return None
        path = urllib.parse.unquote(re.sub(r"[?#].*", "", address))
        file = (self.root / path.lstrip("/") if path.startswith("/") else folder / path).resolve()
        if file.suffix.lower() not in PAGE_FILES:
            return None
        is_inside = file.is_relative_to(self.root)
        is_found = is_inside and file.is_file()
        names, name = (self.added, file) if is_found else (self.missing if is_inside else self.outside, address)
        if name not in names:
            names.append(name)
        return file if is_found else None

    def read_data(self, address, folder):
        file = self.find(address, folder)
        if not file:
            return None
        kind = mimetypes.guess_type(file.name)[0] or "application/octet-stream"
        return f"data:{kind};base64,{base64.b64encode(file.read_bytes()).decode()}"

    def read_sheet(self, file, seen=()):
        return self.fill_styles(read_text(file), file.parent, (*seen, file)).replace("</style", "<\\/style")

    def fill_styles(self, css, folder, seen=()):
        def put_sheet(match):
            file = self.find(match[1], folder)
            if not file or file in seen:
                return match[0]
            sheet = self.read_sheet(file, seen)
            return f"@media {match[2]} {{\n{sheet}\n}}" if match[2].strip() else sheet

        def put_data(match):
            data = self.read_data(match[2], folder)
            return f"url({data})" if data else match[0]

        return CSS_ADDRESS.sub(put_data, CSS_IMPORT.sub(put_sheet, css))


class Page(HTMLParser):
    """Finds the places in a page where another file is asked for, and what to write there instead."""

    def __init__(self, html, folder, files):
        super().__init__(convert_charrefs=False)
        self.html, self.folder, self.files = html, folder, files
        self.line_starts = [0, *(match.end() for match in re.finditer("\n", html))]
        self.edits = []
        self.last_scripts = []
        self.body_end = len(html)
        self.is_in_style = False
        self.feed(html)
        self.close()

    def place(self):
        line, column = self.getpos()
        return self.line_starts[line - 1] + column

    def handle_starttag(self, tag, attributes):
        start, text = self.place(), self.get_starttag_text()
        end = start + len(text)
        values = {name: value or "" for name, value in attributes}
        self.is_in_style = tag == "style"
        if tag == "link" and "stylesheet" in values.get("rel", "").lower().split():
            file = self.files.find(values.get("href", ""), self.folder)
            if file:
                media = f' media="{values["media"]}"' if values.get("media") else ""
                self.edits.append((start, end, f"<style{media}>\n{self.files.read_sheet(file)}\n</style>"))
        elif tag == "script" and values.get("src"):
            self.put_script(start, end, text, values)
        else:
            changed = self.fill_attributes(tag, text, values)
            if changed != text:
                self.edits.append((start, end, changed))

    handle_startendtag = handle_starttag

    def put_script(self, start, end, text, values):
        file = self.files.find(values["src"], self.folder)
        close = re.compile(r"</script[^>]*>", re.I).search(self.html, end)
        if not file or not close:
            return
        opening = re.sub(r"""\s(src|defer|async|integrity|crossorigin)(\s*=\s*("[^"]*"|'[^']*'|[^\s>]+))?""", "", text)
        code = re.sub(r"<(?=!--|/?script)", r"\\x3C", read_text(file), flags=re.I)
        script = f"{opening}\n{code}\n</script>"
        # The browser waits with these until it has read the page. A script in the page can't wait, so it goes last.
        waits = values.get("type") != "module" and ("defer" in values or "async" in values)
        if waits:
            self.last_scripts.append(script)
        self.edits.append((start, close.end(), "" if waits else script))

    def fill_attributes(self, tag, text, values):
        names = {"img": ["src"], "source": ["src"], "video": ["src", "poster"], "audio": ["src"], "input": ["src"]}
        names = {**names, "image": ["href", "xlink:href"], "link": ["href"] if "icon" in values.get("rel", "") else []}
        for name in names.get(tag, []):
            data = values.get(name) and self.files.read_data(values[name], self.folder)
            if data:
                text = re.sub(
                    rf"""(\s{name}\s*=\s*)("[^"]*"|'[^']*'|[^\s>]+)""", lambda match: f'{match[1]}"{data}"', text, count=1
                )
        if values.get("style"):
            filled = self.files.fill_styles(values["style"], self.folder)
            if filled != values["style"]:
                safe = filled.replace('"', "&quot;")
                text = re.sub(r"""(\sstyle\s*=\s*)("[^"]*"|'[^']*')""", lambda match: f'{match[1]}"{safe}"', text, count=1)
        # The one picture is there now, so the other sizes of it are not needed.
        return re.sub(r"""\ssrcset\s*=\s*("[^"]*"|'[^']*')""", "", text) if text.count("data:") and tag == "img" else text

    def handle_data(self, data):
        if self.is_in_style:
            filled = self.files.fill_styles(data, self.folder)
            if filled != data:
                self.edits.append((self.place(), self.place() + len(data), filled))

    def handle_endtag(self, tag):
        self.is_in_style = False
        if tag == "body":
            self.body_end = self.place()

    def write(self):
        last = "".join(f"{script}\n" for script in self.last_scripts)
        result, at = [], 0
        for start, end, text in sorted([*self.edits, (self.body_end, self.body_end, last)]):
            result += [self.html[at:start], text]
            at = end
        return "".join(result) + self.html[at:]


def read_text(file):
    data = file.read_bytes()
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return data.decode("cp1252", errors="replace")


def create_link(html, path):
    packed = base64.urlsafe_b64encode(gzip.compress(html.encode(), mtime=0)).decode().rstrip("=")
    return f"{SITE}{path}{FROM}#z={packed}"


def open_link(link, folder):
    """Opens a long link by way of a small file, because some systems cut off a long address on its way to the browser."""
    if len(link) <= MAX_PRINTED_LENGTH:
        return webbrowser.open(link)
    opener = folder / "open.html"
    opener.write_text(f'<!doctype html><title>HTML Viewer Cat</title><script>location.replace("{link}")</script>')
    return webbrowser.open(opener.as_uri())


def copy_link(link):
    for command in (["pbcopy"], ["clip.exe"], ["wl-copy"], ["xclip", "-selection", "clipboard"]):
        if shutil.which(command[0]):
            return subprocess.run(command, input=link.encode(), check=False).returncode == 0
    return False


def main():
    parser = argparse.ArgumentParser(description="Makes a link that has a whole HTML page in it.")
    parser.add_argument("page", type=pathlib.Path)
    parser.add_argument("--open", action="store_true", help="open the link in the browser on this computer")
    parser.add_argument("--copy", action="store_true", help="put the link on the clipboard")
    kind = parser.add_mutually_exclusive_group()
    kind.add_argument("--page-only", action="store_true", help="show only the page, without its code")
    kind.add_argument("--email", action="store_true", help="show what email clients leave out")
    options = parser.parse_args()

    page = options.page.resolve()
    if not page.is_file():
        sys.exit(f"There is no file {options.page}")
    here = pathlib.Path.cwd().resolve()
    files = Files(here if page.is_relative_to(here) else page.parent)
    html = Page(read_text(page), page.parent, files).write()
    link = create_link(html, "/preview" if options.page_only else "/html-email-preview" if options.email else "/")

    if files.added:
        print("Put into the page:", ", ".join(file.name for file in files.added))
    if files.missing:
        print("Not found, so not in the page:", ", ".join(files.missing))
    if files.outside:
        print("Outside this folder, so not looked at and not in the page:", ", ".join(files.outside))
    if len(link) > MAX_LINK_LENGTH:
        sys.exit(f"The link would be {len(link):,} characters, and some browsers open no more than {MAX_LINK_LENGTH:,}.")

    folder = pathlib.Path(tempfile.mkdtemp(prefix="html-viewer-cat-"))
    (folder / "link.txt").write_text(link)
    print(f"Length: {len(link):,} characters")
    print("Saved in:", folder / "link.txt")
    if options.copy:
        print("On the clipboard: yes" if copy_link(link) else "On the clipboard: no, there is none here")
    if options.open:
        print("Opened in the browser: yes" if open_link(link, folder) else "Opened in the browser: no, there is none here")
    if len(link) <= MAX_PRINTED_LENGTH:
        print("Link:", link)


if __name__ == "__main__":
    main()
