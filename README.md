## City Intelligence Agent

This repository demonstrates **two different approaches** to building AI agents:

1. **Manual Agent Loop (Hardcoded Agent)**
2. **LangChain `create_agent()` Framework**


# Project Description

An Agentic AI project built using **LangChain**, **Mistral AI**, **OpenWeather API**, and **Tavily Search** that provides real-time weather information and the latest news for any city.

The goal of this project is to understand both **how AI agents work internally** and **how to build them using LangChain's production-ready abstractions.**


# Features

- Real-time Weather using OpenWeather API
- Latest News using Tavily Search
- Tool Calling with LLM
- Mistral AI Integration
- Human-in-the-Loop (HITL)
- Custom LangChain Tools
- Multi-turn Conversation Support
- Two Different Agent Architectures


# Tech Stack

- Python
- LangChain
- Mistral AI
- Tavily Search API
- OpenWeather API
- Rich
- python-dotenv


# Project Structure

```
Agents_basic/

│── manual_agents_hardcoded.py
│── langchain_agent_create-agent.py
│── requirements.txt
│── .env.example
│── README.md
```


# Approach 1 – Manual Agent Loop

This implementation builds an AI agent **without using `create_agent()`**.

Everything is handled manually:

- Conversation Memory
- Tool Calling
- Tool Execution
- Tool Responses
- Human Approval
- Final LLM Response

Workflow:

```
User
   │
   ▼
LLM
   │
   ▼
Tool Call?
   │
 ┌─┴───────────────┐
 │                 │
Yes               No
 │                 │
 ▼                 ▼
Human Approval   Final Response
 │
 ▼
Execute Tool
 │
 ▼
ToolMessage
 │
 ▼
LLM
 │
 ▼
Final Response
```

## Key Concepts Demonstrated

- bind_tools()
- HumanMessage
- ToolMessage
- Manual Agent Loop
- Tool Execution
- Message History
- Human-in-the-Loop (HITL)


# Approach 2 – LangChain create_agent()

This implementation uses LangChain's high-level `create_agent()` API.

Instead of manually handling the agent loop, LangChain manages:

- Conversation Flow
- Tool Execution
- Tool Responses
- Memory Handling
- Agent Reasoning

The project still includes **Human-in-the-Loop** using middleware.

Workflow:

```
User
 │
 ▼
create_agent()
 │
 ▼
LLM
 │
 ▼
Needs Tool?
 │
 ▼
Middleware
 │
 ▼
Human Approval
 │
 ▼
Execute Tool
 │
 ▼
LLM
 │
 ▼
Final Response
```

## Key Concepts Demonstrated

- `create_agent()`
- Middleware
- `wrap_tool_call`
- Human Approval
- Automatic Tool Routing


# Weather Tool

Uses the OpenWeather API to fetch:

- Current Temperature
- Weather Description

Example:

```
User:
What's the weather in Pune?

↓

Weather in Pune:
Clear Sky
29°C
```


# News Tool

Uses Tavily Search to retrieve:

- Latest News Headlines
- News Snippets
- Source URLs

Example:

```
User:
Latest news in Mumbai

↓

• Headline 1
• Headline 2
• Headline 3
```


# Human-in-the-Loop (HITL)

Before executing any external tool, the agent asks for user approval.

Example:

```
Agent wants to call 'get_weather'

Approve?

yes / no
```

This pattern is commonly used in production AI systems to prevent unwanted tool execution.


# Manual Agent vs create_agent()

**Manual Agent**
Implements the complete agent loop manually (tool calling, execution, and response handling).
Provides full control and customization over the agent's workflow and logic.
Best for learning and understanding how LLM agents work internally.

**create_agent()**
Automatically manages the agent loop, tool execution, and conversation flow.
Supports advanced features like middleware (e.g., Human-in-the-Loop) with minimal code.
Best for building scalable and production-ready AI agent applications.


# Environment Variables

Create a `.env` file.

```
MISTRAL_API_KEY=your_key

OPENWEATHER_API_KEY=your_key

TAVILY_API_KEY=your_key
```

# Learning Outcomes

This project helped me understand:

- AI Agent Architecture
- Tool Calling
- LangChain Tools
- Human-in-the-Loop Design
- Middleware
- Agent Reasoning
- External API Integration
- LLM Orchestration
- Difference between manual and framework-based agent development


# Author

Vedant Bade

Artificial Intelligence & Data Science Student

Focused on Machine Learning, Generative AI, Agentic AI and LLM Applications.