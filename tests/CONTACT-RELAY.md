# European Birch contact relay (staging)
The existing website remains unchanged. This branch adds a tested adapter only. It must not be enabled without a staging Worker, approved Turnstile credentials, an end-to-end labeled test received in the authorized work inbox, and record of the privacy/retention configuration. The browser only sees the relay URL and public spam-check key; never put the mail token or mail service URL in the website.
Run `node --test tests/contact-delivery.test.mjs`.
The original phone fallback remains available. No automatic retries; an uncertain result preserves entered fields and displays the reference.
