# Databricks notebook source
# DBTITLE 1,Figure 1
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker as ticker

# ==========================================
# 1. 精确数据录入 (Data Entry from Images)
# ==========================================
# 数据来源：用户提供的 Strategic Metals Invest 历史价格表格截图
# 时间点均为每年的 Jan 1st

data = {
    "Date": pd.to_datetime([
        "2018-01-01", "2019-01-01", "2020-01-01", "2021-01-01", 
        "2022-01-01", "2023-01-01", "2024-01-01", "2025-01-01", "2026-01-01"
    ]),
    
    # 轻稀土 (Light REEs) - 左轴数据
    "Nd": [70.04, 66.05, 65.00, 109.70, 222.80, 209.30, 113.20, 96.10, 149.30],
    "Pr": [85.68, 80.75, 72.77, 83.40, 217.30, 198.40, 112.80, 96.10, 144.10],
    
    # 重稀土 (Heavy REEs) - 右轴数据
    "Tb": [581.28, 587.27, 668.01, 1322.10, 3306.00, 4024.90, 2197.70, 1396.50, 1983.40],
    "Dy": [238.14, 238.14, 345.24, 411.10, 769.60, 653.40, 587.40, 353.10, 453.90]
}

df = pd.DataFrame(data).set_index("Date")

# ==========================================
# 2. 顶刊风格绘图 (Q1 Journal Style)
# ==========================================
def plot_ree_prices_final():
    # 设置全局字体为 Times New Roman (学术标准)
    plt.rcParams.update({
        "font.family": "serif",
        "font.serif": ["Times New Roman"],
        "mathtext.fontset": "stix",
        "font.size": 12,
        "axes.labelsize": 14,
        "axes.titlesize": 14,
        "xtick.direction": "in",  # 刻度朝内
        "ytick.direction": "in",
        "axes.linewidth": 1.0,    # 边框清晰
        "lines.linewidth": 2.0,
        "figure.dpi": 300
    })

    fig, ax1 = plt.subplots(figsize=(10, 6.5))

    # --- 左轴绘制：轻稀土 (Nd, Pr) ---
    color_nd = "#D62728" # 红色
    color_pr = "#FF7F0E" # 橙色
    
    l1, = ax1.plot(df.index, df["Nd"], color=color_nd, linestyle="-", marker="o", markersize=6, label="Neodymium (Nd)", zorder=10)
    l2, = ax1.plot(df.index, df["Pr"], color=color_pr, linestyle="--", marker="s", markersize=6, label="Praseodymium (Pr)", zorder=10)

    # 左轴设置
    ax1.set_xlabel("Year", fontsize=14, labelpad=10)
    ax1.set_ylabel("Light REE Price (Nd, Pr) [USD/kg]", fontsize=14, color="black", labelpad=10)
    ax1.tick_params(axis='y', labelcolor="black")
    # 设置左轴范围，稍微留出余量以便观察
    ax1.set_ylim(0, 300) 

    # --- 右轴绘制：重稀土 (Tb, Dy) ---
    ax2 = ax1.twinx() # 创建共享X轴的第二Y轴
    color_tb = "#1F77B4" # 蓝色
    color_dy = "#2CA02C" # 绿色

    l3, = ax2.plot(df.index, df["Tb"], color=color_tb, linestyle=":", marker="D", markersize=6, label="Terbium (Tb)")
    l4, = ax2.plot(df.index, df["Dy"], color=color_dy, linestyle="-.", marker="^", markersize=6, label="Dysprosium (Dy)")

    # 右轴设置
    ax2.set_ylabel("Heavy REE Price (Tb, Dy) [USD/kg]", fontsize=14, color="black", labelpad=10, rotation=270, va="bottom")
    ax2.tick_params(axis='y', labelcolor="black")
    # 设置右轴范围，Tb最高超过4000，Dy最高接近800
    ax2.set_ylim(0, 4500)

    # --- 格式化与美化 ---
    
    # X轴时间格式
    ax1.xaxis.set_major_locator(mdates.YearLocator())
    ax1.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax1.set_xlim(pd.Timestamp("2017-06-01"), pd.Timestamp("2026-06-01")) # 左右留白

    # 仅在主轴显示网格，避免双重网格混乱
    ax1.grid(True, which='major', axis='y', linestyle=':', color='gray', alpha=0.3)
    ax1.grid(True, which='major', axis='x', linestyle=':', color='gray', alpha=0.3)

    # 合并图例 (Unified Legend)
    lines = [l1, l2, l3, l4]
    labels = [l.get_label() for l in lines]
    # 图例置于图表上方居中，扁平排列
    fig.legend(lines, labels, loc='upper center', bbox_to_anchor=(0.5, 0.93), 
               ncol=4, frameon=False, fontsize=11)

    # 标题
    plt.title("Figure 1. Historical Price Trajectories of Key Rare Earth Elements (2018–2026)", 
              fontweight='bold', y=1.08)

    # 来源标注 (Citation)
    plt.figtext(0.9, 0.02, 
                "Source: Strategic Metals Invest (Historical Data Tables)", 
                ha="right", fontsize=9, fontstyle='italic', color='#555555')

    plt.tight_layout()
    # 调整布局以适应标题和图例
    plt.subplots_adjust(top=0.88, bottom=0.12)

    plt.show()

# 运行绘图函数
plot_ree_prices_final()

# COMMAND ----------

# DBTITLE 1,Table 3.1
import pandas as pd
import numpy as np

# =========================================================
# Table 3.1 (aligned): Campus CAPEX taxonomy
# Unit: US$ billions per GW
# =========================================================
t31_rows = [
    # --- IT equipment ---
    ("IT equipment", "Servers & accelerators (CPU/GPU/memory/boards)", 37.5),
    ("IT equipment", "Networking (switches/routers/optics)", 3.75),
    ("IT equipment", "Storage (SSD/HDD/arrays)", 1.9),

    # --- Cooling equipment ---
    ("Cooling equipment", "Heat-rejection plant (chillers/dry coolers/cooling towers)", 0.575),
    ("Cooling equipment", "In-room/air-side cooling & heat exchangers (CRAH/CRAC, coils)", 0.45),
    ("Cooling equipment", "Liquid cooling distribution (CDU/manifolds/piping)", 0.36),
    ("Cooling equipment", "Pumps, valves, controls & auxiliaries", 0.09),

    # --- Power equipment ---
    ("Power equipment", "Standby generation (diesel gensets + fuel systems)", 0.8),
    ("Power equipment", "UPS (power electronics) & batteries", 0.55),
    ("Power equipment", "Switchgear (MV/LV) & breakers", 0.45),
    ("Power equipment", "Transformers + MV distribution", 0.4),
    ("Power equipment", "PDUs, busway & rack power distribution", 0.3),
    ("Power equipment", "Cabling, controls & misc electrical equipment", 0.2),

    # --- Engineering & construction ---
    ("Engineering & construction", "Critical-capacity buildout (MMR rooms, electrical/mechanical rooms; install labor)", 2.268),
    ("Engineering & construction", "DC shell (structure/envelope)", 0.899),
    ("Engineering & construction", "Site development (earthworks, roads, drainage)", 0.428),
    ("Engineering & construction", "White space buildout (data halls fit-out)", 0.428),
    ("Engineering & construction", "Back-of-house/support spaces", 0.171),
    ("Engineering & construction", "Office/admin buildout", 0.086),
]
t31 = pd.DataFrame(t31_rows, columns=["bucket", "subcomponent", "capex_bil_usd_per_gw"])

# bucket totals + shares
bucket_totals = (
    t31.groupby("bucket", as_index=False)["capex_bil_usd_per_gw"]
       .sum()
       .rename(columns={"capex_bil_usd_per_gw": "bucket_total_bil_usd_per_gw"})
)
t31 = t31.merge(bucket_totals, on="bucket", how="left")

TOTAL_CAPEX_BIL = float(t31["capex_bil_usd_per_gw"].sum())
t31["share_of_bucket_pct"] = 100 * t31["capex_bil_usd_per_gw"] / t31["bucket_total_bil_usd_per_gw"]
t31["share_of_total_pct"]  = 100 * t31["capex_bil_usd_per_gw"] / TOTAL_CAPEX_BIL

t31_display = (
    t31.sort_values(["bucket", "capex_bil_usd_per_gw"], ascending=[True, False])
       .reset_index(drop=True)
)
t31_display["capex_bil_usd_per_gw"] = t31_display["capex_bil_usd_per_gw"].round(3)
t31_display["share_of_bucket_pct"]  = t31_display["share_of_bucket_pct"].round(1)
t31_display["share_of_total_pct"]   = t31_display["share_of_total_pct"].round(1)

print(f"Total campus CAPEX implied by Table 3.1: {TOTAL_CAPEX_BIL:.3f} US$B/GW")
display(t31_display)

# COMMAND ----------

# DBTITLE 1,Table 3.3




