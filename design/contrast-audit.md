# PHYCUS design contrast audit

Generated with `design/tools/contrast_audit.py` (WCAG 2.x relative luminance; thresholds AA normal 4.5, AA large 3, AAA 7).
Text sizes on PHYCUS are mostly body/small, so **AA normal (4.5) is the pass bar**; AAA is informational. Gradient header backgrounds are checked at every stop.
Suggested replacements keep hue and saturation and shift HSL lightness the minimum amount to reach 4.5.

Caveats: the `make_designs.py` rows come from the five generated palettes; `design/*` rows come from each fork branch tip. Branches that use other variable names are audited with the JSON pair lists in `design/tools/pairs/` (pairs chosen from the variables each template defines; verify against actual usage). Suggestions change only the foreground; when the background gradient or accent is the problem (e.g. `on-accent/accent`, light gradient stop), darkening the background may keep the look better than recoloring the text. Colors with alpha (`rgba`) and non-text UI components are not checked unless listed.

Reproduce: `python design/tools/contrast_audit.py <template.html>` (exit code 1 if any AA normal failure). `pytest design/tools`.

## Summary

| Design | Pairs checked | AA normal failures | AAA failures | Status |
|---|--:|--:|--:|---|
| banyan (make_designs.py) | 20 | 0 | 8 | PASS |
| ripe-fig (make_designs.py) | 23 | 2 | 7 | FAIL |
| canopy (make_designs.py) | 20 | 0 | 6 | PASS |
| night-forest (make_designs.py) | 20 | 1 | 5 | FAIL |
| herbarium (make_designs.py) | 17 | 2 | 9 | FAIL |
| design/aerial-roots @ 6cd6e63 | 12 | 0 | 0 | PASS |
| design/banyan @ 5513f38 | 20 | 0 | 8 | PASS |
| design/canopy @ 9add89b | 20 | 0 | 6 | PASS |
| design/fig-wasp @ 9ccd4f9 [pairs: tools/pairs/fig-wasp.json] | 17 | 0 | 7 | PASS |
| design/herbarium @ 45244a6 | 17 | 0 | 4 | PASS |
| design/high-contrast-ink @ eeea767 [pairs: tools/pairs/high-contrast-ink.json] | 9 | 0 | 1 | PASS |
| design/night-forest @ 96ef12a | 20 | 1 | 3 | FAIL |
| design/ripe-fig @ 7f90d92 | 23 | 0 | 4 | PASS |
| design/strangler-network @ ac4b525 [pairs: tools/pairs/strangler-network.json] | 9 | 0 | 3 | PASS |
| design/terracotta-sycamore @ a389ef0 [pairs: tools/pairs/terracotta-sycamore.json] | 14 | 0 | 8 | PASS |

## banyan (make_designs.py)

| Pair | fg | bg | Ratio | AA normal (4.5) | AA large (3) | AAA (7) |
|---|---|---|---:|:--:|:--:|:--:|
| ink/bg | `#1f2a22` | `#f5f1e6` | 13.17 | PASS | PASS | PASS |
| ink/card | `#1f2a22` | `#fffdf7` | 14.62 | PASS | PASS | PASS |
| muted/bg | `#5f6b5f` | `#f5f1e6` | 4.96 | PASS | PASS | FAIL |
| muted/card | `#5f6b5f` | `#fffdf7` | 5.50 | PASS | PASS | FAIL |
| link/bg | `#2f6b3f` | `#f5f1e6` | 5.65 | PASS | PASS | FAIL |
| link/card | `#2f6b3f` | `#fffdf7` | 6.26 | PASS | PASS | FAIL |
| h2/bg | `#1f3d2b` | `#f5f1e6` | 10.57 | PASS | PASS | PASS |
| hdr-ink/hdr-bg (stop 1) | `#f5f1e6` | `#1f3d2b` | 10.57 | PASS | PASS | PASS |
| hdr-ink/hdr-bg (stop 2) | `#f5f1e6` | `#2c5a3c` | 7.06 | PASS | PASS | PASS |
| hdr-link/hdr-bg (stop 1) | `#f1d58a` | `#1f3d2b` | 8.31 | PASS | PASS | PASS |
| hdr-link/hdr-bg (stop 2) | `#f1d58a` | `#2c5a3c` | 5.55 | PASS | PASS | FAIL |
| hdr-stat/hdr-bg (stop 1) | `#f1d58a` | `#1f3d2b` | 8.31 | PASS | PASS | PASS |
| hdr-stat/hdr-bg (stop 2) | `#f1d58a` | `#2c5a3c` | 5.55 | PASS | PASS | FAIL |
| notice-ink/notice-bg | `#4a3a12` | `#f9efd2` | 9.61 | PASS | PASS | PASS |
| badge-ink/badge-bg | `#1f3d2b` | `#e3ecdf` | 9.84 | PASS | PASS | PASS |
| lic-ink/lic-bg | `#5c430c` | `#f4e4b8` | 7.35 | PASS | PASS | PASS |
| none-ink/none-bg | `#7a2a1a` | `#f3d6cf` | 7.05 | PASS | PASS | PASS |
| th-ink/th-bg | `#1f3d2b` | `#eef2e8` | 10.51 | PASS | PASS | PASS |
| on-accent/accent | `#1f2a22` | `#c99a2e` | 5.77 | PASS | PASS | FAIL |
| btn-ink/card | `#7a5a12` | `#fffdf7` | 6.26 | PASS | PASS | FAIL |

