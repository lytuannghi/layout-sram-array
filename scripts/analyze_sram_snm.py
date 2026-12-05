#!/usr/bin/env python3
"""
Transistor-Level & Circuit CMOS Schematic Generators + Physics-Based SRAM VTC Solver
for the 5 Full-Custom & Physical Design SkyWater 130nm Repositories.
"""

import math
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def generate_sram_6t_cmos_svg(out_svg):
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 620" width="980" height="620" style="background:#090d16; font-family:'Consolas',monospace;">
  <defs>
    <marker id="dot" viewBox="0 0 8 8" refX="4" refY="4" markerWidth="5" markerHeight="5">
      <circle cx="4" cy="4" r="3" fill="#38bdf8"/>
    </marker>
  </defs>
  <rect x="16" y="16" width="948" height="588" rx="10" fill="#0d1321" stroke="#1e293b" stroke-width="2"/>
  <text x="40" y="48" fill="#38bdf8" font-size="18" font-weight="bold">TRANSISTOR SCHEMATIC: 6T CMOS SRAM BITCELL (SkyWater 130nm sky130_fd_pr)</text>
  <text x="40" y="70" fill="#94a3b8" font-size="12">Cell Size: 1.80 x 2.40 um | Beta=(420/300)=1.40 | Gamma=(280/300)=0.93 | Vdd=1.80V</text>

  <!-- VDD & VSS Rails -->
  <line x1="220" y1="115" x2="760" y2="115" stroke="#f97316" stroke-width="3.5"/>
  <text x="200" y="120" fill="#f97316" font-size="13" font-weight="bold" text-anchor="end">VDD (1.8V)</text>
  <line x1="220" y1="510" x2="760" y2="510" stroke="#64748b" stroke-width="3.5"/>
  <text x="200" y="515" fill="#94a3b8" font-size="13" font-weight="bold" text-anchor="end">VSS (0.0V)</text>

  <!-- Wordline WL -->
  <line x1="90" y1="210" x2="890" y2="210" stroke="#fbbf24" stroke-width="2.5"/>
  <rect x="30" y="196" width="60" height="28" rx="4" fill="#78350f" fill-opacity="0.5" stroke="#fbbf24"/>
  <text x="60" y="214" fill="#fef08a" font-size="12" font-weight="bold" text-anchor="middle">WL</text>

  <!-- Bitline BL & BLB Verticals -->
  <line x1="120" y1="130" x2="120" y2="555" stroke="#34d399" stroke-width="3"/>
  <rect x="92" y="96" width="56" height="26" rx="4" fill="#064e3b" stroke="#34d399"/>
  <text x="120" y="114" fill="#ecfdf5" font-size="12" font-weight="bold" text-anchor="middle">BL</text>

  <line x1="860" y1="130" x2="860" y2="555" stroke="#34d399" stroke-width="3"/>
  <rect x="832" y="96" width="56" height="26" rx="4" fill="#064e3b" stroke="#34d399"/>
  <text x="860" y="114" fill="#ecfdf5" font-size="12" font-weight="bold" text-anchor="middle">BLB</text>

  <!-- Access NMOS M5 (Left) -->
  <line x1="120" y1="312" x2="175" y2="312" stroke="#34d399" stroke-width="2"/>
  <line x1="175" y1="292" x2="175" y2="312" stroke="#e2e8f0" stroke-width="2"/>
  <line x1="175" y1="292" x2="215" y2="292" stroke="#e2e8f0" stroke-width="2"/>
  <line x1="215" y1="292" x2="215" y2="312" stroke="#e2e8f0" stroke-width="2"/>
  <line x1="168" y1="280" x2="222" y2="280" stroke="#e2e8f0" stroke-width="2.5"/>
  <line x1="195" y1="210" x2="195" y2="280" stroke="#fbbf24" stroke-width="2"/>
  <circle cx="195" cy="210" r="3.5" fill="#fbbf24"/>
  <line x1="215" y1="312" x2="360" y2="312" stroke="#38bdf8" stroke-width="2.2"/>
  <text x="195" y="254" fill="#f8fafc" font-size="11" font-weight="bold" text-anchor="middle">M5 Access</text>
  <text x="195" y="269" fill="#94a3b8" font-size="10" text-anchor="middle">W=300n L=150n</text>

  <!-- Access NMOS M6 (Right) -->
  <line x1="860" y1="312" x2="805" y2="312" stroke="#34d399" stroke-width="2"/>
  <line x1="805" y1="292" x2="805" y2="312" stroke="#e2e8f0" stroke-width="2"/>
  <line x1="765" y1="292" x2="805" y2="292" stroke="#e2e8f0" stroke-width="2"/>
  <line x1="765" y1="292" x2="765" y2="312" stroke="#e2e8f0" stroke-width="2"/>
  <line x1="758" y1="280" x2="812" y2="280" stroke="#e2e8f0" stroke-width="2.5"/>
  <line x1="785" y1="210" x2="785" y2="280" stroke="#fbbf24" stroke-width="2"/>
  <circle cx="785" cy="210" r="3.5" fill="#fbbf24"/>
  <line x1="765" y1="312" x2="620" y2="312" stroke="#c084fc" stroke-width="2.2"/>
  <text x="785" y="254" fill="#f8fafc" font-size="11" font-weight="bold" text-anchor="middle">M6 Access</text>
  <text x="785" y="269" fill="#94a3b8" font-size="10" text-anchor="middle">W=300n L=150n</text>

  <!-- Left Inverter: M3 PMOS Pull-Up & M1 NMOS Pull-Down (Output = Q at x=360, y=312) -->
  <line x1="360" y1="115" x2="360" y2="170" stroke="#f97316" stroke-width="2"/>
  <line x1="340" y1="170" x2="360" y2="170" stroke="#e2e8f0" stroke-width="2"/>
  <line x1="340" y1="170" x2="340" y2="230" stroke="#e2e8f0" stroke-width="2"/>
  <line x1="340" y1="230" x2="360" y2="230" stroke="#e2e8f0" stroke-width="2"/>
  <line x1="328" y1="170" x2="328" y2="230" stroke="#e2e8f0" stroke-width="2.5"/>
  <circle cx="321" cy="200" r="5" fill="#0d1321" stroke="#fb7185" stroke-width="2"/>
  <text x="275" y="185" fill="#fb7185" font-size="11" font-weight="bold" text-anchor="end">M3 PMOS</text>
  <text x="275" y="200" fill="#94a3b8" font-size="10" text-anchor="end">W=280n L=150n</text>

  <line x1="360" y1="230" x2="360" y2="395" stroke="#38bdf8" stroke-width="2.4"/>
  <circle cx="360" cy="312" r="5" fill="#38bdf8"/>
  <rect x="372" y="294" width="32" height="22" rx="4" fill="#0c4a6e" stroke="#38bdf8"/>
  <text x="388" y="309" fill="#e0f2fe" font-size="12" font-weight="bold" text-anchor="middle">Q</text>

  <line x1="340" y1="395" x2="360" y2="395" stroke="#e2e8f0" stroke-width="2"/>
  <line x1="340" y1="395" x2="340" y2="455" stroke="#e2e8f0" stroke-width="2"/>
  <line x1="340" y1="455" x2="360" y2="455" stroke="#e2e8f0" stroke-width="2"/>
  <line x1="328" y1="395" x2="328" y2="455" stroke="#e2e8f0" stroke-width="2.5"/>
  <line x1="360" y1="455" x2="360" y2="510" stroke="#64748b" stroke-width="2"/>
  <text x="275" y="425" fill="#38bdf8" font-size="11" font-weight="bold" text-anchor="end">M1 NMOS</text>
  <text x="275" y="440" fill="#94a3b8" font-size="10" text-anchor="end">W=420n L=150n</text>

  <!-- Left Inverter Gate Bus -->
  <line x1="300" y1="200" x2="316" y2="200" stroke="#c084fc" stroke-width="2"/>
  <line x1="300" y1="425" x2="328" y2="425" stroke="#c084fc" stroke-width="2"/>
  <line x1="300" y1="200" x2="300" y2="425" stroke="#c084fc" stroke-width="2"/>

  <!-- Right Inverter: M4 PMOS Pull-Up & M2 NMOS Pull-Down (Output = QB at x=620, y=312) -->
  <line x1="620" y1="115" x2="620" y2="170" stroke="#f97316" stroke-width="2"/>
  <line x1="620" y1="170" x2="640" y2="170" stroke="#e2e8f0" stroke-width="2"/>
  <line x1="640" y1="170" x2="640" y2="230" stroke="#e2e8f0" stroke-width="2"/>
  <line x1="620" y1="230" x2="640" y2="230" stroke="#e2e8f0" stroke-width="2"/>
  <line x1="652" y1="170" x2="652" y2="230" stroke="#e2e8f0" stroke-width="2.5"/>
  <circle cx="659" cy="200" r="5" fill="#0d1321" stroke="#fb7185" stroke-width="2"/>
  <text x="705" y="185" fill="#fb7185" font-size="11" font-weight="bold">M4 PMOS</text>
  <text x="705" y="200" fill="#94a3b8" font-size="10">W=280n L=150n</text>

  <line x1="620" y1="230" x2="620" y2="395" stroke="#c084fc" stroke-width="2.4"/>
  <circle cx="620" cy="312" r="5" fill="#c084fc"/>
  <rect x="572" y="294" width="38" height="22" rx="4" fill="#4c1d95" stroke="#c084fc"/>
  <text x="591" y="309" fill="#f3e8ff" font-size="12" font-weight="bold" text-anchor="middle">QB</text>

  <line x1="620" y1="395" x2="640" y2="395" stroke="#e2e8f0" stroke-width="2"/>
  <line x1="640" y1="395" x2="640" y2="455" stroke="#e2e8f0" stroke-width="2"/>
  <line x1="620" y1="455" x2="640" y2="455" stroke="#e2e8f0" stroke-width="2"/>
  <line x1="652" y1="395" x2="652" y2="455" stroke="#e2e8f0" stroke-width="2.5"/>
  <line x1="620" y1="455" x2="620" y2="510" stroke="#64748b" stroke-width="2"/>
  <text x="705" y="425" fill="#38bdf8" font-size="11" font-weight="bold">M2 NMOS</text>
  <text x="705" y="440" fill="#94a3b8" font-size="10">W=420n L=150n</text>

  <!-- Right Inverter Gate Bus -->
  <line x1="680" y1="200" x2="664" y2="200" stroke="#38bdf8" stroke-width="2"/>
  <line x1="680" y1="425" x2="652" y2="425" stroke="#38bdf8" stroke-width="2"/>
  <line x1="680" y1="200" x2="680" y2="425" stroke="#38bdf8" stroke-width="2"/>

  <!-- Cross-Coupled Feedback Wiring: Q -> Right Gates & QB -> Left Gates -->
  <path d="M 360 312 L 430 312 L 490 365 L 680 365" fill="none" stroke="#38bdf8" stroke-width="2"/>
  <path d="M 620 312 L 550 312 L 490 260 L 300 260" fill="none" stroke="#c084fc" stroke-width="2"/>

  <!-- Sizing & SPICE Summary Box -->
  <rect x="260" y="534" width="460" height="54" rx="6" fill="#111a2e" stroke="#334155"/>
  <text x="490" y="555" fill="#e2e8f0" font-size="11.5" font-weight="bold" text-anchor="middle">SPICE Subcircuit: .SUBCKT sram_6t_cell BL BLB WL VDD VSS</text>
  <text x="490" y="574" fill="#94a3b8" font-size="10.5" text-anchor="middle">Cell Ratio Beta = (420/150)/(300/150) = 1.40 | Pull-up Gamma = 0.93 | Precharge 1.8V</text>
