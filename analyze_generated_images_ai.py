#!/usr/bin/env python3
"""
AI Analysis script for generated images.
This script can be run separately to add AI analysis to the cataloged images.
"""

import os
from pathlib import Path
from datetime import datetime
from openai import OpenAI

# Load environment variables
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

# Image analysis prompts
FREEFORM_PROMPT = """
Analyze this generated image and provide a comprehensive description. Focus on:
1. Visual elements and composition
2. Style and aesthetic qualities  
3. Creative approach and concept
4. Colors, mood, and tone
5. Potential use cases or applications

Provide a detailed, insightful analysis.
"""

FORENSIC_PROMPT = """
Provide a forensic technical analysis of this generated image:
1. Generation artifacts or technical quality indicators
2. Detailed visual inventory (objects, text, people, colors)
3. Composition and spatial analysis
4. Technical specifications visible
5. Professional quality assessment

Be specific and factual in your observations.
"""

def analyze_image_with_gpt4o(image_path: str, prompt: str) -> str:
    """Analyze image using GPT-4o vision model."""
    try:
        with open(image_path, 'rb') as image_file:
            import base64
            image_data = base64.b64encode(image_file.read()).decode('utf-8')
        
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_data}"}},
                    ],
                }
            ],
            max_tokens=1000,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error analyzing image: {e}"

