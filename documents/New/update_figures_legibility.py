"""
update_figures_legibility.py
Redesigns conceptual figures with large, print-optimized typography:
1. fig_irc_decision_tree.png: Figure 3.3 (Large bold text, colored header banners, zero empty space)
2. fig_architecture.png: Figure 3.1 (Snug canvas, 11pt+ equivalent text inside boxes, bold arrow badges)
3. fig_quarter_car_model.png: Figure 3.2 (Large bold differential equation and mechanical labels)
"""

import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

fig_dir = r"documents/New/figures"
os.makedirs(fig_dir, exist_ok=True)

# =============================================================
# 1. Figure 3.3: IRC:82 Maintenance Categorization Matrix
# =============================================================
print("Generating print-optimized fig_irc_decision_tree.png...")
fig, ax = plt.subplots(figsize=(8.8, 3.8), dpi=300)
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis('off')

def draw_irc_card(x, y, w, h, cat, sub, crit, action, cost, bg, border):
    # Main outer box
    box = patches.FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.8', facecolor=bg, edgecolor=border, lw=2.4)
    ax.add_patch(box)
    
    # Header Banner
    banner = patches.FancyBboxPatch((x+0.5, y+h-17), w-1.0, 16.0, boxstyle='round,pad=0.4', facecolor=border, edgecolor='none')
    ax.add_patch(banner)
    ax.text(x + w/2, y + h - 6.2, cat, ha='center', va='center', fontsize=13.0, fontweight='bold', color='#FFFFFF')
    ax.text(x + w/2, y + h - 12.8, sub, ha='center', va='center', fontsize=10.2, fontweight='bold', color='#FFFFFF')
    
    # Severity Criteria
    ax.text(x + 2.0, y + h - 22.0, 'SEVERITY CRITERIA', fontsize=10.0, fontweight='bold', color=border)
    y_pos = y + h - 28.5
    for c in crit:
        ax.text(x + 2.5, y_pos, f'• {c}', fontsize=9.6, fontweight='bold', color='#0F172A')
        y_pos -= 5.8
        
    # Subtle divider
    ax.plot([x+2.0, x+w-2.0], [y + 36.5, y + 36.5], color='#94A3B8', lw=1.2, linestyle=':')
    
    # Prescribed Intervention
    ax.text(x + 2.0, y + 31.5, 'REPAIR PROTOCOL', fontsize=10.0, fontweight='bold', color=border)
    y_pos = y + 25.0
    for a in action:
        ax.text(x + 2.5, y_pos, f'• {a}', fontsize=9.6, fontweight='bold', color='#0F172A')
        y_pos -= 5.8
        
    # Cost Pill at bottom (full width with generous margins)
    cost_pill = patches.FancyBboxPatch((x+1.5, y+2.2), w-3.0, 9.0, boxstyle='round,pad=0.4', facecolor='#FFFFFF', edgecolor=border, lw=1.8)
    ax.add_patch(cost_pill)
    ax.text(x + w/2, y + 6.7, cost, ha='center', va='center', fontsize=10.8, fontweight='bold', color='#0F172A')

draw_irc_card(2.0, 2, 30.0, 96, 'CATEGORY A', 'Routine Surface Distress',
              ['Depth < 2.5 cm', 'Area < 1,000 cm²', 'Dynamic IRI < 4.0 m/km'],
              ['IRC:82 Cl. 5.1 Slurry Seal', 'Bituminous Emulsion', 'Prevent Water Seepage'],
              'Est. Cost: ₹250 – ₹600', '#F0F7FF', '#1D4ED8')

draw_card = draw_irc_card
draw_card(35.0, 2, 30.0, 96, 'CATEGORY B', 'Intermediate Distress',
          ['Depth 2.5 – 5.0 cm', 'Area 1,000 – 5,000 cm²', 'Dynamic IRI 4.0 – 8.0 m/km'],
          ['IRC:82 Cl. 6.2 Tack Coat', 'Hot Mix Asphalt (HMA)', 'Vibratory Compaction'],
          'Est. Cost: ₹800 – ₹2,500', '#FFFBEB', '#B45309')

