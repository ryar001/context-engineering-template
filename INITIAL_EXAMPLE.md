## FEATURE:

- Pydantic AI agent that has another Pydantic AI agent as a tool.
- search the web for latest development in AI, LLM, cryptos and summarize it
- Research Agent for the primary agent and then an email Agent that draft the summary in point form for the subagent.
- CLI to interact with the agent.
- Gmail for the email draft agent, Chrome API for the research agent.

## EXAMPLES:
- `examples/README_TEMPLATE.md` - read this to understand how to structure your own README when you create documentation for the above feature.
- `examples/autogen_examples` - use this as a template for creating CLI with autogen
- `examples/pydantic_agent/` - use these as a template for creating Pydantic AI agents with autogen that support different providers and LLMs, handling agent dependencies, and adding tools to the agent.

Don't copy any of these examples directly, it is for a different project entirely. But use this as inspiration and for best practices.

## DOCUMENTATION:

Pydantic AI documentation: https://ai.pydantic.dev/
Autogen documentation: https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/quickstart.html

## OTHER CONSIDERATIONS:

- Include a .env.example, README with instructions for setup including how to configure Gmail and Brave.
- Include the project structure in the README.
- Virtual environment has already been set up with the necessary dependencies.
- Use python_dotenv and load_env() for environment variables
