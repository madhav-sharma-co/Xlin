<!--
SPDX-FileCopyrightText: 2026 Axion Co.
SPDX-License-Identifier: CC-BY-4.0
-->

# First-laptop hardware scope (to be filled in by the maintainer)

`docs/FEATURES.md` lists Wi-Fi, Bluetooth, sound and laptop power management as gaps because each needs real hardware to choose and test. This page records the machine so those gaps can be closed with evidence. It is a questionnaire, not a decision: **nothing here is configured until the answers exist and a change passes CI.**

Collect the data on the laptop (Linux live system or the installed OS) and paste it below.

| Item | How to get it | Answer |
|---|---|---|
| Make and model | label / `cat /sys/class/dmi/id/product_name` | |
| CPU | `lscpu` | |
| Firmware version, Secure Boot state | `cat /sys/class/dmi/id/bios_version`, `bootctl status` | |
| GPU and driver | `lspci -nnk \| grep -A3 -E 'VGA\|3D\|Display'` | |
| Wi-Fi chip, driver, firmware file | `lspci -nnk \| grep -A3 Network`, `dmesg \| grep -i firmware` | |
| Bluetooth chip | `lsusb`, `dmesg \| grep -i bluetooth` | |
| Audio codec and driver | `lspci -nnk \| grep -A3 -i audio` | |
| Touchpad, keyboard, backlight | `cat /proc/bus/input/devices`, `ls /sys/class/backlight` | |
| Storage controller | `lspci -nnk \| grep -A3 -i -E 'nvme\|sata'` | |
| Ethernet (if any) | `lspci -nnk \| grep -A3 Ethernet` | |
| Battery and power | `ls /sys/class/power_supply` | |
| Suspend mode | `cat /sys/power/mem_sleep` | |

## What happens next
1. For each driver found, one PR adds the required `CONFIG_` symbols to `config/x86_64/xlin_defconfig` and `requirements.txt` together, with the full CI evidence (`docs/FEATURES.md`, "Rule for adding features").
2. Firmware blobs are not part of Xlin. Record which are needed and their licences for XlinOS to package (`linux-firmware` in an Arch base).
3. The physical test in `docs/PHYSICAL-TEST-PLAN.md` is run on this machine; results are recorded for this machine only.