No AA normal failures.

## ripe-fig (make_designs.py)

| Pair | fg | bg | Ratio | AA normal (4.5) | AA large (3) | AAA (7) |
|---|---|---|---:|:--:|:--:|:--:|
| ink/bg | `#2a1a25` | `#fbf6f3` | 15.38 | PASS | PASS | PASS |
| ink/card | `#2a1a25` | `#ffffff` | 16.50 | PASS | PASS | PASS |
| muted/bg | `#6f5d68` | `#fbf6f3` | 5.69 | PASS | PASS | FAIL |
| muted/card | `#6f5d68` | `#ffffff` | 6.10 | PASS | PASS | FAIL |
| link/bg | `#7b3f6e` | `#fbf6f3` | 7.05 | PASS | PASS | PASS |
| link/card | `#7b3f6e` | `#ffffff` | 7.56 | PASS | PASS | PASS |
| h2/bg | `#4a1f3d` | `#fbf6f3` | 12.59 | PASS | PASS | PASS |
| hdr-ink/hdr-bg (stop 1) | `#fff5f7` | `#4a1f3d` | 12.64 | PASS | PASS | PASS |
| hdr-ink/hdr-bg (stop 2) | `#fff5f7` | `#7b3f6e` | 7.07 | PASS | PASS | PASS |
| hdr-ink/hdr-bg (stop 3) | `#fff5f7` | `#9c5a86` | 4.66 | PASS | PASS | FAIL |
| hdr-link/hdr-bg (stop 1) | `#f6c9d0` | `#4a1f3d` | 9.12 | PASS | PASS | PASS |
| hdr-link/hdr-bg (stop 2) | `#f6c9d0` | `#7b3f6e` | 5.11 | PASS | PASS | FAIL |
| hdr-link/hdr-bg (stop 3) | `#f6c9d0` | `#9c5a86` | 3.36 | FAIL | PASS | FAIL |
| hdr-stat/hdr-bg (stop 1) | `#c9e3a8` | `#4a1f3d` | 9.67 | PASS | PASS | PASS |
| hdr-stat/hdr-bg (stop 2) | `#c9e3a8` | `#7b3f6e` | 5.41 | PASS | PASS | FAIL |
| hdr-stat/hdr-bg (stop 3) | `#c9e3a8` | `#9c5a86` | 3.56 | FAIL | PASS | FAIL |
| notice-ink/notice-bg | `#5a2a3a` | `#fcefe9` | 10.21 | PASS | PASS | PASS |
| badge-ink/badge-bg | `#2f4f1f` | `#e8f0dd` | 7.94 | PASS | PASS | PASS |
| lic-ink/lic-bg | `#6b2347` | `#f6dbe2` | 8.25 | PASS | PASS | PASS |
| none-ink/none-bg | `#7a2a1a` | `#fbe0d0` | 7.67 | PASS | PASS | PASS |
| th-ink/th-bg | `#4a1f3d` | `#f6edf1` | 11.77 | PASS | PASS | PASS |
| on-accent/accent | `#ffffff` | `#7b3f6e` | 7.56 | PASS | PASS | PASS |
| btn-ink/card | `#7b3f6e` | `#ffffff` | 7.56 | PASS | PASS | PASS |

**AA normal failures and suggested replacements**

| Pair | Current fg | bg | Ratio | Suggested fg | New ratio |
|---|---|---|--:|---|--:|
| hdr-link/hdr-bg (stop 3) | `#f6c9d0` | `#9c5a86` | 3.36 | `#fdf5f6` | 4.64 |
| hdr-stat/hdr-bg (stop 3) | `#c9e3a8` | `#9c5a86` | 3.56 | `#eff7e6` | 4.53 |

## canopy (make_designs.py)

