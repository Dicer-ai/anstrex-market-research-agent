#!/usr/bin/env python3
"""
Vibriance Generated Images - Complete Demo

Demonstrates the complete functionality of the generated images analysis system.
This script shows how to work with the cataloged images and AI analysis data.
"""

import json
import os
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional, Any

# Load environment variables
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


class VibranceImagesAnalyzer:
    """Class to work with the Vibriance generated images catalog and analysis."""
    
    def __init__(self, catalog_file: str = "generated_images_catalog.json", 
                 analysis_file: str = "generated_images_ai_demo.json"):
        """Initialize with catalog and analysis files."""
        self.catalog_file = catalog_file
        self.analysis_file = analysis_file
        
        # Load data
        self.catalog = self.load_catalog()
        self.analyzed_images = self.load_analysis()
        
    def load_catalog(self) -> List[Dict]:
        """Load the image catalog."""
        try:
            with open(self.catalog_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Warning: Catalog file {self.catalog_file} not found")
            return []
    
    def load_analysis(self) -> List[Dict]:
        """Load the AI analysis results."""
        try:
            with open(self.analysis_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Warning: Analysis file {self.analysis_file} not found")
            return []
    
    def get_stats(self) -> Dict[str, Any]:
        """Get comprehensive statistics about the image collection."""
        stats = {
            'total_images': len(self.catalog),
            'analyzed_images': len(self.analyzed_images),
            'generation_tools': {},
            'themes': {},
            'file_extensions': {},
            'analysis_coverage': 0,
            'size_stats': {
                'total_mb': 0,
                'average_kb': 0,
                'largest_file': {'filename': '', 'size_kb': 0},
                'smallest_file': {'filename': '', 'size_kb': float('inf')}
            }
        }
        
        total_size = 0
        for record in self.catalog:
            # Generation tools
            tool = record['generation_tool']
            stats['generation_tools'][tool] = stats['generation_tools'].get(tool, 0) + 1
            
            # Themes
            for theme in record['themes']:
                stats['themes'][theme] = stats['themes'].get(theme, 0) + 1
            
            # File extensions
            ext = record['file_extension']
            stats['file_extensions'][ext] = stats['file_extensions'].get(ext, 0) + 1
            
            # File sizes
            size_bytes = record['file_size_bytes']
            size_kb = size_bytes / 1024
            total_size += size_bytes
            
            if size_kb > stats['size_stats']['largest_file']['size_kb']:
                stats['size_stats']['largest_file'] = {
                    'filename': record['filename'],
                    'size_kb': size_kb
                }
            
            if size_kb < stats['size_stats']['smallest_file']['size_kb']:
                stats['size_stats']['smallest_file'] = {
                    'filename': record['filename'],
                    'size_kb': size_kb
                }
        
        stats['size_stats']['total_mb'] = total_size / (1024 * 1024)
        stats['size_stats']['average_kb'] = (total_size / 1024) / len(self.catalog) if self.catalog else 0
        stats['analysis_coverage'] = (len(self.analyzed_images) / len(self.catalog) * 100) if self.catalog else 0
        
        return stats
    
    def search_by_theme(self, theme: str) -> List[Dict]:
        """Search images by theme."""
        results = []
        for record in self.catalog:
            if theme.lower() in [t.lower() for t in record['themes']]:
                results.append(record)
        return results
    
    def search_by_tool(self, tool: str) -> List[Dict]:
        """Search images by generation tool."""
        results = []
        for record in self.catalog:
            if tool.lower() in record['generation_tool'].lower():
                results.append(record)
        return results
    
    def search_by_filename(self, pattern: str) -> List[Dict]:
        """Search images by filename pattern."""
        results = []
        for record in self.catalog:
            if pattern.lower() in record['filename'].lower():
                results.append(record)
        return results
    
    def get_analysis_for_image(self, filename: str) -> Optional[Dict]:
        """Get AI analysis for a specific image."""
        for record in self.analyzed_images:
            if record['filename'] == filename:
                return record.get('ai_analysis')
        return None
    
    def get_analyzed_images_by_quality(self) -> Dict[str, List[Dict]]:
        """Categorize analyzed images by quality indicators from forensic analysis."""
        categories = {
            'high_quality': [],
            'medium_quality': [],
            'needs_review': []
        }
        
        for record in self.analyzed_images:
            if 'ai_analysis' not in record:
                continue
                
            forensic = record['ai_analysis'].get('forensic_analysis', '').lower()
            
            # Simple quality heuristics based on keywords in analysis
            high_quality_indicators = ['high resolution', 'professional', 'well-defined', 'sharp', 'realistic']
            medium_quality_indicators = ['good', 'clear', 'detailed']
            quality_issues = ['artifacts', 'distortion', 'inconsistent', 'unnatural', 'generation artifacts']
            
            high_score = sum(1 for indicator in high_quality_indicators if indicator in forensic)
            medium_score = sum(1 for indicator in medium_quality_indicators if indicator in forensic)
            issue_score = sum(1 for issue in quality_issues if issue in forensic)
            
            if high_score >= 2 and issue_score == 0:
                categories['high_quality'].append(record)
            elif medium_score >= 1 and issue_score <= 1:
                categories['medium_quality'].append(record)
            else:
                categories['needs_review'].append(record)
        
        return categories
    
    def generate_summary_report(self) -> str:
        """Generate a comprehensive summary report."""
        stats = self.get_stats()
        quality_categories = self.get_analyzed_images_by_quality()
        
        report = f"""
# Vibriance Generated Images Analysis Report
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Collection Overview
- **Total Images**: {stats['total_images']}
- **Images with AI Analysis**: {stats['analyzed_images']} ({stats['analysis_coverage']:.1f}% coverage)
- **Total Collection Size**: {stats['size_stats']['total_mb']:.1f} MB
- **Average File Size**: {stats['size_stats']['average_kb']:.1f} KB

## Generation Tools Used
"""
        for tool, count in stats['generation_tools'].items():
            percentage = (count / stats['total_images']) * 100
            report += f"- **{tool}**: {count} images ({percentage:.1f}%)\n"
        
        if stats['themes']:
            report += "\n## Themes Detected\n"
            for theme, count in stats['themes'].items():
                report += f"- **{theme}**: {count} images\n"
        
        if quality_categories:
            report += "\n## Quality Analysis (AI-Analyzed Images)\n"
            for category, images in quality_categories.items():
                category_name = category.replace('_', ' ').title()
                report += f"- **{category_name}**: {len(images)} images\n"
        
        report += f"""
## File Statistics
- **Largest File**: {stats['size_stats']['largest_file']['filename']} ({stats['size_stats']['largest_file']['size_kb']:.1f} KB)
- **Smallest File**: {stats['size_stats']['smallest_file']['filename']} ({stats['size_stats']['smallest_file']['size_kb']:.1f} KB)

## Sample Analysis Insights
"""
        
        # Add sample insights from analyzed images
        for i, record in enumerate(self.analyzed_images[:3]):
            if 'ai_analysis' in record:
                freeform = record['ai_analysis']['freeform_description']
                preview = freeform[:150] + "..." if len(freeform) > 150 else freeform
                report += f"\n### {record['filename']}\n"
                report += f"**Tool**: {record['generation_tool']} | "
                report += f"**Themes**: {', '.join(record['themes']) if record['themes'] else 'None'}\n\n"
                report += f"{preview}\n"
        
        return report


def demonstrate_semantic_search_simulation():
    """Simulate semantic search functionality that would work with Pixeltable embeddings."""
    print("🔍 Semantic Search Simulation")
    print("=" * 50)
    
    # Load analyzed images
    try:
        with open('generated_images_ai_demo.json', 'r') as f:
            analyzed_images = json.load(f)
    except FileNotFoundError:
        print("No analyzed images found. Run demo_generated_images_analysis.py first.")
        return
    
    # Simulate searches that would work with embedding indexes
    search_queries = [
        "handwritten note with personal message",
        "texture and material interaction",
        "skincare and beauty application",
        "water splash and cleansing"
    ]
    
    for query in search_queries:
        print(f"\n🔎 Query: '{query}'")
        print("-" * 30)
        
        # Simple keyword-based simulation (in real Pixeltable, this would use embeddings)
        matches = []
        for record in analyzed_images:
            if 'ai_analysis' in record:
                description = record['ai_analysis']['freeform_description'].lower()
                query_words = query.lower().split()
                score = sum(1 for word in query_words if word in description)
                if score > 0:
                    matches.append((record, score))
        
        # Sort by relevance score
        matches.sort(key=lambda x: x[1], reverse=True)
        
        # Show top matches
        for i, (record, score) in enumerate(matches[:2]):
            print(f"  {i+1}. {record['filename']} (relevance: {score})")
            description = record['ai_analysis']['freeform_description']
            preview = description[:100] + "..." if len(description) > 100 else description
            print(f"     {preview}")


def main():
    """Main demonstration function."""
    print("🎨 Vibriance Generated Images - Complete Demo")
    print("=" * 60)
    
    # Initialize analyzer
    analyzer = VibranceImagesAnalyzer()
    
    if not analyzer.catalog:
        print("❌ No catalog found. Please run manual_insert_generated_images.py first.")
        return
    
    # Show statistics
    print("\n📊 Collection Statistics")
    print("-" * 30)
    stats = analyzer.get_stats()
    
    print(f"Total Images: {stats['total_images']}")
    print(f"AI Analyzed: {stats['analyzed_images']} ({stats['analysis_coverage']:.1f}%)")
    print(f"Collection Size: {stats['size_stats']['total_mb']:.1f} MB")
    
    print("\nGeneration Tools:")
    for tool, count in stats['generation_tools'].items():
        print(f"  • {tool}: {count} images")
    
    if stats['themes']:
        print("\nThemes Detected:")
        for theme, count in stats['themes'].items():
            print(f"  • {theme}: {count} images")
    
    # Demonstrate search capabilities
    print("\n🔍 Search Demonstrations")
    print("-" * 30)
    
    # Search by theme
    handwritten_images = analyzer.search_by_theme("handwritten")
    print(f"Images with 'handwritten' theme: {len(handwritten_images)}")
    for img in handwritten_images:
        print(f"  • {img['filename']}")
    
    # Search by tool
    flux_images = analyzer.search_by_tool("Flux")
    print(f"\nImages generated with Flux: {len(flux_images)}")
    for img in flux_images[:3]:  # Show first 3
        print(f"  • {img['filename']}")
    
    # Search by filename pattern
    vib_images = analyzer.search_by_filename("vib_")
    print(f"\nImages with 'vib_' in filename: {len(vib_images)}")
    for img in vib_images:
        print(f"  • {img['filename']}")
    
    # Show AI analysis example
    if analyzer.analyzed_images:
        print("\n🤖 AI Analysis Sample")
        print("-" * 30)
        sample = analyzer.analyzed_images[0]
        print(f"Image: {sample['filename']}")
        print(f"Tool: {sample['generation_tool']}")
        if sample['themes']:
            print(f"Themes: {', '.join(sample['themes'])}")
        
        if 'ai_analysis' in sample:
            analysis = sample['ai_analysis']
            print(f"\nFreeform Description (first 200 chars):")
            print(f"{analysis['freeform_description'][:200]}...")
            
            print(f"\nForensic Analysis (first 200 chars):")
            print(f"{analysis['forensic_analysis'][:200]}...")
    
    # Quality categorization
    quality_categories = analyzer.get_analyzed_images_by_quality()
    print("\n⭐ Quality Assessment")
    print("-" * 30)
    for category, images in quality_categories.items():
        category_name = category.replace('_', ' ').title()
        print(f"{category_name}: {len(images)} images")
        for img in images[:2]:  # Show first 2 in each category
            print(f"  • {img['filename']}")
    
    # Generate and save report
    print("\n📄 Generating Summary Report")
    print("-" * 30)
    report = analyzer.generate_summary_report()
    
    report_file = "vibriance_images_report.md"
    with open(report_file, 'w') as f:
        f.write(report)
    
    print(f"Summary report saved to: {report_file}")
    
    # Demonstrate semantic search simulation
    print("\n")
    demonstrate_semantic_search_simulation()
    
    print(f"\n✨ Demo Complete!")
    print(f"📁 Files created:")
    print(f"  • {analyzer.catalog_file} - Image catalog")
    print(f"  • {analyzer.analysis_file} - AI analysis results")
    print(f"  • {report_file} - Summary report")
    
    print(f"\n🚀 Next Steps:")
    print(f"  • Run the full AI analysis on all images")
    print(f"  • Integrate with Pixeltable for embedding-based search")
    print(f"  • Add more sophisticated quality metrics")
    print(f"  • Create a web interface for browsing")


if __name__ == "__main__":
    main()