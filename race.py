import fastf1
from fastf1 import plotting
from matplotlib import pyplot as plt
import seaborn as sns
import os

# ---- SETUP ----
os.makedirs('cache', exist_ok=True)
fastf1.Cache.enable_cache('cache')
plotting.setup_mpl()

# ---- LOAD RACE SESSION ----
session = fastf1.get_session(2026, 'China', 'R')
session.load()

# ---- 1. RACE RESULTS ----
results = session.results[['Abbreviation', 'TeamName', 'Position', 'Status']]
print(results.to_string(index=False))

# ---- 2. LAP TIME PROGRESSION (Top 3 drivers) ----
drivers = ['HAM', 'LEC', 'NOR']

fig, ax = plt.subplots(figsize=(14, 6))
for driver in drivers:
    laps = session.laps.pick_driver(driver).pick_quicklaps()
    laps['LapTime(s)'] = laps['LapTime'].dt.total_seconds()
    ax.plot(laps['LapNumber'], laps['LapTime(s)'], label=driver)

ax.set_xlabel('Lap Number')
ax.set_ylabel('Lap Time (s)')
ax.set_title('2026 China Race - Lap Time Progression')
ax.legend()
plt.tight_layout()
plt.show()

# ---- 3. TYRE STRATEGY ----
laps = session.laps
fig, ax = plt.subplots(figsize=(14, 8))

drivers_list = session.results['Abbreviation'].tolist()
compounds = {'SOFT': 'red', 'MEDIUM': 'yellow', 'HARD': 'grey', 'INTERMEDIATE': 'green', 'WET': 'blue'}

for i, driver in enumerate(drivers_list):
    driver_laps = laps.pick_driver(driver)
    for _, lap in driver_laps.iterlaps():
        compound = lap['Compound']
        color = compounds.get(compound, 'grey')
        ax.barh(driver, 1, left=lap['LapNumber'], color=color, edgecolor='none')

ax.set_xlabel('Lap Number')
ax.set_title('2026 China Race - Tyre Strategy')
plt.tight_layout()
plt.show()

# ---- 4. FASTEST LAP TELEMETRY ----
fastest = session.laps.pick_fastest()
tel = fastest.get_car_data().add_distance()

fig, ax = plt.subplots(figsize=(12, 4))
ax.plot(tel['Distance'], tel['Speed'], color='orange')
ax.set_xlabel('Distance (m)')
ax.set_ylabel('Speed (km/h)')
ax.set_title(f'Fastest Race Lap - {fastest["Driver"]}')
plt.tight_layout()
plt.show()

# ---- 5. PIT STOP ANALYSIS ----
laps = session.laps
pit_laps = laps[laps['PitOutTime'].notna() | laps['PitInTime'].notna()]
print("\nPit Stop Laps:")
print(pit_laps[['Driver', 'LapNumber', 'Compound', 'PitInTime', 'PitOutTime']].to_string(index=False))