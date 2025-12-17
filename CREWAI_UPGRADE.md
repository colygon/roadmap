# CrewAI Upgrade for Streamlit Roadmap

This document describes the CrewAI integration added to the Streamlit Roadmap application by Agent 16.

## Overview

The Streamlit Roadmap has been enhanced with AI-powered planning capabilities using CrewAI, a framework for orchestrating role-playing autonomous AI agents. This upgrade adds three specialized agents that work together to provide intelligent roadmap analysis, feature prioritization, and timeline planning.

## What's New

### Three Specialized AI Agents

1. **Roadmap Analyzer Agent**
   - Analyzes current roadmap data to identify patterns and trends
   - Detects bottlenecks and resource constraints
   - Identifies gaps in the roadmap
   - Provides actionable recommendations for roadmap health

2. **Feature Prioritizer Agent**
   - Prioritizes features using strategic frameworks (RICE, Value vs. Effort)
   - Balances user impact, business value, and technical complexity
   - Identifies feature dependencies
   - Suggests implementation phases

3. **Timeline Planner Agent**
   - Creates realistic timelines for project delivery
   - Identifies dependencies and critical paths
   - Balances workload across teams
   - Includes buffer time for unexpected delays
   - Highlights key milestones

### New Files Added

- **`crewai_agents.py`**: Core module containing the three CrewAI agents and their tasks
- **`streamlit_crewai_integration.py`**: Integration layer connecting CrewAI with the Streamlit UI
- **`CREWAI_UPGRADE.md`**: This documentation file

### Updated Files

- **`requirements.txt`**: Added CrewAI and LangChain dependencies

## Installation

### Prerequisites

- Python 3.8 or higher
- OpenAI API key

### Dependencies

The following dependencies have been added to `requirements.txt`:

```
crewai>=0.86.0
langchain-openai>=0.3.0
```

Install all dependencies:

```bash
pip install -r requirements.txt
```

### Configuration

Add your OpenAI API key to `.streamlit/secrets.toml`:

```toml
OPENAI_API_KEY = "your-api-key-here"
```

## Usage

### Standalone Agent Usage

You can use the CrewAI agents independently in Python scripts:

```python
from crewai_agents import RoadmapPlanningCrew

# Initialize the crew
crew = RoadmapPlanningCrew(openai_api_key="your-key")

# Analyze roadmap
roadmap_data = {
    "FY26/Q1": [
        {
            "title": "Feature X",
            "stage": "In development",
            "description": "Description here"
        }
    ]
}

analysis = crew.analyze_roadmap(roadmap_data)
print(analysis)

# Prioritize features
features = ["Feature A", "Feature B", "Feature C"]
prioritization = crew.prioritize_features(features)
print(prioritization)

# Create timeline
timeline = crew.create_timeline(roadmap_data)
print(timeline)

# Comprehensive planning (all agents)
result = crew.comprehensive_planning(
    roadmap_data=roadmap_data,
    new_features=features,
    constraints={"team_size": "standard"}
)
print(result)
```

### Streamlit Integration

To integrate the AI features into the Streamlit app, modify `streamlit_app.py`:

```python
# Add at the top of streamlit_app.py
from streamlit_crewai_integration import add_crewai_sidebar, display_past_results

# Add after fetching the roadmap data (around line 273)
# Before: _draw_groups(roadmap_by_group, future_groups)
# Add:
add_crewai_sidebar(roadmap_by_group)

# Optional: Display past results at the bottom
display_past_results()
```

### Available Features in Streamlit UI

When integrated, the sidebar will show:

1. **Roadmap Health Analysis**
   - One-click analysis of current roadmap
   - Identifies trends, gaps, and bottlenecks
   - Provides actionable recommendations

2. **Feature Prioritization**
   - Input new features to prioritize
   - Configure criteria (user impact, business value, complexity)
   - Get strategic prioritization with reasoning

3. **Timeline Optimization**
   - Optimize project timelines with AI
   - Configure team size and constraints
   - Get quarterly breakdowns with dependencies

4. **Comprehensive Planning**
   - Run all three agents in sequence
   - Incorporates new features into existing roadmap
   - Provides end-to-end planning insights

## Architecture

### Agent Architecture

```
RoadmapPlanningCrew
├── Roadmap Analyzer (Agent 1)
│   ├── Role: Analyze roadmap data
│   ├── Goal: Identify patterns and gaps
│   └── Output: Analysis report with metrics
│
├── Feature Prioritizer (Agent 2)
│   ├── Role: Prioritize features
│   ├── Goal: Strategic prioritization
│   └── Output: Ranked features with reasoning
│
└── Timeline Planner (Agent 3)
    ├── Role: Create timelines
    ├── Goal: Realistic scheduling
    └── Output: Quarterly timeline with dependencies
```

### Integration Flow

```
Streamlit App → Integration Layer → CrewAI Agents → LLM (GPT-4) → Results
```

## Agent Details

