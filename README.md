<p>
  <a href="https://github.com/tidybytetools">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tidybytetools/link-check-lite/main/assets/tidybytetools-lockup-dark.png">
      <img alt="Tidy Byte Tools" src="https://raw.githubusercontent.com/tidybytetools/link-check-lite/main/assets/tidybytetools-lockup-light.png" height="44">
    </picture>
  </a>
</p>

# link-check-lite: broken link checker for Python, CLI and GitHub Actions

**Install in Claude Code:** `claude mcp add link-check-lite -- uvx --from "link-check-lite[mcp]" link-check-lite-mcp`  
**Use it when you ask:** "Check this site for broken links."

[![Tests](https://github.com/tidybytetools/link-check-lite/actions/workflows/tests.yml/badge.svg)](https://github.com/tidybytetools/link-check-lite/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/tidybytetools/link-check-lite/blob/main/LICENSE)
[![Version](https://img.shields.io/github/v/release/tidybytetools/link-check-lite?label=version)](https://github.com/tidybytetools/link-check-lite/releases)
[![Apify](https://apify.com/actor-badge?actor=tidybytetools/broken-link-checker)](https://apify.com/tidybytetools/broken-link-checker?ref=readme)
[![Listed on mcpservers.org](https://mcpservers.org/badge.svg)](https://mcpservers.org/servers/tidybytetools/link-check-lite)
[![PyPI](https://img.shields.io/pypi/v/link-check-lite)](https://pypi.org/project/link-check-lite/)
[![Downloads](https://img.shields.io/pypi/dm/link-check-lite)](https://pypi.org/project/link-check-lite/)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/tidybytetools/link-check-lite/badge)](https://scorecard.dev/viewer/?uri=github.com/tidybytetools/link-check-lite)
[![Glama](https://glama.ai/mcp/servers/tidybytetools/link-check-lite/badges/score.svg)](https://glama.ai/mcp/servers/tidybytetools/link-check-lite)

**Free. No API key. Runs on your own computer. It only visits the links you give it.**

A tool that checks a list of links. It tells you which ones work, which are broken, and where redirects end up.

This is a free broken link checker written in Python. Download it with `pip install link-check-lite`, run it from the command line, call it from your own Python code, or use it as a GitHub Action. It is not an npm package. If you want a broken link checker API with no install, the hosted version on [Apify](https://apify.com/tidybytetools/broken-link-checker?ref=readme) takes a list of links and returns the results.

## Quickstart (about 10 seconds)

```bash
pip install link-check-lite
printf "https://example.com/\nhttps://example.com/this-page-does-not-exist\n" > links.txt
link-check-lite links.txt
```

The output of a real run is in the example below.

## Example

Input (a text file with one URL per line):

```
https://example.com/
https://example.com/this-page-does-not-exist
```

Output from an actual run of `link-check-lite`:

```
OK   200 https://example.com/
FAIL 404 https://example.com/this-page-does-not-exist

2 checked, 1 ok, 1 broken
```

A 404 or 410 is broken. A 301 still works; you may want to update the old address.

Need sitemaps, speed checks, sketchy-domain warnings or CSV reports? The paid version does that: **[link-check on Gumroad](https://tidybyte.gumroad.com/l/link-check?utm_source=github&utm_medium=readme&utm_campaign=link-check-lite)**

MIT license. Python 3.10 or newer, on Windows, Mac and Linux. The checker itself uses only Python's built-in tools.

Also searched as: ES: comprobar enlaces rotos, enlaces 404 / PT: verificar links quebrados / DE: defekte Links prüfen / FR: vérifier les liens brisés / JA: リンク切れチェック

## Links

- **[Website](https://tidybytetools.com/tools/link-check/?utm_source=github&utm_medium=readme&utm_campaign=link-check-lite)** — product page with prices and options
- **[Apify (no-install cloud version)](https://apify.com/tidybytetools/broken-link-checker?ref=readme)** — pay only for what you use
- **[Hosted HTTP Status Checker on Apify](https://apify.com/tidybytetools/http-status-checker?ref=readme)** — thousands of URLs, on a schedule, no install
- **[Pro version on Gumroad](https://tidybyte.gumroad.com/l/link-check?utm_source=github&utm_medium=readme&utm_campaign=link-check-lite)** — sitemaps, speed checks, sketchy-domain warnings, CSV reports

<!-- mcp-name: io.github.tidybytetools/link-check-lite -->
<!-- mcp-name: com.tidybytetools/link-check-lite -->

## Install

```
pip install link-check-lite
```

The basic install is small. The MCP server for your AI app is optional and needs the `mcp` extra, which pulls in a bigger package:

```
pip install "link-check-lite[mcp]"
```

Or use pipx, which keeps it in its own space:

```
pipx install link-check-lite
```

Want the newest code from GitHub instead?

```
pip install git+https://github.com/tidybytetools/link-check-lite
```

## Use it

Put your links in a text file, one per line. Lines that start with `#` are skipped.

```
link-check-lite links.txt
link-check-lite links.txt -w 3 --timeout 20   # gentler and more patient
```

See the real sample run at the top of this page.

Exit code is 0 when every link works and 1 when any link is broken, so it works in a cron job or CI.

## Status mode

Want a compact report with the status code, redirect target and response time? Use `status`. Pass a file, or pipe URLs in (one per line). Lines that start with `#` are skipped. It checks at most 10 URLs at a time and waits up to 10 seconds for each one (you can change both).

```
link-check-lite status urls.txt
link-check-lite status urls.txt -w 3 --timeout 20
cat urls.txt | link-check-lite status
```

Output from an actual run of `link-check-lite status` (times change a little on each run):

```
200     53ms  https://example.com/
301    137ms  https://httpbingo.org/redirect-to?url=https://example.com/&status_code=301  -> https://example.com/ (200)
404     75ms  https://example.com/this-page-does-not-exist

3 checked
```

A 301 line shows the first status, then `->` and the address it ended at. The number in parentheses is the final status.

Exit code is 0 when every URL returned a status, and 1 when any URL could not be reached (timeout, bad host). A 404 still counts as a status, so it does not fail the command.

Need thousands of URLs on a schedule, or no install? Use our hosted HTTP Status Checker on Apify: https://apify.com/tidybytetools/http-status-checker?ref=readme

When you run it in a terminal it ends with one short line about the paid version. `--quiet` turns it off, and it never shows when output is piped.

## Known limits

- **Some sites block bots.** They may answer 403 or 429 even when the page opens fine in a browser.
- **No JavaScript.** Redirects done with JavaScript are not followed.
- **Text file (or stdin in status mode).** No CSV input, no sitemaps, and results print to the screen.
- **No robots.txt and no per-site rate limit.** It checks 5 links at a time (at most 10) with a small pause. Don't point it at thousands of pages on one site.
- **Not a safety check.** It does not tell you if a link is a scam.

## Lite vs paid

| | lite (free) | [link-check](https://tidybyte.gumroad.com/l/link-check?utm_source=github&utm_medium=readme&utm_campaign=link-check-lite) |
|---|---|---|
| Status codes and broken links | yes | yes |
| Redirect chain and final URL | yes | yes |
| Text file input (stdin in status mode) | yes | yes |
| Response time (`status` mode) | yes | yes |
| CSV input and sitemap URLs (with sitemap index) | no | yes |
| Slow-link flag | no | yes |
| http vs https checks | no | yes |
| Look-alike and sketchy domain warnings (local rules) | no | yes |
| robots.txt and one-hit-per-second per site | no | yes |
| CSV, JSON and Markdown reports | no | yes |

## How it compares to other free tools

All of these are free. Pick what fits you.

| | link-check-lite | [lychee](https://github.com/lycheeverse/lychee) | [linkchecker](https://github.com/linkchecker/linkchecker) | [muffet](https://github.com/raviqqe/muffet) |
|---|---|---|---|---|
| Checks a plain list of links | yes | yes | no, it crawls | no, it crawls |
| Crawls a whole site | no | no | yes | yes |
| Install | pip | binary / cargo | pip | binary / go |
| Built-in MCP server for AI apps | yes | no | no | no |
| Lots of options | no | yes | yes | yes |

If you need to crawl a big site or check links inside Markdown files, lychee and linkchecker are great.

## Use it with your AI app (MCP)

There is a small free MCP server (it needs the `mcp` extra: `pip install "link-check-lite[mcp]"`, or just use the `uvx` command below). It gives your AI app two tools, `check_links` and `check_status`. No API key or account is needed. It needs [uv](https://docs.astral.sh/uv/), which gives you the `uvx` command.

Run it by hand to check it starts (it waits quietly for an app to talk to it):

```
uvx --from "link-check-lite[mcp]" link-check-lite-mcp
```

Pick your app below and copy the block. Restart the app after you save.

### Claude Desktop

Open **Settings > Developer > Edit Config**. That opens `claude_desktop_config.json`. Add this:

```json
{
  "mcpServers": {
    "link-check-lite": {
      "command": "uvx",
      "args": ["--from", "link-check-lite[mcp]", "link-check-lite-mcp"]
    }
  }
}
```

If Claude says it can't find `uvx`, run `which uvx` (Mac/Linux) or `where uvx` (Windows) and put that full path in `"command"`.

### Cursor

Put the same block in `~/.cursor/mcp.json` (all projects) or `.cursor/mcp.json` (one project):

```json
{
  "mcpServers": {
    "link-check-lite": {
      "command": "uvx",
      "args": ["--from", "link-check-lite[mcp]", "link-check-lite-mcp"]
    }
  }
}
```

### VS Code

VS Code uses `servers`, not `mcpServers`. Put this in `.vscode/mcp.json` in your project, or run **MCP: Open User Configuration** to use it everywhere:

```json
{
  "servers": {
    "link-check-lite": {
      "type": "stdio",
      "command": "uvx",
      "args": ["--from", "link-check-lite[mcp]", "link-check-lite-mcp"]
    }
  }
}
```

Or add it with one command:

```
code --add-mcp '{"name":"link-check-lite","type":"stdio","command":"uvx","args":["--from","link-check-lite[mcp]","link-check-lite-mcp"]}'
```

### Cline

In the Cline panel, click the **MCP Servers** icon, open **Configure**, then click **Configure MCP Servers**. Add this inside `mcpServers`:

```json
{
  "mcpServers": {
    "link-check-lite": {
      "command": "uvx",
      "args": ["--from", "link-check-lite[mcp]", "link-check-lite-mcp"],
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

### Codex

One command:

```
codex mcp add link-check-lite -- uvx --from "link-check-lite[mcp]" link-check-lite-mcp
```

Or add this to `~/.codex/config.toml`:

```toml
[mcp_servers.link-check-lite]
command = "uvx"
args = ["--from", "link-check-lite[mcp]", "link-check-lite-mcp"]
```

### Gemini CLI

This repo is also a Gemini CLI extension. Install it with:

```
gemini extensions install https://github.com/tidybytetools/link-check-lite
```

Tools: `check_links(urls, timeout=10.0)` and `check_status(urls, timeout=10.0)`. Send up to 200 links. Each returns one result per link. `check_status` is the compact status, redirect target and response time report.

## Use it in GitHub Actions

[Link Check Lite is on the GitHub Marketplace.](https://github.com/marketplace/actions/link-check-lite) Check your links every time you push. Put your links in a text file, one per line. Then add this step to a workflow:

```yaml
- uses: actions/checkout@v7
- uses: tidybytetools/link-check-lite@v1
  with:
    file: links.txt          # one link per line
    # fail-on-broken: "false"  # pass even if some links are broken
```

`@v1` always points to the newest 1.x release. To stay on one exact release, use a full tag like `@v1.2.0`.

The step fails if any link is broken. It also writes a short report to the run summary. It installs link-check-lite from PyPI. Your links are sent only to the sites they point to.

### Inputs

| Input | Default | What it does |
|---|---|---|
| `file` | `links.txt` | Text file with one link per line. Lines that start with `#` are skipped. |
| `workers` | `5` | How many links to check at the same time. |
| `timeout` | `10` | Seconds to wait for each link. |
| `fail-on-broken` | `true` | Set to `false` to pass the step even when some links are broken. |
| `version` | (empty) | link-check-lite version from PyPI. Empty gets the newest. |
| `python-version` | `3.12` | Python version to set up. |

### Outputs

| Output | What it is |
|---|---|
| `checked` | How many links were checked. |
| `ok` | How many links were OK. |
| `broken` | How many links were broken. |

## Use it from Python

```python
from link_check_lite import check_link
print(check_link("https://example.com"))
# {'url': 'https://example.com', 'status': 200, 'ok': True, 'final_url': 'https://example.com', 'redirects': [], 'error': None, 'ms': 53}
# ms is the time in milliseconds (the number changes a little each run)
```

## For AI agents

- **Use when:** you need to know if web links work and where their redirects end up, or you need a bulk status report with response times.
- **Don't use when:** you need to know if a link is safe, need a whole site crawled, or need a slow-link flag, sitemaps or https checks. Use the paid version for those. For thousands of URLs on a schedule, or no install, use the hosted HTTP Status Checker on Apify: https://apify.com/tidybytetools/http-status-checker?ref=readme
- **Input:** a list of http(s) URLs (max 200 per MCP call), plus an optional `timeout` in seconds.
- **Output:** a list of `{url, status, ok, final_url, redirects, error, ms}`. `status` is null when the link could not connect. `ok` is true for 200-399. `redirects` lists each hop as `"CODE url"`. `ms` is the time in milliseconds.
- CLI exit code for `link-check-lite file` is 0 when all links work and 1 when any link is broken or on error. For `link-check-lite status`, exit 0 means every URL returned a status; exit 1 means one or more could not be reached. See also [`llms.txt`](https://github.com/tidybytetools/link-check-lite/blob/main/llms.txt).

## Tests

```
pip install "mcp>=1.10,<2"
python3 -m unittest discover tests
```

The tests use a tiny local web server, so they don't need the internet.

## Broken link checker API (no install)

The hosted [Broken Link Checker on Apify](https://apify.com/tidybytetools/broken-link-checker?ref=readme) works as an API. Send it a list of links, a sitemap, or pages to scan, and it returns the status code, redirect chain and final URL for each link. You need an Apify token.

```bash
curl -X POST "https://api.apify.com/v2/acts/tidybytetools~broken-link-checker/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"urls": [{"url": "https://example.com/"}]}'
```

## Use it hosted / no install

- **Free web tool, no install:** [Free broken link checker in your browser](https://tidybytetools.com/tools/link-check/). It runs in your browser.
- **Hosted API on Apify, no install:** [Broken Link Checker on Apify](https://apify.com/tidybytetools/broken-link-checker?ref=readme). Send it a list of links, a sitemap, or pages to scan. It returns the status code, redirect chain and final URL for each link.
- **Local and free:** this package, on your own computer.

## FAQ

**What does it check?**
A text file of links, one per line. It reports status codes, redirects, and broken links. `status` mode also prints response time, and can read URLs from stdin.

**Does it crawl my whole site?**
No. It only checks the links you give it. The Pro version can also read sitemaps.

**Do the links I check get sent somewhere else?**
Only to the sites those links point to. Nothing is sent to us.

**Does it work with AI apps?**
Yes. It includes a free MCP server. No API key.

**Is there a broken link checker on GitHub?**
Yes. This repo is it. It is also a [GitHub Action](https://github.com/marketplace/actions/link-check-lite), so you can check a list of links every time you push.

**Is there a Python broken link checker?**
Yes. link-check-lite is written in Python and needs Python 3.10 or newer. Install it with `pip install link-check-lite`, then run `link-check-lite links.txt`.

**Is this the npm broken-link-checker?**
No. We do not publish an npm package. The npm broken-link-checker is a Node.js crawler that finds links in web pages. link-check-lite is a Python tool that checks a list of links you give it.

## License

MIT. See `LICENSE`.
