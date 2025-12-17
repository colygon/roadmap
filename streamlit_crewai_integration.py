"""
Streamlit + CrewAI Integration Module

This module provides integration between the Streamlit roadmap app
and CrewAI agents for enhanced roadmap planning and analysis.
"""

import streamlit as st
from crewai_agents import RoadmapPlanningCrew


def add_crewai_sidebar(roadmap_data):
    """
    Add CrewAI features to the Streamlit sidebar.

    Args:
        roadmap_data: The roadmap data dictionary organized by quarter
    """
    with st.sidebar:
        st.header("AI-Powered Roadmap Tools")
        st.markdown("---")

        # Check for OpenAI API key
        if "OPENAI_API_KEY" not in st.secrets:
            st.warning(
                "OpenAI API key not configured. "
                "Add it to secrets.toml to enable AI features."
            )
            with st.expander("How to configure"):
                st.code(
                    """
# Add to .streamlit/secrets.toml
OPENAI_API_KEY = "your-api-key-here"
                    """,
                    language="toml"
                )
            return

        # Initialize CrewAI crew
        try:
            crew = RoadmapPlanningCrew(
                openai_api_key=st.secrets.get("OPENAI_API_KEY")
            )

            # Feature selection
            st.subheader("Choose AI Analysis")

            analysis_type = st.selectbox(
                "Select analysis type:",
                [
                    "Roadmap Health Analysis",
                    "Feature Prioritization",
                    "Timeline Optimization",
                    "Comprehensive Planning"
                ]
            )

            if analysis_type == "Roadmap Health Analysis":
                _roadmap_analysis_ui(crew, roadmap_data)

            elif analysis_type == "Feature Prioritization":
                _feature_prioritization_ui(crew, roadmap_data)

            elif analysis_type == "Timeline Optimization":
                _timeline_optimization_ui(crew, roadmap_data)

            elif analysis_type == "Comprehensive Planning":
                _comprehensive_planning_ui(crew, roadmap_data)

        except Exception as e:
            st.error(f"Error initializing CrewAI: {str(e)}")


def _roadmap_analysis_ui(crew, roadmap_data):
    """UI for roadmap analysis feature."""
    st.markdown("---")
    st.write("Analyze your current roadmap to identify trends, gaps, and bottlenecks.")

    if st.button("Run Analysis", key="analyze_btn"):
        with st.spinner("Analyzing roadmap..."):
            try:
                # Prepare simplified roadmap data
                simplified_data = _simplify_roadmap_data(roadmap_data)

                # Run analysis
                result = crew.analyze_roadmap(simplified_data)

                # Display results
                st.success("Analysis complete!")
                st.markdown("### Analysis Results")
                st.write(result)

                # Store in session state for later reference
                st.session_state.last_analysis = result

            except Exception as e:
                st.error(f"Analysis failed: {str(e)}")


def _feature_prioritization_ui(crew, roadmap_data):
    """UI for feature prioritization feature."""
    st.markdown("---")
    st.write("Prioritize new features using strategic frameworks like RICE.")

    # Input for new features
    new_features_input = st.text_area(
        "Enter new features (one per line):",
        height=150,
        placeholder="Real-time collaboration\nAdvanced data export\nCustom theming"
    )

    # Prioritization criteria
    with st.expander("Prioritization Criteria"):
        user_impact = st.select_slider(
            "User Impact",
            options=["low", "medium", "high", "critical"],
            value="high"
        )
        business_value = st.select_slider(
            "Business Value",
            options=["low", "medium", "high", "critical"],
            value="high"
        )
        complexity = st.select_slider(
            "Technical Complexity",
            options=["low", "medium", "high", "very high"],
            value="medium"
        )

    if st.button("Prioritize Features", key="prioritize_btn"):
        if not new_features_input.strip():
            st.warning("Please enter at least one feature to prioritize.")
            return

        with st.spinner("Prioritizing features..."):
            try:
                # Parse features
                features = [f.strip() for f in new_features_input.split("\n") if f.strip()]

                # Prepare criteria
                criteria = {
                    "user_impact": user_impact,
                    "business_value": business_value,
                    "technical_complexity": complexity,
                    "current_roadmap_context": _simplify_roadmap_data(roadmap_data)
                }

                # Run prioritization
                result = crew.prioritize_features(features, criteria)

                # Display results
                st.success("Prioritization complete!")
                st.markdown("### Prioritized Features")
                st.write(result)

                # Store in session state
                st.session_state.last_prioritization = result

            except Exception as e:
                st.error(f"Prioritization failed: {str(e)}")


