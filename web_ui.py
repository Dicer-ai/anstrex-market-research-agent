#!/usr/bin/env python3
"""
Web UI for viewing Pixeltable competitive research data
"""

import streamlit as st
import pixeltable as pxt
import pandas as pd
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go

# Page configuration
st.set_page_config(
    page_title="Anstrex Competitive Research Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main {
        padding: 0rem 1rem;
    }
    .stMetric {
        background-color: #f0f2f6;
        padding: 10px;
        border-radius: 5px;
        margin: 5px 0;
    }
    div[data-testid="metric-container"] {
        background-color: rgba(28, 131, 225, 0.1);
        border: 2px solid rgba(28, 131, 225, 0.2);
        padding: 5% calc(1px + 1.5rem);
        border-radius: 10px;
        color: rgb(30, 103, 119);
        overflow-wrap: break-word;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def init_pixeltable():
    """Initialize Pixeltable connection"""
    pxt.init()
    return pxt.get_table('competitive_research.ads')

@st.cache_data(ttl=300)  # Cache for 5 minutes
def load_data():
    """Load data from Pixeltable"""
    ads_table = init_pixeltable()
    # Collect all data from Pixeltable
    data = ads_table.collect()
    # Convert to pandas DataFrame
    import pandas as pd
    df = pd.DataFrame(data)
    return df

def main():
    # Header
    st.title("🎯 Anstrex Competitive Research Dashboard")
    st.markdown("### Native Advertising Intelligence for Super C Serum")
    
    # Initialize Pixeltable and load data
    try:
        df = load_data()
        ads_table = init_pixeltable()
    except Exception as e:
        st.error(f"Error connecting to database: {e}")
        st.stop()
    
    # Sidebar filters
    st.sidebar.header("🔍 Filters")
    
    # Ad Strength filter
    strength_range = st.sidebar.slider(
        "Ad Strength Range",
        min_value=float(df['ad_strength'].min()),
        max_value=float(df['ad_strength'].max()),
        value=(float(df['ad_strength'].min()), float(df['ad_strength'].max())),
        step=100.0
    )
    
    # Gravity filter
    gravity_range = st.sidebar.slider(
        "Gravity Range",
        min_value=float(df['gravity'].min()),
        max_value=float(df['gravity'].max()),
        value=(float(df['gravity'].min()), float(df['gravity'].max())),
        step=10.0
    )
    
    # Category filter
    categories = df['category'].unique().tolist()
    selected_categories = st.sidebar.multiselect(
        "Categories",
        options=categories,
        default=categories
    )
    
    # Domain filter
    domains = df['landing_page_domain'].dropna().unique().tolist()
    selected_domains = st.sidebar.multiselect(
        "Landing Page Domains",
        options=domains,
        default=domains[:10] if len(domains) > 10 else domains
    )
    
    # Apply filters
    filtered_df = df[
        (df['ad_strength'] >= strength_range[0]) &
        (df['ad_strength'] <= strength_range[1]) &
        (df['gravity'] >= gravity_range[0]) &
        (df['gravity'] <= gravity_range[1]) &
        (df['category'].isin(selected_categories))
    ]
    
    if selected_domains:
        filtered_df = filtered_df[filtered_df['landing_page_domain'].isin(selected_domains)]
    
    # Main content area
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 Overview", "🏆 Top Performers", "📈 Analytics", "🔍 Search", "🖼️ Image Gallery"])
    
    with tab1:
        # Metrics row
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Ads", len(filtered_df))
        
        with col2:
            avg_strength = filtered_df['ad_strength'].mean()
            st.metric("Avg Ad Strength", f"{avg_strength:.0f}")
        
        with col3:
            avg_gravity = filtered_df['gravity'].mean()
            st.metric("Avg Gravity", f"{avg_gravity:.0f}")
        
        with col4:
            unique_domains = filtered_df['landing_page_domain'].nunique()
            st.metric("Unique Domains", unique_domains)
        
        # Performance scatter plot
        st.subheader("📊 Ad Performance Distribution")
        
        fig = px.scatter(
            filtered_df,
            x='ad_strength',
            y='gravity',
            size='ad_strength',
            color='category',
            hover_data=['creative_title', 'landing_page_domain'],
            title="Ad Strength vs Gravity",
            labels={'ad_strength': 'Ad Strength', 'gravity': 'Gravity'},
            height=500
        )
        
        fig.update_layout(
            xaxis_title="Ad Strength",
            yaxis_title="Gravity",
            showlegend=True,
            legend=dict(
                orientation="v",
                yanchor="top",
                y=1,
                xanchor="left",
                x=1.02
            )
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Category distribution
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📂 Category Distribution")
            category_counts = filtered_df['category'].value_counts()
            
            fig_pie = px.pie(
                values=category_counts.values,
                names=category_counts.index,
                title="Ads by Category",
                height=400
            )
            st.plotly_chart(fig_pie, use_container_width=True)
        
        with col2:
            st.subheader("🌐 Top Landing Domains")
            domain_counts = filtered_df['landing_page_domain'].value_counts().head(10)
            
            fig_bar = px.bar(
                x=domain_counts.values,
                y=domain_counts.index,
                orientation='h',
                title="Top 10 Landing Page Domains",
                labels={'x': 'Number of Ads', 'y': 'Domain'},
                height=400
            )
            st.plotly_chart(fig_bar, use_container_width=True)
    
    with tab2:
        st.subheader("🏆 Top Performing Ads")
        
        # Sorting options
        col1, col2 = st.columns([3, 1])
        with col1:
            sort_by = st.selectbox(
                "Sort by:",
                ["Ad Strength", "Gravity", "Both (Combined Score)"]
            )
        
        # Sort data based on selection
        if sort_by == "Ad Strength":
            top_ads = filtered_df.nlargest(20, 'ad_strength')
        elif sort_by == "Gravity":
            top_ads = filtered_df.nlargest(20, 'gravity')
        else:
            filtered_df['combined_score'] = filtered_df['ad_strength'] * 0.7 + filtered_df['gravity'] * 0.3
            top_ads = filtered_df.nlargest(20, 'combined_score')
        
        # Display top ads
        for idx, row in top_ads.iterrows():
            with st.expander(f"**{row['creative_title'][:80]}...**" if len(str(row['creative_title'])) > 80 else f"**{row['creative_title']}**"):
                col1, col2, col3 = st.columns([2, 1, 1])
                
                with col1:
                    st.write(f"**Creative ID:** {row['creative_id']}")
                    st.write(f"**Category:** {row['category']}")
                    st.write(f"**Domain:** {row['landing_page_domain']}")
                    if pd.notna(row['landing_page_url']):
                        st.write(f"**URL:** {row['landing_page_url'][:50]}...")
                
                with col2:
                    st.metric("Ad Strength", f"{row['ad_strength']:.0f}")
                    st.metric("Gravity", f"{row['gravity']:.0f}")
                
                with col3:
                    if pd.notna(row['first_seen']):
                        st.write(f"**First Seen:** {row['first_seen']}")
                    if pd.notna(row['last_seen']):
                        st.write(f"**Last Seen:** {row['last_seen']}")
                
                # Display image if path exists
                if pd.notna(row.get('local_image_path')) and row['local_image_path']:
                    try:
                        st.image(row['local_image_path'], caption="Ad Creative", use_column_width=True)
                    except:
                        st.info("Image not available")
    
    with tab3:
        st.subheader("📈 Performance Analytics")
        
        # Performance metrics over categories
        category_stats = filtered_df.groupby('category').agg({
            'ad_strength': ['mean', 'max', 'count'],
            'gravity': ['mean', 'max']
        }).round(0)
        
        category_stats.columns = ['Avg Strength', 'Max Strength', 'Count', 'Avg Gravity', 'Max Gravity']
        category_stats = category_stats.sort_values('Avg Strength', ascending=False)
        
        st.write("### Category Performance Statistics")
        st.dataframe(category_stats, use_container_width=True)
        
        # Correlation analysis
        st.write("### Correlation Analysis")
        
        correlation = filtered_df[['ad_strength', 'gravity']].corr()
        
        fig_corr = go.Figure(data=go.Heatmap(
            z=correlation.values,
            x=correlation.columns,
            y=correlation.columns,
            colorscale='RdBu',
            zmid=0,
            text=correlation.values,
            texttemplate='%{text:.2f}',
            textfont={"size": 12},
            colorbar=dict(title="Correlation")
        ))
        
        fig_corr.update_layout(
            title="Correlation Matrix",
            height=400,
            width=500
        )
        
        col1, col2 = st.columns([1, 1])
        with col1:
            st.plotly_chart(fig_corr, use_container_width=True)
        
        with col2:
            # Distribution plots
            st.write("### Ad Strength Distribution")
            fig_hist = px.histogram(
                filtered_df,
                x='ad_strength',
                nbins=30,
                title="Ad Strength Distribution",
                labels={'ad_strength': 'Ad Strength', 'count': 'Number of Ads'}
            )
            st.plotly_chart(fig_hist, use_container_width=True)
    
    with tab4:
        st.subheader("🔍 Search Ads")
        
        # Search functionality
        search_term = st.text_input("Search in creative titles:", placeholder="Enter keywords...")
        
        if search_term:
            search_results = filtered_df[
                filtered_df['creative_title'].str.contains(search_term, case=False, na=False)
            ]
            
            st.write(f"Found {len(search_results)} ads matching '{search_term}'")
            
            if not search_results.empty:
                # Display search results
                display_columns = ['creative_title', 'ad_strength', 'gravity', 'category', 'landing_page_domain']
                st.dataframe(
                    search_results[display_columns].sort_values('ad_strength', ascending=False),
                    use_container_width=True
                )
            else:
                st.info("No ads found matching your search criteria.")
        
        # Advanced search
        with st.expander("Advanced Search Options"):
            col1, col2 = st.columns(2)
            
            with col1:
                min_strength = st.number_input("Minimum Ad Strength", value=0)
                min_gravity = st.number_input("Minimum Gravity", value=0)
            
            with col2:
                search_category = st.selectbox("Category", ["All"] + categories)
                search_domain = st.text_input("Domain contains:")
            
            if st.button("Apply Advanced Search"):
                advanced_results = filtered_df.copy()
                
                if min_strength > 0:
                    advanced_results = advanced_results[advanced_results['ad_strength'] >= min_strength]
                
                if min_gravity > 0:
                    advanced_results = advanced_results[advanced_results['gravity'] >= min_gravity]
                
                if search_category != "All":
                    advanced_results = advanced_results[advanced_results['category'] == search_category]
                
                if search_domain:
                    advanced_results = advanced_results[
                        advanced_results['landing_page_domain'].str.contains(search_domain, case=False, na=False)
                    ]
                
                st.write(f"Found {len(advanced_results)} ads matching criteria")
                
                if not advanced_results.empty:
                    st.dataframe(
                        advanced_results[['creative_title', 'ad_strength', 'gravity', 'category', 'landing_page_domain']],
                        use_container_width=True
                    )
    
    with tab5:
        st.subheader("🖼️ Image Gallery")
        
        # Filter ads with images
        ads_with_images = filtered_df[filtered_df['local_image_path'].notna() & (filtered_df['local_image_path'] != '')]
        
        if ads_with_images.empty:
            st.info("No images available for the selected filters.")
        else:
            # Image gallery settings
            cols_per_row = st.slider("Images per row:", min_value=1, max_value=5, value=3)
            
            # Sort options for gallery
            gallery_sort = st.selectbox(
                "Sort gallery by:",
                ["Ad Strength (High to Low)", "Gravity (High to Low)", "Random"]
            )
            
            if gallery_sort == "Ad Strength (High to Low)":
                ads_with_images = ads_with_images.sort_values('ad_strength', ascending=False)
            elif gallery_sort == "Gravity (High to Low)":
                ads_with_images = ads_with_images.sort_values('gravity', ascending=False)
            else:
                ads_with_images = ads_with_images.sample(frac=1)  # Random shuffle
            
            # Display images in grid
            for i in range(0, len(ads_with_images), cols_per_row):
                cols = st.columns(cols_per_row)
                
                for j, col in enumerate(cols):
                    if i + j < len(ads_with_images):
                        row = ads_with_images.iloc[i + j]
                        
                        with col:
                            try:
                                st.image(row['local_image_path'], use_column_width=True)
                                title = row['creative_title'][:30] + '...' if len(str(row['creative_title'])) > 30 else row['creative_title']
                                st.caption(f"**{title}**")
                                st.caption(f"Strength: {row['ad_strength']:.0f} | Gravity: {row['gravity']:.0f}")
                            except:
                                st.error("Image not found")
    
    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center'>
            <p>🚀 Powered by Pixeltable & Anstrex | Last updated: {}</p>
        </div>
        """.format(datetime.now().strftime("%Y-%m-%d %H:%M")),
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()