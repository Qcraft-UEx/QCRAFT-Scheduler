import pandas as pd
import matplotlib.pyplot as plt 
import matplotlib.dates as mdates
import numpy as np

df = pd.read_excel("power_data.xlsx")
df["Fecha"] = pd.to_datetime(df["Fecha"])
df = df.sort_values(by="Fecha")
df = df.set_index("Fecha").sort_index()

individual_start_time = "03/02/2026 12:00:00"
individual_end_time = "03/02/2026 12:11:28"
scheduler_start_time = "03/02/2026 13:00:00"
scheduler_end_time = "03/02/2026 13:05:07"

individual_df = df.loc[individual_start_time : individual_end_time].copy()
scheduler_df = df.loc[scheduler_start_time : scheduler_end_time].copy()

#Calculate time differences between consecutive readings (in hours)
individual_df['time_diff_hours'] = individual_df.index.to_series().diff().dt.total_seconds() / 3600
scheduler_df['time_diff_hours'] = scheduler_df.index.to_series().diff().dt.total_seconds() / 3600

#Calculate energy for each interval
t_individual = (individual_df.index - individual_df.index[0]).total_seconds() / 3600

t_scheduler = (scheduler_df.index - scheduler_df.index[0]).total_seconds() / 3600

#Energy using trapezoid rule
total_energy_individual = np.trapezoid(
    individual_df['Valor Original'],
    t_individual
)

total_energy_scheduler = np.trapezoid(
    scheduler_df['Valor Original'],
    t_scheduler
)

#Calculate median power (in kW and W)
median_power_individual_kw = individual_df["Valor Original"].median()  # kW
median_power_scheduler_kw = scheduler_df["Valor Original"].median()  # kW
median_power_individual_w = median_power_individual_kw * 1000  # W
median_power_scheduler_w = median_power_scheduler_kw * 1000  # W

#Calculate average power (kW) - this is the same as kWh/h
duration_hours_individual = (individual_df.index.max() - individual_df.index.min()).total_seconds() / 3600
duration_hours_scheduler = (scheduler_df.index.max() - scheduler_df.index.min()).total_seconds() / 3600

avg_power_individual = total_energy_individual / duration_hours_individual  # kW
avg_power_scheduler = total_energy_scheduler / duration_hours_scheduler  # kW

#Create graphs directory if it doesn't exist
import os
os.makedirs("graphs", exist_ok=True)

#Plot 1: Total Energy Consumed (kWh)
labels = ["Total Energy Consumed (kWh)"]
values1 = [total_energy_individual]
values2 = [total_energy_scheduler]
x = np.arange(len(labels))
width = 0.35

plt.figure(figsize=(8, 6))
plt.bar(x - width/2, values1, width, label="Individual")
plt.bar(x + width/2, values2, width, label="Scheduler")
plt.xticks(x, labels)
plt.ylabel("Energy (kWh)")
plt.title("Total Energy Consumption Comparison")
plt.legend()
plt.tight_layout()
plt.savefig("graphs/total_energy.png")
plt.savefig("graphs/total_energy.pdf", dpi=300, format='pdf')
print(f"Total Energy - Individual: {total_energy_individual:.4f} kWh")
print(f"Total Energy - Scheduler: {total_energy_scheduler:.4f} kWh")
print(f"Percentage of energy saved: {((total_energy_individual - total_energy_scheduler) / total_energy_individual) * 100:.2f}%")

#Plot 2: Median Power (W)
labels = ["Median Power (W)"]
values1 = [median_power_individual_w]
values2 = [median_power_scheduler_w]
x = np.arange(len(labels))
width = 0.35

plt.figure(figsize=(8, 6))
plt.bar(x - width/2, values1, width, label="Individual")
plt.bar(x + width/2, values2, width, label="Scheduler")
plt.xticks(x, labels)
plt.ylabel("Power (W)")
plt.title("Median Power Comparison")
plt.legend()
plt.tight_layout()
plt.savefig("graphs/median_power.png")
plt.savefig("graphs/median_power.pdf", dpi=300, format='pdf')
print(f"Median Power - Individual: {median_power_individual_w:.2f} W")
print(f"Median Power - Scheduler: {median_power_scheduler_w:.2f} W")
print(f"Percentage of power saved: {((median_power_individual_w - median_power_scheduler_w) / median_power_individual_w) * 100:.2f}%")

#Plot 3: Average Power
labels = ["Average Power (kW)"]
values1 = [avg_power_individual]
values2 = [avg_power_scheduler]
x = np.arange(len(labels))
width = 0.35

