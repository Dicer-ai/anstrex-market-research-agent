#!/usr/bin/env python3
"""
Image Analysis Web UI - Table view with images and descriptions
"""

import streamlit as st
import pixeltable as pxt
import pandas as pd
import os

# Page configuration
st.set_page_config(
    page_title="Image Analysis Dashboard",
    page_icon="🖼️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for better table styling
st.markdown("""
<style>
    .main {
        max-width: 100%;
        padding: 1rem;
    }
    .stImage {
        max-width: 300px;
    }
    .description-box {
        background-color: #1e1e1e;
        color: #ffffff;
        padding: 12px;
        border-radius: 8px;
        margin: 8px 0;
        font-size: 13px;
        line-height: 1.6;
        max-height: 300px;
        overflow-y: auto;
        border: 1px solid #333;
        font-family: 'Monaco', 'Courier New', monospace;
    }
    .forensic-box {
        background-color: #2d2d2d;
        color: #e0e0e0;
        padding: 12px;
        border-radius: 8px;
        margin: 8px 0;
        font-size: 12px;
        line-height: 1.5;
        max-height: 400px;
        overflow-y: auto;
        border: 1px solid #444;
        font-family: 'Monaco', 'Courier New', monospace;
    }
    .description-box::-webkit-scrollbar,
    .forensic-box::-webkit-scrollbar {
        width: 8px;
    }
    .description-box::-webkit-scrollbar-track,
    .forensic-box::-webkit-scrollbar-track {
        background: #1a1a1a;
    }
    .description-box::-webkit-scrollbar-thumb,
    .forensic-box::-webkit-scrollbar-thumb {
        background: #555;
        border-radius: 4px;
    }
    .description-box::-webkit-scrollbar-thumb:hover,
    .forensic-box::-webkit-scrollbar-thumb:hover {
        background: #777;
    }
    h1 {
        color: #1f77b4;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def init_pixeltable():
    """Initialize Pixeltable connection"""
    pxt.init()
    # Try tables in order of preference
    tables_to_try = [
        'competitive_research.ads_complete_final',
        'competitive_research.ads_final',
        'competitive_research.ads_complete', 
        'competitive_research.ads_with_descriptions',
        'competitive_research.ads'
    ]
    
    for table_name in tables_to_try:
        try:
            return pxt.get_table(table_name)
        except:
            continue
    
    # If none found, raise error
    raise Exception("No ads table found in database")

@st.cache_data(ttl=300)
def load_data():
    """Load data from Pixeltable"""
    ads_table = init_pixeltable()
    
    # Get all data first
    data = ads_table.collect()
    df = pd.DataFrame(data)
    
    # Check which columns exist
    has_freeform = 'image_description_freeform' in df.columns
    has_forensic = 'image_description_forensic' in df.columns
    
    return df, has_freeform, has_forensic

def display_image(image_path, image_url):
    """Display image from local path or URL"""
    if pd.notna(image_path) and image_path and os.path.exists(image_path):
        return image_path
    elif pd.notna(image_url) and image_url:
        return image_url
    return None

def main():
    # Header
    st.title("🖼️ Image Analysis Dashboard")
    st.markdown("### Complete view of ad creatives with AI-powered descriptions")
    
    # Load data
    try:
        df, has_freeform, has_forensic = load_data()
        
        # Info bar
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Ads", len(df))
        with col2:
            st.metric("With Images", len(df[df['local_image_path'].notna()]))
        with col3:
            st.metric("Freeform Descriptions", "✅ Available" if has_freeform else "❌ Not Generated")
        with col4:
            st.metric("Forensic Analysis", "✅ Available" if has_forensic else "❌ Not Generated")
        
        if not has_freeform and not has_forensic:
            st.warning("""
            ⚠️ **AI Descriptions Not Yet Generated**
            
            To generate image descriptions:
            1. Ensure you have an OpenAI API key in your .env file
            2. Run: `python add_computed_columns.py`
            3. Wait for processing (this may take a few minutes)
            4. Refresh this page
            """)
        
        st.markdown("---")
        
        # Filters
        with st.expander("🔍 Filters", expanded=False):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                # Search in titles
                search = st.text_input("Search in titles:", "")
                if search:
                    df = df[df['creative_title'].str.contains(search, case=False, na=False)]
            
            with col2:
                # Category filter
                categories = ["All"] + sorted(df['category'].dropna().unique().tolist())
                selected_category = st.selectbox("Category:", categories)
                if selected_category != "All":
                    df = df[df['category'] == selected_category]
            
            with col3:
                # Sort by
                sort_by = st.selectbox("Sort by:", ["Ad Strength (High to Low)", "Gravity (High to Low)", "Title (A-Z)"])
                if sort_by == "Ad Strength (High to Low)":
                    df = df.sort_values('ad_strength', ascending=False)
                elif sort_by == "Gravity (High to Low)":
                    df = df.sort_values('gravity', ascending=False)
                else:
                    df = df.sort_values('creative_title')
        
        # Display options
        with st.expander("⚙️ Display Options", expanded=False):
            col1, col2, col3 = st.columns(3)
            with col1:
                show_metrics = st.checkbox("Show Performance Metrics", value=True)
            with col2:
                show_freeform = st.checkbox("Show Freeform Description", value=True, disabled=not has_freeform)
            with col3:
                show_forensic = st.checkbox("Show Forensic Analysis", value=True, disabled=not has_forensic)
        
        st.markdown("---")
        
        # Main table header
        st.subheader(f"📊 Showing {len(df)} Ads")
        
        # Display each ad as a card/row
        for idx, row in df.iterrows():
            with st.container():
                # Create columns for layout
                if show_freeform and has_freeform and show_forensic and has_forensic:
                    col1, col2, col3, col4 = st.columns([1.5, 2, 2.5, 2.5])
                elif (show_freeform and has_freeform) or (show_forensic and has_forensic):
                    col1, col2, col3 = st.columns([1.5, 2, 4])
                else:
                    col1, col2 = st.columns([1.5, 4])
                
                # Column 1: Image
                with col1:
                    image_source = display_image(row.get('local_image_path'), row.get('image_url'))
                    if image_source:
                        try:
                            st.image(image_source, use_container_width=True)
                        except:
                            st.error("Image not found")
                    else:
                        st.info("No image available")
                
                # Column 2: Basic Info
                with col2:
                    st.markdown(f"**{row['creative_title'][:100]}{'...' if len(str(row['creative_title'])) > 100 else ''}**")
                    st.caption(f"ID: {row['creative_id']}")
                    
                    if show_metrics:
                        metric_col1, metric_col2 = st.columns(2)
                        with metric_col1:
                            st.metric("Ad Strength", f"{row['ad_strength']:.0f}", label_visibility="visible")
                        with metric_col2:
                            st.metric("Gravity", f"{row['gravity']:.0f}", label_visibility="visible")
                    
                    st.caption(f"Category: {row.get('category', 'Unknown')}")
                    st.caption(f"Domain: {row.get('landing_page_domain', 'N/A')}")
                
                # Column 3: Freeform Description
                if show_freeform and has_freeform:
                    col_idx = 3 if not (show_forensic and has_forensic) else 3
                    with eval(f"col{col_idx}"):
                        st.markdown("**📝 Freeform Description:**")
                        description = row.get('image_description_freeform', 'Not available')
                        if description and description != 'Not available':
                            st.markdown(f'<div class="description-box">{description}</div>', unsafe_allow_html=True)
                        else:
                            st.info("Description not generated yet")
                
                # Column 4: Forensic Analysis
                if show_forensic and has_forensic:
                    col_idx = 4 if (show_freeform and has_freeform) else 3
                    with eval(f"col{col_idx}"):
                        st.markdown("**🔬 Forensic Analysis:**")
                        forensic = row.get('image_description_forensic', 'Not available')
                        if forensic and forensic != 'Not available':
                            # Format forensic text for better readability
                            formatted_forensic = forensic.replace('##', '**').replace('•', '- ')
                            st.markdown(f'<div class="forensic-box">{formatted_forensic}</div>', unsafe_allow_html=True)
                        else:
                            st.info("Analysis not generated yet")
                
                st.markdown("---")
        
        # Export functionality
        with st.sidebar:
            st.header("📥 Export Options")
            
            if st.button("Export to CSV"):
                csv = df.to_csv(index=False)
                st.download_button(
                    label="Download CSV",
                    data=csv,
                    file_name="image_analysis_export.csv",
                    mime="text/csv"
                )
            
            st.markdown("---")
            
            # Quick stats
            st.header("📊 Quick Stats")
            st.metric("Total Ads", len(df))
            st.metric("Avg Ad Strength", f"{df['ad_strength'].mean():.0f}")
            st.metric("Avg Gravity", f"{df['gravity'].mean():.0f}")
            st.metric("Categories", df['category'].nunique())
            
    except Exception as e:
        st.error(f"Error loading data: {e}")
        st.info("""
        **Troubleshooting:**
        1. Make sure Pixeltable data is loaded: `python load_to_pixeltable_simple.py`
        2. Check if the database is accessible
        3. Try refreshing the page
        """)

if __name__ == "__main__":
    main()