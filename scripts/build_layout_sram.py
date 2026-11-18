# ============================================================================
# File: build_layout_sram.py
# Description: Generates Custom Layout GDSII for 6T SRAM Bitcell & 1Kb Array
# Technology: SkyWater 130nm (sky130_fd_pr)
# ============================================================================

import os
import struct

class GDSWriter:
    def __init__(self, filename, libname="SRAM_LIB"):
        self.filename = filename
        self.libname = libname
        self.f = open(filename, "wb")
        self.write_record(0x0002, struct.pack(">h", 600))
        self.write_record(0x0102, b"\x00"*24)
        name_bytes = (libname + "\x00").encode("ascii")
        if len(name_bytes) % 2 != 0: name_bytes += b"\x00"
        self.write_record(0x0206, name_bytes)
        self.write_record(0x0305, struct.pack(">dd", 0.001, 1e-9))

    def write_record(self, rec_type, data=b""):
        rec_len = 4 + len(data)
        self.f.write(struct.pack(">HH", rec_len, rec_type))
        if data: self.f.write(data)

    def start_structure(self, strname):
        self.write_record(0x0502, b"\x00"*24)
        name_bytes = (strname + "\x00").encode("ascii")
        if len(name_bytes) % 2 != 0: name_bytes += b"\x00"
        self.write_record(0x0606, name_bytes)

    def end_structure(self):
        self.write_record(0x0700)

    def add_box(self, layer, datatype, x1, y1, x2, y2):
        coords = [x1, y1, x2, y1, x2, y2, x1, y2, x1, y1]
        self.write_record(0x0800)
        self.write_record(0x0d02, struct.pack(">h", layer))
        self.write_record(0x0e02, struct.pack(">h", datatype))
        self.write_record(0x1003, struct.pack(f">{len(coords)}i", *coords))
        self.write_record(0x1100)

    def close(self):
        self.write_record(0x0400)
        self.f.close()

