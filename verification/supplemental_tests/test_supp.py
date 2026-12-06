# Supplemental verification (DUTh TTGF26c migration): stopwatch features not covered by test.py.
# Output-only checks use the design's own sim_mode pin (ui[4]: divider limit 15 -> 16 cycles per second,
# multiplex quarters of 4 cycles). test_real_divider_10mhz checks the unchanged hardware divider (RTL only).
import os
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, FallingEdge

SEG = [0b0111111,0b0000110,0b1011011,0b1001111,0b1100110,0b1101101,0b1111101,0b0000111,0b1111111,0b1101111]
GL = os.environ.get("GATES") == "yes"
START, CLEAR, FAST, HOLD, SIM = 1, 2, 4, 8, 16

async def reset(dut):
    cocotb.start_soon(Clock(dut.clk, 100, unit="ns").start())
    dut.ena.value = 1; dut.ui_in.value = 0; dut.uio_in.value = 0; dut.rst_n.value = 0
    await ClockCycles(dut.clk, 5); dut.rst_n.value = 1
    await FallingEdge(dut.clk)

def dec(v):
    assert (v & 0x7F) in SEG, f"invalid 7-seg pattern {v:#010b}"
    return SEG.index(v & 0x7F), (v >> 7) & 1

async def read_time(dut):
    """Sync on DP 0->1 (sec_ones quarter -> min_tens quarter = start of a second), read MM:SS -> seconds."""
    prev = int(dut.uo_out.value)
    for _ in range(40):
        await FallingEdge(dut.clk)
        cur = int(dut.uo_out.value)
        if (prev >> 7) == 0 and (cur >> 7) == 1:
            break
        prev = cur
    else:
        raise AssertionError("no second boundary seen")
    d = [dec(cur)]
    for _ in range(3):
        await ClockCycles(dut.clk, 4, rising=False)
        d.append(dec(int(dut.uo_out.value)))
    (mt, p0), (mo, p1), (st, p2), (so, p3) = d
    assert (p0, p1, p2, p3) == (1, 1, 0, 0), f"DP pattern {d}"
    assert mt <= 5 and st <= 5, f"BCD tens out of range {d}"
    return mt * 600 + mo * 60 + st * 10 + so

@cocotb.test()
async def test_count_bcd_rollover(dut):
    await reset(dut)
    assert int(dut.uio_oe.value) == 0 and int(dut.uio_out.value) == 0, "unused uio: inputs, driven 0"
    dut.ui_in.value = START | SIM
    t = [await read_time(dut) for _ in range(14)]           # covers 9->10 BCD carry
    assert all(t[i+1] == t[i] + 1 for i in range(len(t)-1)), f"seconds sequence {t}"
    # jump close to 59:59 (3599 s): advance in whole seconds
    await ClockCycles(dut.clk, 16 * (3599 - 4 - t[-1]) - 14)
    seq = [await read_time(dut) for _ in range(8)]
    assert 3599 in seq, f"59:59 not reached {seq}"
    i = seq.index(3599)
    assert seq[i+1] == 0 and seq[i+2] == 1, f"59:59 -> 00:00 rollover failed {seq}"
    assert seq[:i] == list(range(3599 - i, 3599)), f"{seq}"

@cocotb.test()
async def test_pause_clear_hold(dut):
    await reset(dut)
    dut.ui_in.value = START | SIM
    await ClockCycles(dut.clk, 16 * 70)
    t0 = await read_time(dut)
    dut.ui_in.value = SIM                                     # pause
    await FallingEdge(dut.clk); frozen = int(dut.uo_out.value)
    for _ in range(300):
        await FallingEdge(dut.clk)
        assert int(dut.uo_out.value) == frozen, "display/counter moved while paused"
    dut.ui_in.value = START | SIM
    t1 = await read_time(dut)
    assert t1 in (t0 + 1, t0 + 2), f"pause lost/added time: {t0} -> {t1}"
    # hold minutes: only minute digits, DP always on
    dut.ui_in.value = START | SIM | HOLD
    for _ in range(32):
        await FallingEdge(dut.clk)
        d, dp = dec(int(dut.uo_out.value)); assert dp == 1, "hold_mins shows seconds"
        assert d in (0, 1), f"minute digits of ~01:1x expected, got {d}"
    # clear (synchronous) -> 00:00, min_tens quarter with DP
    dut.ui_in.value = CLEAR | SIM
    await ClockCycles(dut.clk, 2); await FallingEdge(dut.clk)
    assert int(dut.uo_out.value) == 0b10111111, "clear"
    dut.ui_in.value = START | SIM
    assert await read_time(dut) in (0, 1), "time after clear"
    # rst_n
    dut.ui_in.value = START | SIM
    await ClockCycles(dut.clk, 16 * 5)
    dut.rst_n.value = 0; await ClockCycles(dut.clk, 2); dut.rst_n.value = 1
    assert await read_time(dut) in (0, 1), "time after reset"

@cocotb.test(skip=GL or os.environ.get("SKIP_LONG") == "1")
async def test_real_divider_10mhz(dut):
    """Unchanged hardware divider: 1 s = 10,000,000 cycles @10 MHz; fast mode 1,000,000 (RTL, internal counter)."""
    await reset(dut)
    sec = dut.user_project.sec_ones
    dut.ui_in.value = START | FAST
    await ClockCycles(dut.clk, 1_000_000 - 1); await FallingEdge(dut.clk)
    assert int(sec.value) == 0
    await ClockCycles(dut.clk, 1); await FallingEdge(dut.clk)
    assert int(sec.value) == 1, "fast mode divider != 1,000,000"
    dut.ui_in.value = CLEAR; await ClockCycles(dut.clk, 2)
    dut.ui_in.value = START
    await ClockCycles(dut.clk, 10_000_000 - 1); await FallingEdge(dut.clk)
    assert int(sec.value) == 0
    await ClockCycles(dut.clk, 1); await FallingEdge(dut.clk)
    assert int(sec.value) == 1, "real divider != 10,000,000 cycles (1 s @ 10 MHz)"