# =========================================================
# Table 3.2 (aligned): REE mapping + alpha in basis points (bp)
# Note: "<0.001 bp" encoded as 0.001 for alpha_high_bp (conservative numeric upper bound).
# =========================================================
t32_rows = [
    # --- IT: Servers & accelerators ---
    ("IT equipment", "Servers & accelerators (CPU/GPU/memory/boards)",
     "High-RPM fan motor magnets (server/PSU cooling)", "Nd", 1.3, 22.2, 39.6, 1),
    ("IT equipment", "Servers & accelerators (CPU/GPU/memory/boards)",
     "High-RPM fan motor magnets (server/PSU cooling)", "Pr", 0.7, 9.25, 14.4, 1),
    ("IT equipment", "Servers & accelerators (CPU/GPU/memory/boards)",
     "High-RPM fan motor magnets (server/PSU cooling)", "Dy", 0.0, 4.44, 14.4, 1),
    ("IT equipment", "Servers & accelerators (CPU/GPU/memory/boards)",
     "High-RPM fan motor magnets (server/PSU cooling)", "Tb", 0.0, 1.11, 3.6, 1),

    # --- IT: Networking ---
    ("IT equipment", "Networking (switches/routers/optics)",
     "TGG (Tb3Ga5O12) Faraday isolator (high-power lasers/optics modules)", "Tb", 0.4, 20.2, 40.0, 1),
    ("IT equipment", "Networking (switches/routers/optics)",
     "EDFA gain fiber / dopant (baseline out-of-scope; shown as upper bound)", "Er", 0.0, 0.0, 0.001, 1),

    # --- IT: Storage ---
    ("IT equipment", "Storage (SSD/HDD/arrays)",
     "HDD spindle/VCM magnets (where HDD is material)", "Nd", 1.95, 9.0, 14.85, 1),
    ("IT equipment", "Storage (SSD/HDD/arrays)",
     "HDD spindle/VCM magnets (where HDD is material)", "Pr", 1.05, 3.75, 5.4, 1),
    ("IT equipment", "Storage (SSD/HDD/arrays)",
     "HDD spindle/VCM magnets (where HDD is material)", "Dy", 0.0, 1.8, 5.4, 1),
    ("IT equipment", "Storage (SSD/HDD/arrays)",
     "HDD spindle/VCM magnets (where HDD is material)", "Tb", 0.0, 0.45, 1.35, 1),

    # --- Cooling: Pumps, valves, controls & auxiliaries ---
    ("Cooling equipment", "Pumps, valves, controls & auxiliaries",
     "Pump motor magnets (CDU / facility loops)", "Nd", 3.9, 55.2, 97.9, 1),
    ("Cooling equipment", "Pumps, valves, controls & auxiliaries",
     "Pump motor magnets (CDU / facility loops)", "Pr", 2.1, 23.0, 35.6, 1),
    ("Cooling equipment", "Pumps, valves, controls & auxiliaries",
     "Pump motor magnets (CDU / facility loops)", "Dy", 0.0, 11.04, 35.6, 1),
    ("Cooling equipment", "Pumps, valves, controls & auxiliaries",
     "Pump motor magnets (CDU / facility loops)", "Tb", 0.0, 2.76, 8.9, 1),

    # --- Cooling: In-room/air-side cooling & heat exchangers ---
    ("Cooling equipment", "In-room/air-side cooling & heat exchangers (CRAH/CRAC, coils)",
     "Fan motors (large air-handlers)", "Nd", 0.65, 36.0, 65.45, 1),
    ("Cooling equipment", "In-room/air-side cooling & heat exchangers (CRAH/CRAC, coils)",
     "Fan motors (large air-handlers)", "Pr", 0.35, 15.0, 23.8, 1),
    ("Cooling equipment", "In-room/air-side cooling & heat exchangers (CRAH/CRAC, coils)",
     "Fan motors (large air-handlers)", "Dy", 0.0, 7.2, 23.8, 1),
    ("Cooling equipment", "In-room/air-side cooling & heat exchangers (CRAH/CRAC, coils)",
     "Fan motors (large air-handlers)", "Tb", 0.0, 1.8, 5.95, 1),

    # --- Cooling: Heat-rejection plant ---
    ("Cooling equipment", "Heat-rejection plant (chillers/dry coolers/cooling towers)",
     "Large fan/pump motors (towers/dry coolers); in some designs motor-driven compressors", "Nd", 3.9, 55.2, 97.9, 2),
    ("Cooling equipment", "Heat-rejection plant (chillers/dry coolers/cooling towers)",
     "Large fan/pump motors (towers/dry coolers); in some designs motor-driven compressors", "Pr", 2.1, 23.0, 35.6, 2),
    ("Cooling equipment", "Heat-rejection plant (chillers/dry coolers/cooling towers)",
     "Large fan/pump motors (towers/dry coolers); in some designs motor-driven compressors", "Dy", 0.0, 11.04, 35.6, 2),
    ("Cooling equipment", "Heat-rejection plant (chillers/dry coolers/cooling towers)",
     "Large fan/pump motors (towers/dry coolers); in some designs motor-driven compressors", "Tb", 0.0, 2.76, 8.9, 2),

    # --- REE-neutral rows (kept for alignment; will be filtered out in Table 3.3) ---
    ("Cooling equipment", "Liquid cooling distribution (CDU/manifolds/piping)",
     "(REE-neutral at campus BOM level)", "—", 0.0, 0.0, 0.0, 0),

    ("Power equipment", "Transformers + MV distribution", "(REE-neutral at campus BOM level)", "—", 0.0, 0.0, 0.0, 2),
    ("Power equipment", "Switchgear (MV/LV) & breakers", "(REE-neutral at campus BOM level)", "—", 0.0, 0.0, 0.0, 2),
    ("Power equipment", "UPS (power electronics) & batteries", "(REE-neutral at campus BOM level)", "—", 0.0, 0.0, 0.0, 1),
    ("Power equipment", "PDUs, busway & rack power distribution", "(REE-neutral at campus BOM level)", "—", 0.0, 0.0, 0.0, 1),
    ("Power equipment", "Standby generation (diesel gensets + fuel systems)", "(REE-neutral at campus BOM level)", "—", 0.0, 0.0, 0.0, 2),
    ("Power equipment", "Cabling, controls & misc electrical equipment", "(REE-neutral at campus BOM level)", "—", 0.0, 0.0, 0.0, 2),

    ("Engineering & construction", "Site development (earthworks, roads, drainage)", "—", "—", 0.0, 0.0, 0.0, 1),
]

t32 = pd.DataFrame(
    t32_rows,
    columns=[
        "bucket","subcomponent","ree_bound_component","REE",
        "alpha_low_bp","alpha_mid_bp","alpha_high_bp","kappa"
    ]
)
display(t32)


# COMMAND ----------

# DBTITLE 1,Table 3.3

# =========================================================
# Table 3.3: Campus-baseline REE exposure rankings
# Exposure(e) = sum_k [ CAPEX(k) * alpha(k,e) ], where alpha is share of subcomponent cost.
# alpha in bp -> fraction: bp / 1e4
# =========================================================

# Join weights
df = t32.merge(
    t31[["bucket","subcomponent","capex_bil_usd_per_gw"]],
    on=["bucket","subcomponent"],
    how="left"
)

# Hard check: ensure every t32 row finds a capex weight
missing = df[df["capex_bil_usd_per_gw"].isna()][["bucket","subcomponent"]].drop_duplicates()
if len(missing) > 0:
    raise ValueError("Missing CAPEX weights for some Table 3.2 rows:\n" + missing.to_string(index=False))

# bp -> fraction
for bp_col in ["alpha_low_bp","alpha_mid_bp","alpha_high_bp"]:
    df[bp_col.replace("_bp","")] = df[bp_col] / 1e4

# exposure in $B/GW
df["REX_low_bil"]  = df["capex_bil_usd_per_gw"] * df["alpha_low"]
df["REX_mid_bil"]  = df["capex_bil_usd_per_gw"] * df["alpha_mid"]
df["REX_high_bil"] = df["capex_bil_usd_per_gw"] * df["alpha_high"]

# keep real REE elements only
df_valid = df[~df["REE"].isin(["—", "-", "— "])].copy()

# aggregate by element (sum across all subcomponents where the element appears)
tab33 = (
    df_valid.groupby("REE", as_index=False)[["REX_low_bil","REX_mid_bil","REX_high_bil"]]
            .sum()
)

# convert to $M/GW and compute share of total CAPEX in bp
tab33["REX_low_usd_m_per_gw"]  = tab33["REX_low_bil"]  * 1000
tab33["REX_mid_usd_m_per_gw"]  = tab33["REX_mid_bil"]  * 1000
tab33["REX_high_usd_m_per_gw"] = tab33["REX_high_bil"] * 1000
tab33["share_mid_of_total_bp"] = (tab33["REX_mid_bil"] / TOTAL_CAPEX_BIL) * 1e4

# rank by mid exposure
tab33 = tab33.sort_values("REX_mid_bil", ascending=False).reset_index(drop=True)
tab33.insert(0, "rank_mid", tab33.index + 1)

# display table
tab33_display = tab33[[
    "rank_mid","REE",
    "REX_low_usd_m_per_gw","REX_mid_usd_m_per_gw","REX_high_usd_m_per_gw",
    "share_mid_of_total_bp"
]].copy()

tab33_display["REX_low_usd_m_per_gw"]  = tab33_display["REX_low_usd_m_per_gw"].astype(float).round(6)
tab33_display["REX_mid_usd_m_per_gw"]  = tab33_display["REX_mid_usd_m_per_gw"].astype(float).round(6)
tab33_display["REX_high_usd_m_per_gw"] = tab33_display["REX_high_usd_m_per_gw"].astype(float).round(6)
tab33_display["share_mid_of_total_bp"] = tab33_display["share_mid_of_total_bp"].astype(float).round(6)

print("\nTable 3.3. Campus-baseline REE exposure rankings (cost-based)")
print("Units: US$ million per GW; share_mid_of_total in bp of total campus CAPEX.\n")
display(tab33_display)

# Optional debug: mid exposure by element × subcomponent (helps reconcile any differences)
debug = df_valid.copy()
debug["REX_mid_usd_m_per_gw"] = (debug["REX_mid_bil"] * 1000).astype(float)
debug_breakdown = (
    debug.groupby(["REE","bucket","subcomponent"], as_index=False)["REX_mid_usd_m_per_gw"]
         .sum()
         .sort_values(["REE","REX_mid_usd_m_per_gw"], ascending=[True, False])
)
print("\nDebug breakdown (mid): REX by REE × subcomponent (US$M/GW)\n")
display(debug_breakdown)


# COMMAND ----------

# DBTITLE 1,Figure 3.1
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import textwrap

# --- Top-Tier Journal Style Settings ---
# Use a generic sans-serif font tree for academic publications.
# This avoids specific font unavailability issues while maintaining a clean look.
plt.rcParams['font.family'] = 'sans-serif'
# Matplotlib will choose the first available font from this list or a default sans-serif.
plt.rcParams['font.sans-serif'] = ['Arial', 'Helvetica', 'DejaVu Sans']
plt.rcParams['axes.linewidth'] = 0.8  # Minimalist axis lines
plt.rcParams['xtick.direction'] = 'out'
plt.rcParams['ytick.direction'] = 'out'
plt.rcParams['xtick.major.size'] = 3.5
plt.rcParams['ytick.major.size'] = 0   # Hide Y-axis ticks, keep labels
plt.rcParams['xtick.labelsize'] = 9
plt.rcParams['ytick.labelsize'] = 9

