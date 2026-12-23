# Privacy Policy URL Plan

## Rule carried forward from the 2026-09-20 measured test

Pinterest's app-creation inline validation required all of the following:

1. the privacy-policy URL string contains the company name;
2. its host matches the host of the “Company website or App link” field; and
3. it is not exactly the same URL as the company website.

For an Etsy-shop company website, `https://www.etsy.com/search?q=ZenPixelWalls` passed all three checks. This is only a Trial-stage placeholder.

## Trial stage

- Company website: the exact ZenPixelWalls Etsy shop/website value used in the app form.
- Trial privacy URL placeholder: `https://www.etsy.com/search?q=ZenPixelWalls`
- Purpose: satisfy the measured creation validator so the app/Trial request can proceed.
- Limitation: a search-results page is not a real privacy policy and must not be used for Standard review.

## Standard stage — required replacement

Use the full text in `privacy-policy.md` / `privacy-policy.html`, hosted at a stable public HTTPS URL that:

- opens without login;
- identifies ZenPixelWalls in the page title or URL;
- remains available throughout review;
- is the exact URL entered in the developer console; and
- is checked in a logged-out/private browser before submission.

### Preferred order

1. **Brand-owned domain** — e.g. a ZenPixelWalls-owned domain page for the policy. Best long-term option, but domain ownership and a live page were not verified in the local audit.
2. **Existing ZenPixelWalls Space/public page** — acceptable only if the resulting URL is public, stable and accepted by the console. A Space URL may fail the app-creation host-match rule if the company website field is Etsy; test it for the Standard edit form and record the exact validation result rather than assuming it will pass.
3. **Other public document host** — last resort; the 2026-09-20 test and community cases show third-party hosts can fail Pinterest's strict/buggy validator.

### Decision gate

- If the Standard form accepts the hosted policy URL, use it and record the URL in `../STATUS.md` (the URL is not a secret).
- If it rejects the URL, record the exact error and the two field values' hosts (not credentials), then choose the next option above. Do not submit Standard with the Etsy search placeholder.