| Pair | fg | bg | Ratio | AA normal (4.5) | AA large (3) | AAA (7) |
|---|---|---|---:|:--:|:--:|:--:|
| ink/bg | `#16302e` | `#ffffff` | 14.03 | PASS | PASS | PASS |
| ink/card | `#16302e` | `#ffffff` | 14.03 | PASS | PASS | PASS |
| muted/bg | `#5d726f` | `#ffffff` | 5.12 | PASS | PASS | FAIL |
| muted/card | `#5d726f` | `#ffffff` | 5.12 | PASS | PASS | FAIL |
| link/bg | `#1b6b66` | `#ffffff` | 6.28 | PASS | PASS | FAIL |
| link/card | `#1b6b66` | `#ffffff` | 6.28 | PASS | PASS | FAIL |
| h2/bg | `#1b4d4a` | `#ffffff` | 9.52 | PASS | PASS | PASS |
| hdr-ink/hdr-bg (stop 1) | `#16302e` | `#eef6f0` | 12.75 | PASS | PASS | PASS |
| hdr-ink/hdr-bg (stop 2) | `#16302e` | `#ffffff` | 14.03 | PASS | PASS | PASS |
| hdr-link/hdr-bg (stop 1) | `#1b6b66` | `#eef6f0` | 5.71 | PASS | PASS | FAIL |
| hdr-link/hdr-bg (stop 2) | `#1b6b66` | `#ffffff` | 6.28 | PASS | PASS | FAIL |
| hdr-stat/hdr-bg (stop 1) | `#1b4d4a` | `#eef6f0` | 8.64 | PASS | PASS | PASS |
| hdr-stat/hdr-bg (stop 2) | `#1b4d4a` | `#ffffff` | 9.52 | PASS | PASS | PASS |
| notice-ink/notice-bg | `#4d3e0c` | `#fff8dc` | 9.81 | PASS | PASS | PASS |
| badge-ink/badge-bg | `#1b4d4a` | `#e6f2ea` | 8.27 | PASS | PASS | PASS |
| lic-ink/lic-bg | `#5a4508` | `#fdf1c7` | 8.12 | PASS | PASS | PASS |
| none-ink/none-bg | `#7a2a1a` | `#fde2dc` | 7.86 | PASS | PASS | PASS |
| th-ink/th-bg | `#1b4d4a` | `#f4f9f6` | 8.94 | PASS | PASS | PASS |
| on-accent/accent | `#ffffff` | `#1b4d4a` | 9.52 | PASS | PASS | PASS |
| btn-ink/card | `#1b4d4a` | `#ffffff` | 9.52 | PASS | PASS | PASS |

No AA normal failures.

## night-forest (make_designs.py)

| Pair | fg | bg | Ratio | AA normal (4.5) | AA large (3) | AAA (7) |
|---|---|---|---:|:--:|:--:|:--:|
| ink/bg | `#e3ece5` | `#0f1a14` | 14.77 | PASS | PASS | PASS |
| ink/card | `#e3ece5` | `#15241b` | 13.38 | PASS | PASS | PASS |
| muted/bg | `#93a59a` | `#0f1a14` | 6.87 | PASS | PASS | FAIL |
| muted/card | `#93a59a` | `#15241b` | 6.22 | PASS | PASS | FAIL |
| link/bg | `#a3c95a` | `#0f1a14` | 9.39 | PASS | PASS | PASS |
| link/card | `#a3c95a` | `#15241b` | 8.51 | PASS | PASS | PASS |
| h2/bg | `#c5e08c` | `#0f1a14` | 12.24 | PASS | PASS | PASS |
| hdr-ink/hdr-bg (stop 1) | `#e3ece5` | `#20402c` | 9.50 | PASS | PASS | PASS |
| hdr-ink/hdr-bg (stop 2) | `#e3ece5` | `#0f1a14` | 14.77 | PASS | PASS | PASS |
| hdr-link/hdr-bg (stop 1) | `#d98ca0` | `#20402c` | 4.48 | FAIL | PASS | FAIL |
| hdr-link/hdr-bg (stop 2) | `#d98ca0` | `#0f1a14` | 6.97 | PASS | PASS | FAIL |
| hdr-stat/hdr-bg (stop 1) | `#a3c95a` | `#20402c` | 6.04 | PASS | PASS | FAIL |
| hdr-stat/hdr-bg (stop 2) | `#a3c95a` | `#0f1a14` | 9.39 | PASS | PASS | PASS |
| notice-ink/notice-bg | `#d8e3db` | `#1a2a20` | 11.41 | PASS | PASS | PASS |
| badge-ink/badge-bg | `#c5e08c` | `#203527` | 9.01 | PASS | PASS | PASS |
| lic-ink/lic-bg | `#f2c1cd` | `#3a2530` | 8.93 | PASS | PASS | PASS |
| none-ink/none-bg | `#f0a99a` | `#3d2420` | 7.37 | PASS | PASS | PASS |
| th-ink/th-bg | `#c5e08c` | `#1a2c21` | 10.11 | PASS | PASS | PASS |
| on-accent/accent | `#0f1a14` | `#a3c95a` | 9.39 | PASS | PASS | PASS |
| btn-ink/card | `#c5e08c` | `#15241b` | 11.09 | PASS | PASS | PASS |

**AA normal failures and suggested replacements**

| Pair | Current fg | bg | Ratio | Suggested fg | New ratio |
|---|---|---|--:|---|--:|
| hdr-link/hdr-bg (stop 1) | `#d98ca0` | `#20402c` | 4.48 | `#da90a3` | 4.64 |

## herbarium (make_designs.py)

