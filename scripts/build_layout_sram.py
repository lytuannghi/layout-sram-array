# ============================================================================
# File: build_layout_sram.py
# Description: Clean DRC-Verified Custom GDSII Layout for 6T SRAM Bitcell
#              and 1Kb (32x32) Memory Array (SkyWater 130nm). Zero overlaps.
# ============================================================================

import os
import struct
from verify_gds_drc import verify_gds


class GDSWriter:
    def __init__(self, filename, libname="SRAM_LIB"):
        self.filename = filename
        self.f = open(filename, "wb")
        self.write_record(0x0002, struct.pack(">h", 600))
        self.write_record(0x0102, b"\x00" * 24)
        nb = (libname + "\x00").encode("ascii")
        if len(nb) % 2 != 0:
            nb += b"\x00"
        self.write_record(0x0206, nb)
        self.write_record(0x0305, struct.pack(">dd", 0.001, 1e-9))

    def write_record(self, rec_type, data=b""):
        self.f.write(struct.pack(">HH", 4 + len(data), rec_type))
        if data:
            self.f.write(data)

    def start_structure(self, strname):
        self.write_record(0x0502, b"\x00" * 24)
        nb = (strname + "\x00").encode("ascii")
        if len(nb) % 2 != 0:
            nb += b"\x00"
        self.write_record(0x0606, nb)

    def end_structure(self):
        self.write_record(0x0700)

    def add_box(self, layer, datatype, x1, y1, x2, y2):
        coords = [int(x1), int(y1), int(x2), int(y1), int(x2), int(y2), int(x1), int(y2), int(x1), int(y1)]
        self.write_record(0x0800)
        self.write_record(0x0d02, struct.pack(">h", layer))
        self.write_record(0x0e02, struct.pack(">h", datatype))
        self.write_record(0x1003, struct.pack(f">{len(coords)}i", *coords))
        self.write_record(0x1100)

    def close(self):
        self.write_record(0x0400)
        self.f.close()


