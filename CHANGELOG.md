# Changelog

What changed in link-check-lite, newest first.

## 1.3.1 - 2026-12-29

- README: search-phrase title, PyPI downloads badge, a 10-second quickstart and a "Use it hosted / no install" section linking the free web tool and the hosted Apify version. Links to images and translations are absolute, so the PyPI page shows them.
- PyPI metadata: added project URLs for the free web tool and the Apify version, more keywords, and a Python 3.14 classifier. No code changes.

## 1.3.0 - 2026-12-15

- **Much smaller install.** The `mcp` package is now an optional extra: `pip install "link-check-lite[mcp]"`. The basic install no longer pulls in about 30 MB of MCP code. The MCP server works the same when the extra is installed. Without it, `link-check-lite-mcp` prints what to install and stops.
- MCP app setups now start the server with `uvx --from "link-check-lite[mcp]" link-check-lite-mcp`. The old short command `uvx link-check-lite mcp` prints the install hint instead of starting.

## 1.2.4 - 2026-12-02

- Every argument of the MCP tools now has a plain description, so AI helpers know what to send. No other changes.

## 1.2.3 - 2026-12-02

- Links now point to tidybytetools.com. The package is also listed in the MCP Registry as `com.tidybytetools/link-check-lite`, under our own domain. No code changes.

## 1.2.2 - 2026-12-02

- MCP Registry listing: plainer description, an icon, and links to the hosted paid version ([Apify](https://apify.com/tidybytetools/broken-link-checker?ref=mcp-registry)). No code changes.

## 1.2.1 - 2026-12-01

- Fix: a site that answers "too busy" (429, 502, 503, 504) is now tried again up to 2 more times, waiting as long as its Retry-After header asks (at most 10 seconds), so busy sites are no longer reported as broken links.

## 1.2.0 - 2026-11-17

- New: `link-check-lite status` checks a list of URLs (a file, or stdin) and prints the status code, redirect target and response time for each one. Checks stay polite: at most 10 at a time, with a timeout.
- New: MCP tool `check_status` does the same job for AI apps.
- Every check result now includes `ms`, the time in milliseconds.
- README: a real status-mode example, and an honest line that points people who need thousands of URLs or no install to our hosted HTTP Status Checker on Apify.

## 1.1.4 - 2026-11-09

- Point Homepage, Documentation, and the MCP Registry websiteUrl at the official product page on [tidybytetools.github.io](https://tidybytetools.github.io/tools/link-check/).
- README: add a clear Links section (Website, Apify cloud version where it exists, Pro on Gumroad) and a short FAQ.

## 1.1.3 - 2026-11-09

- The Python package, the MCP Registry entry and the GitHub Action now all use version 1.1.3. The v1.1.2 GitHub release did not publish to PyPI, because the package version was still 1.1.1.

## Action v1.1.2 - 2026-11-04

- New: a GitHub Action (`action.yml`), now on the GitHub Marketplace. Add `uses: tidybytetools/link-check-lite@v1` to a workflow to check a links file on every push.
- This release only added the action. The Python package stays at 1.1.1 on PyPI.

## 1.1.1 - 2026-11-04

- Fix: installing from the MCP Registry now starts the MCP server. Before, it started the plain command-line tool by mistake.
- New: `link-check-lite mcp` starts the MCP server. `uvx link-check-lite mcp` works too. The old `link-check-lite-mcp` command still works.
- To read a file that is named `mcp`, use `./mcp`.

## 1.1.0 - 2026-11-04

- MCP tool now has safety labels (tool annotations) so AI apps know what it does:
  readOnlyHint true, destructiveHint false, idempotentHint true, openWorldHint true.
- The tool description now says when to use it and when not to.
- Needs mcp 1.10 or newer.

## 1.0.0 - 2026-11-04

- First release.
- Checks a text file of links and shows status codes, broken links and where redirects end up.
- Exit code 1 when any link is broken, so it works in cron jobs and CI.
- Free MCP server, `link-check-lite-mcp`, with one tool, `check_links`.
- You can install it from PyPI with `pip install link-check-lite`.
