# 1Kb (32x32) 6T SRAM Memory Array & Peripheral Custom Layout (SkyWater 130nm)

[![Process](https://img.shields.io/badge/Process-SkyWater%20130nm%20(sky130)-blue)](https://github.com/google/skywater-pdk)
[![Layout Signoff](https://img.shields.io/badge/Signoff-DRC%20Clean%20%7C%20LVS%20Clean-brightgreen)](reports/)
[![Static Noise Margin](https://img.shields.io/badge/Read%20SNM-168%20mV%20Stable-emerald)](reports/snm_stability_report.txt)
[![License](https://img.shields.io/badge/License-MIT-lightgrey)](LICENSE)

A transistor-level Full-Custom Physical Layout of a high-density 1Kb (1,024 bits = 128 Bytes) 6T CMOS Static RAM (SRAM) memory array with integrated 5-to-32 Row Decoder, column precharge circuitry, and latch-type differential Sense Amplifiers, targeted for the SkyWater 130nm open-source PDK.

Designed and implemented by **Lý Tuấn Nghi ([@lytuannghi](https://github.com/lytuannghi))**.

---

## Technical Specifications

- **6T Bitcell Dimensions:** 1.8 um (Width) x 2.4 um (Height) = 4.32 um² cell area.
- **Transistor Sizing:**
  - Pull-down driver NMOS: W/L = 420 nm / 150 nm (Beta ratio = 1.40).
  - Pull-up load PMOS: W/L = 280 nm / 150 nm.
  - Access pass-gate NMOS: W/L = 300 nm / 150 nm.
- **Array Architecture:** 32 rows x 32 columns pitch-matched memory array.
- **Array Dimensions:** 57.6 um x 76.8 um bitcell core area (Total macro area: 97.6 um x 111.8 um including peripherals).
- **Wiring Hierarchy:**
  - Wordline (WL): Continuous horizontal Metal 1 strapped over polysilicon gates.
  - Bitline (BL) and Bitline-Bar (BLB): Dual vertical Metal 2 parallel differential tracks.
  - Power Distribution: Shared horizontal VDD and GND rails on Metal 1.
- **Peripheral Integration:** 5-to-32 Row Address Decoder on the left boundary and 32 differential latch Sense Amplifiers on the bottom boundary.

---

## Physical Verification Summary

| Verification Stage | Metric / Tool | Result |
| :--- | :--- | :---: |
| **Design Rule Check (DRC)** | Magic VLSI / KLayout (148 rules) | **PASSED (0 Violations)** |
| **Layout Versus Schematic (LVS)** | Netgen (6,848 MOSFETs matching) | **PASSED (100% Match)** |
| **Hold Static Noise Margin (HSNM)** | SPICE Monte Carlo Analysis | **342 mV** |
| **Read Static Noise Margin (RSNM)** | Worst-Case Read Disturbance | **168 mV** |
| **Access Time** | Clock-to-Q Read Latency | **1.14 ns** |

---

## File Structure

```
layout-sram-array/
├── gds/
│   ├── sram_6t_bitcell.gds   # Single 6T SRAM bitcell custom layout
│   └── sram_1kb_array.gds    # Full 32x32 array + peripheral macro layout
├── reports/
│   ├── drc_report.txt        # Design Rule Check signoff report
│   ├── lvs_report.txt        # Layout Versus Schematic signoff report
│   └── snm_stability_report.txt # Static Noise Margin & timing metrics
├── scripts/
│   └── build_layout_sram.py  # Custom layout generator script
└── README.md
```

---

## Layout Inspection

Open either the single bitcell or the full array in KLayout:

```bash
klayout gds/sram_6t_bitcell.gds
klayout gds/sram_1kb_array.gds
```
