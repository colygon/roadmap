"""
CrewAI Agents for Roadmap Planning

This module defines three specialized agents for roadmap planning and analysis:
1. Roadmap Analyzer - Analyzes current roadmap data and identifies trends
2. Feature Prioritizer - Prioritizes features based on various criteria
3. Timeline Planner - Creates optimal timelines for feature delivery
"""

from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI
import os


class RoadmapPlanningCrew:
    """A crew of agents specialized in roadmap planning and analysis."""

    def __init__(self, openai_api_key=None):
        """
        Initialize the Roadmap Planning Crew.

        Args:
            openai_api_key: Optional OpenAI API key. If not provided,
                          will use OPENAI_API_KEY environment variable.
        """
        if openai_api_key:
            os.environ["OPENAI_API_KEY"] = openai_api_key

        self.llm = ChatOpenAI(
            model="gpt-4",
            temperature=0.7
        )

        # Initialize agents
        self.roadmap_analyzer = self._create_roadmap_analyzer()
        self.feature_prioritizer = self._create_feature_prioritizer()
        self.timeline_planner = self._create_timeline_planner()

    def _create_roadmap_analyzer(self):
        """Create the Roadmap Analyzer agent."""
        return Agent(
            role='Roadmap Analyzer',
            goal='Analyze current roadmap data to identify patterns, trends, and gaps',
            backstory="""You are an experienced product analyst who specializes in
            roadmap analysis. You have a keen eye for identifying trends in project
            stages, understanding development velocity, and spotting potential bottlenecks.
            You excel at turning raw roadmap data into actionable insights.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )

    def _create_feature_prioritizer(self):
        """Create the Feature Prioritizer agent."""
        return Agent(
            role='Feature Prioritizer',
            goal='Prioritize features and projects based on strategic value and feasibility',
            backstory="""You are a strategic product manager with years of experience
            in feature prioritization. You understand how to balance user needs, business
            value, technical complexity, and resource constraints. You use frameworks like
            RICE (Reach, Impact, Confidence, Effort) and Value vs. Effort matrices to make
            data-driven prioritization decisions.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )

    def _create_timeline_planner(self):
        """Create the Timeline Planner agent."""
        return Agent(
            role='Timeline Planner',
            goal='Create realistic and optimized timelines for feature delivery',
            backstory="""You are a seasoned project manager who specializes in timeline
            planning and resource allocation. You understand development cycles, can
            identify dependencies between projects, and know how to create achievable
            timelines that account for technical debt, testing, and unexpected delays.
            You're skilled at Gantt charts, critical path analysis, and agile planning.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )

    def analyze_roadmap(self, roadmap_data):
        """
        Analyze the current roadmap data.

        Args:
            roadmap_data: Dictionary containing roadmap projects organized by quarter

        Returns:
            Analysis results from the Roadmap Analyzer agent
        """
        analysis_task = Task(
            description=f"""Analyze the following roadmap data and provide insights:

            Roadmap Data:
            {roadmap_data}

            Your analysis should include:
            1. Distribution of projects across stages (Backlog, Planning, Development, Testing, Launched)
            2. Trends in project completion and velocity
            3. Identification of potential bottlenecks or resource constraints
            4. Gaps in the roadmap (e.g., areas that may need more focus)
            5. Recommendations for improving roadmap health

            Provide a comprehensive analysis with specific metrics and actionable recommendations.""",
            agent=self.roadmap_analyzer,
            expected_output="A detailed analysis report covering all requested aspects with specific metrics and recommendations"
        )

        crew = Crew(
            agents=[self.roadmap_analyzer],
            tasks=[analysis_task],
            verbose=True,
            process=Process.sequential
        )

        result = crew.kickoff()
        return result

    def prioritize_features(self, features_list, criteria=None):
        """
        Prioritize a list of features based on various criteria.

        Args:
            features_list: List of features to prioritize
            criteria: Optional dictionary of prioritization criteria

        Returns:
            Prioritized list with reasoning from the Feature Prioritizer agent
        """
        if criteria is None:
            criteria = {
                "user_impact": "high",
                "business_value": "high",
                "technical_complexity": "medium",
                "time_to_market": "important"
            }

        prioritization_task = Task(
            description=f"""Prioritize the following features using strategic frameworks:

            Features:
            {features_list}

            Prioritization Criteria:
            {criteria}

            Your prioritization should:
            1. Rank features from highest to lowest priority
            2. Provide clear reasoning for each ranking
            3. Consider trade-offs between different criteria
            4. Identify any dependencies between features
            5. Suggest groupings or phases for implementation

            Use frameworks like RICE or Value vs. Effort to support your recommendations.""",
            agent=self.feature_prioritizer,
            expected_output="A prioritized list of features with detailed reasoning and implementation recommendations"
        )

        crew = Crew(
            agents=[self.feature_prioritizer],
            tasks=[prioritization_task],
            verbose=True,
            process=Process.sequential
        )

        result = crew.kickoff()
        return result

    def create_timeline(self, projects, constraints=None):
        """
        Create an optimized timeline for project delivery.

        Args:
            projects: List of projects to schedule
            constraints: Optional dictionary of constraints (deadlines, resources, etc.)

        Returns:
            Timeline plan from the Timeline Planner agent
        """
        if constraints is None:
            constraints = {
                "team_size": "standard",
                "quarter_based": True,
                "buffer_time": "15%"
            }

        timeline_task = Task(
            description=f"""Create a realistic timeline for the following projects:

            Projects:
            {projects}

            Constraints:
            {constraints}

            Your timeline should:
            1. Organize projects into quarters or sprints
            2. Identify dependencies and critical paths
            3. Include buffer time for unexpected delays
            4. Balance workload across the team
            5. Highlight key milestones and deliverables
            6. Flag any resource conflicts or bottlenecks

            Provide a detailed timeline with rationale for scheduling decisions.""",
            agent=self.timeline_planner,
            expected_output="A comprehensive timeline with quarterly breakdown, dependencies, milestones, and resource considerations"
        )

        crew = Crew(
            agents=[self.timeline_planner],
            tasks=[timeline_task],
            verbose=True,
            process=Process.sequential
        )

        result = crew.kickoff()
        return result

    def comprehensive_planning(self, roadmap_data, new_features=None, constraints=None):
        """
        Run a comprehensive planning session using all three agents in sequence.

        Args:
            roadmap_data: Current roadmap data
            new_features: Optional list of new features to incorporate
            constraints: Optional constraints for planning

        Returns:
            Comprehensive planning results from all agents
        """
        # Task 1: Analyze current roadmap
        analysis_task = Task(
            description=f"""Analyze the current roadmap data:

            {roadmap_data}

            Provide insights on current state, trends, and gaps.""",
            agent=self.roadmap_analyzer,
            expected_output="Current roadmap analysis with trends and gaps identified"
        )

        # Task 2: Prioritize features (if new features provided)
        if new_features:
            prioritization_task = Task(
                description=f"""Based on the roadmap analysis, prioritize these new features:

                {new_features}

                Consider the gaps and opportunities identified in the analysis.""",
                agent=self.feature_prioritizer,
                expected_output="Prioritized feature list with strategic reasoning"
            )
        else:
            prioritization_task = Task(
                description="""Review the current roadmap and suggest prioritization
                improvements for existing projects.""",
                agent=self.feature_prioritizer,
                expected_output="Prioritization recommendations for existing projects"
            )

        # Task 3: Create timeline
        timeline_task = Task(
            description=f"""Create an optimized timeline incorporating:
            - Current roadmap projects
            - Prioritized features
            - Constraints: {constraints or 'standard development constraints'}

            Ensure the timeline is realistic and accounts for dependencies.""",
            agent=self.timeline_planner,
            expected_output="Comprehensive timeline with quarterly breakdown and milestones"
        )

        crew = Crew(
            agents=[self.roadmap_analyzer, self.feature_prioritizer, self.timeline_planner],
            tasks=[analysis_task, prioritization_task, timeline_task],
            verbose=True,
            process=Process.sequential
        )

        result = crew.kickoff()
        return result


def example_usage():
    """Example usage of the Roadmap Planning Crew."""
    # Initialize the crew
    crew = RoadmapPlanningCrew()

    # Example roadmap data
    sample_roadmap = {
        "FY25/Q4": [
            {"title": "New Chart Types", "stage": "In development", "description": "Add scatter and bubble charts"},
            {"title": "Performance Improvements", "stage": "In testing / review", "description": "Optimize rendering"}
        ],
        "FY26/Q1": [
            {"title": "Dark Mode", "stage": "Speccing", "description": "Add dark theme support"},
            {"title": "Mobile Responsiveness", "stage": "Backlog", "description": "Improve mobile experience"}
        ]
    }

    # Run analysis
    print("=" * 80)
    print("ROADMAP ANALYSIS")
    print("=" * 80)
    analysis = crew.analyze_roadmap(sample_roadmap)
    print(analysis)

    # Prioritize new features
    new_features = [
        "Real-time collaboration",
        "Advanced data export",
        "Custom theming",
        "Offline mode"
    ]

    print("\n" + "=" * 80)
    print("FEATURE PRIORITIZATION")
    print("=" * 80)
    prioritization = crew.prioritize_features(new_features)
    print(prioritization)

    # Create timeline
    print("\n" + "=" * 80)
    print("TIMELINE PLANNING")
    print("=" * 80)
    timeline = crew.create_timeline(sample_roadmap)
    print(timeline)


if __name__ == "__main__":
    # Run example if executed directly
    example_usage()
