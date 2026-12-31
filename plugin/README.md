# HTML Viewer Cat

Claude made you an HTML page, and now you want to send it to someone. Ask for a link. The whole page is inside the link itself, so nothing is uploaded, nobody needs an account, and it opens in any browser.

The page opens on [htmlviewercat.dev](https://htmlviewercat.dev), a free HTML viewer. There you can change the code beside the page, see it on the screen of a phone, a tablet or a computer, and save it as HTML, PDF or a picture.

## Ask for it

- "Share report.html as a link."
- "Open this page in HTML Viewer Cat."
- "What will Outlook and Gmail leave out of newsletter.html?"
- "Put a link to the demo page in my readme."

## Install it in Claude Code

```
/plugin install html-viewer-cat --marketplace yttertind/html-viewer-cat
```

## What it runs, and what it sends

The plugin has one skill and one script, `make_link.py`, which needs Python 3.9 or newer. When you ask for a link, the script does this on the computer where Claude works:

1. It reads the HTML file you asked for, and the styles, scripts, pictures and fonts that the page uses. It takes them only from the folder it is run in.
2. It compresses the page and writes it into a link, after the `#`. The link is saved in a temporary folder.
3. If you want, it puts the link on your clipboard or opens it in your browser.

The script itself sends nothing. When someone opens the link, their browser fetches the viewer from htmlviewercat.dev, and the part after the `#` stays in the browser. The website counts that a link was opened and roughly how large the page is, never what is in it. The links say `?from=claude`, so that we can count how many come from this plugin. More is in our [privacy policy](https://htmlviewercat.dev/privacy).

Whoever has the link can read the page. Don't share a link to a page with something secret in it.

## Good to know

- A large page makes a long link. Some apps cut long links off, and above a million characters some browsers don’t open them. The script tells you.
- If the page is in a public project on GitHub, you get a short link in place of a long one. It shows the file as it is on GitHub.
- The email check reads the code and compares it with [Can I email](https://www.caniemail.com). It is not a test in the email clients themselves.

## Help

Something wrong or missing? [Tell us here](https://github.com/yttertind/html-viewer-cat/issues/new/choose).

Made by [Yttertind](https://github.com/yttertind) in Norway. Not made by Anthropic.
