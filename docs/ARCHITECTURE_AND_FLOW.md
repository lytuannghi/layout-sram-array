# Architecture & Physical Design Collateral: `layout-sram-array`

- **Top Module:** `sram_1kb_top`
- **Process Target:** SkyWater 130nm (`sky130_fd_sc_hd` / `sky130_fd_pr`, 1P5M)
- **RTL Scope:** 1 modules, 26 non-comment Verilog-2005 lines, 7 top-level ports
- **Die Dimensions:** `110.40 um x 111.80 um` (4,547 polygons, 12 GDSII labels)
- **Verification Status:** `iverilog -Wall -g2005` (0 warnings, self-checking TB PASS)
- **Physical Verification:** `0` geometric DRC violations | Structural LVS Pin Match: `7 / 7 (100.0%)`

## Generated Artifacts

| Layer | Artifact Path | Purpose |
| :--- | :--- | :--- |
| Top RTL Schematic | [`schematic/sram_1kb_top_schematic.svg`](../schematic/sram_1kb_top_schematic.svg) | Vector block & bus schematic parsed from Verilog RTL |
| Editable Diagram | [`schematic/sram_1kb_top_schematic.drawio`](../schematic/sram_1kb_top_schematic.drawio) | Diagrams.net / Draw.io editable architecture XML |
| SPICE / CDL Netlist | [`schematic/spice/sram_1kb_top.spice`](../schematic/spice/sram_1kb_top.spice) | Structural Sky130 `.SUBCKT` hierarchy netlist |
| Physical GDSII Stream | [`gds/sram_1kb_array.gds`](../gds/sram_1kb_array.gds) | SkyWater 130nm layer stack + `TEXT` pin & macro labels |
| Layout Preview PNG | [`preview/sram_1kb_array_layout.png`](../preview/sram_1kb_array_layout.png) | Multi-layer GDSII silicon floorplan render |
| LEF / DEF Abstracts | [`lef/sram_1kb_top.lef`](../lef/sram_1kb_top.lef), [`def/sram_1kb_top.def`](../def/sram_1kb_top.def) | LEF 5.8 macro abstract & DEF 5.8 floorplan |

## RTL Module Breakdown

| Module | Source File | LOC | Submodules Instantiated |
| :--- | :--- | ---: | :--- |
| `sram_1kb_top` | `rtl/sram_1kb_top.v` | 16 | Leaf module |

## Sign-Off Boundaries
- RTL compilation uses `iverilog -Wall -g2005` with self-checking verification testbenches.
- Geometric DRC and Structural LVS validate polygon rules, pin label alignment, macro partitions, and PDN ring separation.
- Foundry sign-off STA (post-route SPEF) and transistor-level extraction require external OpenSTA / Magic / Netgen with Sky130 PDK decks.
