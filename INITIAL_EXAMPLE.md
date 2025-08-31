## FEATURE:
- Pydantic AI agent MCP server that have various AI agent that can do different analysis on the company
- the MCP server will have the following tools:
  - swot_agent: this agent takes the symbol and do a thorough SWOT analysis on the company
  - dcf_agent: this agent takes the symbol and do a thorough DCF analysis on the company
  - past_guidance_agent: this agent takes the symbol and do a thorough past guidance comparisons on the company, whether the guidance is beating the consensus or not, and whether the guidance is positive or negative.
  - full_report_agent: this agent will call all the above agents and write a comprehensive report in and return a json object that includes all the analysis.
- all agents will have web search/scrapping tools to get the required data.
- use of pydantic_ai for all agents
- use autogen for full_report_agent to call all the above agents and write a comprehensive report
- use FastMCP to create the server

## EXAMPLES:
- `examples/README_TEMPLATE.md` - read this to understand how to structure your own README when you create documentation for the above feature.
- `examples/pydantic_agent/` - use these as a template for creating Pydantic AI agents with autogen that support different providers and LLMs, handling agent dependencies, and adding tools to the agent.

Don't copy any of these examples directly, it is for a different project entirely. But use this as inspiration and for best practices.

## Agent Specs:
- `examples/agent_specs/` - use these .md files as a requirements for creating each agents.

## DOCUMENTATION:
Pydantic AI documentation: https://ai.pydantic.dev/
Autogen documentation: https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/quickstart.html
FastMCP documentation: https://gofastmcp.com/getting-started/welcome

## OTHER CONSIDERATIONS:

- Include the project structure in the README.
- Virtual environment has already been set up with the necessary dependencies.
- Use python_dotenv and load_env() for environment variables
