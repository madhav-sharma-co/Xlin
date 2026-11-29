<!--
SPDX-FileCopyrightText: 2026 Axion Co.
SPDX-License-Identifier: CC-BY-4.0
-->

# Release signing procedure

**Status: procedure only. No production release key exists.** CI packages are unsigned and CI never holds a signing key. The maintainer creates and keeps the key and signs `SHA256SUMS` by hand. Claude and CI must not create, store or use it.

## One-time key creation (maintainer, on an offline machine)
1. Create an Ed25519 certification key and a separate signing subkey with an expiry of two years:
   `gpg --quick-generate-key "Xlin Releases <releases@YOUR-DOMAIN>" ed25519 cert 2y`, then add a signing subkey with `gpg --quick-add-key FINGERPRINT ed25519 sign 2y`.
2. Create and print a revocation certificate: `gpg --output revoke.asc --gen-revoke FINGERPRINT`. Store it away from the key.
3. Back up the private key to at least two offline media. Keep the certification key offline; the signing subkey may live on a hardware token.
4. Publish the **public** key and its fingerprint: add `keys/xlin-release.asc` and the fingerprint to `README.md` and `SECURITY.md` in a reviewed PR. Publish the fingerprint in at least one other place the maintainer controls so a repository change cannot silently replace it.

## Each release
1. Download the CI package for the tagged commit and verify it: `sha256sum -c xlin-<release>.tar.zst.sha256`.
2. Sign on the offline machine: `gpg --local-user KEYID --detach-sign --armor -o SHA256SUMS.sig SHA256SUMS` (the same command `scripts/xlin-package --sign KEYID` runs).
3. Attach `SHA256SUMS.sig` to the GitHub release. Never replace an existing asset; publish a new release instead.

## Verifying (users and XlinOS)
`gpg --import xlin-release.asc && gpg --verify SHA256SUMS.sig SHA256SUMS && sha256sum -c SHA256SUMS`
Check the key fingerprint against the independently published one before trusting it.

## Rotation and loss
Rotate before expiry by publishing a new key signed by the old one. If the key is lost or exposed, publish the revocation certificate, announce it in the release notes and `SECURITY.md`, and re-sign the current release with a new key.