# Semantic Color Palette (Professional & Distinct)
colors = {
    "Nd": "#1f77b4", # Muted Blue
    "Pr": "#aec7e8", # Light Blue
    "Dy": "#d62728", # Brick Red
    "Tb": "#ff7f0e", # Burnt Orange
    "Er": "#7f7f7f"  # Gray
}

def plot_journal_style_panel(ax, data, title, x_limit):
    # 1. Data Preparation
    plot_data = data[data["rex_mid_musd"] > 0].copy()
    # Sort by subcomponent (desc), then by mid-value (asc) for logical grouping
    plot_data = plot_data.sort_values(["subcomponent", "rex_mid_musd"], ascending=[False, True]).reset_index(drop=True)
    y_pos = np.arange(len(plot_data))
    
    # 2. Grouping Logic & Visual Structure
    groups = []
    if len(plot_data) > 0:
        current_start = 0
        current_sub = plot_data.iloc[0]['subcomponent']
        for i in range(1, len(plot_data)):
            if plot_data.iloc[i]['subcomponent'] != current_sub:
                groups.append({'start': current_start, 'end': i - 1, 'name': current_sub})
                current_start = i
                current_sub = plot_data.iloc[i]['subcomponent']
        groups.append({'start': current_start, 'end': len(plot_data) - 1, 'name': current_sub})

    for g_idx, group in enumerate(groups):
        # Subtle Zebra Banding for readability without visual clutter
        if g_idx % 2 == 1:
            ax.axhspan(group['start'] - 0.5, group['end'] + 0.5, color='#f8f8f8', zorder=0, ec='none')
        
        # Subcomponent Labeling
        clean_name = group['name'].split('(')[0].strip()
        wrapped_name = "\n".join(textwrap.wrap(clean_name, width=18))
        mid_point = (group['start'] + group['end']) / 2
        
        # Position label to the left of the Y-axis
        ax.text(-0.18 * x_limit, mid_point, wrapped_name, 
                va='center', ha='right', fontsize=10, fontweight='bold', color='#333333')
        
        # Vertical grouping bracket line for a clean, academic look
        ax.plot([-0.06 * x_limit, -0.06 * x_limit], [group['start'] - 0.25, group['end'] + 0.25], 
                color='black', lw=1.2, clip_on=False, zorder=4)

        # Thin separator lines between groups
        if group['start'] > 0:
            ax.axhline(group['start'] - 0.5, color='#cccccc', lw=0.5, zorder=1)

    # 3. Plotting Bars and Whiskers
    for i, (_, row) in enumerate(plot_data.iterrows()):
        mid, low, high = row["rex_mid_musd"], row["rex_low_musd"], row["rex_high_musd"]
        # Bar: Slightly transparent to not overpower whiskers
        ax.barh(i, mid, color=colors[row["REE"]], height=0.65, edgecolor='none', alpha=0.85, zorder=2)
        
        # Whiskers: Thin, precise black lines with small caps
        ax.errorbar(mid, i, xerr=[[max(0, mid-low)], [max(0, high-mid)]], 
                    fmt='none', ecolor='black', elinewidth=1.0, capsize=2.5, markeredgewidth=1.0, zorder=3)

    # 4. Final Axis Polish
    ax.set_yticks(y_pos)
    # Italicize elemental symbols for scientific convention
    ax.set_yticklabels(plot_data["REE"], fontsize=9, fontstyle='italic', weight='medium')
    # Restore full panel title with bold formatting
    ax.set_title(title, loc='left', fontsize=12, fontweight='bold', pad=12)
    ax.set_xlim(0, x_limit)
    ax.invert_yaxis()
    
    # Clean Academic Look: Remove unnecessary spines
    ax.spines['left'].set_visible(False)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    # Subtle vertical grid lines
    ax.grid(axis='x', linestyle='-', color='#eeeeee', lw=0.8, zorder=0)

# --- Main Plot Execution ---
# Use existing dataframes: it_data, cooling_data
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 12), gridspec_kw={'height_ratios': [1.6, 1]})

# Call plotting function with RESTORED full titles
plot_journal_style_panel(ax1, it_data, "Panel A. IT Equipment Exposure", x_limit=150)
plot_journal_style_panel(ax2, cooling_data, "Panel B. Cooling Equipment Exposure", x_limit=6)

# Common X-axis label with mathematical formatting for units
ax2.set_xlabel(r"REE Exposure (US\$M per GW); whiskers show [low, high] bounds", 
               fontsize=11, labelpad=15)

# Clean, centered legend
legend_elements = [
    Line2D([0], [0], color=colors["Nd"], lw=6, label='Nd (Light)'),
    Line2D([0], [0], color=colors["Pr"], lw=6, label='Pr (Light)'),
    Line2D([0], [0], color=colors["Dy"], lw=6, label='Dy (Heavy - High Thermal Risk)'),
    Line2D([0], [0], color=colors["Tb"], lw=6, label='Tb (Heavy - High Thermal Risk)')
]
fig.legend(handles=legend_elements, loc='lower center', ncol=4, frameon=False, 
           bbox_to_anchor=(0.5, 0.02), fontsize=10, handlelength=1.5)

# Final layout adjustment for sufficient margins
plt.tight_layout(rect=[0.08, 0.06, 0.98, 0.98])

# --- Final Check & Suggestion ---
# To ensure the image is saved with publication quality, use:
# plt.savefig('Figure_3_1_Final.pdf', dpi=600, bbox_inches='tight')
# plt.savefig('Figure_3_1_Final.png', dpi=600, bbox_inches='tight') # For high-res preview
plt.show()

# COMMAND ----------

# DBTITLE 1,Figrure 3.2
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

# --- 全局科研出版设置 ---
# 使用通用的无衬线字体栈，确保跨平台兼容性
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial', 'Helvetica', 'DejaVu Sans']
plt.rcParams['axes.linewidth'] = 1.0  # 稍微加粗坐标轴线
plt.rcParams['xtick.direction'] = 'in' # 刻度朝内更紧凑
plt.rcParams['ytick.direction'] = 'in'
plt.rcParams['xtick.major.size'] = 4
plt.rcParams['ytick.major.size'] = 4
plt.rcParams['xtick.labelsize'] = 10
plt.rcParams['ytick.labelsize'] = 10

# 语义化颜色定义 (保持与 Fig 3.1 一致)
colors = {
    "Nd": "#1f77b4", 
    "Pr": "#2ca02c",  # 深绿色
    "Dy": "#d62728", 
    "Tb": "#ff7f0e", 
    "Er": "#3f7f7f"
}

def plot_figure_3_2_publication_ready(fig32_data):
    # 使用稍大的画布和高 DPI 以确保清晰度
    fig, ax = plt.subplots(figsize=(8, 8), dpi=150)
    
    # 1. 准备数据
    x = fig32_data["REX_mid_musd"].values
    y = fig32_data["SRX_mid_musd"].values
    xerr = np.vstack([x - fig32_data["REX_low_musd"].values, 
                      fig32_data["REX_high_musd"].values - x])
    yerr = np.vstack([y - fig32_data["SRX_low_musd"].values, 
                      fig32_data["SRX_high_musd"].values - y])

    # 2. 绘制基准线 (改进样式为点划线，更清晰)
    ax.plot([0, 170], [0, 170], color='#666666', linestyle='-.', lw=1.2, alpha=0.7, 
            label=r'Baseline ($\kappa=1$)')

    # 3. 绘制元素点及其误差线
    for i, ree in enumerate(fig32_data["REE"]):
        # 误差线：稍微加粗，确保清晰度
        # Marker：增加白边，使其从网格中突出
        ax.errorbar(x[i], y[i], xerr=xerr[:, [i]], yerr=yerr[:, [i]], 
                    fmt='o', color=colors[ree], markersize=10, 
                    elinewidth=1.5, capsize=4, # 加粗线宽和端点
                    markeredgecolor='white', markeredgewidth=0.8, # 增加白边
                    alpha=0.95, zorder=5)

        # 4. 精确调整标签位置 (保持之前的优化)
        offsets = {
            "Nd": (-10, 12), "Pr": (10, 8), "Dy": (8, 8), 
            "Tb": (-22, -15), "Er": (8, -12)
        }
        off_x, off_y = offsets.get(ree, (10, 10))
        ax.annotate(ree, (x[i], y[i]), textcoords="offset points", 
                    xytext=(off_x, off_y), fontsize=12, fontweight='bold', # 字号微调
                    color=colors[ree], zorder=6)

    # 5. 区域标注与背景 (微调位置和颜色)
    ax.fill_between([0, 170], [0, 170], 170, color='#e0e0e0', alpha=0.2, zorder=0)
    ax.text(130, 150, r"$\kappa > 1$ Region" + "\n(Supply Bottleneck)", 
            color='#444444', fontsize=11, ha='center', fontstyle='italic', zorder=1)

    # 6. 坐标轴精修 (采用更严谨的数学符号)
    # 注意：不再设置 ax.set_title
    ax.set_xlabel(r"Cost Exposure, REX ($US\$M \cdot GW^{-1}$)", fontsize=12, labelpad=10)
    ax.set_ylabel(r"Schedule-at-risk Exposure, SRX ($US\$M \cdot GW^{-1}$)", fontsize=12, labelpad=10)

    ax.set_xlim(0, 170)
    ax.set_ylim(0, 170)
    ax.set_aspect('equal') # 核心：保证几何意义
    
    # 网格线更淡，不抢戏
    ax.grid(True, linestyle='-', color='#d0d0d0', lw=0.5, zorder=0)
    # 隐藏顶部和右侧脊柱，经典科研风格
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    # 7. 图例 (极简)
    ax.legend(loc='lower right', frameon=False, fontsize=11, handlelength=2)

    plt.tight_layout()
    # 建议在保存时使用高 DPI 和矢量格式
    # plt.savefig('Figure_3_2_Final.pdf', dpi=600, bbox_inches='tight')
    plt.show()

