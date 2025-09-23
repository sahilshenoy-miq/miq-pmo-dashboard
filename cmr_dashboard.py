import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta, date
import numpy as np

# Page configuration
st.set_page_config(
    page_title="CMR Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional styling with carousel
st.markdown("""
    <style>
    .metric-card {
        background-color: #f0f2f6;
        border: 1px solid #e0e0e0;
        border-radius: 10px;
        padding: 20px;
        margin: 10px 0;
    }
    .stMetric {
        background-color: white;
        border: 1px solid #e0e0e0;
        border-radius: 8px;
        padding: 16px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .stMetric > div {
        color: #1f2937 !important;
    }
    .stMetric label {
        color: #374151 !important;
        font-weight: 600 !important;
    }
    .stMetric .metric-value {
        color: #111827 !important;
        font-weight: 700 !important;
    }
    [data-testid="metric-container"] {
        background-color: #f8fafc;
        border: 1px solid #e2e8f0;
        padding: 1rem;
        border-radius: 0.5rem;
        box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1);
    }
    [data-testid="metric-container"] > div {
        color: #1e293b !important;
    }
    [data-testid="metric-container"] label {
        color: #475569 !important;
        font-size: 0.875rem !important;
        font-weight: 500 !important;
    }
    [data-testid="metric-container"] [data-testid="metric-value"] {
        color: #0f172a !important;
        font-size: 1.875rem !important;
        font-weight: 700 !important;
    }
    
    /* Enhanced visibility for all metric text */
    .stMetric * {
        color: #111827 !important;
    }
    [data-testid="stMetricValue"] {
        color: #000000 !important;
        font-weight: 800 !important;
        text-shadow: 0 0 1px rgba(0,0,0,0.5);
    }
    [data-testid="stMetricLabel"] {
        color: #374151 !important;
        font-weight: 600 !important;
    }
    
    /* Carousel Styles */
    .kpi-carousel {
        position: relative;
        width: 100%;
        overflow: hidden;
        border-radius: 12px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 16px 20px;
        margin: 20px 0;
    }
    .carousel-card {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        min-height: 160px;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    .kpi-content {
        display: flex;
        align-items: center;
        gap: 16px;
        width: 100%;
        max-width: 400px;
    }
    .kpi-icon {
        font-size: 32px;
        line-height: 1;
        width: 40px;
        text-align: center;
        flex-shrink: 0;
    }
    .kpi-text {
        display: flex;
        flex-direction: column;
        align-items: flex-start;
        gap: 6px;
        flex-grow: 1;
    }
    .kpi-label {
        color: #475569 !important;
        font-weight: 600;
        font-size: 14px;
        line-height: 1.1;
        letter-spacing: 0.2px;
        white-space: nowrap;
        margin: 0;
    }
    .kpi-value {
        color: #0f172a !important;
        font-weight: 800;
        font-size: clamp(28px, 5vw, 42px);
        line-height: 1.05;
        font-variant-numeric: tabular-nums;
        white-space: nowrap;
        margin: 0;
        text-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .carousel-navigation {
        display: flex;
        justify-content: center;
        align-items: center;
        margin-top: 15px;
        gap: 15px;
    }
    .nav-button {
        background: rgba(255, 255, 255, 0.9);
        border: none;
        border-radius: 50%;
        width: 40px;
        height: 40px;
        cursor: pointer;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 18px;
        color: #374151;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        transition: all 0.3s ease;
    }
    .nav-button:hover {
        background: white;
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 0, 0, 0.2);
    }
    .carousel-indicators {
        display: flex;
        gap: 8px;
    }
    .indicator {
        width: 10px;
        height: 10px;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.5);
        cursor: pointer;
        transition: all 0.3s ease;
    }
    .indicator.active {
        background: white;
        transform: scale(1.2);
    }
    </style>
""", unsafe_allow_html=True)

def generate_sample_data():
    """Generate sample CMR data for testing"""
    np.random.seed(42)
    
    # Define possible values
    statuses = ['Approved', 'Pending', 'Rejected', 'Closed']
    change_types = ['Infrastructure', 'Release', 'Security', 'Configuration', 'Emergency']
    owners = ['Team Alpha', 'Team Beta', 'Team Gamma', 'Team Delta', 'Team Echo']
    
    # Generate 500 sample records
    n_records = 500
    
    # Generate dates over the last 12 months
    end_date = datetime.now()
    start_date = end_date - timedelta(days=365)
    
    data = []
    for i in range(n_records):
        created_date = start_date + timedelta(days=np.random.randint(0, 365))
        
        # Some records are closed, some aren't
        if np.random.random() > 0.3:  # 70% are closed
            closed_date = created_date + timedelta(hours=np.random.randint(1, 720))  # 1 hour to 30 days
            duration = (closed_date - created_date).total_seconds() / 3600  # in hours
            status = np.random.choice(['Approved', 'Closed'], p=[0.3, 0.7])
        else:  # 30% are still open
            closed_date = None
            duration = None
            status = np.random.choice(['Pending', 'Rejected'], p=[0.8, 0.2])
        
        data.append({
            'id': f'CMR-{i+1:04d}',
            'status': status,
            'change_type': np.random.choice(change_types),
            'owner': np.random.choice(owners),
            'created_date': created_date,
            'closed_date': closed_date,
            'duration': duration
        })
    
    df = pd.DataFrame(data)
    # Ensure datetime columns are properly typed
    df['created_date'] = pd.to_datetime(df['created_date'])
    df['closed_date'] = pd.to_datetime(df['closed_date'])
    return df

def calculate_metrics(df):
    """Calculate key metrics from the dataframe"""
    total_cmrs = len(df)
    
    # Status counts
    status_counts = df['status'].value_counts()
    
    # Average resolution time (only for closed items with duration)
    closed_df = df[df['duration'].notna()]
    avg_resolution_hours = closed_df['duration'].mean() if len(closed_df) > 0 else 0
    avg_resolution_days = avg_resolution_hours / 24
    
    # Changes per owner
    owner_counts = df['owner'].value_counts()
    
    return {
        'total_cmrs': total_cmrs,
        'status_counts': status_counts,
        'avg_resolution_hours': avg_resolution_hours,
        'avg_resolution_days': avg_resolution_days,
        'owner_counts': owner_counts
    }

def create_status_bar_chart(df):
    """Create bar chart showing CMRs by status"""
    status_counts = df['status'].value_counts()
    
    colors = {
        'Approved': '#28a745',
        'Closed': '#007bff', 
        'Pending': '#ffc107',
        'Rejected': '#dc3545'
    }
    
    fig = px.bar(
        x=status_counts.index,
        y=status_counts.values,
        title="CMRs by Status",
        labels={'x': 'Status', 'y': 'Count'},
        color=status_counts.index,
        color_discrete_map=colors
    )
    
    fig.update_layout(
        showlegend=False,
        title_font_size=16,
        height=400
    )
    
    return fig

def create_trend_chart(df):
    """Create line chart showing trends of created vs closed over time"""
    # Group by month
    df['created_month'] = df['created_date'].dt.to_period('M')
    created_counts = df.groupby('created_month').size()
    
    # For closed items
    closed_df = df[df['closed_date'].notna()].copy()
    closed_df['closed_month'] = closed_df['closed_date'].dt.to_period('M')
    closed_counts = closed_df.groupby('closed_month').size()
    
    # Create combined dataframe
    months = pd.period_range(start=df['created_date'].min().to_period('M'),
                           end=df['created_date'].max().to_period('M'), freq='M')
    
    trend_data = pd.DataFrame(index=months)
    trend_data['Created'] = created_counts.reindex(months, fill_value=0)
    trend_data['Closed'] = closed_counts.reindex(months, fill_value=0)
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=[str(m) for m in trend_data.index],
        y=trend_data['Created'],
        mode='lines+markers',
        name='Created',
        line=dict(color='#007bff', width=2)
    ))
    
    fig.add_trace(go.Scatter(
        x=[str(m) for m in trend_data.index],
        y=trend_data['Closed'],
        mode='lines+markers',
        name='Closed',
        line=dict(color='#28a745', width=2)
    ))
    
    fig.update_layout(
        title="CMR Trends: Created vs Closed Over Time",
        xaxis_title="Month",
        yaxis_title="Count",
        title_font_size=16,
        height=400,
        hovermode='x unified'
    )
    
    return fig

