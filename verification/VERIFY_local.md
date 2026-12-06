# Verification: ttsky-digital-stopwatch

- upstream commit: `6e492ba2a1435bab7e9f2aaabfce3bb9aa932e8d`
- migration commit: `085e445f631c893bb14c9854ce6d4590963d5479` (branch ttgf26c-migration)
- flow: LibreLane 3.0.14, PDK gf180mcuD 54435919abffb937387ec956209f9cf5fd2dfbee (harden/GL), precheck PDK e8daeda7, tt-support-tools 53ac72e
- RTL changes vs upstream: none (byte-identical)

| Step | Result |
|---|---|
| Harden (synth→PnR→signoff, GDS/LEF) | PASS |
| RTL cocotb | PASS — RESULT: PASS  testcases=1 failures=0  (/foss/designs/DUTh_TT |
| Gate-level cocotb (GF180 cells) | PASS — RESULT: PASS  testcases=1 failures=0  (/foss/designs/DUTh_TT |
| Official precheck | PASS — PRECHECK exit=0 testcases=13 failures=0  (/foss/designs/DUTh_TTGF26c_students/builds/ttsky-digital-stopwatch/final/precheck/precheck/reports/results.md) |
| Docs check | PASS |

## Physical / timing

| Metric | Value |
|---|---|
| stdcell_count (excl. fill/tap/endcap via synth) | 859 |
| synth_cell_count | 859 |
| stdcell_area_um2 | 13188.8 |
| die_bbox | 0.0 0.0 346.64 160.72 |
| utilization_stdcell | 0.253791 |
| setup_ws_worst_ns | 15.731807413159185 |
| setup_tns_worst_ns | 0 |
| hold_ws_worst_ns | 0.4705642120264024 |
| hold_tns_worst_ns | 0 |
| setup_vio_count | 0 |
| hold_vio_count | 0 |
| setup_r2r_ws_worst_ns | inf |
| max_slew_vio | 98 |
| max_cap_vio | 1 |
| max_fanout_vio | 0 |
| route_drc_errors | 0 |
| route_wirelength_um | 13256 |
| magic_drc_errors | 0 |
| klayout_drc_errors | n/a |
| lvs_errors | 0 |
| lvs_unmatched | 0 |
| antenna_violating_nets | 0 |
| antenna_violating_pins | 0 |
| illegal_overlaps | 0 |
| xor_diff | n/a |
| lint_errors | 0 |
| lint_warnings | 0 |
| inferred_latches | 0 |
| power_total_W | 0.0003276325296610594 |
| setup_ws[max_ff_n40C_3v60] | 47.31465486662391 |
| hold_ws[max_ff_n40C_3v60] | 0.47696137278636785 |
| setup_ws[max_ss_125C_3v00] | 15.731807413159185 |
| hold_ws[max_ss_125C_3v00] | 2.333840298188149 |
| setup_ws[max_tt_025C_3v30] | 37.912333900916366 |
| hold_ws[max_tt_025C_3v30] | 1.0334285941722838 |
| setup_ws[min_ff_n40C_3v60] | 47.6386055198736 |
| hold_ws[min_ff_n40C_3v60] | 0.4705642120264024 |
| setup_ws[min_ss_125C_3v00] | 16.765348694971657 |
| hold_ws[min_ss_125C_3v00] | 2.310516066093355 |
| setup_ws[min_tt_025C_3v30] | 38.451884542575336 |
| hold_ws[min_tt_025C_3v30] | 1.0227307068490437 |
| setup_ws[nom_ff_n40C_3v60] | 47.49237937343229 |
| hold_ws[nom_ff_n40C_3v60] | 0.4734507919720659 |
| setup_ws[nom_ss_125C_3v00] | 16.296923383173837 |
| hold_ws[nom_ss_125C_3v00] | 2.322413882495546 |
| setup_ws[nom_tt_025C_3v30] | 38.20655544526106 |
| hold_ws[nom_tt_025C_3v30] | 1.0275620645219452 |

Artifacts: `/foss/designs/DUTh_TTGF26c_students/builds/ttsky-digital-stopwatch/final/harden/tt_submission/`
    d64ad1629e288a4c9005e96ae37f487483671185bfd3113507ea7ed1863f92a9  tt_um_artemisgouvi_stopwatch.gds
    fe499372204972d84cfa6f6d3bed44bf323be2e0686c87c96fca6b33e9f82011  tt_um_artemisgouvi_stopwatch.lef
    e186a1ca019ce42bc15d99f10db2ac3e1b5d7808ef39ba455aac2074769af700  tt_um_artemisgouvi_stopwatch.v

## Timing classification

| Item | Result |
|---|---|
| Official TT flow acceptance (setup gate = TT corners, hold = all) | PASS |
| Typical-corner (TT) setup closure @ 10.000 MHz | PASS (WNS +37.91 ns) |
| All-corner setup closure (TT/SS/FF x nom/min/max) | PASS (worst +15.73 ns) |
| All-corner hold closure | PASS (worst +0.47 ns) |
| Estimated max frequency at TT / at all corners (from WNS) | 16.1 MHz / 11.9 MHz |
| Electrical DRV warnings (max slew / cap / fanout) | 98 / 1 / 0 |

| Corner | Setup WS (ns) | Hold WS (ns) |
|---|---|---|
| max_ff_n40C_3v60 | +47.31 | +0.48 |
| max_ss_125C_3v00 | +15.73 | +2.33 |
| max_tt_025C_3v30 | +37.91 | +1.03 |
| min_ff_n40C_3v60 | +47.64 | +0.47 |
| min_ss_125C_3v00 | +16.77 | +2.31 |
| min_tt_025C_3v30 | +38.45 | +1.02 |
| nom_ff_n40C_3v60 | +47.49 | +0.47 |
| nom_ss_125C_3v00 | +16.30 | +2.32 |
| nom_tt_025C_3v30 | +38.21 | +1.03 |

## Supplemental tests (verification workspace only; not part of the patch)
`supplemental_tests/ttsky-digital-stopwatch/test_supp.py` runs against the student's own `test/tb.v`:
- RTL: **PASS 3/3**. Covers seconds counting with the BCD 9→10 carry, 59:59 → 00:00 rollover, pause (display and counter
  frozen), hold-minutes, synchronous clear, rst_n, unused uio (inputs, driven 0), and the **unchanged hardware divider**:
  1 s = 10,000,000 cycles at 10 MHz, fast mode = 1,000,000 cycles.
- GF180 gate level: **PASS 2/2**. The real-divider test is skipped at gate level because it is RTL-only and uses an internal counter.
Acceleration comes only from the design's own `sim_mode` input pin (ui[4]); the RTL divider constants are byte-identical to upstream.
