#!/usr/bin/env python3
"""
Simple Generated Images Pixeltable Integration

Creates a basic table for user's generated images and imports them.
Computed columns will be added separately to avoid conflicts.
"""

import os
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Any
import uuid

import pixeltable as pxt

# Load environment variables
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def create_generated_images_table():
    """Create the basic generated images table."""
    # Create new directory for generated images to avoid conflicts
    if "vibriance_generated" not in pxt.list_dirs():
        pxt.create_dir("vibriance_generated")
        logger.info("Created new directory: vibriance_generated")
    
    table_path = "vibriance_generated.images"
    
    try:
        # Check if table already exists
        existing_table = pxt.get_table(table_path)
        logger.info("Table already exists, using existing table")
        return existing_table
    except:
        # Create new table
        table = pxt.create_table(
            table_path,
            {
                # Core identifiers
                'image_id': pxt.String,
                'filename': pxt.String,
                'collection_batch': pxt.String,
                
                # File metadata
                'file_size_bytes': pxt.Int,
                'file_extension': pxt.String,
                'creation_date': pxt.Timestamp,
                'collection_date': pxt.Timestamp,
                
                # Multimodal data
                'image_file': pxt.Image,
                'original_path': pxt.String,
                
                # Generation metadata
                'generation_tool': pxt.String,
                'status': pxt.String,
                'tags': pxt.Json,
                'metadata': pxt.Json
            }
        )
        logger.info("Created new generated_images table")
        return table


def import_images_from_directory(table, directory_path: str, batch_name: Optional[str] = None) -> int:
    """Import all images from the specified directory."""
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
    
    logger.info(f"Found {len(image_files)} image files in {directory_path}")
    
    imported_count = 0
    for image_path in image_files:
        try:
            # Check if image already exists
            existing_images = list(table.where(table.filename == image_path.name))
            if existing_images:
                logger.info(f"Skipping duplicate image: {image_path.name}")
                continue
            
            # Get file stats
            stat = image_path.stat()
            
            # Generate unique image ID
            image_id = str(uuid.uuid4())
            
            # Infer generation tool
            filename_lower = image_path.name.lower()
            if 'flux' in filename_lower:
                generation_tool = 'Flux'
            elif 'gpt-image' in filename_lower or 'dall' in filename_lower:
                generation_tool = 'DALL-E'
            elif 'midjourney' in filename_lower:
                generation_tool = 'Midjourney'
            elif 'stable' in filename_lower or 'sd' in filename_lower:
                generation_tool = 'Stable Diffusion'
            elif 'vib_' in filename_lower:
                generation_tool = 'Vibriance'
            else:
                generation_tool = 'Unknown'
            
            # Prepare image record
            image_record = {
                'image_id': image_id,
                'filename': image_path.name,
                'collection_batch': batch_name,
                'file_size_bytes': stat.st_size,
                'file_extension': image_path.suffix.lower(),
                'creation_date': datetime.fromtimestamp(stat.st_ctime),
                'collection_date': datetime.now(),
                'image_file': str(image_path),
                'original_path': str(image_path),
                'generation_tool': generation_tool,
                'status': 'active',
                'tags': [],
                'metadata': {
                    'import_timestamp': datetime.now().isoformat(),
                    'import_source': 'vibriance_share_directory',
                    'original_directory': str(directory)
                }
            }
            
            # Insert the record
            table.insert([image_record])
            imported_count += 1
            logger.info(f"Imported image: {image_path.name} (ID: {image_id})")
            
        except Exception as e:
            logger.error(f"Error importing {image_path.name}: {e}")
            continue
    
    logger.info(f"Successfully imported {imported_count} images in batch: {batch_name}")
    return imported_count


def get_table_stats(table):
    """Get basic table statistics."""
    try:
        total_images = len(list(table))
        batches = set([img.collection_batch for img in table])
        tools = {}
        
        for img in table:
            tool = img.generation_tool
            tools[tool] = tools.get(tool, 0) + 1
        
        stats = {
            'total_images': total_images,
            'unique_batches': len(batches),
            'batches': list(batches),
            'generation_tools': tools,
            'table_info': {
                'name': 'vibriance_generated.images',
                'columns': [col.name for col in table.list_columns()]
            }
        }
        return stats
    except Exception as e:
        logger.error(f"Error getting table stats: {e}")
        return {'error': str(e)}


def main():
    """Main function."""
    logger.info("Starting Simple Generated Images Import")
    
    try:
        # Create table
        table = create_generated_images_table()
        
        # Import images
        images_dir = "/Users/aj/Desktop/vibriance/share"
        imported_count = import_images_from_directory(table, images_dir)
        
        logger.info(f"Import completed: {imported_count} images processed")
        
        # Get statistics
        stats = get_table_stats(table)
        logger.info("Table Statistics:")
        for key, value in stats.items():
            logger.info(f"  {key}: {value}")
        
        logger.info("Generated Images Import completed successfully!")
        return table
        
    except Exception as e:
        logger.error(f"Error in main execution: {e}")
        raise


if __name__ == "__main__":
    main()