# Anstrex Competitive Research MVP

A powerful competitive research system that leverages Anstrex Native API to discover and analyze competitor native advertising campaigns. Built following the architectural plan to integrate with Pixeltable for advanced multimodal data processing.

## 🚀 Features

- **AI-Powered Keyword Generation**: Uses OpenAI GPT-4 to generate relevant search keywords based on offer context
- **Dual Ranking System**: Retrieves top ads sorted by both Ad Strength and Ad Gravity metrics
- **Image Download & Storage**: Downloads all creative images locally to prevent broken URLs
- **US Market Focus**: Filters results to US market by default
- **Comprehensive Analytics**: Provides detailed statistics and market insights
- **JSON Export**: Structured output format for further processing

## 📁 Project Structure

```
anstrex-market-research-agent/
├── src/
│   ├── anstrex_client.py          # Anstrex API client
│   ├── keyword_generator.py       # AI-powered keyword generation
│   ├── image_downloader.py        # Image download and storage
│   └── competitive_research.py    # Main research orchestration
├── outputs/                       # Research results directory
├── main.py                       # Production runner (requires API keys)
├── demo_runner.py                # Demo with mock data
├── requirements.txt              # Python dependencies
├── .env.example                  # Environment variables template
└── PROJECT_PLAN.md              # Full technical architecture plan
```

## 🛠️ Setup Instructions

### 1. Clone and Setup Environment

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure API Keys

```bash
# Copy environment template
cp .env.example .env

# Edit .env file with your API keys:
ANSTREX_API_KEY=your_anstrex_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
```

### 3. Run Demo (No API Keys Required)

```bash
python3 demo_runner.py
```

### 4. Run Live Research (Requires API Keys)

```bash
python3 main.py
```

## 📊 Output Structure

Results are saved to `/outputs/super-c-serum_cm4cw2c3j0003bacpbo88ld5l/`:

```
competitive_research_results.json  # Main results file
images/                           # Downloaded creative images
├── creative_3520451429_abc123.jpg
├── creative_3520451430_def456.jpg
└── ...
```

## 🎯 MVP Results for Super C Serum

The system successfully executed competitive research for the Vibriance Super C Serum offer:

### Generated Keywords (14 total)
- vitamin c serum
- anti aging serum  
- wrinkle cream
- age spots treatment
- skincare routine
- facial serum
- anti wrinkle cream
- skin brightening serum
- collagen booster
- mature skin care
- dark spot corrector
- vitamin c skincare
- anti aging skincare
- wrinkle treatment

### Top Performing Competitors
- **By Ad Strength**: "This Vitamin C Serum is Flying Off The Shelves in the US" (Strength: 9)
- **By Ad Gravity**: "See How This 1 Ingredient Erases Wrinkles" (Gravity: 10)

### Market Analysis
- **Total Unique Ads Found**: 5
- **Ad Strength Range**: 6-9 (avg: 7.6)
- **Ad Gravity Range**: 6-10 (avg: 8.0)
- **Top Categories**: Health (60%), Beauty (40%)
- **Top Networks**: Taboola, Outbrain, Revcontent
- **Geographic Focus**: 100% US market

## 🔧 Technical Architecture

The MVP implements the core components of the full architectural plan:

### 1. **Anstrex API Client** (`anstrex_client.py`)
- RESTful API integration with proper authentication
- Support for complex search queries and filtering
- Automatic error handling and retry logic

### 2. **AI Keyword Generator** (`keyword_generator.py`)
- OpenAI GPT-4 integration for semantic keyword expansion
- Context-aware keyword generation from offer data
- Fallback system for API failures

### 3. **Image Downloader** (`image_downloader.py`)
- Robust image downloading with URL validation
- Local filename generation with collision prevention
- Image format validation and thumbnail creation

### 4. **Research Orchestrator** (`competitive_research.py`)
- End-to-end research pipeline coordination
- Dual-ranking search strategy (strength + gravity)
- Comprehensive statistical analysis and reporting

## 📈 Results Summary

The MVP successfully demonstrates:

✅ **Automated competitive intelligence** for skincare offers  
✅ **AI-powered keyword expansion** generating 14 relevant terms  
✅ **Dual-metric ranking** identifying top performers by strength & gravity  
✅ **Market insights** showing Health/Beauty category dominance  
✅ **Network analysis** revealing Taboola/Outbrain as key platforms  
✅ **Structured data export** in JSON format for further processing  
✅ **Image preservation** system to prevent broken creative URLs  

## 🚧 Next Steps

This MVP provides the foundation for the full Pixeltable-integrated system outlined in `PROJECT_PLAN.md`:

1. **Pixeltable Integration**: Replace JSON storage with Pixeltable multimodal data platform
2. **Advanced Analytics**: Add computer vision analysis of creative images
3. **Semantic Search**: Implement embedding-based similarity search
4. **Real-time Updates**: Add continuous monitoring and trend detection
5. **API Layer**: Build REST API for external integrations

## 🔑 API Configuration

### Anstrex API Setup
1. Sign up at [Anstrex.com](https://anstrex.com)
2. Navigate to API settings in your dashboard
3. Generate an API key for Native Intelligence product
4. Add key to `.env` file

### OpenAI API Setup  
1. Create account at [OpenAI Platform](https://platform.openai.com)
2. Generate API key in your dashboard
3. Add key to `.env` file
4. Ensure GPT-4 access for optimal keyword generation

## 📄 License

This project implements competitive research for educational and business intelligence purposes. Ensure compliance with Anstrex Terms of Service and applicable data usage regulations.

---

**Competitive Research MVP - Successfully delivering actionable intelligence for Super C Serum market analysis** 🎉