# 运行最终绘图函数
plot_figure_3_2_publication_ready(fig32)

# COMMAND ----------

# DBTITLE 1,Table 4.1
import pandas as pd
import numpy as np

# =============================
# Table 4.1 (monthly, 2026-01 to 2030-12; 3 scenarios)
# Tracks 6 REE-relevant subcomponents aligned to Tables 3.1–3.2:
#   IT: Servers, Networking, Storage
#   Cooling: Heat-rejection plant, In-room/air-side cooling, Rack/coolant distribution
# Rack/coolant distribution = (Liquid cooling distribution) + (Pumps/valves/controls & auxiliaries)
# =============================

# --- timeline ---
months = pd.date_range("2026-01-01", "2030-12-01", freq="MS")
n = len(months)
tau = np.linspace(0, 1, n)
g = 3*tau**2 - 2*tau**3   # smoothstep for smooth transition

def smooth_path(x0, x1):
    return x0 + (x1 - x0) * g

# --- baseline shares from Table 3.1 (percent) ---
BASE = {
    "POWER_total": 5.2,
    "EC_total": 8.3,
    "COOL_total": 2.9,  # Cooling share of total CAPEX

    # IT shares-of-bucket (% within IT)
    "IT_network": 8.7,
    "IT_storage": 4.4,
    # servers is residual

    # Cooling shares-of-bucket (% within Cooling)
    "COOL_heat_rejection": 39.0,
    "COOL_room_air": 30.5,
    "COOL_rack_coolant_dist": 24.4 + 6.1  # = 30.5 (liquid distribution + pumps/auxiliaries)
}

# --- scenario endpoints at 2030-12 (bounded priors, not point forecasts) ---
SCENARIOS = {
    # Low: air-leaning / slower liquid ramp
    "S1_Air_Leaning": {
        "COOL_total": 3.4,
        "IT_network": 10.5,
        "IT_storage": 4.2,
        "COOL_heat_rejection": 38.0,
        "COOL_room_air": 27.0,
        "COOL_rack_coolant_dist": 35.0
    },
    # Mid: mainline liquid transition (baseline)
    "S2_Mainline_Liquid": {
        "COOL_total": 4.8,
        "IT_network": 13.5,
        "IT_storage": 4.5,
        "COOL_heat_rejection": 35.0,
        "COOL_room_air": 18.0,
        "COOL_rack_coolant_dist": 47.0
    },
    # High: ultra-dense liquid-first
    "S3_UltraDense_LiquidFirst": {
        "COOL_total": 6.5,
        "IT_network": 16.5,
        "IT_storage": 3.5,
        "COOL_heat_rejection": 33.0,
        "COOL_room_air": 10.0,
        "COOL_rack_coolant_dist": 57.0
    }
}

rows = []

for scen, end in SCENARIOS.items():
    # --- bucket totals (% of total) ---
    cool_total = smooth_path(BASE["COOL_total"], end["COOL_total"])
    it_total = 100.0 - (BASE["POWER_total"] + BASE["EC_total"] + cool_total)  # residual IT

    # --- IT shares-of-bucket (% within IT) ---
    it_net = smooth_path(BASE["IT_network"], end["IT_network"])
    it_sto = smooth_path(BASE["IT_storage"], end["IT_storage"])
    it_srv = 100.0 - it_net - it_sto  # residual

    # --- Cooling shares-of-bucket (% within Cooling) ---
    cool_heat = smooth_path(BASE["COOL_heat_rejection"], end["COOL_heat_rejection"])
    cool_room = smooth_path(BASE["COOL_room_air"], end["COOL_room_air"])
    cool_rack = smooth_path(BASE["COOL_rack_coolant_dist"], end["COOL_rack_coolant_dist"])

    # Normalize to ensure exact additivity within cooling (guards against numerical drift)
    cool_sum = cool_heat + cool_room + cool_rack
    cool_heat = cool_heat / cool_sum * 100.0
    cool_room = cool_room / cool_sum * 100.0
    cool_rack = cool_rack / cool_sum * 100.0

    # --- implied share-of-total (% of total CAPEX) for 6 subcomponents ---
    srv_total = it_total * it_srv / 100.0
    net_total = it_total * it_net / 100.0
    sto_total = it_total * it_sto / 100.0

    heat_total = cool_total * cool_heat / 100.0
    room_total = cool_total * cool_room / 100.0
    rack_total = cool_total * cool_rack / 100.0

    # --- assemble rows ---
    for i, m in enumerate(months):
        rows.append({
            "Scenario": scen,
            "Month": m.strftime("%Y-%m"),

            # Bucket totals
            "IT_total_pct": it_total[i],
            "Cooling_total_pct": cool_total[i],

            # Share of bucket (IT)
            "IT_servers_bucket_pct": it_srv[i],
            "IT_network_bucket_pct": it_net[i],
            "IT_storage_bucket_pct": it_sto[i],

            # Share of bucket (Cooling)
            "Cooling_heat_rejection_bucket_pct": cool_heat[i],
            "Cooling_room_air_bucket_pct": cool_room[i],
            "Cooling_rack_coolant_dist_bucket_pct": cool_rack[i],

            # Share of total (6 parts)
            "Servers_total_pct": srv_total[i],
            "Networking_total_pct": net_total[i],
            "Storage_total_pct": sto_total[i],
            "Heat_rejection_total_pct": heat_total[i],
            "Room_air_total_pct": room_total[i],
            "Rack_coolant_dist_total_pct": rack_total[i],
        })

df = pd.DataFrame(rows)

# Publication rounding
num_cols = [c for c in df.columns if c not in ["Scenario", "Month"]]
df[num_cols] = df[num_cols].astype(float).round(3)

# Sanity checks (optional)
it_check = (df["IT_servers_bucket_pct"] + df["IT_network_bucket_pct"] + df["IT_storage_bucket_pct"]).round(3)
cool_check = (df["Cooling_heat_rejection_bucket_pct"] + df["Cooling_room_air_bucket_pct"] + df["Cooling_rack_coolant_dist_bucket_pct"]).round(3)
assert np.allclose(it_check.values, 100.0, atol=1e-3)
assert np.allclose(cool_check.values, 100.0, atol=1e-3)

# Export full Table 4.1
df.to_csv("table_4_1_monthly.csv", index=False)

# Export a short excerpt for the main paper (endpoints)
excerpt_months = ["2026-01", "2027-12", "2029-12", "2030-12"]
df_excerpt = df[df["Month"].isin(excerpt_months)].sort_values(["Scenario", "Month"]).reset_index(drop=True)
df_excerpt.to_csv("table_4_1_excerpt.csv", index=False)

print("Saved: table_4_1_monthly.csv (full monthly series), table_4_1_excerpt.csv (paper endpoints)")
display(df_excerpt)


# COMMAND ----------

# DBTITLE 1,Figure 4.1
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# -----------------------------
# Figure 4.1: CAPEX mix transition (stacked area), 3-scenario comparison
# Data requirement: df with columns produced by Table 4.1 code:
#   Scenario, Month,
#   Servers_total_pct, Networking_total_pct, Storage_total_pct,
#   Heat_rejection_total_pct, Room_air_total_pct, Rack_coolant_dist_total_pct
# -----------------------------

def plot_fig_4_1_stacked_area(df: pd.DataFrame,
                             scenarios=None,
                             outfile_pdf="Figure_4_1_CAPEX_mix_transition.pdf",
                             outfile_png="Figure_4_1_CAPEX_mix_transition.png",
                             dpi=300):

    # --- scenarios ---
    if scenarios is None:
        scenarios = [
            "S1_Air_Leaning",
            "S2_Mainline_Liquid",
            "S3_UltraDense_LiquidFirst"
        ]

    # --- component order (fixed for consistent color mapping) ---
    comp_cols = [
        "Servers_total_pct",
        "Networking_total_pct",
        "Storage_total_pct",
        "Heat_rejection_total_pct",
        "Room_air_total_pct",
        "Rack_coolant_dist_total_pct"
    ]
    comp_labels = [
        "Servers & accelerators",
        "Networking",
        "Storage",
        "Heat-rejection plant",
        "In-room/air-side cooling",
        "Rack/coolant distribution"
    ]

    # --- copy + time parse ---
    d = df.copy()
    d["Month_dt"] = pd.to_datetime(d["Month"], format="%Y-%m")

    # --- compute y-max for uniform scaling across scenarios ---
    # These 6 components should sum to IT_total + Cooling_total = 100 - Power - E&C (constant in your setup).
    # Still compute robustly from data to avoid mistakes.
    d["_stack_sum"] = d[comp_cols].sum(axis=1)
    y_max = min(100.0, float(d["_stack_sum"].max()) * 1.05)  # small headroom
    y_min = 0.0

    # --- create multi-panel figure (publication friendly) ---
    # For many journals, ~7.2–7.5 inch width works well in two-column layouts.
    fig, axes = plt.subplots(1, len(scenarios), figsize=(7.6, 3.2), sharey=True)

    # If only one scenario is passed, axes is not a list
    if len(scenarios) == 1:
        axes = [axes]

    for ax, scen in zip(axes, scenarios):
        ds = d[d["Scenario"] == scen].sort_values("Month_dt")
        x = ds["Month_dt"].values
        y = [ds[c].values for c in comp_cols]

        # stacked area (no explicit colors -> default cycle)
        ax.stackplot(x, y, labels=comp_labels)

        # axes formatting
        ax.set_title(scen.replace("_", " "), fontsize=10)
        ax.set_ylim(y_min, y_max)
        ax.set_xlim(ds["Month_dt"].min(), ds["Month_dt"].max())

        # year ticks (less clutter)
        ax.xaxis.set_major_locator(mdates.YearLocator(1))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

        ax.grid(True, axis="y", linewidth=0.5, alpha=0.4)
        ax.tick_params(axis="both", labelsize=9)

    axes[0].set_ylabel("Share of total CAPEX (%)", fontsize=10)

    # One common legend (bottom, across figure)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=3, fontsize=9, frameon=False)

    # Tight layout with room for legend
    fig.tight_layout(rect=[0, 0.12, 1, 1])

    # export
    fig.savefig(outfile_pdf, bbox_inches="tight")
    fig.savefig(outfile_png, dpi=dpi, bbox_inches="tight")
    plt.show()

    return outfile_pdf, outfile_png