draw_card(68.0, 2, 30.0, 96, 'CATEGORY C', 'Structural Base Failure',
          ['Depth > 5.0 cm', 'Area > 5,000 cm²', 'Dynamic IRI > 8.0 m/km'],
          ['IRC:82 Cl. 6.4 Cold Milling', 'Subgrade Recompaction', 'DBM Structural Overlay'],
          'Est. Cost: ₹3,000 – ₹15,000+', '#FEF2F2', '#B91C1C')

plt.tight_layout(pad=0.2)
plt.savefig(os.path.join(fig_dir, "fig_irc_decision_tree.png"), dpi=300, bbox_inches='tight')
plt.close()
print("Saved fig_irc_decision_tree.png successfully.")

# =============================================================
# 2. Figure 3.1: Architecture Pipeline Flowchart
# =============================================================
print("Generating print-optimized fig_architecture.png...")
fig, ax = plt.subplots(figsize=(8.8, 4.6), dpi=300)
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis('off')

def draw_arch_box(x, y, w, h, title, items, bg, border):
    box = patches.FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.8', facecolor=bg, edgecolor=border, lw=2.2)
    ax.add_patch(box)
    ax.text(x + w/2, y + h - 6.5, title, ha='center', va='center', fontsize=11.2, fontweight='bold', color='#0F172A')
    y_text = y + h - 14.0
    for itm in items:
        ax.text(x + 2.5, y_text, f'• {itm}', fontsize=9.4, fontweight='bold', color='#1E293B')
        y_text -= 6.2

# 1. Edge Acquisition
draw_arch_box(2, 6, 28, 88, "1. Edge Telemetry Rig",
              ["Dashcam 1080p @ 30 FPS",
               "Handlebar Mount Rig",
               "6-Axis IMU @ 50 Hz",
               "Sub-10ms GPS Clock Sync"],
              "#EFF6FF", "#2563EB")

# 2A. Deep Vision Backbone
draw_arch_box(34, 53, 31, 41, "2A. Deep Vision Backbone",
              ["YOLO11m-Seg Segmentation",
               "Foveated SAHI Corridor",
               "Multi-Scale TTA (0.85x, 1.15x)",
               "Shadow Laplacian Gate"],
              "#F0FDF4", "#16A34A")

# 2B. Suspension Dynamics
draw_arch_box(34, 6, 31, 41, "2B. Suspension Dynamics",
              ["Quarter-Car 2-DOF Model",
               "Online RLS Identification",
               "Resonant Freq (fn = 5.0 Hz)",
               "Morlet & Ricker Wavelets"],
              "#FEFCE8", "#CA8A04")

# 3. Fusion Engine
draw_arch_box(69, 53, 29, 41, "3. Cross-Attention Fusion",
              ["Spatio-Temporal Transformer",
               "Physics GBDT Forest",
               "Stacked Meta-Learner",
               "ROC-AUC: 0.8905 | Prec: 86%"],
              "#FEF2F2", "#DC2626")

# 4. Municipal Action
draw_arch_box(69, 6, 29, 41, "4. Municipal Civil Action",
              ["IRC:82-2015 Category (A/B/C)",
               "Metric Depth & Surface Area",
               "Asphalt Tonnage Calc",
               "Direct Repair Cost in INR"],
              "#F5F3FF", "#7C3AED")

# Arrow helper
def draw_arrow(x1, y1, x2, y2, label=None, label_y_offset=0):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(facecolor='#0F172A', edgecolor='#0F172A', width=2.0, headwidth=7.5, shrink=0.03))
    if label:
        ax.text((x1+x2)/2, (y1+y2)/2 + label_y_offset, label,
                ha='center', va='center', fontsize=8.6, fontweight='bold', color='#0F172A',
                bbox=dict(boxstyle="round,pad=0.25", facecolor='#FFFFFF', edgecolor='#64748B', lw=1.2))

# Connections
draw_arrow(30, 73.5, 34, 73.5, "RGB Video")
draw_arrow(30, 26.5, 34, 26.5, "6-Axis IMU")
draw_arrow(65, 73.5, 69, 73.5, "Visual Tokens")
draw_arrow(65, 26.5, 69, 65.0, "Shocklets", label_y_offset=4.5)
draw_arrow(83.5, 53, 83.5, 47, "Hazard", label_y_offset=0)