| Pair | fg | bg | Ratio | AA normal (4.5) | AA large (3) | AAA (7) |
|---|---|---|---:|:--:|:--:|:--:|
| ink/bg | `#2b2a26` | `#f4ecd8` | 12.20 | PASS | PASS | PASS |
| ink/card | `#2b2a26` | `#fbf6ea` | 13.32 | PASS | PASS | PASS |
| muted/bg | `#6b6250` | `#f4ecd8` | 5.11 | PASS | PASS | FAIL |
| muted/card | `#6b6250` | `#fbf6ea` | 5.58 | PASS | PASS | FAIL |
| link/bg | `#5d6b3a` | `#f4ecd8` | 4.91 | PASS | PASS | FAIL |
| link/card | `#5d6b3a` | `#fbf6ea` | 5.36 | PASS | PASS | FAIL |
| h2/bg | `#3d3a2c` | `#f4ecd8` | 9.69 | PASS | PASS | PASS |
| hdr-ink/hdr-bg | `#2b2a26` | `#efe4c8` | 11.36 | PASS | PASS | PASS |
| hdr-link/hdr-bg | `#8a6a3b` | `#efe4c8` | 3.95 | FAIL | PASS | FAIL |
| hdr-stat/hdr-bg | `#5d6b3a` | `#efe4c8` | 4.57 | PASS | PASS | FAIL |
| notice-ink/notice-bg | `#4a3c22` | `#f8f0dc` | 9.43 | PASS | PASS | PASS |
| badge-ink/badge-bg | `#3d3a2c` | `#e6e2c8` | 8.74 | PASS | PASS | PASS |
| lic-ink/lic-bg | `#5a4222` | `#ead9b4` | 6.74 | PASS | PASS | FAIL |
| none-ink/none-bg | `#6e2a18` | `#ecd2c4` | 7.26 | PASS | PASS | PASS |
| th-ink/th-bg | `#3d3a2c` | `#efe6cf` | 9.18 | PASS | PASS | PASS |
| on-accent/accent | `#fbf6ea` | `#6e7f4f` | 4.05 | FAIL | PASS | FAIL |
| btn-ink/card | `#4e5c2f` | `#fbf6ea` | 6.72 | PASS | PASS | FAIL |

**AA normal failures and suggested replacements**

| Pair | Current fg | bg | Ratio | Suggested fg | New ratio |
|---|---|---|--:|---|--:|
| hdr-link/hdr-bg | `#8a6a3b` | `#efe4c8` | 3.95 | `#7c5f35` | 4.68 |
| on-accent/accent | `#fbf6ea` | `#6e7f4f` | 4.05 | `#0d0a03` | 4.53 |

## design/aerial-roots @ 6cd6e63

| Pair | fg | bg | Ratio | AA normal (4.5) | AA large (3) | AAA (7) |
|---|---|---|---:|:--:|:--:|:--:|
| ink/bg | `#22262a` | `#fff` | 15.23 | PASS | PASS | PASS |
| ink/card | `#22262a` | `#fff` | 15.23 | PASS | PASS | PASS |
| muted/bg | `#575a52` | `#fff` | 7.02 | PASS | PASS | PASS |
| muted/card | `#575a52` | `#fff` | 7.02 | PASS | PASS | PASS |
| link/bg | `#3d5219` | `#fff` | 8.68 | PASS | PASS | PASS |
| link/card | `#3d5219` | `#fff` | 8.68 | PASS | PASS | PASS |
| h2/bg | n/a | n/a | n/a | n/a | n/a | n/a |
| hdr-ink/hdr-bg | `#f6f3ea` | `#1e2225` | 14.44 | PASS | PASS | PASS |
| hdr-link/hdr-bg | `#d9e3b0` | `#1e2225` | 11.87 | PASS | PASS | PASS |
| hdr-stat/hdr-bg | `#c4d48a` | `#1e2225` | 10.02 | PASS | PASS | PASS |
| notice-ink/notice-bg | `#3b3a2e` | `#ece8d6` | 9.33 | PASS | PASS | PASS |
| badge-ink/badge-bg | n/a | n/a | n/a | n/a | n/a | n/a |
| lic-ink/lic-bg | `#4f3a0c` | `#efe6c8` | 8.66 | PASS | PASS | PASS |
| none-ink/none-bg | `#7a2316` | `#f4d9d1` | 7.55 | PASS | PASS | PASS |
| th-ink/th-bg | n/a | n/a | n/a | n/a | n/a | n/a |
| on-accent/accent | n/a | n/a | n/a | n/a | n/a | n/a |
| btn-ink/card | n/a | n/a | n/a | n/a | n/a | n/a |

Not defined in this template (skipped): h2/bg, badge-ink/badge-bg, th-ink/th-bg, on-accent/accent, btn-ink/card

No AA normal failures.

## design/banyan @ 5513f38

