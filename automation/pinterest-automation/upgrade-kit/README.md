# Pinterest Standard Upgrade Kit — ZenPixelWalls

Purpose: once Trial access is actually granted and OAuth tokens exist, submit the Standard-access upgrade with no further copywriting or demo preparation.

## Submission sequence

1. **Verify the app record in the developer console**
   - App name, App ID, current access level, exact status banner, redirect URI, company website and privacy-policy URL.
   - Do not proceed on the assumption that the September 2026 Trial request was approved; the local audit found no credentials or tokens.

2. **Complete one-time OAuth**
   - Use `../oauth.py` to generate the authorization URL after the App ID, App Secret and redirect URI are securely configured.
   - Required scopes: `boards:read, boards:write, pins:read, pins:write`.
   - Exchange the one-time code and confirm `~/.config/pinterest-automation/tokens.json` exists with mode `600`. Never paste token values into the submission or a recording.

3. **Run the sandbox demo**
   - Read `reviewer-demo-script.md` first.
   - Run `record_demo.py` only with `PINTEREST_DEMO_CONFIRM=TRIAL_SANDBOX`.
   - Record the terminal at a readable font size; pause on the board list, board creation/selection, three pin creations and one pin read-back.
   - Keep the recording free of the env file, token JSON, App Secret and browser password fields.

4. **Replace the Trial privacy placeholder**
   - Trial creation may use the measured Etsy-search placeholder described in `privacy-policy-url-plan.md`.
   - Before Standard submission, replace it with the hosted full text in `privacy-policy.md` / `privacy-policy.html` and verify the URL opens without login.

5. **Submit the upgrade from the app card**
   - Copy fields from `app-profile.md` and `standard-access-application.md`.
   - Upload the terminal recording.
   - Record the submission date and any reviewer response in `../STATUS.md`; do not create `~/.config/pinterest-automation/standard_approved` until Pinterest explicitly grants Standard access.

6. **Go-live checks after approval**
   - Touch `~/.config/pinterest-automation/standard_approved` only after explicit approval.
   - Run `python3 ../post_pins.py --dry-run` and inspect the first three queued items.
   - Run one controlled batch of three pins, verify the board and pin links publicly, then let the daily job continue at three per day.

## Files

- `app-profile.md` — console fields and use-case copy.
- `standard-access-application.md` — reviewer-facing application text.
- `reviewer-demo-script.md` — recording storyboard and narration.
- `record_demo.py` — safe Trial/Sandbox API demonstration.
- `privacy-policy.md` / `privacy-policy.html` — full policy text/page.
- `privacy-policy-url-plan.md` — Trial placeholder and Standard URL decision tree.
- `board-and-queue-plan.md` — board, queue, cadence and measurement plan.