# -----------------------------
# Run
# -----------------------------
# df should already exist (from Table 4.1 code)
pdf_path, png_path = plot_fig_4_1_stacked_area(df)
print("Saved:", pdf_path, "and", png_path)


# COMMAND ----------

# DBTITLE 1,Table 4.2
import pandas as pd
import numpy as np

# =============================
# 1) Baseline inputs from Table 3.2 (bp of subcomponent CAPEX)
# =============================
t32 = pd.DataFrame([
    # bucket, subcomponent, family, REE, alpha_low_bp, alpha_mid_bp, alpha_high_bp, kappa
    ("IT equipment","Servers & accelerators (CPU/GPU/memory/boards)","server_fans","Nd", 1.30, 22.20, 39.60, 1),
    ("IT equipment","Servers & accelerators (CPU/GPU/memory/boards)","server_fans","Pr", 0.70,  9.25, 14.40, 1),
    ("IT equipment","Servers & accelerators (CPU/GPU/memory/boards)","server_fans","Dy", 0.00,  4.44, 14.40, 1),
    ("IT equipment","Servers & accelerators (CPU/GPU/memory/boards)","server_fans","Tb", 0.00,  1.11,  3.60, 1),

    ("IT equipment","Networking (switches/routers/optics)","optics","Tb", 0.40, 20.20, 40.00, 1),
    ("IT equipment","Networking (switches/routers/optics)","optics","Er", 0.00,  0.00,  0.001, 1),

    ("IT equipment","Storage (SSD/HDD/arrays)","storage_hdd","Nd", 1.95,  9.00, 14.85, 1),
    ("IT equipment","Storage (SSD/HDD/arrays)","storage_hdd","Pr", 1.05,  3.75,  5.40, 1),
    ("IT equipment","Storage (SSD/HDD/arrays)","storage_hdd","Dy", 0.00,  1.80,  5.40, 1),
    ("IT equipment","Storage (SSD/HDD/arrays)","storage_hdd","Tb", 0.00,  0.45,  1.35, 1),

    ("Cooling","Pumps, valves, controls & auxiliaries","liquid_pumps","Nd", 3.90, 55.20, 97.90, 1),
    ("Cooling","Pumps, valves, controls & auxiliaries","liquid_pumps","Pr", 2.10, 23.00, 35.60, 1),
    ("Cooling","Pumps, valves, controls & auxiliaries","liquid_pumps","Dy", 0.00, 11.04, 35.60, 1),
    ("Cooling","Pumps, valves, controls & auxiliaries","liquid_pumps","Tb", 0.00,  2.76,  8.90, 1),

    ("Cooling","In-room/air-side cooling & heat exchangers (CRAH/CRAC, coils)","airside_fans","Nd", 0.65, 36.00, 65.45, 1),
    ("Cooling","In-room/air-side cooling & heat exchangers (CRAH/CRAC, coils)","airside_fans","Pr", 0.35, 15.00, 23.80, 1),
    ("Cooling","In-room/air-side cooling & heat exchangers (CRAH/CRAC, coils)","airside_fans","Dy", 0.00,  7.20, 23.80, 1),
    ("Cooling","In-room/air-side cooling & heat exchangers (CRAH/CRAC, coils)","airside_fans","Tb", 0.00,  1.80,  5.95, 1),

    ("Cooling","Heat-rejection plant (chillers/dry coolers/cooling towers)","heat_rejection","Nd", 3.90, 55.20, 97.90, 2),
    ("Cooling","Heat-rejection plant (chillers/dry coolers/cooling towers)","heat_rejection","Pr", 2.10, 23.00, 35.60, 2),
    ("Cooling","Heat-rejection plant (chillers/dry coolers/cooling towers)","heat_rejection","Dy", 0.00, 11.04, 35.60, 2),
    ("Cooling","Heat-rejection plant (chillers/dry coolers/cooling towers)","heat_rejection","Tb", 0.00,  2.76,  8.90, 2),
], columns=[
    "bucket","subcomponent","family","REE",
    "alpha_low_bp_2026m01","alpha_mid_bp_2026m01","alpha_high_bp_2026m01","kappa"
])

# =============================
# 2) Scenario endpoints m_end at 2030-12
# =============================
SCENARIOS = [
    ("S1", "Mitigated transition (REE intensity down)"),
    ("S2", "Reference (incremental change)"),
    ("S3", "High-density acceleration (REE intensity up)"),
]

def elem_group(e: str) -> str:
    if e in ("Nd","Pr"): return "light"
    if e in ("Dy","Tb"): return "heavy"
    return "other"

m_end = {
    "S1": {
        "server_fans":    {"light": 0.85, "heavy": 0.60, "other": 1.00},
        "storage_hdd":    {"light": 0.35, "heavy": 0.35, "other": 1.00},
        "liquid_pumps":   {"light": 0.85, "heavy": 0.60, "other": 1.00},
        "airside_fans":   {"light": 0.70, "heavy": 0.55, "other": 1.00},
        "heat_rejection": {"light": 0.90, "heavy": 0.65, "other": 1.00},
        "optics":         {"light": 1.00, "heavy": 0.95, "other": 1.00},  # Tb treated here
    },
    "S2": {
        "server_fans":    {"light": 1.00, "heavy": 1.05, "other": 1.00},
        "storage_hdd":    {"light": 0.55, "heavy": 0.55, "other": 1.00},
        "liquid_pumps":   {"light": 1.20, "heavy": 1.25, "other": 1.00},
        "airside_fans":   {"light": 0.90, "heavy": 1.00, "other": 1.00},
        "heat_rejection": {"light": 1.15, "heavy": 1.20, "other": 1.00},
        "optics":         {"light": 1.00, "heavy": 1.00, "other": 1.00},
    },
    "S3": {
        "server_fans":    {"light": 1.20, "heavy": 1.45, "other": 1.00},
        "storage_hdd":    {"light": 0.80, "heavy": 0.80, "other": 1.00},
        "liquid_pumps":   {"light": 1.50, "heavy": 1.70, "other": 1.00},
        "airside_fans":   {"light": 1.05, "heavy": 1.35, "other": 1.00},
        "heat_rejection": {"light": 1.45, "heavy": 1.70, "other": 1.00},
        "optics":         {"light": 1.00, "heavy": 1.10, "other": 1.00},
    },
}

# =============================
# 3) Monthly grid and interpolation
# =============================
months = pd.period_range("2026-01", "2030-12", freq="M").astype(str)
T = len(months)
tau = np.linspace(0.0, 1.0, T)  # linear ramp

# =============================
# 4) Build Table 4.2 panel
# =============================
rows = []
for sid, sname in SCENARIOS:
    for _, r in t32.iterrows():
        fam = r["family"]
        eg = elem_group(r["REE"])
        end_mult = m_end[sid][fam].get(eg, 1.0)
        mult_t = 1.0 + (end_mult - 1.0) * tau

        a_low  = r["alpha_low_bp_2026m01"]  * mult_t
        a_mid  = r["alpha_mid_bp_2026m01"]  * mult_t
        a_high = r["alpha_high_bp_2026m01"] * mult_t

        for m, al, am, ah in zip(months, a_low, a_mid, a_high):
            rows.append({
                "scenario_id": sid,
                "scenario": sname,
                "month": m,
                "bucket": r["bucket"],
                "subcomponent": r["subcomponent"],
                "REE": r["REE"],
                "kappa": int(r["kappa"]),
                "alpha_low_bp": float(al),
                "alpha_mid_bp": float(am),
                "alpha_high_bp": float(ah),
            })

table_42 = pd.DataFrame(rows)

# =============================
# 5) Export (CSV for the full monthly Table 4.2)
# =============================
table_42.to_csv("table_4_2_alpha_evolution_monthly.csv", index=False)

# Optional: a readable excerpt (Jan each year + final month)
keep = {"2026-01","2027-01","2028-01","2029-01","2030-01","2030-12"}
excerpt = (table_42[table_42["month"].isin(keep)]
           .sort_values(["scenario_id","bucket","subcomponent","REE","month"]))
display(excerpt)


# COMMAND ----------

# DBTITLE 1,Figure 4.2
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd
import numpy as np

# （假设 alpha_elem 数据框已经存在于你的环境中，如果不在，请先运行前面的数据生成代码）
# 如果你是直接复制这段代码到一个新单元格，请确保 alpha_elem, elements, scenario_labels 变量是可用的。
# 为了确保代码独立运行，这里我再次定义一遍辅助变量（实际使用时如果上下文已有可省略）
elements = ["Nd", "Pr", "Dy", "Tb"]
scenario_labels = {
    "S1": "S1 Mitigated",
    "S2": "S2 Reference",
    "S3": "S3 High-density",
}

