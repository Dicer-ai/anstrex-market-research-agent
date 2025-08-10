# Anstrex Native API Multimodal Context Engine Integration Project Plan

## Executive Summary

This project aims to integrate the Anstrex Native API into a multimodal competitive research context engine using Pixeltable as the unified data infrastructure. The system will automatically retrieve, store, and analyze native advertising data including both text and visual content based on offer context input. The system accepts natural language descriptions of offers (e.g., "anti-aging skin care cream"), generates relevant keyword queries, downloads and stores creative images locally, and retrieves top-performing native ads sorted by ad strength and gravity metrics.

**Key Objectives:**
- Build automated multimodal competitive intelligence pipeline using Pixeltable
- Enable real-time native ad discovery with visual content analysis
- Download and store creative images locally to prevent broken URL links
- Provide AI-powered semantic search across text and visual content
- Create declarative data pipelines for incremental processing
- Implement embedding indexes for similarity search and analytics

**Expected Impact:**
- Reduce manual competitive research time by 90% with multimodal analysis
- Provide comprehensive data-driven insights combining text and visual intelligence
- Enable rapid market opportunity identification through semantic search
- Support strategic decision-making with multimodal competitive intelligence
- Eliminate broken image links through local storage and version management

## Technical Architecture

### System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│           Pixeltable Multimodal Context Engine Architecture     │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌─────────────────┐    ┌─────────────────┐    ┌──────────────┐ │
│  │   Input Layer   │    │  Processing     │    │   Output     │ │
│  │                 │    │     Layer       │    │    Layer     │ │
│  │ • Context Input │───▶│ • AI Keyword    │───▶│ • Multimodal │ │
│  │ • Validation    │    │   Generation    │    │   Results    │ │
│  │ • Normalization │    │ • Image Download│    │ • Similarity │ │
│  └─────────────────┘    │ • Computed Cols │    │   Search     │ │
│                         └─────────────────┘    └──────────────┘ │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────────┐ │
│  │                 Pixeltable Data Layer                       │ │
│  │                                                             │ │
│  │ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────┐ │ │
│  │ │ Multimodal  │ │  Computed   │ │ Embedding   │ │   API   │ │ │
│  │ │   Tables    │ │  Columns    │ │   Indexes   │ │ Gateway │ │ │
│  │ │ (Text+Image)│ │ (AI Models) │ │ (Search)    │ │         │ │ │
│  │ └─────────────┘ └─────────────┘ └─────────────┘ └─────────┘ │ │
│  └─────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

### Core Components

#### 1. Pixeltable Data Infrastructure (`pixeltable_manager.py`)
- **Purpose**: Unified multimodal data store and processing engine
- **Responsibilities**:
  - Table schema definition and management
  - Computed column orchestration for AI processing
  - Embedding index creation and management
  - Automatic dependency tracking and incremental updates
- **Key Features**:
  - Native multimodal data types (pxt.Image, pxt.Document)
  - Declarative computed columns for AI transformations
  - Built-in versioning and lineage tracking
  - Automatic caching and optimization

#### 2. Anstrex API Client (`anstrex_client.py`)
- **Purpose**: Interface with Anstrex Native API and ingest data into Pixeltable
- **Responsibilities**:
  - Authentication and rate-limited API calls
  - Response parsing and data validation
  - Creative image URL downloading
  - Pixeltable table insertion and updates
- **Key Features**:
  - Async HTTP client for concurrent requests
  - Image download and local storage pipeline
  - Pixeltable integration for seamless data ingestion
  - Request logging and monitoring

#### 3. AI-Powered Keyword Engine (`keyword_engine.py`)
- **Purpose**: Generate keywords using Pixeltable computed columns
- **Responsibilities**:
  - Context analysis through AI models
  - Semantic keyword expansion stored as computed columns
  - Relevance scoring with automatic updates
  - Industry-specific terminology mapping
- **Pixeltable Integration**:
  - Keywords stored as computed columns with dependency tracking
  - OpenAI integration through Pixeltable functions
  - Automatic keyword regeneration on context changes
  - Embedding generation for semantic similarity

#### 4. Multimodal Analysis Pipeline (`multimodal_processor.py`)
- **Purpose**: AI-powered analysis of text and visual content
- **Responsibilities**:
  - Creative image analysis and metadata extraction
  - Visual similarity detection using embeddings
  - Cross-modal content analysis and insights
  - Performance trend analysis across modalities
- **Pixeltable Features**:
  - Image analysis through computed columns
  - Vision model integration (GPT-4V, CLIP)
  - Automatic metadata extraction from images
  - Cross-modal embedding indexes for search

#### 5. Search and Analytics Engine (`search_engine.py`)
- **Purpose**: Semantic search and analytics across multimodal data
- **Responsibilities**:
  - Embedding-based similarity search
  - Hybrid search combining text and visual features
  - Performance analytics and trend analysis
  - Context-aware result ranking
- **Pixeltable Capabilities**:
  - Multiple embedding indexes for different modalities
  - Efficient similarity search with metadata filtering
  - Computed analytics columns for real-time insights
  - Version-aware historical analysis

### Pixeltable Schema Design