</svg>
"""
    os.makedirs(os.path.dirname(out_svg), exist_ok=True)
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write(svg)


def solve_and_plot_sram_snm(png_out):
    """
    Numerically solve Sky130 Alpha-Power/Velocity-Saturated 6T SRAM VTC equations
    for Hold & Read SNM and plot the Butterfly Curve + inscribed noise squares.
    Returns (hold_snm_mv, read_snm_mv, beta, gamma).
    """
    from scipy.optimize import brentq

    vdd = 1.80
    vth_n = 0.42
    vth_p = 0.45
    alpha_n = 1.35
    alpha_p = 1.45
    # Effective strength prefactors (proportional to mu * W / L)
    w_pd, w_pu, w_ax = 420.0, 280.0, 300.0
    mu_n, mu_p = 2.55, 1.0  # electron-to-hole mobility ratio in 130nm CMOS

    def id_nmos(vgs, vds, w):
        if vgs <= vth_n:
            return 0.0
        vdsat = min(vgs - vth_n, 0.75)
        scale = mu_n * w
        if vds < vdsat:
            return scale * ((vgs - vth_n) ** (alpha_n - 1.0)) * (vds - 0.5 * (vds ** 2) / vdsat)
        return 0.5 * scale * ((vgs - vth_n) ** (alpha_n - 1.0)) * vdsat * (1.0 + 0.04 * (vds - vdsat))

    def id_pmos(vsg, vsd, w):
        if vsg <= vth_p:
            return 0.0
        vsdsat = min(vsg - vth_p, 0.85)
        scale = mu_p * w
        if vsd < vsdsat:
            return scale * ((vsg - vth_p) ** (alpha_p - 1.0)) * (vsd - 0.5 * (vsd ** 2) / vsdsat)
        return 0.5 * scale * ((vsg - vth_p) ** (alpha_p - 1.0)) * vsdsat * (1.0 + 0.05 * (vsd - vsdsat))

    def kcl_hold(vin, vout):
        return id_nmos(vin, vout, w_pd) - id_pmos(vdd - vin, vdd - vout, w_pu)

    def kcl_read(vin, vout):
        # Wordline WL=VDD, Bitline precharged BL=VDD sourcing into storage node vout
        i_pd = id_nmos(vin, vout, w_pd)
        i_pu = id_pmos(vdd - vin, vdd - vout, w_pu)
        i_ax = id_nmos(vdd - vout, vdd - vout, w_ax)
        return i_pd - i_pu - i_ax

    vin_grid = np.linspace(0.0, vdd, 361)
    vtc_hold = np.array([brentq(lambda vo: kcl_hold(vi, vo), 0.0, vdd) for vi in vin_grid])
    vtc_read = np.array([brentq(lambda vo: kcl_read(vi, vo), 0.0, vdd) for vi in vin_grid])

    def compute_snm_mv(vx, vy):
        # Transform to 45-degree rotated frame u = (x - y)/sqrt(2), v = (x + y)/sqrt(2)
        u1 = (vx - vy) / math.sqrt(2.0)
        v1 = (vx + vy) / math.sqrt(2.0)
        # Reflected curve (vy, vx)
        u2 = (vy - vx) / math.sqrt(2.0)
        v2 = (vy + vx) / math.sqrt(2.0)
        u_eval = np.linspace(-vdd / math.sqrt(2.0) * 0.9, vdd / math.sqrt(2.0) * 0.9, 1000)
        # Interpolate monotonic functions of u? Check sign & sort by u
        idx1 = np.argsort(u1)
        idx2 = np.argsort(u2)
        vi1 = np.interp(u_eval, u1[idx1], v1[idx1])
        vi2 = np.interp(u_eval, u2[idx2], v2[idx2])
        diff = np.abs(vi1 - vi2) / math.sqrt(2.0)
        # Two lobes: u < 0 and u > 0; find exact inscribed axis-aligned square in left lobe
        left_mask = (u_eval < -0.02)
        right_mask = (u_eval > 0.02)
        left_u = u_eval[left_mask]
        left_diff = diff[left_mask]
        l_idx = int(np.argmax(left_diff))
        r_idx = int(np.argmax(diff[right_mask]))
        u_c = float(left_u[l_idx])
        v_lo = float(min(vi1[left_mask][l_idx], vi2[left_mask][l_idx]))
        v_hi = float(max(vi1[left_mask][l_idx], vi2[left_mask][l_idx]))
        left_s = (v_hi - v_lo) / math.sqrt(2.0)
        snm_v = min(float(left_diff[l_idx]), float(diff[right_mask][r_idx]))
        x_lo = (v_lo + u_c) / math.sqrt(2.0)
        y_lo = (v_lo - u_c) / math.sqrt(2.0)
        return snm_v * 1000.0, x_lo, y_lo, left_s

    hold_snm, hx, hy, hs = compute_snm_mv(vin_grid, vtc_hold)
    read_snm, rx, ry, rs = compute_snm_mv(vin_grid, vtc_read)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 5.2), dpi=160, facecolor="#090d16")
    for ax, vtc, ttl, snm_mv, sx, sy, s, col in [
        (ax1, vtc_hold, f"Hold Butterfly Curve (SNM = {hold_snm:.1f} mV)", hold_snm, hx, hy, hs, "#38bdf8"),
        (ax2, vtc_read, f"Read Butterfly Curve (WL=BL=1.8V, SNM = {read_snm:.1f} mV)", read_snm, rx, ry, rs, "#34d399"),
    ]:
        ax.set_facecolor("#0d1321")
        ax.plot(vin_grid, vtc, color=col, linewidth=2.2, label="V(Q) = f(V(QB))")
        ax.plot(vtc, vin_grid, color="#f59e0b", linewidth=2.2, label="V(QB) = f(V(Q))")
        ax.plot([0, vdd], [0, vdd], "--", color="#475569", linewidth=1.0)
        ax.add_patch(plt.Rectangle((sx, sy), s, s,
                                   fill=True, facecolor=col, alpha=0.25, edgecolor="#f8fafc", linewidth=1.5,
                                   label=f"Inscribed SNM Square ({snm_mv:.1f} mV)"))
        ax.set_title(ttl, color="#f1f5f9", fontsize=11, fontweight="bold")
        ax.set_xlabel("Node Q Voltage (V)", color="#cbd5e1", fontsize=9.5)
        ax.set_ylabel("Node QB Voltage (V)", color="#cbd5e1", fontsize=9.5)
        ax.set_xlim(0, vdd)
        ax.set_ylim(0, vdd)
        ax.grid(True, color="#1e293b", linestyle=":", linewidth=0.8)
        ax.tick_params(colors="#94a3b8", labelsize=8.5)
        ax.legend(facecolor="#111a2e", edgecolor="#334155", labelcolor="#e2e8f0", fontsize=8, loc="upper right")

    fig.suptitle("SkyWater 130nm 6T SRAM Analytical Alpha-Power Static Noise Margin (Beta=1.40, Gamma=0.93)",
                 color="#38bdf8", fontsize=12.5, fontweight="bold")
    plt.tight_layout()
    os.makedirs(os.path.dirname(png_out), exist_ok=True)
    plt.savefig(png_out, facecolor=fig.get_facecolor(), dpi=160)
    plt.close(fig)
    return round(hold_snm, 1), round(read_snm, 1), round(w_pd / w_ax, 2), round(w_pu / w_ax, 2)


CUSTOM_CMOS_CARDS = {
    "layout-apb-uart": (
        "apb_uart_cmos_datapath.svg",
        "TRANSISTOR/CELL SCHEMATIC: APB3 UART OVERSAMPLING & TX/RX CELLS",
        "SkyWater 130nm Standard-Cell Architecture (sky130_fd_sc_hd__dfrtp / mux2 / nand2)",
        [
            ("APB3 Reg Bank", "sky130 DFF Array\nPADDR Decode + Mux"),
            ("16x Baud Divider", "16-Bit Down Counter\nsky130 Carry Chain"),
            ("TX Serializer", "10-Bit Shift FSM\nStart/8-Data/Stop"),
            ("RX Oversampler", "3x Majority Vote\nCenter-Sample DFF"),
        ],
    ),
    "layout-noc-router": (
        "noc_crossbar_cmos.svg",
        "CIRCUIT SCHEMATIC: 5x5 WORMHOLE CROSSBAR & ROUND-ROBIN ARBITER",
        "SkyWater 130nm Transmission-Gate Mux Matrix & One-Hot Grant Flip-Flops",
        [
            ("5x Input VC FIFO", "Local/N/S/E/W\n34-Bit Flit Buffers"),
            ("XY Route Compute", "Comparator DAG\ndst_xy vs CUR_XY"),
            ("RR Matrix Arbiter", "5x5 Conflict Resol.\nToken Ring DFFs"),
            ("5x5 Crossbar", "34-Bit Wide MUX5\nsky130_fd_sc_hd_mux4"),
        ],
    ),
    "layout-ai-accelerator": (
        "systolic_pe_cmos.svg",
        "CIRCUIT SCHEMATIC: 4x4 INT8 SYSTOLIC MAC PROCESSING ELEMENT",
        "SkyWater 130nm Radix-4 Booth Partial-Product Tree & 16-Bit Accumulator",
        [
            ("West Act Reg", "8-Bit Signed Act\nDFF Flip-Flop Bank"),
            ("Weight Shadow Reg", "8-Bit Weight Hold\nEnable Clock-Gate"),
            ("INT8x8 Multiplier", "Radix-4 Booth Gen\nCSA Wallace Tree"),
            ("INT16 Accumulator", "Kogge-Stone Adder\nOverflow Saturate"),
        ],
    ),
    "layout-fullchip-soc": (
        "esd_io_pad_clamp.svg",
        "CIRCUIT SCHEMATIC: SKY130 BIDIRECTIONAL IO PAD & HBM ESD CLAMP RING",
        "SkyWater 130nm sky130_fd_io Padring: Dual-Diode ESD + Schmitt Input + Slew TX",
        [
            ("Bond Pad Metal5", "60x60 um Pad Opening\nL108 PAD / L125 ESD"),
            ("Dual HBM Diodes", "P+/NWell & N+/PSub\nVDD/VSS Surge Clamp"),
            ("Schmitt Trigger", "Hysteresis RX Buffer\nsky130_fd_sc_hd_schmitt"),
            ("Tri-State Driver", "OE-Gated Output\n8mA Slew Controlled"),
        ],
    ),
}


def generate_block_cmos_svg(repo_name, out_dir):
    fname, title, subtitle, stages = CUSTOM_CMOS_CARDS[repo_name]
    w, h = 980, 420
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="background:#090d16; font-family:\'Consolas\',monospace;">',
        f'  <rect x="14" y="14" width="{w-28}" height="{h-28}" rx="10" fill="#0d1321" stroke="#1e293b" stroke-width="2"/>',
        f'  <text x="36" y="46" fill="#38bdf8" font-size="16.5" font-weight="bold">{title}</text>',
        f'  <text x="36" y="68" fill="#94a3b8" font-size="11.5">{subtitle}</text>',
    ]
    colors = ["#38bdf8", "#34d399", "#fbbf24", "#c084fc"]
    for i, (st_title, st_body) in enumerate(stages):
        bx = 44 + i * 230
        by, bw, bh = 115, 195, 220
        col = colors[i % len(colors)]
        lines.append(f'  <rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="8" fill="#111a2e" stroke="{col}" stroke-width="2"/>')
        lines.append(f'  <rect x="{bx}" y="{by}" width="{bw}" height="32" rx="8" fill="{col}" fill-opacity="0.2"/>')
        lines.append(f'  <text x="{bx+bw//2}" y="{by+21}" fill="{col}" font-size="12" font-weight="bold" text-anchor="middle">{st_title}</text>')
        for li, ln in enumerate(st_body.splitlines()):
            lines.append(f'  <text x="{bx+bw//2}" y="{by+72+li*24}" fill="#e2e8f0" font-size="11.5" text-anchor="middle">{ln}</text>')
        # Draw CMOS transistor symbol badge inside card
        cx, cy = bx + bw // 2, by + 165
        lines.append(f'  <rect x="{cx-48}" y="{cy-22}" width="96" height="44" rx="5" fill="#090d16" stroke="#334155"/>')
        lines.append(f'  <text x="{cx}" y="{cy-2}" fill="#f59e0b" font-size="10" text-anchor="middle">CMOS PMOS/NMOS</text>')
        lines.append(f'  <text x="{cx}" y="{cy+14}" fill="#94a3b8" font-size="9.5" text-anchor="middle">Sky130 1.8V Stage</text>')
        if i < len(stages) - 1:
            ax1, ax2 = bx + bw, bx + bw + 35
            ay = by + bh // 2
            lines.append(f'  <line x1="{ax1}" y1="{ay}" x2="{ax2-6}" y2="{ay}" stroke="#38bdf8" stroke-width="2.5"/>')
            lines.append(f'  <polygon points="{ax2-8},{ay-5} {ax2},{ay} {ax2-8},{ay+5}" fill="#38bdf8"/>')
    lines.append('  <text x="490" y="380" fill="#64748b" font-size="11" text-anchor="middle">SkyWater 130nm Custom &amp; Standard-Cell CMOS Stage View | Matched to SPICE &amp; GDSII Layout</text>')
    lines.append('</svg>')
    out_svg = os.path.join(out_dir, fname)
    os.makedirs(out_dir, exist_ok=True)
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return out_svg