| Pair | fg | bg | Ratio | AA normal (4.5) | AA large (3) | AAA (7) |
|---|---|---|---:|:--:|:--:|:--:|
| ink/bg | `#1f2a22` | `#f5f1e6` | 13.17 | PASS | PASS | PASS |
| ink/card | `#1f2a22` | `#fffdf7` | 14.62 | PASS | PASS | PASS |
| muted/bg | `#5a665a` | `#f5f1e6` | 5.34 | PASS | PASS | FAIL |
| muted/card | `#5a665a` | `#fffdf7` | 5.93 | PASS | PASS | FAIL |
| link/bg | `#2f6b3f` | `#f5f1e6` | 5.65 | PASS | PASS | FAIL |
| link/card | `#2f6b3f` | `#fffdf7` | 6.26 | PASS | PASS | FAIL |
| h2/bg | `#1f3d2b` | `#f5f1e6` | 10.57 | PASS | PASS | PASS |
| hdr-ink/hdr-bg (stop 1) | `#f5f1e6` | `#1f3d2b` | 10.57 | PASS | PASS | PASS |
| hdr-ink/hdr-bg (stop 2) | `#f5f1e6` | `#2c5a3c` | 7.06 | PASS | PASS | PASS |
| hdr-link/hdr-bg (stop 1) | `#f1d58a` | `#1f3d2b` | 8.31 | PASS | PASS | PASS |
| hdr-link/hdr-bg (stop 2) | `#f1d58a` | `#2c5a3c` | 5.55 | PASS | PASS | FAIL |
| hdr-stat/hdr-bg (stop 1) | `#f1d58a` | `#1f3d2b` | 8.31 | PASS | PASS | PASS |
| hdr-stat/hdr-bg (stop 2) | `#f1d58a` | `#2c5a3c` | 5.55 | PASS | PASS | FAIL |
| notice-ink/notice-bg | `#4a3a12` | `#f9efd2` | 9.61 | PASS | PASS | PASS |
| badge-ink/badge-bg | `#1f3d2b` | `#e3ecdf` | 9.84 | PASS | PASS | PASS |
| lic-ink/lic-bg | `#5c430c` | `#f4e4b8` | 7.35 | PASS | PASS | PASS |
| none-ink/none-bg | `#7a2a1a` | `#f3d6cf` | 7.05 | PASS | PASS | PASS |
| th-ink/th-bg | `#1f3d2b` | `#eaefe2` | 10.19 | PASS | PASS | PASS |
| on-accent/accent | `#1f2a22` | `#c99a2e` | 5.77 | PASS | PASS | FAIL |
| btn-ink/card | `#7a5a12` | `#fffdf7` | 6.26 | PASS | PASS | FAIL |

No AA normal failures.

## design/canopy @ 9add89b

| Pair | fg | bg | Ratio | AA normal (4.5) | AA large (3) | AAA (7) |
|---|---|---|---:|:--:|:--:|:--:|
| ink/bg | `#16302e` | `#ffffff` | 14.03 | PASS | PASS | PASS |
| ink/card | `#16302e` | `#ffffff` | 14.03 | PASS | PASS | PASS |
| muted/bg | `#5d726f` | `#ffffff` | 5.12 | PASS | PASS | FAIL |
| muted/card | `#5d726f` | `#ffffff` | 5.12 | PASS | PASS | FAIL |
| link/bg | `#1b6b66` | `#ffffff` | 6.28 | PASS | PASS | FAIL |
| link/card | `#1b6b66` | `#ffffff` | 6.28 | PASS | PASS | FAIL |
| h2/bg | `#1b4d4a` | `#ffffff` | 9.52 | PASS | PASS | PASS |
| hdr-ink/hdr-bg (stop 1) | `#16302e` | `#eef6f0` | 12.75 | PASS | PASS | PASS |
| hdr-ink/hdr-bg (stop 2) | `#16302e` | `#ffffff` | 14.03 | PASS | PASS | PASS |
| hdr-link/hdr-bg (stop 1) | `#1b6b66` | `#eef6f0` | 5.71 | PASS | PASS | FAIL |
| hdr-link/hdr-bg (stop 2) | `#1b6b66` | `#ffffff` | 6.28 | PASS | PASS | FAIL |
| hdr-stat/hdr-bg (stop 1) | `#1b4d4a` | `#eef6f0` | 8.64 | PASS | PASS | PASS |
| hdr-stat/hdr-bg (stop 2) | `#1b4d4a` | `#ffffff` | 9.52 | PASS | PASS | PASS |
| notice-ink/notice-bg | `#4d3e0c` | `#fff8dc` | 9.81 | PASS | PASS | PASS |
| badge-ink/badge-bg | `#1b4d4a` | `#e6f2ea` | 8.27 | PASS | PASS | PASS |
| lic-ink/lic-bg | `#5a4508` | `#fdf1c7` | 8.12 | PASS | PASS | PASS |
| none-ink/none-bg | `#7a2a1a` | `#fde2dc` | 7.86 | PASS | PASS | PASS |
| th-ink/th-bg | `#1b4d4a` | `#f4f9f6` | 8.94 | PASS | PASS | PASS |
| on-accent/accent | `#ffffff` | `#1b4d4a` | 9.52 | PASS | PASS | PASS |
| btn-ink/card | `#1b4d4a` | `#ffffff` | 9.52 | PASS | PASS | PASS |

