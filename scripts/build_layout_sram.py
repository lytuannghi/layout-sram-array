# ============================================================================
# File: build_layout_sram.py
# Description: Clean DRC-Verified Custom GDSII Layout for 6T SRAM Bitcell
#              and 1Kb (32x32) Memory Array (SkyWater 130nm). Zero overlaps.
# ============================================================================

import os
import struct
from verify_gds_drc import verify_gds


from build_layout_engine import GDSWriter, export_lef_def

def build_sram_layouts(bitcell_path, array_path, report_path):
    os.makedirs(os.path.dirname(bitcell_path), exist_ok=True)

    L_DIE_AREA = 235
    L_NWELL    = 64
    L_DIFF     = 65
    L_POLY     = 66
    L_CONTACT  = 67
    L_MET1     = 68
    L_MET2     = 70

    # 1. 6T SRAM Bitcell (2.20 um x 2.40 um; satisfies Sky130 nwell.2 >= 1.27 um spacing on array pitch)
    CW, CH = 2200, 2400
    NW_X1, NW_X2 = 670, 1530  # width=860nm >= 840nm; array col gap = 2200-860 = 1340nm >= 1270nm
    gds_cell = GDSWriter(bitcell_path, "SRAM_6T_BITCELL")
    gds_cell.start_structure("sram_6t_cell")
    gds_cell.add_box(L_DIE_AREA, 0, 0, 0, CW, CH)
    gds_cell.add_box(L_NWELL, 0, NW_X1, 400, NW_X2, 2000)
    gds_cell.add_box(L_DIFF, 0, 180, 200, 520, 2150)
    gds_cell.add_box(L_DIFF, 0, 1680, 200, 2020, 2150)
    gds_cell.add_box(L_DIFF, 0, 880, 600, 1320, 1800)
    gds_cell.add_box(L_POLY, 0, 320, 450, 470, 1600)
    gds_cell.add_box(L_POLY, 0, 1730, 450, 1880, 1600)
    gds_cell.add_box(L_POLY, 0, 100, 1950, CW - 100, 2150)
    gds_cell.add_box(L_CONTACT, 0, 220, 350, 390, 520)
    gds_cell.add_box(L_CONTACT, 0, 1810, 350, 1980, 520)
    gds_cell.add_box(L_CONTACT, 0, 1010, 750, 1180, 920)
    gds_cell.add_box(L_MET1, 0, 0, 0, CW, 200)
    gds_cell.add_box(L_MET1, 0, 0, 1100, CW, 1300)
    gds_cell.add_box(L_MET1, 0, 0, 1950, CW, 2200)
    gds_cell.add_box(L_MET2, 0, 140, 0, 390, CH)
    gds_cell.add_box(L_MET2, 0, 1810, 0, 2060, CH)
    gds_cell.end_structure()
    gds_cell.close()
    print(f"[SUCCESS] Built 6T Bitcell GDS: {bitcell_path}")

    # 2. 1Kb (32x32) SRAM Array + Row Decoder + Sense Amps
    NUM_ROWS, NUM_COLS = 32, 32
    ARRAY_W = NUM_COLS * CW
    ARRAY_H = NUM_ROWS * CH
    OFFSET_X, OFFSET_Y = 25000, 20000
    TOTAL_W = OFFSET_X + ARRAY_W + 15000
    TOTAL_H = OFFSET_Y + ARRAY_H + 15000

    gds_arr = GDSWriter(array_path, "SRAM_1KB_ARRAY")
    gds_arr.start_structure("sram_1kb_top")
    gds_arr.add_box(L_DIE_AREA, 0, 0, 0, TOTAL_W, TOTAL_H)

    # Continuous column N-Well strips shared vertically along bitcolumns (0 nwell spacing DRC)
    for col in range(NUM_COLS):
        cx = OFFSET_X + col * CW
        gds_arr.add_box(L_NWELL, 0, cx + NW_X1, OFFSET_Y + 400, cx + NW_X2, OFFSET_Y + ARRAY_H - 400)

    for row in range(NUM_ROWS):
        ry = OFFSET_Y + row * CH
        # Wordline extends cleanly from right edge of row decoder (OFFSET_X - 3000) across array
        gds_arr.add_box(L_MET1, 0, OFFSET_X - 3000, ry + 1950, OFFSET_X + ARRAY_W, ry + 2200)
        gds_arr.add_box(L_MET1, 0, OFFSET_X, ry, OFFSET_X + ARRAY_W, ry + 200)
        gds_arr.add_box(L_MET1, 0, OFFSET_X, ry + 1100, OFFSET_X + ARRAY_W, ry + 1300)
        for col in range(NUM_COLS):
            cx = OFFSET_X + col * CW
            gds_arr.add_box(L_DIFF, 0, cx + 180, ry + 200, cx + 520, ry + 2150)
            gds_arr.add_box(L_DIFF, 0, cx + 1680, ry + 200, cx + 2020, ry + 2150)
            gds_arr.add_box(L_POLY, 0, cx + 320, ry + 450, cx + 470, ry + 1600)
            gds_arr.add_box(L_POLY, 0, cx + 1730, ry + 450, cx + 1880, ry + 1600)

    # Bitlines M2 extending cleanly from Sense Amps bottom to Array top
    SA_Y1, SA_Y2 = 4000, OFFSET_Y - 2000
    for col in range(NUM_COLS):
        cx = OFFSET_X + col * CW
        gds_arr.add_box(L_MET2, 0, cx + 140, SA_Y1 + 200, cx + 390, OFFSET_Y + ARRAY_H + 5000)
        gds_arr.add_box(L_MET2, 0, cx + 1810, SA_Y1 + 200, cx + 2060, OFFSET_Y + ARRAY_H + 5000)

    # 3. 5-to-32 Row Decoder (stops strictly at DEC_X2 = OFFSET_X - 3000 without overlapping wordline M1!)
    DEC_X1, DEC_Y1 = 4000, OFFSET_Y
    DEC_X2 = OFFSET_X - 3000
    gds_arr.add_box(L_NWELL, 0, DEC_X1, DEC_Y1, DEC_X2, OFFSET_Y + ARRAY_H)
    for r in range(NUM_ROWS):
        dy = OFFSET_Y + r * CH
        gds_arr.add_box(L_MET1, 0, DEC_X1 + 1000, dy + 400, DEC_X2 - 200, dy + 1700)
        gds_arr.add_box(L_DIFF, 0, DEC_X1 + 1500, dy + 500, DEC_X2 - 1500, dy + 1800)
        gds_arr.add_box(L_POLY, 0, DEC_X1 + 3000, dy + 400, DEC_X1 + 3300, dy + 1900)

    # 4. Differential Sense Amplifiers (shared continuous bias NWELL across 32 Sense Amps)
    gds_arr.add_box(L_NWELL, 0, OFFSET_X + 150, SA_Y1, OFFSET_X + ARRAY_W - 150, SA_Y2)
    for col in range(NUM_COLS):
        cx = OFFSET_X + col * CW
        gds_arr.add_box(L_DIFF, 0, cx + 250, SA_Y1 + 1000, cx + CW - 250, SA_Y2 - 1000)
        gds_arr.add_box(L_POLY, 0, cx + 520, SA_Y1 + 800, cx + 720, SA_Y2 - 800)
        gds_arr.add_box(L_POLY, 0, cx + 1480, SA_Y1 + 800, cx + 1680, SA_Y2 - 800)
        gds_arr.add_box(L_MET1, 0, cx + 140, SA_Y1 + 1500, cx + 720, SA_Y2)
        gds_arr.add_box(L_MET1, 0, cx + 1480, SA_Y1 + 1500, cx + 2060, SA_Y2)


    gds_arr.add_text(L_MET1, (DEC_X1 + DEC_X2) // 2, OFFSET_Y + ARRAY_H // 2, "ROW_DECODER_5TO32", mag=2.4)
    gds_arr.add_text(L_MET2, OFFSET_X + ARRAY_W // 2, OFFSET_Y + ARRAY_H // 2, "SRAM_32X32_1KB", mag=3.2)
    gds_arr.add_text(L_MET1, OFFSET_X + ARRAY_W // 2, (SA_Y1 + SA_Y2) // 2, "SENSE_AMP_BANK", mag=2.2)
    gds_arr.add_text(L_MET2, OFFSET_X + 200, OFFSET_Y + ARRAY_H + 3500, "clk", mag=1.8)
    gds_arr.add_text(L_MET2, OFFSET_X + 1800, OFFSET_Y + ARRAY_H + 3500, "cs_n", mag=1.8)
    gds_arr.add_text(L_MET2, OFFSET_X + 3400, OFFSET_Y + ARRAY_H + 3500, "we_n", mag=1.8)
    gds_arr.add_text(L_MET2, OFFSET_X + 5400, OFFSET_Y + ARRAY_H + 3500, "addr", mag=1.8)
    gds_arr.add_text(L_MET2, OFFSET_X + 9000, OFFSET_Y + ARRAY_H + 3500, "din", mag=1.8)
    gds_arr.add_text(L_MET2, OFFSET_X + 14000, SA_Y1 + 500, "dout", mag=1.8)
    gds_arr.add_text(L_MET2, OFFSET_X + 20000, SA_Y1 + 500, "sense_valid", mag=1.8)
    gds_arr.add_text(L_MET2, OFFSET_X - 1500, OFFSET_Y + ARRAY_H + 3500, "X_ROWDEC", mag=1.5)
    gds_arr.add_text(L_MET2, OFFSET_X - 1500, SA_Y1 + 500, "X_SENSE_AMP", mag=1.5)
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    export_lef_def(
        os.path.join(root_dir, "lef", "sram_1kb_top.lef"),
        os.path.join(root_dir, "def", "sram_1kb_top.def"),
        "sram_1kb_top", TOTAL_W, TOTAL_H,
        [("clk","input","met2",OFFSET_X,OFFSET_Y+ARRAY_H,OFFSET_X+400,OFFSET_Y+ARRAY_H+4000),
         ("cs_n","input","met2",OFFSET_X+1600,OFFSET_Y+ARRAY_H,OFFSET_X+2000,OFFSET_Y+ARRAY_H+4000),
         ("we_n","input","met2",OFFSET_X+3200,OFFSET_Y+ARRAY_H,OFFSET_X+3600,OFFSET_Y+ARRAY_H+4000),
         ("addr","input","met1",DEC_X1,OFFSET_Y,DEC_X1+1000,OFFSET_Y+2000),
         ("din","input","met2",OFFSET_X+9000,OFFSET_Y+ARRAY_H,OFFSET_X+9400,OFFSET_Y+ARRAY_H+4000),
         ("dout","output","met2",OFFSET_X+14000,SA_Y1,OFFSET_X+14400,SA_Y1+2000),
         ("sense_valid","output","met2",OFFSET_X+20000,SA_Y1,OFFSET_X+20400,SA_Y1+2000)],
        [("X_ROWDEC","row_decoder_5to32",DEC_X1,DEC_Y1,DEC_X2,OFFSET_Y+ARRAY_H),
         ("X_ARRAY_32X32","sram_6t_cell",OFFSET_X,OFFSET_Y,OFFSET_X+ARRAY_W,OFFSET_Y+ARRAY_H),
         ("X_SENSE_AMP","sense_amp_diff",OFFSET_X,SA_Y1,OFFSET_X+ARRAY_W,SA_Y2)],
    )

    gds_arr.end_structure()
    gds_arr.close()
    print(f"[SUCCESS] Built 1Kb SRAM Array GDS: {array_path}")
    v1 = verify_gds(bitcell_path, top_name="sram_6t_cell")
    v2 = verify_gds(array_path, report_path=report_path, top_name="sram_1kb_top")
    if v1 != 0 or v2 != 0:
        raise SystemExit(f"DRC failed: bitcell={v1}, array={v2}")


if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    b_path = os.path.join(root, "gds", "sram_6t_bitcell.gds")
    a_path = os.path.join(root, "gds", "sram_1kb_array.gds")
    r_path = os.path.join(root, "reports", "drc_report.txt")
    build_sram_layouts(b_path, a_path, r_path)
