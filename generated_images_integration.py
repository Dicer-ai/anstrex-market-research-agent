#!/usr/bin/env python3
"""
Generated Images Pixeltable Integration

Creates a dedicated table for user's generated images from /Users/aj/Desktop/vibriance/share
and processes them with AI analysis including freeform descriptions and forensic analysis.

This script extends the existing competitive research database with a separate collection
for generated images that are not competitor ads.
"""

import os
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Any
import uuid

import pixeltable as pxt
from pixeltable.functions import openai

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# AI Analysis prompts for generated images
GENERATED_IMAGE_FREEFORM_PROMPT = """
Analyze this generated image and provide a comprehensive description. This is a user-created/generated image, not a competitor advertisement. Focus on:

1. **Visual Elements**: Describe all visual components, objects, people, text, and design elements
2. **Style & Aesthetic**: Comment on the artistic style, color palette, composition, and overall visual appeal
3. **Creative Approach**: Assess the creative execution, concept, and visual storytelling
4. **Technical Quality**: Note image quality, resolution, and any generation artifacts if visible
5. **Mood & Tone**: Describe the emotional impact and mood conveyed by the image
6. **Potential Use Cases**: Suggest potential applications or contexts where this image might be effective

Provide a detailed, insightful analysis that captures both the technical and creative aspects of this generated image.
"""

GENERATED_IMAGE_FORENSIC_PROMPT = """
You are a forensic digital image analyst examining this generated image. Provide a comprehensive technical analysis focused on:

## GENERATION ARTIFACTS & TECHNICAL ANALYSIS
Document technical aspects:
• Image generation signatures: Any visible AI generation artifacts, inconsistencies, or telltale signs
• Quality assessment: Sharpness, compression, resolution indicators
• Consistency analysis: Lighting, shadows, perspective consistency across elements
• Technical anomalies: Unusual patterns, distortions, or generation glitches
• Metadata indicators: Any visible technical markers of the generation process

## DETAILED VISUAL INVENTORY
Document all visual elements systematically:
• **People count**: Exact number of human figures, age ranges, poses, expressions
• **Objects count**: Individual items, products, decorative elements
• **Text elements**: All readable text, fonts, sizing, positioning
• **Colors**: Dominant color palette, color harmony, saturation levels
• **Spatial composition**: Layout, balance, focal points, negative space usage

## CREATIVE EXECUTION ANALYSIS
Assess the creative and technical execution:
• **Concept clarity**: How clearly the intended concept is communicated
• **Style consistency**: Uniformity of artistic style throughout the image
• **Professional quality**: Technical execution level compared to commercial standards
• **Innovation factors**: Unique or creative approaches used
• **Target effectiveness**: How well the image would perform for its apparent intended use

## TECHNICAL SPECIFICATIONS
If discernible, note:
• Apparent resolution and aspect ratio
• Compression artifacts or quality issues
• Color depth and saturation characteristics
• Lighting setup (artificial, natural, mixed)
• Depth of field and focus characteristics

## COMPARATIVE ASSESSMENT
Rate on technical execution (1-10 scale):
• **Generation quality**: Overall AI generation success
• **Creative execution**: Artistic and design merit  
• **Commercial viability**: Potential effectiveness for marketing/branding
• **Technical polish**: Professional finish and attention to detail

Provide specific, factual observations without subjective interpretations. Focus on measurable and observable technical characteristics.
"""