No AA normal failures.

## design/fig-wasp @ 9ccd4f9 [pairs: tools/pairs/fig-wasp.json]

| Pair | fg | bg | Ratio | AA normal (4.5) | AA large (3) | AAA (7) |
|---|---|---|---:|:--:|:--:|:--:|
| ink/bg | `#1f2a22` | `#fbf6ea` | 13.79 | PASS | PASS | PASS |
| ink/card | `#1f2a22` | `#fffdf8` | 14.62 | PASS | PASS | PASS |
| muted/bg | `#55625a` | `#fbf6ea` | 5.93 | PASS | PASS | FAIL |
| muted/card | `#55625a` | `#fffdf8` | 6.30 | PASS | PASS | FAIL |
| green/bg (link) | `#1f5c43` | `#fbf6ea` | 7.29 | PASS | PASS | PASS |
| green/card | `#1f5c43` | `#fffdf8` | 7.74 | PASS | PASS | PASS |
| coral/bg | `#a8391f` | `#fbf6ea` | 5.95 | PASS | PASS | FAIL |
| coral/card | `#a8391f` | `#fffdf8` | 6.32 | PASS | PASS | FAIL |
| green-deep/green-tint | `#173b2d` | `#dceAd9` | 9.89 | PASS | PASS | PASS |
| coral/coral-tint | `#a8391f` | `#f9ddd3` | 4.99 | PASS | PASS | FAIL |
| ochre-ink/ochre-tint | `#7a5400` | `#f6e3b0` | 5.34 | PASS | PASS | FAIL |
| ink/th-bg | `#1f2a22` | `#f1ebd8` | 12.47 | PASS | PASS | PASS |
| hdr-ink/green-deep | `#fbf6ea` | `#173b2d` | 11.45 | PASS | PASS | PASS |
| hdr-soft/green-deep | `#cfe0d3` | `#173b2d` | 8.97 | PASS | PASS | PASS |
| hdr-link/green-deep | `#f3c77a` | `#173b2d` | 7.80 | PASS | PASS | PASS |
| hdr-stat/green-deep | `#f6a58f` | `#173b2d` | 6.29 | PASS | PASS | FAIL |
| card/green (button) | `#fffdf8` | `#1f5c43` | 7.74 | PASS | PASS | PASS |

No AA normal failures.

## design/herbarium @ 45244a6

| Pair | fg | bg | Ratio | AA normal (4.5) | AA large (3) | AAA (7) |
|---|---|---|---:|:--:|:--:|:--:|
| ink/bg | `#2b2a26` | `#fff` | 14.36 | PASS | PASS | PASS |
| ink/card | `#2b2a26` | `#fff` | 14.36 | PASS | PASS | PASS |
| muted/bg | `#5f5644` | `#fff` | 7.24 | PASS | PASS | PASS |
| muted/card | `#5f5644` | `#fff` | 7.24 | PASS | PASS | PASS |
| link/bg | `#4a5a2a` | `#fff` | 7.53 | PASS | PASS | PASS |
| link/card | `#4a5a2a` | `#fff` | 7.53 | PASS | PASS | PASS |
| h2/bg | `#3d3a2c` | `#fff` | 11.41 | PASS | PASS | PASS |
| hdr-ink/hdr-bg | `#2b2a26` | `#efe4c8` | 11.36 | PASS | PASS | PASS |
| hdr-link/hdr-bg | `#6b4e1f` | `#efe4c8` | 6.07 | PASS | PASS | FAIL |
| hdr-stat/hdr-bg | `#4a5a2a` | `#efe4c8` | 5.96 | PASS | PASS | FAIL |
| notice-ink/notice-bg | `#4a3c22` | `#f8f0dc` | 9.43 | PASS | PASS | PASS |
| badge-ink/badge-bg | `#3d3a2c` | `#e6e2c8` | 8.74 | PASS | PASS | PASS |
| lic-ink/lic-bg | `#5a4222` | `#ead9b4` | 6.74 | PASS | PASS | FAIL |
| none-ink/none-bg | `#6e2a18` | `#ecd2c4` | 7.26 | PASS | PASS | PASS |
| th-ink/th-bg | `#3d3a2c` | `#efe6cf` | 9.18 | PASS | PASS | PASS |
| on-accent/accent | `#fbf6ea` | `#566a34` | 5.55 | PASS | PASS | FAIL |
| btn-ink/card | `#4a5a2a` | `#fff` | 7.53 | PASS | PASS | PASS |

No AA normal failures.

## design/high-contrast-ink @ eeea767 [pairs: tools/pairs/high-contrast-ink.json]

