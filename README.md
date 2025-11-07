# Data Agent for Teradata

## Overview

This project is an advanced AI agent designed to act as a "Teradata Co-pilot" for data analysts. It leverages a hierarchical system of specialist AI agents to provide a reliable, context-aware, and proactive assistant for exploring a database, discovering relevant data, and constructing complex, grounded SQL queries from natural language.

Through an iterative development and debugging process, the agent has been hardened against common LLM failures like hallucination and state corruption, resulting in a robust and reliable architecture.

## Key Features

1.  **Reliable Schema Loading via Callback**:
    *   The agent uses a `before_agent_callback` to deterministically load the entire database schema into the session state the moment a new session is created.
    *   This approach is highly efficient and reliable, as it's pure Python code, not an LLM call. It guarantees the schema is available before any agent begins its reasoning process, simplifying the logic of all downstream agents.

2.  **Intelligent Data Discovery**:
    *   When asked an exploratory question like "What data is available?", the `AnalystAgent` performs a deep analysis of the schema.
    *   It doesn't just list tables; it identifies the most relevant datasets, groups their columns into logical categories (e.g., Temporal, Geographic, Financial), explains the relationships between tables, and summarizes the key analytical possibilities.

3.  **Grounded & Accurate SQL Generation**:
    *   The `QueryBuilderAgent` translates natural language questions into executable Teradata SQL. Its instructions have been heavily refined with a **"Single Source of Truth"** principle.
    *   It is explicitly instructed to use the `SqlExemplarAgent` only for query *patterns* (like JOINs or window functions), while using the database schema from the session state as the **exclusive source for all table and column names**.
    *   This strict separation of concerns prevents the agent from hallucinating incorrect schema names based on patterns it sees in examples.

4.  **Robust Orchestration & State Management**:
    *   The `root_agent` has been simplified. With the schema loading handled by the callback, its primary responsibility is now clean and clear orchestration.
    *   It uses a refined routing tree to direct user requests to the appropriate specialist: `AnalystAgent` for discovery and `QueryBuilderAgent` for SQL generation.
    *   It contains specific logic to handle compound requests, ensuring that if a user asks for both data discovery and an immediate query, it performs the discovery step first.

5.  **Resilient Error Handling**:
    *   The agent's Pydantic data models have been updated to be more flexible (e.g., making citation URIs optional). This, combined with updated instructions for the `root_agent`, allows the system to gracefully handle minor, non-critical formatting errors from the LLM without crashing, leading to a much more stable user experience.

## Architecture Overview

The system is a hierarchical multi-agent architecture where a central `root_agent` orchestrates several specialist sub-agents. The schema is loaded once at the beginning of the session via a callback, ensuring it's always available.

**Initial Turn Flow:**
`User -> root_agent (before_agent_callback loads schema) -> AnalystAgent -> User`

**Query Turn Flow:**
`User -> root_agent -> QueryBuilderAgent -> User -> QueryExecutionAgent -> User`

### Key Agent Descriptions

*   **`root_agent` (TeradataCoordinator):** The "Manager". It sits at the top of the hierarchy. It uses a `before_agent_callback` to ensure the schema is loaded, then routes user requests to the appropriate specialist. It is also responsible for the final synthesis and formatting of all responses presented to the user.

*   **`AnalystAgent`:** The "Scout". This agent's role is to perform data discovery. It reads the schema from the session state and provides the user with a detailed, structured overview of the available data and what analytical actions are possible.

*   **`QueryBuilderAgent`:** The "Engineer". This agent's sole focus is writing high-quality, grounded Teradata SQL. It is heavily constrained to use the session schema as the single source of truth for all database object names.

*   **`SqlExemplarAgent`:** The "Librarian". This agent provides the `QueryBuilderAgent` with relevant examples of query *patterns* from a JSON file, helping it structure complex queries correctly.

*   **`QueryExecutionAgent`:** The "Executor". This is a simple agent that takes a user's confirmation and a final SQL query and executes it against the database.

## Setup and Running

1.  **Environment Variables**: Ensure a `.env` file is present in the `dataagent` directory with the following required variables:
    *   `PROJECT_ID`
    *   `LOCATION`
    *   `MCP_SERVER_URL`

2.  **Run Locally**: From the project root directory, run the following command in your terminal:
    ```bash
    adk web
    ```
    This will start the local development server.
