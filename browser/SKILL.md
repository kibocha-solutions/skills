---
name: browser
description: Choose and control a browser for navigation, signed-in sites, browser testing, interactive research, downloads, screenshots, tab groups, profile selection, browser permissions, immediate blocker notifications and recovery from login or connection failures across Claude, Codex, Gemini Antigravity and other hosts.
---

# Browser access

## 1. Decide before opening a page

1. Read [Steward](../steward/SKILL.md) for device defaults, available tools, permissions and cleanup. Apply explicit task directions, supplied tabs, exclusions and host restrictions throughout.
2. Identify the end result and remaining steps. Predict account, extension, local network, file transfer, rendering, viewport, diagnostics and clean-state needs. Use a permitted service connector or source reader when it completes the work without navigation.
3. Compare available environments by ability to finish the workflow, identity continuity, minimum access and disruption. Give the built-in browser no automatic priority. Use it only when enabled, permitted and best suited, for example to inspect public content without exposing personal state.
4. Prefer the operating system's default desktop browser for a likely sign-in, private workspace, subscription or existing extension. Follow [discovery and control](references/connections.md) before selecting a profile. Honor a requested browser or supplied tab first. Resolve conflicts with the user.
5. Exclude Helium from every route unless the user expressly permits it for this task. Never carry that exception forward.
6. Choose the host's native control for the selected environment when capable. Use passive capability information only until access is authorized. Prefer another supported control of the same profile over switching browsers.

## 2. Obtain access early

1. Consult [Steward's browser grants](../steward/references/browser-grants.md) as soon as project or task requirements reveal likely needs. Include foreseeable fallback and isolated testing in the first request when relevant.
2. Present one question card covering only missing permissions. Identify the reason, site, browser, profile alias, actions, impact and duration. Offer individual choices, use of the current browser with user sign-in, and decline. Use a structured chat question if cards are unavailable. Wait for an explicit choice before dependent work. Continue independent work.
3. Reuse matching approvals without another question. Announce covered switches before acting. Honor fresh denials, revocation, host prompts and site restrictions. Browser access alone never authorizes an external submission, purchase, deletion or account change.
4. Use only existing desktop profiles. Never create, copy, reset or substitute a profile, private window, temporary data directory or fresh context to recover access. Allow disposable test isolation only for explicitly approved testing. Keep it separate from personal data.

## 3. Work in the right place

1. Check grants before attachment or inspecting private tabs. Confirm the target origin and visible account or organization before private work, after reconnecting and before consequential actions. Ask when ambiguous. Leave passwords, authentication challenges and browser consent to the user. Never inspect credential stores, export session state or transfer cookies.
2. Reuse the supplied tab for its authorized purpose. Track supplied, inspected and task-created tabs separately. Coordinate ownership with concurrent work before acting. Revalidate ownership and identity when resuming. For every workflow that may open tabs, including exports, specify the task group or fallback before navigation.
3. Reuse or create a named project and task group for task-created tabs whenever supported. Group only those tabs. Otherwise use a dedicated window in that profile if supported and useful, then individually tracked tabs. Preserve user focus, pinned tabs, existing groups and unrelated windows. Never move user tabs without permission.
4. Verify visible results after each meaningful action. Capture only necessary non-sensitive evidence. Follow the project's viewport requirements on owned surfaces and restore any authorized temporary changes.

## 4. Notify the user immediately when blocked

1. Notify the user as soon as progress requires their action, even when the task already has a Steward grant. Do not wait for retries, a status interval or the final report. Use the host's attention channel or question card, or send a direct chat message when neither is available.
2. Identify the browser, site or tab, blocked operation, last verified result and exact prompt or symptom. State the smallest site-specific action needed and how to signal readiness. Distinguish an observed prompt from a suspected cause. Never infer a permission refusal from a timeout alone.
3. Preserve the tab and pause only dependent work. Use the host's manual takeover flow when required. Never dismiss the prompt, change global settings or switch browsers to bypass it. Avoid duplicate reminders while the same request is pending.
4. After the user acts, verify the result before resuming. For multiple downloads, reconcile completed, pending and missing files against the request. Resume only missing work. Honor refusal and report any remaining gap.

## 5. Recover when requirements change

1. Reassess at login walls, unsupported protocols, unavailable controls and changes in the remaining task. Record attempted browser, profile alias, method and outcome without secrets. Do not repeat a failed combination without changed evidence.
2. Preserve the last verified step and unsaved work. Check whether an action succeeded before any retry. Never replay a submission blindly.
3. Distinguish a technical limitation from a refusal. Never route around denial. For technical failure, check another supported method on the same profile, then identify another eligible existing browser or profile likely to have access or support interactive sign-in. Never probe unrelated accounts.
4. Return to section 2 before a switch. Offer concrete candidates and request only the missing scope. If approved, open the existing profile, navigate via a safe destination, verify identity and resume the unfinished step. If declined, respect that boundary. Offer user takeover where viable.
5. If no permitted route remains, report the last verified result, exact obstacle, attempted methods and smallest user action needed.

## 6. Verify and release

- Confirm the requested result and correct identity without exposing private details.
- Retain results and pending handoffs. Close only disposable task tabs and approved test resources. Release automation without closing the user's browser.
- Release task grants at completion. Report material switches, retained tabs, incomplete checks and blockers.

Consult [contrasting decisions](examples/decisions.md) for mixed workflows.