def plot_figure_4_2_final_layout(alpha_elem_df: pd.DataFrame):
    # --- 1. 全局绘图风格设置 ---
    plt.rcParams.update({ 
        "font.family": "serif",
        "font.serif": ["Times New Roman"],
        "mathtext.fontset": "stix",
        "font.size": 12,
        "axes.labelsize": 14,
        "axes.titlesize": 14,
        "xtick.labelsize": 11,
        "ytick.labelsize": 11,
        "xtick.direction": "in",
        "ytick.direction": "in",
        "axes.linewidth": 1.0,
        "lines.linewidth": 2.0,
        "legend.fontsize": 11,
        "figure.dpi": 300,
    })

    # 稍微增加画布高度，为底部的图例腾出空间
    fig, axes = plt.subplots(2, 2, figsize=(10, 9))
    axes = axes.flatten()

    line_styles = {
        "S1": {"linestyle": "--", "linewidth": 2.0},
        "S2": {"linestyle": "-",  "linewidth": 2.5},
        "S3": {"linestyle": "-.", "linewidth": 2.0},
    }
    
    colors = {
        "S1": "#1f77b4", 
        "S2": "#ff7f0e", 
        "S3": "#2ca02c"
    }

    x_min = pd.to_datetime("2026-01-01")
    x_max = pd.to_datetime("2030-12-01")

    handles_for_legend = []
    labels_for_legend = []
    seen_labels = set()

    for idx, (ax, e) in enumerate(zip(axes, elements)):
        sub = alpha_elem_df[alpha_elem_df["REE"] == e].copy()

        for sid in ["S1", "S2", "S3"]:
            ssub = sub[sub["scenario_id"] == sid].copy()
            if ssub.empty: continue

            (ln,) = ax.plot(
                ssub["date"].values,
                ssub["alpha_mid_bp_total"].values,
                label=scenario_labels[sid],
                color=colors[sid],
                **line_styles[sid],
                zorder=3
            )

            if sid == "S2":
                ax.fill_between(
                    ssub["date"].values,
                    ssub["alpha_low_bp_total"].values,
                    ssub["alpha_high_bp_total"].values,
                    color=colors[sid],
                    alpha=0.15,
                    linewidth=0.0,
                    zorder=2
                )
            
            lbl = scenario_labels[sid]
            if lbl not in seen_labels:
                handles_for_legend.append(ln)
                labels_for_legend.append(lbl)
                seen_labels.add(lbl)

        # --- 子图美化 ---
        ax.set_title(e, fontsize=14, fontweight='bold', pad=10)
        ax.grid(True, linestyle=':', alpha=0.4, linewidth=0.5)
        ax.set_xlim(x_min, x_max)
        
        # Y轴动态上限
        ymax = sub.loc[sub["scenario_id"].isin(["S1","S2","S3"]), "alpha_high_bp_total"].max()
        if not np.isfinite(ymax) or ymax <= 0:
            ymax = sub["alpha_mid_bp_total"].max()
        ax.set_ylim(0, float(ymax) * 1.15) 

        # X轴格式化
        ax.xaxis.set_major_locator(mdates.YearLocator(1))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

        # === 关键修改 1: 增加 X 轴刻度标签的 Padding (下挪) ===
        # pad=10 表示刻度值与轴线之间增加 10 points 的距离，解决与 "0.0" 重合的问题
        ax.tick_params(axis='x', which='major', pad=10) 
        
        ax.set_xlabel("")
        ax.set_ylabel("")

    # --- 2. 布局调整 (Layout Adjustments) ---
    
    # 调整子图区域：
    # 大幅增加 bottom 的值 (从 0.12 增加到 0.20)，为底部的标签和图例腾出空间
    # 稍微减小 top 的值，因为图例不在上面了
    plt.subplots_adjust(left=0.1, right=0.95, top=0.93, bottom=0.20, wspace=0.2, hspace=0.35)

    # 全局 Y 轴标签
    fig.supylabel(r"Aggregated $\alpha_e(t)$ (bp of total CAPEX)", x=0.02, fontsize=15)
    
    # 全局 X 轴标签 (稍微上移，放在图例上方)
    fig.supxlabel("Year", y=0.12, fontsize=15)

    # === 关键修改 2: 图例移动到底部 ===
    # bbox_to_anchor=(0.5, 0.02) 将图例锚定在画布底部中央附近
    fig.legend(handles_for_legend, labels_for_legend, 
               loc="lower center", 
               bbox_to_anchor=(0.5, 0.06), 
               ncol=3, 
               frameon=False, 
               fontsize=12,
               handlelength=2.5)

    # 主标题
    fig.suptitle("Figure 4.2. Aggregated REE-bound cost intensity by element, 2026–2030", 
                 fontsize=16, fontweight='bold', y=0.99)

    plt.show()

# 运行修改布局后的绘图函数
plot_figure_4_2_final_layout(alpha_elem)

# COMMAND ----------

# DBTITLE 1,Figure 2 REE Forecast
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

# ==========================================
# 1. Manual Data Input
# ==========================================
data = {
    "Year": [2025, 2026, 2027, 2028, 2029, 2030, 2031],
    "Nd":   [44.0, 46.0, 50.0, 56.0, 64.0, 76.0, 92.0],
    "Pr":   [39.0, 42.0, 45.0, 50.0, 58.0, 69.0, 83.0],
    "Dy":   [58.0, 64.0, 71.0, 80.0, 91.0, 108.0, 130.0],
    "Tb":   [73.0, 76.0, 77.0, 78.0, 80.0, 83.0, 86.0]
}

df = pd.DataFrame(data)
df.set_index("Year", inplace=True)

# ==========================================
# 2. Plotting Style Configuration (Q1 Journal)
# ==========================================
def set_pub_style():
    plt.rcParams.update({
        "font.family": "serif",
        "font.serif": ["Times New Roman"],   # Standard academic font
        "mathtext.fontset": "stix",          # Matches Times New Roman for math
        "font.size": 12,
        "axes.labelsize": 14,
        "axes.titlesize": 14,
        "xtick.labelsize": 12,
        "ytick.labelsize": 12,
        "xtick.direction": "in",             # Ticks pointing inwards
        "ytick.direction": "in",
        "xtick.major.size": 6,
        "ytick.major.size": 6,
        "axes.linewidth": 1.0,               # Crisper borders
        "legend.fontsize": 11,
        "legend.frameon": False,             # Clean legend without box
        "figure.dpi": 300,                   # High resolution
        "lines.linewidth": 2.0,
        "lines.markersize": 7
    })

def plot_prices(df):
    set_pub_style()
    
    # Create figure
    fig, ax = plt.subplots(figsize=(8, 6))
    
    # Define styles for distinction (Color + Marker + Linestyle)
    # This ensures readability even if printed in grayscale.
    styles = {
        "Nd": {"c": "#D62728", "m": "o", "ls": "-",  "label": "Neodymium (Nd)"}, # Red
        "Pr": {"c": "#FF7F0E", "m": "s", "ls": "--", "label": "Praseodymium (Pr)"}, # Orange
        "Dy": {"c": "#9467BD", "m": "^", "ls": "-.", "label": "Dysprosium (Dy)"}, # Purple
        "Tb": {"c": "#1F77B4", "m": "D", "ls": ":",  "label": "Terbium (Tb)"}     # Blue
    }
    
    # Plot each line
    for col in df.columns:
        s = styles[col]
        ax.plot(df.index, df[col], 
                color=s["c"], 
                marker=s["m"], 
                linestyle=s["ls"], 
                label=s["label"],
                linewidth=2,
                markeredgecolor='white', # White border on markers for clarity
                markeredgewidth=0.5)

    # ==========================================
    # 3. Formatting & Labels
    # ==========================================
    
    # Y-Axis Label
    # Note: Since units are mixed ($/kg and $/kg REO), we use a combined label.
    ax.set_ylabel("Price Forecast (USD/kg or USD/kg REO)", labelpad=10)
    
    # X-Axis configuration
    ax.set_xlabel("Year", labelpad=10)
    ax.set_xlim(2024.8, 2031.2) # Slight padding
    ax.xaxis.set_major_locator(ticker.MultipleLocator(1)) # Integers only for years
    
    # Grid configuration (Minimalist)
    ax.grid(True, which='major', axis='y', linestyle=':', color='gray', alpha=0.3)
    
    # Legend
    # Placed in the 'best' location automatically, usually upper left for this data
    ax.legend(loc='upper left')

    # Title
    ax.set_title("Figure 2. Price Forecasts for Key Rare Earth Elements\n(Base Case, 2025–2031)", 
                 pad=15, fontweight='bold')
    
    # Source Note (Bottom right or below figure)
    # We add it as text outside the plot area
    source_text = "Source: Strategic Metals Invest (https://strategicmetalsinvest.com/)"
    plt.figtext(0.8, 0.001, source_text, ha="right", fontsize=9, fontstyle='italic', color='#555555')

    plt.tight_layout()
    plt.subplots_adjust(bottom=0.12) # Make room for the footer text
    
    plt.show()

# Run the plotting function
plot_prices(df)

# COMMAND ----------

# DBTITLE 1,Figure 4.3
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker as ticker

# ============================================
# 0) Guardrails & Data Prep (Preserved from your code)
# ============================================

# NOTE: Ensure 'df' (Table 4.1) and 'table_42' (Table 4.2) are in your environment.
# If testing standalone without previous inputs, uncommenting the block below would be necessary.
# For now, we assume they exist as per instructions.

# -----------------------------
# 1) Constants & mappings
# -----------------------------
TOTAL_CAPEX_BIL_PER_GW = 51.605
PUMP_WITHIN_RACK = 6.1 / (24.4 + 6.1)

scenario_to_id = {
    "S1_Air_Leaning": "S1",
    "S2_Mainline_Liquid": "S2",
    "S3_UltraDense_LiquidFirst": "S3",
}
id_to_label = {
    "S1": "Mitigated transition",  # Shortened for cleaner legend
    "S2": "Reference",
    "S3": "High-density acceleration",
}
# Define colors to ensure consistency across panels
color_map = {
    "S1": "#1f77b4", 
    "S2": "#ff7f0e", 
    "S3": "#2ca02c"
}
line_style = {"S1": "--", "S2": "-", "S3": "-."}

share_map = [
    ("Servers_total_pct",        "Servers & accelerators (CPU/GPU/memory/boards)",               1.0),
    ("Networking_total_pct",     "Networking (switches/routers/optics)",                         1.0),
    ("Storage_total_pct",        "Storage (SSD/HDD/arrays)",                                     1.0),
    ("Heat_rejection_total_pct", "Heat-rejection plant (chillers/dry coolers/cooling towers)",   1.0),
    ("Room_air_total_pct",       "In-room/air-side cooling & heat exchangers (CRAH/CRAC, coils)",1.0),
    ("Rack_coolant_dist_total_pct","Pumps, valves, controls & auxiliaries",                      PUMP_WITHIN_RACK),
]

