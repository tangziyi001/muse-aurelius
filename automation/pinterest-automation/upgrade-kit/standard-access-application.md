# Standard Access Application — Reviewer Copy

## What the app does

ZenPixelWalls Auto Poster connects one Pinterest Business account to one Etsy digital-download shop. It uses Pinterest API v5 to:

1. list boards and reuse or create one public board named “ZenPixelWalls | Phone Wallpapers”;
2. create image Pins from ZenPixelWalls' own wallpaper files;
3. link each Pin to the corresponding live Etsy listing;
4. read a created Pin back for verification; and
5. retrieve Pin analytics so the shop can measure impressions, saves and outbound clicks.

## Why Standard access is required

Trial entities are sandbox entities visible only to the creator. ZenPixelWalls needs Standard access so its product Pins and board are publicly visible and can send Pinterest users to the corresponding Etsy listings. The integration is for the shop's own account only and is not a public SaaS product.

## Who uses it

Only the ZenPixelWalls owner/operator. There are no third-party users, no customer Pinterest accounts and no multi-tenant data model.

## Data handling

- OAuth credentials and tokens are stored locally in operator-controlled files with `0600` permissions.
- Refresh responses are persisted wholesale because Pinterest rotates refresh tokens.
- The app stores Pin IDs, listing IDs, timestamps and aggregate Pin analytics for attribution and duplicate prevention.
- It does not collect Pinterest users' passwords, private messages, payment data or unrelated profile data.
- It does not sell personal data.

## Demonstration

The attached terminal recording shows the actual API integration listing boards, ensuring a board, creating sandbox Pins with `image_base64` media, and reading a Pin back. Credentials and token values are not shown.

## Publishing controls

- Production posting is gated by both valid OAuth tokens and an explicit local Standard-approval flag.
- The queue is idempotent: a listing key already recorded as posted is not posted again.
- Planned cadence is three Pins per day.
- Queue links are taken from Etsy's API `url` field in local listing snapshots; URLs are not fabricated.