```python
import pixeltable as pxt
from pixeltable import functions as pxtf

# Create main directory for the project
pxt.create_dir('anstrex_research')

# 1. Context Input Table - User queries and processing state
contexts_table = pxt.create_table(
    'anstrex_research.contexts',
    {
        'context_id': pxt.String,           # Unique context identifier
        'description': pxt.String,          # Original context description
        'created_at': pxt.Timestamp,        # When context was created
        'processed_at': pxt.Timestamp,      # When processing completed
        'status': pxt.String,               # 'pending', 'processing', 'completed', 'failed'
        'geo_preference': pxt.Json,         # Geographic targeting preferences
        'sort_preferences': pxt.Json,       # Sorting preferences (strength, gravity)
        'metadata': pxt.Json                # Additional processing metadata
    }
)

# Add computed columns for AI-powered keyword generation
contexts_table.add_column(
    generated_keywords=pxtf.openai.chat_completions(
        model='gpt-4-turbo',
        messages=[{
            'role': 'system',
            'content': """Generate 15-20 relevant keywords for competitive research based on the given context. 
                         Focus on marketing terms, product categories, and related search phrases.
                         Return as JSON array of strings."""
        }, {
            'role': 'user', 
            'content': contexts_table.description
        }],
        response_format={'type': 'json_object'}
    )
)

# Add keyword embeddings for semantic search
contexts_table.add_column(
    keyword_embeddings=pxtf.openai.embeddings(
        model='text-embedding-3-large',
        input=contexts_table.generated_keywords
    )
)

# 2. Ad Creatives Table - Core multimodal data with local image storage
creatives_table = pxt.create_table(
    'anstrex_research.ad_creatives',
    {
        'creative_id': pxt.Int,                    # Anstrex creative ID
        'creative_title': pxt.String,             # Ad title text
        'translate_creative_title': pxt.String,   # Translated title if applicable
        'lp_domain': pxt.String,                  # Landing page domain
        'landing_page_url': pxt.String,           # Full landing page URL
        'ad_strength': pxt.Int,                   # Anstrex ad strength score
        'gravity': pxt.Int,                       # Anstrex gravity score
        'geo': pxt.Json,                          # Geographic targeting
        'ad_network': pxt.Json,                   # Ad networks where seen
        'category': pxt.String,                   # Ad category
        'creative_first_seen': pxt.Timestamp,     # First seen timestamp
        'creative_last_seen': pxt.Timestamp,      # Last seen timestamp
        'creative_image_url': pxt.String,         # Original image URL from Anstrex
        'creative_image': pxt.Image,              # Downloaded and stored image
        'raw_data': pxt.Json,                     # Complete API response
        'created_at': pxt.Timestamp,              # When record was created
        'context_id': pxt.String                  # Reference to originating context
    }
)

# Add computed columns for AI-powered analysis
# Text embedding for semantic search of titles
creatives_table.add_column(
    title_embedding=pxtf.openai.embeddings(
        model='text-embedding-3-large',
        input=creatives_table.creative_title
    )
)

# Visual analysis using GPT-4V
creatives_table.add_column(
    visual_analysis=pxtf.openai.chat_completions(
        model='gpt-4-turbo',
        messages=[{
            'role': 'system',
            'content': """Analyze this advertising creative image. Describe:
                         1. Visual elements (colors, layout, text overlay)
                         2. Target demographic signals
                         3. Marketing psychology tactics used
                         4. Product/service category indicators
                         Return as structured JSON."""
        }, {
            'role': 'user',
            'content': [{'type': 'image_url', 'image_url': {'url': creatives_table.creative_image}}]
        }],
        response_format={'type': 'json_object'}
    )
)

# Image embedding using CLIP for visual similarity search
creatives_table.add_column(
    image_embedding=pxtf.clip.embed_image(creatives_table.creative_image)
)

# Performance score computed from multiple factors
creatives_table.add_column(
    performance_score=pxt.expr(
        (creatives_table.ad_strength * 0.4 + creatives_table.gravity * 0.6)
    )
)

# 3. Search Results View - Links contexts to discovered creatives
search_results_view = pxt.create_view(
    'anstrex_research.search_results',
    base=creatives_table,
    filter=creatives_table.context_id.is_not_null()
)

# Add computed ranking based on context relevance
search_results_view.add_column(
    context_relevance=pxtf.cosine_similarity(
        search_results_view.title_embedding,
        # Join with contexts table to get context embedding
        contexts_table.select(contexts_table.keyword_embeddings)
        .where(contexts_table.context_id == search_results_view.context_id)
    )
)

# 4. Analytics Table - Computed analytics and insights
analytics_table = pxt.create_table(
    'anstrex_research.analytics',
    {
        'analysis_id': pxt.String,          # Unique analysis identifier
        'context_id': pxt.String,           # Associated context
        'analysis_type': pxt.String,        # Type of analysis performed
        'results': pxt.Json,                # Analysis results
        'created_at': pxt.Timestamp         # When analysis was performed
    }
)

# Create embedding indexes for efficient similarity search
# Text-based similarity search index
pxt.create_index(
    'anstrex_research.title_similarity_idx',
    table=creatives_table,
    col=creatives_table.title_embedding,
    metric='cosine'
)

# Image-based similarity search index  
pxt.create_index(
    'anstrex_research.image_similarity_idx', 
    table=creatives_table,
    col=creatives_table.image_embedding,
    metric='cosine'
)

# Context keyword search index
pxt.create_index(
    'anstrex_research.context_keyword_idx',
    table=contexts_table, 
    col=contexts_table.keyword_embeddings,
    metric='cosine'
)

# Hybrid multimodal search index (combines text + image)
creatives_table.add_column(
    hybrid_embedding=pxt.expr(
        pxtf.normalize(creatives_table.title_embedding) * 0.6 + 
        pxtf.normalize(creatives_table.image_embedding) * 0.4
    )
)

pxt.create_index(
    'anstrex_research.hybrid_search_idx',
    table=creatives_table,
    col=creatives_table.hybrid_embedding,
    metric='cosine'
)
```

## Implementation Roadmap

### Phase 1: Pixeltable Foundation & Multimodal Infrastructure (Weeks 1-2)
**Goal**: Establish Pixeltable-based multimodal data infrastructure and basic API integration

#### Sprint 1.1: Project Structure & Pixeltable Setup
- [ ] Set up Python virtual environment with Pixeltable and dependencies
- [ ] Configure development, testing, and production environments
- [ ] Implement Pixeltable client setup and configuration
- [ ] Set up code quality tools (black, flake8, mypy, pre-commit)
- [ ] Create Docker containerization with Pixeltable support
- [ ] Configure CI/CD pipeline with GitHub Actions

**Deliverables**:
- Fully configured development environment with Pixeltable
- Docker compose setup for local development
- CI/CD pipeline with automated testing
- Code quality gates and standards

#### Sprint 1.2: Pixeltable Schema & Multimodal Data Models
- [ ] Design and implement Pixeltable table schemas
- [ ] Create contexts, creatives, and analytics tables
- [ ] Set up computed columns for AI-powered processing
- [ ] Configure embedding indexes for similarity search
- [ ] Implement image download and storage pipeline
- [ ] Create basic data ingestion patterns

**Deliverables**:
- Production-ready Pixeltable schema with multimodal support
- Computed columns for AI processing (keywords, embeddings, analysis)
- Embedding indexes for efficient similarity search
- Image download and local storage system

