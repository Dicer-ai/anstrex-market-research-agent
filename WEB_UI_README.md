# 🎯 Anstrex Competitive Research Web UI

## 🚀 Quick Start

The web UI is now running at: **http://localhost:8501**

## 📊 Features

### 1. **Overview Dashboard**
- Total ads count and performance metrics
- Interactive scatter plot (Ad Strength vs Gravity)
- Category distribution pie chart
- Top landing domains analysis

### 2. **Top Performers Tab**
- Sort by Ad Strength, Gravity, or Combined Score
- Expandable cards with full ad details
- Image previews when available
- Performance metrics for each ad

### 3. **Analytics Tab**
- Category performance statistics
- Correlation analysis between metrics
- Ad strength distribution histogram
- Detailed performance breakdowns

### 4. **Search Tab**
- Full-text search in creative titles
- Advanced search with filters:
  - Minimum Ad Strength
  - Minimum Gravity
  - Category filtering
  - Domain filtering

### 5. **Image Gallery**
- Visual grid of all ad creatives
- Adjustable images per row (1-5)
- Sort by strength, gravity, or random
- Quick performance metrics under each image

## 🔧 Configuration

### Using GPT-5 (When Available)

Currently configured for GPT-4o (latest available). To update when GPT-5 releases:

1. Edit `add_computed_columns.py`:
```python
# Change this line:
VISION_MODEL = "gpt-4o"
# To:
VISION_MODEL = "gpt-5"
```

2. Run the script to add vision analysis:
```bash
python add_computed_columns.py
```

**Note:** GPT-5 is not yet available. The system will use GPT-4o until GPT-5 is released.

## 💾 Data Management

### View Data in Terminal
```bash
python view_pixeltable_data.py
```

### Load New Research Data
```bash
python main.py
```

### Export to CSV
```python
import pixeltable as pxt
pxt.init()
ads = pxt.get_table('competitive_research.ads')
df = ads.to_pandas()
df.to_csv('competitive_ads.csv')
```

## 🎨 Filters Available

- **Ad Strength Range:** Slider to filter by performance
- **Gravity Range:** Slider to filter by gravity score
- **Categories:** Multi-select for category filtering
- **Domains:** Multi-select for landing page domains

## 📈 Metrics Explained

- **Ad Strength:** Overall performance metric (higher is better)
- **Gravity:** Trending/viral metric (higher = more viral)
- **Combined Score:** 70% strength + 30% gravity weighted score

## 🛠️ Troubleshooting

### If web UI doesn't load:
1. Check if port 8501 is available
2. Restart with: `streamlit run web_ui.py`

### If images don't display:
1. Verify image paths in database
2. Check if image files exist in the outputs directory

### To stop the web server:
Press `Ctrl+C` in the terminal

## 🔍 Database Queries

Access Pixeltable directly:
```python
import pixeltable as pxt
pxt.init()

# Get table
ads = pxt.get_table('competitive_research.ads')

# Show all columns
print(ads.column_names())

# Query examples
top_ads = ads.where(ads.ad_strength > 10000).collect()
skin_ads = ads.where(ads.creative_title.contains('skin')).collect()
```

## 📊 Current Data Status

- **Total Ads:** 54
- **Date Range:** Latest collection from 2025-08-11
- **Top Performer:** "Costco Shoppers Confirm: This Wrinkle Cream" (Strength: 28,939)

## 🚀 Next Steps

1. **Add Vision Analysis:** Run `python add_computed_columns.py` with OpenAI API key
2. **Collect More Data:** Run `python main.py` with different keywords
3. **Export Reports:** Use the web UI to filter and export specific segments

---

**Access the Web UI:** http://localhost:8501