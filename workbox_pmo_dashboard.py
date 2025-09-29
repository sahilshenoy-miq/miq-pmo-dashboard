import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import numpy as np
import random

# Page configuration
st.set_page_config(page_title="Workbox PMO Dashboard",
                   page_icon="📊",
                   layout="wide",
                   initial_sidebar_state="collapsed")

# Custom CSS for professional styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1f2937;
        text-align: center;
        padding: 1rem 0;
        border-bottom: 3px solid #3b82f6;
        margin-bottom: 2rem;
    }
    .tab-header {
        font-size: 1.8rem;
        font-weight: 600;
        color: #374151;
        margin-bottom: 1.5rem;
        padding: 0.5rem 0;
        border-left: 4px solid #3b82f6;
        padding-left: 1rem;
    }
    .kpi-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 0.5rem 0;
        color: white;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .kpi-card h3 {
        color: white !important;
        font-size: 1.2rem;
        font-weight: 600;
        margin-bottom: 1rem;
        text-align: center;
    }
    .kpi-metric {
        background: rgba(255, 255, 255, 0.2);
        border-radius: 8px;
        padding: 0.5rem;
        margin: 0.3rem 0;
        text-align: center;
    }
    .kpi-metric .label {
        font-size: 0.9rem;
        color: rgba(255, 255, 255, 0.8);
        margin-bottom: 0.2rem;
    }
    .kpi-metric .value {
        font-size: 1.3rem;
        font-weight: 700;
        color: white;
    }
    /* Enhanced container styling for bordered KPI cards */
    div[data-testid="stContainer"] {
        background-color: #f8fafc;
        padding: 1rem;
        border-radius: 8px;
    }
    /* Enhanced metric styling for better visibility */
    [data-testid="metric-container"] {
        background-color: white;
        border: 1px solid #e2e8f0;
        border-radius: 6px;
        padding: 0.75rem;
        margin: 0.25rem 0;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
    }
    [data-testid="metric-container"] [data-testid="stMetricValue"] {
        color: #1f2937 !important;
        font-weight: 700 !important;
    }
    [data-testid="metric-container"] [data-testid="stMetricLabel"] {
        color: #6b7280 !important;
        font-weight: 500 !important;
    }
    .download-btn-container {
        display: flex;
        gap: 1rem;
        margin: 1rem 0;
        justify-content: center;
    }
    .stButton > button {
        background: #3b82f6;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1.5rem;
        font-weight: 600;
    }
    .stButton > button:hover {
        background: #2563eb;
    }
    </style>