### Phase 2: API Integration & Multimodal Processing (Weeks 3-4)
**Goal**: Build Anstrex API client with Pixeltable integration and multimodal AI processing

#### Sprint 2.1: Anstrex API Client with Pixeltable Integration
- [ ] Implement async HTTP client with httpx for API calls
- [ ] Create Anstrex API response parsing and validation
- [ ] Build image download pipeline from creative URLs
- [ ] Integrate with Pixeltable for seamless data ingestion
- [ ] Implement rate limiting and retry mechanisms
- [ ] Add Pixeltable bulk insert optimization for large datasets
- [ ] Create monitoring and logging for API operations

**Deliverables**:
- Production-ready API client with Pixeltable integration
- Image download and local storage pipeline
- Optimized bulk data ingestion into Pixeltable
- Rate limiting and error handling

#### Sprint 2.2: AI-Powered Computed Columns
- [ ] Implement OpenAI integration for keyword generation computed columns
- [ ] Create visual analysis computed columns using GPT-4V
- [ ] Set up embedding generation for text and images
- [ ] Configure CLIP embeddings for visual similarity
- [ ] Implement performance scoring computed columns
- [ ] Add context relevance scoring algorithms
- [ ] Create incremental update mechanisms for computed columns

**Deliverables**:
- AI-powered computed columns for automated analysis
- Multimodal embedding generation (text + images)
- Performance and relevance scoring systems
- Incremental processing optimization

### Phase 3: Semantic Search & Analytics Pipeline (Weeks 5-6)
**Goal**: Build end-to-end semantic search and multimodal analytics capabilities

#### Sprint 3.1: Multimodal Search Implementation
- [ ] Create embedding-based similarity search functions
- [ ] Implement hybrid search (text + visual + metadata)
- [ ] Build context-aware result ranking algorithms
- [ ] Add cross-modal similarity detection
- [ ] Create search result aggregation and filtering
- [ ] Implement semantic query expansion using Pixeltable views
- [ ] Add comprehensive search result analytics

**Deliverables**:
- Multimodal semantic search system
- Hybrid search combining text, visual, and metadata
- Context-aware ranking and relevance scoring
- Cross-modal similarity detection

#### Sprint 3.2: Performance Optimization & Analytics
- [ ] Optimize Pixeltable queries and index usage
- [ ] Implement computed analytics columns for insights
- [ ] Create performance monitoring and metrics
- [ ] Add trending analysis across time periods
- [ ] Implement competitive positioning analytics
- [ ] Create automated insight generation
- [ ] Add version-aware historical comparisons

**Deliverables**:
- Optimized Pixeltable performance with efficient indexes
- Real-time analytics and insights generation
- Performance monitoring and optimization
- Historical trend analysis capabilities

### Phase 4: Advanced Features & API (Weeks 7-8)
**Goal**: Build user interface and advanced analytical features

#### Sprint 4.1: REST API Development
- [ ] Create FastAPI application structure
- [ ] Implement authentication and authorization
- [ ] Build RESTful endpoints for all operations
- [ ] Add input validation with Pydantic models
- [ ] Implement async request handling
- [ ] Create comprehensive API documentation
- [ ] Add rate limiting and security measures

**API Endpoints**:
```
POST /api/v1/context/analyze
GET  /api/v1/context/{id}/status
GET  /api/v1/context/{id}/results
GET  /api/v1/analytics/summary
GET  /api/v1/health
```

**Deliverables**:
- Production-ready REST API
- Authentication and security
- Comprehensive documentation
- Performance monitoring

#### Sprint 4.2: Analytics & Reporting
- [ ] Create ad performance analytics
- [ ] Implement trend analysis algorithms
- [ ] Build competitive positioning insights
- [ ] Add market opportunity detection
- [ ] Create automated reporting system
- [ ] Implement data export functionality
- [ ] Add visualization data endpoints

**Deliverables**:
- Analytics and insights engine
- Automated reporting system
- Data export capabilities
- Visualization support

## Technology Stack

### Core Technologies

#### Multimodal Data Infrastructure
**Pixeltable** - Primary data platform for:
- Unified multimodal data storage (text, images, embeddings)
- Declarative computed columns for AI processing
- Built-in versioning and lineage tracking
- Native embedding indexes for similarity search
- Automatic dependency tracking and incremental updates
- Integrated caching and optimization

#### Backend Framework
**FastAPI** - API layer for:
- High performance async capabilities
- Automatic API documentation generation
- Native Pydantic integration for data validation
- Modern Python type hints support
- Built-in dependency injection
- Pixeltable integration support

#### AI/ML Integration
**OpenAI GPT-4 Turbo** - Multimodal AI processing for:
- Context-based keyword generation through computed columns
- Visual analysis of creative images using GPT-4V
- Text embedding generation for semantic search
- Industry-specific terminology expansion
- Contextual relevance scoring

**OpenAI CLIP** - Visual similarity for:
- Image embedding generation
- Cross-modal search capabilities
- Visual similarity detection
- Multimodal content understanding

#### HTTP Client
**httpx** - Async HTTP client for:
- Concurrent Anstrex API requests
- Image download from creative URLs
- HTTP/2 support for improved performance
- Comprehensive timeout and retry configuration
- Built-in connection pooling

### Infrastructure Components

#### Containerization
**Docker & Docker Compose** - For:
- Consistent development and production environments
- Pixeltable containerized deployment
- Simplified dependency management
- Environment isolation and scaling

#### Image Storage
**Local File System with Pixeltable** - For:
- Creative image storage and management
- Automatic image format handling and optimization
- Version tracking for image updates
- Efficient storage with deduplication

#### Monitoring & Observability
**Structured Logging** with:
- JSON-formatted logs for machine parsing
- Pixeltable query performance tracking
- AI model execution monitoring
- Error tracking and alerting
- Computed column execution metrics

### Development Tools

#### Code Quality
- **Black**: Automatic code formatting
- **flake8**: Style guide enforcement
- **mypy**: Static type checking
- **pre-commit**: Git hooks for quality gates
- **pytest**: Comprehensive testing framework

#### Documentation
- **Sphinx**: API and code documentation
- **FastAPI OpenAPI**: Automatic API documentation
- **Markdown**: Project documentation

