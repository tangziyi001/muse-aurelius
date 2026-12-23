# Pinterest Developer App Profile — Copy/Paste Draft

## Identity

- **Brand / company name:** ZenPixelWalls
- **App name on file to verify:** ZenPixelWalls auto-poster
- **Business:** Digital phone-wallpaper shop on Etsy
- **Company website / app link:** Use the exact ZenPixelWalls Etsy shop URL shown in the developer console or Etsy Shop Manager. Do not substitute a search URL for the company website field.
- **Support/contact route:** ZenPixelWalls Etsy shop contact route (no separate support mailbox has been verified).

## App description

ZenPixelWalls Auto Poster is a single-business integration used only by ZenPixelWalls to publish its own original phone-wallpaper designs to its own Pinterest Business account. It creates a public board, publishes image Pins with links to the corresponding live Etsy listings, reads Pins back for verification, and retrieves Pin analytics to measure impressions, saves and outbound clicks.

## Use case

- The sole user is the ZenPixelWalls shop owner/operator.
- The app does not offer Pinterest automation to third parties.
- It does not scrape Pinterest, download other users' content, send messages, follow accounts, or automate engagement.
- It publishes only ZenPixelWalls-owned product artwork that is already offered in live Etsy listings.
- Planned production volume is three Pins per day, far below the documented Standard write limit.

## Requested scopes

- `boards:read` — find the existing ZenPixelWalls board and avoid duplicates.
- `boards:write` — create the ZenPixelWalls wallpaper board if it does not exist.
- `pins:read` — verify created Pins and retrieve analytics.
- `pins:write` — publish ZenPixelWalls product Pins.

## Redirect URI

- Register the exact HTTPS redirect URI used for the one-time OAuth exchange.
- Preferred pattern: a dedicated, one-time `https://webhook.site/<uuid>` URL created for this setup, or a controlled HTTPS endpoint owned by the operator.
- The value in the console, local env and authorization URL must match character-for-character.

## Privacy policy fields

- **Trial-stage placeholder:** see `privacy-policy-url-plan.md`; use only to satisfy the measured app-creation validation.
- **Standard-stage URL:** the publicly accessible hosted version of `privacy-policy.html`, verified in a logged-out browser before submission.
