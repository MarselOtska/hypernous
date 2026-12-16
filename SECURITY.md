# Privacy and security

## Public website

The demo is a set of scripted examples. It does not read your screen, use your microphone, control apps, contact a model, collect payments or send analytics. Images, scripts and fonts load from the same site. GitHub Pages serves the files and may log request information under [GitHub's privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement).

Issues are public. Use invented examples. Never share credentials, customer files, screenshots of your inbox, private messages or raw logs.

## Native preview

The native application is separate from the website. Its source is public. The [developer beta](https://github.com/MarselOtska/hypernous/releases/tag/v0.2.0-beta.2) is ad-hoc signed and has no Apple notarization. Verify the SHA-256 checksum before opening the disk image. A checksum verifies file integrity, not developer identity. Inspect the code before building, avoid unofficial downloads, and only grant permissions you understand. See the [security review and open verification work](SECURITY-REVIEW.md).

The app may share content with providers you configure. Local planning alone does not ensure all speech or decision processing stays on your device. Provider processing is not end-to-end encrypted. The preview has not been independently audited.

## Report privately

[Open a private security advisory](https://github.com/MarselOtska/hypernous/security/advisories/new) with a short description, expected behavior, affected version and steps using synthetic data. Please omit personal information and secrets. If you disclosed a credential, revoke it first.