## File Structure

```
anstrex-market-research-agent/
├── README.md
├── PROJECT_PLAN.md
├── requirements/
│   ├── base.txt              # Core dependencies with Pixeltable
│   ├── dev.txt               # Development dependencies
│   └── prod.txt              # Production dependencies
├── docker/
│   ├── Dockerfile
│   ├── docker-compose.yml
│   └── docker-compose.prod.yml
├── src/
│   ├── __init__.py
│   ├── main.py               # FastAPI application entry point
│   ├── config/
│   │   ├── __init__.py
│   │   ├── settings.py       # Environment configuration
│   │   └── pixeltable.py     # Pixeltable client setup
│   ├── pixeltable/
│   │   ├── __init__.py
│   │   ├── schema.py         # Pixeltable table definitions
│   │   ├── computed_columns.py  # AI-powered computed columns
│   │   ├── indexes.py        # Embedding indexes setup
│   │   └── views.py          # Pixeltable views and analytics
│   ├── models/
│   │   ├── __init__.py
│   │   ├── context.py        # Context Pydantic models
│   │   ├── creative.py       # Ad creative Pydantic models
│   │   ├── search.py         # Search request/response models
│   │   └── analytics.py      # Analytics Pydantic models
│   ├── api/
│   │   ├── __init__.py
│   │   ├── v1/
│   │   │   ├── __init__.py
│   │   │   ├── context.py    # Context endpoints
│   │   │   ├── search.py     # Multimodal search endpoints
│   │   │   ├── analytics.py  # Analytics endpoints
│   │   │   └── health.py     # Health check endpoints
│   │   └── dependencies.py   # FastAPI dependencies
│   ├── services/
│   │   ├── __init__.py
│   │   ├── anstrex_client.py      # Anstrex API client with Pixeltable
│   │   ├── image_downloader.py    # Creative image download service
│   │   ├── multimodal_processor.py # AI-powered multimodal analysis
│   │   ├── search_engine.py       # Semantic search service
│   │   └── analytics_engine.py    # Analytics and insights service
│   ├── repositories/
│   │   ├── __init__.py
│   │   ├── pixeltable_repo.py     # Pixeltable data operations
│   │   ├── context_repo.py        # Context table operations
│   │   ├── creative_repo.py       # Creative table operations
│   │   └── analytics_repo.py      # Analytics operations
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── context.py        # Context API schemas
│   │   ├── creative.py       # Creative API schemas
│   │   ├── search.py         # Search API schemas
│   │   └── analytics.py      # Analytics API schemas
│   └── utils/
│       ├── __init__.py
│       ├── logging.py        # Logging configuration
│       ├── image_utils.py    # Image processing utilities
│       ├── embedding_utils.py # Embedding processing utilities
│       └── exceptions.py     # Custom exception classes
├── pixeltable_data/          # Local Pixeltable data directory
│   ├── tables/               # Pixeltable table storage
│   ├── images/               # Downloaded creative images
│   └── indexes/              # Embedding indexes
├── tests/
│   ├── __init__.py
│   ├── conftest.py           # pytest configuration
│   ├── unit/
│   │   ├── test_anstrex_client.py
│   │   ├── test_multimodal_processor.py
│   │   ├── test_search_engine.py
│   │   └── test_pixeltable_repo.py
│   ├── integration/
│   │   ├── test_api_endpoints.py
│   │   ├── test_pixeltable_integration.py
│   │   └── test_end_to_end.py
│   └── fixtures/
│       ├── sample_contexts.json
│       ├── sample_responses.json
│       └── sample_images/
├── scripts/
│   ├── setup_dev.sh          # Development environment setup
│   ├── setup_pixeltable.py   # Pixeltable schema initialization
│   ├── run_tests.sh          # Test execution script
│   └── deploy.sh             # Deployment script
├── docs/
│   ├── api_reference.md      # API documentation
│   ├── pixeltable_schema.md  # Pixeltable schema documentation
│   ├── deployment_guide.md   # Deployment instructions
│   └── troubleshooting.md    # Common issues and solutions
└── .github/
    └── workflows/
        ├── ci.yml            # Continuous integration
        └── deploy.yml        # Deployment workflow
```

## Key Components Detailed Design

### 1. Pixeltable Data Manager (`pixeltable_manager.py`)

```python
import pixeltable as pxt
from pixeltable import functions as pxtf
from typing import List, Dict, Optional

class PixeltableManager:
    """
    Manages Pixeltable schema, computed columns, and multimodal data operations
    for the Anstrex competitive research system.
    """
    
    def __init__(self, data_dir: str = "./pixeltable_data"):
        self.client = pxt.Client(data_dir)
        self.contexts_table = None
        self.creatives_table = None
        self.analytics_table = None
        
    async def initialize_schema(self):
        """
        Initialize Pixeltable directory, tables, computed columns, and indexes.
        """
        # Create directory and tables
        pxt.create_dir('anstrex_research')
        self.contexts_table = self._create_contexts_table()
        self.creatives_table = self._create_creatives_table()
        self.analytics_table = self._create_analytics_table()
        
        # Set up computed columns
        self._setup_computed_columns()
        
        # Create embedding indexes
        self._create_embedding_indexes()
        
    def _create_contexts_table(self):
        """Create contexts table with AI-powered computed columns."""
        return pxt.create_table(
            'anstrex_research.contexts',
            {
                'context_id': pxt.String,
                'description': pxt.String,
                'created_at': pxt.Timestamp,
                'status': pxt.String,
                'geo_preference': pxt.Json,
                'metadata': pxt.Json
            }
        )
    
    def _create_creatives_table(self):
        """Create ad creatives table with multimodal data support."""
        return pxt.create_table(
            'anstrex_research.ad_creatives',
            {
                'creative_id': pxt.Int,
                'creative_title': pxt.String,
                'creative_image': pxt.Image,  # Downloaded and stored locally
                'creative_image_url': pxt.String,  # Original URL
                'ad_strength': pxt.Int,
                'gravity': pxt.Int,
                'landing_page_url': pxt.String,
                'geo': pxt.Json,
                'context_id': pxt.String,
                'raw_data': pxt.Json,
                'created_at': pxt.Timestamp
            }
        )
    
    async def insert_context(self, context_data: Dict) -> str:
        """Insert new context and trigger AI processing via computed columns."""
        context_id = str(uuid.uuid4())
        self.contexts_table.insert([{
            'context_id': context_id,
            'description': context_data['description'],
            'created_at': datetime.utcnow(),
            'status': 'processing',
            'geo_preference': context_data.get('geo_preference', ['US']),
            'metadata': context_data.get('metadata', {})
        }])
        return context_id
        
    async def insert_creatives_batch(
        self, 
        creatives_data: List[Dict],
        context_id: str
    ) -> None:
        """Batch insert creatives with automatic image download and AI processing."""
        processed_data = []
        for creative in creatives_data:
            # Download image and convert to Pixeltable Image type
            image_data = await self._download_image(creative['creative_image_url'])
            
            processed_data.append({
                'creative_id': creative['creative_id'],
                'creative_title': creative['creative_title'],
                'creative_image': pxt.Image.from_bytes(image_data),
                'creative_image_url': creative['creative_image_url'],
                'ad_strength': creative['ad_strength'],
                'gravity': creative['gravity'],
                'context_id': context_id,
                'raw_data': creative,
                'created_at': datetime.utcnow()
            })
            
        self.creatives_table.insert(processed_data)
```