plt.tight_layout(pad=0.2)
plt.savefig(os.path.join(fig_dir, "fig_architecture.png"), dpi=300, bbox_inches='tight')
plt.close()
print("Saved fig_architecture.png successfully.")

# =============================================================
# 3. Figure 3.2: Quarter-Car Suspension Model
# =============================================================
print("Generating print-optimized fig_quarter_car_model.png...")
fig, ax = plt.subplots(figsize=(7.2, 5.4), dpi=300)
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis('off')

# Sprung Mass box
rect_s = patches.FancyBboxPatch((15, 68), 70, 26, boxstyle="round,pad=1.0", facecolor="#EFF6FF", edgecolor="#2563EB", lw=2.5)
ax.add_patch(rect_s)
ax.text(50, 84, "Sprung Mass ($m_s$)", ha='center', va='center', fontsize=14, fontweight='bold', color="#0F172A")
ax.text(50, 78, "Chassis & Phone Accelerometer Mount", ha='center', va='center', fontsize=11, fontweight='bold', color="#1E40AF")
ax.text(50, 72, r"$m_s \ddot{z}_s + c_s(\dot{z}_s - \dot{z}_u) + k_s(z_s - z_u) = 0$", ha='center', va='center', fontsize=11.5, fontweight='bold', color="#0F172A")

# Spring & Damper
ax.plot([34, 34], [68, 48], color='#0F172A', lw=2.8)
ax.plot([66, 66], [68, 48], color='#0F172A', lw=2.8)
ax.text(27, 58, "Spring\n$k_s$", ha='right', va='center', fontsize=12, fontweight='bold', color='#0F172A')
ax.text(73, 58, "Damper\n$c_s$", ha='left', va='center', fontsize=12, fontweight='bold', color='#0F172A')

# Unsprung Mass box
rect_u = patches.FancyBboxPatch((24, 32), 52, 16, boxstyle="round,pad=1.0", facecolor="#FEFCE8", edgecolor="#CA8A04", lw=2.5)
ax.add_patch(rect_u)
ax.text(50, 42.5, "Unsprung Mass ($m_u$)", ha='center', va='center', fontsize=13, fontweight='bold', color="#0F172A")
ax.text(50, 36.5, "Front Wheel & Telescopic Fork Assembly", ha='center', va='center', fontsize=10.5, fontweight='bold', color="#854D0E")

# Tire Compliance
ax.plot([50, 50], [32, 18], color='#0F172A', lw=2.8)
ax.text(55, 25, "Tire Compliance $k_t$", ha='left', va='center', fontsize=12, fontweight='bold', color='#0F172A')

# Ground Surface Profile
ground_x = np.linspace(8, 92, 300)
ground_y = 18 - 9 * np.exp(-((ground_x - 50)/7.5)**2)
ax.plot(ground_x, ground_y, color='#0F172A', lw=3.8)
ax.fill_between(ground_x, 3, ground_y, color='#CBD5E1', alpha=0.6)
ax.text(50, 8.5, "Road Surface Profile $z_r(t)$ [Pothole Depression]", ha='center', va='center', fontsize=12, fontweight='bold', color="#0F172A")

# Kinetic arrows
ax.annotate('Measured $\\ddot{z}_s(t)$', xy=(85, 81), xytext=(92, 81),
            arrowprops=dict(arrowstyle="->", lw=2.2, color='#DC2626'), fontsize=11.5, fontweight='bold', color='#DC2626')
ax.annotate('Wheel $\\dot{z}_u(t)$', xy=(76, 40), xytext=(88, 40),
            arrowprops=dict(arrowstyle="->", lw=2.2, color='#D97706'), fontsize=11.5, fontweight='bold', color='#D97706')

plt.tight_layout(pad=0.2)
plt.savefig(os.path.join(fig_dir, "fig_quarter_car_model.png"), dpi=300, bbox_inches='tight')
plt.close()
print("Saved fig_quarter_car_model.png successfully.")

