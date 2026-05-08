import geopandas as gpd
import matplotlib.pyplot as plt
import random
from matplotlib import patheffects

# 1. Path to your local file
file_path = "geoBoundaries-KEN-ADM2_simplified.geojson"

# 2. List of Nairobi sub-counties
nairobi_names = [
    "Westlands", "Dagoretti","Langata", "Kibra",
    "Roysambu", "Kasarani", "Ruaraka", "Embakasi South", "Embakasi North",
    "Embakasi Central", "Embakasi East", "Embakasi West", "Makadara",
    "Kamkunji", "Starehe", "Mathare"
]

try:
    print("Reading local Kenya map data...")
    gdf = gpd.read_file(file_path)

    # 3. Filter the map
    nairobi = gdf[gdf['shapeName'].isin(nairobi_names)].copy()

    if nairobi.empty:
        print("Error: No matching regions found. Check spelling in nairobi_names.")
        exit()
    else:
        print(f"Successfully filtered {len(nairobi)} Nairobi sub-counties.")

except Exception as e:
    print(f"File Error: {e}")
    exit()

# 4. AI Constraint Logic
# Red, Green, Blue, Yellow
colors_list = ['#ff4d4d', '#33cc33', '#3366ff', '#ffff4d']
assignments = {}


def is_safe(idx, color_to_test, df, current_assignments):
    current_shape = df.loc[idx, 'geometry']
    neighbors = df[(df.geometry.touches(current_shape)) & (df.index != idx)]

    for neighbor_idx in neighbors.index:
        if current_assignments.get(neighbor_idx) == color_to_test:
            return False
    return True


# 5. Greedy Search Algorithm
for idx in nairobi.index:
    random.shuffle(colors_list)
    success = False
    for color in colors_list:
        if is_safe(idx, color, nairobi, assignments):
            assignments[idx] = color
            success = True
            break

    if not success:
        assignments[idx] = '#808080'

nairobi['assigned_color'] = nairobi.index.map(assignments).fillna('#808080')

# 6. Visualization
fig, ax = plt.subplots(1, 1, figsize=(12, 10))

# Plot the map
nairobi.plot(color=nairobi['assigned_color'], ax=ax, edgecolor='black', linewidth=0.8)

# Add clear Labels for each sub-county
for idx, row in nairobi.iterrows():
    plt.annotate(text=row['shapeName'],
                 xy=(row.geometry.centroid.x, row.geometry.centroid.y),
                 horizontalalignment='center',
                 fontsize=9,
                 fontweight='bold',
                 path_effects=[patheffects.withStroke(linewidth=3, foreground="white")])

plt.title("Nairobi County", fontsize=16, pad=20)
plt.axis('off')
plt.tight_layout()

# Save the result
plt.savefig('nairobi_map.png', dpi=300)
print("Map generated successfully: nairobi_map.png")
plt.show()