### 2. Multimodal Search Engine (`search_engine.py`)

```python
class MultimodalSearchEngine:
    """
    Semantic search engine leveraging Pixeltable's embedding indexes
    for text, visual, and hybrid multimodal search.
    """
    
    def __init__(self, pixeltable_manager: PixeltableManager):
        self.pxt_manager = pixeltable_manager
        self.creatives_table = pixeltable_manager.creatives_table
        self.contexts_table = pixeltable_manager.contexts_table
        
    async def semantic_text_search(
        self,
        query_text: str,
        top_k: int = 20,
        filters: Optional[Dict] = None
    ) -> List[Dict]:
        """
        Search for similar creatives based on text content using embeddings.
        """
        # Generate embedding for query text
        query_embedding = pxtf.openai.embeddings(
            model='text-embedding-3-large',
            input=query_text
        )
        
        # Similarity search using Pixeltable's built-in similarity
        results = (self.creatives_table
                  .select(
                      self.creatives_table.creative_id,
                      self.creatives_table.creative_title,
                      self.creatives_table.creative_image,
                      self.creatives_table.ad_strength,
                      self.creatives_table.gravity,
                      self.creatives_table.performance_score,
                      pxtf.cosine_similarity(
                          self.creatives_table.title_embedding,
                          query_embedding
                      ).alias('similarity_score')
                  )
                  .order_by(pxt.desc('similarity_score'))
                  .limit(top_k))
        
        if filters:
            results = self._apply_filters(results, filters)
            
        return results.collect().to_pandas().to_dict('records')
    
    async def visual_similarity_search(
        self,
        reference_image: pxt.Image,
        top_k: int = 20,
        similarity_threshold: float = 0.7
    ) -> List[Dict]:
        """
        Find visually similar creatives using CLIP embeddings.
        """
        # Generate image embedding for reference
        ref_embedding = pxtf.clip.embed_image(reference_image)
        
        # Visual similarity search
        results = (self.creatives_table
                  .select(
                      self.creatives_table.creative_id,
                      self.creatives_table.creative_title,
                      self.creatives_table.creative_image,
                      self.creatives_table.visual_analysis,
                      pxtf.cosine_similarity(
                          self.creatives_table.image_embedding,
                          ref_embedding
                      ).alias('visual_similarity')
                  )
                  .where(pxtf.cosine_similarity(
                      self.creatives_table.image_embedding,
                      ref_embedding
                  ) > similarity_threshold)
                  .order_by(pxt.desc('visual_similarity'))
                  .limit(top_k))
                  
        return results.collect().to_pandas().to_dict('records')
    
    async def hybrid_multimodal_search(
        self,
        context_description: str,
        reference_image: Optional[pxt.Image] = None,
        text_weight: float = 0.6,
        image_weight: float = 0.4,
        top_k: int = 20
    ) -> List[Dict]:
        """
        Combine text and visual similarity for comprehensive search.
        """
        # Use pre-computed hybrid embeddings from Pixeltable
        context_embedding = pxtf.openai.embeddings(
            model='text-embedding-3-large',
            input=context_description
        )
        
        if reference_image:
            # Include image in hybrid search
            image_embedding = pxtf.clip.embed_image(reference_image)
            query_hybrid = (pxtf.normalize(context_embedding) * text_weight + 
                           pxtf.normalize(image_embedding) * image_weight)
        else:
            # Text-only search using hybrid index
            query_hybrid = pxtf.normalize(context_embedding)
        
        results = (self.creatives_table
                  .select(
                      self.creatives_table.creative_id,
                      self.creatives_table.creative_title,
                      self.creatives_table.creative_image,
                      self.creatives_table.performance_score,
                      self.creatives_table.visual_analysis,
                      pxtf.cosine_similarity(
                          self.creatives_table.hybrid_embedding,
                          query_hybrid
                      ).alias('relevance_score')
                  )
                  .order_by(pxt.desc('relevance_score'))
                  .limit(top_k))
                  
        return results.collect().to_pandas().to_dict('records')
```

### 3. Anstrex API Client with Pixeltable Integration (`anstrex_client.py`)