class GeneratedImagesDatabase:
    """
    Pixeltable database manager for user-generated images.
    Extends the existing competitive research database with a separate table for generated images.
    """
    
    def __init__(self, db_name: str = "competitive_research", openai_api_key: Optional[str] = None):
        """
        Initialize connection to existing database and create generated images table.
        
        Args:
            db_name: Name of the existing Pixeltable database
            openai_api_key: OpenAI API key for image analysis
        """
        self.db_name = db_name
        self.openai_api_key = openai_api_key or os.getenv('OPENAI_API_KEY')
        
        if not self.openai_api_key:
            raise ValueError("OpenAI API key is required. Set OPENAI_API_KEY environment variable.")
        
        self.logger = logging.getLogger(__name__)
        
        # Connect to existing database
        self._connect_database()
        self._create_generated_images_table()
        self._setup_computed_columns()
        self._create_indexes()
        
    def _connect_database(self):
        """Connect to existing Pixeltable directory."""
        try:
            # In Pixeltable, directories are the organizational unit, not databases
            if self.db_name not in pxt.list_dirs():
                self.logger.error(f"Directory {self.db_name} does not exist. Expected competitive_research directory.")
                raise ValueError(f"Directory {self.db_name} not found")
            else:
                self.logger.info(f"Connected to existing Pixeltable directory: {self.db_name}")
        except Exception as e:
            self.logger.error(f"Error with Pixeltable directory {self.db_name}: {e}")
            raise
    
    def _create_generated_images_table(self):
        """Create table for generated images."""
        table_path = f"{self.db_name}.generated_images"
        try:
            self.generated_images = pxt.get_table(table_path)
            self.logger.info("Connected to existing generated_images table")
        except Exception:
            self.generated_images = pxt.create_table(
                table_path,
                {
                    # Core identifiers
                    'image_id': pxt.String,  # Unique identifier for each image
                    'filename': pxt.String,  # Original filename
                    'collection_batch': pxt.String,  # Batch identifier for grouping
                    
                    # File metadata
                    'file_size_bytes': pxt.Int,
                    'file_extension': pxt.String,
                    'creation_date': pxt.Timestamp,
                    'collection_date': pxt.Timestamp,
                    
                    # Multimodal data - core Pixeltable feature
                    'image_file': pxt.Image,  # Native image type for AI analysis
                    'original_path': pxt.String,  # Source path for reference
                    
                    # Image properties (will be computed)
                    'image_width': pxt.Int,
                    'image_height': pxt.Int,
                    'aspect_ratio': pxt.Float,
                    
                    # Generation metadata
                    'generation_tool': pxt.String,  # Inferred or specified generation tool
                    'generation_style': pxt.String,  # Artistic style category
                    'is_branded': pxt.Bool,  # Whether image contains branding
                    
                    # Administrative
                    'status': pxt.String,  # 'active', 'archived', 'flagged'
                    'tags': pxt.Json,  # User-defined tags for organization
                    'metadata': pxt.Json  # Additional flexible metadata
                }
            )
            self.logger.info("Created generated_images table")
    
    def _setup_computed_columns(self):
        """Set up computed columns for AI analysis."""
        try:
            existing_columns = [col.name for col in self.generated_images.list_columns()]
            
            # Freeform description for generated images
            if 'freeform_description' not in existing_columns:
                self.generated_images['freeform_description'] = openai.chat_completion(
                    messages=[
                        {'role': 'user', 'content': [
                            {'type': 'text', 'text': GENERATED_IMAGE_FREEFORM_PROMPT},
                            {'type': 'image_url', 'image_url': {'url': self.generated_images.image_file}}
                        ]}
                    ],
                    model='gpt-4o',
                    api_key=self.openai_api_key
                )
                self.logger.info("Added freeform_description computed column")
            
            # Forensic analysis for generated images
            if 'forensic_analysis' not in existing_columns:
                self.generated_images['forensic_analysis'] = openai.chat_completion(
                    messages=[
                        {'role': 'user', 'content': [
                            {'type': 'text', 'text': GENERATED_IMAGE_FORENSIC_PROMPT},
                            {'type': 'image_url', 'image_url': {'url': self.generated_images.image_file}}
                        ]}
                    ],
                    model='gpt-4o',
                    api_key=self.openai_api_key
                )
                self.logger.info("Added forensic_analysis computed column")
            
            # Creative effectiveness scoring
            if 'creative_score' not in existing_columns:
                self.generated_images['creative_score'] = openai.chat_completion(
                    messages=[
                        {'role': 'user', 'content': [
                            {'type': 'text', 'text': 'Rate this generated image\'s creative effectiveness on a scale of 1-10 considering visual appeal, concept execution, and commercial potential. Respond with only the number.'},
                            {'type': 'image_url', 'image_url': {'url': self.generated_images.image_file}}
                        ]}
                    ],
                    model='gpt-4o',
                    api_key=self.openai_api_key
                )
                self.logger.info("Added creative_score computed column")
            
            # Style classification
            if 'style_category' not in existing_columns:
                self.generated_images['style_category'] = openai.chat_completion(
                    messages=[
                        {'role': 'user', 'content': [
                            {'type': 'text', 'text': 'Classify this image\'s artistic style. Choose ONE from: photorealistic, illustration, cartoon, abstract, minimalist, vintage, modern, artistic, other. Respond with only the category name.'},
                            {'type': 'image_url', 'image_url': {'url': self.generated_images.image_file}}
                        ]}
                    ],
                    model='gpt-4o',
                    api_key=self.openai_api_key
                )
                self.logger.info("Added style_category computed column")
            
            # Dominant colors analysis
            if 'dominant_colors' not in existing_columns:
                self.generated_images['dominant_colors'] = openai.chat_completion(
                    messages=[
                        {'role': 'user', 'content': [
                            {'type': 'text', 'text': 'List the 3 most dominant colors in this image. Respond with just the color names separated by commas (e.g., "blue, white, gold").'},
                            {'type': 'image_url', 'image_url': {'url': self.generated_images.image_file}}
                        ]}
                    ],
                    model='gpt-4o',
                    api_key=self.openai_api_key
                )
                self.logger.info("Added dominant_colors computed column")
            
            # Brand suitability assessment
            if 'brand_suitability' not in existing_columns:
                self.generated_images['brand_suitability'] = openai.chat_completion(
                    messages=[
                        {'role': 'user', 'content': [
                            {'type': 'text', 'text': 'Assess this image\'s suitability for commercial branding purposes. Consider professionalism, versatility, and market appeal. Rate as: excellent, good, moderate, limited, poor. Respond with only the rating.'},
                            {'type': 'image_url', 'image_url': {'url': self.generated_images.image_file}}
                        ]}
                    ],
                    model='gpt-4o',
                    api_key=self.openai_api_key
                )
                self.logger.info("Added brand_suitability computed column")
                
        except Exception as e:
            self.logger.error(f"Error setting up computed columns: {e}")
            raise
    
    def _create_indexes(self):
        """Create embedding indexes for semantic search."""
        try:
            existing_indexes = [idx.name for idx in self.generated_images.list_indexes()]
            
            # Embedding index on freeform descriptions
            if 'freeform_embedding_idx' not in existing_indexes:
                if 'freeform_description' in [col.name for col in self.generated_images.list_columns()]:
                    self.generated_images.create_index(
                        'freeform_embedding_idx',
                        self.generated_images.freeform_description,
                        index_type='embedding'
                    )
                    self.logger.info("Created freeform description embedding index")
            
            # Embedding index on forensic analysis
            if 'forensic_embedding_idx' not in existing_indexes:
                if 'forensic_analysis' in [col.name for col in self.generated_images.list_columns()]:
                    self.generated_images.create_index(
                        'forensic_embedding_idx',
                        self.generated_images.forensic_analysis,
                        index_type='embedding'
                    )
                    self.logger.info("Created forensic analysis embedding index")
                    
        except Exception as e:
            self.logger.error(f"Error creating indexes: {e}")
    
    def import_images_from_directory(self, directory_path: str, batch_name: Optional[str] = None) -> int:
        """
        Import all images from the specified directory.
        
        Args:
            directory_path: Path to directory containing images
            batch_name: Optional batch identifier for grouping
            
        Returns:
            Number of images successfully imported
        """
        directory = Path(directory_path)
        if not directory.exists():
            raise ValueError(f"Directory does not exist: {directory_path}")
        
        batch_name = batch_name or f"vibriance_batch_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        # Supported image extensions
        image_extensions = {'.jpg', '.jpeg', '.png', '.webp', '.gif', '.bmp', '.tiff'}
        
        # Find all image files
        image_files = []
        for ext in image_extensions:
            image_files.extend(directory.glob(f"*{ext}"))
            image_files.extend(directory.glob(f"*{ext.upper()}"))
        
        self.logger.info(f"Found {len(image_files)} image files in {directory_path}")
        
        imported_count = 0
        for image_path in image_files:
            try:
                # Check if image already exists
                existing_images = list(
                    self.generated_images.where(self.generated_images.filename == image_path.name)
                )
                if existing_images:
                    self.logger.info(f"Skipping duplicate image: {image_path.name}")
                    continue
                
                # Get file stats
                stat = image_path.stat()
                
                # Generate unique image ID
                image_id = str(uuid.uuid4())
                
                # Prepare image record
                image_record = {
                    'image_id': image_id,
                    'filename': image_path.name,
                    'collection_batch': batch_name,
                    'file_size_bytes': stat.st_size,
                    'file_extension': image_path.suffix.lower(),
                    'creation_date': datetime.fromtimestamp(stat.st_ctime),
                    'collection_date': datetime.now(),
                    'image_file': str(image_path),  # Pixeltable will handle the image loading
                    'original_path': str(image_path),
                    'image_width': None,  # Will be computed by Pixeltable if needed
                    'image_height': None,  # Will be computed by Pixeltable if needed
                    'aspect_ratio': None,  # Will be computed by Pixeltable if needed
                    'generation_tool': self._infer_generation_tool(image_path.name),
                    'generation_style': None,  # Will be computed by AI analysis
                    'is_branded': None,  # Will be computed by AI analysis
                    'status': 'active',
                    'tags': [],
                    'metadata': {
                        'import_timestamp': datetime.now().isoformat(),
                        'import_source': 'vibriance_share_directory',
                        'original_directory': str(directory)
                    }
                }
                
                # Insert the record
                self.generated_images.insert([image_record])
                imported_count += 1
                self.logger.info(f"Imported image: {image_path.name} (ID: {image_id})")
                
            except Exception as e:
                self.logger.error(f"Error importing {image_path.name}: {e}")
                continue
        
        self.logger.info(f"Successfully imported {imported_count} images in batch: {batch_name}")
        return imported_count
    
    def _infer_generation_tool(self, filename: str) -> str:
        """Infer the generation tool based on filename patterns."""
        filename_lower = filename.lower()
        
        if 'flux' in filename_lower:
            return 'Flux'
        elif 'gpt-image' in filename_lower or 'dall' in filename_lower:
            return 'DALL-E'
        elif 'midjourney' in filename_lower:
            return 'Midjourney'
        elif 'stable' in filename_lower or 'sd' in filename_lower:
            return 'Stable Diffusion'
        elif 'vib_' in filename_lower:
            return 'Vibriance'
        else:
            return 'Unknown'
    
    def get_all_images(self, limit: int = 100) -> List[Dict]:
        """Get all generated images."""
        try:
            images = list(self.generated_images.order_by(self.generated_images.collection_date, asc=False).limit(limit))
            return [dict(image) for image in images]
        except Exception as e:
            self.logger.error(f"Error retrieving images: {e}")
            return []
    
    def get_images_by_batch(self, batch_name: str) -> List[Dict]:
        """Get images from a specific batch."""
        try:
            images = list(self.generated_images.where(self.generated_images.collection_batch == batch_name))
            return [dict(image) for image in images]
        except Exception as e:
            self.logger.error(f"Error retrieving batch {batch_name}: {e}")
            return []
    
    def search_images_by_description(self, query: str, limit: int = 20) -> List[Dict]:
        """
        Semantic search of generated images by description.
        
        Args:
            query: Search query
            limit: Maximum results to return
            
        Returns:
            List of matching images with similarity scores
        """
        try:
            if 'freeform_embedding_idx' not in [idx.name for idx in self.generated_images.list_indexes()]:
                self.logger.warning("Freeform embedding index not available")
                return []
            
            results = list(
                self.generated_images.order_by(
                    self.generated_images.freeform_description.similarity(query), 
                    asc=False
                ).limit(limit)
            )
            return [dict(result) for result in results]
        except Exception as e:
            self.logger.error(f"Error in semantic search: {e}")
            return []
    
    def get_images_by_style(self, style: str, limit: int = 50) -> List[Dict]:
        """Get images by style category."""
        try:
            if 'style_category' not in [col.name for col in self.generated_images.list_columns()]:
                self.logger.warning("style_category column not available")
                return []
            
            results = list(
                self.generated_images.where(self.generated_images.style_category.like(f'%{style}%'))
                .limit(limit)
            )
            return [dict(result) for result in results]
        except Exception as e:
            self.logger.error(f"Error retrieving images by style {style}: {e}")
            return []
    
    def get_top_rated_images(self, limit: int = 20) -> List[Dict]:
        """Get highest-rated images by creative score."""
        try:
            if 'creative_score' not in [col.name for col in self.generated_images.list_columns()]:
                self.logger.warning("creative_score column not available")
                return []
            
            results = list(
                self.generated_images.where(self.generated_images.creative_score.is_not_null())
                .order_by(self.generated_images.creative_score, asc=False)
                .limit(limit)
            )
            return [dict(result) for result in results]
        except Exception as e:
            self.logger.error(f"Error retrieving top-rated images: {e}")
            return []
    
    def get_database_stats(self) -> Dict[str, Any]:
        """Get database statistics for generated images."""
        try:
            stats = {
                'total_images': len(list(self.generated_images)),
                'unique_batches': len(set([img.collection_batch for img in self.generated_images])),
                'generation_tools': {},
                'style_categories': {},
                'avg_creative_score': None,
                'brand_suitability_distribution': {},
                'table_info': {
                    'name': 'generated_images',
                    'columns': [col.name for col in self.generated_images.list_columns()],
                    'indexes': [idx.name for idx in self.generated_images.list_indexes()]
                }
            }
            
            # Get generation tool distribution
            if 'generation_tool' in [col.name for col in self.generated_images.list_columns()]:
                tools = [img.generation_tool for img in self.generated_images if img.generation_tool]
                stats['generation_tools'] = {tool: tools.count(tool) for tool in set(tools)}
            
            # Get style distribution
            if 'style_category' in [col.name for col in self.generated_images.list_columns()]:
                styles = [img.style_category for img in self.generated_images if img.style_category]
                stats['style_categories'] = {style: styles.count(style) for style in set(styles)}
            
            # Calculate average creative score
            if 'creative_score' in [col.name for col in self.generated_images.list_columns()]:
                scores = []
                for img in self.generated_images:
                    if img.creative_score:
                        try:
                            score = float(img.creative_score.strip())
                            scores.append(score)
                        except (ValueError, AttributeError):
                            pass
                if scores:
                    stats['avg_creative_score'] = sum(scores) / len(scores)
            
            # Get brand suitability distribution
            if 'brand_suitability' in [col.name for col in self.generated_images.list_columns()]:
                ratings = [img.brand_suitability for img in self.generated_images if img.brand_suitability]
                stats['brand_suitability_distribution'] = {rating: ratings.count(rating) for rating in set(ratings)}
            
            return stats
        except Exception as e:
            self.logger.error(f"Error getting database stats: {e}")
            return {'error': str(e)}


def main():
    """Main function to run the generated images integration."""
    # Load environment variables
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        logger.warning("python-dotenv not available, relying on system environment variables")
    
    logger.info("Starting Generated Images Pixeltable Integration")
    
    try:
        # Initialize the database
        db = GeneratedImagesDatabase()
        
        # Import images from the vibriance share directory
        images_dir = "/Users/aj/Desktop/vibriance/share"
        imported_count = db.import_images_from_directory(images_dir)
        
        logger.info(f"Import completed: {imported_count} images processed")
        
        # Get database statistics
        stats = db.get_database_stats()
        logger.info("Database Statistics:")
        for key, value in stats.items():
            logger.info(f"  {key}: {value}")
        
        logger.info("Generated Images Integration completed successfully!")
        
        # Wait for computed columns to process
        logger.info("Note: AI analysis columns are computing in the background.")
        logger.info("Use the query methods to check when analysis is complete.")
        
        return db
        
    except Exception as e:
        logger.error(f"Error in main execution: {e}")
        raise


if __name__ == "__main__":
    main()