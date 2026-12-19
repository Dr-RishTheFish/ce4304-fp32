# Floating-point multiplier

**UT Dallas · CE 4304** &nbsp; / &nbsp; Verilog · Vivado · [Simulation](#simulation) · [RTL](#rtl) · [Reference check](#reference-check)

A 24 × 24 significand multiplier reduces partial products with carry-save adders. Separate paths calculate the sign and exponent before normalization, rounding and exception handling.

![RESULT     /     0xC1A80000](docs/cover.svg)

## Design notes

The 5,620 passing behavioral checks break down into 512 for the 9:5 CSA, 4,096 for the 12:6 CSA, 1,004 for the significand multiplier and eight end-to-end cases. Test 5 lands halfway between two values and rounds to the even result. Test 7 flushes underflow to zero, a simplification of this design. Flags below are overflow, underflow and invalid, in that order.

**Timing remains open.** Vivado reported 1,480 LUTs and 99 flip-flops. The reported post-synthesis path missed the 10 ns constraint with **−4.925 ns** setup slack (11.974 − 16.899 ns). A pipeline cut in the reduction tree is a candidate for a future experiment.

## Simulation

A | B | Output | Flags
---|---|---|---
`C0400000` | `40E00000` | `C1A80000` | `000`
`3DCCCCCD` | `3E4CCCCD` | `3CA3D70B` | `000`
`3FFFFFFF` | `3FFFFFFF` | `407FFFFE` | `000`
`42F6E979` | `BC800000` | `BFF6E979` | `000`
`3F800001` | `3FC00000` | `3FC00002` | `000`
`7F000000` | `40800000` | `7F800000` | `100`
`00800000` | `3E800000` | `00000000` | `010`
`7F800000` | `00000000` | `7FC00000` | `001`

[![Vivado behavioral simulation showing signal transitions for the testbench](docs/waveform.png)](docs/waveform.png)

## RTL

[![Elaborated datapath and module connections in Vivado](docs/rtl.png)](docs/rtl.png)

## Reference check

```sh
python3 check.py
```

This Python companion checks the arithmetic for the listed vectors. The measurements and Vivado figures come from my original lab report. The Verilog and testbench are pending, so this script does not rerun the hardware simulation or synthesis.
