# Workbox PMO Dashboard

## Overview

A comprehensive Streamlit-based PMO (Project Management Office) dashboard application for Workbox project analytics. The application features a multi-tab interface with interactive data visualization and performance tracking using Plotly for charts and graphs. Built with a focus on professional UI design, comprehensive project analytics, and team performance monitoring.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Application Structure
- **Multi-Tab Interface**: Three distinct tabs for different analytical views
  - Tab 1: Product Delivery Performance
  - Tab 2: Team Performance Dashboard  
  - Tab 3: Cycle Time Analysis
- **Framework**: Streamlit web framework with wide layout configuration
- **Navigation**: Tab-based navigation system without sidebar for streamlined user experience

### Frontend Architecture
- **Visualization**: Plotly Express and Plotly Graph Objects for interactive charts
  - Horizontal bar charts with category-specific color coding
  - Line charts with annotations and data point highlighting
  - Vertical bar charts with value display on bars
  - Data tables with professional formatting
- **Styling**: Professional CSS styling with gradient backgrounds, bordered containers, and consistent typography
- **Layout**: Responsive column-based layouts with proper spacing and alignment

### Tab-Specific Features

#### Tab 1: Product Delivery Performance
- **Filters**: Capability name, Sub capability name, Created/Closed date ranges
- **Actions**: Download buttons for Epic and Cycletime data
- **Charts**: Horizontal bar chart with distinct colors per category (Bug: blue, Story: purple, Spike Story: yellow, Epic: teal), Line chart showing cycle time trends with peak annotations

#### Tab 2: Team Performance Dashboard
- **Filters**: Capability selection, Start/End date inputs
- **KPI Grid**: 6 team cards in bordered containers using st.container
- **Metrics per Team**: Story Points Delivered, Number of Sprints, Velocity Range, Average Contributors

#### Tab 3: Cycle Time Analysis
- **Filters**: Multi-select capabilities, Issue type, Priority, Date ranges
- **Data Views**: Overview table showing average cycle times by team and issue type
- **Charts**: Two vertical bar charts for "Accepted" and "Production" cycle times

### Data Processing
- **Sample Data Generation**: Realistic random data with seed-based consistency
- **Data Handling**: Pandas for data manipulation and table creation
- **Numerical Operations**: NumPy for mathematical computations and random data generation
- **Date/Time Management**: Python datetime for date range handling

### Design Patterns
- **Modular Functions**: Separate functions for each chart type and data generation
- **Consistent Styling**: Professional color palette and typography hierarchy
- **Interactive Elements**: Filter controls and download action buttons
- **Responsive Layout**: Column-based layouts that adapt to different screen sizes

## External Dependencies

### Core Libraries
- **streamlit**: Web application framework for creating the dashboard interface
- **pandas**: Data manipulation and analysis library
- **plotly**: Interactive visualization library (both express and graph_objects modules)
- **numpy**: Numerical computing library for mathematical operations

### Built-in Python Modules
- **datetime**: Date and time manipulation for temporal data analysis
- **timedelta**: Time duration calculations
- **random**: Random data generation for sample datasets

### Styling Framework
- **Custom CSS**: Embedded CSS for professional dashboard styling with gradient backgrounds, bordered containers, metric cards, and color schemes optimized for PMO analytics