def create_change_type_pie_chart(df):
    """Create pie chart showing distribution of change types"""
    type_counts = df['change_type'].value_counts()
    
    fig = px.pie(
        values=type_counts.values,
        names=type_counts.index,
        title="Distribution of Change Types"
    )
    
    fig.update_layout(
        title_font_size=16,
        height=400
    )
    
    return fig

def main():
    # App title
    st.title("📊 Change Management Request (CMR) Dashboard")
    st.markdown("---")
    
    # Load data (in production, replace this with your actual data loading)
    try:
        # Try to load actual data - replace this with your data source
        # df = your_data_loading_function()
        df = None  # Placeholder for actual data
        
        if df is None or df.empty:
            st.info("No data found. Using sample data for demonstration.")
            df = generate_sample_data()
    except:
        st.info("Using sample data for demonstration.")
        df = generate_sample_data()
    
    # Sidebar filters
    st.sidebar.title("🎛️ Dashboard Filters")
    st.sidebar.markdown("---")
    
    # Date range filter
    min_date = df['created_date'].min().date()
    max_date = df['created_date'].max().date()
    
    date_range = st.sidebar.date_input(
        "📅 Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )
    
    # Owner/Team filter
    all_owners = df['owner'].unique().tolist()
    selected_owners = st.sidebar.multiselect(
        "👥 Select Owner/Team",
        options=all_owners,
        default=all_owners
    )
    
    # Change type filter
    all_types = df['change_type'].unique().tolist()
    selected_types = st.sidebar.multiselect(
        "🔧 Select Change Type",
        options=all_types,
        default=all_types
    )
    
    # Status filter
    all_statuses = df['status'].unique().tolist()
    selected_statuses = st.sidebar.multiselect(
        "📋 Select Status",
        options=all_statuses,
        default=all_statuses
    )
    
    # Apply filters
    if len(date_range) == 2:
        start_date, end_date = date_range
        mask = (df['created_date'].dt.date >= start_date) & (df['created_date'].dt.date <= end_date)
        filtered_df = df[mask]
    else:
        filtered_df = df
    
    # Apply individual filters
    if selected_owners:
        filtered_df = filtered_df[filtered_df['owner'].isin(selected_owners)]
    if selected_types:
        filtered_df = filtered_df[filtered_df['change_type'].isin(selected_types)]
    if selected_statuses:
        filtered_df = filtered_df[filtered_df['status'].isin(selected_statuses)]
    
    # Calculate metrics
    metrics = calculate_metrics(filtered_df)
    
    # Display KPI carousel
    st.subheader("📈 Key Performance Indicators")
    
    # Initialize session state for carousel
    if 'carousel_index' not in st.session_state:
        st.session_state.carousel_index = 0
    
    # Prepare KPI data
    kpi_data = [
        {"label": "Total CMRs", "value": f"{metrics['total_cmrs']:,}", "icon": "📊"},
        {"label": "Approved", "value": f"{metrics['status_counts'].get('Approved', 0):,}", "icon": "✅"},
        {"label": "Pending", "value": f"{metrics['status_counts'].get('Pending', 0):,}", "icon": "⏳"},
        {"label": "Closed", "value": f"{metrics['status_counts'].get('Closed', 0):,}", "icon": "🔒"},
        {"label": "Rejected", "value": f"{metrics['status_counts'].get('Rejected', 0):,}", "icon": "❌"},
        {"label": "Avg Resolution Time", "value": f"{metrics['avg_resolution_days']:.1f} days", "icon": "⏱️"}
    ]
    
    # Display current KPI card
    current_kpi = kpi_data[st.session_state.carousel_index]
    
    # Create the carousel card with proper alignment
    carousel_html = f"""
    <div class="kpi-carousel">
        <div class="carousel-card">
            <div class="kpi-content">
                <div class="kpi-icon">{current_kpi['icon']}</div>
                <div class="kpi-text">
                    <div class="kpi-label">{current_kpi['label']}</div>
                    <div class="kpi-value">{current_kpi['value']}</div>
                </div>
            </div>
        </div>
    </div>
    """
    
    st.markdown(carousel_html, unsafe_allow_html=True)
    
    # Navigation and indicators
    nav_col1, nav_col2, nav_col3 = st.columns([1, 6, 1])
    
    with nav_col1:
        if st.button("⬅️ Previous", key="prev_kpi", use_container_width=True):
            st.session_state.carousel_index = (st.session_state.carousel_index - 1) % len(kpi_data)
            st.rerun()
    
    with nav_col2:
        # Show current position and clickable indicators
        indicator_cols = st.columns(len(kpi_data))
        for i, col in enumerate(indicator_cols):
            with col:
                if st.button(f"{i+1}", key=f"indicator_{i}", 
                           type="primary" if i == st.session_state.carousel_index else "secondary",
                           use_container_width=True):
                    st.session_state.carousel_index = i
                    st.rerun()
    
    with nav_col3:
        if st.button("Next ➡️", key="next_kpi", use_container_width=True):
            st.session_state.carousel_index = (st.session_state.carousel_index + 1) % len(kpi_data)
            st.rerun()
    
    # Show current position
    st.markdown(f"<div style='text-align: center; margin-top: 10px; color: #6b7280;'>KPI {st.session_state.carousel_index + 1} of {len(kpi_data)}: {current_kpi['label']}</div>", unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Charts section
    st.subheader("📊 Analytics")
    
    # First row of charts
    chart_col1, chart_col2 = st.columns(2)
    
    with chart_col1:
        status_chart = create_status_bar_chart(filtered_df)
        st.plotly_chart(status_chart, width='stretch')
    
    with chart_col2:
        pie_chart = create_change_type_pie_chart(filtered_df)
        st.plotly_chart(pie_chart, width='stretch')
    
    # Second row - trend chart
    trend_chart = create_trend_chart(filtered_df)
    st.plotly_chart(trend_chart, width='stretch')
    
    # Additional metrics section
    st.markdown("---")
    st.subheader("📋 Detailed Breakdown")
    
    detail_col1, detail_col2 = st.columns(2)
    
    with detail_col1:
        st.write("**CMRs by Owner/Team:**")
        owner_df = pd.DataFrame({
            'Owner': metrics['owner_counts'].index,
            'Count': metrics['owner_counts'].values
        })
        st.dataframe(owner_df, width='stretch')
    
    with detail_col2:
        st.write("**Status Distribution:**")
        status_df = pd.DataFrame({
            'Status': metrics['status_counts'].index,
            'Count': metrics['status_counts'].values,
            'Percentage': (metrics['status_counts'].values / metrics['total_cmrs'] * 100).round(1)
        })
        st.dataframe(status_df, width='stretch')
    
    # Data table section
    st.markdown("---")
    st.subheader("📄 Raw Data")
    
    # Show sample of filtered data
    display_df = filtered_df.copy()
    display_df.loc[:, 'created_date'] = pd.to_datetime(display_df['created_date']).dt.strftime('%Y-%m-%d %H:%M')
    display_df.loc[:, 'closed_date'] = pd.to_datetime(display_df['closed_date']).dt.strftime('%Y-%m-%d %H:%M')
    display_df.loc[:, 'duration_days'] = (display_df['duration'] / 24).round(2)
    
    # Reorder columns for better display
    column_order = ['id', 'status', 'change_type', 'owner', 'created_date', 'closed_date', 'duration_days']
    display_df = display_df[column_order]
    
    st.dataframe(
        display_df,
        width='stretch',
        column_config={
            'id': 'CMR ID',
            'status': 'Status',
            'change_type': 'Change Type',
            'owner': 'Owner/Team',
            'created_date': 'Created Date',
            'closed_date': 'Closed Date',
            'duration_days': st.column_config.NumberColumn(
                'Duration (Days)',
                format="%.2f"
            )
        }
    )
    
    # Footer
    st.markdown("---")
    st.markdown("*Dashboard built with Streamlit and Plotly* | 📊 CMR Analytics v1.0")

if __name__ == "__main__":
    main()