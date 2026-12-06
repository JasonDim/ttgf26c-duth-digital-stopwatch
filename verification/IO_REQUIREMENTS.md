# External I/O timing requirements: tt_um_artemisgouvi_stopwatch (clock period 100 ns)

Setup req = how long before the capturing rising clk edge (at the tile pin) the input must be stable; hold req = how long after (negative = may change before the edge). Values are worst over 9 corners; also shown for TT.

| Input | Setup req worst (ns) [corner] | Setup req TT (ns) | Hold req worst (ns) | Setup endpoint |
|---|---|---|---|---|
| ena | unconnected / no register path | | | |
| rst_n | 17.11 [max_ss_125C_3v00] | 8.54 | -0.53 | _678_/D |
| ui_in[0] | 22.31 [max_ss_125C_3v00] | 11.06 | -0.38 | _686_/D |
| ui_in[1] | 17.84 [max_ss_125C_3v00] | 8.91 | -0.58 | _678_/D |
| ui_in[2] | 55.21 [max_ss_125C_3v00] | 37.56 | -1.46 | uo_out[5] |
| ui_in[3] | 37.19 [max_ss_125C_3v00] | 28.73 | -22.12 | uo_out[5] |
| ui_in[4] | 64.27 [max_ss_125C_3v00] | 42.09 | -2.31 | uo_out[3] |
| ui_in[5] | unconnected / no register path | | | |
| ui_in[6] | unconnected / no register path | | | |
| ui_in[7] | unconnected / no register path | | | |
| uio_in[0] | unconnected / no register path | | | |
| uio_in[1] | unconnected / no register path | | | |
| uio_in[2] | unconnected / no register path | | | |
| uio_in[3] | unconnected / no register path | | | |
| uio_in[4] | unconnected / no register path | | | |
| uio_in[5] | unconnected / no register path | | | |
| uio_in[6] | unconnected / no register path | | | |
| uio_in[7] | unconnected / no register path | | | |

| Output | clk→out max (ns, worst corner) | clk→out min (ns, best corner) |
|---|---|---|
| uio_oe[0] | comb./none |  |
| uio_oe[1] | comb./none |  |
| uio_oe[2] | comb./none |  |
| uio_oe[3] | comb./none |  |
| uio_oe[4] | comb./none |  |
| uio_oe[5] | comb./none |  |
| uio_oe[6] | comb./none |  |
| uio_oe[7] | comb./none |  |
| uio_out[0] | comb./none |  |
| uio_out[1] | comb./none |  |
| uio_out[2] | comb./none |  |
| uio_out[3] | comb./none |  |
| uio_out[4] | comb./none |  |
| uio_out[5] | comb./none |  |
| uio_out[6] | comb./none |  |
| uio_out[7] | comb./none |  |
| uo_out[0] | 42.72 | 1.99 |
| uo_out[1] | 43.87 | 1.71 |
| uo_out[2] | 42.61 | 1.67 |
| uo_out[3] | 44.27 | 2.00 |
| uo_out[4] | 43.40 | 2.03 |
| uo_out[5] | 44.14 | 1.68 |
| uo_out[6] | 44.00 | 2.00 |
| uo_out[7] | 36.05 | 2.12 |
