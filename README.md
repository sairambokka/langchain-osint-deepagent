# OSINT Deep Agent 🕵️

A comprehensive Open-Source Intelligence (OSINT) research tool powered by multi-agent AI systems. This tool conducts thorough company research using various specialized agents to gather intelligence from multiple sources.

## Features

- **Multi-Agent Architecture**: 10 specialized AI agents working together
- **Comprehensive Research**: Company information, digital footprint, business intelligence, and more
- **Interactive Web UI**: Streamlit-based chatbot interface
- **Advanced Search**: Powered by Exa Search and NVIDIA AI endpoints
- **Structured Reports**: Detailed OSINT reports with organized sections

## Research Capabilities

### Core Intelligence Gathering
- Company foundational details (founding date, founders, headquarters)
- Website analysis (structure, metadata, technology stack)
- Domain and network analysis (DNS records, subdomains, IP addresses)
- Social media presence and contact information

### Business Intelligence
- Financial information and partnerships
- Key personnel identification
- Regulatory filings and legal issues
- Intellectual property (patents, trademarks, copyrights)

### Public Perception Analysis
- Customer reviews and ratings
- Community discussions and forum mentions
- Employee reviews and hiring information
- Recent news and media coverage

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd langchain-osint-deepagent
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
Create a `.env` file in the project root:
```
NVIDIA_API_KEY=your_nvidia_api_key_here
EXA_API_KEY=your_exa_api_key_here
```

## Usage

### Streamlit Web Interface

Run the interactive chatbot:
```bash
streamlit run streamlit_chatbot.py
```

Then open your browser to `http://localhost:8501` and start researching companies by typing queries like:
- "Research Tesla"
- "Analyze Microsoft's digital footprint"
- "Investigate Apple Inc."

### Direct Python Usage

```python
from osint_agent import osint_research_agent
import asyncio

# Research a company
response = asyncio.run(osint_research_agent.ainvoke({
    "messages": [{"role": "user", "content": "Research Tesla"}]
}))

print(response.content)
```

## Project Structure

```
├── osint-agent.py          # Main agent configuration and orchestrator
├── streamlit_chatbot.py    # Streamlit web interface
├── utils.py               # Exa search tools
├── requirements.txt       # Python dependencies
└── .env                  # Environment variables (create this)
```

## Specialized Agents

1. **Company Information Specialist** - Basic company details
2. **Website Analyst** - Website structure and technology
3. **Domain & Network Analyst** - Network infrastructure
4. **Social Media & Contact Specialist** - Social presence
5. **Search Engine Intelligence Specialist** - Advanced search techniques
6. **Business Information Specialist** - Financial and business data
7. **Regulatory & Legal Specialist** - Compliance and legal issues
8. **Intellectual Property Specialist** - Patents and trademarks
9. **Employee & Hiring Specialist** - HR and culture insights
10. **Community & Public Perception Specialist** - Public sentiment
11. **OSINT Report Generator** - Final report compilation

## Report Structure

The final reports include:
- Executive Summary
- Company Information
- Digital Footprint Analysis
- Business Intelligence
- Public Perception & Community Feedback
- Human Resources & Corporate Culture
- Legal, Regulatory, and Intellectual Property
- Technical Footprint
- Conclusion with actionable insights

## API Keys Required

- **NVIDIA API Key**: For AI model access (get from NVIDIA AI Foundation)
- **Exa API Key**: For web search capabilities (get from Exa.ai)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Disclaimer

This tool is designed for legitimate OSINT research purposes only. Users are responsible for ensuring their research activities comply with applicable laws and regulations. Always respect website terms of service and data privacy laws.