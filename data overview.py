import csv
import matplotlib.pyplot as plt
import numpy as np
from collections import Counter

file_path = "0005320-251120083545085/occurrence.txt"

# Initialize all data structures
columns_to_check = ["locality", "decimalLatitude", "decimalLongitude", "gbifRegion",
                    "level0Name", "level1Name", "level2Name", "level3Name"]
counts = {col: {"blank": 0, "value": 0} for col in columns_to_check}

# Duplicate analysis counters
locality_counter = Counter()
locality_lat_counter = Counter()
locality_region_counter = Counter()
locality_level0_counter = Counter()
locality_blank = 0
locality_lat_blank = 0
locality_region_blank = 0
locality_level0_blank = 0

# Admin level + latitude stats
level_stats = {
    "level0Name": {"has_lat": 0, "no_lat": 0, "blank": 0},
    "level1Name": {"has_lat": 0, "no_lat": 0, "blank": 0},
    "level2Name": {"has_lat": 0, "no_lat": 0, "blank": 0},
    "level3Name": {"has_lat": 0, "no_lat": 0, "blank": 0}
}

total_rows = 0

# SINGLE PASS through the file
with open(file_path, "r", encoding="utf-8") as f:
    reader = csv.reader(f, delimiter="\t")
    full_header = next(reader)

    # Get all column indices once
    check_indices = {col: full_header.index(col) for col in columns_to_check}
    locality_idx = check_indices["locality"]
    lat_idx = check_indices["decimalLatitude"]
    region_idx = check_indices["gbifRegion"]
    level0_idx = check_indices["level0Name"]
    level1_idx = check_indices["level1Name"]
    level2_idx = check_indices["level2Name"]
    level3_idx = check_indices["level3Name"]

    # Process each row once
    for row in reader:
        total_rows += 1

        # Extract and clean all values
        locality = row[locality_idx].strip() if locality_idx < len(row) else ""
        lat = row[lat_idx].strip() if lat_idx < len(row) else ""
        lon = row[check_indices["decimalLongitude"]].strip() if check_indices["decimalLongitude"] < len(row) else ""
        region = row[region_idx].strip() if region_idx < len(row) else ""
        level0 = row[level0_idx].strip() if level0_idx < len(row) else ""
        level1 = row[level1_idx].strip() if level1_idx < len(row) else ""
        level2 = row[level2_idx].strip() if level2_idx < len(row) else ""
        level3 = row[level3_idx].strip() if level3_idx < len(row) else ""

        # Clean NA values
        locality = locality if locality and locality.lower() != "na" else ""
        lat = lat if lat and lat.lower() != "na" else ""
        lon = lon if lon and lon.lower() != "na" else ""
        region = region if region and region.lower() != "na" else ""
        level0 = level0 if level0 and level0.lower() != "na" else ""
        level1 = level1 if level1 and level1.lower() != "na" else ""
        level2 = level2 if level2 and level2.lower() != "na" else ""
        level3 = level3 if level3 and level3.lower() != "na" else ""

        # 1. Count blanks/values for all columns
        for col in columns_to_check:
            val = locals()[
                col.replace("Name", "").replace("decimal", "").replace("Latitude", "lat").replace("Longitude",
                                                                                                  "lon").replace("gbif",
                                                                                                                 "").replace(
                    "Region", "region")]
            if col == "locality":
                val = locality
            elif col == "decimalLatitude":
                val = lat
            elif col == "decimalLongitude":
                val = lon
            elif col == "gbifRegion":
                val = region
            else:
                val = locals()[col.replace("Name", "")]

            if val:
                counts[col]["value"] += 1
            else:
                counts[col]["blank"] += 1

        # 2. Locality duplicate analysis
        if locality:
            locality_counter[locality] += 1
        else:
            locality_blank += 1

        # 3. Locality + latitude pairs
        if locality and lat:
            locality_lat_counter[(locality, lat)] += 1
        elif not locality or not lat:
            locality_lat_blank += 1

        # 4. Locality + region pairs
        if locality and region:
            locality_region_counter[(locality, region)] += 1
        elif not locality or not region:
            locality_region_blank += 1

        # 5. Locality + level0 pairs
        if locality and level0:
            locality_level0_counter[(locality, level0)] += 1
        elif not locality or not level0:
            locality_level0_blank += 1

        # 6. Admin levels vs latitude
        has_lat = bool(lat)

        for level_name, level_val in [("level0Name", level0), ("level1Name", level1),
                                      ("level2Name", level2), ("level3Name", level3)]:
            if level_val:
                if has_lat:
                    level_stats[level_name]["has_lat"] += 1
                else:
                    level_stats[level_name]["no_lat"] += 1
            else:
                level_stats[level_name]["blank"] += 1