```python
class AnstrexPixeltableClient:
    """
    Anstrex API client integrated with Pixeltable for seamless
    multimodal data ingestion and processing.
    """
    
    def __init__(
        self,
        api_key: str,
        pixeltable_manager: PixeltableManager,
        base_url: str = "https://api.anstrex.com"
    ):
        self.api_key = api_key
        self.base_url = base_url
        self.pxt_manager = pixeltable_manager
        self.session = httpx.AsyncClient(
            timeout=httpx.Timeout(30.0),
            limits=httpx.Limits(max_keepalive_connections=20)
        )
        self.rate_limiter = RateLimiter(calls=100, period=60)
        
    async def process_context_end_to_end(
        self,
        context_description: str,
        geo_preferences: List[str] = ["US"],
        max_results: int = 100
    ) -> str:
        """
        Complete end-to-end processing:
        1. Insert context into Pixeltable (triggers keyword generation)
        2. Query Anstrex API with generated keywords
        3. Download and store creative images
        4. Insert creatives into Pixeltable (triggers AI analysis)
        """
        
        # Step 1: Insert context (triggers computed column processing)
        context_id = await self.pxt_manager.insert_context({
            'description': context_description,
            'geo_preference': geo_preferences,
            'metadata': {'max_results': max_results}
        })
        
        # Step 2: Wait for keyword generation and retrieve
        await self._wait_for_computed_columns(context_id)
        keywords = await self._get_generated_keywords(context_id)
        
        # Step 3: Query Anstrex API with keywords
        creatives_data = []
        for keyword in keywords[:10]:  # Use top 10 keywords
            batch = await self._query_anstrex_api(
                keyword, geo_preferences, limit=25
            )
            creatives_data.extend(batch)
            
        # Step 4: Deduplicate and insert into Pixeltable
        unique_creatives = self._deduplicate_creatives(creatives_data)
        await self.pxt_manager.insert_creatives_batch(
            unique_creatives, context_id
        )
        
        # Update context status
        await self._update_context_status(context_id, 'completed')
        
        return context_id
        
    async def _download_image(self, image_url: str) -> bytes:
        """Download creative image with retry logic and error handling."""
        max_retries = 3
        for attempt in range(max_retries):
            try:
                async with self.session.get(image_url) as response:
                    if response.status_code == 200:
                        return await response.aread()
                    else:
                        logger.warning(f"Failed to download image: {image_url}")
            except Exception as e:
                logger.error(f"Image download attempt {attempt + 1} failed: {e}")
                if attempt == max_retries - 1:
                    raise
                await asyncio.sleep(2 ** attempt)  # Exponential backoff
```

## Testing Strategy

### Unit Testing Framework

#### Test Coverage Requirements
- **Minimum 90% code coverage** for all core modules
- **100% coverage** for critical paths (API client, data processing)
- **Automated coverage reporting** in CI/CD pipeline

#### Key Test Categories

**1. API Client Tests**
```python
# Test file: tests/unit/test_anstrex_client.py
class TestAnstrexClient:
    async def test_successful_creative_search(self):
        """Test successful API response handling"""
        
    async def test_rate_limit_handling(self):
        """Test rate limiting behavior under load"""
        
    async def test_error_recovery_mechanisms(self):
        """Test retry logic and error handling"""
        
    async def test_response_caching(self):
        """Test response caching and invalidation"""
```

**2. Keyword Generation Tests**
```python
# Test file: tests/unit/test_keyword_engine.py
class TestKeywordEngine:
    async def test_context_to_keywords_generation(self):
        """Test AI-powered keyword generation"""
        
    def test_keyword_relevance_scoring(self):
        """Test relevance scoring algorithms"""
        
    async def test_fallback_mechanisms(self):
        """Test fallback to dictionary when AI unavailable"""
        
    def test_keyword_deduplication(self):
        """Test duplicate keyword removal"""
```

**3. Integration Tests**
```python
# Test file: tests/integration/test_end_to_end.py
class TestEndToEndPipeline:
    async def test_complete_context_processing(self):
        """Test full pipeline from context input to final results"""
        
    async def test_concurrent_processing(self):
        """Test system behavior under concurrent load"""
        
    async def test_database_integration(self):
        """Test data persistence and retrieval"""
```

### Performance Testing

#### Load Testing Scenarios
1. **Concurrent Context Processing**: 50 simultaneous context inputs
2. **Keyword Generation Load**: 1000 keywords/minute generation rate
3. **API Rate Limit Testing**: Verify graceful handling of rate limits
4. **Database Performance**: Query performance under load

#### Performance Benchmarks
- **Context processing time**: < 30 seconds for complex contexts
- **API response time**: < 2 seconds average (excluding external API latency)
- **Keyword generation**: < 5 seconds for 20 keywords
- **Database queries**: < 100ms for typical operations

### Test Data Management

#### Mock Data Strategy
```python
# Test fixtures with realistic data patterns
@pytest.fixture
def sample_context_input():
    return ContextInput(
        description="anti-aging skin care cream for women 35-55",
        geo_preference=["US"],
        max_results=100,
        sort_preferences=["gravity_desc", "ad_strength_desc"]
    )

@pytest.fixture
def sample_anstrex_response():
    return AnstrexAPIResponse(
        creative_data={
            "0": {
                "creative_id": 3523381870,
                "creative_title": "Dermatologists Hate This Simple Anti-Aging Trick",
                "ad_strength": 8,
                "gravity": 15,
                "geo": ["US"],
                # ... complete response structure
            }
        }
    )
```

## Deployment Considerations

### Infrastructure Architecture

#### Production Environment Setup

**Container Orchestration**: Docker Swarm or Kubernetes
```yaml
# docker-compose.prod.yml
version: '3.8'
services:
  api:
    image: anstrex-context-engine:latest
    replicas: 3
    resources:
      limits:
        memory: 2G
        cpus: '1.0'
    environment:
      - DATABASE_URL=${DATABASE_URL}
      - REDIS_URL=${REDIS_URL}
      - ANSTREX_API_KEY=${ANSTREX_API_KEY}
      - OPENAI_API_KEY=${OPENAI_API_KEY}
    
  postgres:
    image: postgres:15
    volumes:
      - postgres_data:/var/lib/postgresql/data
    environment:
      POSTGRES_DB: context_engine
      POSTGRES_USER: ${DB_USER}
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    
  redis:
    image: redis:7-alpine
    volumes:
      - redis_data:/data
    
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
```

#### Environment Configuration

**Development Environment**
- Local PostgreSQL and Redis instances
- Mock external API responses for offline development
- Hot reloading for rapid development cycles
- Comprehensive logging for debugging

**Production Environment**
- Managed database services (AWS RDS, Google Cloud SQL)
- Redis clustering for high availability
- Load balancing with health checks
- Automated SSL certificate management
- Comprehensive monitoring and alerting

### Security Considerations

#### API Security
1. **Authentication**: JWT-based authentication with refresh tokens
2. **Rate Limiting**: Per-user and global rate limits with Redis backend
3. **Input Validation**: Comprehensive input sanitization and validation
4. **CORS Configuration**: Restrictive CORS policies for web clients
5. **HTTPS Enforcement**: SSL/TLS termination at load balancer level