# Catalog of images to analyze
images_to_analyze = [{'image_id': '057d4cd7-2506-4836-8613-68b80a78fc55', 'filename': '3923837c-e3d0-4309-a51c-46f3f4b8190f.jpg', 'file_path': '/Users/aj/Desktop/vibriance/share/3923837c-e3d0-4309-a51c-46f3f4b8190f.jpg', 'file_size_bytes': 594566, 'file_extension': '.jpg', 'creation_date': '2025-08-11T18:16:16.352334', 'collection_date': '2025-08-12T18:44:56.920247', 'generation_tool': 'Unknown', 'themes': [], 'status': 'active', 'metadata': {'import_timestamp': '2025-08-12T18:44:56.920248', 'import_source': 'vibriance_share_directory', 'original_directory': '/Users/aj/Desktop/vibriance/share', 'batch_name': 'vibriance_batch_20250812_184456'}}, {'image_id': '2278e48d-1330-4b7c-a70c-964260a32196', 'filename': '87_tmpdi77pdw9.jpg', 'file_path': '/Users/aj/Desktop/vibriance/share/87_tmpdi77pdw9.jpg', 'file_size_bytes': 646236, 'file_extension': '.jpg', 'creation_date': '2025-08-11T18:16:16.239300', 'collection_date': '2025-08-12T18:44:56.920421', 'generation_tool': 'Unknown', 'themes': [], 'status': 'active', 'metadata': {'import_timestamp': '2025-08-12T18:44:56.920421', 'import_source': 'vibriance_share_directory', 'original_directory': '/Users/aj/Desktop/vibriance/share', 'batch_name': 'vibriance_batch_20250812_184456'}}, {'image_id': '95c31eff-5376-4e0b-8d68-bc57ff0014e6', 'filename': '84_tmp90pilicb.jpg', 'file_path': '/Users/aj/Desktop/vibriance/share/84_tmp90pilicb.jpg', 'file_size_bytes': 511120, 'file_extension': '.jpg', 'creation_date': '2025-08-11T18:16:16.215204', 'collection_date': '2025-08-12T18:44:56.920454', 'generation_tool': 'Unknown', 'themes': [], 'status': 'active', 'metadata': {'import_timestamp': '2025-08-12T18:44:56.920454', 'import_source': 'vibriance_share_directory', 'original_directory': '/Users/aj/Desktop/vibriance/share', 'batch_name': 'vibriance_batch_20250812_184456'}}, {'image_id': 'd36c1851-8d2b-419e-9b88-77bae3e189cf', 'filename': '88_tmpng07raod.jpg', 'file_path': '/Users/aj/Desktop/vibriance/share/88_tmpng07raod.jpg', 'file_size_bytes': 674767, 'file_extension': '.jpg', 'creation_date': '2025-08-11T18:16:16.263777', 'collection_date': '2025-08-12T18:44:56.920481', 'generation_tool': 'Unknown', 'themes': [], 'status': 'active', 'metadata': {'import_timestamp': '2025-08-12T18:44:56.920482', 'import_source': 'vibriance_share_directory', 'original_directory': '/Users/aj/Desktop/vibriance/share', 'batch_name': 'vibriance_batch_20250812_184456'}}, {'image_id': '1cd203c3-57ae-4b1c-8f33-a96508147b75', 'filename': '78_tmp1wv2yvwz.jpg', 'file_path': '/Users/aj/Desktop/vibriance/share/78_tmp1wv2yvwz.jpg', 'file_size_bytes': 576316, 'file_extension': '.jpg', 'creation_date': '2025-08-11T18:16:16.166624', 'collection_date': '2025-08-12T18:44:56.920504', 'generation_tool': 'Unknown', 'themes': [], 'status': 'active', 'metadata': {'import_timestamp': '2025-08-12T18:44:56.920505', 'import_source': 'vibriance_share_directory', 'original_directory': '/Users/aj/Desktop/vibriance/share', 'batch_name': 'vibriance_batch_20250812_184456'}}, {'image_id': '3f4009f6-d502-4da8-af06-133318bea195', 'filename': '72_tmppx3elmc8.jpg', 'file_path': '/Users/aj/Desktop/vibriance/share/72_tmppx3elmc8.jpg', 'file_size_bytes': 454476, 'file_extension': '.jpg', 'creation_date': '2025-08-11T18:16:16.119472', 'collection_date': '2025-08-12T18:44:56.920526', 'generation_tool': 'Unknown', 'themes': [], 'status': 'active', 'metadata': {'import_timestamp': '2025-08-12T18:44:56.920527', 'import_source': 'vibriance_share_directory', 'original_directory': '/Users/aj/Desktop/vibriance/share', 'batch_name': 'vibriance_batch_20250812_184456'}}, {'image_id': '26280589-09da-45fd-8602-f13039611171', 'filename': 'vib_004_handwritten_note_flux-1.1-pro_20250810_162953.jpg', 'file_path': '/Users/aj/Desktop/vibriance/share/vib_004_handwritten_note_flux-1.1-pro_20250810_162953.jpg', 'file_size_bytes': 423377, 'file_extension': '.jpg', 'creation_date': '2025-08-11T18:16:16.429498', 'collection_date': '2025-08-12T18:44:56.920548', 'generation_tool': 'Flux', 'themes': ['handwritten', 'vibriance_style'], 'status': 'active', 'metadata': {'import_timestamp': '2025-08-12T18:44:56.920549', 'import_source': 'vibriance_share_directory', 'original_directory': '/Users/aj/Desktop/vibriance/share', 'batch_name': 'vibriance_batch_20250812_184456'}}, {'image_id': '61cb6922-360b-4e88-aa52-00e9c47f4f2c', 'filename': 'fd511f1e-4137-4600-a520-7fa73aa26b80.jpg', 'file_path': '/Users/aj/Desktop/vibriance/share/fd511f1e-4137-4600-a520-7fa73aa26b80.jpg', 'file_size_bytes': 543289, 'file_extension': '.jpg', 'creation_date': '2025-08-11T18:16:16.375764', 'collection_date': '2025-08-12T18:44:56.920570', 'generation_tool': 'Unknown', 'themes': [], 'status': 'active', 'metadata': {'import_timestamp': '2025-08-12T18:44:56.920570', 'import_source': 'vibriance_share_directory', 'original_directory': '/Users/aj/Desktop/vibriance/share', 'batch_name': 'vibriance_batch_20250812_184456'}}, {'image_id': 'fb30c548-9c27-4344-a4c2-45e06330cdfa', 'filename': 'pattern_interrupt_texture_14_flux-1.1-pro_20250811_135532.jpg', 'file_path': '/Users/aj/Desktop/vibriance/share/pattern_interrupt_texture_14_flux-1.1-pro_20250811_135532.jpg', 'file_size_bytes': 326940, 'file_extension': '.jpg', 'creation_date': '2025-08-11T18:16:16.392151', 'collection_date': '2025-08-12T18:44:56.920592', 'generation_tool': 'Flux', 'themes': ['texture', 'pattern_interrupt'], 'status': 'active', 'metadata': {'import_timestamp': '2025-08-12T18:44:56.920593', 'import_source': 'vibriance_share_directory', 'original_directory': '/Users/aj/Desktop/vibriance/share', 'batch_name': 'vibriance_batch_20250812_184456'}}, {'image_id': '85832d36-b018-45af-ae8f-acdaa0eadb3c', 'filename': '70_tmp22ji68gi.jpg', 'file_path': '/Users/aj/Desktop/vibriance/share/70_tmp22ji68gi.jpg', 'file_size_bytes': 643847, 'file_extension': '.jpg', 'creation_date': '2025-08-11T18:16:16.098077', 'collection_date': '2025-08-12T18:44:56.920613', 'generation_tool': 'Unknown', 'themes': [], 'status': 'active', 'metadata': {'import_timestamp': '2025-08-12T18:44:56.920613', 'import_source': 'vibriance_share_directory', 'original_directory': '/Users/aj/Desktop/vibriance/share', 'batch_name': 'vibriance_batch_20250812_184456'}}, {'image_id': '8f2d0a39-3442-45af-9ddf-6f91ee919908', 'filename': '676f0a0f-651d-42e8-8b9b-1ec471a2b7fc.jpg', 'file_path': '/Users/aj/Desktop/vibriance/share/676f0a0f-651d-42e8-8b9b-1ec471a2b7fc.jpg', 'file_size_bytes': 492224, 'file_extension': '.jpg', 'creation_date': '2025-08-11T18:16:16.314711', 'collection_date': '2025-08-12T18:44:56.920634', 'generation_tool': 'Unknown', 'themes': [], 'status': 'active', 'metadata': {'import_timestamp': '2025-08-12T18:44:56.920635', 'import_source': 'vibriance_share_directory', 'original_directory': '/Users/aj/Desktop/vibriance/share', 'batch_name': 'vibriance_batch_20250812_184456'}}, {'image_id': 'a15de977-4eb3-4b18-9dc7-0d5c86075b93', 'filename': '95_tmp2gja1pps.jpg', 'file_path': '/Users/aj/Desktop/vibriance/share/95_tmp2gja1pps.jpg', 'file_size_bytes': 815598, 'file_extension': '.jpg', 'creation_date': '2025-08-11T18:16:16.291646', 'collection_date': '2025-08-12T18:44:56.920655', 'generation_tool': 'Unknown', 'themes': [], 'status': 'active', 'metadata': {'import_timestamp': '2025-08-12T18:44:56.920655', 'import_source': 'vibriance_share_directory', 'original_directory': '/Users/aj/Desktop/vibriance/share', 'batch_name': 'vibriance_batch_20250812_184456'}}, {'image_id': '3f811acf-57e0-435a-80a1-e3412be9c694', 'filename': '38_tmpfsr5r8rh.jpg', 'file_path': '/Users/aj/Desktop/vibriance/share/38_tmpfsr5r8rh.jpg', 'file_size_bytes': 562197, 'file_extension': '.jpg', 'creation_date': '2025-08-11T18:16:16.014984', 'collection_date': '2025-08-12T18:44:56.920675', 'generation_tool': 'Unknown', 'themes': [], 'status': 'active', 'metadata': {'import_timestamp': '2025-08-12T18:44:56.920676', 'import_source': 'vibriance_share_directory', 'original_directory': '/Users/aj/Desktop/vibriance/share', 'batch_name': 'vibriance_batch_20250812_184456'}}, {'image_id': '494a2d7c-b451-4cf6-bba8-0a747b320042', 'filename': '68_tmpsjk4i5z_.jpg', 'file_path': '/Users/aj/Desktop/vibriance/share/68_tmpsjk4i5z_.jpg', 'file_size_bytes': 639326, 'file_extension': '.jpg', 'creation_date': '2025-08-11T18:16:16.061397', 'collection_date': '2025-08-12T18:44:56.920696', 'generation_tool': 'Unknown', 'themes': [], 'status': 'active', 'metadata': {'import_timestamp': '2025-08-12T18:44:56.920696', 'import_source': 'vibriance_share_directory', 'original_directory': '/Users/aj/Desktop/vibriance/share', 'batch_name': 'vibriance_batch_20250812_184456'}}, {'image_id': '5d044ffb-6242-4147-b799-691981adfb47', 'filename': '60_tmp_43zy2a4.jpg', 'file_path': '/Users/aj/Desktop/vibriance/share/60_tmp_43zy2a4.jpg', 'file_size_bytes': 515674, 'file_extension': '.jpg', 'creation_date': '2025-08-11T18:16:16.036555', 'collection_date': '2025-08-12T18:44:56.920715', 'generation_tool': 'Unknown', 'themes': [], 'status': 'active', 'metadata': {'import_timestamp': '2025-08-12T18:44:56.920716', 'import_source': 'vibriance_share_directory', 'original_directory': '/Users/aj/Desktop/vibriance/share', 'batch_name': 'vibriance_batch_20250812_184456'}}, {'image_id': 'f5cbf28a-5376-49d9-a40c-ca847b6409ab', 'filename': '75_tmpn4nhoqmh.jpg', 'file_path': '/Users/aj/Desktop/vibriance/share/75_tmpn4nhoqmh.jpg', 'file_size_bytes': 598993, 'file_extension': '.jpg', 'creation_date': '2025-08-11T18:16:16.143597', 'collection_date': '2025-08-12T18:44:56.920735', 'generation_tool': 'Unknown', 'themes': [], 'status': 'active', 'metadata': {'import_timestamp': '2025-08-12T18:44:56.920736', 'import_source': 'vibriance_share_directory', 'original_directory': '/Users/aj/Desktop/vibriance/share', 'batch_name': 'vibriance_batch_20250812_184456'}}, {'image_id': 'aee00c0d-9eff-4aa1-931e-6be2ceda2966', 'filename': 'pattern_interrupt_texture_14_gpt-image-1_20250811_135641.jpg', 'file_path': '/Users/aj/Desktop/vibriance/share/pattern_interrupt_texture_14_gpt-image-1_20250811_135641.jpg', 'file_size_bytes': 358283, 'file_extension': '.jpg', 'creation_date': '2025-08-11T18:16:16.411045', 'collection_date': '2025-08-12T18:44:56.920756', 'generation_tool': 'DALL-E', 'themes': ['texture', 'pattern_interrupt'], 'status': 'active', 'metadata': {'import_timestamp': '2025-08-12T18:44:56.920757', 'import_source': 'vibriance_share_directory', 'original_directory': '/Users/aj/Desktop/vibriance/share', 'batch_name': 'vibriance_batch_20250812_184456'}}, {'image_id': '5c3bf223-a14d-4e22-a48c-1b3cb16406c3', 'filename': '82_tmpxw5pumn2.jpg', 'file_path': '/Users/aj/Desktop/vibriance/share/82_tmpxw5pumn2.jpg', 'file_size_bytes': 712363, 'file_extension': '.jpg', 'creation_date': '2025-08-11T18:16:16.193265', 'collection_date': '2025-08-12T18:44:56.920776', 'generation_tool': 'Unknown', 'themes': [], 'status': 'active', 'metadata': {'import_timestamp': '2025-08-12T18:44:56.920777', 'import_source': 'vibriance_share_directory', 'original_directory': '/Users/aj/Desktop/vibriance/share', 'batch_name': 'vibriance_batch_20250812_184456'}}, {'image_id': '181318c9-231d-4530-8ced-2d9939a26e23', 'filename': 'vib_014_water_splash_gpt-image-1_20250810_165801.jpg', 'file_path': '/Users/aj/Desktop/vibriance/share/vib_014_water_splash_gpt-image-1_20250810_165801.jpg', 'file_size_bytes': 505658, 'file_extension': '.jpg', 'creation_date': '2025-08-11T18:16:16.451031', 'collection_date': '2025-08-12T18:44:56.920795', 'generation_tool': 'DALL-E', 'themes': ['water_splash', 'vibriance_style'], 'status': 'active', 'metadata': {'import_timestamp': '2025-08-12T18:44:56.920796', 'import_source': 'vibriance_share_directory', 'original_directory': '/Users/aj/Desktop/vibriance/share', 'batch_name': 'vibriance_batch_20250812_184456'}}, {'image_id': '254ab056-1d90-4984-94f2-065671d207f5', 'filename': '25_tmphii_6do4.jpg', 'file_path': '/Users/aj/Desktop/vibriance/share/25_tmphii_6do4.jpg', 'file_size_bytes': 705769, 'file_extension': '.jpg', 'creation_date': '2025-08-11T18:16:15.978669', 'collection_date': '2025-08-12T18:44:56.920877', 'generation_tool': 'Unknown', 'themes': [], 'status': 'active', 'metadata': {'import_timestamp': '2025-08-12T18:44:56.920878', 'import_source': 'vibriance_share_directory', 'original_directory': '/Users/aj/Desktop/vibriance/share', 'batch_name': 'vibriance_batch_20250812_184456'}}]

if __name__ == "__main__":
    print("Starting AI analysis of generated images...")
    
    for i, record in enumerate(images_to_analyze):
        print(f"\nAnalyzing {i+1}/{len(images_to_analyze)}: {record['filename']}")
        
        if not Path(record['file_path']).exists():
            print(f"  File not found: {record['file_path']}")
            continue
        
        # Freeform analysis
        freeform_analysis = analyze_image_with_gpt4o(record['file_path'], FREEFORM_PROMPT)
        record['ai_analysis'] = {
            'freeform_description': freeform_analysis,
            'analysis_date': datetime.now().isoformat()
        }
        
        # Forensic analysis  
        forensic_analysis = analyze_image_with_gpt4o(record['file_path'], FORENSIC_PROMPT)
        record['ai_analysis']['forensic_analysis'] = forensic_analysis
        
        print(f"  ✅ Analysis complete for {record['filename']}")
    
    # Save updated catalog with AI analysis
    import json
    with open('generated_images_with_ai_analysis.json', 'w') as f:
        json.dump(images_to_analyze, f, indent=2, default=str)
    
    print("\n🎉 AI analysis complete! Results saved to generated_images_with_ai_analysis.json")