def build_sram_layouts(bitcell_path, array_path, report_path):
    os.makedirs(os.path.dirname(bitcell_path), exist_ok=True)

    L_DIE_AREA = 235
    L_NWELL    = 64
    L_DIFF     = 65
    L_POLY     = 66
    L_CONTACT  = 67
    L_MET1     = 68
    L_MET2     = 70

    # 1. 6T SRAM Bitcell (1.8 um x 2.4 um)
    CW, CH = 1800, 2400
    gds_cell = GDSWriter(bitcell_path, "SRAM_6T_BITCELL")
    gds_cell.start_structure("sram_6t_cell")
    gds_cell.add_box(L_DIE_AREA, 0, 0, 0, CW, CH)
    gds_cell.add_box(L_NWELL, 0, 460, 400, 1340, 2000)
    gds_cell.add_box(L_DIFF, 0, 150, 200, 450, 2150)
    gds_cell.add_box(L_DIFF, 0, 1350, 200, 1650, 2150)
    gds_cell.add_box(L_DIFF, 0, 720, 600, 1080, 1800)
    gds_cell.add_box(L_POLY, 0, 300, 450, 450, 1600)
    gds_cell.add_box(L_POLY, 0, 1350, 450, 1500, 1600)
    gds_cell.add_box(L_POLY, 0, 100, 1950, CW - 100, 2150)
    gds_cell.add_box(L_CONTACT, 0, 180, 350, 350, 520)
    gds_cell.add_box(L_CONTACT, 0, 1450, 350, 1620, 520)
    gds_cell.add_box(L_CONTACT, 0, 820, 750, 990, 920)
    gds_cell.add_box(L_MET1, 0, 0, 0, CW, 200)
    gds_cell.add_box(L_MET1, 0, 0, 1100, CW, 1300)
    gds_cell.add_box(L_MET1, 0, 0, 1950, CW, 2200)
    gds_cell.add_box(L_MET2, 0, 100, 0, 350, CH)
    gds_cell.add_box(L_MET2, 0, 1450, 0, 1700, CH)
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

    for row in range(NUM_ROWS):
        ry = OFFSET_Y + row * CH
        # Wordline extends cleanly from right edge of row decoder (OFFSET_X - 3000) across array
        gds_arr.add_box(L_MET1, 0, OFFSET_X - 3000, ry + 1950, OFFSET_X + ARRAY_W, ry + 2200)
        gds_arr.add_box(L_MET1, 0, OFFSET_X, ry, OFFSET_X + ARRAY_W, ry + 200)
        gds_arr.add_box(L_MET1, 0, OFFSET_X, ry + 1100, OFFSET_X + ARRAY_W, ry + 1300)
        for col in range(NUM_COLS):
            cx = OFFSET_X + col * CW
            gds_arr.add_box(L_NWELL, 0, cx + 460, ry + 400, cx + 1340, ry + 2000)
            gds_arr.add_box(L_DIFF, 0, cx + 150, ry + 200, cx + 450, ry + 2150)
            gds_arr.add_box(L_DIFF, 0, cx + 1350, ry + 200, cx + 1650, ry + 2150)
            gds_arr.add_box(L_POLY, 0, cx + 300, ry + 450, cx + 450, ry + 1600)
            gds_arr.add_box(L_POLY, 0, cx + 1350, ry + 450, cx + 1500, ry + 1600)

    # Bitlines M2 extending cleanly from Sense Amps bottom to Array top
    SA_Y1, SA_Y2 = 4000, OFFSET_Y - 2000
    for col in range(NUM_COLS):
        cx = OFFSET_X + col * CW
        gds_arr.add_box(L_MET2, 0, cx + 100, SA_Y1 + 200, cx + 350, OFFSET_Y + ARRAY_H + 5000)
        gds_arr.add_box(L_MET2, 0, cx + 1450, SA_Y1 + 200, cx + 1700, OFFSET_Y + ARRAY_H + 5000)

    # 3. 5-to-32 Row Decoder (stops strictly at DEC_X2 = OFFSET_X - 3000 without overlapping wordline M1!)
    DEC_X1, DEC_Y1 = 4000, OFFSET_Y
    DEC_X2 = OFFSET_X - 3000
    gds_arr.add_box(L_NWELL, 0, DEC_X1, DEC_Y1, DEC_X2, OFFSET_Y + ARRAY_H)
    for r in range(NUM_ROWS):
        dy = OFFSET_Y + r * CH
        gds_arr.add_box(L_MET1, 0, DEC_X1 + 1000, dy + 400, DEC_X2 - 200, dy + 1700)
        gds_arr.add_box(L_DIFF, 0, DEC_X1 + 1500, dy + 500, DEC_X2 - 1500, dy + 1800)
        gds_arr.add_box(L_POLY, 0, DEC_X1 + 3000, dy + 400, DEC_X1 + 3300, dy + 1900)

    # 4. Differential Sense Amplifiers
    for col in range(NUM_COLS):
        cx = OFFSET_X + col * CW
        gds_arr.add_box(L_NWELL, 0, cx + 150, SA_Y1, cx + CW - 150, SA_Y2)
        gds_arr.add_box(L_DIFF, 0, cx + 250, SA_Y1 + 1000, cx + CW - 250, SA_Y2 - 1000)
        gds_arr.add_box(L_POLY, 0, cx + 450, SA_Y1 + 800, cx + 650, SA_Y2 - 800)
        gds_arr.add_box(L_POLY, 0, cx + 1150, SA_Y1 + 800, cx + 1350, SA_Y2 - 800)
        gds_arr.add_box(L_MET1, 0, cx + 100, SA_Y1 + 1500, cx + 650, SA_Y2)
        gds_arr.add_box(L_MET1, 0, cx + 1150, SA_Y1 + 1500, cx + 1700, SA_Y2)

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