plt.figure(figsize=(8, 6))
plt.bar(x - width/2, values1, width, label="Individual")
plt.bar(x + width/2, values2, width, label="Scheduler")
plt.xticks(x, labels)
plt.ylabel("Power (kW)")
plt.title("Average Power Consumption (kWh/h)")
plt.legend()
plt.tight_layout()
plt.savefig("graphs/average_power.png")
plt.savefig("graphs/average_power.pdf", dpi=300, format='pdf')
print(f"Average Power - Individual: {avg_power_individual:.4f} kW")
print(f"Average Power - Scheduler: {avg_power_scheduler:.4f} kW")
print(f"Percentage of power saved: {((avg_power_individual - avg_power_scheduler) / avg_power_individual) * 100:.2f}%")

#Plot 4: Power over time for each timestamp
plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
plt.plot(individual_df.index, individual_df['Valor Original'], marker='o', markersize=3, linewidth=1)
plt.xlabel("Time")
plt.ylabel("Power (kW)")
plt.title("Individual Process - Power over Time")
plt.ylim(72, 75)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.subplot(1, 2, 2)
plt.plot(scheduler_df.index, scheduler_df['Valor Original'], marker='o', markersize=3, linewidth=1, color='orange')
plt.xlabel("Time")
plt.ylabel("Power (kW)")
plt.title("Scheduler Process - Power over Time")
plt.ylim(72, 75)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig("graphs/power_over_time.png", dpi=300)
plt.savefig("graphs/power_over_time.pdf", dpi=300, format='pdf')

plt.figure(figsize=(12, 6))
plt.plot(individual_df.index, individual_df['Valor Original'], marker='o', markersize=3, linewidth=1, label='Individual', alpha=0.7)

plt.xlabel("Time")
plt.ylabel("Power (kW)")
plt.title("Individual Process - Power over Time")
plt.ylim(72, 75)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
plt.legend()
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("graphs/individual_power_timeline.png", dpi=300)
plt.savefig("graphs/individual_power_timeline.pdf", dpi=300, format='pdf')

plt.figure(figsize=(12, 6))
plt.plot(scheduler_df.index, scheduler_df['Valor Original'], marker='o', markersize=3, linewidth=1, label='Scheduler', alpha=0.7, color='orange')
plt.xlabel("Time")
plt.ylabel("Power (kW)")
plt.title("Scheduler Process - Power over Time")
plt.ylim(72, 75)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
plt.legend()
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("graphs/scheduler_power_timeline.png", dpi=300)
plt.savefig("graphs/combined_power_timeline.pdf", dpi=300, format='pdf')

import matplotlib as mpl

mpl.rcParams.update({
    'font.family': 'serif',
    'font.serif': ['Times New Roman', 'DejaVu Serif'],
    'font.size': 11,
    'axes.labelsize': 12,
    'axes.titlesize': 12,
    'legend.fontsize': 10,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'axes.linewidth': 0.8,
    'lines.linewidth': 1.2,
    'figure.dpi': 300,
})


individual_elapsed = (individual_df.index - individual_df.index.min()).total_seconds()
scheduler_elapsed  = (scheduler_df.index  - scheduler_df.index.min()).total_seconds()

fig, ax = plt.subplots(figsize=(7, 3.5))

ax.plot(individual_elapsed, individual_df['Valor Original'],
        marker='o', markersize=2.5, linewidth=1.0,
        color='#2166ac', label='Baseline (Individual)',
        alpha=0.85)

ax.plot(scheduler_elapsed, scheduler_df['Valor Original'],
        marker='s', markersize=2.5, linewidth=1.0,
        color='#d6604d', label='Proposed (Scheduler)',
        alpha=0.85)

ax.set_xlabel("Elapsed time (s)")
ax.set_ylabel("Power (kW)")
ax.set_title("Power Demand During Job Execution", pad=8)
ax.set_ylim(72, 75)
ax.legend(loc='lower right', framealpha=0.9, edgecolor='gray')
ax.grid(True, linestyle='--', linewidth=0.4, alpha=0.5)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

ax.axvline(scheduler_elapsed.max(), color='#d6604d', linestyle=':', linewidth=0.8, alpha=0.6)
ax.axvline(individual_elapsed.max(), color='#2166ac', linestyle=':', linewidth=0.8, alpha=0.6)

print(f"Duration - Individual: {individual_elapsed.max():.1f} s")
print(f"Duration - Scheduler: {scheduler_elapsed.max():.1f} s")

fig.tight_layout()
fig.savefig("graphs/power_comparison_academic.png", dpi=300, bbox_inches='tight')
fig.savefig("graphs/power_comparison_academic.pdf", bbox_inches='tight')
plt.close(fig)
