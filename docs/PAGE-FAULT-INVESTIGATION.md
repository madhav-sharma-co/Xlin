<!--
SPDX-FileCopyrightText: 2026 Axion Co.
SPDX-License-Identifier: CC-BY-4.0
-->

# Page-fault cost: why Xlin measured about 2.4x Arch linux-lts

The v1.0.0 performance baseline (`docs/RELEASE-READINESS.md`) showed 1085 ns per 4 KiB page for the first touch of 64 MiB, against 460 ns on Arch linux-lts. This page records the investigation. It is **informational**: one shared GitHub runner, QEMU guests, medians of 9 boots per variant (workflow `Page-fault investigation`, runs 46246057186 and 46365881172, 2026-11-29 and 2026-11-30).

## Result
The difference is transparent hugepages (THP), not a defect.

- The Arch guest boots with THP `[always]`. The Xlin kernel is built **without** THP (`CONFIG_TRANSPARENT_HUGEPAGE` is not set, inherited from upstream's `x86_64_defconfig`), so the guest has no THP setting at all.
- With `always`, the benchmark's 64 MiB are faulted in 2 MiB steps, so the cost per 4 KiB page drops.

| Variant (same host, interleaved) | page-fault, ns per page |
|---|---|
| Xlin as released (no THP built) | 1078 |
| Xlin as released + `init_on_alloc=0` | 1077 |
| Xlin as released + `page_alloc.shuffle=0` | 1090 |
| Xlin as released + `mitigations=off` | 1079 |
| Xlin as released + `transparent_hugepage=always/never` (ignored, no THP built) | 1079 / 1087 |
| Xlin **built with** THP, boot default `always` | **449** |
| Xlin built with THP, `transparent_hugepage=madvise` | 1082 |
| Xlin built with THP, `transparent_hugepage=never` | 1087 |
| Arch linux-lts (THP `always`) | 459 |

So zeroing on allocation, page shuffling and CPU mitigations are not the cause (each within 1% of the baseline), and an Xlin kernel with THP `always` matches Arch on this benchmark.

## Caveats
- This benchmark touches one large anonymous region sequentially, which is the best case for THP. It says nothing about THP's cost in memory use or latency for other workloads.
- The `munmap` numbers varied between runs by more than the effect being studied; they are not used.
- The configuration comparison table in the workflow shows `absent` for every Arch option: the Arch image does not contain `build/.config` without the headers package. Only the boot-time THP state of the Arch guest (read inside the guest) is evidence here.
- Single host, QEMU. Not a hardware measurement.

## Decision for the maintainer
Enabling THP is a configuration decision, not a fix. Options: leave it off (smaller kernel, nothing changes); enable `TRANSPARENT_HUGEPAGE_MADVISE` (applications opt in; no effect on this benchmark); or enable `TRANSPARENT_HUGEPAGE_ALWAYS` (what Arch does and what removes the gap, with the usual memory-bloat trade-off). Any change goes in through the normal rule for adding configuration options, with full CI evidence.
