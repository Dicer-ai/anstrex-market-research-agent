# Pixeltable Integration for Anstrex Market Research Agent

This document describes the Pixeltable integration that has been added to the Anstrex market research agent, providing declarative multimodal AI data infrastructure for competitive research data.

## Overview

The integration adds powerful multimodal data storage and AI analysis capabilities using Pixeltable's unique approach that unifies storage, transformation, indexing, and orchestration in a single Python SDK.

## Key Features

### 🎯 Declarative Data Model
- **Tables as multimodal containers**: Native support for images, metadata, and structured data
- **Computed columns**: Automatic AI analysis using GPT-4o vision model
- **Dependency tracking**: Automatic incremental computation when data changes
- **Versioning and lineage**: Built-in data provenance and version control

### 🧠 AI-Powered Analysis
- **Freeform descriptions**: Detailed natural language descriptions of ad images
- **Forensic analysis**: Comprehensive structured analysis of visual elements
- **People detection**: Automatic detection of people in advertisements
- **Color analysis**: Dominant color extraction from images
- **Semantic search**: Vector-based similarity search using embeddings

### 💾 Data Architecture

#### Tables Created
1. **`research_sessions`** - Track research workflows
2. **`offers`** - Store offer/product information  
3. **`ads`** - Main table with multimodal ad data and computed columns

#### Computed Columns (Auto-Generated)
- `image_description` - Detailed freeform image description
- `forensic_analysis` - Structured forensic analysis of visual elements
- `has_people` - Boolean detection of people in images
- `dominant_colors` - Extracted dominant colors

#### Embedding Indexes
- `description_embedding_idx` - Semantic search on descriptions
- `forensic_embedding_idx` - Semantic search on forensic analysis

## Installation

1. **Install dependencies**:
```bash
pip install -r requirements.txt
```

2. **Set environment variables**:
```bash
export ANSTREX_API_KEY=your_anstrex_api_key
export OPENAI_API_KEY=your_openai_api_key  # Required for AI analysis
```

## Usage

### Basic Usage (Existing Workflow Enhanced)

The integration is designed for backward compatibility. Your existing code will work exactly the same, but now also stores data in Pixeltable:

```python
from src.competitive_research import CompetitiveResearcher

# Initialize with Pixeltable support (enabled by default)
researcher = CompetitiveResearcher(
    anstrex_api_key="your_api_key",
    openai_api_key="your_openai_key",
    use_pixeltable=True  # Default: True
)

# Run research - data is automatically stored in Pixeltable
result = researcher.research_offer(
    offer_data=your_offer_data,
    max_keywords=10,
    max_ads_per_sort=10
)

# Check if data was stored in Pixeltable
print(f"Stored in Pixeltable: {result.pixeltable_stored}")
```

### Querying Stored Data

Once data is stored, you can leverage Pixeltable's powerful query capabilities:

```python
# Get database statistics
stats = researcher.get_database_stats()
print(f"Total ads: {stats['total_ads']}")

# Semantic search by description
matches = researcher.search_ads_by_description(
    "supplement bottle with vitamins", 
    limit=10
)

# Get top performing ads
top_ads = researcher.get_top_performing_ads('ad_strength', limit=20)

# Find ads with people
people_ads = researcher.get_ads_with_people(limit=50)

# Get recent research sessions
sessions = researcher.get_recent_research_sessions(limit=10)

# Get all ads for a specific offer
offer_ads = researcher.get_ads_for_offer("offer_123", limit=100)
```

### Direct Database Access

For advanced usage, access the Pixeltable database directly:

```python
from src.pixeltable_integration import PixeltableResearchDatabase

# Direct database access
db = PixeltableResearchDatabase("anstrex_research")

# Direct table queries (Pixeltable syntax)
recent_ads = list(db.ads.order_by(db.ads.collection_date, asc=False).limit(10))

# Complex queries with filters
high_performing = list(
    db.ads.where(db.ads.ad_strength > 80)
    .where(db.ads.has_people.like('%Yes%'))
    .order_by(db.ads.gravity, asc=False)
)
```

## AI Analysis Prompts

The integration uses two specialized prompts for image analysis:

### 1. Freeform Description
- **Purpose**: Natural language description of advertisement
- **Output**: Detailed, factual description without interpretations
- **Use case**: General understanding, semantic search

### 2. Forensic Analysis  
- **Purpose**: Comprehensive structured analysis
- **Output**: Detailed inventory of visual elements, text extraction, positioning
- **Use case**: Detailed competitive analysis, specific element detection

## Testing

Run the test scripts to verify the integration:

```bash
# Basic integration test
python3 test_pixeltable_integration.py

# Interactive demo
python3 pixeltable_demo.py
```

## Configuration Options

### CompetitiveResearcher Parameters

```python
researcher = CompetitiveResearcher(
    anstrex_api_key="required",
    openai_api_key="required_for_ai_analysis", 
    use_pixeltable=True,  # Enable/disable Pixeltable
    pixeltable_db_name="anstrex_research",  # Database name
    output_base_dir="./outputs"  # JSON export location
)
```

### PixeltableResearchDatabase Parameters

```python
db = PixeltableResearchDatabase(
    db_name="anstrex_research",  # Database name
    openai_api_key="your_key"    # Required for computed columns
)
```

## Benefits

### 🚀 Performance
- **Incremental processing**: Only new data triggers AI analysis
- **Efficient storage**: Native multimodal data types
- **Optimized queries**: Embedding indexes for fast similarity search

### 🔍 Analytics Capabilities  
- **Semantic search**: Find similar ads by visual content
- **Cross-modal queries**: Combine metadata filters with visual similarity
- **Trend analysis**: Track visual and performance patterns over time
- **Automated insights**: AI-generated descriptions and analysis

### 🛠 Developer Experience
- **Declarative approach**: Define what you want, not how to get it
- **Automatic dependencies**: Computed columns update incrementally  
- **Version control**: Built-in data lineage and versioning
- **Backward compatible**: Existing JSON workflow preserved

## Schema Details

### Ads Table Schema
```python
{
    # Core identifiers
    'creative_id': pxt.String,
    'session_id': pxt.String,  
    'offer_id': pxt.String,
    
    # Metadata
    'creative_title': pxt.String,
    'category': pxt.String,
    'landing_page_domain': pxt.String,
    'landing_page_url': pxt.String,
    
    # Performance metrics
    'ad_strength': pxt.Float,
    'gravity': pxt.Float,
    
    # Targeting data
    'geo': pxt.Json,
    'ad_networks': pxt.Json,
    'devices': pxt.Json,
    'languages': pxt.Json,
    
    # Temporal data
    'first_seen': pxt.Timestamp,
    'last_seen': pxt.Timestamp,
    'collection_date': pxt.Timestamp,
    
    # Multimodal content
    'image_file': pxt.Image,  # Native image type
    'original_image_url': pxt.String,
    
    # Raw data
    'raw_ad_data': pxt.Json,
    'collection_metadata': pxt.Json,
    
    # Computed columns (auto-generated)
    'image_description': String,     # AI-generated
    'forensic_analysis': String,     # AI-generated  
    'has_people': String,           # AI-generated
    'dominant_colors': String       # AI-generated
}
```

## Error Handling

The integration includes comprehensive error handling:

- **Database initialization failures**: Falls back to JSON-only mode
- **OpenAI API errors**: Continues without computed columns
- **Image processing errors**: Stores metadata without image analysis
- **Network issues**: Graceful degradation with logging

## Migration from JSON-Only

No migration is required! The integration:

1. **Preserves existing workflow**: JSON files still created
2. **Adds Pixeltable storage**: Data stored in both formats
3. **Backward compatible**: Existing code works unchanged
4. **Opt-in computed columns**: Requires OpenAI API key

## Next Steps

1. **Install dependencies**: `pip install -r requirements.txt`
2. **Set API keys**: Configure environment variables
3. **Run tests**: Execute test scripts to verify setup
4. **Try the demo**: Run `python3 pixeltable_demo.py`
5. **Integrate**: Use existing research workflows - data automatically stored!

## Support

For issues or questions:
- Check the test scripts for working examples
- Review error logs for configuration issues  
- Ensure all dependencies are installed
- Verify API keys are set correctly

The Pixeltable integration transforms the Anstrex market research agent into a powerful multimodal AI platform while preserving all existing functionality.