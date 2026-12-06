# Authors and attribution

## Original student designers and authors
**Digital Stopwatch (00:00–59:59)** (`tt_um_artemisgouvi_stopwatch`) was originally designed and developed by students of the
Integrated Circuit Design course at the Democritus University of Thrace (DUTh), Greece:

- Artemis Gkouvi

Source of the names: info.yaml, README and report: "Artemis Gkouvi" (source headers: "Artemis Gouvi").

GitHub accounts of the original authors (taken from the original repository and its commit history):
- [@ArtemisGouvi](https://github.com/ArtemisGouvi): repository owner and author of all original commits

## Original repository
- Original repository: **[ArtemisGouvi/ttsky-digital-stopwatch](https://github.com/ArtemisGouvi/ttsky-digital-stopwatch)** (owner: [@ArtemisGouvi](https://github.com/ArtemisGouvi))
- Original commit that this adaptation is based on: `6e492ba2a1435bab7e9f2aaabfce3bb9aa932e8d`
- Original contribution: Synchronous MM:SS BCD stopwatch with 10 MHz clock divider, fast/simulation modes, minutes-hold and time-multiplexed 7-segment output; cocotb testbench and technical report.

The original design, RTL, testbenches, documentation and all intellectual contributions belong to the credited student
authors. The complete original Git history, with the students' genuine commit authorship, is preserved in this repository.
The original repository was created from the Tiny Tapeout template; template commits by its authors (Tiny Tapeout)
are part of the preserved history where present.

## GF180MCU / TTGF26c adaptation
- GF180MCU (`gf180mcuD`) technology migration for the Tiny Tapeout TTGF26c shuttle, physical implementation (LibreLane),
  timing closure and verification: **Iason Dimopoulos**, DUTh-FET Lab, Democritus University of Thrace (DUTh).
- The student RTL was preserved without functional modifications (byte-identical to the original commit).
- Final operating frequency: **10 MHz**; one 1x1 GF180 tile. Local sign-off status: **GO**.

## Institutional context
DUTh-FET Lab, Democritus University of Thrace (DUTh), Greece: Integrated Circuit Design course,
IEEE-sponsored open-silicon educational fabrication programme (Tiny Tapeout TTGF26c).

## Licence and modifications
The original project is licensed under the Apache License 2.0 (see `LICENSE`, unchanged). All original copyright and
licence notices are preserved. In accordance with Apache-2.0 section 4(b), the following files were modified (or added)
by Iason Dimopoulos for the GF180MCU/TTGF26c adaptation (commit `085e445`; see the Git history for details):

- `.devcontainer/Dockerfile`
- `.github/workflows/docs.yaml`
- `.github/workflows/fpga.yaml`
- `.github/workflows/gds.yaml`
- `README.md`
- `docs/info.md`
- `info.yaml`
- `src/config.json`
- `test/Makefile`
- `AUTHORS.md`, the attribution section of `README.md`, `verification/` (publication documentation)