#### Data Security
1. **Encryption at Rest**: Database-level encryption for sensitive data
2. **Encryption in Transit**: HTTPS for all communications
3. **API Key Management**: Secure storage and rotation of external API keys
4. **Data Retention**: Automated cleanup of old data per retention policies
5. **Audit Logging**: Comprehensive audit trail for all data access

### Monitoring and Observability

#### Application Metrics
```python
# Key metrics to track
- request_duration_seconds: API endpoint response times
- api_requests_total: Total API requests by endpoint and status
- anstrex_api_calls_total: External API call tracking
- keyword_generation_duration: AI processing times
- cache_hit_ratio: Cache efficiency metrics
- active_contexts_total: Currently processing contexts
- database_query_duration: Database performance metrics
```

#### Health Checks
```python
# Health check endpoint implementation
@router.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "version": get_version(),
        "database": await check_database_connection(),
        "redis": await check_redis_connection(),
        "anstrex_api": await check_anstrex_api(),
        "timestamp": datetime.utcnow()
    }
```

#### Alerting Strategy
1. **Critical Alerts**: Database connectivity, external API failures
2. **Warning Alerts**: High response times, increased error rates
3. **Info Alerts**: Unusual traffic patterns, capacity thresholds
4. **Dashboard Monitoring**: Real-time metrics visualization

### Scalability Planning

#### Horizontal Scaling
- **API Layer**: Multiple container instances behind load balancer
- **Worker Processes**: Celery workers for background processing
- **Database**: Read replicas for query performance
- **Cache**: Redis clustering for distributed caching

#### Performance Optimization
- **Connection Pooling**: Optimized database and HTTP connections
- **Query Optimization**: Indexed database queries and query analysis
- **Response Caching**: Intelligent caching strategies with TTL
- **Async Processing**: Non-blocking I/O for all external calls

## Risk Assessment and Mitigation

### Technical Risks

#### High Priority Risks

**1. External API Rate Limiting and Downtime**
- **Risk**: Anstrex API rate limits or service unavailability
- **Probability**: Medium (external dependency)
- **Impact**: High (core functionality blocked)
- **Mitigation Strategies**:
  - Implement exponential backoff with jitter
  - Cache API responses with extended TTL during outages
  - Provide degraded service using cached data
  - Monitor API status and proactively communicate issues
  - Implement circuit breaker pattern for automatic fallback

**2. AI Service Dependency (OpenAI)**
- **Risk**: OpenAI API failures affecting keyword generation
- **Probability**: Medium (external dependency)
- **Impact**: Medium (fallback available)
- **Mitigation Strategies**:
  - Maintain comprehensive keyword dictionaries as fallback
  - Implement local keyword generation models as backup
  - Cache generated keywords with long TTL
  - Provide manual keyword override capabilities

**3. Database Performance Degradation**
- **Risk**: Poor query performance under load
- **Probability**: Medium (data growth over time)
- **Impact**: High (affects all functionality)
- **Mitigation Strategies**:
  - Implement comprehensive database indexing strategy
  - Regular query performance monitoring and optimization
  - Database connection pooling and optimization
  - Read replica implementation for query distribution
  - Automated database maintenance and statistics updates

#### Medium Priority Risks

**4. Memory and Resource Exhaustion**
- **Risk**: High memory usage from concurrent processing
- **Probability**: Low (proper resource management)
- **Impact**: Medium (service degradation)
- **Mitigation Strategies**:
  - Implement request queuing with size limits
  - Memory usage monitoring with alerting
  - Resource-based auto-scaling configuration
  - Graceful degradation under resource pressure

**5. Data Quality and Consistency Issues**
- **Risk**: Inconsistent or poor-quality data from external APIs
- **Probability**: Medium (external data source)
- **Impact**: Medium (affects analysis quality)
- **Mitigation Strategies**:
  - Comprehensive data validation pipelines
  - Data quality monitoring and alerting
  - Manual data review and correction processes
  - Historical data comparison for anomaly detection

### Business Risks

**6. API Cost Escalation**
- **Risk**: Unexpected increases in external API costs
- **Probability**: Low (predictable usage patterns)
- **Impact**: Medium (budget impact)
- **Mitigation Strategies**:
  - Comprehensive usage monitoring and budgeting
  - Cost-based request throttling and limits
  - Regular API cost analysis and optimization
  - Alternative API provider evaluation

**7. Compliance and Legal Requirements**
- **Risk**: Data privacy and compliance violations
- **Probability**: Low (proactive compliance)
- **Impact**: High (legal and reputation)
- **Mitigation Strategies**:
  - Comprehensive data retention and deletion policies
  - Regular compliance audits and reviews
  - Legal consultation on data usage rights
  - User consent and opt-out mechanisms

## Success Metrics and KPIs

### Performance Metrics

#### System Performance
- **API Response Time**: 95th percentile < 2 seconds
- **Context Processing Time**: Average < 30 seconds
- **System Uptime**: 99.9% availability
- **Error Rate**: < 1% of all requests
- **Cache Hit Ratio**: > 70% for repeated queries

#### Business Metrics
- **Query Success Rate**: > 98% successful context processing
- **Data Quality Score**: > 95% accurate ad categorization
- **User Satisfaction**: > 4.5/5 average rating
- **Processing Efficiency**: > 80% reduction in manual research time
- **Cost per Query**: < $0.50 including all external API costs

### Operational Metrics

#### Development Velocity
- **Code Coverage**: Maintain > 90% test coverage
- **Deployment Frequency**: Daily deployments capability
- **Mean Time to Recovery**: < 30 minutes for critical issues
- **Bug Detection Rate**: > 90% of bugs caught in testing

#### Usage Analytics
- **Daily Active Contexts**: Track processing volume trends
- **Peak Load Handling**: System performance under load
- **Feature Utilization**: Most used keywords and filters
- **Geographic Distribution**: Usage patterns by region

## Immediate Next Steps

### Week 1: Project Initialization

#### Day 1-2: Environment Setup
1. **Repository Setup**
   - Initialize Git repository with proper .gitignore
   - Set up branch protection rules and pull request templates
   - Configure development environment with Python 3.11+
   - Install and configure development dependencies