### 1. Roadmap Analyzer

**Capabilities:**
- Distribution analysis across project stages
- Velocity and completion trend analysis
- Bottleneck identification
- Gap analysis
- Health recommendations

**Example Output:**
```
Current roadmap shows:
- 40% of projects in development stage
- Average completion time: 8 weeks
- Bottleneck identified in testing stage
- Gap: Missing mobile-focused features
- Recommendation: Add more QA resources
```

### 2. Feature Prioritizer

**Capabilities:**
- RICE framework prioritization
- Value vs. Effort matrix analysis
- Dependency mapping
- Implementation phasing
- Strategic alignment

**Example Output:**
```
Prioritized Features:
1. Feature A (High Impact, Low Effort) - Q1
2. Feature B (High Impact, Medium Effort) - Q2
3. Feature C (Medium Impact, Low Effort) - Q1
Dependencies: Feature B requires Feature A
```

### 3. Timeline Planner

**Capabilities:**
- Quarter-based scheduling
- Critical path analysis
- Resource balancing
- Buffer time allocation
- Milestone identification
- Conflict detection

**Example Output:**
```
Optimized Timeline:
Q1: Features A, C (parallel)
Q2: Feature B (depends on A)
Q3: Feature D
Buffers: 15% added to each quarter
Critical Path: A → B
```

## API Reference

### RoadmapPlanningCrew

**Constructor:**
```python
RoadmapPlanningCrew(openai_api_key=None)
```

**Methods:**

- `analyze_roadmap(roadmap_data)`: Analyze current roadmap
- `prioritize_features(features_list, criteria=None)`: Prioritize features
- `create_timeline(projects, constraints=None)`: Create timeline
- `comprehensive_planning(roadmap_data, new_features=None, constraints=None)`: Run all agents

## Best Practices

1. **API Key Security**: Never commit API keys to version control. Always use secrets management.

2. **Rate Limiting**: The agents use GPT-4, which has rate limits. For large roadmaps, consider batching requests.

3. **Cost Management**: Each agent call consumes OpenAI tokens. Monitor usage in production.

4. **Data Privacy**: Roadmap data is sent to OpenAI. Ensure compliance with your organization's data policies.

5. **Caching**: The Streamlit app caches roadmap data for 24 hours. Consider similar caching for agent results.

## Troubleshooting

### Common Issues

**Issue**: "OpenAI API key not configured"
**Solution**: Add `OPENAI_API_KEY` to `.streamlit/secrets.toml`

**Issue**: "ModuleNotFoundError: No module named 'crewai'"
**Solution**: Run `pip install -r requirements.txt`

**Issue**: "Rate limit exceeded"
**Solution**: Wait a few minutes or upgrade your OpenAI plan

**Issue**: "Agent takes too long to respond"
**Solution**: This is normal for complex analyses. GPT-4 can take 30-60 seconds.

## Future Enhancements

Potential improvements for future versions:

1. **Custom LLM Support**: Add support for other LLMs (Claude, Llama, etc.)
2. **Agent Memory**: Implement persistent memory for agents to learn from past analyses
3. **Collaborative Agents**: Enable agents to delegate tasks to each other
4. **Visualization**: Add charts and graphs for agent insights
5. **Export Reports**: Generate PDF/markdown reports from agent outputs
6. **Integration with Notion**: Direct integration with Notion database for updates
7. **Slack Notifications**: Send agent insights to Slack channels
8. **A/B Testing**: Compare different prioritization strategies

## Technical Details

### Dependencies

- **CrewAI (>=0.86.0)**: Multi-agent orchestration framework
- **LangChain OpenAI (>=0.3.0)**: LLM integration layer
- **OpenAI GPT-4**: Language model powering the agents

### LLM Configuration

Agents use GPT-4 with:
- Temperature: 0.7 (balanced creativity and consistency)
- Model: gpt-4 (most capable model)
- Streaming: Disabled (for better Streamlit integration)

### Process Type

The crew uses `Process.sequential`, meaning agents execute tasks one after another, with each agent building on the previous agent's output.

## Contributing

To contribute improvements:

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Submit a pull request

## License

This upgrade maintains the original license of the Streamlit Roadmap project (see LICENSE file).

## Credits

- **Agent 16**: CrewAI integration implementation
- **Streamlit**: Original roadmap application
- **CrewAI**: Multi-agent framework
- **LangChain**: LLM integration tools

## Support

For issues or questions:
- Open an issue on GitHub
- Check CrewAI documentation: https://docs.crewai.com
- Check LangChain documentation: https://python.langchain.com

## Version History

### v1.0.0 (2025-12-17)
- Initial CrewAI integration
- Three specialized agents: Analyzer, Prioritizer, Timeline Planner
- Streamlit UI integration
- Comprehensive documentation

---

**Note**: This is an AI-enhanced version of the Streamlit Roadmap. The AI agents provide recommendations and insights but should not replace human judgment in strategic planning decisions.
