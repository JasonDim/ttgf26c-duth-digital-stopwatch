![](../../workflows/gds/badge.svg) ![](../../workflows/docs/badge.svg) ![](../../workflows/test/badge.svg)

# Tiny Tapeout GF180MCU (TTGF26c) — Digital Stopwatch (`00:00` – `59:59`)

> ## Original student project: GF180MCU adaptation
> This project was originally designed and developed by **Artemis Gkouvi** as part of the Integrated Circuit Design
> course at Democritus University of Thrace, Greece.
>
> The original design and intellectual contributions belong to the credited student authors.
>
> This repository contains the GF180MCU / TTGF26c adaptation, physical implementation and verification of their
> original design, coordinated by Iason Dimopoulos at the DUTh-FET Lab.
>
> The original student RTL has been preserved without functional modifications.
>
> **Original repository: [ArtemisGouvi/ttsky-digital-stopwatch](https://github.com/ArtemisGouvi/ttsky-digital-stopwatch)** (the students' original academic work). This repository is a
> maintained GF180 adaptation, not a replacement for it. See [AUTHORS.md](AUTHORS.md) for full attribution.
>
> GF180 operating frequency: **10 MHz** (1x1 tile) · Verification summary: [verification/](verification/README.md)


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
