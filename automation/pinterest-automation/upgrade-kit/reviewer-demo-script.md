# Reviewer Demo Recording Script

## Goal

Show the real Pinterest API v5 integration working in Trial/Sandbox, without exposing credentials. Target length: 2–4 minutes.

## Before recording

- Use a clean terminal window, large font, no visible `.env`, `env`, `tokens.json`, browser autofill or password manager.
- Confirm tokens exist without opening the token file:

  ```bash
  test -f ~/.config/pinterest-automation/tokens.json && echo "tokens: present (values hidden)"
  ```

- Confirm the queue is valid:

  ```bash
  cd ~/workspace/pinterest-automation
  python3 post_pins.py --dry-run --count 3
  ```

## Recording sequence

1. **Introduce the integration (10 seconds)**
   - Narration/text overlay: “ZenPixelWalls Auto Poster uses Pinterest API v5 to publish the shop's own wallpaper Pins and read them back.”

2. **Start the sandbox demonstration**

   ```bash
   cd ~/workspace/pinterest-automation/upgrade-kit
   PINTEREST_DEMO_CONFIRM=TRIAL_SANDBOX python3 record_demo.py
   ```

3. **Pause on each API stage**
   - Board list returned.
   - Board ensured/created.
   - Up to three sandbox Pins created from live Etsy listing artwork.
   - Last Pin read back successfully.

4. **Show the safety properties (20 seconds)**
   - Point to the output line confirming credentials and token values were not printed.
   - Explain that production posting remains disabled until Standard approval; Trial Pins are sandbox-visible only.

5. **End state**
   - Leave the successful read-back and “Demo complete” lines on screen for several seconds.
   - Stop recording before opening any credential file or developer-console secret field.

## Failure handling

- If OAuth has expired, refresh happens automatically through the stored rotating refresh token; do not show the token response body if it contains token values.
- If the API returns an access-level error, keep the exact error in the recording notes and update `../STATUS.md`; do not repeatedly create demo Pins.
- If demo Pins already exist, the script reports that and avoids duplicates; narrate the existing `demo_posted.json` count without exposing credentials.
