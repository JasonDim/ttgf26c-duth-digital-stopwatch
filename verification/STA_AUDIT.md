# All-corner STA audit: tt_um_artemisgouvi_stopwatch

Netlist `/foss/designs/DUTh_TTGF26c_students/builds/ttsky-digital-stopwatch/final/harden/runs/wokwi/final/nl/tt_um_artemisgouvi_stopwatch.nl.v`, SDC `/foss/designs/DUTh_TTGF26c_students/builds/ttsky-digital-stopwatch/final/harden/runs/wokwi/final/sdc/tt_um_artemisgouvi_stopwatch.sdc` (LibreLane/TT generic constraints), propagated clocks, SPEF per RC corner.

Setup (max) worst slack ns [violating endpoints / endpoints] per path group:

| Corner | reg→reg | in→reg | reg→out | in→out | Hold worst | Hold TNS | DRV slew/cap/fanout | Unconstr. | Clk insertion min/max, skew |
|---|---|---|---|---|---|---|---|---|---|
| nom_tt_025C_3v30 | +86.45 [0/40] | +58.59 [0/40] | +64.62 [0/8] | +38.21 [0/8] | +1.03 | +0.00 | 0/1/0 | 0 | 0.92/1.03, 0.11 |
| min_tt_025C_3v30 | +86.65 [0/40] | +58.87 [0/40] | +64.82 [0/8] | +38.45 [0/8] | +1.02 | +0.00 | 0/1/0 | 0 | 0.92/1.02, 0.11 |
| max_tt_025C_3v30 | +86.22 [0/40] | +58.26 [0/40] | +64.39 [0/8] | +37.91 [0/8] | +1.03 | +0.00 | 0/1/0 | 0 | 0.93/1.04, 0.11 |
| nom_ss_125C_3v00 | +72.86 [0/40] | +36.84 [0/40] | +49.41 [0/8] | +16.30 [0/8] | +2.32 | +0.00 | 98/1/0 | 0 | 1.77/1.98, 0.21 |
| min_ss_125C_3v00 | +73.22 [0/40] | +37.36 [0/40] | +49.78 [0/8] | +16.77 [0/8] | +2.31 | +0.00 | 87/1/0 | 0 | 1.76/1.97, 0.21 |
| max_ss_125C_3v00 | +72.42 [0/40] | +36.20 [0/40] | +48.97 [0/8] | +15.73 [0/8] | +2.33 | +0.00 | 98/1/0 | 0 | 1.79/2.01, 0.22 |
| nom_ff_n40C_3v60 | +92.23 [0/40] | +67.80 [0/40] | +71.07 [0/8] | +47.49 [0/8] | +0.47 | +0.00 | 0/1/0 | 0 | 0.55/0.62, 0.07 |
| min_ff_n40C_3v60 | +92.34 [0/40] | +67.97 [0/40] | +71.18 [0/8] | +47.64 [0/8] | +0.47 | +0.00 | 0/1/0 | 0 | 0.55/0.61, 0.06 |
| max_ff_n40C_3v60 | +92.09 [0/40] | +67.60 [0/40] | +70.94 [0/8] | +47.31 [0/8] | +0.48 | +0.00 | 0/1/0 | 0 | 0.56/0.63, 0.07 |

Setup TNS (ns) per group, worst corner:

- reg2reg: +0.000
- in2reg: +0.000
- reg2out: +0.000
- in2out: +0.000

Critical paths (setup) at the worst corner per group:

- reg2reg: +72.420 ns @ max_ss_125C_3v00: `_672_` → `_678_`
- in2reg: +36.204 ns @ max_ss_125C_3v00: `ui_in[4]` → `_678_`
- reg2out: +48.968 ns @ max_ss_125C_3v00: `_672_` → `uo_out[1]`
- in2out: +15.732 ns @ max_ss_125C_3v00: `ui_in[4]` → `uo_out[3]`
