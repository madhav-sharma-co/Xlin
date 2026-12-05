<!--
SPDX-FileCopyrightText: 2026 Axion Co.
SPDX-License-Identifier: CC-BY-4.0
-->

# Changelog

All notable changes to Xlin are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/).

## [Unreleased]

### Changed
- Repository cleanup: new README and documentation index (`docs/README.md`), `docs/BRAND.md`; removed the finished investigation documents (XTILE-CPUID, page-fault) and the v1.0.0 checklist from the tree (kept in git history).

### Changed
- Maintainer decisions: transparent hugepages built with default `madvise`; AppArmor built in and enabled (`CONFIG_LSM=landlock,lockdown,yama,apparmor,bpf`). Runtime probes added for both. Secure Boot deferred until after the laptop test.

### Added
- Dell Latitude 7390 hardware support block (Wi-Fi, Bluetooth, audio, input, Dell platform, power, USB-C, SD reader, webcam, iwd crypto) in `xlin_defconfig` and `requirements.txt`, with the Kconfig parent symbols they need. Built in CI; not tested on the real laptop. `DELL_RBU` set off. Three Dell "not a Dell system" log lines allowlisted for the QEMU runtime test.

### Added
- Non-shipping debug build (`debug-build.yml`, `config/debug/x86_64-debug.fragment`): KASAN, UBSAN and lockdep on top of the Xlin configuration (including BTF), built and booted once in QEMU; a sanitiser report fails that job. Never packaged or released.

### Changed
- Enabled BTF (`DEBUG_INFO_BTF`, with toolchain-default DWARF) for BPF tooling. `pahole` (package `dwarves`) is now a build dependency; modules are installed stripped (`INSTALL_MOD_STRIP=1`) so debug info does not bloat the modules tarball. Measured in CI: bzImage 12,174,336 -> 13,784,064 bytes, modules 9,729,036 -> 10,928,713 bytes, build time unchanged within noise.

### Added
- Process documents: `docs/SECURITY-UPDATES.md` (proposed upstream-pin update, rollback and retention process), `docs/RELEASE-SIGNING.md` (offline release-key procedure) and `docs/HARDWARE-SCOPE.md` (first-laptop questionnaire). Procedures only: no key exists and no update has been made under them.

## [1.0.0]

Xlin Kernel v1.0.0: a development kernel for QEMU + OVMF (the foundation for XlinOS). Not validated on physical hardware; not production-ready.

### Added
- Reproducible build (`scripts/xlin-build --signing-key`, deterministic modules tarball, reproducibility manifest) and the "Reproducible build" workflow: two independent builds with a fixed key give identical bzImage, System.map, config, modules and vmlinux.
- Release packaging (`scripts/xlin-package`): kernel, signed modules, config, System.map, minimal initramfs, `xlin-run`, SOURCE-PIN, SBOM, SHA256SUMS and a reproducibility manifest; `scripts/xlin-dev-key` for development keys (never a release key).
- `scripts/xlin-run`: QEMU + OVMF launcher with module-signature enforcement by default and ext4 root-disk boot.
- `modules-enforce` runtime scenario, upstream kselftest coverage (60 programs, gated against `tests/kselftest/expected.txt`) and informational performance micro-benchmarks against Arch `linux-lts`.
- `docs/XLINOS-DEVELOPMENT.md`, `docs/FEATURES.md`, release notes, readiness report, checklist and physical test plan; CONTRIBUTING.md and SECURITY.md; release workflow.