def _timeline_optimization_ui(crew, roadmap_data):
    """UI for timeline optimization feature."""
    st.markdown("---")
    st.write("Optimize your project timeline with AI-powered planning.")

    # Constraints
    with st.expander("Timeline Constraints"):
        team_size = st.selectbox(
            "Team Size",
            ["small (2-5)", "standard (6-10)", "large (11+)"],
            index=1
        )
        quarter_based = st.checkbox("Organize by quarters", value=True)
        buffer_percentage = st.slider(
            "Buffer time (%)",
            min_value=0,
            max_value=30,
            value=15,
            help="Extra time to account for unexpected delays"
        )

    if st.button("Optimize Timeline", key="timeline_btn"):
        with st.spinner("Optimizing timeline..."):
            try:
                # Prepare constraints
                constraints = {
                    "team_size": team_size,
                    "quarter_based": quarter_based,
                    "buffer_time": f"{buffer_percentage}%",
                    "current_quarter": _get_current_quarter()
                }

                # Prepare projects
                projects = _simplify_roadmap_data(roadmap_data)

                # Run timeline optimization
                result = crew.create_timeline(projects, constraints)

                # Display results
                st.success("Timeline optimization complete!")
                st.markdown("### Optimized Timeline")
                st.write(result)

                # Store in session state
                st.session_state.last_timeline = result

            except Exception as e:
                st.error(f"Timeline optimization failed: {str(e)}")


def _comprehensive_planning_ui(crew, roadmap_data):
    """UI for comprehensive planning feature."""
    st.markdown("---")
    st.write("Run a complete planning session with all three AI agents.")

    # New features input
    new_features_input = st.text_area(
        "New features to incorporate (optional):",
        height=100,
        placeholder="Feature 1\nFeature 2"
    )

    # Constraints
    with st.expander("Planning Constraints"):
        team_size = st.selectbox(
            "Team Size",
            ["small (2-5)", "standard (6-10)", "large (11+)"],
            index=1,
            key="comp_team"
        )
        deadline = st.text_input(
            "Target Deadline (optional)",
            placeholder="Q2 2026"
        )

    if st.button("Run Comprehensive Planning", key="comprehensive_btn"):
        with st.spinner("Running comprehensive planning session..."):
            try:
                # Parse new features if provided
                new_features = None
                if new_features_input.strip():
                    new_features = [f.strip() for f in new_features_input.split("\n") if f.strip()]

                # Prepare constraints
                constraints = {
                    "team_size": team_size,
                    "deadline": deadline if deadline else "flexible"
                }

                # Prepare roadmap data
                simplified_data = _simplify_roadmap_data(roadmap_data)

                # Run comprehensive planning
                result = crew.comprehensive_planning(
                    roadmap_data=simplified_data,
                    new_features=new_features,
                    constraints=constraints
                )

                # Display results
                st.success("Comprehensive planning complete!")
                st.markdown("### Planning Results")
                st.write(result)

                # Store in session state
                st.session_state.last_comprehensive = result

            except Exception as e:
                st.error(f"Comprehensive planning failed: {str(e)}")


def _simplify_roadmap_data(roadmap_data):
    """
    Simplify roadmap data for AI processing.

    Args:
        roadmap_data: Dictionary of projects organized by quarter

    Returns:
        Simplified dictionary suitable for AI analysis
    """
    simplified = {}

    for quarter, projects in roadmap_data.items():
        simplified[quarter] = [
            {
                "title": p.title,
                "stage": p.stage,
                "description": p.public_description
            }
            for p in projects
        ]

    return simplified


def _get_current_quarter():
    """Get current quarter label."""
    import datetime

    now = datetime.datetime.now()

    if now.month == 1:
        quarter_num = 4
    elif now.month >= 2 and now.month <= 4:
        quarter_num = 1
    elif now.month >= 5 and now.month <= 7:
        quarter_num = 2
    elif now.month >= 8 and now.month <= 10:
        quarter_num = 3
    else:
        quarter_num = 4

    if now.month == 1:
        fiscal_year = str(now.year)[2:]
    else:
        fiscal_year = str(now.year + 1)[2:]

    return f"FY{fiscal_year}/Q{quarter_num}"


def display_past_results():
    """Display past analysis results if available."""
    if "last_analysis" in st.session_state:
        with st.expander("Last Roadmap Analysis"):
            st.write(st.session_state.last_analysis)

    if "last_prioritization" in st.session_state:
        with st.expander("Last Feature Prioritization"):
            st.write(st.session_state.last_prioritization)

    if "last_timeline" in st.session_state:
        with st.expander("Last Timeline Optimization"):
            st.write(st.session_state.last_timeline)

    if "last_comprehensive" in st.session_state:
        with st.expander("Last Comprehensive Planning"):
            st.write(st.session_state.last_comprehensive)
