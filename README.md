# AidData Visualization Project

## Overview

This project implements three interactive visualizations to explore financial aid flows between countries using the AidData dataset. Each visualization addresses specific analytical questions about donor-recipient relationships, aid purposes, and temporal patterns.

Demo Video: https://youtu.be/winx9hgMTHA

## Dataset

**Source:** AidData dataset containing financial transactions between countries for aid purposes.

**Key Attributes:**
- Year: Year of the commitment
- Donor: Country providing financial resources
- Recipient: Country or organization receiving funds
- Commitment Amount: Total amount in USD (constant)
- Coalesced Purpose Name: Purpose category of the transaction

## Data Preprocessing

### Step 1: Initial Analysis and Filtering

To run the preprocessing script (analyze_data.py), install the required Python packages:

```bash
pip install pandas
```

Run the provided Python script to identify top donors, recipients, and purposes:

```bash
python analyze_data.py
```

This script:
- Identifies top 20 donors by total commitment amount
- Identifies top 10 recipients by total commitment amount
- Identifies top 5 purposes by total commitment amount
- Filters the dataset to include only transactions between top donors and recipients
- Generates `filtered_data.csv` containing the subset of data used in all visualizations

### Step 2: Historical Events Data

Create `historical_events.csv` to provide historical context for temporal patterns. This file should contain:

**Columns:**
- `year_start`: Start year of the event
- `year_end`: End year of the event
- `event_name`: Name of the historical event
- `event_type`: Category (Economic, Political, Conflict, Humanitarian, Security)
- `description`: Brief description of the event

**Example entries:**
```csv
year_start,year_end,event_name,event_type,description
1973,1975,Oil Crisis,Economic,"OPEC oil embargo causes global economic crisis"
2008,2009,Global Financial Crisis,Economic,"Banking crisis causes worldwide recession"
```

This contextual data helps explain sudden changes in aid patterns during Visualization 3.

## Visualizations

### Visualization 1: Donor-Recipient Relationships

**File:** `viz1_chord_diagram.html`

**Technique:** Chord Diagram

**Purpose:** Create an overview of relationships between countries showing who donates to whom and how much.

**Key Features:**
- Displays top 20 donors and top 10 recipients
- Arc thickness represents total aid given + received
- Ribbon thickness represents aid amount between specific pairs
- Recipients marked in red text color
- Interactive hover effects with opacity fade
- Click on arc to filter by country
- Currency amount filter with formatted input

**Implementation Details:**
- Uses symmetric matrix to properly reflect both donor and recipient flows
- Color scales: d3.schemeSet3 for donors, d3.schemePastel1 for recipients
- SVG dimensions: 1200x1200px with adjustable radius

**Usage:**
1. Hover over arcs to see connected flows
2. Click an arc to filter by that country
3. Enter minimum amount to filter small transactions
4. Use country dropdown for focused exploration

### Visualization 2: Donor-Purpose-Recipient Flow

**File:** `viz2_sankey_diagram.html`

**Technique:** Sankey Diagram (3-layer)

**Purpose:** Show how donations flow from donors through purposes to recipients, revealing the composition of aid purposes between country pairs.

**Key Features:**
- Three-layer flow: Donor → Purpose → Recipient
- Top 20 donors, top 5 purposes, top 10 recipients
- Interactive legend with toggleable filtering
- Click on node to see detailed breakdown by purpose
- Sortable detail table with donor/purpose/recipient/amount columns
- Enhanced hover and click highlighting with opacity contrast

**Implementation Details:**
- Uses d3-sankey layout with triplet-based flow aggregation
- Each donor-purpose-recipient combination creates two links (donor→purpose, purpose→recipient)
- Color schemes: d3.schemeCategory10 (donors), d3.schemeSet2 (purposes), d3.schemePastel1 (recipients)
- Dimmed opacity: 0.05, Highlighted opacity: 0.9

**Usage:**
1. Expand legend sections to toggle specific donors, purposes, or recipients
2. Click on any node to view detailed breakdown
3. Click table headers to sort by different columns
4. Hover over links to see flow details

### Visualization 3: Temporal Aid Flow Analysis

**File:** `viz3_temporal_aid_flow_analysis.html`

**Technique:** Temporal Bar Charts with Timeline

**Purpose:** Explore how donation patterns change over time (1973-2013), identifying trends, sudden changes, and persistent relationships.

**Key Features:**
- Year-by-year snapshots showing top donors, recipients, flows, and purposes
- Interactive timeline with area chart showing total aid over time
- Play/pause controls with adjustable speed
- Historical events panel with context for each year
- Click on bars to see detailed breakdowns by purpose
- Filters for specific donors, recipients, and minimum amounts

**Implementation Details:**
- Four snapshot panels: Top 5 Donors, Top 5 Recipients, Top 5 Flows, Top 5 Purposes
- Timeline uses d3.area() with year marker line
- Historical events loaded from `historical_events.csv`
- Collapsible information panel for year context

**Usage:**
1. Use play button to animate through years automatically
2. Drag timeline or use year slider for manual navigation
3. Click any bar to see detailed purpose breakdown
4. Apply filters to focus on specific countries or amounts
5. Toggle information panel to view historical context

## Running the Visualizations

### Local Server Setup

All visualizations require a local web server due to CSV loading:

```bash
# Using Python 3
python3 -m http.server 8000

# Then navigate to:
http://localhost:8000/index.html
```

### Navigation

- Start at `index.html` for the main menu
- Each visualization has a "Back to Index" button in the top-left corner
- Use browser back button for standard navigation

## Project Structure

```
GlobalAidVis/
├── index.html                              # Main navigation page
├── viz1_chord_diagram.html                 # Visualization 1
├── viz2_sankey_diagram.html                # Visualization 2
├── viz3_temporal_aid_flow_analysis.html # Visualization 3
├── aiddata-countries-only.csv              # Original dataset
├── filtered_data.csv                       # Preprocessed data
├── historical_events.csv                   # Historical context data
├── analyze_data.py                         # Data preprocessing script
└── README.md                               # This file
```

## Design Decisions

### Color Consistency
- Professional dark blue theme (#1e3a5f) for UI elements
- Consistent button and panel styling across all visualizations
- Distinct color scales for different entity types (donors, recipients, purposes)

### Interactive Features
- Hover effects with clear opacity contrast (dimmed: 0.05-0.1, highlighted: 0.9-1.0)
- Click interactions for filtering and detailed views
- Smooth transitions for temporal animations
- Responsive tooltips with formatted currency values

### Data Aggregation Strategy
- Top N filtering applied at the global level (across all years)
- Ensures consistent entity sets across temporal views
- Symmetric matrix in Chord diagram for accurate bidirectional flows
- Triplet-based aggregation in Sankey for accurate multi-hop flows

## Questions Addressed

1. **Who are the major donors and recipients?** (Viz 1)
   - Chord diagram shows top 20 donors and top 10 recipients with total amounts

2. **What is the composition of aid purposes between countries?** (Viz 2)
   - Sankey diagram reveals purpose distribution for each donor-recipient pair
   - Details panel shows whether countries use single or multiple purposes

3. **How do donation patterns change over time?** (Viz 3)
   - Temporal snapshots reveal trends and sudden changes
   - Historical events provide context for pattern shifts
   - Consistent donors and recipients are identifiable across years
