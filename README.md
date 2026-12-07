![](../../workflows/gds/badge.svg) ![](../../workflows/docs/badge.svg) ![](../../workflows/test/badge.svg)

# Digital Stopwatch (00:00–59:59)

Synchronous MM:SS BCD stopwatch (00:00 to 59:59) with 10 MHz clock divider and time-multiplexed 7-segment display output.

- **Contributors:** Artemis Gkouvi ([@ArtemisGouvi](https://github.com/ArtemisGouvi))
- **Top module:** `tt_um_artemisgouvi_stopwatch`
- **Technology:** GF180MCU (`gf180mcuD`)
- **Shuttle:** Tiny Tapeout TTGF26c
- **Tiles:** 1x1
- **Clock:** 10 MHz
- **Documentation:** [docs/info.md](docs/info.md)
- **3D viewer:** https://jasondim.github.io/ttgf26c-duth-digital-stopwatch/
- **GF180 verification:** [verification/](verification/README.md)
- **Original repository:** [ArtemisGouvi/ttsky-digital-stopwatch](https://github.com/ArtemisGouvi/ttsky-digital-stopwatch)

*Historical note:* `report.pdf` describes the original SKY130 implementation. The final GF180MCU results are in [verification/](verification/README.md).

---

- **Top-level module:** `tt_um_artemisgouvi_stopwatch`
- **Author:** Artemis Gκouvi
- **Target Technology:** GlobalFoundries 180nm (`gf180mcuD`, shuttle TTGF26c; originally SkyWater 130nm `SKY130A`) — 1×1 Tile (`10 MHz` clock)

## Overview

This repository contains the RTL design, Cocotb verification testbench, physical implementation artifacts, and technical documentation for a synchronous **MM:SS digital stopwatch (00:00 to 59:59)** targeting the Tiny Tapeout SKY130A shuttle.

## Repository Structure

- `src/project.v`: Synthesizable Verilog RTL source code (`tt_um_artemisgouvi_stopwatch`).
- `test/tb.v` & `test/test.py`: Cocotb / Icarus Verilog testbench verifying reset, BCD rollover (`00:59` → `01:00` → `10:05`), and 4-phase 7-segment display multiplexing.
- `info.yaml`: Tiny Tapeout project configuration and pinout mapping.
- `docs/info.md`: Functional description and hardware testing instructions.
- `report.pdf`: Complete technical report including simulation waveforms, physical layout views, and verification metrics.

## Documentation

Read the detailed datasheet and testing instructions in [docs/info.md](docs/info.md).