ELEMENTS = ["Nd", "Pr", "Dy", "Tb"]

# -----------------------------
# 2-5) Data Processing (Preserved logic)
# -----------------------------
try:
    t41 = df.copy() # Assumes 'df' exists from previous steps
    table_42_local = table_42.copy() # Assumes 'table_42' exists
except NameError:
    print("Warning: Input dataframes (df, table_42) not found. Plotting will fail if not defined.")
    # For robust testing, you might want to mock data here if inputs are missing
    raise

t41["scenario_id"] = t41["Scenario"].map(scenario_to_id)
t41["date"] = pd.to_datetime(t41["Month"].astype(str) + "-01")

w_rows = []
for _, r in t41.iterrows():
    for col, subc, mult in share_map:
        share_total_frac = (float(r[col]) * float(mult)) / 100.0
        w_rows.append({
            "scenario_id": r["scenario_id"],
            "date": r["date"],
            "subcomponent": subc,
            "share_total_frac": share_total_frac
        })
weights = pd.DataFrame(w_rows)

a = table_42_local.copy()
a["scenario_id"] = a["scenario_id"].astype(str)
a["date"] = pd.to_datetime(a["month"].astype(str) + "-01")
a = a[a["REE"].isin(ELEMENTS)].copy()

m = a.merge(weights, on=["scenario_id", "date", "subcomponent"], how="left")

# Price logic
price_annual = pd.DataFrame({
    "year": [2025, 2026, 2027, 2028, 2029, 2030, 2031],
    "Nd":   [44.0, 46.0, 50.0, 56.0, 64.0, 76.0, 92.0],
    "Pr":   [39.0, 42.0, 45.0, 50.0, 58.0, 69.0, 83.0],
    "Dy":   [58.0, 64.0, 71.0, 80.0, 91.0,108.0,130.0],
    "Tb":   [73.0, 76.0, 77.0, 78.0, 80.0, 83.0, 86.0],
})
price_annual["date"] = pd.to_datetime(price_annual["year"].astype(str) + "-01-01")
price_annual = price_annual.set_index("date")[ELEMENTS].sort_index()

price_monthly = (price_annual.resample("MS").interpolate(method="time")
                 .loc["2026-01-01":"2030-12-01"].copy())

base_prices = price_monthly.loc[pd.Timestamp("2026-01-01"), ELEMENTS]
price_mult = (price_monthly / base_prices).reset_index().rename(columns={"date": "date"})
price_mult_long = price_mult.melt(id_vars=["date"], var_name="REE", value_name="price_mult")

m = m.merge(price_mult_long, on=["date", "REE"], how="left")

CAPEX_M_PER_GW = TOTAL_CAPEX_BIL_PER_GW * 1000.0
def bp_to_frac(x_bp): return x_bp / 1e4

m["rex_low_usdm"]  = CAPEX_M_PER_GW * m["share_total_frac"] * bp_to_frac(m["alpha_low_bp"])  * m["price_mult"]
m["rex_mid_usdm"]  = CAPEX_M_PER_GW * m["share_total_frac"] * bp_to_frac(m["alpha_mid_bp"])  * m["price_mult"]
m["rex_high_usdm"] = CAPEX_M_PER_GW * m["share_total_frac"] * bp_to_frac(m["alpha_high_bp"]) * m["price_mult"]

rex_elem = m.groupby(["scenario_id", "date", "REE"], as_index=False)[["rex_low_usdm", "rex_mid_usdm", "rex_high_usdm"]].sum()
rex_total = m.groupby(["scenario_id", "date"], as_index=False)[["rex_low_usdm", "rex_mid_usdm", "rex_high_usdm"]].sum()

# ============================================
# 6) Refined Plotting (Panel A + Panel B)
# ============================================

def plot_figure_4_3_refined():
    # --- Style Settings (Q1 Journal Standard) ---
    plt.rcParams.update({
        "font.family": "serif",
        "font.serif": ["Times New Roman"],
        "mathtext.fontset": "stix",
        "font.size": 12,
        "axes.labelsize": 12,
        "axes.titlesize": 12,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "xtick.direction": "in",
        "ytick.direction": "in",
        "axes.linewidth": 1.0,
        "lines.linewidth": 2.0,
        "figure.dpi": 300,
    })

    # Create figure with GridSpec
    # Height ratios: Top row (A), Bottom row (A), Space, Panel B
    fig = plt.figure(figsize=(10, 11))
    
    # GridSpec: 
    # Rows 0-1: Panel A (2x2)
    # Row 2: Spacer/Gap
    # Row 3: Panel B
    gs = fig.add_gridspec(nrows=4, ncols=2, height_ratios=[1, 1, 0.2, 1.2], hspace=0.3, wspace=0.15)

    # --- PANEL A: Element-level exposure (2x2) ---
    
    # Panel A Title Area (Text placement manually to control hierarchy)
    fig.text(0.5, 0.98, "Panel A. Element-level exposure paths ($ millions / GW)", 
             ha='center', fontsize=13, weight='bold')

    axes_A = {
        "Nd": fig.add_subplot(gs[0, 0]),
        "Pr": fig.add_subplot(gs[0, 1]),
        "Dy": fig.add_subplot(gs[1, 0]),
        "Tb": fig.add_subplot(gs[1, 1]),
    }

    # Store handles for one legend
    handles_A, labels_A = [], []

    for i, (e, ax) in enumerate(axes_A.items()):
        dfe = rex_elem[rex_elem["REE"] == e].copy()
        
        # Plot lines
        for sid in ["S1", "S2", "S3"]:
            s = dfe[dfe["scenario_id"] == sid].sort_values("date")
            (ln,) = ax.plot(s["date"], s["rex_mid_usdm"], 
                            linestyle=line_style[sid], 
                            color=color_map[sid],
                            linewidth=2, 
                            label=id_to_label[sid])
            
            # Capture legend info from the first plot only
            if i == 0:
                handles_A.append(ln)
                labels_A.append(id_to_label[sid])

        # Style
        ax.set_title(e, fontsize=12, pad=5, weight='bold')
        ax.xaxis.set_major_locator(mdates.YearLocator())
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
        ax.set_xlim(pd.Timestamp("2026-01-01"), pd.Timestamp("2030-12-01"))
        
        # Grid
        ax.grid(True, linestyle=':', alpha=0.4)

        # Remove inner tick labels for cleanliness if desired, 
        # or keep them. Here we keep X for bottom row, remove Y for right column.
        if e in ["Nd", "Pr"]: # Top row
            ax.set_xticklabels([])
        
        if e in ["Pr", "Tb"]: # Right column
            ax.set_yticklabels([]) # Hide numbers
            ax.set_ylabel("")      # Hide label
        else:
            # Left column Y-label (Simplified to prevent clutter)
            if e == "Dy": # Bottom-left
                 fig.text(0.04, 0.70, "Cost Exposure (US$M per GW)", va='center', rotation='vertical', fontsize=12)

    # Legend A: Placed between Title A and Plot A
    # Using the top-left axis coordinate system to anchor strictly above the plots
    axes_A["Nd"].legend(handles_A, labels_A, 
                        loc='lower center', 
                        bbox_to_anchor=(1.1, 1.04), # Centered relative to the top row
                        ncol=3, frameon=False, fontsize=11)

    # --- PANEL B: Aggregate exposure ---

    axB = fig.add_subplot(gs[3, :])
    
    # Panel B Title
    # We place it above the axis, leaving room for the legend below it
    axB.set_title("Panel B. Total exposure (Nd+Pr+Dy+Tb): price-adjusted forward-looking REX", 
                  fontsize=13, weight='bold', pad=35) # High pad to fit legend

    handles_B, labels_B = [], []

    for sid in ["S1", "S2", "S3"]:
        s = rex_total[rex_total["scenario_id"] == sid].sort_values("date")
        (ln,) = axB.plot(s["date"], s["rex_mid_usdm"], 
                         linestyle=line_style[sid], 
                         color=color_map[sid],
                         linewidth=2.5, 
                         label=id_to_label[sid])
        
        handles_B.append(ln)
        labels_B.append(id_to_label[sid])

        # IMPORTANT: Only show band for Reference (S2)
        if sid == "S2":
            axB.fill_between(
                s["date"], s["rex_low_usdm"], s["rex_high_usdm"],
                color=color_map[sid], alpha=0.15, linewidth=0
            )

    # Legend B: Between Title B and Plot B
    axB.legend(handles_B, labels_B, 
               loc="upper center", 
               bbox_to_anchor=(0.5, 1.12), # Just below title, above plot
               ncol=3, frameon=False, fontsize=11)

    # Style Panel B
    axB.set_ylabel("Total REE Cost Exposure (US$M per GW)", fontsize=12)
    axB.set_xlabel("Year", fontsize=12)
    axB.xaxis.set_major_locator(mdates.YearLocator())
    axB.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    axB.set_xlim(pd.Timestamp("2026-01-01"), pd.Timestamp("2030-12-01"))
    axB.grid(True, linestyle=':', alpha=0.4)
    
    # Add a bit of padding to X-ticks
    axB.tick_params(axis='x', which='major', pad=5)

    # --- Final Layout Adjustment ---
    # Manually adjust margins to ensure text doesn't get cut off
    plt.subplots_adjust(top=0.93, bottom=0.08, left=0.12, right=0.95)

    plt.show()

# Run it
plot_figure_4_3_refined()

# COMMAND ----------

# DBTITLE 1,Figure 4.4
# ============================================
# Figure 4.4 (Plan A, recommended):
# End-horizon (2030-12 vs 2026-01) driver decomposition of total REX (Nd+Pr+Dy+Tb)
# into (i) CAPEX-mix weights (Table 4.1), (ii) α-intensity (Table 4.2), (iii) REE price path.
# Method: LMDI (log-mean Divisia) on component-level R_i = CAPEX * w_k * alpha_{k,e} * price_e.
#
# Inputs assumed in memory (NO file I/O):
#   df        : output from your Table 4.1 code
#   table_42  : output from your Table 4.2 code
# ============================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 0) Guardrails
# -----------------------------
try:
    t41 = df.copy()