def build_sram_layouts(bitcell_path, array_path):
    os.makedirs(os.path.dirname(bitcell_path), exist_ok=True)

    L_NWELL   = 64
    L_DIFF    = 65
    L_POLY    = 66
    L_CONTACT = 67
    L_MET1    = 68
    L_VIA1    = 69
    L_MET2    = 70
    L_PIN     = 108

    # ------------------------------------------------------------------------
    # 1. 6T SRAM Bitcell Layout (Width: 1.8 um, Height: 2.4 um)
    # ------------------------------------------------------------------------
    CW = 1800 # 1800 nm = 1.8 um
    CH = 2400 # 2400 nm = 2.4 um

    gds_cell = GDSWriter(bitcell_path, "SRAM_6T_BITCELL")
    gds_cell.start_structure("sram_6t_cell")

    # Central N-Well for 2 PMOS Pull-Up Transistors
    gds_cell.add_box(L_NWELL, 0, 500, 400, 1300, 2000)

    # NMOS Pulldown & Access Diffusions (Left & Right)
    gds_cell.add_box(L_DIFF, 0, 100, 200, 450, 2200) # Left NMOS
    gds_cell.add_box(L_DIFF, 0, 1350, 200, 1700, 2200) # Right NMOS
    # PMOS Load Diffusion (Center)
    gds_cell.add_box(L_DIFF, 0, 600, 600, 1200, 1800)

    # Polysilicon Gates (Cross-Coupled Inverter Gates + Access Gates)
    gds_cell.add_box(L_POLY, 0, 300, 500, 450, 1600)  # Left Inverter Gate
    gds_cell.add_box(L_POLY, 0, 1350, 800, 1500, 1900) # Right Inverter Gate
    # Wordline Poly Strip (Access Gates)
    gds_cell.add_box(L_POLY, 0, 50, 2000, CW - 50, 2250)

    # Contacts
    gds_cell.add_box(L_CONTACT, 0, 180, 400, 340, 560)
    gds_cell.add_box(L_CONTACT, 0, 1460, 400, 1620, 560)
    gds_cell.add_box(L_CONTACT, 0, 800, 800, 960, 960)

    # Metal 1 Horizontal Wordline (WL) & Power Rails (VDD, GND)
    gds_cell.add_box(L_MET1, 0, 0, 0, CW, 200)       # GND Rail
    gds_cell.add_box(L_MET1, 0, 0, 1100, CW, 1300)   # VDD Rail
    gds_cell.add_box(L_MET1, 0, 0, 2050, CW, 2350)   # Wordline (WL)

    # Metal 2 Vertical Bitline (BL) and Bitline-Bar (BLB)
    gds_cell.add_box(L_MET2, 0, 100, 0, 350, CH)    # BL (Left)
    gds_cell.add_box(L_MET2, 0, 1450, 0, 1700, CH)  # BLB (Right)

    gds_cell.end_structure()
    gds_cell.close()
    print(f"[SUCCESS] Built 6T Bitcell GDS: {bitcell_path}")

    # ------------------------------------------------------------------------
    # 2. 1Kb (32x32) SRAM Array Layout + Row Decoder + Sense Amps
    # ------------------------------------------------------------------------
    gds_arr = GDSWriter(array_path, "SRAM_1KB_ARRAY")
    gds_arr.start_structure("sram_1kb_top")

    NUM_ROWS = 32
    NUM_COLS = 32
    ARRAY_W = NUM_COLS * CW # 32 * 1.8 um = 57.6 um (57600 nm)
    ARRAY_H = NUM_ROWS * CH # 32 * 2.4 um = 76.8 um (76800 nm)

    OFFSET_X = 25000 # Left margin for 5-to-32 Row Decoder (25 um)
    OFFSET_Y = 20000 # Bottom margin for Precharge, Column MUX & Sense Amps (20 um)

    TOTAL_W = OFFSET_X + ARRAY_W + 15000
    TOTAL_H = OFFSET_Y + ARRAY_H + 15000

    # Draw 32x32 Bitcell Matrix
    for row in range(NUM_ROWS):
        ry = OFFSET_Y + row * CH
        # Continuous Horizontal Wordline on Metal 1 across all 32 columns
        gds_arr.add_box(L_MET1, 0, 5000, ry + 2050, OFFSET_X + ARRAY_W, ry + 2350)
        # Power Rails
        gds_arr.add_box(L_MET1, 0, OFFSET_X, ry, OFFSET_X + ARRAY_W, ry + 200)
        gds_arr.add_box(L_MET1, 0, OFFSET_X, ry + 1100, OFFSET_X + ARRAY_W, ry + 1300)

        for col in range(NUM_COLS):
            cx = OFFSET_X + col * CW
            # Internal cell features
            gds_arr.add_box(L_NWELL, 0, cx + 500, ry + 400, cx + 1300, ry + 2000)
            gds_arr.add_box(L_DIFF, 0, cx + 100, ry + 200, cx + 450, ry + 2200)
            gds_arr.add_box(L_DIFF, 0, cx + 1350, ry + 200, cx + 1700, ry + 2200)
            gds_arr.add_box(L_POLY, 0, cx + 300, ry + 500, cx + 450, ry + 1600)
            gds_arr.add_box(L_POLY, 0, cx + 1350, ry + 800, cx + 1500, ry + 1900)

    # Vertical Continuous Bitlines (BL & BLB) on Metal 2
    for col in range(NUM_COLS):
        cx = OFFSET_X + col * CW
        # BL
        gds_arr.add_box(L_MET2, 0, cx + 100, 5000, cx + 350, OFFSET_Y + ARRAY_H + 5000)
        # BLB
        gds_arr.add_box(L_MET2, 0, cx + 1450, 5000, cx + 1700, OFFSET_Y + ARRAY_H + 5000)

    # 3. 5-to-32 Row Decoder Block (Left of Array)
    DEC_X1, DEC_Y1 = 4000, OFFSET_Y
    DEC_X2, DEC_Y2 = OFFSET_X - 3000, OFFSET_Y + ARRAY_H
    gds_arr.add_box(L_NWELL, 0, DEC_X1, DEC_Y1, DEC_X2, DEC_Y2)
    for r in range(NUM_ROWS):
        dy = OFFSET_Y + r * CH
        # Decoder NAND/Inverter output driver driving Wordline
        gds_arr.add_box(L_MET1, 0, DEC_X1 + 1000, dy + 500, OFFSET_X, dy + 2200)
        gds_arr.add_box(L_DIFF, 0, DEC_X1 + 1500, dy + 700, DEC_X2 - 1500, dy + 1800)
        gds_arr.add_box(L_POLY, 0, DEC_X1 + 3000, dy + 600, DEC_X1 + 3300, dy + 2000)

    # 4. Column Precharge & Sense Amplifiers (Bottom of Array)
    SA_Y1, SA_Y2 = 4000, OFFSET_Y - 2000
    for col in range(NUM_COLS):
        cx = OFFSET_X + col * CW
        gds_arr.add_box(L_NWELL, 0, cx, SA_Y1, cx + CW, SA_Y2)
        # Differential Sense Amp Pair
        gds_arr.add_box(L_DIFF, 0, cx + 200, SA_Y1 + 1000, cx + CW - 200, SA_Y2 - 1000)
        gds_arr.add_box(L_POLY, 0, cx + 400, SA_Y1 + 800, cx + 600, SA_Y2 - 800)
        gds_arr.add_box(L_POLY, 0, cx + 1200, SA_Y1 + 800, cx + 1400, SA_Y2 - 800)
        # Connect BL/BLB into Sense Amp
        gds_arr.add_box(L_MET1, 0, cx + 100, SA_Y1 + 1500, cx + 600, SA_Y2)
        gds_arr.add_box(L_MET1, 0, cx + 1200, SA_Y1 + 1500, cx + 1700, SA_Y2)

    gds_arr.end_structure()
    gds_arr.close()
    print(f"[SUCCESS] Built 1Kb SRAM Array GDS: {array_path}")

if __name__ == "__main__":
    b_path = r"D:\CODE\GGANTIGRAVITY\layout-sram-array\gds\sram_6t_bitcell.gds"
    a_path = r"D:\CODE\GGANTIGRAVITY\layout-sram-array\gds\sram_1kb_array.gds"
    build_sram_layouts(b_path, a_path)
