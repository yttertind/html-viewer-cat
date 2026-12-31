---
name: show-html-page
description: Makes a link that opens an HTML file in HTML Viewer Cat, a free viewer at htmlviewercat.dev. Use when the person asks to share or send an HTML page as a link, to open an HTML file in HTML Viewer Cat, to check what email clients leave out of an HTML email, or to put a link to an HTML page in a readme.
---

# Show an HTML page with a link

The link has the whole page inside it, compressed, after the `#`. Browsers never send that part to a server, so nothing is uploaded and nobody needs an account. Whoever has the link can read the page, so don’t make one of a page with secrets in it, such as keys or customer data, before the person has said yes to that.

## A page that is public on GitHub

If the file is pushed to a public project on GitHub, give this short link in place of a long one. It shows the page as it is on GitHub, with its styles, scripts and pictures:

`https://htmlviewercat.dev/github/OWNER/PROJECT/blob/BRANCH/path/to/page.html`

Use it only when the project is public and the newest version is pushed. Asking for the headers of `https://raw.githubusercontent.com/OWNER/PROJECT/BRANCH/path/to/page.html` with `curl -I` answers 200 if everyone can read the file.

For a readme, there is a button. Its picture comes from our project and stays as it is:

```md
[![Open in HTML Viewer Cat](https://raw.githubusercontent.com/yttertind/html-viewer-cat/main/badge.svg)](https://htmlviewercat.dev/github/OWNER/PROJECT/blob/BRANCH/path/to/page.html)
```

## Any other page

Run `scripts/make_link.py`, which lies in the folder of this skill. Run it from the project’s folder. It needs Python 3.9 or newer and nothing else. If `CLAUDE_SKILL_DIR` is not filled in here, write the folder that you read this file from.

```sh
python3 "${CLAUDE_SKILL_DIR}/scripts/make_link.py" path/to/page.html --copy
```

If the page exists only in the conversation, write it to a file in a temporary folder first, and run the script from there.

| Option | What it does |
| - | - |
| `--copy` | Puts the link on the clipboard. Use it when the person wants to send the link to someone |
| `--open` | Opens the link in the person’s browser. Use it when they want to see the page now |
| `--page-only` | The link shows only the page. Without it, the code is on the left and the page on the right, and the code can be changed |
| `--email` | The link opens the email check: what Gmail, Outlook and Apple Mail leave out, and on which line |

The script puts the page’s own styles, scripts, pictures and fonts into the link, but only from the folder it is run in. It says which files it put in, and which it didn’t find or left alone because they lie outside that folder. Tell the person if something is missing.

## Give the link to the person

- **The script printed the link:** repeat it exactly as it stands.
- **The link is longer than 2,000 characters:** the script doesn’t print it, because one wrong character breaks it. Never write it out yourself. Say that it is on the clipboard or open in the browser, whichever the script confirmed. If neither worked, give the person the `link.txt` that the script saved, as a file if you can, otherwise with its full path.
- Say how long the link is when it is over 2,000 characters. Email and most work chats take it, but some apps cut off long links. Large pictures are the usual reason. Smaller pictures, or addresses of pictures on the web, make the link shorter.
- Above 1,000,000 characters some browsers don’t open the link, so the script makes none and says so. Offer to make the pictures smaller.

## What the viewer can do with the page

Once it is open, the person can change the code, see the page on the screen of a phone, a tablet or a computer, read the console, and download the page as HTML, PDF or a picture.
