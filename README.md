# HTML Viewer Cat

Paste HTML and see the page. A free HTML viewer in your browser, with the code on the left and the result on the right. There is no account, and nothing to install.

**[Open the viewer: htmlviewercat.dev](https://htmlviewercat.dev)**

<a href="https://htmlviewercat.dev"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="pictures/viewer-dark.webp">
  <img src="pictures/viewer-light.webp" alt="HTML Viewer Cat: the code on the left, and the page it makes on the right">
</picture></a>

## What it does

- **Shows the page while you type.** HTML, CSS and JavaScript can stand in the same document.
- **Opens files.** Choose, drop or paste a file of up to 100 MB. If the page needs pictures, styles or scripts from other files, the viewer names them and takes them in.
- **Tries other screens.** An iPhone, a Pixel, an iPad, a MacBook, a monitor, or any width you choose.
- **Finds mistakes.** The console shows errors and everything the page logs.
- **Gives it back.** Download the page as HTML, PNG or PDF, or share it as a link.
- **Works as an app.** Install it from Chrome or Edge, and it [opens `.html` files from their folder](https://htmlviewercat.dev/blog/open-html-file#app).

Your code is not uploaded. It is shown by your own browser, and your draft is saved there too. The page itself can still fetch things from the web, so only run code that you trust.

It speaks English, [Arabic](https://htmlviewercat.dev/ar), [French](https://htmlviewercat.dev/fr), [German](https://htmlviewercat.dev/de), [Indonesian](https://htmlviewercat.dev/id) and [Spanish](https://htmlviewercat.dev/es).

## Check an HTML email

Email clients show less than a browser does. The [HTML email preview](https://htmlviewercat.dev/html-email-preview) lists what Gmail, Outlook and Apple Mail drop from your code, with the line. It compares your code with the tables of [Can I email](https://www.caniemail.com).

<a href="https://htmlviewercat.dev/html-email-preview"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="pictures/email-dark.webp">
  <img src="pictures/email-light.webp" alt="The email check: a list of the styles that Gmail and classic Outlook drop, with the line each one stands on">
</picture></a>

Need an email to start from? There are [40 free HTML emails](https://htmlviewercat.dev/email-templates), built like the ones that Airbnb, Uber, Netflix and other brands send.

## Open an HTML file from GitHub

GitHub shows an HTML file as code. Change `github.com` in its address to `htmlviewercat.dev/github`, and you see the page, with the styles, scripts and pictures of its project:

- The code: [github.com/yttertind/html-viewer-cat/blob/main/example/index.html](https://github.com/yttertind/html-viewer-cat/blob/main/example/index.html)
- The page: [htmlviewercat.dev/github/yttertind/html-viewer-cat/blob/main/example/index.html](https://htmlviewercat.dev/github/yttertind/html-viewer-cat/blob/main/example/index.html)

Put such a link in your own readme, and people see your page with one click. There is a button for it:

[![Open in HTML Viewer Cat](badge.svg)](https://htmlviewercat.dev/github/yttertind/html-viewer-cat/blob/main/example/index.html)

```md
[![Open in HTML Viewer Cat](https://raw.githubusercontent.com/yttertind/html-viewer-cat/main/badge.svg)](https://htmlviewercat.dev/github/owner/project/blob/main/index.html)
```

You can also [paste the address of a file](https://htmlviewercat.dev/github), and read there what comes along and what doesn’t.

## Link to a page that is not on GitHub

A link to the viewer can carry a whole page. That is handy in a readme, a lesson or a bug report: one click, and the reader sees the page and can change it.

The part after `#z=` is your HTML, compressed with gzip and written as base64url. Browsers never send that part to a server. This makes a link from `page.html`:

```sh
echo "https://htmlviewercat.dev/#z=$(gzip -c page.html | base64 | tr -d '\n=' | tr '/+' '_-')"
```

<details>
<summary>The same in JavaScript and Python</summary>

```js
import { readFileSync } from 'node:fs'
import { gzipSync } from 'node:zlib'

console.log('https://htmlviewercat.dev/#z=' + gzipSync(readFileSync('page.html')).toString('base64url'))
```

```python
import base64, gzip, pathlib

packed = base64.urlsafe_b64encode(gzip.compress(pathlib.Path("page.html").read_bytes()))
print("https://htmlviewercat.dev/#z=" + packed.decode().rstrip("="))
```

</details>

To show only the page, without the editor, write `/preview#z=` in place of `/#z=`. A long page makes a long link, and some chat programs cut those off.

The same button works here:

[![Open in HTML Viewer Cat](badge.svg)](https://htmlviewercat.dev/#z=H4sIAAAAAAAC_12Ry07DMBBF9_2KISy6ygspUCVuNmzYILHgB9x4kozqR2Q70Ajx70yaCiRW8_LcczUWd8p1cZkQxmh0uxNrAC3tcEzQJtyIFDW2L6i1E_lW7ESIyxoBTk4t8AW9s7GGh2K65GVWQVhCRJPO1ICiMGm51DB4Ug1w3mFKPA01dGgj-gYM2XREGkbWKIviY-SW9APZGooGTrI7D97NVtVwLx9V1T810DntPNdlVR7KHr5XK3OMzv6aITuip8hIqRTZoYasQgMlGpZ0XqHf1K9p6qWimS0dpss_4kb4I_b9ihP57QTCSLLrJcRYtu8jBeYNCJ00yBZAgiZ7zkTO0_XRzaSznabufEwib2QRL_GZTfM54Aj7V3Sf-6R98xgCGBT5tsSsfIOx2vWzfgAbSobAvQEAAA)

```md
[![Open in HTML Viewer Cat](https://raw.githubusercontent.com/yttertind/html-viewer-cat/main/badge.svg)](https://htmlviewercat.dev/#z=...)
```

## Let Claude make the link

This project is also a plugin for Claude. Ask Claude to share an HTML file, and you get a link with the whole page in it, with its styles, scripts and pictures. In Claude Code, install it with:

```
/plugin install html-viewer-cat --marketplace yttertind/html-viewer-cat
```

Then ask, for example, "Share report.html as a link". [What it runs and sends](plugin/README.md) is written down beside it.

## Guides

- [How to open an HTML file](https://htmlviewercat.dev/blog/open-html-file) on a computer, an iPhone or an Android phone
- [HTML cheat sheet](https://htmlviewercat.dev/blog/html-cheat-sheet)
- [Common HTML mistakes](https://htmlviewercat.dev/blog/common-html-mistakes)
- [HTML to PDF](https://htmlviewercat.dev/blog/html-to-pdf) and [HTML to PNG](https://htmlviewercat.dev/blog/html-to-png)
- [Test a page on other screen sizes](https://htmlviewercat.dev/blog/responsive-html-testing)

## Something wrong or missing?

[Tell us here](https://github.com/yttertind/html-viewer-cat/issues/new/choose). This project is for reports and ideas, and the code of the site is not in it. What has changed is in the [changelog](https://htmlviewercat.dev/changelog).

You can use the examples and the button on this page freely.

Made by [Yttertind](https://github.com/yttertind) in Norway.
