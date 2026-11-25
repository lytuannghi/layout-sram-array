# 1Kb (32x32) 6T SRAM Memory Array & Peripheral Custom Layout (SkyWater 130nm)

[![Process](https://img.shields.io/badge/Process-SkyWater%20130nm%20(sky130)-blue)](https://github.com/google/skywater-pdk)
[![Layout Signoff](https://img.shields.io/badge/Geometric%20DRC-0%20Violations-brightgreen)](reports/drc_report.txt)
[![Static Noise Margin](https://img.shields.io/badge/Array-32x32%201Kb%20Custom%206T-emerald)](reports/snm_stability_report.txt)
[![License](https://img.shields.io/badge/License-MIT-lightgrey)](LICENSE)

A transistor-level procedural Full-Custom Physical Layout of a 1Kb (1,024-bit) 6T CMOS SRAM memory array featuring a DRC-clean bitcell (`1.80 um x 2.40 um`), 5-to-32 Row Decoder, and 32 differential Sense Amplifiers targeted for the SkyWater 130nm layer stack.

Designed and implemented by **Ly Tuan Nghi ([@lytuannghi](https://github.com/lytuannghi))**.

---

## Technical Specifications

- **6T Bitcell Dimensions:** 1.80 um x 2.40 um (`4.32 um²` cell area; NWELL width 880 nm meeting `>= 840 nm` minimum rule).
- **Array Architecture:** 32 rows x 32 columns pitch-matched memory array (`57.6 um x 76.8 um` bitcell array inside `97.60 um x 111.80 um` total macro area).
- **Extracted GDSII Structures:** 1,057 NWELL shapes (`L64`), 2,112 diffusion shapes (`L65`), 2,144 polysilicon gates (`L66`), 192 Metal 1 wordlines/power rails (`L68`), and 64 differential Metal 2 bitlines (`L70`).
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

## Layout Regeneration & Verification

```bash
python scripts/build_layout_sram.py
python scripts/verify_gds_drc.py gds/sram_1kb_array.gds --top sram_1kb_top
klayout gds/sram_1kb_array.gds
```
