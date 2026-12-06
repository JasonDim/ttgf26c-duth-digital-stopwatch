# Verification summary: Digital Stopwatch (00:00–59:59) (`tt_um_artemisgouvi_stopwatch`)

GF180MCU (`gf180mcuD`, `gf180mcu_fd_sc_mcu7t5v0`), Tiny Tapeout TTGF26c, 1x1 tile, **10 MHz**.
Local sign-off (DUTh-FET Lab, 2026-12-07): **GO**. Verified design commit: `085e445f631c893bb14c9854ce6d4590963d5479`
(this publication commit adds documentation only).

| Check | Result |
|---|---|
| RTL vs original student RTL | byte-identical (no functional modification) |
| Synthesis / place & route (LibreLane 3.0.14, as used by `tt-gds-action@ttgf26c`) | PASS: 417 logic cells, 25 % utilisation |
| Setup timing, all 9 corners (TT/SS/FF × nom/min/max RC) | worst +15.73 ns (reg→reg +72.42 ns, in→reg +36.20 ns, reg→out +48.97 ns, in→out +15.73 ns) |
| Hold timing, all corners | worst +0.47 ns |
| DRC / LVS / antenna | clean (route DRC 0, Magic DRC 0, LVS 0, antenna 0) |
| Official Tiny Tapeout precheck (local) | 13/13 PASS (incl. GF180 KLayout DRC) |
| RTL simulation (student cocotb tests) | PASS |
| Gate-level simulation (GF180 cells) | PASS |
| Formal equivalence RTL ↔ final netlist (Yosys) | proven 65/65 |
| Datasheet | [datasheet.pdf](datasheet.pdf) |

Files: `STA_AUDIT.md` (path groups per corner, DRV, clock skew), `IO_REQUIREMENTS.md` (external setup/hold per pin),
`precheck_results.md`, `*_results.xml` (cocotb), `supplemental_tests/` (focused sign-off tests, where used),
`VERIFY_local.md` (local run record; paths refer to the verification workstation).

Official GitHub Actions results for the published commit are shown in the repository's **Actions** tab.