2. **Development Tools Configuration**
   - Set up pre-commit hooks for code quality
   - Configure IDE settings and code formatting (Black, isort)
   - Set up virtual environment with poetry or pipenv
   - Configure debugging and testing environments

#### Day 3-4: Database Foundation
1. **Database Design Implementation**
   - Create PostgreSQL database schema
   - Set up Alembic for database migrations
   - Implement SQLAlchemy models for core entities
   - Create database connection and session management

2. **Data Access Layer**
   - Implement repository pattern for data access
   - Create base repository with common CRUD operations
   - Set up connection pooling and performance optimization
   - Implement database health checks

#### Day 5-7: Core API Client
1. **Anstrex API Client Development**
   - Implement async HTTP client with httpx
   - Create request/response models for Anstrex API
   - Implement authentication and error handling
   - Add rate limiting and retry mechanisms

2. **Initial Testing Framework**
   - Set up pytest configuration and fixtures
   - Create mock responses for Anstrex API
   - Implement unit tests for API client
   - Set up test database for integration tests

### Week 2: Core Functionality

#### Day 8-10: Keyword Generation
1. **AI Integration Setup**
   - Integrate OpenAI API for keyword generation
   - Create prompt templates for marketing contexts
   - Implement keyword relevance scoring
   - Add fallback dictionary-based generation

2. **Keyword Processing Pipeline**
   - Implement keyword expansion algorithms
   - Add deduplication and filtering logic
   - Create keyword caching mechanisms
   - Implement performance optimization

#### Day 11-14: Processing Pipeline
1. **Context Processor Implementation**
   - Create end-to-end processing pipeline
   - Implement parallel query execution
   - Add result aggregation and ranking
   - Create progress tracking and status updates

2. **Initial API Endpoints**
   - Set up FastAPI application structure
   - Create basic context processing endpoints
   - Implement request validation with Pydantic
   - Add basic authentication and rate limiting

### Recommended Team Structure

#### Core Development Team (3-4 people)
- **Lead Backend Developer**: Architecture and core API development
- **Data Engineer**: Database design and analytics implementation  
- **AI/ML Engineer**: Keyword generation and intelligent processing
- **DevOps Engineer**: Infrastructure, deployment, and monitoring

#### Skills Required
- **Python Expertise**: Advanced Python with async programming
- **Database Skills**: PostgreSQL, SQLAlchemy, query optimization
- **API Development**: FastAPI, REST principles, authentication
- **AI Integration**: OpenAI API, prompt engineering, NLP concepts
- **DevOps Knowledge**: Docker, CI/CD, monitoring, cloud deployment

### Budget Considerations

#### External Service Costs (Monthly)
- **Anstrex API**: ~$500-1000 (estimated based on usage)
- **OpenAI API**: ~$800-1500 (multimodal AI: GPT-4V, embeddings, keyword generation)
- **Cloud Infrastructure**: ~$200-400 (reduced due to Pixeltable efficiency)
- **Storage Costs**: ~$50-150 (local image storage, Pixeltable data)
- **Monitoring Services**: ~$100-200 (DataDog, New Relic)
- **Total Monthly Operating Cost**: ~$1650-3250

#### Development Costs
- **Team Salary**: $50,000-80,000/month (4 developers with AI/multimodal expertise)
- **Development Tools**: ~$500/month (licenses, services)
- **Infrastructure Setup**: ~$1000-3000 (one-time, simplified with Pixeltable)

#### Cost Optimizations with Pixeltable
- **Eliminated PostgreSQL**: No database licensing or managed service costs
- **Eliminated Redis**: No caching infrastructure costs
- **Reduced Storage Costs**: Efficient multimodal data storage with built-in deduplication
- **Lower Compute Costs**: Pixeltable's optimized query engine and caching
- **Simplified Infrastructure**: Fewer components to manage and scale

## Key Benefits of Pixeltable Integration

### Multimodal AI Data Infrastructure Advantages

**Declarative Data Processing**
- Computed columns automatically handle AI processing (keyword generation, image analysis, embeddings)
- Dependency tracking ensures incremental updates when new data is added
- Built-in versioning provides complete data lineage and reproducibility

**Unified Multimodal Storage**
- Native support for text, images, and embeddings in a single unified system
- Eliminates need for separate databases, caches, and storage solutions
- Automatic image download and local storage prevents broken URL issues

**Performance and Scalability**
- Built-in caching and optimization for AI model executions
- Efficient embedding indexes for sub-second similarity searches
- Lazy evaluation ensures resources are used only when needed

**Development Velocity**
- Reduced infrastructure complexity (no PostgreSQL, Redis management)
- Declarative approach reduces boilerplate code by 60-70%
- Automatic handling of common patterns like embeddings, similarity search, and data versioning

**Cost Optimization**
- Eliminated database licensing and managed service costs (~$500-1000/month saved)
- Reduced infrastructure complexity and maintenance overhead
- Efficient storage with automatic deduplication and compression

### Competitive Research Specific Benefits

**Enhanced Data Quality**
- Local image storage eliminates broken creative URLs
- Automatic metadata extraction from downloaded images
- Version tracking for ad performance changes over time

**Advanced Analytics Capabilities**
- Cross-modal similarity search (find ads similar in text AND visually)
- AI-powered competitive positioning analysis
- Trend analysis across multimodal content dimensions

**Operational Excellence**
- Automatic incremental processing of new data
- Built-in error handling and retry mechanisms in computed columns
- Comprehensive data lineage for audit and compliance

---

This comprehensive project plan provides the foundation for successfully building a next-generation multimodal competitive research system using Pixeltable as the core data infrastructure. The Pixeltable-first approach eliminates traditional database complexity while providing advanced AI-powered multimodal capabilities that would be difficult and expensive to build with conventional architectures.

The phased approach ensures systematic development while leveraging Pixeltable's strengths for declarative multimodal AI data processing. The detailed architecture and implementation guidance enable the development team to build a robust, scalable, and maintainable solution that can handle the complexity of modern multimodal competitive intelligence.

Regular reviews and adaptations of this plan will ensure the project remains aligned with business objectives while taking full advantage of Pixeltable's innovative approach to multimodal AI data infrastructure.