| Pair | fg | bg | Ratio | AA normal (4.5) | AA large (3) | AAA (7) |
|---|---|---|---:|:--:|:--:|:--:|
| ink/bg | `#111812` | `#ffffff` | 18.05 | PASS | PASS | PASS |
| muted/bg | `#3d4a40` | `#ffffff` | 9.33 | PASS | PASS | PASS |
| muted/tint | `#3d4a40` | `#f3f6f2` | 8.56 | PASS | PASS | PASS |
| green/bg (link) | `#0b5a2b` | `#ffffff` | 8.36 | PASS | PASS | PASS |
| green-ink/green | `#ffffff` | `#0b5a2b` | 8.36 | PASS | PASS | PASS |
| ink/badge | `#111812` | `#e4eee3` | 15.16 | PASS | PASS | PASS |
| none-ink/none-bg | `#6b0f0f` | `#fbe8e6` | 10.46 | PASS | PASS | PASS |
| ink/hover | `#111812` | `#e9f0e8` | 15.56 | PASS | PASS | PASS |
| edge/bg (control border, 3:1 non-text) | `#5b685e` | `#ffffff` | 5.86 | PASS | PASS | FAIL |

No AA normal failures.

## design/night-forest @ 96ef12a

| Pair | fg | bg | Ratio | AA normal (4.5) | AA large (3) | AAA (7) |
|---|---|---|---:|:--:|:--:|:--:|
| ink/bg | `#111` | `#fff` | 18.88 | PASS | PASS | PASS |
| ink/card | `#111` | `#fff` | 18.88 | PASS | PASS | PASS |
| muted/bg | `#444` | `#fff` | 9.74 | PASS | PASS | PASS |
| muted/card | `#444` | `#fff` | 9.74 | PASS | PASS | PASS |
| link/bg | `#0b4f2a` | `#fff` | 9.70 | PASS | PASS | PASS |
| link/card | `#0b4f2a` | `#fff` | 9.70 | PASS | PASS | PASS |
| h2/bg | `#0b4f2a` | `#fff` | 9.70 | PASS | PASS | PASS |
| hdr-ink/hdr-bg (stop 1) | `#e3ece5` | `#20402c` | 9.50 | PASS | PASS | PASS |
| hdr-ink/hdr-bg (stop 2) | `#e3ece5` | `#0f1a14` | 14.77 | PASS | PASS | PASS |
| hdr-link/hdr-bg (stop 1) | `#e8a3b4` | `#20402c` | 5.64 | PASS | PASS | FAIL |
| hdr-link/hdr-bg (stop 2) | `#e8a3b4` | `#0f1a14` | 8.77 | PASS | PASS | PASS |
| hdr-stat/hdr-bg (stop 1) | `#a3c95a` | `#20402c` | 6.04 | PASS | PASS | FAIL |
| hdr-stat/hdr-bg (stop 2) | `#a3c95a` | `#0f1a14` | 9.39 | PASS | PASS | PASS |
| notice-ink/notice-bg | `#d8e3db` | `#1a2a20` | 11.41 | PASS | PASS | PASS |
| badge-ink/badge-bg | `#c5e08c` | `#203527` | 9.01 | PASS | PASS | PASS |
| lic-ink/lic-bg | `#f2c1cd` | `#3a2530` | 8.93 | PASS | PASS | PASS |
| none-ink/none-bg | `#f0a99a` | `#3d2420` | 7.37 | PASS | PASS | PASS |
| th-ink/th-bg | `#c5e08c` | `#1a2c21` | 10.11 | PASS | PASS | PASS |
| on-accent/accent | `#0f1a14` | `#a3c95a` | 9.39 | PASS | PASS | PASS |
| btn-ink/card | `#c5e08c` | `#fff` | 1.46 | FAIL | FAIL | FAIL |

**AA normal failures and suggested replacements**

| Pair | Current fg | bg | Ratio | Suggested fg | New ratio |
|---|---|---|--:|---|--:|
| btn-ink/card | `#c5e08c` | `#fff` | 1.46 | `#607e22` | 4.66 |

## design/ripe-fig @ 7f90d92

