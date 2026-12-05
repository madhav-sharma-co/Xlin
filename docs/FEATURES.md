<!--
SPDX-FileCopyrightText: 2026 Axion Co.
SPDX-License-Identifier: CC-BY-4.0
-->

# Xlin feature coverage and gaps

An audit of what a modern general-purpose kernel provides, against what Xlin v1.0.0 has. "Configured" means the option is in `config/x86_64/xlin_defconfig` and was confirmed in effect by `xlin-config-check`. "Probed" means a guest test exercised the behaviour in QEMU. Anything else is stated as not done. Nothing here claims physical-hardware behaviour. Kernel options were deliberately **not** changed for v1.0.0: each change needs its own evidence run, and several gaps cannot be tested without hardware.

## Present

| Area | State |
|---|---|
| Boot | UEFI EFI stub, zstd-compressed kernel and initramfs, built-in virtio/ext4 root path, KASLR |
| Modules | signed (SHA-512), zstd-compressed; enforcement via `module.sig_enforce=1`, probed |
| Storage | NVMe, AHCI/SATA, virtio-blk/scsi, USB mass storage, loop; probed in QEMU |
| Filesystems | ext4, FAT/VFAT, tmpfs, squashfs, overlayfs, ISO 9660 built in; btrfs, XFS, exFAT, NTFS3, UDF, FUSE, virtio-fs as modules; probed (NTFS3 read-only) |
| Networking | IPv4/IPv6, virtio-net, e1000e, r8169, tg3, igb, igc; DHCP and ICMP probed on virtual NICs only |
| Containers | all namespaces, cgroups with BPF, user namespaces, seccomp filter, PSI |
| BPF | `BPF_SYSCALL`, cgroup BPF, BTF type information (kernel and modules), unprivileged BPF off by default |
| Security | Yama, Landlock, lockdown LSM (mode `none`), stack protector strong, FORTIFY, hardened usercopy, VMAP_STACK, slab hardening, init-on-alloc, kernel stack offset randomisation, strict /dev/mem, no vsyscall; probed |
| Memory | zram (module), SMP with hotplug, NUMA-capable x86_64 defconfig; SMP and memory scenarios probed |
| Diagnostics | `/proc/config.gz`, kallsyms, magic SysRq, dynamic debug, crash dump and vmcore; panic recovery probed |
| Virtualisation guest | KVM guest, paravirt, kvm-clock, balloon, virtio console and rng |
| Graphics | simpledrm, virtio-gpu, Bochs, framebuffer console; i915 and amdgpu as modules (not tested) |
| TPM | TIS and CRB drivers (not tested without hardware) |

## Dell Latitude 7390 hardware support (built, not tested on hardware)

Chosen from the published specification of the Latitude 7390 (8th-gen Intel U-series, Intel Wi-Fi/Bluetooth or Qualcomm Wi-Fi, Realtek HD audio, Elan touchpad, I2C-HID, Dell WMI hotkeys, USB-C/Thunderbolt 3 via UCSI, SD reader). The real chips are not yet known. Compiled in CI only; "built" does not mean "works".

| Area | Drivers |
|---|---|
| Wi-Fi | iwlwifi/iwlmvm (Intel), ath10k_pci (Qualcomm); needs `linux-firmware` from XlinOS |
| Bluetooth | btusb, hci_uart (QCA), RFCOMM, HIDP |
| Audio | HD-audio Realtek and HDMI codecs, USB audio |
| Input | evdev, HID multitouch, I2C-HID over ACPI, Intel LPSS I2C/GPIO, PS/2 Elantech, Elan I2C |
| Dell platform | dell-laptop, dell-wmi, dell-smbios, dell-smo8800, Intel HID/virtual button |
| Power | suspend, battery, AC, lid/buttons, ACPI video backlight, intel_pstate, intel_idle, package thermal, RAPL |
| Storage and ports | NVMe, SATA, xHCI, USB4/Type-C/UCSI, Realtek SD card reader, USB Ethernet adapters, UVC webcam |
| iwd support | keyring, X.509/PKCS7/PKCS8 and the crypto algorithms iwd needs |

`DELL_RBU` is deliberately off: its default pulls in `FW_LOADER_USER_HELPER`, which Xlin keeps off.

## Maintainer decisions applied (2026-12-05)

| Decision | Setting |
|---|---|
| Transparent hugepages | built, default `madvise` (`TRANSPARENT_HUGEPAGE_MADVISE`): applications that ask get hugepages. `transparent_hugepage=always` on the command line restores the Arch behaviour and the faster page-fault benchmark (measured in CI: about 450 ns with `always` versus about 1080 ns without THP per 4 KiB page, 2.4x) |
| Security module | AppArmor is built in and enabled at boot (`CONFIG_LSM="landlock,lockdown,yama,apparmor,bpf"`); the XlinOS userspace must supply profiles. SELinux is not built |
| Secure Boot | not yet: tests run with Secure Boot off; to be decided after the laptop test |

## Gaps (candidates after v1.0.0, each needs its own change and evidence)

| Gap | Why it is not in v1.0.0 |
|---|---|
| Dell Latitude 7390 hardware (Wi-Fi, Bluetooth, sound, touchpad, backlight, suspend, battery) | drivers are now built (see below) but **none is tested on the real laptop**; only a physical test can close this gap |
| `CONFIG_SECURITYFS`, enforced lockdown | decided off for development; revisit with Secure Boot |
| Secure Boot, measured boot | needs a bootloader decision |
| `MODULE_SIG_FORCE` in the config | enforcement is applied by the launcher instead; a release decision |
| Fuzzing (syzkaller) and KCSAN | not done. KASAN, UBSAN and lockdep now have a separate, non-shipping debug build (`.github/workflows/debug-build.yml`, `config/debug/`), boot-tested once in QEMU |
| kselftest `mm` target and 3 open results | `mm` is not gated (needs a kernel build tree and the run_vmtests.sh environment). exec, ptrace and signal now build; `exec/execveat`, `exec/non-regular` and `ptrace/vmaccess` fail and are recorded as open in `tests/kselftest/expected.txt` |
| Security-update process for the pin | none yet |
| aarch64, other architectures | out of scope |

## Rule for adding features

Change `xlin_defconfig` and `requirements.txt` together, run the full CI (config, build, boot, runtime, kselftest, package, reproducibility) and record the evidence in the PR. Do not weaken a gate to get a green run.