### Changed
- Hardened runtime validation tests (PR #7) and reconciled the release documents with the final implementation. README rewritten.
- Decisions recorded: module loading and `MODULE_SIG_FORCE` unchanged (enforcement tested and applied by `xlin-run`), lockdown mode `none` for development, `CONFIG_SECURITYFS` unset, pin kept at 6.18.64.

### Known findings
- W-X-CPA-ITS: EXPLAINED-UPSTREAM. XTILE-CPUID: EXPLAINED-OPEN. Both are reported on every affected boot.

### Added

- Added SMP/CPU-hotplug, timer, memory-management and deliberate panic/recovery QEMU runtime scenarios. Hardened guest helper failure handling and made panic recovery verify its scratch-disk marker before and after reboot. Added exFAT image creation and runtime filesystem coverage where CI can mount the image; QEMU-only evidence, not bare-metal validation.
- TCG evidence corrected: the unsupported "1 of 56" / "1 of 136" TCG counts replaced by 0 of 248 TCG boots across 31 runs (per-boot logs); "43" clarified as 43 boot events. XTILE-CPUID stays EXPLAINED-OPEN.
- XTILE-CPUID finding text and docs updated with the reproduced forced mechanism (guest max CPUID leaf 0x1c with AMX advertised), AMX functional results and limits; status stays EXPLAINED-OPEN, original 8573C failure not reproduced; see docs/XTILE-CPUID-INVESTIGATION.md.
- Known finding W-X-CPA-ITS reclassified EXPLAINED-UPSTREAM (upstream commit ea6fd393cb9e); still reported as a finding, evidence and limitations kept, no upstream report sent; XTILE-CPUID stays EXPLAINED-OPEN.
- Expanded runtime validation (Phase B Step 6): probe table mapped to kernel options, guest suites, host runner with boot matrix, repeats and flake rate, device/filesystem/module (kmod) scenarios, kernel-log allowlist and known-findings tiers (an open W^X finding stays visible, never a clean pass), informational measurements, optional non-gating Arch `linux-lts` baseline. QEMU only; see `docs/RUNTIME-VALIDATION.md`.
- Xlin Source Pin: `upstream/UPSTREAM.lock` pins Linux 6.18.64 (commit `fd7cfd39c88596fec816639ad83cbf3e9d316372`, signed tag `v6.18.64`).
- Xlin Fetch (`scripts/xlin-fetch`): retrieves exactly the pinned source into an ignored directory.
- Xlin Verify (`scripts/xlin-verify`): reports source identity and, separately, authenticated provenance.
- Negative tests (`tests/negative.sh`) and the "Source verification" GitHub Actions workflow.
- `docs/ARCHITECTURE.md` and `docs/SOURCE-MANAGEMENT.md`; `LICENSES/CC-BY-4.0.txt`.

- Xlin Kernel configuration for x86_64 UEFI (`config/x86_64/xlin_defconfig`, a 137-setting fragment over the upstream x86_64 defconfig), `requirements.txt` with the source of each requirement, and `docs/CONFIGURATION.md`.
- `scripts/xlin-config-check` (static and full real-kconfig modes), `tests/config-negative.sh` and the "Kernel configuration" workflow, which also compares against Arch's `linux-lts` config as an informational reference.
- `LICENSES/GPL-2.0-only.txt` and the provenance record for configuration files in `docs/LICENSING.md`.

- Xlin Build (`scripts/xlin-build`), `tests/build-negative.sh`, the "Kernel build" workflow and `docs/BUILD.md`: the pinned Linux 6.18.64 compiles with the approved configuration (`6.18.64-xlin`; bzImage 11.9 MiB; 39 modules, 9.5 MiB; 0 warnings; 12-15 min on 4 vCPUs). Build validation only: not booted, not a release.

- Xlin boot test: `scripts/xlin-initramfs`, `scripts/xlin-boot-test`, `tests/boot/` (`/init`, `xlin-pass`), `tests/boot-selftest.sh`, `tests/boot-negative.sh`, a "boot-test" job in the "Kernel build" workflow and `docs/BOOT-TEST.md`. The built kernel `6.18.64-xlin` boots under UEFI (OVMF) in QEMU, runs `/init` and reaches an interactive serial shell, exit status 0, in 3.5 s (three independent CI runs). QEMU only: not Xlin Boot, not physical hardware.
- `xlin-build` records the `bzImage` SHA-256 in `build-report.env`; the boot job checks it.

### Fixed
- Found by the first real kconfig run: upstream's defconfig has no framebuffer, so the console group needed `FB` and `DRM_FBDEV_EMULATION`; the legacy uevent helper is now turned off through `UEVENT_HELPER` (its path symbol does not exist otherwise).

### Changed
- Documentation is licensed `CC-BY-4.0`; `docs/LICENSING.md` now describes the file-by-file policy.

The kernel has been built in CI and boots in QEMU + OVMF; it has not been tested on physical hardware.