""",
            unsafe_allow_html=True)


def generate_sample_data():
    """Generate sample data for all charts and tables"""
    np.random.seed(42)

    # Sample data for charts
    return {
        'capabilities': [
            'ATV', 'Management Ops', 'Data Management', 'Insight & Reporting',
            'PreCampaign', 'Optimization'
        ],
        'sub_capabilities': [
            'All', 'ATV-Postcampaign (R)', 'ATV-Precampaign',
            'Central Operations', 'Analytics'
        ],
        'issue_types': ['Bug', 'Story', 'Spike Story', 'Epic'],
        'priorities': ['Low', 'Medium', 'High', 'Critical'],
        'teams': [
            'ATV', 'Management Ops', 'Data Management', 'I&R', 'PreCampaign',
            'Optimization'
        ],
        'projects': [
            'Projectrame', 'ATV-Postcampaign(R)', 'I&R Central', 'Data Ops',
            'Analytics Hub'
        ]
    }


def create_horizontal_bar_chart():
    """Create horizontal bar chart for Product Delivery Performance"""
    categories = ['Bug', 'Story', 'Spike Story', 'Epic']
    postcampaign = [45, 120, 30, 25]
    precampaign = [35, 100, 20, 30]

    # Distinct colors for each category as specified
    colors = {
        'Bug': '#3b82f6',  # blue
        'Story': '#8b5cf6',  # purple
        'Spike Story': '#eab308',  # yellow
        'Epic': '#14b8a6'  # teal
    }

    fig = go.Figure()

    # Create postcampaign bars with distinct colors per category
    fig.add_trace(
        go.Bar(name='ATV-Postcampaign (R)',
               y=categories,
               x=postcampaign,
               orientation='h',
               marker_color=[colors[cat] for cat in categories],
               opacity=0.8))

    # Create precampaign bars with same colors but different opacity
    fig.add_trace(
        go.Bar(name='ATV-Precampaign',
               y=categories,
               x=precampaign,
               orientation='h',
               marker_color=[colors[cat] for cat in categories],
               opacity=0.5))

    fig.update_layout(title="ATV-Postcampaign (R) / ATV-Precampaign",
                      xaxis_title="Volume/Count",
                      yaxis_title="Categories",
                      barmode='group',
                      height=400,
                      showlegend=True)

    return fig


def create_cycle_time_line_chart():
    """Create line chart for cycle time"""
    dates = pd.date_range(start='2024-01-01', periods=6, freq='2W')
    cycle_times = [2.92, 2.53, 1.50, 8.13, 3.37, 1.27]

    fig = px.line(x=dates,
                  y=cycle_times,
                  title="Cycle Time in Days",
                  markers=True)

    fig.update_layout(xaxis_title="Date",
                      yaxis_title="Cycle Time in Days",
                      height=400)

    # Add annotation for peak value
    fig.add_annotation(x=dates[3],
                       y=8.13,
                       text="Bug",
                       showarrow=True,
                       arrowhead=2,
                       arrowcolor="#ff6b6b",
                       bgcolor="#ff6b6b",
                       bordercolor="#ff6b6b",
                       font=dict(color="white"))

    return fig


def create_kpi_card(team_name):
    """Create KPI card for team performance (HTML version - keeping for compatibility)"""
    # Generate random realistic data
    story_points = random.randint(800, 2500)
    sprints = random.randint(20, 35)
    velocity_min = random.randint(50, 80)
    velocity_max = random.randint(velocity_min + 20, velocity_min + 80)
    avg_people = random.randint(15, 30)

    return f"""
    <div class="kpi-card">
        <h3>{team_name}</h3>
        <div class="kpi-metric">
            <div class="label"># Story Point Delivered</div>
            <div class="value">{story_points:,}</div>
        </div>
        <div class="kpi-metric">
            <div class="label"># of Sprints</div>
            <div class="value">{sprints}</div>
        </div>
        <div class="kpi-metric">
            <div class="label">Velocity (Min - Max)</div>
            <div class="value">{velocity_min} - {velocity_max}</div>
        </div>
        <div class="kpi-metric">
            <div class="label">Avg # of people contributed</div>
            <div class="value">{avg_people}</div>
        </div>
    </div>
    """


def create_streamlit_kpi_card(team_name):
    """Create KPI card using Streamlit components with visible borders"""
    # Generate random realistic data with seed for consistency
    random.seed(hash(team_name) % 100)
    story_points = random.randint(800, 2500)
    sprints = random.randint(20, 35)
    velocity_min = random.randint(50, 80)
    velocity_max = random.randint(velocity_min + 20, velocity_min + 80)
    avg_people = random.randint(15, 30)

    # Reset random seed
    random.seed()

    st.markdown(
        f"<h3 style='text-align: center; color: #374151; margin-bottom: 1rem;'>{team_name}</h3>",
        unsafe_allow_html=True)

    # Display metrics using st.metric
    st.metric(label="# Story Point Delivered", value=f"{story_points:,}")

    st.metric(label="# of Sprints", value=str(sprints))

    st.metric(label="Velocity (Min - Max)",
              value=f"{velocity_min} - {velocity_max}")

    st.metric(label="Avg # of people contributed", value=str(avg_people))


def create_cycle_time_table():
    """Create cycle time overview table"""
    teams = [
        'ATV', 'Management Ops', 'Data Management', 'I&R', 'PreCampaign',
        'Optimization'
    ]
    issue_types = ['Bug', 'Spike Story', 'Story']

    np.random.seed(42)
    data = {}
    for team in teams:
        data[team] = [round(random.uniform(1.5, 12.0), 2) for _ in issue_types]

    df = pd.DataFrame(data)
    df.index = issue_types
    return df


def create_vertical_bar_chart(title, y_values, x_labels):
    """Create vertical bar chart"""
    fig = px.bar(x=x_labels, y=y_values, title=title, text=y_values)

    fig.update_traces(texttemplate='%{text:.1f}', textposition='outside')
    fig.update_layout(height=400, yaxis_title="Days", showlegend=False)

    return fig


def main():
    # Main header
    st.markdown('<h1 class="main-header">Workbox PMO Dashboard</h1>',
                unsafe_allow_html=True)

    # Initialize sample data
    sample_data = generate_sample_data()

    # Create tabs
    tab1, tab2, tab3 = st.tabs([
        "Product Delivery Performance", "Team Performance Dashboard",
        "Cycle Time"
    ])

    # Tab 1: Product Delivery Performance
    with tab1:
        st.markdown('<h2 class="tab-header">Product Delivery Performance</h2>',
                    unsafe_allow_html=True)

        # Filters row
        st.subheader("📋 Filters")
        filter_col1, filter_col2, filter_col3, filter_col4 = st.columns(4)

        with filter_col1:
            capability = st.selectbox("Capability name",
                                      sample_data['capabilities'],
                                      key="tab1_capability")

        with filter_col2:
            sub_capability = st.selectbox("Sub Capability Name",
                                          sample_data['sub_capabilities'],
                                          key="tab1_sub_capability")

        with filter_col3:
            created_date = st.date_input(
                "Created Date",
                value=(datetime.now() - timedelta(days=90), datetime.now()),
                key="tab1_created")

        with filter_col4:
            closed_date = st.date_input(
                "Closed Date",
                value=(datetime.now() - timedelta(days=60), datetime.now()),
                key="tab1_closed")

        # Download buttons
        st.subheader("📥 Download Data")
        btn_col1, btn_col2, btn_col3 = st.columns([1, 1, 2])

        with btn_col1:
            if st.button("Download Epic Data", key="download_epic"):
                st.success("Epic Data downloaded successfully!")

        with btn_col2:
            if st.button("Download Cycletime Data", key="download_cycletime"):
                st.success("Cycletime Data downloaded successfully!")

        # Charts
        st.subheader("📊 Analytics")
        chart_col1, chart_col2 = st.columns(2)

        with chart_col1:
            horizontal_chart = create_horizontal_bar_chart()
            st.plotly_chart(horizontal_chart, width='stretch')

        with chart_col2:
            line_chart = create_cycle_time_line_chart()
            st.plotly_chart(line_chart, width='stretch')

    # Tab 2: Team Performance Dashboard
    with tab2:
        st.markdown('<h2 class="tab-header">Team Performance Dashboard</h2>',
                    unsafe_allow_html=True)

        # Filters row
        st.subheader("📋 Filters")
        filter_col1, filter_col2, filter_col3 = st.columns(3)

        with filter_col1:
            tab2_capability = st.selectbox("Capability",
                                           sample_data['capabilities'],
                                           key="tab2_capability")

        with filter_col2:
            start_date = st.date_input("Start Date",
                                       value=datetime.now() -
                                       timedelta(days=90),
                                       key="tab2_start")

        with filter_col3:
            end_date = st.date_input("End Date",
                                     value=datetime.now(),
                                     key="tab2_end")

        # KPI Cards Grid
        st.subheader("📈 Team Performance KPIs")

        # First row of cards
        kpi_col1, kpi_col2, kpi_col3 = st.columns(3)

        with kpi_col1:
            with st.container(border=True):
                create_streamlit_kpi_card("ATV")

        with kpi_col2:
            with st.container(border=True):
                create_streamlit_kpi_card("Management Ops")

        with kpi_col3:
            with st.container(border=True):
                create_streamlit_kpi_card("Data Management")

        # Second row of cards
        kpi_col4, kpi_col5, kpi_col6 = st.columns(3)

        with kpi_col4:
            with st.container(border=True):
                create_streamlit_kpi_card("Insight & Reporting")

        with kpi_col5:
            with st.container(border=True):
                create_streamlit_kpi_card("PreCampaign")

        with kpi_col6:
            with st.container(border=True):
                create_streamlit_kpi_card("Optimization")

    # Tab 3: Cycle Time
    with tab3:
        st.markdown('<h2 class="tab-header">Cycle Time</h2>',
                    unsafe_allow_html=True)

        # Filters row
        st.subheader("📋 Filters")
        filter_col1, filter_col2, filter_col3, filter_col4, filter_col5 = st.columns(
            5)

        with filter_col1:
            tab3_capability = st.multiselect(
                "Capability",
                sample_data['capabilities'],
                default=sample_data['capabilities'][:2],
                key="tab3_capability")

        with filter_col2:
            issue_type = st.selectbox("Issue Type",
                                      sample_data['issue_types'],
                                      key="tab3_issue_type")

        with filter_col3:
            priority = st.selectbox("Priority",
                                    sample_data['priorities'],
                                    key="tab3_priority")

        with filter_col4:
            tab3_start_date = st.date_input("Start Date",
                                            value=datetime.now() -
                                            timedelta(days=90),
                                            key="tab3_start")

        with filter_col5:
            tab3_end_date = st.date_input("End Date",
                                          value=datetime.now(),
                                          key="tab3_end")

        # Download button
        st.subheader("📥 Download Data")
        if st.button("Download Cycletime data", key="download_cycletime_tab3"):
            st.success("Cycletime data downloaded successfully!")

        # Overview Table
        st.subheader("📊 Avg. CycleTime (Days)")
        cycle_time_df = create_cycle_time_table()
        st.dataframe(cycle_time_df, width='stretch')

        # Charts
        st.subheader("📈 Cycle Time Analysis")
        chart_col1, chart_col2 = st.columns(2)

        # Generate sample data for charts
        np.random.seed(42)
        projects = sample_data['projects']
        accepted_days = [round(random.uniform(15, 45), 1) for _ in projects]
        production_days = [round(random.uniform(10, 35), 1) for _ in projects]

        with chart_col1:
            accepted_chart = create_vertical_bar_chart(
                "Cycle Time in Days (Accepted)", accepted_days, projects)
            st.plotly_chart(accepted_chart, width='stretch')

        with chart_col2:
            production_chart = create_vertical_bar_chart(
                "Time Taken to Production", production_days, projects)
            st.plotly_chart(production_chart, width='stretch')

    # Footer
    st.markdown("---")
    st.markdown(
        "*Workbox PMO Dashboard v1.0 | Built with Streamlit and Plotly*",
        unsafe_allow_html=True)


if __name__ == "__main__":
    main()
