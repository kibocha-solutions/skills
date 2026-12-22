# Discovery and control

## Discover without launching

1. Inspect the host's exposed browsers, controls and user-supplied tabs. Check the operating system handling HTTPS on the user's desktop. Distinguish a remote shell, container or WSL guest from that desktop.
2. On Linux, use `xdg-settings get default-web-browser` and `xdg-mime query default x-scheme-handler/https`. Resolve desktop registrations, including Flatpak and Snap. Check `flatpak list --app` when available. A missing shell executable alone proves nothing.
3. On macOS, inspect the HTTPS handler through Launch Services and registered applications. On Windows, inspect the HTTPS UserChoice ProgId and registered applications read-only. Use the desktop host inventory when system queries are unavailable. Never change the default.
4. For a desktop connection, use the eligible Chromium default first. If the default is non-Chromium, excluded or cannot meet the requirement, find installed Google Chrome first, then other compatible Chromium browsers such as Edge, Brave or Chromium. Respect explicit choices and exclusions. Verify the actual product behind aliases. Offer a suitable existing signed-in alternative when the preferred candidate lacks access.
5. Select the explicitly named profile, then one bound to a supplied tab, then a uniquely matching authorized identity, then a sole unambiguous existing profile. Confirm through the browser's profile picker or native integration. Never guess from profile order. If the chosen installation has no existing profile, skip it. Avoid first-run setup.

## Inspect host capabilities

| Host | Check before acting |
| --- | --- |
| Claude Code | Check [Claude in Chrome](https://code.claude.com/docs/en/chrome) availability and connected profile. Reuse its managed group. Check tab lifetime before clearing or switching conversations. |
| Codex or ChatGPT | Inspect exposed browser targets and [Chrome integration](https://developers.openai.com/training/walkthroughs/connect-your-apps). Bind the selected desktop tab through the available native tools. Treat the in-app browser as a separate target. |
| Gemini Antigravity | Check the active product and [Chrome profile behavior](https://antigravity.google/docs/ide/separate-chrome-profile/). Verify whether the available browser command controls local Chrome or a separate built-in environment. Check allowed sites. |
| Other hosts | Inspect native tools and their target, consent, tab and disconnect behavior. Use only capabilities the host actually exposes. |

## Match a fallback to the missing capability

1. Check installed versions and supported options. Use existing tools first. Route new installations through Steward and System Init. Obtain permission for persistent configuration or extension changes. Never auto-register a server merely because it is missing.
2. When allowed, consider [Playwright MCP extension mode](https://github.com/microsoft/playwright/blob/main/docs/src/getting-started-mcp.md) with `--extension` for approved existing Chrome or Edge tabs. Confirm the extension connection and selected tab. An ordinary launch can create separate browser state.
3. For diagnostics, consider [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/configuration.md) with supported, consented `--autoConnect` on an already running compatible Chrome. Require user approval in the browser. Never expose a debugging port or weaken browser protections.
4. Use [Playwright connectOverCDP](https://playwright.dev/docs/api/class-browsertype#browser-type-connect-over-cdp) only on a known authorized local Chromium endpoint. Verify context and tab identity. Check protocol limitations and supported options to preserve existing settings. Avoid browser-wide changes. Never scan ports or guess endpoints.
5. Respect [Chrome's default data directory restrictions](https://developer.chrome.com/blog/remote-debugging-port). Never work around them by relaunching against personal data, cloning it or supplying another data directory. Never terminate a running browser to attach.
6. If no supported attachment fits, return to the recovery procedure. For authorized isolated testing only, use project test tooling and the shared browser cache.
