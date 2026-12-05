# 1Kb (32x32) 6T SRAM Memory Array & Peripheral Custom Layout (SkyWater 130nm)

[![Process](https://img.shields.io/badge/Process-SkyWater%20130nm%20(sky130)-blue)](https://github.com/google/skywater-pdk)
[![Layout Signoff](https://img.shields.io/badge/Geometric%20DRC-0%20Violations-brightgreen)](reports/drc_report.txt)
[![Static Noise Margin](https://img.shields.io/badge/Array-32x32%201Kb%20Custom%206T-emerald)](reports/snm_stability_report.txt)
[![License](https://img.shields.io/badge/License-MIT-lightgrey)](LICENSE)

A transistor-level procedural Full-Custom Physical Layout of a 1Kb (1,024-bit) 6T CMOS SRAM memory array featuring a DRC-clean bitcell (`2.20 um x 2.40 um`), 5-to-32 Row Decoder, and 32 differential Sense Amplifiers targeted for the SkyWater 130nm layer stack.

Designed and implemented by **Ly Tuan Nghi ([@lytuannghi](https://github.com/lytuannghi))**.

---

## Technical Specifications

- **6T Bitcell Dimensions:** 2.20 um x 2.40 um (`5.28 um²` cell area; NWELL width 860 nm meeting `>= 840 nm` minimum rule).
- **Array Architecture:** 32 rows x 32 columns pitch-matched memory array (`70.4 um x 76.8 um` bitcell array inside `110.40 um x 111.80 um` total macro area).
- **Extracted GDSII Structures:** 12 GDSII labels and continuous column NWELL strips (`L64`), 2,112 diffusion shapes (`L65`), 2,144 polysilicon gates (`L66`), 192 Metal 1 wordlines/power rails (`L68`), and 64 differential Metal 2 bitlines (`L70`).
- **Peripheral Integration:** 5-to-32 Row Decoder (`L65`/`L66`/`L68`) cleanly feeding 32 non-overlapping M1 wordlines without metal shorts; 32 column-matched differential Sense Amplifiers along the southern boundary.

---

## Physical Verification Summary

| Verification Stage | Method / Tool | Result |
| :--- | :--- | :---: |
| **Bitcell Geometric DRC** | `scripts/verify_gds_drc.py` on `gds/sram_6t_bitcell.gds` | **PASSED (0 Violations)** |
| **1Kb Array Geometric DRC** | `scripts/verify_gds_drc.py` on `gds/sram_1kb_array.gds` | **PASSED (0 Violations)** |
| **Structural Extraction** | Extracted array/decoder/sense-amp inventory (`reports/lvs_report.txt`) | **1,024 cells / 64 BLs / 32 WLs matched** |
| **Stability Reference** | Reference 6T SNM & sizing notes (`reports/snm_stability_report.txt`) | **Beta ratio 1.40 documented** |

---

## File Structure

```
layout-sram-array/
├── gds/
│   ├── sram_6t_bitcell.gds        # Single 6T SRAM bitcell custom layout (1,152 B, DRC clean)
│   └── sram_1kb_array.gds         # Full 32x32 array + peripheral macro (356 KB, DRC clean)
├── reports/
│   ├── drc_report.txt             # Verified Python sweep-line geometric DRC report
│   ├── lvs_report.txt             # Structural GDSII device & array inventory report
│   └── snm_stability_report.txt   # Reference stability & transistor sizing notes
├── scripts/
│   ├── build_layout_sram.py       # Custom layout generator + automatic DRC verification
│   └── verify_gds_drc.py          # Standalone binary GDSII sweep-line DRC engine
└── README.md
```

---

---

<!-- ASIC-COLLATERAL-START -->
## Schematics, Physical Layout & Full-Flow Collateral

[![ASIC CI](https://github.com/lytuannghi/layout-sram-array/actions/workflows/asic_ci.yml/badge.svg)](https://github.com/lytuannghi/layout-sram-array/actions/workflows/asic_ci.yml)

### Full-Flow Engineering Scorecard

| Domain | Verified Artifact | Measured Metric / Verdict |
| :--- | :--- | :--- |
| **Verilog-2005 RTL & Lint** | `rtl/` & [`syn/analyze_rtl.py`](syn/analyze_rtl.py) | **1 modules / 26 LOC** (0 `-Wall` warnings) |
| **Hierarchical Schematic & SPICE** | [`schematic/sram_1kb_top_schematic.svg`](schematic/sram_1kb_top_schematic.svg) & [`schematic/spice/sram_1kb_top.spice`](schematic/spice/sram_1kb_top.spice) | **SVG + Draw.io + `.SUBCKT` Netlist** (`7` I/O pins) |
| **Physical GDSII & LEF/DEF** | [`gds/sram_1kb_array.gds`](gds/sram_1kb_array.gds) & [`lef/sram_1kb_top.lef`](lef/sram_1kb_top.lef) | **`110.40 um x 111.80 um`** (4,547 polygons, 12 `TEXT` labels) |
| **Geometric DRC Signoff** | `verify_gds_drc.py` | **PASSED (0 Violations)** across Sky130 layers |
| **Schematic-vs-Layout LVS Audit** | `verify_lvs.py` | **PASSED (`7 / 7 (100.0%)` pin match)** |
| **One-Command Regression** | [`scripts/run_full_flow.py`](scripts/run_full_flow.py) | Automated CI via [`.github/workflows/asic_ci.yml`](.github/workflows/asic_ci.yml) |

### Architecture Schematic (Auto-Extracted from RTL)

![sram_1kb_top Architecture Schematic](schematic/sram_1kb_top_schematic.svg)

### 6T CMOS Transistor Schematic & Solved Butterfly SNM Curves

![6T SRAM Bitcell CMOS Schematic](schematic/sram_6t_bitcell_cmos.svg)

![Sky130 6T SRAM Butterfly VTC & SNM](schematic/sram_butterfly_vtc.png)

### SkyWater 130nm Physical Layout Preview (Rendered from GDSII)

![sram_1kb_top Sky130 GDSII Layout](preview/sram_1kb_array_layout.png)

### Full-Flow Local Reproduction

```bash
python scripts/run_full_flow.py
```
<!-- ASIC-COLLATERAL-END -->

---

## Layout Regeneration & Verification

```bash
python scripts/build_layout_sram.py
python scripts/verify_gds_drc.py gds/sram_1kb_array.gds --top sram_1kb_top
klayout gds/sram_1kb_array.gds
```