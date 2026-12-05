<!--
SPDX-FileCopyrightText: 2026 Axion Co.
SPDX-License-Identifier: CC-BY-4.0
-->

<p align="center">
  <img src="docs/assets/xlin-logo.png" alt="Xlin" width="460">
</p>

<h3 align="center">The Xlin kernel: a verified, reproducible Linux build for XlinOS</h3>

<p align="center">
  <b>v1.0.0</b> &middot; Linux 6.18.64 base &middot; <code>6.18.64-xlin</code> &middot; x86_64 UEFI &middot; by <b>Axion Co.</b>
</p>

---

**Xlin is the kernel of XlinOS.** It is built from an exact, verified upstream Linux 6.18.64 source pin with Xlin's own configuration, build, packaging and validation workflow. There are no Xlin-specific kernel source patches: the value of Xlin is a known source, a reviewed configuration, a reproducible build and automated evidence for every claim.

## Highlights

| | |
|---|---|
| **Verified source** | Upstream source is pinned by commit and checked before every build; wrong pins are rejected |
| **Reproducible** | Two independent builds are compared byte for byte in CI |
| **Evidence-based** | Config checked against real Kconfig; boot, runtime, storage, network, SMP, memory, stress, reboot, panic-recovery and upstream kselftests run on every change |
| **Hardened** | Signed modules, KASLR, stack protector, FORTIFY, hardened usercopy, Yama, Landlock, lockdown LSM, **AppArmor**, no legacy vsyscall |
| **Modern** | UEFI EFI stub, zstd, namespaces, cgroups, seccomp, BPF with BTF, zram, KVM guest, transparent hugepages (`madvise`) |
| **Laptop-ready (first target: Dell Latitude 7390)** | Intel/Qualcomm Wi-Fi, Bluetooth, HD audio, I2C-HID touchpad, Dell platform drivers, USB-C, SD reader, webcam, suspend, battery and backlight drivers built in |
| **Package** | One signed-ready `tar.zst`: kernel, modules, config, initramfs, `xlin-run` launcher, SBOM, checksums |

## Quick start

```sh
git clone https://github.com/madhav-sharma-co/Xlin.git && cd Xlin
./scripts/xlin-fetch && ./scripts/xlin-verify --strict      # fetch and verify the pinned 6.18.64 source
./scripts/xlin-build --out "$PWD/build/xlin-x86_64" --signing-key "$PWD/dev-key.pem"
```

Dependencies, packaging and the QEMU launcher: [Build and run](docs/XLINOS-DEVELOPMENT.md). A ready package is also attached to each [GitHub release](https://github.com/madhav-sharma-co/Xlin/releases).

## Status

| Area | State |
|---|---|
| QEMU + OVMF (x86_64 UEFI) | Validated in CI |
| Dell Latitude 7390 drivers | Built and boot-tested in CI; **real-laptop test in progress** |
| Other physical hardware | Not validated |
| Release signing, Secure Boot, update channel | Not yet (maintainer decisions pending) |

Xlin v1.0.0 is a development kernel: it is **not declared production-ready**. Known findings and limits: [Release notes](docs/RELEASE-NOTES.md). What is and is not covered: [Feature coverage](docs/FEATURES.md).

## Documentation

See the [documentation index](docs/README.md): build, configuration, architecture, validation, security process, hardware scope.

## Related

- **[XlinOS](https://github.com/madhav-sharma-co/XlinOS)**: the operating system built on this kernel.

## License

Xlin includes upstream Linux kernel source and keeps its original licensing and notices ([licensing](docs/LICENSING.md)). Xlin documentation is CC-BY-4.0; original tools are licensed file by file as marked. "Xlin" and the Xlin logo are identifiers of Axion Co. ([branding](docs/BRAND.md)).