# ============================================================================
# VISUALIZATION
# ============================================================================
columns = list(counts.keys())
values = [counts[col]["value"] for col in columns]
blanks = [counts[col]["blank"] for col in columns]
totals = [values[i] + blanks[i] for i in range(len(columns))]

value_pcts = [values[i] / totals[i] * 100 for i in range(len(columns))]
blank_pcts = [blanks[i] / totals[i] * 100 for i in range(len(columns))]

fig, ax = plt.subplots(figsize=(12, 6))
x = np.arange(len(columns))
width = 0.6

p1 = ax.bar(x, value_pcts, width, label='Has Value', color='#2ecc71')
p2 = ax.bar(x, blank_pcts, width, bottom=value_pcts, label='Blank/NA', color='#e74c3c')

ax.set_ylabel('Percentage (%)', fontsize=12, fontweight='bold')
ax.set_title('Data Completeness by Column', fontsize=14, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(columns, ha='center')
ax.set_ylim(0, 100)
ax.legend(loc='upper right', frameon=True, shadow=True)

for i, (v_pct, b_pct) in enumerate(zip(value_pcts, blank_pcts)):
    if v_pct > 5:
        ax.text(i, v_pct / 2, f'{v_pct:.1f}%',
                ha='center', va='center', fontweight='bold', color='white', fontsize=10)
    if b_pct > 5:
        ax.text(i, v_pct + b_pct / 2, f'{b_pct:.1f}%',
                ha='center', va='center', fontweight='bold', color='white', fontsize=10)

ax.yaxis.grid(True, linestyle='--', alpha=0.3)
ax.set_axisbelow(True)
plt.tight_layout()
plt.savefig('/mnt/user-data/outputs/data_completeness.png', dpi=300, bbox_inches='tight')
plt.close()

# ============================================================================
# PRINT RESULTS
# ============================================================================
print(f"Total records analyzed: {total_rows:,}\n")
print("=" * 80)

# 1. Locality analysis
print("\n1. LOCALITY (alone)")
print("-" * 80)
unique_localities = len(locality_counter)
total_with_locality = sum(locality_counter.values())
duplicates = total_with_locality - unique_localities
print(f"Blank/NA:          {locality_blank:,} ({locality_blank / total_rows * 100:.2f}%)")
print(f"Unique values:     {unique_localities:,}")
print(f"Total with value:  {total_with_locality:,}")
print(f"Duplicate entries: {duplicates:,}")
print(f"\nTop 10 most common localities:")
for locality, count in locality_counter.most_common(10):
    print(f"  {count:5,}x: {locality[:80]}")

# 2. Locality + Latitude
print("\n\n2. LOCALITY + DECIMAL LATITUDE")
print("-" * 80)
unique_pairs = len(locality_lat_counter)
total_pairs = sum(locality_lat_counter.values())
duplicates = total_pairs - unique_pairs
print(f"Blank/NA (either): {locality_lat_blank:,} ({locality_lat_blank / total_rows * 100:.2f}%)")
print(f"Unique pairs:      {unique_pairs:,}")
print(f"Total pairs:       {total_pairs:,}")
print(f"Duplicate pairs:   {duplicates:,}")
print(f"\nTop 10 most common locality+latitude pairs:")
for (loc, lat), count in locality_lat_counter.most_common(10):
    print(f"  {count:5,}x: {loc[:60]} | {lat}")

# 3. Locality + Region
print("\n\n3. LOCALITY + GBIF REGION")
print("-" * 80)
unique_pairs = len(locality_region_counter)
total_pairs = sum(locality_region_counter.values())
duplicates = total_pairs - unique_pairs
print(f"Blank/NA (either): {locality_region_blank:,} ({locality_region_blank / total_rows * 100:.2f}%)")
print(f"Unique pairs:      {unique_pairs:,}")
print(f"Total pairs:       {total_pairs:,}")
print(f"Duplicate pairs:   {duplicates:,}")
print(f"\nTop 10 most common locality+region pairs:")
for (loc, region), count in locality_region_counter.most_common(10):
    print(f"  {count:5,}x: {loc[:60]} | {region}")

# 4. Locality + Level0Name
print("\n\n4. LOCALITY + LEVEL0NAME")
print("-" * 80)
unique_pairs = len(locality_level0_counter)
total_pairs = sum(locality_level0_counter.values())
duplicates = total_pairs - unique_pairs
print(f"Blank/NA (either): {locality_level0_blank:,} ({locality_level0_blank / total_rows * 100:.2f}%)")
print(f"Unique pairs:      {unique_pairs:,}")
print(f"Total pairs:       {total_pairs:,}")
print(f"Duplicate pairs:   {duplicates:,}")
print(f"\nTop 10 most common locality+level0Name pairs:")
for (loc, level0), count in locality_level0_counter.most_common(10):
    print(f"  {count:5,}x: {loc[:60]} | {level0}")

# 5. Admin levels without latitude
print("\n" + "=" * 90)
print("\nRECORDS WITH ADMINISTRATIVE LEVEL BUT NO DECIMAL LATITUDE")
print("=" * 90)

for level in ["level0Name", "level1Name", "level2Name", "level3Name"]:
    has_lat = level_stats[level]["has_lat"]
    no_lat = level_stats[level]["no_lat"]
    blank = level_stats[level]["blank"]
    total_with_level = has_lat + no_lat

    print(f"\n{level.upper()}")
    print("-" * 90)
    print(f"  Blank/NA (no admin level):           {blank:,} ({blank / total_rows * 100:.2f}%)")
    print(f"  Has admin level + has latitude:      {has_lat:,} ({has_lat / total_rows * 100:.2f}%)")
    print(f"  Has admin level + NO latitude:       {no_lat:,} ({no_lat / total_rows * 100:.2f}%)")

    if total_with_level > 0:
        print(f"\n  Of records WITH {level}:")
        print(f"    - With latitude:    {has_lat:,} ({has_lat / total_with_level * 100:.2f}%)")
        print(f"    - Without latitude: {no_lat:,} ({no_lat / total_with_level * 100:.2f}%)")

print("\n\nSUMMARY TABLE")
print("=" * 90)
print(f"{'Level':<15} {'Has Lat':<15} {'No Lat':<15} {'% Missing Lat':<20} {'Blank':<15}")
print("-" * 90)
for level in ["level0Name", "level1Name", "level2Name", "level3Name"]:
    has_lat = level_stats[level]["has_lat"]
    no_lat = level_stats[level]["no_lat"]
    blank = level_stats[level]["blank"]
    total_with_level = has_lat + no_lat
    pct_missing = (no_lat / total_with_level * 100) if total_with_level > 0 else 0
    print(f"{level:<15} {has_lat:<15,} {no_lat:<15,} {pct_missing:<20.2f} {blank:<15,}")

print("=" * 90)
print(f"\n✓ Analysis complete! Chart saved to /mnt/user-data/outputs/data_completeness.png")