| Pair | fg | bg | Ratio | AA normal (4.5) | AA large (3) | AAA (7) |
|---|---|---|---:|:--:|:--:|:--:|
| ink/bg | `#2a1a25` | `#fff` | 16.50 | PASS | PASS | PASS |
| ink/card | `#2a1a25` | `#ffffff` | 16.50 | PASS | PASS | PASS |
| muted/bg | `#6f5d68` | `#fff` | 6.10 | PASS | PASS | FAIL |
| muted/card | `#6f5d68` | `#ffffff` | 6.10 | PASS | PASS | FAIL |
| link/bg | `#7b3f6e` | `#fff` | 7.56 | PASS | PASS | PASS |
| link/card | `#7b3f6e` | `#ffffff` | 7.56 | PASS | PASS | PASS |
| h2/bg | `#4a1f3d` | `#fff` | 13.51 | PASS | PASS | PASS |
| hdr-ink/hdr-bg (stop 1) | `#fff5f7` | `#3f1834` | 14.12 | PASS | PASS | PASS |
| hdr-ink/hdr-bg (stop 2) | `#fff5f7` | `#5c2a52` | 10.30 | PASS | PASS | PASS |
| hdr-ink/hdr-bg (stop 3) | `#fff5f7` | `#6a3260` | 8.78 | PASS | PASS | PASS |
| hdr-link/hdr-bg (stop 1) | `#f6c9d0` | `#3f1834` | 10.19 | PASS | PASS | PASS |
| hdr-link/hdr-bg (stop 2) | `#f6c9d0` | `#5c2a52` | 7.43 | PASS | PASS | PASS |
| hdr-link/hdr-bg (stop 3) | `#f6c9d0` | `#6a3260` | 6.34 | PASS | PASS | FAIL |
| hdr-stat/hdr-bg (stop 1) | `#c9e3a8` | `#3f1834` | 10.81 | PASS | PASS | PASS |
| hdr-stat/hdr-bg (stop 2) | `#c9e3a8` | `#5c2a52` | 7.88 | PASS | PASS | PASS |
| hdr-stat/hdr-bg (stop 3) | `#c9e3a8` | `#6a3260` | 6.72 | PASS | PASS | FAIL |
| notice-ink/notice-bg | `#5a2a3a` | `#fcefe9` | 10.21 | PASS | PASS | PASS |
| badge-ink/badge-bg | `#2f4f1f` | `#e8f0dd` | 7.94 | PASS | PASS | PASS |
| lic-ink/lic-bg | `#6b2347` | `#f6dbe2` | 8.25 | PASS | PASS | PASS |
| none-ink/none-bg | `#7a2a1a` | `#fbe0d0` | 7.67 | PASS | PASS | PASS |
| th-ink/th-bg | `#4a1f3d` | `#f6edf1` | 11.77 | PASS | PASS | PASS |
| on-accent/accent | `#ffffff` | `#7b3f6e` | 7.56 | PASS | PASS | PASS |
| btn-ink/card | `#7b3f6e` | `#ffffff` | 7.56 | PASS | PASS | PASS |

No AA normal failures.

## design/strangler-network @ ac4b525 [pairs: tools/pairs/strangler-network.json]

| Pair | fg | bg | Ratio | AA normal (4.5) | AA large (3) | AAA (7) |
|---|---|---|---:|:--:|:--:|:--:|
| ink/bg | `#0e2230` | `#f3f7f6` | 15.07 | PASS | PASS | PASS |
| ink/card | `#0e2230` | `#ffffff` | 16.28 | PASS | PASS | PASS |
| muted/bg | `#475b66` | `#f3f7f6` | 6.58 | PASS | PASS | FAIL |
| muted/card | `#475b66` | `#ffffff` | 7.10 | PASS | PASS | PASS |
| link/bg | `#0a5c72` | `#f3f7f6` | 6.98 | PASS | PASS | FAIL |
| link/card | `#0a5c72` | `#ffffff` | 7.54 | PASS | PASS | PASS |
| think/thbg | `#0a3b3c` | `#e8f1f2` | 10.74 | PASS | PASS | PASS |
| card/btn (button) | `#ffffff` | `#0a4a5a` | 9.81 | PASS | PASS | PASS |
| card/accent | `#ffffff` | `#0e7490` | 5.36 | PASS | PASS | FAIL |

No AA normal failures.

## design/terracotta-sycamore @ a389ef0 [pairs: tools/pairs/terracotta-sycamore.json]

| Pair | fg | bg | Ratio | AA normal (4.5) | AA large (3) | AAA (7) |
|---|---|---|---:|:--:|:--:|:--:|
| ink/limestone | `#2e2a24` | `#fffdf9` | 14.03 | PASS | PASS | PASS |
| ink/sand | `#2e2a24` | `#faf6ee` | 13.23 | PASS | PASS | PASS |
| muted/limestone | `#665c4e` | `#fffdf9` | 6.45 | PASS | PASS | FAIL |
| muted/sand | `#665c4e` | `#faf6ee` | 6.08 | PASS | PASS | FAIL |
| muted/sand-2 | `#665c4e` | `#f1e8d6` | 5.38 | PASS | PASS | FAIL |
| terracotta/limestone (link) | `#9a3f22` | `#fffdf9` | 6.65 | PASS | PASS | FAIL |
| terracotta/sand | `#9a3f22` | `#faf6ee` | 6.27 | PASS | PASS | FAIL |
| terracotta-deep/limestone | `#8a3a20` | `#fffdf9` | 7.64 | PASS | PASS | PASS |
| olive/limestone | `#5b6130` | `#fffdf9` | 6.46 | PASS | PASS | FAIL |
| olive-ink/sand-2 | `#4a5122` | `#f1e8d6` | 6.93 | PASS | PASS | FAIL |
| olive-deep/fig-leaf | `#3b4119` | `#f3dcae` | 8.01 | PASS | PASS | PASS |
| limestone/terracotta (button) | `#fffdf9` | `#9a3f22` | 6.65 | PASS | PASS | FAIL |
| limestone/olive-deep | `#fffdf9` | `#3b4119` | 10.57 | PASS | PASS | PASS |
| limestone/terracotta-dark | `#fffdf9` | `#763018` | 9.37 | PASS | PASS | PASS |

No AA normal failures.
