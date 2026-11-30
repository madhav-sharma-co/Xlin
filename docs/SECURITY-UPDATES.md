<!--
SPDX-FileCopyrightText: 2026 Axion Co.
SPDX-License-Identifier: CC-BY-4.0
-->

# Xlin security-update process for the upstream pin

**Status: proposed, not yet operated.** Xlin pins one upstream release (Linux 6.18.64, `upstream/UPSTREAM.lock`) and takes no automatic updates. This document defines how a newer 6.18 stable release is adopted. It becomes the process once the maintainer approves it. Until then the pin stays at 6.18.64 by the maintainer's decision of 2026-11-26.

## 1. Watch
- Follow the Linux 6.18 longterm series on kernel.org (release announcements on the stable mailing list, and the kernel CNA's CVE announcements).
- Check at least every two weeks and after any widely reported kernel vulnerability. Record the date of each check in the PR or issue that tracks the update.

## 2. Triage
For each new 6.18.x release read the changelog and any CVEs it fixes, and decide:
- **Affects Xlin?** Compare the fixed code with `config/x86_64/xlin_defconfig` and the built `.config`; a fix in a driver or feature that is not built does not affect the kernel.
- **Urgency:** exploitable remotely or from an unprivileged local user: update promptly. Otherwise batch into the next scheduled update.
Write the decision down, including "not affected" ones.

## 3. Adopt a new release
1. Branch `pin/6.18.N` from `main`.
2. Edit `upstream/UPSTREAM.lock`: `source.version`, `source.tag`, `source.tag_object`, `source.commit`, `pin.established`. Take the values from the official repository, never from a mirror or from memory.
3. `scripts/xlin-fetch` then `scripts/xlin-verify --strict` must pass 8 of 8, including the signed-tag check against the pinned signer fingerprint. If the signer ever changes, that is a separate, reviewed change.
4. Open a PR. The full CI must be green: source verification, configuration, build, boot, runtime matrix, kselftest gate, package and reproducibility. Do not edit `tests/kselftest/expected.txt`, allowlists or any gate to get a green run; a changed result needs its own explanation in the PR.
5. Review new Kconfig symbols (`xlin-config-check` reports them) and decide each one explicitly.
6. Update the release notes, `CHANGELOG.md` and `docs/SOURCE-MANAGEMENT.md` (pin table and verification record).

## 4. Release
- Release identity follows the base, for example `6.18.65-xlin`; the Xlin version number increments (v1.0.1 for a pure pin update).
- Packages come only from the tagged commit's CI run (see `docs/PACKAGING-PLAN.md`) and are signed by the maintainer as described in `docs/RELEASE-SIGNING.md`.
- XlinOS adopts the new kernel by updating its own integration manifest; Xlin does not modify XlinOS.

## 5. Rollback and retention
- Every published release stays published; assets are never overwritten or deleted.
- If a new release misbehaves, XlinOS returns to the previous kernel by pinning the previous release in its manifest. Xlin then publishes a fixed release; it does not rewrite the faulty one.
- Keep the previous known-good package until its successor has been used successfully.

## 6. Out of band
A critical vulnerability that is already being exploited may be handled before the next scheduled check: run sections 3 and 4 immediately and skip the batching in section 2.

## Not covered
Backported patches, Xlin-specific kernel patches and non-6.18 series. Any of these needs its own written decision.
