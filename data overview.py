import csv
import matplotlib.pyplot as plt
import numpy as np

file_path = "0005320-251120083545085/occurrence.txt"

keep_headers = [

    # Unique identifier
    "gbifID",

    # collection information
    #"collectionCode", "datasetName", "catalogNumber", "recordNumber", "projectId",

    # collector information
    #"recordedBy", "recordedByID",

    # expedition information
    #"eventID", "parentEventID", "eventType", "fieldNumber", "eventDate",

    # field notes
    #"habitat", "fieldNotes",

    # verbatim locations
    #"verbatimElevation", "verticalDatum", "verbatimDepth",

    # species information
    # "taxonID", "scientificNameID", "nameAccordingToID", "namePublishedInID", "taxonConceptID", "scientificName",

    # location descriptions
    #"locationID", "higherGeographyID", "higherGeography", "continent", "waterBody", "islandGroup", "island",
    #"countryCode", "stateProvince", "county", "municipality",

    # location notes
    "locality",
    #"verbatimLocality", "locationAccordingTo", "locationRemarks",

    # georeferencing
    #"georeferencedBy", "georeferencedDate", "georeferenceProtocol", "georeferenceSources", "georeferenceRemarks",
    #"geologicalContextID", "distanceFromCentroidInMeters",

    # Identification information
    #"identificationID","verbatimIdentification","identificationQualifier","typeStatus",
    #"identifiedBy","identifiedByID","dateIdentified","identificationReferences",

    # Issues
    #"issue", "nonTaxonomicIssue", "hasGeospatialIssues",

    # elevation and depth
    #"elevation", "elevationAccuracy", "depth", "depthAccuracy",

    # latitude, longitude
    "hasCoordinate", "decimalLatitude", "decimalLongitude", #"coordinateUncertaintyInMeters", "coordinatePrecision",

    # gbif locations
    #"publishedByGbifRegion",
    "gbifRegion",
    "level0Gid","level0Name",
    "level1Gid","level1Name",
    "level2Gid","level2Name",
    "level3Gid","level3Name"
]

columns_to_check = ["locality", "gbifRegion", "level0Name", "level1Name", "level2Name", "level3Name"]

# Read and count
with open(file_path, "r", encoding="utf-8") as f:
    reader = csv.reader(f, delimiter="\t")
    full_header = next(reader)

    check_indices = {col: full_header.index(col) for col in columns_to_check if col in full_header}
    counts = {col: {"blank": 0, "value": 0} for col in check_indices}

    for row in reader:
        for col, idx in check_indices.items():
            val = row[idx].strip() if idx < len(row) else ""
            if val == "" or val.lower() == "na":
                counts[col]["blank"] += 1
            else:
                counts[col]["value"] += 1

# Prepare data for plotting
columns = list(counts.keys())
values = [counts[col]["value"] for col in columns]
blanks = [counts[col]["blank"] for col in columns]
totals = [values[i] + blanks[i] for i in range(len(columns))]

# Calculate percentages
value_pcts = [values[i] / totals[i] * 100 for i in range(len(columns))]
blank_pcts = [blanks[i] / totals[i] * 100 for i in range(len(columns))]

# Create figure
fig, ax = plt.subplots(figsize=(12, 6))

x = np.arange(len(columns))
width = 0.6

# Create stacked bars
p1 = ax.bar(x, value_pcts, width, label='Has Value', color='#2ecc71')
p2 = ax.bar(x, blank_pcts, width, bottom=value_pcts, label='Blank/NA', color='#e74c3c')

# Customize
ax.set_ylabel('Percentage (%)', fontsize=12, fontweight='bold')
ax.set_xlabel('Column Name', fontsize=12, fontweight='bold')
ax.set_title('Data Completeness by Column', fontsize=14, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(columns, rotation=45, ha='right')
ax.set_ylim(0, 100)
ax.legend(loc='upper right', frameon=True, shadow=True)

# Add percentage labels on bars
for i, (v_pct, b_pct) in enumerate(zip(value_pcts, blank_pcts)):
    # Label for "has value" section
    if v_pct > 5:  # Only show if segment is large enough
        ax.text(i, v_pct / 2, f'{v_pct:.1f}%',
                ha='center', va='center', fontweight='bold', color='white', fontsize=10)

    # Label for "blank" section
    if b_pct > 5:  # Only show if segment is large enough
        ax.text(i, v_pct + b_pct / 2, f'{b_pct:.1f}%',
                ha='center', va='center', fontweight='bold', color='white', fontsize=10)

# Add grid for easier reading
ax.yaxis.grid(True, linestyle='--', alpha=0.3)
ax.set_axisbelow(True)

plt.tight_layout()
plt.show()