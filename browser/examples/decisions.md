# Decisions

| Situation | Good | Bad |
| --- | --- | --- |
| Private report, default Brave, native control available | Confirm the work profile and use the native connection. | Start in the built-in browser and ask for another login. |
| Public reading leads to a gated export | Preserve progress. Ask “Open the existing Chrome Work profile for this export only, sign in here, or stop?” Wait for the answer. | Try every profile or copy cookies. |
| Helium default, existing Chrome and Edge | Check Chrome first. If only Edge has the approved account, announce the covered switch or ask for the missing grant. | Treat the desktop default as permission to use Helium. |
| Regression test needs anonymous state | Request isolation with other predictable permissions before setup. | Clear personal cookies or start a fresh context without approval. |
| Three new tabs beside a supplied document | Group the three owned tabs, preserve the original and retain the result. | Reorganize the user's window or close the browser. |
| Chrome asks to allow multiple downloads after the first export | Ask by card. “Chrome saved one of three reports. In the reports tab, allow multiple downloads for this site if you agree.” Offer “Allowed, check downloads” and “Skip remaining reports”. Check which files arrived before continuing. | Restart all three downloads or enable automatic downloads globally. |
| A download stalls without a visible prompt | State the symptom. Check for an in-progress download. If user inspection is necessary, ask whether the browser shows a blocked download. | Assert that Chrome refused permission based on a timeout. |
| Chrome shows remote debugging is off and attachment is authorized | Ask by card. “Enable remote debugging in the intended Chrome profile to continue the form test. Skipping leaves the form unfilled.” Offer “Enabled, reconnect” and “Skip the form test”. Prepare test files while waiting, then verify access. | End the task, poll Chrome repeatedly or open another profile. |
| The user omitted a form link | Ask “What is the URL of the form to test?” with a text field. When suggesting known forms, accept a different URL through Other. Validate the destination before navigation. | Offer only Done and Skip, guess a URL or end after reporting the omission. |