except NameError:
    raise NameError("Missing `df` from Table 4.1. Run your Table 4.1 code first.")

try:
    t42 = table_42.copy()
except NameError:
    raise NameError("Missing `table_42` from Table 4.2. Run your Table 4.2 code first.")

# -----------------------------
# 1) Constants, mappings, and price series
# -----------------------------
TOTAL_CAPEX_BIL_PER_GW = 51.605
CAPEX_M_PER_GW = TOTAL_CAPEX_BIL_PER_GW * 1000.0  # US$M/GW

# Rack/coolant distribution in Table 4.1 = Liquid dist (24.4) + Pumps/aux (6.1)
# Only Pumps/aux carries α in Table 4.2 → allocate fixed share of rack bundle to pumps.
PUMP_WITHIN_RACK = 6.1 / (24.4 + 6.1)  # = 0.2

# Scenario alignment
scenario_to_id = {
    "S1_Air_Leaning": "S1",
    "S2_Mainline_Liquid": "S2",
    "S3_UltraDense_LiquidFirst": "S3",
}

id_to_label = {
    "S1": "S1 Mitigated",
    "S2": "S2 Reference",
    "S3": "S3 High-density",
}

# Table 4.1 share-of-total columns -> Table 4.2 subcomponent names (exact) + optional multiplier
share_map = [
    ("Servers_total_pct",          "Servers & accelerators (CPU/GPU/memory/boards)",                         1.0),
    ("Networking_total_pct",       "Networking (switches/routers/optics)",                                   1.0),
    ("Storage_total_pct",          "Storage (SSD/HDD/arrays)",                                               1.0),
    ("Heat_rejection_total_pct",   "Heat-rejection plant (chillers/dry coolers/cooling towers)",             1.0),
    ("Room_air_total_pct",         "In-room/air-side cooling & heat exchangers (CRAH/CRAC, coils)",         1.0),
    ("Rack_coolant_dist_total_pct","Pumps, valves, controls & auxiliaries",                                  PUMP_WITHIN_RACK),
]

ELEMENTS = ["Nd", "Pr", "Dy", "Tb"]  # focus set

# Price path (annual -> monthly interpolation), base = 2026-01
price_annual = pd.DataFrame({
    "year": [2025, 2026, 2027, 2028, 2029, 2030, 2031],
    "Nd":   [44.0, 46.0, 50.0, 56.0, 64.0, 76.0, 92.0],
    "Pr":   [39.0, 42.0, 45.0, 50.0, 58.0, 69.0, 83.0],
    "Dy":   [58.0, 64.0, 71.0, 80.0, 91.0,108.0,130.0],
    "Tb":   [73.0, 76.0, 77.0, 78.0, 80.0, 83.0, 86.0],
})
price_annual["date"] = pd.to_datetime(price_annual["year"].astype(str) + "-01-01")
price_annual = price_annual.set_index("date")[ELEMENTS].sort_index()

price_monthly = (price_annual
                 .resample("MS")
                 .interpolate(method="time")
                 .loc["2026-01-01":"2030-12-01"]
                 .copy())

base_prices = price_monthly.loc[pd.Timestamp("2026-01-01"), ELEMENTS]
price_mult = (price_monthly / base_prices).reset_index().rename(columns={"date": "date"})
price_mult_long = price_mult.melt(id_vars=["date"], var_name="REE", value_name="price_mult")

# -----------------------------
# 2) Build w_k(t): share of total CAPEX aligned to Table 4.2 subcomponents
# -----------------------------
t41["scenario_id"] = t41["Scenario"].map(scenario_to_id)
if t41["scenario_id"].isna().any():
    bad = t41.loc[t41["scenario_id"].isna(), "Scenario"].unique().tolist()
    raise ValueError(f"Unmapped scenarios in Table 4.1: {bad}")

t41["date"] = pd.to_datetime(t41["Month"].astype(str) + "-01")

w_rows = []
for _, r in t41.iterrows():
    for col, subc, mult in share_map:
        if col not in t41.columns:
            raise ValueError(f"Missing column in Table 4.1: {col}")
        w_rows.append({
            "scenario_id": r["scenario_id"],
            "date": r["date"],
            "subcomponent": subc,
            "w_frac": (float(r[col]) * float(mult)) / 100.0,  # percent -> fraction
        })
w = pd.DataFrame(w_rows)

# -----------------------------
# 3) Prepare α(t): mid only, merge w and price multipliers
# -----------------------------
a = t42.copy()
a["date"] = pd.to_datetime(a["month"].astype(str) + "-01")
a = a[a["REE"].isin(ELEMENTS)].copy()

# Use mid (paper's central path for decomposition)
a["alpha_mid_frac"] = a["alpha_mid_bp"] / 1e4

m = a.merge(w, on=["scenario_id", "date", "subcomponent"], how="left")
if m["w_frac"].isna().any():
    miss = (m[m["w_frac"].isna()]
            .loc[:, ["scenario_id","date","subcomponent"]]
            .drop_duplicates()
            .head(20))
    raise ValueError(
        "Missing w_frac after merging Table 4.1 and Table 4.2. "
        "Check subcomponent string alignment.\nSample missing keys:\n"
        f"{miss}"
    )

m = m.merge(price_mult_long, on=["date","REE"], how="left")
if m["price_mult"].isna().any():
    raise ValueError("Missing price_mult after merge. Check date range and REE list.")

# Component-level R_i(t) (US$M/GW)
m["R_usdm"] = CAPEX_M_PER_GW * m["w_frac"] * m["alpha_mid_frac"] * m["price_mult"]

# -----------------------------
# 4) LMDI decomposition between t0 and t1 for each scenario
#    ΔR = ΔR_w + ΔR_alpha + ΔR_price
# -----------------------------
t0 = pd.Timestamp("2026-01-01")
t1 = pd.Timestamp("2030-12-01")

# Pull snapshot tables at endpoints
m0 = m[m["date"] == t0].copy()
m1 = m[m["date"] == t1].copy()

# Merge endpoints by component identity i = (subcomponent, REE)
key = ["scenario_id","subcomponent","REE"]
x = (m0[key + ["w_frac","alpha_mid_frac","price_mult","R_usdm"]]
     .rename(columns={
         "w_frac":"w0", "alpha_mid_frac":"a0", "price_mult":"p0", "R_usdm":"R0"
     })
     .merge(
         m1[key + ["w_frac","alpha_mid_frac","price_mult","R_usdm"]]
         .rename(columns={
             "w_frac":"w1", "alpha_mid_frac":"a1", "price_mult":"p1", "R_usdm":"R1"
         }),
         on=key, how="inner"
     ))

# Sanity: should keep all component rows per scenario
if x.empty:
    raise ValueError("Endpoint merge produced empty table. Check that 2026-01 and 2030-12 exist in both tables.")

eps = 1e-12  # numerical guard

def log_mean(u, v):
    """Log-mean for LMDI; stable limit when u≈v."""
    u = np.maximum(u, eps)
    v = np.maximum(v, eps)
    same = np.isclose(u, v, rtol=1e-12, atol=1e-12)
    out = np.where(same, u, (v - u) / (np.log(v) - np.log(u)))
    return out

x["L"] = log_mean(x["R0"].values, x["R1"].values)

# Contributions
x["dW"] = x["L"] * np.log(np.maximum(x["w1"], eps) / np.maximum(x["w0"], eps))
x["dA"] = x["L"] * np.log(np.maximum(x["a1"], eps) / np.maximum(x["a0"], eps))
x["dP"] = x["L"] * np.log(np.maximum(x["p1"], eps) / np.maximum(x["p0"], eps))

# Aggregate by scenario
out = (x.groupby("scenario_id", as_index=False)[["dW","dA","dP","R0","R1"]]
         .sum())
out["dR_total"] = out["R1"] - out["R0"]
out["dR_recon"] = out["dW"] + out["dA"] + out["dP"]
out["residual"] = out["dR_total"] - out["dR_recon"]
out["scenario"] = out["scenario_id"].map(id_to_label)

# Order rows S1,S2,S3
out["order"] = out["scenario_id"].map({"S1":1,"S2":2,"S3":3})
out = out.sort_values("order").drop(columns=["order"]).reset_index(drop=True)

display(out)

# -----------------------------
# 5) Plot Figure 4.4 (Plan A): grouped bars + total ΔR marker
# -----------------------------
plt.rcParams.update({
    "figure.dpi": 150,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "axes.titleweight": "bold",
})

fig, ax = plt.subplots(figsize=(10.5, 5.6), constrained_layout=True)

labels = out["scenario"].tolist()
xpos = np.arange(len(labels))

bar_w = 0.22
b1 = ax.bar(xpos - bar_w, out["dW"].values, width=bar_w, label="Mix / weights (Table 4.1)")
b2 = ax.bar(xpos,         out["dA"].values, width=bar_w, label="REE intensity α(t) (Table 4.2)")
b3 = ax.bar(xpos + bar_w, out["dP"].values, width=bar_w, label="REE price path")

# Total ΔR as marker (not a separate bar)
ax.plot(xpos, out["dR_total"].values, marker="o", linewidth=2, label="Total ΔREX (2030-12 vs 2026-01)")

ax.set_xticks(xpos)
ax.set_xticklabels(labels)
ax.set_ylabel("Contribution to change in total REX (US$M per GW)")
ax.set_title("Figure 4.4. Decomposing the change in total REE cost exposure (Nd+Pr+Dy+Tb), 2026→2030")

# Lightly annotate residual magnitude (should be ~0)
for i, r in out.iterrows():
    ax.text(xpos[i], out.loc[i, "dR_total"] * 1.02 if out.loc[i, "dR_total"]>=0 else out.loc[i, "dR_total"]*0.98,
            f"resid={out.loc[i,'residual']:.3f}", ha="center", va="bottom" if out.loc[i, "dR_total"]>=0 else "top", fontsize=8)

ax.legend(ncol=2, frameon=False, loc="upper left")
plt.show()
