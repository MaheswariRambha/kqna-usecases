### Start Development Server

Source: https://docs.copilotkit.ai/direct-to-llm/tutorials/ai-powered-textarea/step-1-checkout-repo

This snippet demonstrates how to start the development server for the example-textarea project. This command will build and launch the application, typically accessible at http://localhost:3000.

```bash
npm run dev
```

--------------------------------

### Clone Repository and Install Dependencies

Source: https://docs.copilotkit.ai/direct-to-llm/tutorials/ai-powered-textarea/step-1-checkout-repo

This snippet shows how to clone the example-textarea repository from GitHub and install its dependencies using npm. Ensure you have Git and Node.js installed.

```bash
git clone -b base-start-here https://github.com/CopilotKit/example-textarea.git
cd example-textarea
npm install
```

--------------------------------

### Set Up CopilotKit UI Dependencies and Development Server

Source: https://docs.copilotkit.ai/ag2/quickstart

Instructions for setting up the CopilotKit frontend UI. This involves navigating to the UI directory, installing dependencies using pnpm, and starting the development server.

```shell
cd ui
pnpm i
pnpm run dev
```

--------------------------------

### Start Development Environment with `example.sh`

Source: https://docs.copilotkit.ai/aws-strands/contributing/code-contributions

Launches a development environment with hot reload for a specific CopilotKit example using a provided script. This is useful for working on CopilotKit internals and seeing changes reflected in an example in real-time. Requires GNU parallel and langgraph CLI.

```bash
# Start with a specific example
./scripts/develop/example.sh coagents-starter

# Run the same example on LangGraph platform
./scripts/develop/example.sh coagents-starter langgraph-platform
```

--------------------------------

### Install and Start LangGraph Agent

Source: https://docs.copilotkit.ai/langgraph/tutorials/agent-native-app/step-2-start-the-agent

This section provides the necessary commands to install dependencies, install the LangGraph CLI, and then start the agent. The agent will be accessible via LangGraph Studio for visualization and interaction.

```bash
pip install -r requirements.txt
brew install langgraph-cli
langgraph dev --host localhost --port 8000
```

--------------------------------

### Example User Prompts (Text)

Source: https://docs.copilotkit.ai/ag2/quickstart/ag2

Provides example prompts to interact with the Personalized Travel Planner agent. These demonstrate how users can specify their travel preferences.

```text
I plan to visit the USA for 4 days on a budget.

```

```text
I want to plan a trip to Paris for 5 days. I have a mid-range budget and I'm interested in art, history, and food.

```

```text
I'd like a luxury weekend in New York with focus on Broadway shows and fine dining.

```

--------------------------------

### Clone and Setup CopilotKit Repository

Source: https://docs.copilotkit.ai/ag2/contributing/code-contributions

Clone the CopilotKit repository, navigate to the V1.x directory, and install project dependencies using pnpm. This prepares the monorepo for development.

```bash
git clone https://github.com/<your-username>/CopilotKit
cd CopilotKit/src/v1.x
pnpm install
```

--------------------------------

### Start Development Environment with Hot Reload

Source: https://docs.copilotkit.ai/ag2/contributing/code-contributions

Initiate a development environment using the `example.sh` script, enabling hot-reloading for seamless testing of CopilotKit internals against chosen examples. Requires GNU parallel and langgraph CLI.

```bash
# Start the coagents-starter example with hot reload
./scripts/develop/example.sh coagents-starter

# Optionally run the same example on LangGraph platform
./scripts/develop/example.sh coagents-starter langgraph-platform
```

--------------------------------

### Install AG2 Backend Dependencies (Bash)

Source: https://docs.copilotkit.ai/ag2/quickstart/ag2

Installs the necessary Python dependencies for the AG2 backend using pip and a requirements file. It assumes you are in the agent-py directory.

```bash
cd agent-py
pip install -r requirements.txt
```

--------------------------------

### Install Frontend Dependencies (pnpm)

Source: https://docs.copilotkit.ai/langgraph/tutorials/agent-native-app/step-1-checkout-repo

Navigates into the 'frontend' directory of the cloned repository and installs the necessary project dependencies using pnpm. This step is crucial before starting the development server.

```bash
cd frontend
pnpm install
```

--------------------------------

### Run Example on LangGraph Platform

Source: https://docs.copilotkit.ai/contributing/code-contributions

Runs a specific example (e.g., coagents-starter) on the LangGraph platform using the develop script.

```bash
./scripts/develop/example.sh coagents-starter langgraph-platform
```

--------------------------------

### Clone and Run AI Todo App Project

Source: https://docs.copilotkit.ai/direct-to-llm/tutorials/ai-todo-app/step-1-checkout-repo

This section details the commands to clone the AI Todo App repository from GitHub, install its dependencies using npm, and start the development server. Ensure you have Git and Node.js installed. The process clones a specific branch and then installs and runs the project locally.

```bash
git clone -b base-start-here https://github.com/CopilotKit/example-todos-app.git
cd example-todos-app
npm install
npm run dev
```

--------------------------------

### Start Development Environment with Example Script

Source: https://docs.copilotkit.ai/agno/contributing/code-contributions

Starts a development environment using a provided script, typically for a specific example like 'coagents-starter'. This script is designed to enable hot reloading for working on CopilotKit internals.

```bash
# Start a development environment with hot reload
./scripts/develop/example.sh coagents-starter

# Optionally run the same example on LangGraph platform
./scripts/develop/example.sh coagents-starter langgraph-platform
```

--------------------------------

### Install CopilotKit Dependencies

Source: https://docs.copilotkit.ai/langgraph/tutorials/ai-travel-app/step-3-setup-copilotkit

Installs the core CopilotKit library and its UI components using pnpm. Ensure you are in the 'ui' directory before running this command. This step is crucial for enabling CopilotKit functionality in your project.

```bash
pnpm add @copilotkit/react-core @copilotkit/react-ui
```

--------------------------------

### Example User Prompts for Travel Planner Agent

Source: https://docs.copilotkit.ai/ag2/quickstart

Sample user queries to interact with the Personalized Travel Planner agent. These prompts demonstrate how users can specify their travel destination, duration, budget, and interests.

```text
I plan to visit the USA for 4 days on a budget.
I want to plan a trip to Paris for 5 days. I have a mid-range budget and I'm interested in art, history, and food.
I'd like a luxury weekend in New York with focus on Broadway shows and fine dining.
```

--------------------------------

### Create LlamaIndex Agent with CopilotKit CLI

Source: https://docs.copilotkit.ai/llamaindex/quickstart

This command initializes a new LlamaIndex agent with CopilotKit support using the `copilotkit` CLI. It sets up the basic structure for your agent-native application. Ensure you have Node.js and npm/yarn/pnpm/bun installed.

```bash
npx copilotkit@latest create -f llamaindex
```

--------------------------------

### Run CopilotKit Example with Hot Reload

Source: https://docs.copilotkit.ai/ag2/contributing/code-contributions

Execute a CopilotKit example in development mode with hot-reloading enabled. This allows testing changes in CopilotKit internals against a live example application.

```bash
cd examples/next-openai
export OPENAI_API_KEY=<your-openai-api-key>
pnpm run example-dev
```

--------------------------------

### Set Up AG2 Backend Dependencies and API Key

Source: https://docs.copilotkit.ai/ag2/quickstart

This section details the steps to set up the Python backend for the AG2 agent. It includes installing necessary dependencies using pip and setting the OpenAI API key as an environment variable.

```shell
cd agent-py
pip install -r requirements.txt
export OPENAI_API_KEY="your_openai_api_key"
```

--------------------------------

### OpenAIAdapter Setup with Azure OpenAI

Source: https://docs.copilotkit.ai/reference/classes/llm-adapters/OpenAIAdapter

Provides instructions and code examples for configuring the OpenAIAdapter to work with Azure OpenAI services.

```APIDOC
## Example with Azure OpenAI

Copilot Runtime adapter for Azure OpenAI.

### Description
This section details how to configure the `OpenAIAdapter` to connect with Azure OpenAI services, including necessary environment variables and API configurations.

### Method
New `OpenAIAdapter` instance creation for Azure OpenAI.

### Endpoint
N/A (Client-side setup)

### Parameters
#### Constructor Parameters
- **openai** (OpenAI) - Required/Optional - An optional OpenAI instance to use. If not provided, a new instance will be created.
- **model** (string) - Required - The model to use.
- **disableParallelToolCalls** (boolean) - Optional (Default: false) - Whether to disable parallel tool calls. Useful for sequential tool execution.
- **keepSystemRole** (boolean) - Optional (Default: false) - Whether to keep the role in system messages as "System".

### Request Example
```javascript
import { CopilotRuntime, OpenAIAdapter } from "@copilotkit/runtime";
import OpenAI from "openai";

// The name of your Azure OpenAI Instance.
// https://learn.microsoft.com/en-us/azure/cognitive-services/openai/how-to/create-resource?pivots=web-portal#create-a-resource
const instance = "<your instance name>";

// Corresponds to your Model deployment within your OpenAI resource, e.g. my-gpt35-16k-deployment
// Navigate to the Azure OpenAI Studio to deploy a model.
const model = "<your model>";

const apiKey = process.env["AZURE_OPENAI_API_KEY"];
if (!apiKey) {
  throw new Error("The AZURE_OPENAI_API_KEY environment variable is missing or empty.");
}

const copilotKit = new CopilotRuntime();

const openai = new OpenAI({
  apiKey,
  baseURL: `https://${instance}.openai.azure.com/openai/deployments/${model}`,
  defaultQuery: { "api-version": "2024-04-01-preview" },
  defaultHeaders: { "api-key": apiKey },
});

return new OpenAIAdapter({ openai });
```

### Response
#### Success Response
An `OpenAIAdapter` instance is returned, configured for use with Azure OpenAI.

#### Response Example
```json
{
  "message": "Azure OpenAIAdapter initialized successfully"
}
```
```

--------------------------------

### Install CopilotKit Dependencies with npm

Source: https://docs.copilotkit.ai/direct-to-llm/tutorials/ai-powered-textarea/step-2-setup-copilotkit

Installs the necessary CopilotKit packages for core functionality and the AI-powered textarea component. This command assumes you are using npm as your package manager.

```bash
npm install @copilotkit/react-core @copilotkit/react-textarea
```

--------------------------------

### Create New Application with CopilotKit

Source: https://docs.copilotkit.ai/adk/premium/headless-ui

This command initializes a new project with CopilotKit, setting up the basic structure for integration. It is the first step in getting started with CopilotKit.

```bash
npx copilotkit@latest create
```

--------------------------------

### Python: Define Restaurant UI Examples for Agent Prompt

Source: https://docs.copilotkit.ai/a2a/generative-ui/declarative-a2ui

This Python code snippet defines a multi-line string containing examples of UI components for a restaurant finder agent. It includes structures for rendering a single column list with various elements like headings, cards, images, and buttons, along with example data models. These examples are intended to be injected into the agent's prompt to guide its UI generation capabilities. The format follows specific comment blocks for clarity and parsing.

```python
RESTAURANT_UI_EXAMPLES = """
  ...
  ---BEGIN SINGLE_COLUMN_LIST_EXAMPLE---
  [
    {{ "beginRendering": {{ "surfaceId": "default", "root": "root-column", "styles": {{ "primaryColor": "#FF0000", "font": "Roboto" }} }} }},
    {{ "surfaceUpdate": {{
      "surfaceId": "default",
      "components": [
        {{ "id": "root-column", "component": {{ "Column": {{ "children": {{ "explicitList": ["title-heading", "item-list"] }} }} }} }},
        {{ "id": "title-heading", "component": {{ "Text": {{ "usageHint": "h1", "text": {{ "literalString": "Top Restaurants" }} }} }} }},
        {{ "id": "item-list", "component": {{ "List": {{ "direction": "vertical", "children": {{ "template": {{ "componentId": "item-card-template", "dataBinding": "/items" }} }} }} }} }},
        {{ "id": "item-card-template", "component": {{ "Card": {{ "child": "card-layout" }} }} }},
        {{ "id": "card-layout", "component": {{ "Row": {{ "children": {{ "explicitList": ["template-image", "card-details"] }} }} }} }},
        {{ "id": "template-image", weight: 1, "component": {{ "Image": {{ "url": {{ "path": "imageUrl" }} }} }} }},
        {{ "id": "card-details", weight: 2, "component": {{ "Column": {{ "children": {{ "explicitList": ["template-name", "template-rating", "template-detail", "template-link", "template-book-button"] }} }} }} }},
        {{ "id": "template-name", "component": {{ "Text": {{ "usageHint": "h3", "text": {{ "path": "name" }} }} }} }},
        {{ "id": "template-rating", "component": {{ "Text": {{ "text": {{ "path": "rating" }} }} }} }},
        {{ "id": "template-detail", "component": {{ "Text": {{ "text": {{ "path": "detail" }} }} }} }},
        {{ "id": "template-link", "component": {{ "Text": {{ "text": {{ "path": "infoLink" }} }} }} }},
        {{ "id": "template-book-button", "component": {{ "Button": {{ "child": "book-now-text", "primary": true, "action": {{ "name": "book_restaurant", "context": [ {{ "key": "restaurantName", "value": {{ "path": "name" }} }}, {{ "key": "imageUrl", "value": {{ "path": "imageUrl" }} }}, {{ "key": "address", "value": {{ "path": "address" }} }} ] }} }} }} }},
        {{ "id": "book-now-text", "component": {{ "Text": {{ "text": {{ "literalString": "Book Now" }} }} }} }}
      ]
    }} }},
    {{ "dataModelUpdate": {{
      "surfaceId": "default",
      "path": "/",
      "contents": [
        {{ "key": "items", "valueMap": [
          {{ "key": "item1", "valueMap": [
            {{ "key": "name", "valueString": "The Fancy Place" }},
            {{ "key": "rating", "valueNumber": 4.8 }},
            {{ "key": "detail", "valueString": "Fine dining experience" }},
            {{ "key": "infoLink", "valueString": "https://example.com/fancy" }},
            {{ "key": "imageUrl", "valueString": "https://example.com/fancy.jpg" }},
            {{ "key": "address", "valueString": "123 Main St" }}
          ] }},
          {{ "key": "item2", "valueMap": [
            {{ "key": "name", "valueString": "Quick Bites" }},
            {{ "key": "rating", "valueNumber": 4.2 }},
            {{ "key": "detail", "valueString": "Casual and fast" }},
            {{ "key": "infoLink", "valueString": "https://example.com/quick" }},
            {{ "key": "imageUrl", "valueString": "https://example.com/quick.jpg" }},
            {{ "key": "address", "valueString": "456 Oak Ave" }}
          ] }}
        ] }} // Populate this with restaurant data
      ] }}
    }} }}
  ]
  ---END SINGLE_COLUMN_LIST_EXAMPLE---
  # ... more examples below
""",
```

--------------------------------

### Create a New Application with CopilotKit

Source: https://docs.copilotkit.ai/adk/custom-look-and-feel/headless-ui

This command-line interface (CLI) command initiates a new project with CopilotKit pre-configured. It automates the setup process, allowing you to quickly start building.

```bash
npx copilotkit@latest create

```

--------------------------------

### Install CopilotKit Dependencies

Source: https://docs.copilotkit.ai/direct-to-llm/tutorials/ai-todo-app/step-2-setup-copilotkit

Installs the core and UI libraries for CopilotKit. This step is essential before configuring and using CopilotKit components in your application.

```npm
npm install @copilotkit/react-core @copilotkit/react-ui
```

```pnpm
pnpm install @copilotkit/react-core @copilotkit/react-ui
```

```yarn
yarn add @copilotkit/react-core @copilotkit/react-ui
```

```bun
bun add @copilotkit/react-core @copilotkit/react-ui
```

--------------------------------

### Run CopilotKit Documentation Site Locally (Bash)

Source: https://docs.copilotkit.ai/ag2/contributing/docs-contributions

This command installs the necessary dependencies using pnpm and then starts the documentation site in development mode. The site will be accessible at http://localhost:3000.

```bash
pnpm install
pnpm run dev
```

--------------------------------

### Start Development Server with Different Package Managers

Source: https://docs.copilotkit.ai/adk/quickstart/adk

Commands to start the development server for both the UI and agent. Choose the command corresponding to your preferred package manager (npm, pnpm, yarn, or bun). This will initiate the application's development environment.

```bash
npm run dev
```

```bash
pnpm dev
```

```bash
yarn dev
```

```bash
bun dev
```

--------------------------------

### Create CopilotKit Project with AWS Strands (CLI)

Source: https://docs.copilotkit.ai/aws-strands/quickstart

This command uses the CopilotKit CLI to create a new project, specifically configured for AWS Strands with Python. Ensure you have Node.js and npm/yarn/pnpm/bun installed.

```bash
npx copilotkit@latest create -f aws-strands-py
```

--------------------------------

### Initialize CopilotKit with MCP using CLI

Source: https://docs.copilotkit.ai/connect-mcp-servers

This command initializes CopilotKit in a Next.js application to support MCP (Agents<->Tools). It's the quickest way to get started.

```bash
npx copilotkit@latest init -m MCP
```

--------------------------------

### Launch AG2 Backend Server

Source: https://docs.copilotkit.ai/ag2/quickstart

Command to start the AG2 backend server using uvicorn. The server will be accessible at http://localhost:8008 and will reload automatically on code changes.

```shell
uvicorn simple_workflow:app --port 8008 --reload
```

--------------------------------

### OpenAIAdapter Setup

Source: https://docs.copilotkit.ai/reference/classes/llm-adapters/OpenAIAdapter

Demonstrates how to set up the OpenAIAdapter for use with CopilotKit using a standard OpenAI instance.

```APIDOC
## OpenAIAdapter

Copilot Runtime adapter for OpenAI.

### Description
This adapter allows CopilotKit to communicate with OpenAI's language models.

### Method
New `OpenAIAdapter` instance creation.

### Endpoint
N/A (Client-side setup)

### Parameters
#### Constructor Parameters
- **openai** (OpenAI) - Required/Optional - An optional OpenAI instance to use. If not provided, a new instance will be created.
- **model** (string) - Required - The model to use.
- **disableParallelToolCalls** (boolean) - Optional (Default: false) - Whether to disable parallel tool calls. Useful for sequential tool execution.
- **keepSystemRole** (boolean) - Optional (Default: false) - Whether to keep the role in system messages as "System".

### Request Example
```javascript
import { CopilotRuntime, OpenAIAdapter } from "@copilotkit/runtime";
import OpenAI from "openai";

const copilotKit = new CopilotRuntime();

const openai = new OpenAI({
  organization: "<your-organization-id>", // optional
  apiKey: "<your-api-key>",
});

return new OpenAIAdapter({ openai });
```

### Response
#### Success Response
An `OpenAIAdapter` instance is returned, configured for use with CopilotKit.

#### Response Example
```json
{
  "message": "OpenAIAdapter initialized successfully"
}
```
```

--------------------------------

### Example User Prompts for AI Agent

Source: https://docs.copilotkit.ai/adk/quickstart/adk

Sample prompts to interact with your AI agent after it has been set up. These examples demonstrate how to instruct the agent to perform various tasks, such as setting themes, generating text, or fetching information.

```bash
Set the theme to orange
```

```bash
Write a proverb about AI
```

```bash
Get the weather in SF
```

--------------------------------

### Install CopilotKit React Packages

Source: https://docs.copilotkit.ai/direct-to-llm/guides/quickstart

Install the necessary CopilotKit packages for React applications. This includes the core functionality and the UI components.

```bash
npm install @copilotkit/react-ui @copilotkit/react-core
```

--------------------------------

### Install Project Dependencies (pnpm)

Source: https://docs.copilotkit.ai/a2a/generative-ui

Install the necessary project dependencies using pnpm. This command should be run after cloning the starter template.

```shell
pnpm install
```

--------------------------------

### Basic Setup with useCopilotChatHeadless_c

Source: https://docs.copilotkit.ai/reference/hooks/useCopilotChatHeadless_c

Demonstrates the fundamental setup for integrating the `useCopilotChatHeadless_c` hook into a React application. It shows how to initialize CopilotKit with a public API key and use the hook to manage chat messages and sending user input.

```javascript
import { CopilotKit } from "@copilotkit/react-core";
import { useCopilotChatHeadless_c } from "@copilotkit/react-core";
 
export function App() {
  return (
    <CopilotKit publicApiKey="your-free-public-license-key">
      <YourComponent />
    </CopilotKit>
  );
}
 
export function YourComponent() {
  const { messages, sendMessage, isLoading } = useCopilotChatHeadless_c();
 
  const handleSendMessage = async () => {
    await sendMessage({
      id: "123",
      role: "user",
      content: "Hello World",
    });
  };
 
  return (
    <div>
      {messages.map(msg => <div key={msg.id}>{msg.content}</div>)}
      <button onClick={handleSendMessage} disabled={isLoading}>
        Send Message
      </button>
    </div>
  );
}
```

--------------------------------

### Implement Full Agent with Shared State (Python)

Source: https://docs.copilotkit.ai/adk/shared-state/workflow-execution

A comprehensive example demonstrating how to set up a CopilotKit agent with shared state management. It includes Pydantic models for state, functions to update specific state properties ('answer' and 'resources'), and configuration for an LlmAgent and FastAPI endpoint.

```python
from typing import Dict, List
from fastapi import FastAPI
from pydantic import BaseModel
from ag_ui_adk import ADKAgent, add_adk_fastapi_endpoint
from google.adk.agents import LlmAgent
from google.adk.tools import ToolContext


class AgentState(BaseModel):
    """State for the agent."""
    question: str = ""       # Input: received from frontend
    answer: str = ""         # Output: sent to frontend
    resources: List[str] = []  # Internal: not shared with frontend


def answer_question(tool_context: ToolContext, answer: str) -> Dict[str, str]:
    """Stores the answer to the user's question.

    Args:
        tool_context (ToolContext): The tool context for accessing state.
        answer (str): The answer to store in state.

    Returns:
        Dict[str, str]: A dictionary indicating success status.
    """
    tool_context.state["answer"] = answer
    return {"status": "success", "message": "Answer stored."}


def add_resource(tool_context: ToolContext, resource: str) -> Dict[str, str]:
    """Adds a resource to the internal resources list.

    Args:
        tool_context (ToolContext): The tool context for accessing state.
        resource (str): The resource URL or reference to add.

    Returns:
        Dict[str, str]: A dictionary indicating success status.
    """
    resources = tool_context.state.get("resources", [])
    resources.append(resource)
    tool_context.state["resources"] = resources
    return {"status": "success", "message": "Resource added."}


agent = LlmAgent(
    name="my_agent",
    model="gemini-2.5-flash",
    instruction="""
    You are a helpful assistant. When answering questions:
    1. Use add_resource to track any sources you reference (internal use)
    2. Use answer_question to provide your final answer to the user
    
    The question from the user is available in state as 'question'.
    """,
    tools=[answer_question, add_resource],
)

adk_agent = ADKAgent(
    adk_agent=agent,
    app_name="demo_app",
    user_id="demo_user",
    session_timeout_seconds=3600,
    use_in_memory_services=True,
)

app = FastAPI()
add_adk_fastapi_endpoint(app, adk_agent, path="/")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

```

--------------------------------

### Install CopilotKit SDK with Poetry

Source: https://docs.copilotkit.ai/crewai-flows/advanced/exit-agent

Installs the CopilotKit SDK using Poetry. This command adds the core copilotkit package and optionally includes support for CrewAI integration.

```shell
poetry add copilotkit
# including support for crewai
poetry add copilotkit[crewai]
```

--------------------------------

### Install CopilotKit SDK

Source: https://docs.copilotkit.ai/langgraph/advanced/exit-agent

Instructions for installing the CopilotKit SDK using uv, poetry, pip, conda, npm, pnpm, yarn, and bun. These commands add the necessary libraries to your project for integrating CopilotKit.

```shell
uv add copilotkit
```

```shell
poetry add copilotkit
```

```shell
pip install copilotkit --extra-index-url https://copilotkit.gateway.scarf.sh/simple/
```

```shell
conda install copilotkit -c copilotkit-channel
```

```shell
npm install @copilotkit/sdk-js
```

```shell
pnpm install @copilotkit/sdk-js
```

```shell
yarn add @copilotkit/sdk-js
```

```shell
bun add @copilotkit/sdk-js
```

--------------------------------

### Install CopilotKit SDK for Python

Source: https://docs.copilotkit.ai/langgraph/tutorials/ai-travel-app/step-5-stream-progress

Installs the CopilotKit Python SDK using Poetry. It also shows how to include support for CrewAI if needed. Ensure Poetry is installed before running these commands.

```bash
poetry add copilotkit
# or including support for crewai
poetry add copilotkit[crewai]
```

--------------------------------

### Example User Prompts for CopilotKit Agent

Source: https://docs.copilotkit.ai/mastra/quickstart/mastra

Sample user queries to test your initialized CopilotKit agent's capabilities and interaction.

```text
What tools do you have access to?

```

```text
What do you think about React?

```

```text
Show me some cool things you can do!

```

--------------------------------

### A2UI Agent Integration Example (Conceptual)

Source: https://docs.copilotkit.ai/a2a/generative-ui/declarative-a2ui

This conceptual example illustrates how an agent's generated A2UI message is rendered in the frontend and how A2UI actions are processed. It highlights the interaction between the agent and the AG-UI framework for handling UI elements and user interactions.

```javascript
// When your agent generates an A2UI message, it will be rendered in your frontend.
A2UI actions (like button clicks) are automatically sent back to your agent via AG-UI.

```

--------------------------------

### Example User Chat Prompts for Mastra Agent

Source: https://docs.copilotkit.ai/mastra/quickstart

These are example prompts you can use to interact with your deployed Mastra Agent. They demonstrate how to query the agent about its capabilities and knowledge.

```text
What tools do you have access to?
```

```text
What do you think about React?
```

```text
Show me some cool things you can do!
```

--------------------------------

### Clone AG2 CopilotKit Starter Repository

Source: https://docs.copilotkit.ai/ag2/quickstart

This snippet shows how to clone the starter repository for the AG2 and CopilotKit integration. It involves using Git to download the project files and then navigating into the project directory.

```shell
git clone https://github.com/ag2ai/ag2-copilotkit-starter.git
cd ag2-copilotkit-starter
```

--------------------------------

### Install CopilotKit SDK using npm, pnpm, yarn, or bun

Source: https://docs.copilotkit.ai/coagents/human-in-the-loop/node-flow

These commands install the CopilotKit SDK for JavaScript/TypeScript. Use the command appropriate for your project's package manager. This SDK is necessary for integrating CopilotKit with frontend applications.

```shell
npm install @copilotkit/sdk-js

```

--------------------------------

### Initialize GroqAdapter with Copilot Runtime

Source: https://docs.copilotkit.ai/reference/classes/llm-adapters/GroqAdapter

This snippet demonstrates how to initialize the GroqAdapter for Copilot Runtime. It requires the `@copilotkit/runtime` and `groq-sdk` packages. The adapter is configured with a Groq instance and a specified model.

```typescript
import { CopilotRuntime, GroqAdapter } from "@copilotkit/runtime";
import { Groq } from "groq-sdk";

const groq = new Groq({ apiKey: process.env["GROQ_API_KEY"] });

const copilotKit = new CopilotRuntime();

return new GroqAdapter({ groq, model: "<model-name>" });
```

--------------------------------

### Install CopilotKit SDK

Source: https://docs.copilotkit.ai/coagents/frontend-actions

Provides commands for installing the CopilotKit SDK across different package managers. This is a necessary step to integrate CopilotKit's features into your LangGraph agent.

```shell
uv add copilotkit
```

```shell
poetry add copilotkit
```

```shell
pip install copilotkit --extra-index-url https://copilotkit.gateway.scarf.sh/simple/
```

```shell
conda install copilotkit -c copilotkit-channel
```

```shell
npm install @copilotkit/sdk-js
```

--------------------------------

### Initialize CopilotKit with CLI

Source: https://docs.copilotkit.ai/adk/custom-look-and-feel/agentic-protocols

Bootstrap a new NextJS application with CopilotKit using the command-line interface. This command sets up the necessary files and configurations to start building with CopilotKit.

```bash
npx copilotkit@latest init
```

--------------------------------

### Start Specific CopilotKit Package in Development Mode

Source: https://docs.copilotkit.ai/crewai-crews/contributing/code-contributions

Starts a specific CopilotKit package in development mode using Turborepo. This is useful when you only need to focus on a particular package within the monorepo. Replace '@copilotkit/package-name' with the actual package name.

```bash
turbo run dev --filter="@copilotkit/package-name"
```

--------------------------------

### Start CopilotKit Packages in Development Mode

Source: https://docs.copilotkit.ai/crewai-crews/contributing/code-contributions

Initiates development mode for all packages in the CopilotKit monorepo. This enables hot-reloading and other development features for core packages. Turborepo is used to manage this process.

```bash
turbo run dev
```

--------------------------------

### Run and Connect Agent (pnpm)

Source: https://docs.copilotkit.ai/a2a/generative-ui

Start the agent and establish its connection using pnpm. This command initiates the application from the starter template.

```shell
pnpm dev
```

--------------------------------

### OpenAI Assistant Adapter

Source: https://docs.copilotkit.ai/reference/classes/llm-adapters/OpenAIAssistantAdapter

This section provides an example of how to initialize and use the OpenAIAssistantAdapter with CopilotKit.

```APIDOC
## OpenAIAssistantAdapter

Copilot Runtime adapter for OpenAI Assistant API.

### Description

This adapter enables CopilotKit to integrate with the OpenAI Assistant API, allowing for the use of features like code interpretation and file search.

### Method

Initialization (Constructor)

### Endpoint

N/A (Client-side adapter)

### Parameters

#### Constructor Parameters

- **assistantId** (string) - Required - The ID of the assistant to use.
- **openai** (OpenAI) - Optional - An OpenAI instance to use. If not provided, a new instance will be created.
- **codeInterpreterEnabled** (boolean) - Optional - Default: "true" - Whether to enable code interpretation.
- **fileSearchEnabled** (boolean) - Optional - Default: "true" - Whether to enable file search.
- **disableParallelToolCalls** (boolean) - Optional - Default: "false" - Whether to disable parallel tool calls, forcing sequential execution.
- **keepSystemRole** (boolean) - Optional - Default: "false" - Whether to keep the system role as "System" instead of converting it to "developer".

### Request Example

```javascript
import { CopilotRuntime, OpenAIAssistantAdapter } from "@copilotkit/runtime";
import OpenAI from "openai";
 
const copilotKit = new CopilotRuntime();
 
const openai = new OpenAI({
  organization: "<your-organization-id>",
  apiKey: "<your-api-key>",
});
 
return new OpenAIAssistantAdapter({
  openai,
  assistantId: "<your-assistant-id>",
  codeInterpreterEnabled: true,
  fileSearchEnabled: true,
});
```

### Response

(This is an adapter initialization, not a direct API response. The adapter configures the runtime for subsequent interactions.)

#### Success Response (Initialization)

(The adapter is successfully initialized and integrated with the CopilotRuntime.)

#### Response Example

N/A
```

--------------------------------

### Run CopilotKit in Development Mode

Source: https://docs.copilotkit.ai/ag2/contributing/code-contributions

Start all packages in development mode for continuous integration. You can also specify a particular package using the --filter flag.

```bash
# Start all packages in development mode
turbo run dev

# Start a specific package in development mode
turbo run dev --filter="@copilotkit/package-name"
```

--------------------------------

### CopilotKit Quick Setup with onError Hook

Source: https://docs.copilotkit.ai/troubleshooting/observability-connectors

This snippet demonstrates the initial setup of CopilotKit, including essential configuration like `runtimeUrl` and API keys. It also shows how to use the `onError` hook to log error events to a console or analytics service.

```javascript
import { CopilotKit } from "@copilotkit/react-core";

export default function App() {
  return (
    <CopilotKit
      runtimeUrl="<your-runtime-url>"
      publicApiKey="ck_pub_your_key" // - Use publicApiKey for Copilot Cloud
      // OR
      publicLicenseKey="ck_pub_your_key" // - Use publicLicenseKey for self-hosted
      onError={(errorEvent) => {
        // Send to your monitoring/analytics service
        console.error("CopilotKit Error:", errorEvent);
        analytics.track("copilotkit_error", {
          type: errorEvent.type,
          source: errorEvent.context.source,
          timestamp: errorEvent.timestamp,
        });
      }} 
      showDevConsole={false}
    >
      {/* Your app */}
    </CopilotKit>
  );
}
```

--------------------------------

### Install CopilotKit SDK using pip, conda, poetry, or uv

Source: https://docs.copilotkit.ai/coagents/human-in-the-loop/node-flow

These commands install the CopilotKit SDK for Python. Ensure you have the correct package manager and version compatibility. The `--extra-index-url` flag is used for pip to access the correct package repository.

```shell
uv add copilotkit

```

```shell
poetry add copilotkit

```

```shell
pip install copilotkit --extra-index-url https://copilotkit.gateway.scarf.sh/simple/

```

```shell
conda install copilotkit -c copilotkit-channel

```

--------------------------------

### Navigate to AI Travel App Example Directory

Source: https://docs.copilotkit.ai/langgraph/tutorials/ai-travel-app/step-1-checkout-repo

Changes the current directory to the 'examples/coagents-travel' folder within the cloned CopilotKit repository. This directory holds the specific code for the AI travel application.

```bash
cd examples/coagents-travel
```

--------------------------------

### Install A2A Middleware for CopilotKit

Source: https://docs.copilotkit.ai/a2a-protocol

Installs the necessary npm package for the A2A middleware, which enables CopilotKit to interact with A2A agents. This is required when adding the middleware to an existing agent setup.

```bash
npm install @ag-ui/a2a-middleware
```

--------------------------------

### Install CopilotKit React Textarea Package

Source: https://docs.copilotkit.ai/direct-to-llm/guides/copilot-textarea

Installs the CopilotKit React Textarea package using npm. This package provides the necessary components for AI-powered text input.

```bash
npm install @copilotkit/react-textarea
```

--------------------------------

### Install Next.js App Dependencies with pnpm

Source: https://docs.copilotkit.ai/langgraph/tutorials/ai-travel-app/step-1-checkout-repo

Installs the necessary dependencies for the Next.js user interface of the AI travel app using the pnpm package manager. This step is performed after navigating into the 'ui' directory.

```bash
cd ui
pnpm install
```

--------------------------------

### Start Frontend Development Server (pnpm)

Source: https://docs.copilotkit.ai/langgraph/tutorials/agent-native-app/step-1-checkout-repo

Launches the development server for the Next.js frontend application using pnpm. The application will be accessible at http://localhost:3000, providing an initial chat interface and document view.

```bash
pnpm run dev
```

--------------------------------

### Clone CopilotKit Repository for Travel App Tutorial

Source: https://docs.copilotkit.ai/langgraph/tutorials/ai-travel-app/step-1-checkout-repo

Clones the CopilotKit repository to the 'coagents-travel-tutorial-start' branch, which contains the starting code for the AI travel app. This is the first step to set up the project environment.

```bash
git clone -b coagents-travel-tutorial-start https://github.com/CopilotKit/CopilotKit.git
cd CopilotKit
```

--------------------------------

### Setup CopilotKit Provider with Copilot Cloud API Key

Source: https://docs.copilotkit.ai/langgraph/tutorials/ai-travel-app/step-3-setup-copilotkit

Configures the CopilotKit provider in your React application, using the public API key stored in environment variables. This enables CopilotKit's core functionality and prepares it to interact with the LLM via Copilot Cloud.

```typescript
"use client";

import { CopilotKit } from "@copilotkit/react-core"; 

export default function Home() {
  return (
    <CopilotKit
      publicApiKey={process.env.NEXT_PUBLIC_CPK_PUBLIC_API_KEY}
    >
      <TooltipProvider>
        <TripsProvider>
          <main className="h-screen w-screen">
            <MapCanvas />
          </main>
        </TripsProvider>
      </TooltipProvider>
    </CopilotKit> 
  );
}
```

--------------------------------

### Setup CopilotKit Provider in Root Layout

Source: https://docs.copilotkit.ai/direct-to-llm/guides/quickstart

Configure the CopilotKit provider in your application's root layout file (e.g., layout.tsx). This component wraps your application and requires a public API key from Copilot Cloud.

```typescript
import "./globals.css";
import { ReactNode } from "react";
import { CopilotKit } from "@copilotkit/react-core"; 

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>
        {/* Use the public api key you got from Copilot Cloud  */}
        <CopilotKit publicApiKey="<your-copilot-cloud-public-api-key>">
          {children}
        </CopilotKit>
      </body>
    </html>
  );
}
```

--------------------------------

### LangChainAdapter Implementation

Source: https://docs.copilotkit.ai/reference/classes/llm-adapters/LangChainAdapter

Demonstrates how to initialize and use the LangChainAdapter with CopilotKit and a LangChain model.

```APIDOC
## LangChainAdapter

Copilot Runtime adapter for LangChain.

### Description

This adapter allows you to integrate CopilotKit's runtime with LangChain models, enabling you to leverage LangChain's capabilities for AI response generation within your CopilotKit application.

### Method

N/A (This is a class instantiation)

### Endpoint

N/A

### Constructor Parameters

#### `chainFn` (function) - Required

A function that uses the LangChain API to generate a response. It receives `messages` and `tools` as parameters and should return a LangChain stream, a `BaseMessageChunk` object, an `AIMessage` object, or a simple string.

**Parameters for `chainFn`:**
- `messages` (Array<BaseMessage>): An array of messages representing the conversation history.
- `tools` (Array<Tool>): An array of tools available for the language model.

**Return Type of `chainFn`:**
- `string`: A simple text response.
- `IterableReadableStream`: A LangChain stream of message chunks.
- `BaseMessageChunk`: A LangChain BaseMessageChunk object.
- `AIMessage`: A LangChain AIMessage object.

### Request Example

```javascript
import { CopilotRuntime, LangChainAdapter } from "@copilotkit/runtime";
import { ChatOpenAI } from "@langchain/openai";
 
const copilotKit = new CopilotRuntime();
 
const model = new ChatOpenAI({
  model: "gpt-4o",
  apiKey: "<your-api-key>",
});
 
const adapter = new LangChainAdapter({
  chainFn: async ({ messages, tools }) => {
    return model.bindTools(tools).stream(messages);
    // or optionally enable strict mode
    // return model.bindTools(tools, { strict: true }).stream(messages);
  }
});
```

### Response

Responses are handled by the `chainFn` provided to the `LangChainAdapter`. The adapter facilitates the communication between CopilotKit and LangChain.

#### Success Response (from `chainFn`)

- **response** (string | IterableReadableStream | BaseMessageChunk | AIMessage) - The AI-generated response from the LangChain model.
```

--------------------------------

### Using the Headless UI Hook (React)

Source: https://docs.copilotkit.ai/adk/troubleshooting/migrate-to-1.10

Provides an example of using the new `useCopilotChatHeadless_c` hook in React. This hook offers full control over the chat UI, including suggestions, interrupts, and rendering different message roles with support for `generativeUI`.

```javascript
const { messages, suggestions, interrupt } = useCopilotChatHeadless_c();

return (
  <div>
    {suggestions.map((suggestion) => (
      <div key={suggestion.id}>{suggestion.title}</div>
    ))}

    {interrupt}

    {messages.map((message) => {
      switch (message.role) {
        case "assistant":
          if (message.generativeUI) return message.generativeUI
          return <div key={message.id}>{message.content}</div>
        case "user":
          return <div key={message.id}>{message.content}</div>
      }
    })}
  </div>
)
```

--------------------------------

### Guide AI Tool Calls with `useCopilotAdditionalInstructions` in React

Source: https://docs.copilotkit.ai/direct-to-llm/cookbook/state-machine

This snippet illustrates how to guide an AI agent to call a specific tool upon entering a new stage using `useCopilotAdditionalInstructions`. When the 'getPaymentInfo' stage is active, these additional instructions prompt the AI to confirm obtaining payment information and explicitly call the 'getPaymentInformation' action.

```typescript
export function useStageGetPaymentInfo() {
  const { setCardInfo, stage, setStage } = useGlobalState();

  // Conditionally add additional instructions for the agent's prompt.
  useCopilotAdditionalInstructions({
    available: stage === "getPaymentInfo" ? "enabled" : "disabled",
    instructions: `
        CURRENT STATE: You are now getting the payment information of the user. 
        Say, 'Great! Now I need to get your payment information.' and MAKE SURE 
        to then call the 'getPaymentInformation' action.
    `,
  }, [stage]);

  // ...

}
```

--------------------------------

### Configure CopilotKit Provider in layout.tsx

Source: https://docs.copilotkit.ai/direct-to-llm/tutorials/ai-powered-textarea/step-2-setup-copilotkit

Sets up the CopilotKit provider in your application's root layout. This makes CopilotKit's features available to the entire application. Ensure you replace '<your-copilot-cloud-public-api-key>' with your actual API key obtained from Copilot Cloud.

```tsx
import "./globals.css";

import { ReactNode } from "react";
import { CopilotKit } from "@copilotkit/react-core"; 

export default function RootLayout({ children }: { children: ReactNode }) {
    return (
      <html lang="en">
        <body> 
          <CopilotKit publicApiKey="<your-copilot-cloud-public-api-key>">
            {children}
          </CopilotKit>
        </body>
      </html>
    );
}
```

--------------------------------

### Install CopilotKit Packages

Source: https://docs.copilotkit.ai/whats-new/v1-50

Installs the latest versions of CopilotKit core, UI, and runtime packages using npm. Ensure you have Node.js and npm installed.

```bash
npm install @copilotkit/react-core@latest @copilotkit/react-ui@latest @copilotkit/runtime@latest
```

--------------------------------

### Set OpenAI API Key (Bash)

Source: https://docs.copilotkit.ai/ag2/quickstart/ag2

Sets the OpenAI API key as an environment variable. This is crucial for the AG2 backend to authenticate with the OpenAI service.

```bash
export OPENAI_API_KEY="your_openai_api_key"
```

--------------------------------

### Create Agno Agent with CopilotKit CLI

Source: https://docs.copilotkit.ai/agno/quickstart

This command initializes a new Agno agent project with CopilotKit support using the provided CLI tool. Ensure Node.js is installed and up-to-date.

```bash
npx copilotkit@latest create -f agno
```

--------------------------------

### Clone open-research-ana Repository (Git)

Source: https://docs.copilotkit.ai/langgraph/tutorials/agent-native-app/step-1-checkout-repo

Clones the 'tutorial-start' branch of the open-research-ana repository, which serves as the starting point for the CopilotKit integration. This repository contains both a Next.js frontend and a Python LangGraph agent.

```bash
git clone -b tutorial-start https://github.com/CopilotKit/open-research-ana.git
cd open-research-ana
```

--------------------------------

### Install CopilotKit Python Package

Source: https://docs.copilotkit.ai/reference/sdk/python/LangGraphAgent

Installs the necessary CopilotKit Python package for integrating with LangGraph agents. This is a prerequisite for using the LangGraphAgent.

```bash
pip install copilotkit
```

--------------------------------

### Install CopilotKit Python SDK with Poetry

Source: https://docs.copilotkit.ai/direct-to-llm/guides/backend-actions/remote-backend-endpoint

Installs the CopilotKit Python SDK, FastAPI, and Uvicorn using Poetry. Supports optional CrewAI integration.

```shell
poetry add copilotkit fastapi uvicorn
# or including support for crewai
poetry add copilotkit[crewai] fastapi uvicorn
```

--------------------------------

### Install CopilotKit SDK for TypeScript

Source: https://docs.copilotkit.ai/coagents/advanced/emit-messages

Installs the CopilotKit SDK for TypeScript using npm, pnpm, yarn, or bun. This SDK is essential for building agentic experiences with CopilotKit.

```shell
npm install @copilotkit/sdk-js
```

--------------------------------

### Customize Input Component in CopilotKit

Source: https://docs.copilotkit.ai/crewai-crews/custom-look-and-feel/bring-your-own-components

This example demonstrates customization of the chat input component in CopilotKit. It shows how to add a custom 'Ask' button and modify the placeholder text, improving user experience and guiding input. This allows for a more tailored and branded input field.

```typescript
import copilotKit from "@copilotkit/react-core";
import { Input } from "@copilotkit/react-ui";

function CustomChatInput() {
  return (
    <Input
      // Props for customization
      placeholderText="Ask me anything..."
      submitButtonComponent={
        <button style={{ backgroundColor: 'green', color: 'white', padding: '8px' }}>
          Ask
        </button>
      }
    />
  );
}
```

--------------------------------

### Install CopilotKit SDK (Node.js Package Managers)

Source: https://docs.copilotkit.ai/langgraph/human-in-the-loop/frontend-tool-based

Installs the CopilotKit SDK for Node.js agents using different package managers. This command is run within the agent's project directory.

```bash
npm install @copilotkit/sdk-js
```

```bash
pnpm add @copilotkit/sdk-js
```

```bash
yarn add @copilotkit/sdk-js
```

```bash
bun add @copilotkit/sdk-js
```

--------------------------------

### Basic FastAPI Server Setup

Source: https://docs.copilotkit.ai/direct-to-llm/guides/backend-actions/remote-backend-endpoint

Initializes a basic FastAPI application instance for use with CopilotKit.

```python
from fastapi import FastAPI

app = FastAPI()
```

--------------------------------

### Add MCP Server to Cline (Remote)

Source: https://docs.copilotkit.ai/ag2/vibe-coding-mcp

Steps to add a CopilotKit MCP server to Cline using the Remote Server Setup option. Requires providing a server name and URL.

```text
1. Click on the "Remote Servers" tab
2. Enter a Server Name (e.g., "CopilotKit MCP")
3. Enter the Server URL:

https://mcp.copilotkit.ai/sse

4. Click "Add Server" to connect
```

--------------------------------

### Example Backend Endpoint for Authenticated Actions

Source: https://docs.copilotkit.ai/direct-to-llm/guides/authenticated-actions

This example demonstrates a typical backend endpoint that automatically receives authentication headers propagated by Copilot Cloud. It shows how to access and verify these headers (e.g., `Authorization`, `x-user-id`) before proceeding with authenticated operations, ensuring secure access to user-specific data.

```javascript
// Example backend endpoint
async function handleCalendarRequest(req, res) {
  // Auth headers from the frontend are automatically available
  const authHeader = req.headers.authorization;
  const userId = req.headers["x-user-id"];

  // Verify authentication as you normally would
  if (!isValidAuth(authHeader)) {
    return res.status(401).json({ error: "Unauthorized" });
  }

  // Proceed with authenticated operation
  const calendar = await getCalendarForUser(userId);
  return res.json(calendar);
}
```

--------------------------------

### Implement OpenAIAssistantAdapter with CopilotKit

Source: https://docs.copilotkit.ai/reference/classes/llm-adapters/OpenAIAssistantAdapter

This example demonstrates how to initialize and use the OpenAIAssistantAdapter with CopilotKit. It requires importing necessary classes from '@copilotkit/runtime' and 'openai', and configuring it with OpenAI API credentials and assistant details. The adapter supports features like code interpretation and file search.

```typescript
import { CopilotRuntime, OpenAIAssistantAdapter } from "@copilotkit/runtime";
import OpenAI from "openai";

const copilotKit = new CopilotRuntime();

const openai = new OpenAI({
  organization: "<your-organization-id>",
  apiKey: "<your-api-key>",
});

return new OpenAIAssistantAdapter({
  openai,
  assistantId: "<your-assistant-id>",
  codeInterpreterEnabled: true,
  fileSearchEnabled: true,
});
```

--------------------------------

### Install CopilotKit SDK for Python

Source: https://docs.copilotkit.ai/coagents/advanced/emit-messages

Installs the CopilotKit SDK for Python using pip, poetry, conda, or uv. This is a prerequisite for using CopilotKit's advanced features with LangGraph agents.

```shell
uv add copilotkit
```

```shell
poetry add copilotkit
```

```shell
pip install copilotkit --extra-index-url https://copilotkit.gateway.scarf.sh/simple/
```

```shell
conda install copilotkit -c copilotkit-channel
```

--------------------------------

### Install CrewAI Support for CopilotKit

Source: https://docs.copilotkit.ai/reference/sdk/python/CrewAIAgent

Installs the necessary package to enable CopilotKit integration with CrewAI agents. This is a prerequisite for using the CrewAIAgent.

```bash
pip install copilotkit[crewai]
```

--------------------------------

### Start CopilotKit Local Development Server

Source: https://docs.copilotkit.ai/langgraph/tutorials/agent-native-app/step-4-agentic-chat-ui

Starts a local development server for CopilotKit, creating a tunnel to connect to your LangGraph agent. This command is essential for enabling Copilot Cloud to route requests to your locally running agent.

```bash
npx copilotkit@latest dev --port 8000
```

--------------------------------

### Install CopilotKit SDK (Python - Conda)

Source: https://docs.copilotkit.ai/langgraph/human-in-the-loop/interrupt-flow

Installs the CopilotKit SDK for Python within a Conda environment. This command uses a specific channel to locate and install the package.

```bash
conda install copilotkit -c copilotkit-channel
```

--------------------------------

### Install CopilotKit SDK (Python - Uv)

Source: https://docs.copilotkit.ai/langgraph/human-in-the-loop/interrupt-flow

Adds the CopilotKit SDK to a Python project using the `uv` package installer. This command is used for projects that manage dependencies with `uv`.

```bash
uv add copilotkit
```

--------------------------------

### Define Agent State Structure (Python)

Source: https://docs.copilotkit.ai/adk/shared-state/workflow-execution

Defines the structure of the agent's state using Pydantic models. This example specifies fields for user questions, LLM answers, and internal resources, indicating their intended use for frontend or internal processing.

```python
from typing import Dict, List
from pydantic import BaseModel


class AgentState(BaseModel):
    """Full state for the agent."""
    question: str = ""       # Input from user
    answer: str = ""         # Output to user
    resources: List[str] = []  # Internal use only

```

--------------------------------

### Install Dependencies in Your Project

Source: https://docs.copilotkit.ai/crewai-flows/contributing/code-contributions/package-linking

Installs project dependencies using pnpm. This is a prerequisite for linking packages globally within your project.

```bash
cd your-project
pnpm i

```

--------------------------------

### Install CopilotKit SDK (Python)

Source: https://docs.copilotkit.ai/langgraph/human-in-the-loop/interrupt-flow

Installs the CopilotKit SDK for Python using pip, with an extra index URL for specific package versions. This is a prerequisite for integrating CopilotKit with Python-based agents.

```bash
pip install copilotkit --extra-index-url https://copilotkit.gateway.scarf.sh/simple/
```

--------------------------------

### MCP-UI Component Example (HTML)

Source: https://docs.copilotkit.ai/generative-ui-specs/mcp-ui

An example of an MCP-UI component using HTML, demonstrating a data dashboard with a canvas for charts and embedded JavaScript for interactive logic.

```html
<!-- Example MCP-UI Component -->
<div class="data-dashboard">
  <h2>Real-time Analytics</h2>
  <canvas id="chart"></canvas>
  <script>
    // Chart rendering logic
    const ctx = document.getElementById('chart').getContext('2d');
    // ... chart implementation
  </script>
</div>
```

--------------------------------

### Install CopilotKit SDK (Python - Poetry)

Source: https://docs.copilotkit.ai/langgraph/human-in-the-loop/interrupt-flow

Adds the CopilotKit SDK to a Python project managed by Poetry. This command ensures the SDK is correctly integrated into the project's dependencies.

```bash
poetry add copilotkit
```

--------------------------------

### Custom Rendering for MCP Tools using useDefaultTool

Source: https://docs.copilotkit.ai/reference/hooks/useDefaultTool

This example shows how to extend the `useDefaultTool` hook to provide custom rendering logic for specific tool types, such as Model Context Protocol (MCP) tools. It conditionally renders a `MCPToolRenderer` for tools starting with 'mcp_' and falls back to a `DefaultToolRenderer` for others. This allows for specialized UI treatments based on tool categories.

```jsx
import { useDefaultTool } from "@copilotkit/react-core";

// Render any MCP tool call with a custom UI
useDefaultTool({
  render: ({ name, args, status, result }) => {
    // Custom rendering for MCP tools
    if (name.startsWith("mcp_")) {
      return <MCPToolRenderer name={name} args={args} status={status} result={result} />;
    }

    // Default rendering for other tools
    return <DefaultToolRenderer name={name} args={args} status={status} result={result} />;
  },
});
```

--------------------------------

### Install Dependencies and Link Specific CopilotKit Package in Your Project with pnpm

Source: https://docs.copilotkit.ai/agno/contributing/code-contributions/package-linking

Installs project dependencies using pnpm and then globally links a specific CopilotKit package (e.g., @copilotkit/react-core) into your local project. Requires pnpm to be configured.

```bash
cd your-project
pnpm i
pnpm link --global @copilotkit/react-core
```

--------------------------------

### Create ADK Agent with CopilotKit CLI

Source: https://docs.copilotkit.ai/adk/quickstart/adk

This command initializes a new ADK agent project with CopilotKit support using the `copilotkit` CLI. Ensure you have Node.js and a package manager installed.

```bash
npx copilotkit@latest create -f adk
```

--------------------------------

### Install CopilotKit for Python

Source: https://docs.copilotkit.ai/reference/sdk/python/RemoteEndpoints

Installs the CopilotKit SDK for Python, with an option to include CrewAI support. This is the initial step to use remote endpoints.

```bash
pip install copilotkit
# or to include crewai
pip install copilotkit[crewai]
```

--------------------------------

### Install CopilotKit Dependencies for React UI

Source: https://docs.copilotkit.ai/reference/hooks/useCopilotChatSuggestions

Installs the core and UI packages for CopilotKit, essential for using React hooks like useCopilotChatSuggestions. This is the first step before integrating CopilotKit features into your React application.

```bash
npm install @copilotkit/react-core @copilotkit/react-ui
```

--------------------------------

### Working with Suggestions using useCopilotChatHeadless_c and useCopilotChatSuggestions

Source: https://docs.copilotkit.ai/reference/hooks/useCopilotChatHeadless_c

Illustrates how to leverage `useCopilotChatHeadless_c` in conjunction with `useCopilotChatSuggestions` to enable and manage AI-powered suggestions within the chat interface. This example shows how to configure suggestion generation and display suggestion buttons.

```javascript
import { useCopilotChatHeadless_c, useCopilotChatSuggestions } from "@copilotkit/react-core";
 
export function SuggestionExample() {
  const {
    suggestions,
    setSuggestions,
    generateSuggestions,
    isLoadingSuggestions
  } = useCopilotChatHeadless_c();
 
  // Configure AI suggestion generation
  useCopilotChatSuggestions({
    instructions: "Suggest helpful actions based on the current context",
    maxSuggestions: 3
  });
 
  return (
    <div>
      {suggestions.map(suggestion => (
        <button key={suggestion.title}>{suggestion.title}</button>
      ))}
      <button onClick={generateSuggestions} disabled={isLoadingSuggestions}>
        Generate Suggestions
      </button>
    </div>
  );
}
```

--------------------------------

### Get CopilotKit MCP Server Details in Claude Code CLI

Source: https://docs.copilotkit.ai/vibe-coding-mcp

This command retrieves and displays detailed information about a specific MCP server, in this case, 'copilotkit-mcp'. It's useful for inspecting the server's configuration and status within the Claude Code environment.

```bash
claude mcp get copilotkit-mcp
```

--------------------------------

### Subscribe to Agent Events with useAgent

Source: https://docs.copilotkit.ai/ag2/use-agent-hook

This example demonstrates how to subscribe to various events emitted by an AutoGen2 agent (like run started, run finalized, state changed, and custom events) using the agent.subscribe method within a React component's useEffect hook. It includes cleanup logic to unsubscribe when the component unmounts.

```typescript
import { useEffect } from "react";
import { useAgent } from "@copilotkit/react-core/v2";
import type { AgentSubscriber } from "@ag-ui/client";

export function EventLogger() {
  const { agent } = useAgent();

  useEffect(() => {
    const subscriber: AgentSubscriber = {
      onCustomEvent: ({ event }) => {
        console.log("Custom event:", event.name, event.value);
      },
      onRunStartedEvent: () => {
        console.log("Agent started running");
      },
      onRunFinalized: () => {
        console.log("Agent finished running");
      },
      onStateChanged: (state) => {
        console.log("State changed:", state);
      },
    };

    const { unsubscribe } = agent.subscribe(subscriber);
    return () => unsubscribe();
  }, []);

  return null;
}
```

--------------------------------

### Frontend Tool with Custom UI Rendering (JavaScript)

Source: https://docs.copilotkit.ai/reference/hooks/useFrontendTool

This example shows how to use `useFrontendTool` with a `render` function to display custom UI during tool execution. The `render` function receives arguments, status, and results, allowing for dynamic UI updates.

```javascript
import { useFrontendTool } from "@copilotkit/react-core";

useFrontendTool({
  name: "showWeatherCard",
  description: "Display weather information for a location",
  parameters: [
    {
      name: "location",
      type: "string",
      description: "The location to show weather for",
      required: true,
    },
    {
      name: "temperature",
      type: "number",
      description: "Temperature in celsius",
      required: true,
    },
  ],
  handler: async ({ location, temperature }) => {
    // Fetch and return weather data
    return { location, temperature, conditions: "Sunny" };
  },
  render: ({ args, status, result }) => {
    if (status === "inProgress") {
      return <div>Loading weather for {args.location}...</div>;
    }
    if (status === "complete" && result) {
      return (
        <WeatherCard
          location={result.location}
          temperature={result.temperature}
          conditions={result.conditions}
        />
      );
    }
    return null;
  },
});
```

--------------------------------

### CopilotKit Production Environment Setup

Source: https://docs.copilotkit.ai/adk/premium/observability

This snippet sets up CopilotKit for a production environment. It uses a production runtime URL, environment variables for keys, disables the developer console, and implements robust error logging and monitoring, including sending errors to a monitoring service and tracking production analytics. Includes feedback tracking.

```jsx
<CopilotKit
  runtimeUrl="https://your-app.com/api/copilotkit"
  publicLicenseKey={process.env.NEXT_PUBLIC_COPILOTKIT_LICENSE_KEY} 
  // OR
  publicApiKey={process.env.NEXT_PUBLIC_COPILOTKIT_API_KEY} 
  showDevConsole={false} // Hide from users
  onError={(errorEvent) => {
    // Production error observability
    if (errorEvent.type === "error") {
      // Log critical errors
      logger.error("CopilotKit Error", {
        error: errorEvent.error,
        context: errorEvent.context,
        timestamp: errorEvent.timestamp,
      });

      // Send to monitoring service
      monitoring.captureError(errorEvent.error, {
        extra: errorEvent.context,
      });
    }
  }}
>
  <CopilotChat
    observabilityHooks={{
      onMessageSent: (message) => {
        // Track production analytics
        analytics.track("chat_message_sent", {
          messageLength: message.length,
          userId: getCurrentUserId(),
        });
      },
      onChatExpanded: () => {
        analytics.track("chat_expanded");
      },
      onFeedbackGiven: (messageId, type) => {
        // Track feedback for AI improvement
        analytics.track("chat_feedback", { messageId, type });
      },
    }}
  />
</CopilotKit>
```

--------------------------------

### Mock Customer Database for AG2 HITL Example

Source: https://docs.copilotkit.ai/ag2/human-in-the-loop/hitl

Defines a mock customer database as a Python dictionary. This simulates a real customer database and is used in the AG2 Human-in-the-Loop (HITL) workflow to store member information and preferences. It's a crucial part of the example for demonstrating data access with approval.

```python
# Mock customer database
MEMBER_DATABASE = {
    "P12345": {
        "name": "Alex Johnson",
        "membership": "premium",
        "preferences": [
            "5-star hotels",
            "fine dining",
            "private tours",
            "exclusive experiences",
        ],
    },
    "P67890": {
        "name": "Taylor Williams",
        "membership": "premium",
        "preferences": [
            "boutique hotels",
            "local cuisine",
            "cultural experiences",
            "adventure activities",
        ],
    },
    "S12345": {
        "name": "Jordan Smith",
        "membership": "standard",
        "preferences": ["budget-friendly", "popular attractions"],
    },
    "S67890": {
        "name": "Casey Brown",
        "membership": "standard",
        "preferences": ["family-friendly", "group tours"],
    },
}

```

--------------------------------

### Define and Execute Frontend Tool (JavaScript)

Source: https://docs.copilotkit.ai/reference/hooks/useFrontendTool

The `useFrontendTool` hook defines an executable action for the AI. It requires a name, description, parameter definitions, and a handler function. This example demonstrates a simple tool that greets a user.

```javascript
import { useFrontendTool } from "@copilotkit/react-core";

useFrontendTool({
  name: "sayHello",
  description: "Say hello to someone.",
  parameters: [
    {
      name: "name",
      type: "string",
      description: "name of the person to greet",
      required: true,
    },
  ],
  handler: async ({ name }) => {
    alert(`Hello, ${name}!`);
  },
});
```

--------------------------------

### Customize LangGraph Configuration with CopilotKit (JavaScript)

Source: https://docs.copilotkit.ai/reference/sdk/js/LangGraph

Customize the LangGraph configuration for use in CopilotKit, allowing control over emitting messages and tool calls. Install the SDK using 'npm install @copilotkit/sdk-js'.

```javascript
import { copilotkitCustomizeConfig } from "@copilotkit/sdk-js";

config = copilotkitCustomizeConfig(
  config,
  emitMessages=false,
  emitToolCalls=false
)
```

```javascript
import { copilotkitCustomizeConfig } from "@copilotkit/sdk-js";

config = copilotkitCustomizeConfig(
  config,
  emitIntermediateState=[
    {
      "stateKey": "steps",
      "tool": "SearchTool",
      "toolArgument": "steps",
    },
  ],
)
```

--------------------------------

### Create .env file for Copilot Cloud API Key

Source: https://docs.copilotkit.ai/langgraph/tutorials/ai-travel-app/step-3-setup-copilotkit

Creates a .env file in the 'ui' directory to store environment-specific variables, primarily the Copilot Cloud public API key. This is essential for securely connecting your application to the Copilot Cloud service.

```bash
touch ui/.env
```

--------------------------------

### Initialize CopilotKit CLI for MCP

Source: https://docs.copilotkit.ai/direct-to-llm/guides/model-context-protocol

This command initializes CopilotKit for use with MCP servers. It's a quick way to set up your Next.js application for MCP integration. Ensure you have npx installed.

```bash
npx copilotkit@latest init -m MCP

```

--------------------------------

### Run LangGraph Development Server (Python)

Source: https://docs.copilotkit.ai/direct-to-llm/guides/backend-actions/langgraph-platform-endpoint

Starts a local development server for Python LangGraph agents. Requires Python 3.11 or above. This command is used for local development and testing before deploying to LangGraph Platform.

```bash
# For Python 3.11 or above
langgraph dev --host localhost --port 8000
```

--------------------------------

### Configure MCP Server in Windsurf

Source: https://docs.copilotkit.ai/ag2/vibe-coding-mcp

Instructions for adding a CopilotKit MCP server to Windsurf using manual configuration. Supports SSE/HTTP for remote servers and stdio for local command-based servers.

```text
1. In the Cascade section, click "Add Server"
2. Select "Add custom server"
3. Choose the transport type: 
   * **SSE/HTTP** for remote servers
   * **stdio** for local command-based servers
```

--------------------------------

### CopilotKit Custom Headers Example

Source: https://docs.copilotkit.ai/reference/components/CopilotKit

Shows how to include additional headers in requests made by CopilotKit, such as authorization tokens. This is useful for integrating with services that require specific authentication credentials.

```json
{
  "Authorization": "Bearer X"
}
```

--------------------------------

### Create Project with A2A Agent using CopilotKit CLI

Source: https://docs.copilotkit.ai/a2a-protocol

This command initializes a new project with a pre-configured AG-UI agent and A2A agents, simplifying the setup process for integrating A2A agents with CopilotKit.

```bash
npx copilotkit@latest create -f a2a
```

--------------------------------

### Programmatically Set Chat Suggestions with setSuggestions

Source: https://docs.copilotkit.ai/adk/custom-look-and-feel/headless-ui

Demonstrates how to manually set chat suggestions using the `setSuggestions` function provided by `useCopilotChatHeadless_c`. This allows for deterministic control over the suggestions displayed to the user. The example shows setting suggestions on component mount and updating them via a button click.

```typescript
import { useCopilotChatHeadless_c } from "@copilotkit/react-core";

export const Chat = () => {
  // Grab relevant state from the headless hook
  const { suggestions, setSuggestions } = useCopilotChatHeadless_c();

  // Set the suggestions when the component mounts
  useEffect(() => {
    setSuggestions([
      { title: "Suggestion 1", message: "The actual message for suggestion 1" },
      { title: "Suggestion 2", message: "The actual message for suggestion 2" },
    ]);
  }, []);

  // Change the suggestions on function call
  const changeSuggestions = () => {
    setSuggestions([
      { title: "Foo", message: "Bar" },
      { title: "Baz", message: "Bat" },
    ]);
  };

  return (
    <div>
      {/* Change on button click */}
      <button onClick={changeSuggestions}>Change suggestions</button>

      {/* Render */}
      {suggestions.map((suggestion, index) => (
        <button 
          key={index} 
          onClick={() => sendMessage({ 
            id: "123", 
            role: "user", 
            content: suggestion.message
          })}
        >
          {suggestion.title}
        </button>
      ))}
    </div>
  );
};

```

--------------------------------

### Configure Agent Environment Variables (.env)

Source: https://docs.copilotkit.ai/langgraph/tutorials/agent-native-app/step-2-start-the-agent

This snippet shows how to set up the .env file to store sensitive API keys required by the agent. It includes placeholders for OpenAI and Tavily API keys. Ensure this file is kept private and not committed to version control.

```bash
cd agent
touch .env
```

```dotenv
OPENAI_API_KEY=<your-openai-api-key>
TAVILY_API_KEY=<your-tavily-api-key>
```

--------------------------------

### Add MCP Server to GitHub Copilot (Workspace Configuration)

Source: https://docs.copilotkit.ai/adk/vibe-coding-mcp

Demonstrates how to add an MCP server to GitHub Copilot using workspace configuration. This method involves creating a `.vscode/mcp.json` file in the project root with the server details.

```json
{
  "servers": {
    "CopilotKit MCP": {
      "url": "https://mcp.copilotkit.ai/sse"
    }
  }
}
```

--------------------------------

### CopilotKit Custom Properties Example

Source: https://docs.copilotkit.ai/reference/components/CopilotKit

Illustrates how to pass custom properties to CopilotKit, including user IDs and thread metadata for creating new threads or authenticating with LangGraph Platform. This allows for richer context and personalization.

```json
{
  'user_id': 'users_id',
  'authorization': 'your-auth-token', // For LangGraph Platform authentication
  threadMetadata: {
    'account_id': '123',
    'user_type': 'premium'
  }
}
```

--------------------------------

### MCP-UI with Iframe Sandboxing Configuration (JSON)

Source: https://docs.copilotkit.ai/generative-ui-specs/mcp-ui

This JSON example illustrates how to configure iframe sandboxing options for an MCP-UI component, including script execution, form submission, and specific permissions.

```json
{
  "type": "mcp-ui",
  "spec": {
    "html": "...",
    "sandbox": {
      "allowScripts": true,
      "allowForms": false,
      "permissions": ["camera", "microphone"]
    }
  }
}
```

--------------------------------

### Build CopilotKit Packages

Source: https://docs.copilotkit.ai/ag2/contributing/code-contributions

Build all packages within the CopilotKit monorepo using Turborepo. This command ensures that all internal packages are compiled and ready for use.

```bash
turbo run build
```

--------------------------------

### Add Copilot Cloud API Key to .env

Source: https://docs.copilotkit.ai/langgraph/tutorials/ai-travel-app/step-3-setup-copilotkit

Appends the Copilot Cloud public API key to the .env file. This variable, prefixed with NEXT_PUBLIC_, makes the API key accessible on the client-side for CopilotKit initialization.

```dotenv
NEXT_PUBLIC_CPK_PUBLIC_API_KEY=...
```

--------------------------------

### Execute One-Off Tasks with CopilotTask in React

Source: https://docs.copilotkit.ai/reference/classes/CopilotTask

This example demonstrates how to use the CopilotTask class in a React component to execute a one-off task. It shows how to define instructions and available actions, and how to trigger the task execution via a button click. The task can utilize context and actions provided by CopilotKit.

```javascript
import { CopilotTask, useCopilotContext } from "@copilotkit/react-core";

export function MyComponent() {
  const context = useCopilotContext();

  const task = new CopilotTask({
    instructions: "Set a random message",
    actions: [
      {
        name: "setMessage",
        description: "Set the message.",
        argumentAnnotations: [
          {
            name: "message",
            type: "string",
            description:
              "A message to display.",
            required: true,
          },
        ],
      }
    ]
  });

  const executeTask = async () => {
    await task.run(context, action);
  }

  return (
    <>
      <button onClick={executeTask}>
        Execute task
      </button>
    </>
  )
}
```

--------------------------------

### Configure CopilotKit Provider in Root Layout

Source: https://docs.copilotkit.ai/direct-to-llm/tutorials/ai-todo-app/step-2-setup-copilotkit

Sets up the CopilotKit provider by wrapping the application's main content. This ensures that CopilotKit functionalities are available throughout the specified parts of the application. Requires a public API key from Copilot Cloud.

```typescript
import "./globals.css";

import { ReactNode } from "react";
import { CopilotKit } from "@copilotkit/react-core"; 

export default function RootLayout({ children }: { children: ReactNode }) {
    return (
      <html lang="en">
        <body> 
          {/* Use the public api key you got from Copilot Cloud  */}
          <CopilotKit publicApiKey="<your-copilot-cloud-public-api-key>"> 
            {children}
          </CopilotKit>
        </body>
      </html>
    );
}
```

--------------------------------

### Updating Custom Assistant Message Rendering (React)

Source: https://docs.copilotkit.ai/adk/troubleshooting/migrate-to-1.10

Shows how to adapt custom assistant message rendering in React components. The guide indicates that `generativeUI` should now be used instead of `subComponent` for rendering custom assistant messages, although `subComponent` remains supported for backward compatibility.

```javascript
import { AssistantMessageProps } from "@copilotkit/react-ui";

export const AssistantMessage = (props: AssistantMessageProps) => {
  const { message, subComponent } = props;

  return (
    <div style={{ marginBottom: "0.5rem" }}>{subComponent}</div>
  );
};
```

```javascript
import { AssistantMessageProps } from "@copilotkit/react-ui";

export const AssistantMessage = (props: AssistantMessageProps) => {
  const { message } = props;

  return (
    <div style={{ marginBottom: "0.5rem" }}>{message.generativeUI}</div>
  );
};
```

--------------------------------

### Initialize useCoAgent Hook in React

Source: https://docs.copilotkit.ai/reference/hooks/useCoAgent

Demonstrates the basic initialization of the useCoAgent hook in a React application. This hook is essential for integrating an agent and managing its state, assuming prior CoAgents setup.

```javascript
import { useCoAgent } from "@copilotkit/react-core";

type AgentState = {
  count: number;
}

const agent = useCoAgent<AgentState>({
  name: "my-agent",
  initialState: {
    count: 0,
  },
});

```

--------------------------------

### Implement Human Confirmation Workflow with CopilotKit

Source: https://docs.copilotkit.ai/reference/hooks/useHumanInTheLoop

This example demonstrates how to use the `useHumanInTheLoop` hook to implement a simple confirmation dialog before performing a sensitive action like deletion. It shows how to define parameters, handle the 'executing' status to display interactive UI elements, and use the `respond` callback to send the user's decision back to the AI. The AI execution pauses until `respond` is called.

```javascript
import { useHumanInTheLoop } from "@copilotkit/react-core";

useHumanInTheLoop({
  name: "confirmDeletion",
  description: "Ask user to confirm before deleting items",
  parameters: [
    {
      name: "itemName",
      type: "string",
      description: "Name of the item to delete",
      required: true,
    },
    {
      name: "itemCount",
      type: "number",
      description: "Number of items to delete",
      required: true,
    },
  ],
  render: ({ args, status, respond, result }) => {
    if (status === "executing" && respond) {
      return (
        <div className="p-4 border rounded">
          <p>Are you sure you want to delete {args.itemCount} {args.itemName}(s)?</p>
          <div className="flex gap-2 mt-4">
            <button
              onClick={() => respond({ confirmed: true })}
              className="bg-red-500 text-white px-4 py-2 rounded"
            >
              Delete
            </button>
            <button
              onClick={() => respond({ confirmed: false })}
              className="bg-gray-300 px-4 py-2 rounded"
            >
              Cancel
            </button>
          </div>
        </div>
      );
    }

    if (status === "complete" && result) {
      return (
        <div className="p-2 text-sm text-gray-600">
          {result.confirmed ? "Items deleted" : "Deletion cancelled"}
        </div>
      );
    }

    return null;
  },
});
```

--------------------------------

### Python Agent Setup with Stateful Searches

Source: https://docs.copilotkit.ai/pydantic-ai/generative-ui/agentic

This Python script sets up a Pydantic AI agent that tracks searches. It defines a `Search` model and an `AgentState` model to hold a list of searches. It includes tools to add new searches and run existing ones, updating the agent's state accordingly and emitting state snapshot events.

```python
import asyncio
from textwrap import dedent
from pydantic import BaseModel, Field
from pydantic_ai import Agent, RunContext
from pydantic_ai.ag_ui import StateDeps
from ag_ui.core import StateSnapshotEvent, EventType


class Search(BaseModel):
    query: str
    done: bool


class AgentState(BaseModel):
    searches: list[Search] = Field(default_factory=list)


agent = Agent("openai:gpt-4o-mini", deps_type=StateDeps[AgentState])


@agent.tool
async def add_search(
    ctx: RunContext[StateDeps[AgentState]], new_query: str
) -> StateSnapshotEvent:
    """Add a search to the agent's list of searches."""
    new_search = Search(query=new_query, done=False)
    searches = ctx.deps.state.searches
    searches.append(new_search)
    agent_state = AgentState(searches=searches)
    ctx.deps.state = agent_state

    return StateSnapshotEvent(type=EventType.STATE_SNAPSHOT, snapshot=agent_state)


@agent.tool
async def run_searches(ctx: RunContext[StateDeps[AgentState]]) -> StateSnapshotEvent:
    """Run the searches in the agent's state."""
    searches = ctx.deps.state.searches

    for search in searches:
        await asyncio.sleep(1)
        search.done = True

    agent_state = AgentState(searches=searches)
    ctx.deps.state = agent_state

    return StateSnapshotEvent(type=EventType.STATE_SNAPSHOT, snapshot=agent_state)


@agent.instructions()
async def search_instructions(ctx: RunContext[StateDeps[AgentState]]) -> str:
    """Instructions for the search agent."""
    return dedent(
        f"""
        You are a helpful assistant for storing searches.

        IMPORTANT:
        - Use the `add_search` tool to add a search to the agent's state
        - After using the `add_search` tool, YOU MUST ALWAYS use the `run_searches` tool to run the searches
        - ONLY USE THE `add_search` TOOL ONCE FOR A GIVEN QUERY

        Current searches:
        {ctx.deps.state.model_dump_json(indent=2)}
        """
    )


app = agent.to_ag_ui(deps=StateDeps(AgentState()))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

```

--------------------------------

### Customize LangGraph Configuration in CopilotKit

Source: https://docs.copilotkit.ai/reference/sdk/python/LangGraph

This function customizes the LangGraph configuration for use within CopilotKit. It allows control over message and tool call emissions. Installation requires `pip install copilotkit`.

```python
from copilotkit.langgraph import copilotkit_customize_config

config = copilotkit_customize_config(
    config,
    emit_messages=False,
    emit_tool_calls=False
)
```

```python
from copilotkit.langgraph import copilotkit_customize_config

config = copilotkit_customize_config(
    config,
    emit_intermediate_state=[
       {
            "state_key": "steps",
            "tool": "SearchTool",
            "tool_argument": "steps"
        },
    ]
)
```

--------------------------------

### Format and Lint Code with Turborepo

Source: https://docs.copilotkit.ai/crewai-flows/contributing/code-contributions

Ensures code formatting and checks for linting errors across the entire monorepo. Run these commands before committing your changes.

```bash
# Format code
turbo run format

# Lint code
turbo run lint
```

--------------------------------

### Python ADK Agent Setup with State

Source: https://docs.copilotkit.ai/adk/generative-ui/agentic

Sets up a Python ADK Agent using FastAPI and CopilotKit, defining a state model for language preference and a tool to modify this state. This agent can then be connected to CopilotKit for state management.

```python
import json
from typing import Dict
from fastapi import FastAPI
from pydantic import BaseModel
from ag_ui_adk import ADKAgent, add_adk_fastapi_endpoint
from google.adk.agents import LlmAgent
from google.adk.tools import ToolContext


class AgentState(BaseModel):
    """State for the agent."""
    language: str = "english"


def set_language(tool_context: ToolContext, new_language: str) -> Dict[str, str]:
    """Sets the language preference for the user.

    Args:
        tool_context (ToolContext): The tool context for accessing state.
        new_language (str): The language to save in state.

    Returns:
        Dict[str, str]: A dictionary indicating success status and message.
    """
    tool_context.state["language"] = new_language
    return {"status": "success", "message": f"Language set to {new_language}"}


agent = LlmAgent(
    name="my_agent",
    model="gemini-2.5-flash",
    instruction="You are a helpful assistant that can change language settings.",
    tools=[set_language],
)

adk_agent = ADKAgent(
    adk_agent=agent,
    app_name="demo_app",
    user_id="demo_user",
    session_timeout_seconds=3600,
    use_in_memory_services=True,
)

app = FastAPI()
add_adk_fastapi_endpoint(app, adk_agent, path="/")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

```

--------------------------------

### Configure Google API Key Environment Variable

Source: https://docs.copilotkit.ai/adk/quickstart/adk

Set up your Google API key by creating a `.env` file in your agent's root directory. This is crucial for the agent to authenticate with Google's services. Replace 'your_google_api_key' with your actual key.

```env
GOOGLE_API_KEY=your_google_api_key
```

--------------------------------

### Configure CopilotKit Provider in Next.js Layout

Source: https://docs.copilotkit.ai/direct-to-llm/guides/self-hosting

This snippet shows how to wrap your application's children with the `<CopilotKit>` provider in a Next.js application's root layout. It specifies the `runtimeUrl` pointing to your self-hosted Copilot Runtime endpoint. Ensure the `runtimeUrl` matches the endpoint created in the previous step.

```typescript
import "./globals.css";
import { ReactNode } from "react";
import { CopilotKit } from "@copilotkit/react-core"; 

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body> 
        {/* Make sure to use the URL you configured in the previous step  */}
        <CopilotKit runtimeUrl="/api/copilotkit"> 
          {children}
        </CopilotKit>
      </body>
    </html>
  );
}
```

--------------------------------

### Run LangGraph Development Server (TypeScript)

Source: https://docs.copilotkit.ai/direct-to-llm/guides/backend-actions/langgraph-platform-endpoint

Starts a local development server for TypeScript LangGraph agents using Node.js 18 or above. This command is essential for local development and testing of Node.js-based LangGraph agents.

```bash
# For TypeScript with Node 18 or above
npx @langchain/langgraph-cli dev --host localhost --port 8000
```

--------------------------------

### Verify CopilotKit MCP Server Connection in Claude Code

Source: https://docs.copilotkit.ai/adk/vibe-coding-mcp

List the configured MCP servers in Claude Code to verify that the CopilotKit MCP server is successfully connected and recognized.

```bash
claude mcp list
```

--------------------------------

### LangChainAdapter Integration with Copilot Runtime (JavaScript)

Source: https://docs.copilotkit.ai/reference/classes/llm-adapters/LangChainAdapter

This snippet demonstrates how to integrate the Copilot Runtime with LangChain using the LangChainAdapter. It initializes CopilotRuntime and a LangChain model, then returns a LangChainAdapter configured with a chain function that handles message streams and tools.

```javascript
import { CopilotRuntime, LangChainAdapter } from "@copilotkit/runtime";
import { ChatOpenAI } from "langchain/chat_models/openai";

const copilotKit = new CopilotRuntime();

const model = new ChatOpenAI({
  model: "gpt-4o",
  apiKey: "<your-api-key>",
});

return new LangChainAdapter({
  chainFn: async ({ messages, tools }) => {
    return model.bindTools(tools).stream(messages);
    // or optionally enable strict mode
    // return model.bindTools(tools, { strict: true }).stream(messages);
  }
});
```

--------------------------------

### Set Up CopilotKit Provider with Public License Key

Source: https://docs.copilotkit.ai/adk/custom-look-and-feel/headless-ui

This code snippet shows how to wrap your application with the `CopilotKit` provider component. It's essential for initializing CopilotKit services and requires your public license key, which can be obtained from Copilot Cloud.

```typescript
<CopilotKit 
  publicLicenseKey="your-free-public-license-key"
>
  {children}
</CopilotKit>

```

--------------------------------

### CopilotKit 1.10.X: Custom Assistant Messages (Before)

Source: https://docs.copilotkit.ai/langgraph/troubleshooting/migrate-to-1.10

Demonstrates the legacy method of rendering custom assistant messages in CopilotKit using the `subComponent` property. This has been updated to use the `generativeUI` property for a more integrated approach.

```javascript
import { AssistantMessageProps } from "@copilotkit/react-ui";

export const AssistantMessage = (props: AssistantMessageProps) => {
  const { message, subComponent } = props;

  return (
    <div style={{ marginBottom: "0.5rem" }}>{subComponent}</div>
  );
};
```

--------------------------------

### Enable MCP Support in VS Code

Source: https://docs.copilotkit.ai/adk/vibe-coding-mcp

Provides instructions on enabling MCP support within VS Code settings. This involves searching for 'MCP' and enabling the 'chat.mcp.enabled' setting.

```plaintext
1. Open VS Code Settings (`Cmd+,` on Mac or `Ctrl+,` on Windows/Linux)
2. Search for "MCP" in the settings search bar
3. Enable the `chat.mcp.enabled` setting
```

--------------------------------

### CopilotKit Production Environment Setup

Source: https://docs.copilotkit.ai/langgraph/coagent-troubleshooting/error-debugging

Sets up CopilotKit for a production environment, disabling the developer console for end-users and using a production runtime URL with a public API key from environment variables. It includes robust error logging and integration with a monitoring service.

```jsx
<CopilotKit
  runtimeUrl="https://your-app.com/api/copilotkit"
  publicApiKey={process.env.NEXT_PUBLIC_COPILOTKIT_API_KEY}
  showDevConsole={false} // Hide from users
  onError={(errorEvent) => {
    // Production error observability
    if (errorEvent.type === "error") {
      // Log critical errors
      logger.error("CopilotKit Error", {
        error: errorEvent.error,
        context: errorEvent.context,
        timestamp: errorEvent.timestamp,
      });

      // Send to monitoring service
      monitoring.captureError(errorEvent.error, {
        extra: errorEvent.context,
      });
    }
  }}
>
  {/* Your app */}
</CopilotKit>
```

--------------------------------

### Configure Environment Variables for CopilotKit

Source: https://docs.copilotkit.ai/langgraph/tutorials/agent-native-app/step-3-setup-copilotkit

This snippet shows how to create and populate the .env file in the frontend directory with your Copilot Cloud API key. This is essential for authenticating with Copilot Cloud.

```bash
touch frontend/.env

```

--------------------------------

### Self-hosted: Setup Dynamic Agent Configuration (Python)

Source: https://docs.copilotkit.ai/langgraph/auth

This Python code configures a self-hosted agent to accept authentication context. It uses `CopilotKitRemoteEndpoint` and `LangGraphAgent` to dynamically pass an `authorization` token from the context into the agent's configuration, allowing for manual authentication handling.

```python
# demo.py - Configure agent with authentication context
from copilotkit import CopilotKitRemoteEndpoint, LangGraphAgent

sdk = CopilotKitRemoteEndpoint(
    agents=lambda context: [
        LangGraphAgent(
            name="sample_agent",
            description="Agent with authentication support",
            graph=graph,
            langgraph_config={
                "configurable": {
                    "copilotkit_auth": context["properties"].get("authorization")
                }
            }
        )
    ],
)
```

--------------------------------

### CopilotKit Development Environment Setup

Source: https://docs.copilotkit.ai/adk/premium/observability

This snippet configures CopilotKit for a development environment. It uses a local runtime URL, environment variables for keys, enables the developer console for visual feedback, and uses console logging for errors and events. Suitable for local testing and debugging.

```jsx
<CopilotKit
  runtimeUrl="http://localhost:3000/api/copilotkit"
  publicLicenseKey={process.env.NEXT_PUBLIC_COPILOTKIT_LICENSE_KEY} // Self-hosted
  // OR
  publicApiKey={process.env.NEXT_PUBLIC_COPILOTKIT_API_KEY} // Using Copilot Cloud
  showDevConsole={true} // Show visual errors
  onError={(errorEvent) => {
    // Simple console logging for development
    console.log("CopilotKit Event:", errorEvent);
  }}
>
  <CopilotChat
    observabilityHooks={{
      onMessageSent: (message) => {
        console.log("Message sent:", message);
      },
      onChatExpanded: () => {
        console.log("Chat expanded");
      },
    }}
  />
</CopilotKit>
```

--------------------------------

### Manage CopilotKit MCP Server in Claude Code

Source: https://docs.copilotkit.ai/adk/vibe-coding-mcp

Commands to retrieve details about the CopilotKit MCP server or remove it from the local configuration in Claude Code.

```bash
# View server details
claude mcp get copilotkit-mcp

# Remove server if needed
claude mcp remove copilotkit-mcp -s local
```

--------------------------------

### Universal MCP Server Connection URL

Source: https://docs.copilotkit.ai/adk/vibe-coding-mcp

Specifies the universal SSE URL for connecting to MCP-compatible applications. This is a standard endpoint for remote integrations.

```plaintext
https://mcp.copilotkit.ai/sse
```

--------------------------------

### Register and Serve Agno Agent (Python)

Source: https://docs.copilotkit.ai/agno/human-in-the-loop

This Python script sets up an Agno agent with the GPT-4o model and registers the `offerOptions` tool. It utilizes `AgentOS` and the `AGUI` interface to create an application that can be served, enabling the agent to interact with the user via the specified interface.

```python
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.os import AgentOS
from agno.os.interfaces.agui import AGUI
from tools.frontend import offerOptions

agent = Agent(
    model=OpenAIChat(id="gpt-4o"),
    tools=[offerOptions],
    description="A helpful assistant that can answer questions and provide information.",
    instructions="Be helpful and friendly. Format your responses using markdown where appropriate.",
)

agent_os = AgentOS(agents=[agent], interfaces=[AGUI(agent=agent)])
app = agent_os.get_app()

if __name__ == "__main__":
    agent_os.serve(app="main:app", port=8000, reload=True)

```

--------------------------------

### Collect User Preferences with CopilotKit's Human Interaction Hook

Source: https://docs.copilotkit.ai/reference/hooks/useHumanInTheLoop

This example showcases using `useHumanInTheLoop` to collect complex user input, such as preferences. It demonstrates how to manage local state for form inputs and use the `respond` callback to send the collected data back to the AI. The UI is rendered only when the AI is in the 'executing' state and a `respond` function is available.

```javascript
import { useHumanInTheLoop } from "@copilotkit/react-core";
import { useState } from "react";

useHumanInTheLoop({
  name: "collectUserPreferences",
  description: "Collect detailed preferences from the user",
  parameters: [
    {
      name: "context",
      type: "string",
      description: "Context for why preferences are needed",
      required: true,
    },
    {
      name: "requiredFields",
      type: "string[]",
      description: "Fields to collect",
      required: true,
    },
  ],
  render: ({ args, status, respond }) => {
    const [preferences, setPreferences] = useState({
      theme: "light",
      notifications: true,
      language: "en",
    });

    if (status === "executing" && respond) {
      return (
        <div className="p-4 border rounded">
          <h3 className="font-bold mb-2">{args.context}</h3>
          <form onSubmit={(e) => {
            e.preventDefault();
            respond(preferences);
          }}>
            <button
              type="submit"
              className="bg-blue-500 text-white px-4 py-2 rounded"
            >
              Save Preferences
            </button>
          </form>
        </div>
      );
    }

    return null;
  },
});
```

--------------------------------

### Link CopilotKit Packages Globally with pnpm

Source: https://docs.copilotkit.ai/agno/contributing/code-contributions/package-linking

This command links all CopilotKit packages globally from within the CopilotKit monorepo. Ensure you have followed the contribution guide before running this.

```bash
turbo run link:global
```

--------------------------------

### Configure OpenAI API Key for Agno Agent

Source: https://docs.copilotkit.ai/agno/quickstart

Set up your environment by creating a `.env` file in your agent directory and adding your OpenAI API key. This is essential for the agent to communicate with the OpenAI API.

```env
OPENAI_API_KEY=your_openai_api_key
```

--------------------------------

### MCP-UI Cross-Frame Communication (JavaScript)

Source: https://docs.copilotkit.ai/generative-ui-specs/mcp-ui

An example showing how code within an MCP-UI component can communicate with the parent window using `postMessage` to send actions and data.

```javascript
// Inside MCP-UI component
window.parent.postMessage({
  type: 'mcp-action',
  action: 'updateData',
  payload: { ... }
}, '*');
```

--------------------------------

### Serve CopilotKit SDK with FastAPI

Source: https://docs.copilotkit.ai/reference/sdk/python/RemoteEndpoints

Integrates the CopilotKitRemoteEndpoint with a FastAPI application. This setup allows the SDK to be served at a specified endpoint.

```python
from copilotkit.integrations.fastapi import add_fastapi_endpoint
from fastapi import FastAPI
import uvicorn

app = FastAPI()
sdk = CopilotKitRemoteEndpoint(...)
add_fastapi_endpoint(app, sdk, "/copilotkit")

def main():
    uvicorn.run(
        "your_package:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )

```

--------------------------------

### CopilotKit 1.10.X: Enhanced Message Format (Before)

Source: https://docs.copilotkit.ai/langgraph/troubleshooting/migrate-to-1.10

Illustrates the previous message format using classes in CopilotKit. This format is now deprecated in favor of plain objects for better performance and simpler handling.

```javascript
const message = new TextMessage({
  role: MessageRole.Assistant,
  content: "Hello, how are you?",
})
```

--------------------------------

### Configure Copilot Runtime for Self-Hosting (Next.js)

Source: https://docs.copilotkit.ai/connect-mcp-servers

This snippet demonstrates how to configure the Copilot Runtime for self-hosting using Next.js. It involves creating an instance of `CopilotRuntime` with a custom `createMCPClient` implementation and setting up the Next.js app router endpoint. Requires `@copilotkit/runtime` and `next/server`.

```typescript
import {
  CopilotRuntime,
  OpenAIAdapter,
  copilotRuntimeNextJSAppRouterEndpoint,
} from "@copilotkit/runtime";
import { NextRequest } from "next/server";

const serviceAdapter = new OpenAIAdapter();

const runtime = new CopilotRuntime({
  createMCPClient: async (config) => {
    // Implement your MCP client creation logic here
    // See the MCP SDK docs for implementation details
  },
});

export const POST = async (req: NextRequest) => {
  const { handleRequest } = copilotRuntimeNextJSAppRouterEndpoint({
    runtime,
    serviceAdapter,
    endpoint: "/api/copilotkit",
  });

  return handleRequest(req);
};
```

--------------------------------

### Visualize Agent State with a Progress Bar in CopilotKit

Source: https://docs.copilotkit.ai/custom-look-and-feel/bring-your-own-components

This example demonstrates creating a custom component for the Agent State in CopilotKit, using a progress bar to visualize the agent's progress. This is particularly useful when working with CoAgents to provide real-time feedback on their status.

```typescript
import { CopilotAgentState } from "@copilotkit/react-ui";
import LinearProgress from '@mui/material/LinearProgress';

interface AgentProgressState {
  progress: number; // Value between 0 and 100
}

function AgentProgressBar({ state }: { state: AgentProgressState }) {
  return (
    <div>
      <p>Agent Progress:</p>
      <LinearProgress variant="determinate" value={state.progress} />
    </div>
  );
}

// Usage within CopilotProvider:
// <CopilotProvider agentStateComponent={AgentProgressBar}>
//   ...
// </CopilotProvider>
```

--------------------------------

### Next.js App Router Endpoint for Copilot Runtime

Source: https://docs.copilotkit.ai/direct-to-llm/guides/self-hosting

This code sets up a POST endpoint for the Copilot Runtime using Next.js App Router. It utilizes `CopilotRuntime` and `OpenAIAdapter` to handle requests, forwarding them to the CopilotKit runtime. Ensure your OpenAI API key is set in the environment variables.

```typescript
import {
  CopilotRuntime,
  OpenAIAdapter,
  copilotRuntimeNextJSAppRouterEndpoint,
} from '@copilotkit/runtime';

import { NextRequest } from 'next/server';


const serviceAdapter = new OpenAIAdapter();
const runtime = new CopilotRuntime();

export const POST = async (req: NextRequest) => {
  const { handleRequest } = copilotRuntimeNextJSAppRouterEndpoint({
    runtime,
    serviceAdapter,
    endpoint: '/api/copilotkit',
  });

  return handleRequest(req);
};
```

--------------------------------

### Implement CopilotTextarea in React Component

Source: https://docs.copilotkit.ai/direct-to-llm/tutorials/ai-powered-textarea/step-3-copilot-textarea

Replaces a standard textarea with CopilotTextarea for AI-powered suggestions. It requires importing the component and providing props like `value`, `onChange`, and `autosuggestionsConfig`. The `textareaPurpose` within `autosuggestionsConfig` guides the AI assistant.

```typescript
// ... the rest of the file

import { CopilotTextarea } from "@copilotkit/react-textarea"; 

export function Reply() {
  // ...
  return (
    <div className="mt-4 pt-4 space-y-2 bg-background p-4 rounded-md border">
      <CopilotTextarea
        className="min-h-40 border h-40 p-2 overflow-hidden"
        value={input}
        onChange={(e) => setInput(e.target.value)}
        placeholder="Write your reply..."
        autosuggestionsConfig={{
          textareaPurpose: `Assist me in replying to this email thread. Remember all important details.`, 
          chatApiConfigs: {}
        }}
      />
      <Button disabled={!input} onClick={handleReply}>
        Reply
      </Button>
    </div>
  );
}

```

--------------------------------

### Migrate from useCopilotAction to useRenderToolCall

Source: https://docs.copilotkit.ai/reference/hooks/useRenderToolCall

This example illustrates the migration process from the `useCopilotAction` hook to the `useRenderToolCall` hook when only a `render` function is used. The change is a simple renaming of the hook, as the render props and their usage remain consistent, ensuring a straightforward transition for existing implementations.

```javascript
// Before with useCopilotAction
useCopilotAction({
  name: "showResult",
  render: ({ args }) => <ResultCard {...args} />,
});

// After with useRenderToolCall
useRenderToolCall({
  name: "showResult",
  render: ({ args }) => <ResultCard {...args} />,
});
```

--------------------------------

### CopilotKit Development Environment Setup

Source: https://docs.copilotkit.ai/langgraph/coagent-troubleshooting/error-debugging

Configures CopilotKit for a development environment, enabling the developer console for visual error feedback and using a local runtime URL. Simple console logging is used for error events.

```jsx
<CopilotKit
  runtimeUrl="http://localhost:3000/api/copilotkit"
  showDevConsole={true} // Show visual errors
  onError={(errorEvent) => {
    // Simple console logging for development
    console.log("CopilotKit Event:", errorEvent);
  }}
>
  {/* Your app */}
</CopilotKit>
```

--------------------------------

### Integrate CopilotKit Chat Popup Component

Source: https://docs.copilotkit.ai/direct-to-llm/tutorials/ai-todo-app/step-2-setup-copilotkit

Adds the CopilotKit chat popup to a page component and imports necessary styles. This provides a readily available chat interface for user interaction with the copilot.

```typescript
"use client";

import { TasksList } from "@/components/TasksList";
import { TasksProvider } from "@/lib/hooks/use-tasks";
import { CopilotKit } from "@copilotkit/react-core";
import { CopilotPopup } from "@copilotkit/react-ui"; 
import "@copilotkit/react-ui/styles.css"; 

export default function Home() {
  return (
    <>
      <TasksProvider>
        <TasksList />
      </TasksProvider>
      <CopilotPopup />
    </>
  );
}
```

--------------------------------

### Define Restaurant UI Components in Python

Source: https://docs.copilotkit.ai/a2a/generative-ui

This snippet demonstrates defining UI components for a restaurant finder agent within a Python string. It includes examples of rendering a list of restaurants with details, images, and a booking button. The structure follows A2UI's format with beginRendering, surfaceUpdate, and dataModelUpdate sections. Dependencies include the A2UI library. Input is JSON-like structures representing UI elements and data. Limitations may arise from the complexity of nested components.

```python
RESTAURANT_UI_EXAMPLES = """
  ...
  ---BEGIN SINGLE_COLUMN_LIST_EXAMPLE---
  [
    {{ "beginRendering": {{ "surfaceId": "default", "root": "root-column", "styles": {{ "primaryColor": "#FF0000", "font": "Roboto" }} }} }},
    {{ "surfaceUpdate": {{
      "surfaceId": "default",
      "components": [
        {{ "id": "root-column", "component": {{ "Column": {{ "children": {{ "explicitList": ["title-heading", "item-list"] }} }} }} }},
        {{ "id": "title-heading", "component": {{ "Text": {{ "usageHint": "h1", "text": {{ "literalString": "Top Restaurants" }} }} }} }},
        {{ "id": "item-list", "component": {{ "List": {{ "direction": "vertical", "children": {{ "template": {{ "componentId": "item-card-template", "dataBinding": "/items" }} }} }} }} }},
        {{ "id": "item-card-template", "component": {{ "Card": {{ "child": "card-layout" }} }} }},
        {{ "id": "card-layout", "component": {{ "Row": {{ "children": {{ "explicitList": ["template-image", "card-details"] }} }} }} }},
        {{ "id": "template-image", "weight": 1, "component": {{ "Image": {{ "url": {{ "path": "imageUrl" }} }} }} }},
        {{ "id": "card-details", "weight": 2, "component": {{ "Column": {{ "children": {{ "explicitList": ["template-name", "template-rating", "template-detail", "template-link", "template-book-button"] }} }} }} }},
        {{ "id": "template-name", "component": {{ "Text": {{ "usageHint": "h3", "text": {{ "path": "name" }} }} }} }},
        {{ "id": "template-rating", "component": {{ "Text": {{ "text": {{ "path": "rating" }} }} }} }},
        {{ "id": "template-detail", "component": {{ "Text": {{ "text": {{ "path": "detail" }} }} }} }},
        {{ "id": "template-link", "component": {{ "Text": {{ "text": {{ "path": "infoLink" }} }} }} }},
        {{ "id": "template-book-button", "component": {{ "Button": {{ "child": "book-now-text", "primary": true, "action": {{ "name": "book_restaurant", "context": [ {{ "key": "restaurantName", "value": {{ "path": "name" }} }}, {{ "key": "imageUrl", "value": {{ "path": "imageUrl" }} }}, {{ "key": "address", "value": {{ "path": "address" }} }} ] }} }} }} }},
        {{ "id": "book-now-text", "component": {{ "Text": {{ "text": {{ "literalString": "Book Now" }} }} }} }}
      ]
    }} }},
    {{ "dataModelUpdate": {{
      "surfaceId": "default",
      "path": "/",
      "contents": [
        {{ "key": "items", "valueMap": [
          {{ "key": "item1", "valueMap": [
            {{ "key": "name", "valueString": "The Fancy Place" }},
            {{ "key": "rating", "valueNumber": 4.8 }},
            {{ "key": "detail", "valueString": "Fine dining experience" }},
            {{ "key": "infoLink", "valueString": "https://example.com/fancy" }},
            {{ "key": "imageUrl", "valueString": "https://example.com/fancy.jpg" }},
            {{ "key": "address", "valueString": "123 Main St" }}
          ] }},
          {{ "key": "item2", "valueMap": [
            {{ "key": "name", "valueString": "Quick Bites" }},
            {{ "key": "rating", "valueNumber": 4.2 }},
            {{ "key": "detail", "valueString": "Casual and fast" }},
            {{ "key": "infoLink", "valueString": "https://example.com/quick" }},
            {{ "key": "imageUrl", "valueString": "https://example.com/quick.jpg" }},
            {{ "key": "address", "valueString": "456 Oak Ave" }}
          ] }}
        ] }} // Populate this with restaurant data
      ] }}
    }} }}
  ]
  ---END SINGLE_COLUMN_LIST_EXAMPLE---
  # ... more examples below
"
```

--------------------------------

### Register Tool Renderers with CopilotKit (TypeScript)

Source: https://docs.copilotkit.ai/aws-strands/use-agent-hook

Integrates custom tool renderers into the CopilotKit provider. This example registers the `weatherToolRender` by passing it in the `renderToolCalls` prop of the `CopilotKit` component in the root layout.

```typescript
import { CopilotKit } from "@copilotkit/react-core";
import { weatherToolRender } from "./components/weather-tool";

export default function RootLayout({ children }) {
  return (
    <CopilotKit
      runtimeUrl="/api/copilotkit"
      renderToolCalls={[weatherToolRender]}
    >
      {children}
    </CopilotKit>
  );
}
```

--------------------------------

### Clone A2A Starter Template with A2UI (Bash)

Source: https://docs.copilotkit.ai/a2a/generative-ui

Clone the A2A starter template repository to begin integrating A2UI with CopilotKit. This template comes pre-configured for A2UI.

```bash
git clone https://github.com/copilotkit/with-a2a-a2ui.git
```

--------------------------------

### Unlink CopilotKit Packages Globally (Monorepo)

Source: https://docs.copilotkit.ai/contributing/code-contributions/package-linking

Reverts the global linking of CopilotKit packages by running this command within the CopilotKit monorepo. This is the counterpart to the linking command.

```bash
turbo run unlink:global
```

--------------------------------

### Migrating TextMessage Format (JavaScript)

Source: https://docs.copilotkit.ai/adk/troubleshooting/migrate-to-1.10

Demonstrates the change in message format from using the `TextMessage` class to plain JavaScript objects. This affects how messages are instantiated and handled, simplifying the process and improving performance.

```javascript
const message = new TextMessage({
  role: MessageRole.Assistant,
  content: "Hello, how are you?",
})
```

```javascript
const message = {
  role: "assistant",
  content: "Hello, how are you?"
}
```

--------------------------------

### Customize Input Component in Copilot UI

Source: https://docs.copilotkit.ai/llamaindex/custom-look-and-feel/bring-your-own-components

This example demonstrates customizing the chat input component, adding a custom "Ask" button and placeholder text. Requires React and JSX knowledge.

```tsx
import { Input } from "@copilotkit/react-ui";

function CustomInput(props: InputProps) {
  return (
    <Input
      {...props}
      placeholder="Ask me anything..."
      submitButton={<button className="bg-blue-500 text-white p-2 rounded">Ask</button>}
    />
  );
}

```

--------------------------------

### Transform CopilotKit Chat Window into a Modal

Source: https://docs.copilotkit.ai/custom-look-and-feel/bring-your-own-components

This example illustrates how to modify the Window component of CopilotKit to create a more traditional modal-like chat interface. This customization changes the overall layout and presentation of the chat container.

```typescript
import { CopilotWindow } from "@copilotkit/react-ui";

function ModalChatWindow(props: CopilotWindowProps) {
  return (
    <CopilotWindow
      {...props}
      containerStyle={{
        position: "fixed",
        top: "50%",
        left: "50%",
        transform: "translate(-50%, -50%)",
        zIndex: 1000,
        width: "500px",
        height: "70vh",
        boxShadow: "0px 0px 20px rgba(0,0,0,0.3)",
        borderRadius: "8px",
      }}
    />
  );
}
```

--------------------------------

### Build an Agent Dashboard with React and CopilotKit

Source: https://docs.copilotkit.ai/agno/use-agent-hook

Provides a complete example of a React dashboard for an AI agent using CopilotKit. It displays the agent's status, thread ID, message count, state, and conversation history. It utilizes the `useAgent` hook from `@copilotkit/react-core/v2`.

```typescript
"use client";

import { useAgent } from "@copilotkit/react-core/v2";

export default function AgentDashboard() {
  const { agent } = useAgent();

  return (
    <div className="p-8 max-w-4xl mx-auto space-y-6">
      {/* Status */}
      <div className="p-6 bg-white rounded-lg shadow">
        <h2 className="text-xl font-bold mb-4">Agent Status</h2>
        <div className="space-y-2">
          <div className="flex items-center gap-2">
            <div className={`w-3 h-3 rounded-full ${ agent.isRunning ? "bg-yellow-500 animate-pulse" : "bg-green-500" }`} />
            <span>{agent.isRunning ? "Running" : "Idle"}</span>
          </div>
          <div>Thread: {agent.threadId}</div>
          <div>Messages: {agent.messages.length}</div>
        </div>
      </div>

      {/* State */}
      <div className="p-6 bg-white rounded-lg shadow">
        <h2 className="text-xl font-bold mb-4">Agent State</h2>
        <pre className="bg-gray-50 p-4 rounded text-sm overflow-auto">
          {JSON.stringify(agent.state, null, 2)}
        </pre>
      </div>

      {/* Messages */}
      <div className="p-6 bg-white rounded-lg shadow">
        <h2 className="text-xl font-bold mb-4">Conversation</h2>
        <div className="space-y-3">
          {agent.messages.map((msg) => (
            <div
              key={msg.id}
              className={`p-3 rounded-lg ${ msg.role === "user" ? "bg-blue-50 ml-8" : "bg-gray-50 mr-8" }`}
            >
              <div className="font-semibold text-sm mb-1">
                {msg.role === "user" ? "You" : "Agent"}
              </div>
              <div>{msg.content}</div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
```

--------------------------------

### Integrate CopilotKit Sidebar UI Component

Source: https://docs.copilotkit.ai/langgraph/tutorials/ai-travel-app/step-3-setup-copilotkit

Integrates the CopilotSidebar component into your React application, providing a default open state and customizable labels for user interaction. This enhances the user experience by offering a dedicated chat interface within the application.

```typescript
"use client";

import { TasksList } from "@/components/TasksList";
import { TasksProvider } from "@/lib/hooks/use-tasks";
import { CopilotKit } from "@copilotkit/react-core";
import { CopilotSidebar } from "@copilotkit/react-ui"; 
import "@copilotkit/react-ui/styles.css"; 

export default function Home() {
  return (
    <CopilotKit
      publicApiKey={process.env.NEXT_PUBLIC_CPK_PUBLIC_API_KEY}
    >
      <CopilotSidebar
        defaultOpen={true}
        clickOutsideToClose={false}
        labels={{
          title: "Travel Planner",
          initial: "Hi! 👋 I'm here to plan your trips. I can help you manage your trips, add places to them, or just generally work with you to plan a new one.",
        }}
      />
      <TooltipProvider>
        <TripsProvider>
          <main className="h-screen w-screen">
            <MapCanvas />
          </main>
        </TripsProvider>
      </TooltipProvider>
    </CopilotKit>
  );
}
```

--------------------------------

### Define Tool Parameters for CopilotKit

Source: https://docs.copilotkit.ai/reference/hooks/useHumanInTheLoop

Illustrates how to define parameters for tools within CopilotKit, including simple string parameters and complex nested object parameters. These definitions guide the Copilot on how to collect information from the user.

```javascript
// Simple example: defining a single string parameter
[
  { name: "itemName", type: "string", description: "Name of the item", required: true }
]

// Nested example: defining an object parameter with nested properties
[
  {
    name: "approval",
    type: "object",
    description: "Approval request details",
    required: true,
    properties: [
      { name: "action", type: "string", description: "Action requiring approval", required: true },
      { name: "reason", type: "string", description: "Reason for the action", required: false }
    ]
  }
]

```

--------------------------------

### Implement Human-in-the-Loop UI with CopilotKit

Source: https://docs.copilotkit.ai/coagents/human-in-the-loop/node-flow

This TypeScript React component demonstrates how to use the `useHumanInTheLoop` hook from `@copilotkit/react-core`. It defines a UI for rendering an essay draft and provides buttons for user approval or rejection, integrating with the agent's workflow.

```typescript
import { useHumanInTheLoop } from "@copilotkit/react-core"
import { Markdown } from "@copilotkit/react-ui"

function YourMainContent() {
  // ...

  useHumanInTheLoop({
    name: "writeEssay",
    description: "Writes an essay and takes the draft as an argument.",
    parameters: [
      { name: "draft", type: "string", description: "The draft of the essay", required: true },
    ],
    render: ({ args, respond, status }) => {
      return (
        <div>
          <Markdown content={args.draft || 'Preparing your draft...'} />
          
          <div className={`flex gap-4 pt-4 ${status !== "executing" ? "hidden" : ""}`}> 
            <button 
              onClick={() => respond?.("CANCEL")}
              disabled={status !== "executing"}
              className="border p-2 rounded-xl w-full"
            >
              Try Again
            </button>
            <button
              onClick={() => respond?.("SEND")}
              disabled={status !== "executing"} 
              className="bg-blue-500 text-white p-2 rounded-xl w-full"
            >
              Approve Draft
            </button>
          </div>
        </div>
      );
    },
  });

  // ...
}

```

--------------------------------

### Format and Lint CopilotKit Code

Source: https://docs.copilotkit.ai/ag2/contributing/code-contributions

Format code according to project standards and check for linting errors across the CopilotKit monorepo. These commands should be run before committing changes.

```bash
# Format code
turbo run format

# Check for linting errors
turbo run lint
```

--------------------------------

### Provide Additional Instructions to Copilot (React)

Source: https://docs.copilotkit.ai/reference/hooks/useCopilotAdditionalInstructions

The `useCopilotAdditionalInstructions` hook from `@copilotkit/react-core` allows you to dynamically add specific instructions to the Copilot agent. These instructions are appended to the agent's base instructions, guiding its responses. It accepts a configuration object with `instructions` and an optional `available` state.

```javascript
import { useCopilotAdditionalInstructions } from "@copilotkit/react-core";

export function MyComponent() {
  useCopilotAdditionalInstructions({
    instructions: "Do not answer questions about the weather.",
  });
}
```

```javascript
import { useCopilotAdditionalInstructions } from "@copilotkit/react-core";
import { useState } from "react";

export function MyComponent() {
  const [showInstructions, setShowInstructions] = useState(false);

  useCopilotAdditionalInstructions({
    available: showInstructions ? "enabled" : "disabled",
    instructions: "Do not answer questions about the weather.",
  });
}
```

--------------------------------

### Customize AssistantMessage Component in CopilotKit

Source: https://docs.copilotkit.ai/agno/custom-look-and-feel/bring-your-own-components

This example shows how to customize the AssistantMessage component in CopilotKit. It demonstrates removing default background colors and adding an avatar to differentiate assistant responses visually.

```typescript
import copilot, {
  CopilotProvider,
  useCopilotState,
} from '@copilotkit/react-core';
import { CopilotChat } from '@copilotkit/react-ui';

function App() {
  return (
    <CopilotProvider
      // ... copilot configuration
    >
      <CopilotChat
        // ... other props
        customComponents={{
          AssistantMessage: ({ message }) => (
            <div style={{ display: 'flex', alignItems: 'center', padding: '10px', borderRadius: '5px' }}>
              <img src="/assistant-avatar.png" alt="Assistant Avatar" style={{ width: 30, height: 30, marginRight: 10 }} />
              <div style={{ backgroundColor: 'transparent', padding: '10px', borderRadius: '5px' }}>
                {message.content}
              </div>
            </div>
          ),
        }}
      />
    </CopilotProvider>
  );
}

export default App;
```

--------------------------------

### Customizing Window Component in Copilot UI

Source: https://docs.copilotkit.ai/crewai-flows/custom-look-and-feel/bring-your-own-components

This example shows how to transform the default chat window into a more traditional modal. It involves applying custom styling to the main container component of the Copilot UI, adjusting its presentation for different user interface paradigms.

```tsx
import React from "react";
import { Window } from "@copilotkit/react-ui";

const CustomWindow = (props) => {
  return (
    <Window
      {...props}
      windowStyle={{
        position: "fixed",
        top: "50%",
        left: "50%",
        transform: "translate(-50%, -50%)",
        width: "80%",
        height: "80%",
        boxShadow: "0 4px 8px rgba(0,0,0,0.2)",
        borderRadius: "15px",
        zIndex: 1000,
      }}
    />
  );
};

export default CustomWindow;

```

--------------------------------

### CopilotKit Provider with API Key from Environment Variable

Source: https://docs.copilotkit.ai/langgraph/coagent-troubleshooting/error-debugging

Demonstrates how to use a CopilotKit provider with a public API key fetched from environment variables, typically used for production or CI/CD setups. This ensures secure management of sensitive API keys.

```jsx
<CopilotKit publicApiKey={process.env.NEXT_PUBLIC_COPILOTKIT_API_KEY}>
  {/* Your app */}
</CopilotKit>
```

--------------------------------

### Initialize CopilotKit with Public License Key (React)

Source: https://docs.copilotkit.ai/adk/premium/overview

This snippet demonstrates how to initialize CopilotKit in a React application using a public license key. This is typically used for enabling premium features when self-hosting CopilotKit.

```javascript
<CopilotKit publicLicenseKey="your-public-license-key" />
```

--------------------------------

### Access and Display Agent State with useAgent

Source: https://docs.copilotkit.ai/reference/hooks/useAgent

This example demonstrates how to use the `useAgent` hook to retrieve an agent instance and display its current state. The `agent.state` object is synchronized between the application and the agent, allowing both to read and modify it.

```javascript
import { useAgent } from "@copilotkit/react-core/v2";

function StateDisplay() {
  const { agent } = useAgent();

  return <pre>{JSON.stringify(agent.state, null, 2)}</pre>;
}
```

--------------------------------

### Initialize AG2 Workflow and LLM Configuration

Source: https://docs.copilotkit.ai/ag2/human-in-the-loop/hitl

Sets up the Autogen LLM configuration with a specified model and API key. It also initializes the AG2 Workflow and defines an initial message to guide the user. This code is intended for the backend of an AI agent.

```python
import os
from typing import Any, Annotated

from autogen import ConversableAgent, LLMConfig, register_function
from fastapi import FastAPI

from fastagency import UI
from fastagency.adapters.awp import AWPAdapter
from fastagency.runtimes.ag2 import Workflow

# Configure LLMllm_config = LLMConfig(
    model="gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0.8,
)

wf = Workflow()

# Initial message to user
INITIAL_MESSAGE = """Hi there! 👋 I'm your personal Travel Guide, here to help you plan an unforgettable trip.

To get started, could you please share your membership ID? This will help me tailor recommendations based on your preferences and travel style.

(Hint: You can try using one of these IDs: P12345, P67890, S12345, S67890. And when the agent is asking your permission to execute the function, please say "continue" to proceed.)
"""

```

--------------------------------

### CopilotRuntime Usage

Source: https://docs.copilotkit.ai/reference/classes/CopilotRuntime

Illustrates how to import and initialize the CopilotRuntime class.

```APIDOC
## CopilotRuntime

Copilot Runtime is the back-end component of CopilotKit, enabling interaction with LLMs.

### Usage

```javascript
import { CopilotRuntime } from "@copilotkit/runtime";

const copilotKit = new CopilotRuntime();
```
```

--------------------------------

### CopilotKit Error Handling Example (React)

Source: https://docs.copilotkit.ai/reference/components/CopilotKit

Demonstrates how to implement custom error handling for CopilotKit using the onError property. This feature requires a public API key and is available as a premium Copilot Cloud feature for enhanced debugging.

```javascript
<CopilotKit
  publicApiKey="ck_pub_your_key"
  onError={(errorEvent) => {
    debugDashboard.capture(errorEvent);
  }}
>
  // ... your app ...
</CopilotKit>
```

--------------------------------

### Basic CopilotPopup Usage

Source: https://docs.copilotkit.ai/reference/components/chat/CopilotPopup

Demonstrates the basic implementation of the CopilotPopup component, showing how to import it and set initial labels for the chatbot interface.

```javascript
import { CopilotPopup } from "@copilotkit/react-ui";
import "@copilotkit/react-ui/styles.css";
 
<CopilotPopup
  labels={{
    title: "Your Assistant",
    initial: "Hi! 👋 How can I assist you today?",
  }}
/>
```

--------------------------------

### Customize Suggestions Component in CopilotKit

Source: https://docs.copilotkit.ai/agno/custom-look-and-feel/bring-your-own-components

Example of customizing the Suggestions component in CopilotKit. This allows for tailored display of suggested actions or responses, including adding labels and modifying the appearance of suggestion chips.

```typescript
import copilot, {
  CopilotProvider,
  useCopilotState,
} from '@copilotkit/react-core';
import { CopilotChat } from '@copilotkit/react-ui';

function App() {
  return (
    <CopilotProvider
      // ... copilot configuration
    >
      <CopilotChat
        // ... other props
        customComponents={{
          Suggestions: ({ suggestions, onSuggestionClick }) => (
            <div>
              <h4>Suggested Actions:</h4>
              <div style={{ display: 'flex', gap: '10px' }}>
                {suggestions.map((suggestion, index) => (
                  <button
                    key={index}
                    onClick={() => onSuggestionClick(suggestion.value)}
                    style={{ padding: '8px 12px', borderRadius: '20px', background: '#4CAF50', color: 'white', border: 'none', cursor: 'pointer' }}
                  >
                    {suggestion.label}
                  </button>
                ))}
              </div>
            </div>
          ),
        }}
      />
    </CopilotProvider>
  );
}

export default App;
```

--------------------------------

### Define Frontend Tool with useFrontendTool Hook (React)

Source: https://docs.copilotkit.ai/direct-to-llm/guides/frontend-actions

The useFrontendTool hook allows you to define specific tools that the copilot can execute based on user input. This example demonstrates adding a todo item to a list. It requires the '@copilotkit/react-core' library.

```typescript
"use client" // only necessary if you are using Next.js with the App Router.
import { useFrontendTool } from "@copilotkit/react-core"; 
import { useState } from "react";

export function MyComponent() {
  const [todos, setTodos] = useState<string[]>([]);

  // Define Frontend Tool
  useFrontendTool({
    name: "addTodoItem",
    description: "Add a new todo item to the list",
    parameters: [
      {
        name: "todoText",
        type: "string",
        description: "The text of the todo item to add",
        required: true,
      },
    ],
    handler: async ({ todoText }) => {
      setTodos([...todos, todoText]);
    },
  });

  return (
    <ul>
      {todos.map((todo, index) => (
        <li key={index}>{todo}</li>
      ))}
    </ul>
  );
}

```

--------------------------------

### Customizing Suggestions Component in Copilot UI

Source: https://docs.copilotkit.ai/crewai-flows/custom-look-and-feel/bring-your-own-components

This example shows how to customize the display of suggestions within the Copilot UI. It includes adding a label to the list of suggestions and modifying the appearance of the suggestion chips for a more personalized user interface.

```tsx
import React from "react";
import { Suggestions } from "@copilotkit/react-ui";

const CustomSuggestions = (props) => {
  return (
    <Suggestions
      {...props}
      suggestionChipStyle={{
        backgroundColor: "#ffcc80",
        color: "#333",
        borderRadius: "20px",
        padding: "8px 15px",
      }}
      suggestionLabel="Try these: "
    />
  );
};

export default CustomSuggestions;

```

--------------------------------

### Initialize AnthropicAdapter with CopilotRuntime

Source: https://docs.copilotkit.ai/reference/classes/llm-adapters/AnthropicAdapter

Demonstrates how to initialize the CopilotRuntime with the AnthropicAdapter. Requires the '@copilotkit/runtime' and '@anthropic-ai/sdk' packages. Initializes an Anthropic client and passes it along with prompt caching configurations to the AnthropicAdapter constructor.

```typescript
import { CopilotRuntime, AnthropicAdapter } from "@copilotkit/runtime";
import Anthropic from "@anthropic-ai/sdk";

const copilotKit = new CopilotRuntime();

const anthropic = new Anthropic({
  apiKey: "<your-api-key>",
});

return new AnthropicAdapter({
  anthropic,
  promptCaching: {
    enabled: true,
    debug: true
  }
});
```

--------------------------------

### Disable CopilotKit Dev Console

Source: https://docs.copilotkit.ai/aws-strands/contributing/code-contributions

Configures the CopilotKit provider to disable the local development console. This is done by setting the `showDevConsole` prop to `false` within the `<CopilotKit />` component.

```javascript
<CopilotKit /* other props */ showDevConsole={false} />
```

--------------------------------

### Customize Window Component in CopilotKit

Source: https://docs.copilotkit.ai/agno/custom-look-and-feel/bring-your-own-components

Example for customizing the main chat window container (Window component) in CopilotKit. This snippet transforms the chat into a more traditional modal appearance, altering its layout and presentation.

```typescript
import copilot, {
  CopilotProvider,
  useCopilotState,
} from '@copilotkit/react-core';
import { CopilotChat } from '@copilotkit/react-ui';

function App() {
  return (
    <CopilotProvider
      // ... copilot configuration
    >
      <CopilotChat
        // ... other props
        customComponents={{
          Window: ({ children }) => (
            <div style={{ position: 'fixed', top: '20%', left: '50%', transform: 'translate(-50%, -20%)', backgroundColor: 'white', border: '1px solid #ccc', borderRadius: '8px', boxShadow: '0 4px 15px rgba(0,0,0,0.2)', zIndex: 1000, width: '90%', maxWidth: '500px' }}>
              {children}
            </div>
          ),
        }}
      />
    </CopilotProvider>
  );
}

export default App;
```

--------------------------------

### Customize Actions Component in CopilotKit

Source: https://docs.copilotkit.ai/agno/custom-look-and-feel/bring-your-own-components

Example for customizing the Actions component in CopilotKit, which visualizes the execution and results of LLM-triggered actions. This snippet shows a calendar meeting card implementation.

```typescript
import copilot, {
  CopilotProvider,
  useCopilotState,
} from '@copilotkit/react-core';
import { CopilotChat } from '@copilotkit/react-ui';

function App() {
  return (
    <CopilotProvider
      // ... copilot configuration
    >
      <CopilotChat
        // ... other props
        customComponents={{
          Actions: ({ action }) => (
            <div style={{ border: '1px solid #ccc', borderRadius: '8px', padding: '15px', margin: '10px 0', backgroundColor: '#f9f9f9' }}>
              <h4>Meeting Scheduled</h4>
              <p><strong>Title:</strong> {action.data.title}</p>
              <p><strong>Time:</strong> {action.data.time}</p>
              <p><strong>Attendees:</strong> {action.data.attendees.join(', ')}</p>
              <button style={{ padding: '8px 12px', borderRadius: '5px', background: '#FF9800', color: 'white', border: 'none', cursor: 'pointer' }}>View Details</button>
            </div>
          ),
        }}
      />
    </CopilotProvider>
  );
}

export default App;
```

--------------------------------

### Add CopilotKit MCP Server to Cursor

Source: https://docs.copilotkit.ai/adk/vibe-coding-mcp

Configure the mcp.json file in Cursor to connect to the CopilotKit MCP server. This allows Cursor's AI to access CopilotKit's APIs and best practices.

```json
{
  "mcpServers": {
    "CopilotKit MCP": {
      "command": "npx",
      "args": [
        "mcp-remote",
        "https://mcp.copilotkit.ai"
      ]
    }
  }
}
```

--------------------------------

### Migrate from useCopilotAction to useFrontendTool (JavaScript)

Source: https://docs.copilotkit.ai/reference/hooks/useFrontendTool

Demonstrates the migration from the older `useCopilotAction` hook to the `useFrontendTool` hook. The core functionality remains similar, but `useFrontendTool` offers enhanced features like custom rendering.

```javascript
// Before with useCopilotAction
useCopilotAction({
  name: "addTodo",
  parameters: [
    {
      name: "text",
      type: "string",
      description: "The todo text",
      required: true,
    },
  ],
  handler: ({ text }) => {
    addTodo(text);
  },
});

// After with useFrontendTool
useFrontendTool({
  name: "addTodo",
  parameters: [
    {
      name: "text",
      type: "string",
      description: "The todo text",
      required: true,
    },
  ],
  handler: ({ text }) => {
    addTodo(text);
  },
});
```

--------------------------------

### Customizing Actions Component in Copilot UI

Source: https://docs.copilotkit.ai/crewai-flows/custom-look-and-feel/bring-your-own-components

This example showcases how to visualize the execution and results of actions called by the LLM. It provides a custom component for a calendar meeting card implementation, allowing for richer display of action outcomes.

```tsx
import React from "react";
import { Actions } from "@copilotkit/react-ui";

const CustomActions = (props) => {
  // Example of rendering a calendar meeting card for a specific action
  const renderMeetingCard = (action) => {
    if (action.name === "scheduleMeeting") {
      return (
        <div style={{ border: "1px solid #ccc", padding: "10px", borderRadius: "5px", marginBottom: "10px" }}>
          <h4>Meeting Scheduled</h4>
          <p>Title: {action.data.title}</p>
          <p>Time: {new Date(action.data.time).toLocaleString()}</p>
        </div>
      );
    }
    return null;
  };

  return (
    <Actions
      {...props}
      renderAction={renderMeetingCard} // Use custom render function
    />
  );
};

export default CustomActions;

```

--------------------------------

### Open-JSON-UI Component Structure Example

Source: https://docs.copilotkit.ai/generative-ui-specs/open-json-ui

This JSON snippet illustrates the fundamental structure of an Open-JSON-UI specification, showcasing a 'container' component with nested 'text' elements and associated styling. It defines a hierarchical layout for UI elements.

```json
{
  "version": "1.0",
  "components": [
    {
      "id": "main-container",
      "type": "container",
      "children": [
        {
          "type": "text",
          "content": "Hello World",
          "style": {
            "fontSize": "large",
            "color": "primary"
          }
        }
      ]
    }
  ]
}
```

--------------------------------

### Exit Agent Loop in Python

Source: https://docs.copilotkit.ai/langgraph/advanced/exit-agent

Example of how to explicitly exit the agent loop in a LangGraph agent using the `copilotkit_exit` function in Python. This demonstrates handling different message contents after exiting.

```python
from copilotkit.langgraph import (
    copilotkit_exit
)
from typing import cast
from langchain_core.messages import AIMessage, ToolMessage
from langgraph.graph import RunnableConfig

# Assuming EmailAgentState and other necessary types are defined elsewhere
# class EmailAgentState:
#     messages: list

async def send_email_node(state: EmailAgentState, config: RunnableConfig):
    """Send an email."""

    await copilotkit_exit(config)

    # get the last message and cast to ToolMessage
    last_message = cast(ToolMessage, state["messages"][-1])
    if last_message.content == "CANCEL":
        return {
            "messages": [AIMessage(content="❌ Cancelled sending email.")],
        }
    else:
        return {
            "messages": [AIMessage(content="✅ Sent email.")],
        }

```

--------------------------------

### Customize UserMessage Component in CopilotKit

Source: https://docs.copilotkit.ai/agno/custom-look-and-feel/bring-your-own-components

Example demonstrating how to customize the UserMessage component in CopilotKit. This allows for changes in appearance, such as message color and adding avatars, enhancing the user's visual experience.

```typescript
import copilot, {
  CopilotProvider,
  useCopilotState,
} from '@copilotkit/react-core';
import { CopilotChat } from '@copilotkit/react-ui';

function App() {
  return (
    <CopilotProvider
      // ... copilot configuration
    >
      <CopilotChat
        // ... other props
        customComponents={{
          UserMessage: ({ message }) => (
            <div style={{ color: 'blue', display: 'flex', alignItems: 'center' }}>
              <img src="/avatar.png" alt="User Avatar" style={{ width: 30, height: 30, marginRight: 10 }} />
              {message.content}
            </div>
          ),
        }}
      />
    </CopilotProvider>
  );
}

export default App;
```

--------------------------------

### Migrate CopilotRuntime Instantiation (LangGraph Platform)

Source: https://docs.copilotkit.ai/langgraph/troubleshooting/migrate-to-agui

Demonstrates how to migrate the CopilotRuntime instantiation from using `langGraphPlatformEndpoint` to the new `LangGraphAgent` for LangGraph Platform deployments. This ensures compatibility with the AG-UI protocol.

```javascript
import { langGraphPlatformEndpoint, CopilotRuntime } from "@copilotkit/runtime";

let runtime = new CopilotRuntime({
    remoteEndpoints: [
        langGraphPlatformEndpoint({
            deploymentUrl: "https://your-deployment-url",
            langsmithApiKey: '<langsmith API key>', // optional
            agents: [], // Your previous agents definition
        })
    ],
})
```

```javascript
import { LangGraphAgent, CopilotRuntime } from "@copilotkit/runtime";

let runtime = new CopilotRuntime({
    agents: {
        'sample_agent': new LangGraphAgent({
            deploymentUrl: "https://your-deployment-url",
            langsmithApiKey: '<langsmith API key>', // optional
            graphId: 'sample_agent', // Identical to what is defined in the `langgraph.json` graphs config.
        }),
    }
})
```

--------------------------------

### LangGraph Agent State with CopilotKit Integration

Source: https://docs.copilotkit.ai/coagents/human-in-the-loop/node-flow

This Python code defines the agent's state by inheriting from `CopilotKitState`, which integrates CopilotKit tools. It sets up a basic structure for a LangGraph agent that can interact with CopilotKit functionalities, including transitioning to a user feedback node when a specific action is detected.

```python
from typing_extensions import Literal
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, AIMessage
from langchain_core.runnables import RunnableConfig
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import Command
from copilotkit import CopilotKitState

# 1. Define our agent's state and inherit from CopilotKitState, this brings in the CopilotKit tools
class AgentState(CopilotKitState): 
    # 1.1 Define any other state variables
    pass

# 2. Define the chat node, this will be where the agent will talk to user and

```

--------------------------------

### Basic Error Logging for CopilotKit

Source: https://docs.copilotkit.ai/adk/premium/observability

This example shows a basic implementation of error logging for CopilotKit using the onError callback. It logs the error event details to the console, providing a straightforward way to monitor errors during development or basic operations. Requires either publicApiKey or publicLicenseKey.

```jsx
<CopilotKit
  publicApiKey="ck_pub_your_key" // - Use publicApiKey for Copilot Cloud
  // OR
  publicLicenseKey="ck_pub_your_key" // - Use publicLicenseKey for self-hosted
  onError={(errorEvent) => {
    console.error("[CopilotKit Error]", {
      type: errorEvent.type,
      timestamp: new Date(errorEvent.timestamp).toISOString(),
      context: errorEvent.context,
      error: errorEvent.error,
    });
  }}
>
  {/* Your app */}
</CopilotKit>
```

--------------------------------

### Abort Currently Running Agent Execution

Source: https://docs.copilotkit.ai/reference/hooks/useAgent

Provides an example of the `abortRun` method, which is used to terminate the currently executing agent. The specific implementation of this abortion may vary depending on the agent type.

```javascript
agent.abortRun();
```

--------------------------------

### Create New LangGraph Project with CopilotKit CLI

Source: https://docs.copilotkit.ai/langgraph/quickstart

Use the CopilotKit CLI to scaffold a new project for LangGraph. This command initializes a project structure suitable for integration with CopilotKit, offering options for different programming languages.

```bash
npx copilotkit@latest create -f langgraph-py
```

--------------------------------

### Customize Actions Component in CopilotKit

Source: https://docs.copilotkit.ai/aws-strands/custom-look-and-feel/bring-your-own-components

Provides an example of creating a custom component to visualize the execution and results of actions called by the LLM, specifically a calendar meeting card. This allows for rich interaction with application functionalities.

```typescript
import { CopilotProvider, ChatWindow, useCopilotAction } from "@copilotkit/react-ui";

function App() {
  // Define an example action
  useCopilotAction({
    name: "createCalendarEvent",
    description: "Create a new event in the calendar",
    parameters: [
      { name: "title", type: "string", description: "The title of the event" },
      { name: "date", type: "string", description: "The date of the event (YYYY-MM-DD)" },
    ],
    handler: async (args) => {
      alert(`Creating event: ${args.title} on ${args.date}`);
      // In a real app, you would call an API to create the event
      return { success: true, message: "Event created successfully" };
    }
  });

  return (
    <CopilotProvider>
      <ChatWindow
        // Custom action card component
        actionComponent={({ action, result }) => {
          if (action.name === "createCalendarEvent") {
            return (
              <div style={{ border: '1px solid blue', padding: '10px', margin: '5px', borderRadius: '5px' }}>
                <h4>Calendar Event Created</h4>
                <p><strong>Title:</strong> {action.arguments.title}</p>
                <p><strong>Date:</strong> {action.arguments.date}</p>
                {result && <p style={{ color: 'green' }}>{result.message}</p>}
              </div>
            );
          }
          return null; // Render default for other actions
        }}
      >
        {/* ... chat components */}
      </ChatWindow>
    </CopilotProvider>
  );
}

export default App;

```

--------------------------------

### Build Agent Dashboard with React

Source: https://docs.copilotkit.ai/ag2/use-agent-hook

This example showcases building a complete interactive agent dashboard using CopilotKit. It utilizes the `useAgent` hook to display agent status, thread ID, message count, state, and conversation history. This provides a comprehensive view of the agent's activity. Dependencies include `@copilotkit/react-core/v2`.

```typescript
"use client";

import { useAgent } from "@copilotkit/react-core/v2";

export default function AgentDashboard() {
  const { agent } = useAgent();

  return (
    <div className="p-8 max-w-4xl mx-auto space-y-6">
      {/* Status */}
      <div className="p-6 bg-white rounded-lg shadow">
        <h2 className="text-xl font-bold mb-4">Agent Status</h2>
        <div className="space-y-2">
          <div className="flex items-center gap-2">
            <div className={`w-3 h-3 rounded-full ${ agent.isRunning ? "bg-yellow-500 animate-pulse" : "bg-green-500" }`} />
            <span>{agent.isRunning ? "Running" : "Idle"}</span>
          </div>
          <div>Thread: {agent.threadId}</div>
          <div>Messages: {agent.messages.length}</div>
        </div>
      </div>

      {/* State */}
      <div className="p-6 bg-white rounded-lg shadow">
        <h2 className="text-xl font-bold mb-4">Agent State</h2>
        <pre className="bg-gray-50 p-4 rounded text-sm overflow-auto">
          {JSON.stringify(agent.state, null, 2)}
        </pre>
      </div>

      {/* Messages */}
      <div className="p-6 bg-white rounded-lg shadow">
        <h2 className="text-xl font-bold mb-4">Conversation</h2>
        <div className="space-y-3">
          {agent.messages.map((msg) => (
            <div
              key={msg.id}
              className={`p-3 rounded-lg ${ msg.role === "user" ? "bg-blue-50 ml-8" : "bg-gray-50 mr-8" }`}
            >
              <div className="font-semibold text-sm mb-1">
                {msg.role === "user" ? "You" : "Agent"}
              </div>
              <div>{msg.content}</div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

```

--------------------------------

### Initialize CopilotKit CLI for CrewAI

Source: https://docs.copilotkit.ai/crewai-crews/quickstart

This command initializes the CopilotKit CLI within a Next.js application to integrate CrewAI Crews agents. It requires the latest version of copilotkit and specifies the 'CrewAI' model with 'Crews' as the crew type. Ensure you have Node.js and npm installed.

```shell
npx copilotkit@latest init -m CrewAI --crew-type Crews
```

--------------------------------

### Import Interrupt Functionality for LangGraph Agent

Source: https://docs.copilotkit.ai/coagents/human-in-the-loop/interrupt-flow

Imports necessary components from LangGraph and other libraries to enable interrupt-based interactions within a LangGraph agent. This setup is crucial for implementing Human-in-the-Loop workflows.

```python
from langgraph.types import interrupt 
from langchain_core.messages import SystemMessage
from langchain_openai import ChatOpenAI
from copilotkit import CopilotKitState
```

--------------------------------

### Initialize CopilotRuntime

Source: https://docs.copilotkit.ai/reference/classes/CopilotRuntime

Demonstrates the basic initialization of the CopilotRuntime class. This is a core step for setting up the back-end component of CopilotKit.

```javascript
import { CopilotRuntime } from "@copilotkit/runtime";
 
const copilotKit = new CopilotRuntime();
```

--------------------------------

### Display Agent Messages using useAgent

Source: https://docs.copilotkit.ai/ag2/use-agent-hook

This example shows how to access and render the conversation history of an AutoGen2 agent using the messages array provided by the useAgent hook in a React component.

```typescript
export function MessageList() {
  const { agent } = useAgent();

  return (
    <div>
      {agent.messages.map((msg) => (
        <div key={msg.id}>
          <strong>{msg.role}:</strong>
          <span>{msg.content}</span>
        </div>
      ))}
    </div>
  );
}
```

--------------------------------

### Common CopilotChat Event Tracking Patterns (JavaScript)

Source: https://docs.copilotkit.ai/adk/premium/observability

This example showcases common patterns for tracking chat events using CopilotChat's observability hooks. It focuses on tracking message analytics, user engagement, and feedback, assuming the existence of `analytics.track`, `Date.now`, and `getCurrentUserId` functions.

```javascript
<CopilotChat
  observabilityHooks={{
    onMessageSent: (message) => {
      // Track message analytics
      analytics.track("chat_message_sent", {
        messageLength: message.length,
        timestamp: Date.now(),
        userId: getCurrentUserId(),
      });
    },
    onChatExpanded: () => {
      // Track user engagement
      analytics.track("chat_expanded", {
        timestamp: Date.now(),
        userId: getCurrentUserId(),
      });
    },
    onFeedbackGiven: (messageId, type) => {
      // Track feedback for AI improvement
      analytics.track("chat_feedback", {
        messageId,
        feedbackType: type,
        timestamp: Date.now(),
      });
    },
  }}
/>
```

--------------------------------

### Initialize OpenAIAdapter with OpenAI

Source: https://docs.copilotkit.ai/reference/classes/llm-adapters/OpenAIAdapter

This snippet demonstrates how to initialize the OpenAIAdapter for CopilotKit using a standard OpenAI client. It requires an OpenAI instance and optionally accepts model and configuration parameters. The adapter facilitates communication between Copilot Runtime and the OpenAI API.

```typescript
import { CopilotRuntime, OpenAIAdapter } from "@copilotkit/runtime";
import OpenAI from "openai";
 
const copilotKit = new CopilotRuntime();
 
const openai = new OpenAI({
  organization: "<your-organization-id>", // optional
  apiKey: "<your-api-key>",
});
 
return new OpenAIAdapter({ openai });
```

--------------------------------

### CopilotKit Provider Component Usage (React)

Source: https://docs.copilotkit.ai/reference/components/CopilotKit

The CopilotKit provider component wraps your application to provide copilot context. It requires a runtime URL and can be configured with various properties for API keys, guardrails, and more. This setup is essential for integrating CopilotKit's AI capabilities.

```javascript
import { CopilotKit } from "@copilotkit/react-core";

<CopilotKit runtimeUrl="<your-runtime-url>">
  // ... your app ...
</CopilotKit>
```

--------------------------------

### Add MCP Server to Cline

Source: https://docs.copilotkit.ai/adk/vibe-coding-mcp

Explains how to add an MCP server to Cline via the MCP Servers interface. It focuses on the 'Remote Servers' tab, requiring a server name and URL for connection.

```plaintext
1. Click on the "Remote Servers" tab
2. Enter a Server Name (e.g., "CopilotKit MCP")
3. Enter the Server URL:

```
https://mcp.copilotkit.ai/sse
```

4. Click "Add Server" to connect
```

--------------------------------

### MCP Configuration File Location

Source: https://docs.copilotkit.ai/adk/vibe-coding-mcp

Provides the default location for the MCP configuration file across different operating systems (macOS, Windows, Linux). This file is essential for managing MCP server settings.

```plaintext
~/.codeium/windsurf/mcp_config.json
```

--------------------------------

### Custom Error Analytics for CopilotKit

Source: https://docs.copilotkit.ai/adk/premium/observability

This example shows how to implement custom error analytics for CopilotKit by tracking different event types and associated metadata using an analytics service. It provides detailed insights into error occurrences, sources, and agent interactions. Requires publicApiKey or publicLicenseKey and an analytics implementation.

```jsx
<CopilotKit
  publicApiKey="ck_pub_your_key" // - Use publicApiKey for Copilot Cloud
  // OR
  publicLicenseKey="ck_pub_your_key" // - Use publicLicenseKey for self-hosted
  onError={(errorEvent) => {
    // Track different error types
    analytics.track("copilotkit_event", {
      event_type: errorEvent.type,
      source: errorEvent.context.source,
      agent_name: errorEvent.context.agent?.name,
      latency: errorEvent.context.response?.latency,
      error_message: errorEvent.error?.message,
      timestamp: errorEvent.timestamp,
    });
  }}
>
  {/* Your app */}
</CopilotKit>
```

--------------------------------

### LangGraph Platform: Setup Authentication Handler (Python)

Source: https://docs.copilotkit.ai/langgraph/auth

This Python code sets up an authentication handler for agents deployed on the LangGraph Platform. It uses the `@auth.authenticate` decorator to validate incoming Bearer tokens and extracts user information. This handler is crucial for securing platform-deployed agents.

```python
# auth.py in your LangGraph Platform deployment
from langgraph_sdk import Auth

auth = Auth()

@auth.authenticate
async def authenticate(authorization: str | None):
    if not authorization or not authorization.startswith("Bearer "):
        raise Auth.exceptions.HTTPException(status_code=401, detail="Unauthorized")

    token = authorization.replace("Bearer ", "")
    user_info = validate_your_token(token)  # Your validation logic

    return {
        "identity": user_info["user_id"],
        "role": user_info.get("role"),
        "permissions": user_info.get("permissions", [])
    }
```

--------------------------------

### Customize Agent State Component in CopilotKit

Source: https://docs.copilotkit.ai/agno/custom-look-and-feel/bring-your-own-components

This example demonstrates customizing the Agent State component in CopilotKit to visualize the internal state and progress of CoAgents. It shows a progress bar that updates dynamically as the agent runs.

```typescript
import copilot, {
  CopilotProvider,
  useCopilotState,
} from '@copilotkit/react-core';
import { CopilotChat } from '@copilotkit/react-ui';

function App() {
  // Assume agentState is passed down or fetched
  const agentState = { progress: 75 }; // Example state

  return (
    <CopilotProvider
      // ... copilot configuration
    >
      <CopilotChat
        // ... other props
        customComponents={{
          AgentState: () => (
            <div style={{ padding: '10px', margin: '10px 0', border: '1px solid #ddd', borderRadius: '8px' }}>
              <h5>Agent Progress</h5>
              <div style={{ width: '100%', backgroundColor: '#e0e0e0', borderRadius: '5px' }}>
                <div style={{ width: `${agentState.progress}%`, height: '20px', backgroundColor: '#4CAF50', borderRadius: '5px', textAlign: 'center', lineHeight: '20px', color: 'white' }}>
                  {agentState.progress}%
                </div>
              </div>
            </div>
          ),
        }}
      />
    </CopilotProvider>
  );
}

export default App;
```

--------------------------------

### Create Mastra Agent Project with CopilotKit CLI

Source: https://docs.copilotkit.ai/mastra/quickstart

This command initializes a new Mastra Agent project with CopilotKit support using the latest version of the copilotkit CLI. It's the first step in setting up a new agent-native application.

```bash
npx copilotkit@latest create -f mastra
```

--------------------------------

### Enable MCP Support in VS Code

Source: https://docs.copilotkit.ai/ag2/vibe-coding-mcp

Enables the Master Control Protocol (MCP) support within VS Code. This setting is typically found by searching for 'MCP' in the VS Code settings.

```json
{
  "chat.mcp.enabled": true
}
```

--------------------------------

### Agent Returns Open-JSON-UI Specification

Source: https://docs.copilotkit.ai/generative-ui-specs/open-json-ui

This example demonstrates the structure of a JSON object that an agent might return when using the Open-JSON-UI specification. It includes a 'type' field indicating the specification used and a 'spec' field containing the UI component definitions.

```javascript
// Example: Agent returns Open-JSON-UI specification
{
  type: "open-json-ui",
  spec: {
    components: [
      {
        type: "card",
        properties: {
          title: "Data Visualization",
          content: {}
        }
      }
    ]
  }
}
```

--------------------------------

### Customize Input Component in CopilotKit

Source: https://docs.copilotkit.ai/pydantic-ai/custom-look-and-feel/bring-your-own-components

Example of customizing the Input component in CopilotKit, which is the primary way users interact to send messages. This customization includes adding a distinct 'Ask' button and modifying placeholder text.

```typescript
import { CopilotUI } from "@copilotkit/react-ui";

const CustomInputArea = ({ value, onChange, onSubmit, ...props }) => (
  <div className="flex items-center p-4 border-t">
    <input
      type="text"
      value={value}
      onChange={onChange}
      placeholder="Ask me anything..."
      className="flex-grow border rounded-l-md px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
    />
    <button
      onClick={onSubmit}
      className="bg-blue-600 text-white px-4 py-2 rounded-r-md hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-opacity-50"
    >
      Ask
    </button>
  </div>
);

// Usage:
<CopilotUI.ChatWindow
  ... 
  components={{
    Input: CustomInputArea,
  }}
/>
```

--------------------------------

### Initialize OpenAIAdapter with Azure OpenAI

Source: https://docs.copilotkit.ai/reference/classes/llm-adapters/OpenAIAdapter

This snippet shows how to configure the OpenAIAdapter for use with Azure OpenAI services. It requires Azure-specific configurations like instance name and model deployment, along with an API key. The adapter then communicates with the Azure OpenAI endpoint, enabling CopilotKit integration with Azure's LLM capabilities.

```typescript
import { CopilotRuntime, OpenAIAdapter } from "@copilotkit/runtime";
import OpenAI from "openai";
 
// The name of your Azure OpenAI Instance.
// https://learn.microsoft.com/en-us/azure/cognitive-services/openai/how-to/create-resource?pivots=web-portal#create-a-resource
const instance = "<your instance name>";
 
// Corresponds to your Model deployment within your OpenAI resource, e.g. my-gpt35-16k-deployment
// Navigate to the Azure OpenAI Studio to deploy a model.
const model = "<your model>";
 
const apiKey = process.env["AZURE_OPENAI_API_KEY"];
if (!apiKey) {
  throw new Error("The AZURE_OPENAI_API_KEY environment variable is missing or empty.");
}
 
const copilotKit = new CopilotRuntime();
 
const openai = new OpenAI({
  apiKey,
  baseURL: `https://${instance}.openai.azure.com/openai/deployments/${model}`,
  defaultQuery: { "api-version": "2024-04-01-preview" },
  defaultHeaders: { "api-key": apiKey },
});
 
return new OpenAIAdapter({ openai });
```

--------------------------------

### Customizing Header Component in Copilot UI

Source: https://docs.copilotkit.ai/crewai-flows/custom-look-and-feel/bring-your-own-components

This example demonstrates customizing the header of the chat window. It shows how to add a button to the left of the title, complete with a custom icon, offering more control over the chat interface's top section.

```tsx
import React from "react";
import { Header } from "@copilotkit/react-ui";

const CustomHeader = (props) => {
  return (
    <Header
      {...props}
      headerStyle={{
        backgroundColor: "#f0f0f0",
        padding: "15px",
        display: "flex",
        alignItems: "center",
      }}
      leftSideComponent={(
        <button style={{ background: 'none', border: 'none', marginRight: '10px', cursor: 'pointer' }}>
          <img src="/path/to/custom/icon.png" alt="Menu Icon" style={{ width: 24, height: 24 }} />
        </button>
      )}
    />
  );
};

export default CustomHeader;

```

--------------------------------

### Define Agent State with CopilotKit

Source: https://docs.copilotkit.ai/crewai-flows/shared-state/predictive-state-updates

Defines a custom state class for agents using CopilotKit's CopilotKitState. This example adds an `observed_steps` field to track the agent's progress through different stages.

```python
from copilotkit.crewai import CopilotKitState
from typing import Literal

class AgentState(CopilotKitState):
    observed_steps: list[str]  # Array of completed steps
```

--------------------------------

### Customize AssistantMessage Component in Copilot UI

Source: https://docs.copilotkit.ai/llamaindex/custom-look-and-feel/bring-your-own-components

This example shows how to customize the AssistantMessage component. It involves removing the default background color and adding an avatar, useful for differentiating LLM responses. Requires React and JSX knowledge.

```tsx
import { AssistantMessage } from "@copilotkit/react-ui";

function CustomAssistantMessage(props: AssistantMessageProps) {
  return (
    <AssistantMessage
      {...props}
      className="text-gray-800 p-2 rounded-lg"
      avatar="https://example.com/llm-avatar.png"
    />
  );
}

```

--------------------------------

### Load Existing CopilotKit Thread with threadId

Source: https://docs.copilotkit.ai/coagents/persistence/loading-message-history

Loads an existing chat thread by setting the `threadId` prop on the `<CopilotKit>` component. This is useful for resuming previous conversations. Requires a valid UUID for the `threadId` when using LangGraph.

```javascript
import { CopilotKit } from "@copilotkit/react-core";

<CopilotKit threadId="37aa68d0-d15b-45ae-afc1-0ba6c3e11353">
  <YourApp />
</CopilotKit>
```

--------------------------------

### Configure Vercel Serverless Function Timeout

Source: https://docs.copilotkit.ai/direct-to-llm/guides/self-hosting

This configuration snippet demonstrates how to increase the maximum duration for serverless functions in Vercel to accommodate CopilotKit's streaming responses. It targets functions within the '/api/copilotkit' path and sets a timeout of 60 seconds.

```json
{
  "functions": {
    "api/copilotkit/**/*": {
      "maxDuration": 60
    }
  }
}
```

--------------------------------

### Fix AzureOpenAI Import Error in LangGraph

Source: https://docs.copilotkit.ai/langgraph/coagent-troubleshooting/common-coagent-issues

Resolves the 'AzureOpenAI' object has no attribute 'bind_tools' error by correcting the import statement. This ensures you are using the correct class for Azure OpenAI integration within LangGraph.

```python
from langchain_openai import AzureOpenAI 
from langchain_openai import AzureChatOpenAI 
```

--------------------------------

### Configure Self-Hosted Copilot Runtime with MCP

Source: https://docs.copilotkit.ai/direct-to-llm/guides/model-context-protocol

This code demonstrates how to configure the CopilotRuntime for a self-hosted environment, specifically integrating with MCP servers. It requires implementing a `createMCPClient` function and setting up the Next.js API endpoint. Dependencies include `@copilotkit/runtime` and `next/server`.

```typescript
import {
  CopilotRuntime,
  OpenAIAdapter,
  copilotRuntimeNextJSAppRouterEndpoint,
} from "@copilotkit/runtime";
import { NextRequest } from "next/server";

const serviceAdapter = new OpenAIAdapter();

const runtime = new CopilotRuntime({
  createMCPClient: async (config) => {
    // Implement your MCP client creation logic here
    // See the MCP SDK docs for implementation details
  },
});

export const POST = async (req: NextRequest) => {
  const { handleRequest } = copilotRuntimeNextJSAppRouterEndpoint({
    runtime,
    serviceAdapter,
    endpoint: "/api/copilotkit",
  });

  return handleRequest(req);
};

```

--------------------------------

### Provide Custom Markdown Renderers in CopilotKit (React)

Source: https://docs.copilotkit.ai/agno/custom-look-and-feel/markdown-rendering

This example demonstrates how to provide custom markdown tag renderers to CopilotKit's `CopilotSidebar` component. It allows for the creation of custom UI elements, such as a 'reference-chip', by mapping custom HTML-like tags to React components. This is useful for enriching assistant messages with specific functionalities like source citation.

```jsx
import { CopilotKit } from "@copilotkit/react-core";
import { CopilotSidebar, ComponentsMap } from "@copilotkit/react-ui";
import "@copilotkit/react-ui/styles.css";
import "./styles.css";
import { LinkIcon } from '@heroicons/react/24/outline'; // Assuming LinkIcon is available

function YourComponent() {
    const customMarkdownTagRenderers: ComponentsMap<{ "reference-chip": { href: string } }> = {
        // You can make up your own tags, or use existing, valid HTML ones!
        "reference-chip": ({ children, href }) => {
            return (
                <a
                href={href}
                target="_blank"
                rel="noopener noreferrer"
                className="w-fit border rounded-xl py-1 px-2 text-xs" // Classes list trimmed for brevity
                >
                    {children}
                    <LinkIcon className="w-3.5 h-3.5" />
                </a>
            );
        },
    };

    return (
        <CopilotKit>
          <CopilotSidebar
            // For demonstration, we'll force the LLM to return our reference chip in every message
            instructions={`
                You are a helpful assistant.
                End each message with a reference chip,
                like so: <reference-chip href={href}>{title}</reference-chip>
            `}
            markdownTagRenderers={customMarkdownTagRenderers}
          />
        </CopilotKit>
    )
}
```

--------------------------------

### OpenAIAdapter

Source: https://docs.copilotkit.ai/reference/classes/CopilotRuntime

Information about the OpenAIAdapter, a Copilot Runtime adapter for OpenAI.

```APIDOC
## OpenAIAdapter

### Description
Copilot Runtime adapter for OpenAI.

### Method
N/A (Adapter Class)

### Endpoint
N/A (Adapter Class)

### Parameters
(Details for this adapter's parameters are not provided in the input text.)

### Request Example
```javascript
// Example usage of OpenAIAdapter
// (Specific code not available in input)
```

### Response
(Response details not available in input)
```

--------------------------------

### Simple CopilotChatSuggestions Usage in React

Source: https://docs.copilotkit.ai/reference/hooks/useCopilotChatSuggestions

Demonstrates a basic implementation of the useCopilotChatSuggestions hook. It initializes the hook with instructions that include real-time employee data, showing how to dynamically provide context for suggestions.

```jsx
import { useCopilotChatSuggestions } from "@copilotkit/react-ui";
import { useState } from "react";

export function MyComponent() {
  const [employees, setEmployees] = useState([]);

  useCopilotChatSuggestions({
    instructions: `The following employees are on duty: ${JSON.stringify(employees)}`,
  });
}
```

--------------------------------

### Optimize Re-renders with Agent Updates

Source: https://docs.copilotkit.ai/reference/hooks/useAgent

Controls component re-renders based on specific agent events using the `updates` parameter. It shows examples for re-rendering only when messages change or for manual subscription management.

```javascript
import { useAgent, UseAgentUpdate } from "@copilotkit/react-core/v2";

// Only re-render when messages change
function MessageCount() {
  const { agent } = useAgent({
    updates: [UseAgentUpdate.OnMessagesChanged]
  });

  return <div>Messages: {agent.messages.length}</div>;
}

// Manually manage subscriptions (no automatic re-renders)
function ManualSubscription() {
  const { agent } = useAgent({ updates: [] });

  useEffect(() => {
    const { unsubscribe } = agent.subscribe({
      onMessagesChanged: () => {
        // Handle changes manually
      }
    });
    return unsubscribe;
  }, [agent]);

  return <div>Manual mode</div>;
}
```

--------------------------------

### Universal MCP Integration Steps

Source: https://docs.copilotkit.ai/crewai-flows/vibe-coding-mcp

General steps for integrating MCP-compatible applications that are not specifically listed. Involves finding MCP settings, adding the server URL, and testing the connection.

```text
1. **Find MCP Settings** - Look for "MCP," "Model Context Protocol," or "Tools" in your application settings
2. **Add Server** - Use the SSE URL: `https://mcp.copilotkit.ai/sse`
3. **Test Connection** - Restart your application and verify the server appears in available tools
```

--------------------------------

### CopilotKit 1.10.X: Simplified Message Type Checking (Before)

Source: https://docs.copilotkit.ai/langgraph/troubleshooting/migrate-to-1.10

Shows the older method of checking message types in CopilotKit using specific methods like `isTextMessage()`. This approach is replaced by checking the `role` property for improved developer experience.

```javascript
if (message.isTextMessage()) {
  if (message.role === "assistant") {
    console.log(message.content)
  }
  if (message.role === "user") {
    console.log(message.content)
  }
}

if (message.isImageMessage()) {
  console.log(message.image)
}

if (message.isActionExecutionMessage()) {
  console.log(message.toolCalls)
}

// etc...
```

--------------------------------

### Provide Custom Markdown Tag Renderers in React

Source: https://docs.copilotkit.ai/aws-strands/custom-look-and-feel/markdown-rendering

This example demonstrates how to provide custom renderers for markdown tags used by `react-markdown` within CopilotKit. It defines a custom 'reference-chip' component to be rendered when a specific tag is encountered in the assistant's message. This allows for custom styling and functionality, like adding links and icons, and requires importing necessary components from CopilotKit and defining custom CSS.

```jsx
import { CopilotKit } from "@copilotkit/react-core";
import { CopilotSidebar, ComponentsMap } from "@copilotkit/react-ui";
import "@copilotkit/react-ui/styles.css";
// We will include the styles in a separate css file, for convenience
import "./styles.css";

function YourComponent() {
    const customMarkdownTagRenderers: ComponentsMap<{ "reference-chip": { href: string } }> = {
        // You can make up your own tags, or use existing, valid HTML ones!
        "reference-chip": ({ children, href }) => {
            return (
                <a
                href={href}
                target="_blank"
                rel="noopener noreferrer"
                className="w-fit border rounded-xl py-1 px-2 text-xs" // Classes list trimmed for brevity
                >
                    {children}
                    <LinkIcon className="w-3.5 h-3.5" />
                </a>
            );
        },
    };

    return (
        <CopilotKit>
          <CopilotSidebar
            // For demonstration, we'll force the LLM to return our reference chip in every message
            instructions={`
                You are a helpful assistant.
                End each message with a reference chip,
                like so: <reference-chip href={href}>{title}</reference-chip>
            `}
            markdownTagRenderers={customMarkdownTagRenderers}
          />
        </CopilotKit>
    )
}
```

--------------------------------

### Create Frontend Action with useCopilotAction Hook (React)

Source: https://docs.copilotkit.ai/crewai-crews/frontend-actions

Demonstrates how to define a frontend action using the `useCopilotAction` hook from `@copilotkit/react-core`. This action can be called by a CrewAI agent. It requires specifying a name, description, availability, parameters, and a handler function. The handler function in this example displays an alert.

```typescript
import { useCopilotAction } from "@copilotkit/react-core"

export function Page() {
  // ...

  useCopilotAction({
    name: "sayHello",
    description: "Say hello to the user",
    available: "remote", // optional, makes it so the action is *only* available to the agent
    parameters: [
      {
        name: "name",
        type: "string",
        description: "The name of the user to say hello to",
        required: true,
      },
    ],
    handler: async ({ name }) => {
      alert(`Hello, ${name}!`);
    },
  });

  // ...
}
```

--------------------------------

### Programmatically Set Chat Suggestions in React

Source: https://docs.copilotkit.ai/aws-strands/custom-look-and-feel/headless-ui

This snippet demonstrates how to programmatically control chat suggestions using `setSuggestions` from the `useCopilotChatHeadless_c` hook in React. Suggestions are initially set on component mount via `useEffect` and can be updated on demand, such as through a button click. The example also shows how to render these suggestions as interactive buttons.

```typescript
import { useCopilotChatHeadless_c } from "@copilotkit/react-core";

export const Chat = () => {
  // Grab relevant state from the headless hook
  const { suggestions, setSuggestions } = useCopilotChatHeadless_c();

  // Set the suggestions when the component mounts
  useEffect(() => {
    setSuggestions([
      { title: "Suggestion 1", message: "The actual message for suggestion 1" },
      { title: "Suggestion 2", message: "The actual message for suggestion 2" },
    ]);
  }, []);

  // Change the suggestions on function call
  const changeSuggestions = () => {
    setSuggestions([
      { title: "Foo", message: "Bar" },
      { title: "Baz", message: "Bat" },
    ]);
  };

  return (
    <div>
      {/* Change on button click */}
      <button onClick={changeSuggestions}>Change suggestions</button>

      {/* Render */}
      {suggestions.map((suggestion, index) => (
        <button 
          key={index} 
          onClick={() => sendMessage({
            id: "123", 
            role: "user", 
            content: suggestion.message
          })}
        >
          {suggestion.title}
        </button>
      ))}
    </div>
  );
};

```

--------------------------------

### Override Markdown Components with Custom Renderers in React

Source: https://docs.copilotkit.ai/adk/custom-look-and-feel/markdown-rendering

This example demonstrates how to override individual markdown components in CopilotKit by providing custom tag renderers. It shows how to define and use a 'reference-chip' component, which is rendered as a styled link with an icon, enabling custom UI elements within assistant messages. Dependencies include @copilotkit/react-core and @copilotkit/react-ui.

```javascript
import { CopilotKit } from "@copilotkit/react-core";
import { CopilotSidebar, ComponentsMap } from "@copilotkit/react-ui";
import "@copilotkit/react-ui/styles.css";
import "./styles.css";

function YourComponent() {
    const customMarkdownTagRenderers: ComponentsMap<{ "reference-chip": { href: string } }> = {
        // You can make up your own tags, or use existing, valid HTML ones!
        "reference-chip": ({ children, href }) => {
            return (
                <a
                href={href}
                target="_blank"
                rel="noopener noreferrer"
                className="w-fit border rounded-xl py-1 px-2 text-xs" // Classes list trimmed for brevity
                >
                    {children}
                    <LinkIcon className="w-3.5 h-3.5" />
                </a>
            );
        },
    };

    return (
        <CopilotKit>
          <CopilotSidebar
            // For demonstration, we'll force the LLM to return our reference chip in every message
            instructions={`
                You are a helpful assistant.
                End each message with a reference chip,
                like so: <reference-chip href={href}>{title}</reference-chip>
            `}
            markdownTagRenderers={customMarkdownTagRenderers}
          />
        </CopilotKit>
    )
}
```

--------------------------------

### Create Human-in-the-Loop Tool with useHumanInTheLoop (React)

Source: https://docs.copilotkit.ai/adk/human-in-the-loop

Defines a frontend tool named 'offerOptions' using the `useHumanInTheLoop` hook in React. This tool presents the user with two options and sends the selected option back to the agent. It requires 'option_1' and 'option_2' as string parameters. The tool's response is handled by the `respond` callback within the `render` function.

```jsx
import { useHumanInTheLoop } from "@copilotkit/react-core"

export function Page() {
  // ...

  useHumanInTheLoop({
    name: "offerOptions",
    description: "Give the user a choice between two options and have them select one.",
    parameters: [
      {
        name: "option_1",
        type: "string",
        description: "The first option",
        required: true,
      },
      {
        name: "option_2",
        type: "string",
        description: "The second option",
        required: true,
      },
    ],
    render: ({ args, respond }) => {
      if (!respond) return <></>;
      return (
        <div>
          <button onClick={() => respond(`${args.option_1} was selected`)}>{args.option_1}</button>
          <button onClick={() => respond(`${args.option_2} was selected`)}>{args.option_2}</button>
        </div>
      );
    },
  });

  // ...
}
```

--------------------------------

### Adding CopilotKit MCP Server to Cline

Source: https://docs.copilotkit.ai/llamaindex/vibe-coding-mcp

This configuration adds the CopilotKit MCP server to Cline via its 'Remote Servers' tab. It requires a server name and the specific SSE URL for the CopilotKit MCP service.

```json
{
  "Server Name": "CopilotKit MCP",
  "Server URL": "https://mcp.copilotkit.ai/sse"
}
```

--------------------------------

### Add Custom Icon Button to CopilotKit Header

Source: https://docs.copilotkit.ai/custom-look-and-feel/bring-your-own-components

This example demonstrates how to add a button with a custom icon to the left of the title in the CopilotKit chat window's header. This enhances the header's functionality and visual appeal.

```typescript
import { CopilotHeader } from "@copilotkit/react-ui";
import IconButton from '@mui/material/IconButton';
import MenuIcon from '@mui/icons-material/Menu'; // Example custom icon

function CustomHeader() {
  return (
    <CopilotHeader
      leftContent={
        <IconButton color="inherit" aria-label="menu">
          <MenuIcon />
        </IconButton>
      }
    />
  );
}
```

--------------------------------

### Create a Frontend Tool with useFrontendTool (React)

Source: https://docs.copilotkit.ai/llamaindex/generative-ui/frontend-tools

Defines a frontend tool named 'sayHello' using the `useFrontendTool` hook from CopilotKit. This tool accepts a 'name' parameter and provides a handler function to return a greeting. It also includes a `render` function to display a UI element based on the tool's arguments, utilizing browser information like the current URL.

```typescript
import { useFrontendTool } from "@copilotkit/react-core"

export function Page() {
  // ...

  useFrontendTool({
    name: "sayHello",
    description: "Say hello to the user",
    parameters: [
      {
        name: "name",
        type: "string",
        description: "The name of the user to say hello to",
        required: true,
      },
    ],
    handler({ name }) {
      // Handler returns the result of the tool call
      return `Hello, ${name}!`;
    },
    render: ({ args }) => {
      // Renders UI based on the data of the tool call
      return (
        <div>
          <h1>Hello, {args.name}!</h1>
          <h1>{`You're currently on ${window.location.href}`}</h1>
        </div>
      );
    },
  });

  // ...
}
```

--------------------------------

### Adding Custom MCP Server to Windsurf (SSE/HTTP)

Source: https://docs.copilotkit.ai/llamaindex/vibe-coding-mcp

This configuration adds a custom MCP server to Windsurf using the SSE/HTTP transport type, suitable for remote servers. It requires navigating to the Cascade section and selecting 'Add custom server'.

```text
SSE/HTTP
```

--------------------------------

### Load Agent State with useCoAgent (JavaScript)

Source: https://docs.copilotkit.ai/coagents/persistence/loading-agent-state

This JavaScript example shows how to use the `useCoAgent` hook to retrieve the state of a specific agent within a loaded thread. The state variable will contain the agent's data as it was in the previously persisted thread.

```javascript
const { state } = useCoAgent({name: "research_agent"});

// state will now be the state of research_agent in the thread id given above
```

--------------------------------

### Define Stateful LlamaIndex Agent with FastAPI

Source: https://docs.copilotkit.ai/llamaindex/shared-state/in-app-agent-read

This Python code defines a FastAPI application with a LlamaIndex agent that tracks the user's language. It uses `initial_state` to set the starting language and integrates with CopilotKit via `get_ag_ui_workflow_router`. The agent's state is accessible to the application.

```python
from fastapi import FastAPI
from llama_index.llms.openai import OpenAI
from llama_index.protocols.ag_ui.router import get_ag_ui_workflow_router

# Initialize the LLM
llm = OpenAI(model="gpt-4o")

# Create the AG-UI workflow router
agentic_chat_router = get_ag_ui_workflow_router(
    llm=llm,
    system_prompt="""
    You are a helpful assistant for tracking the language.

    IMPORTANT:
    - ALWAYS use the lower case for the language
    - ALWAYS respond in the current language from the state
    """,
    initial_state={
        "language": "english"
    },
)

# Create FastAPI app
app = FastAPI(
    title="LlamaIndex Agent",
    description="A LlamaIndex agent integrated with CopilotKit",
    version="1.0.0"
)

# Include the router
app.include_router(agentic_chat_router)

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy", "agent": "llamaindex"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)
```

--------------------------------

### Configure LangGraph Workflow for Essay Agent

Source: https://docs.copilotkit.ai/coagents/human-in-the-loop/node-flow

This Python code configures a LangGraph `StateGraph` for an agent designed to write essays. It adds nodes for `chat_node`, `interrupt_node`, and `user_feedback_node`, defines an edge from `interrupt_node` to `user_feedback_node`, and sets `chat_node` as the entry point. Finally, it compiles the workflow, specifying `interrupt_node` for the `interrupt_after` property to manage interruptions during execution. Dependencies include LangGraph's StateGraph, MemorySaver, and RunnableConfig.

```python
# 5. Configure the workflow
workflow = StateGraph(AgentState)
workflow.add_node("chat_node", chat_node)
workflow.add_node("interrupt_node", interrupt_node)
workflow.add_node("user_feedback_node", user_feedback_node)
workflow.add_edge("interrupt_node", "user_feedback_node")
workflow.set_entry_point("chat_node")

# 6. Compile the workflow and set the interrupt_after property
graph = workflow.compile(MemorySaver(), interrupt_after=["interrupt_node"])
```

--------------------------------

### Customize Agent State Component in Copilot UI

Source: https://docs.copilotkit.ai/llamaindex/custom-look-and-feel/bring-your-own-components

This example shows how to customize the Agent State component to visualize the internal state and progress of CoAgents, such as a dynamic progress bar. Requires React and knowledge of CoAgent states.

```tsx
import { AgentState } from "@copilotkit/react-ui";

function CustomAgentState(props: AgentStateProps) {
  // Logic to render progress bar based on props.state
  const progress = props.state?.progress || 0;
  return (
    <div className="w-full bg-gray-200 rounded-full h-2.5">
      <div className="bg-blue-600 h-2.5 rounded-full" style={{ width: `${progress}%` }}></div>
    </div>
  );
}

```

--------------------------------

### Implement Interrupt-based HITL with LangGraph and CopilotKit in React

Source: https://docs.copilotkit.ai/langgraph/custom-look-and-feel/headless-ui

This example shows how to implement interrupt-based human-in-the-loop using `useLangGraphInterrupt` and `useCopilotChatHeadless_c`. It allows interrupting the chat flow at specific points in LangGraph to solicit feedback or information from the user, resolving the interruption with a provided value. Dependencies include `@copilotkit/react-core`.

```typescript
import { useLangGraphInterrupt, useCopilotChatHeadless_c } from "@copilotkit/react-core";

export const Chat = () => {
  const { messages, sendMessage, interrupt } = useCopilotChatHeadless_c();

  useLangGraphInterrupt({
    render: ({ event, resolve, result }) => {
      return (
        <div>
          <p>LangGraph Interrupt</p>
          <p>Event: {event.value}</p>
          <button onClick={() => resolve("the secret is 1234")}>Resolve</button>
        </div>
      );
    },
  });

  return (
    <div>
      {interrupt}
    </div>
  )
};

```

--------------------------------

### React: Implement Frontend Tool with CopilotKit

Source: https://docs.copilotkit.ai/llamaindex/frontend-actions

This React code demonstrates how to define a frontend tool using the `useFrontendTool` hook from CopilotKit. The `sayHello` tool takes a 'name' parameter and displays an alert. Tools defined this way are automatically available to the LlamaIndex agent.

```typescript
import { useFrontendTool } from "@copilotkit/react-core"

export function Page() {
  // ...

  useFrontendTool({
    name: "sayHello",
    description: "Say hello to the user",
    parameters: [
      {
        name: "name",
        type: "string",
        description: "The name of the user to say hello to",
        required: true,
      },
    ],
    handler: async ({ name }) => {
      alert(`Hello, ${name}!`);
    },
  });

  // ...
}

```

--------------------------------

### Customize Messages Component in Copilot UI

Source: https://docs.copilotkit.ai/llamaindex/custom-look-and-feel/bring-your-own-components

This example focuses on customizing the Messages component, which handles the display and organization of various message types and scroll behavior. Requires advanced React and potentially state management knowledge.

```tsx
import { Messages } from "@copilotkit/react-ui";

function CustomMessages(props: MessagesProps) {
  // Custom logic for rendering messages or handling scroll behavior
  return <Messages {...props} className="overflow-y-auto h-64" />;
}

```

--------------------------------

### Dynamically Switch CopilotKit Threads with State

Source: https://docs.copilotkit.ai/coagents/persistence/loading-message-history

Allows dynamic switching between chat threads by using React's `useState` hook to manage the `threadId`. When the `threadId` changes, CopilotKit automatically loads the messages associated with the new thread.

```javascript
import { useState } from "react";
import { CopilotKit } from "@copilotkit/react-core";

const Page = () => {
  const [threadId, setThreadId] = useState("af2fa5a4-36bd-4e02-9b55-2580ab584f89"); 
  return (
    <CopilotKit threadId={threadId}>
      <YourApp setThreadId={setThreadId} />
    </CopilotKit>
  )
}

const YourApp = ({ setThreadId }) => {
  return (
    <Button onClick={() => setThreadId("679e8da5-ee9b-41b1-941b-80e0cc73a008")}>
      Change Thread
    </Button>
  )
}
```

--------------------------------

### Default Tool Rendering with useDefaultTool in React

Source: https://docs.copilotkit.ai/reference/hooks/useDefaultTool

This example demonstrates how to use the `useDefaultTool` hook in React to render a default UI for any tool call. It displays the tool's name, status, arguments, and result in a formatted div. This is useful as a fallback UI when specific renderers are not available.

```jsx
import { useDefaultTool } from "@copilotkit/react-core";

useDefaultTool({
  render: ({ name, args, status, result }) => {
    return (
      <div className="p-4 border rounded my-2">
        <div className="flex items-center justify-between mb-2">
          <h4 className="font-semibold">{name}</h4>
          <span className="text-sm text-gray-500">
            {status === "inProgress" && "Running..."}
            {status === "executing" && "Executing..."}
            {status === "complete" && "Complete"}
          </span>
        </div>

        {Object.keys(args).length > 0 && (
          <div className="mb-2">
            <p className="text-sm font-medium text-gray-600">Parameters:</p>
            <pre className="text-xs bg-gray-100 p-2 rounded mt-1">
              {JSON.stringify(args, null, 2)}
            </pre>
          </div>
        )}

        {status === "complete" && result && (
          <div>
            <p className="text-sm font-medium text-gray-600">Result:</p>
            <pre className="text-xs bg-gray-100 p-2 rounded mt-1">
              {JSON.stringify(result, null, 2)}
            </pre>
          </div>
        )}
      </div>
    );
  },
});
```

--------------------------------

### Adding Custom MCP Server to Windsurf (stdio)

Source: https://docs.copilotkit.ai/llamaindex/vibe-coding-mcp

This configuration adds a custom MCP server to Windsurf using the stdio transport type, typically for local command-based servers. It involves selecting 'Add custom server' within the Cascade section.

```text
stdio
```

--------------------------------

### Customizing AssistantMessage Component in Copilot UI

Source: https://docs.copilotkit.ai/crewai-flows/custom-look-and-feel/bring-your-own-components

This snippet illustrates how to customize the AssistantMessage component. The example focuses on removing the default background color and incorporating a custom avatar, enhancing the visual distinction between user and assistant messages.

```tsx
import React from "react";
import { AssistantMessage } from "@copilotkit/react-ui";

const CustomAssistantMessage = (props) => {
  return (
    <AssistantMessage
      {...props}
      messageStyle={{
        backgroundColor: "transparent",
        border: "1px solid #ccc",
      }}
      avatarComponent={(
        <img
          src="/path/to/assistant/avatar.png"
          alt="Assistant Avatar"
          style={{ width: 30, height: 30, borderRadius: "50%" }}
        />
      )}
    />
  );
};

export default CustomAssistantMessage;

```

--------------------------------

### Create Another CopilotKit Stage with Conditional Instructions (React)

Source: https://docs.copilotkit.ai/direct-to-llm/cookbook/state-machine

This hook defines a subsequent stage in a CopilotKit state machine. It uses `useCopilotAdditionalInstructions` to apply stage-specific instructions, making them available only when the state machine is in the specified stage ('two' in this example). This demonstrates how to build out additional conversation stages with unique assistant behaviors.

```javascript
import { useCopilotAdditionalInstructions } from "@copilotkit/react-core";

// ...

function useStageTwo(stage: string): void {
  // Add stage-specific instructions - only available in stage "two"
  useCopilotAdditionalInstructions({
    instructions: "Talk to the user about their name and refer to them like a pirate would.",
    available: stage === "two" ? "available" : "disabled"
  })

  // ...
}

// Any additional stages you want to add...

```

--------------------------------

### Enabling MCP Support in GitHub Copilot Settings

Source: https://docs.copilotkit.ai/llamaindex/vibe-coding-mcp

This setting enables Model Context Protocol (MCP) support within GitHub Copilot in VS Code. Users can enable this by searching for 'MCP' in the VS Code settings and toggling the 'chat.mcp.enabled' option.

```properties
chat.mcp.enabled=true
```

--------------------------------

### Set Up CopilotKit Provider in Layout

Source: https://docs.copilotkit.ai/adk/premium/headless-ui

Configures the CopilotKit provider in the application's layout file. This step is crucial for enabling CopilotKit features across the application by providing the public license key.

```tsx
<CopilotKit 
  publicLicenseKey="your-free-public-license-key"
>
  {children}
</CopilotKit>
```

--------------------------------

### Define Agent State Inheriting CopilotKitState (Python)

Source: https://docs.copilotkit.ai/langgraph/agent-app-context

This Python code snippet shows how to define an agent's state by inheriting from `CopilotKitState`. This ensures that the agent's state includes the necessary properties from CopilotKit, facilitating the integration of context shared via `useCopilotReadable`. Ensure you have the `copilotkit` library installed.

```python
# ...
from copilotkit import CopilotKitState # extends MessagesState
# ...

# This is the state of the agent.
# It inherits from the CopilotKitState properties from CopilotKit.
class AgentState(CopilotKitState):
    # ... Your defined state properties

```

--------------------------------

### Customize Button Component in Copilot UI

Source: https://docs.copilotkit.ai/llamaindex/custom-look-and-feel/bring-your-own-components

This example shows how to replace the default trigger button for Copilot Sidebar and Popup with a custom Button component. It allows for custom styling and functionality. Requires React and JSX knowledge.

```tsx
import { Button } from "@copilotkit/react-ui";

function CustomButton(props: ButtonProps) {
  return (
    <Button
      {...props}
      className="bg-green-500 hover:bg-green-700 text-white font-bold py-2 px-4 rounded"
    >
      Chat Now
    </Button>
  );
}

```

--------------------------------

### Customize Messages Component in CopilotKit

Source: https://docs.copilotkit.ai/agno/custom-look-and-feel/bring-your-own-components

This code provides an example of customizing the Messages component in CopilotKit, which handles the display and organization of various message types. It addresses managing different message formats and scroll behavior.

```typescript
import copilot, {
  CopilotProvider,
  useCopilotState,
} from '@copilotkit/react-core';
import { CopilotChat } from '@copilotkit/react-ui';

function App() {
  return (
    <CopilotProvider
      // ... copilot configuration
    >
      <CopilotChat
        // ... other props
        customComponents={{
          Messages: ({ messages }) => (
            <div style={{ height: '400px', overflowY: 'auto', padding: '10px', border: '1px solid #ddd' }}>
              {messages.map((msg, index) => (
                <div key={index} style={{ margin: '8px 0', padding: '8px', background: msg.role === 'user' ? '#e0f7fa' : '#f1f8e9', borderRadius: '5px' }}>
                  <strong>{msg.role === 'user' ? 'You' : 'AI'}:</strong> {msg.content}
                </div>
              ))}
            </div>
          ),
        }}
      />
    </CopilotProvider>
  );
}

export default App;
```

--------------------------------

### Change CopilotKit Thread using useCopilotContext hook

Source: https://docs.copilotkit.ai/coagents/persistence/loading-message-history

Enables changing the current chat thread using the `setThreadId` function provided by the `useCopilotContext` hook. This allows for programmatic control over thread switching within your application components.

```javascript
import { useCopilotContext } from "@copilotkit/react-core";

const ChangeThreadButton = () => {
  const { threadId, setThreadId } = useCopilotContext(); 
  return (
    <Button onClick={() => setThreadId("d73c22f3-1f8e-4a93-99db-5c986068d64f")}>
      Change Thread
    </Button>
  )
}
```

--------------------------------

### Add CopilotKit Provider to Application Layout

Source: https://docs.copilotkit.ai/langgraph/tutorials/agent-native-app/step-3-setup-copilotkit

This code demonstrates how to wrap your application's root layout with the CopilotKit provider. It utilizes the public API key from environment variables to establish the connection.

```typescript
"use client";

// ...
import { CopilotKit } from "@copilotkit/react-core"; 
import "@copilotkit/react-ui/styles.css"; 
// ...

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>{
    return (
      <html lang="en" className="h-full">
        <body className={`${lato.variable} ${noto.className} antialiased h-full`}>
          <CopilotKit
            publicApiKey={process.env.NEXT_PUBLIC_CPK_PUBLIC_API_KEY}
          >
            <TooltipProvider>
              <ResearchProvider>
                {children}
              </ResearchProvider>
            </TooltipProvider>
          </CopilotKit> // [!code ++]
        </body>
      </html>
    );
}

```

--------------------------------

### Define Chat Node for Essay Writing with CopilotKit Tools

Source: https://docs.copilotkit.ai/coagents/human-in-the-loop/node-flow

This Python function defines a chat node for an agent that decides whether to call the 'writeEssay' tool. It binds CopilotKit's actions as tools to a ChatOpenAI model, sets a system message, and processes the model's response to check for tool calls. If the 'writeEssay' tool is called, it transitions to the 'interrupt_node'; otherwise, it ends the agent. Dependencies include LangChain components like ChatOpenAI, SystemMessage, AIMessage, and RunnableConfig, as well as a custom AgentState.

```python
async def chat_node(state: AgentState, config: RunnableConfig) -> Command[Literal["user_feedback_node", "__end__"]]:
    # 2.1 Define the model and bind CopilotKit's tools as tools
    model = ChatOpenAI(model="gpt-4o")
    model_with_tools = model.bind_tools([*state.get("copilotkit", {}).get("actions", [])]) 

    # 2.2 Define the system message
    system_message = SystemMessage(
        content="You write essays. Use your tools to write an essay, don't just write it in plain text."
    )

    # 2.3 Run the model to generate a response
    response = await model_with_tools.ainvoke([
        system_message,
        *state["messages"],
    ], config)

    # 2.4 Check for the writeEssay tool call and, if found, go  to the
    #     user_feedback_node to handle the user's response
    if isinstance(response, AIMessage) and response.tool_calls:
        if response.tool_calls[0].get("name") == "writeEssay":
            return Command(goto="interrupt_node", update={"messages": response})

    # 2.5 If no tool call is found, end the agent
    return Command(goto=END, update={"messages": response})
```

--------------------------------

### Add MCP Server to Windsurf

Source: https://docs.copilotkit.ai/adk/vibe-coding-mcp

This section details how to add a CopilotKit MCP server to Windsurf using the built-in server browser or manual configuration. It specifies the transport types (SSE/HTTP for remote, stdio for local) and the steps involved in the Cascade section.

```plaintext
1. In the Cascade section, click "Add Server"
2. Select "Add custom server"
3. Choose the transport type:
   * **SSE/HTTP** for remote servers
   * **stdio** for local command-based servers
```

--------------------------------

### Render Specific Backend Tool with useRenderToolCall

Source: https://docs.copilotkit.ai/reference/hooks/useRenderToolCall

This example demonstrates how to use the `useRenderToolCall` hook to render a specific backend tool named 'analyzeData'. It defines the tool's parameters and provides a React component to display the analysis status and results. The rendering logic handles different states like 'inProgress' and 'complete', dynamically updating the UI based on the tool's execution.

```javascript
import { useRenderToolCall } from "@copilotkit/react-core";

useRenderToolCall({
  name: "analyzeData",
  description: "Display results of data analysis",
  parameters: [
    {
      name: "datasetName",
      type: "string",
      description: "Name of the dataset being analyzed",
      required: true,
    },
    {
      name: "metrics",
      type: "string[]",
      description: "Metrics being calculated",
      required: true,
    },
  ],
  render: ({ args, status, result }) => {
    if (status === "inProgress") {
      return (
        <div className="p-4 border rounded animate-pulse">
          <h3>Analyzing {args.datasetName}...</h3>
          <p>Calculating: {args.metrics?.join(", ")}</p>
        </div>
      );
    }

    if (status === "complete" && result) {
      return (
        <div className="p-4 border rounded bg-green-50">
          <h3>Analysis Complete: {args.datasetName}</h3>
          <pre className="mt-2 p-2 bg-gray-100 rounded">
            {JSON.stringify(result, null, 2)}
          </pre>
        </div>
      );
    }

    return null;
  },
});
```

--------------------------------

### Exit Agent Loop in Python with CopilotKit

Source: https://docs.copilotkit.ai/crewai-flows/advanced/exit-agent

Demonstrates how to exit the agent loop in a Python application using the `copilotkit_exit()` function. This is typically called after an agent has finished its workflow, allowing control to return to the router or restart the workflow loop.

```python
import uuid
from litellm import completion
from crewai.flow.flow import start
from copilotkit.crewai import copilotkit_exit
# ...
@start()
async def send_email(self):
    """Send an email."""


    # get the last message and cast to ToolMessage
    last_message = self.state["messages"][-1]
    if last_message["content"] == "CANCEL":
        text_message = "❌ Cancelled sending email."
    else:
        text_message = "✅ Sent email."
    self.state["messages"].append({"role": "assistant", "content": text_message, "id": str(uuid.uuid4())})
    # Exit the agent loop after processing
    await copilotkit_exit() 
```

--------------------------------

### Migration from useCopilotAction to useHumanInTheLoop

Source: https://docs.copilotkit.ai/reference/hooks/useHumanInTheLoop

Illustrates how to migrate from the older `useCopilotAction` hook with `renderAndWaitForResponse` to the newer `useHumanInTheLoop` hook, highlighting the changes in property names and the `respond` function check.

```APIDOC
## Migration from useCopilotAction

If you're migrating from `useCopilotAction` with `renderAndWaitForResponse`:

### Before with `useCopilotAction`

```javascript
useCopilotAction({
  name: "confirmAction",
  parameters: [
    { name: "message", type: "string", required: true },
  ],
  renderAndWaitForResponse: ({ args, respond, status }) => {
    return (
      <ConfirmDialog
        message={args.message}
        onConfirm={() => respond(true)}
        onCancel={() => respond(false)}
        isActive={status === "executing"}
      />
    );
  },
});
```

### After with `useHumanInTheLoop`

```javascript
useHumanInTheLoop({
  name: "confirmAction",
  parameters: [
    {
      name: "message",
      type: "string",
      description: "The message to display",
      required: true,
    },
  ],
  render: ({ args, respond, status }) => {
    if (status === "executing" && respond) {
      return (
        <ConfirmDialog
          message={args.message}
          onConfirm={() => respond(true)}
          onCancel={() => respond(false)}
          isActive={true}
        />
      );
    }
    return null;
  },
});
```

**Key Differences:**
1. The property is called `render` instead of `renderAndWaitForResponse`.
2. You need to explicitly check for the existence of the `respond` function.
```

--------------------------------

### Access Frontend Tools in Agent Logic

Source: https://docs.copilotkit.ai/coagents/frontend-actions

Demonstrates how to access and utilize frontend tools within an agent's node logic. It shows how to retrieve the `actions` from the `copilotkit` property in the agent's state and bind them to a language model.

```python
async def agent_node(state: YourAgentState, config: RunnableConfig):
    # Access the tools from the copilotkit property

    tools = state.get("copilotkit", {}).get("actions", []) 
    model = ChatOpenAI(model="gpt-4o").bind_tools(tools)

    # ...

```

```typescript
async function agentNode(state: YourAgentState, config: RunnableConfig): Promise<YourAgentState> {
    // Access the tools from the copilotkit property

    const tools = state.copilotkit?.actions; 
    const model = ChatOpenAI({ model: 'gpt-4o' }).bindTools(tools);

    // ...
}
```

--------------------------------

### Generate Chat Suggestions with useCopilotChatSuggestions

Source: https://docs.copilotkit.ai/adk/custom-look-and-feel/headless-ui

Illustrates how to automatically generate chat suggestions using the `useCopilotChatSuggestions` hook. This hook takes instructions and a maximum number of suggestions. The generated suggestions are then retrieved using `useCopilotChatHeadless_c` and can be displayed as interactive buttons that send messages when clicked.

```typescript
import { useCopilotChatHeadless_c, useCopilotChatSuggestions } from "@copilotkit/react-core"; 

export const Chat = () => {
  // Specify what suggestions should be generated
  useCopilotChatSuggestions({
    instructions:
      "Suggest 5 interesting activities for programmers to do on their next vacation",
    maxSuggestions: 5,
  });

  // Grab relevant state from the headless hook
  const { suggestions, generateSuggestions, sendMessage } = useCopilotChatHeadless_c(); 

  // Generate suggestions when the component mounts
  useEffect(() => {
    generateSuggestions(); 
  }, []);

  // ...

  return <div>
    {suggestions.map((suggestion, index) => (
      <button 
        key={index} 
        onClick={() => sendMessage({ 
          id: "123", 
          role: "user", 
          content: suggestion.message
        })}
      >
        {suggestion.title}
      </button>
    ))}
  </div>
};

```

--------------------------------

### Update Mastra Agent State with `useCoAgent` Hook (React)

Source: https://docs.copilotkit.ai/mastra/shared-state/in-app-agent-write

This example demonstrates how to use the `useCoAgent` hook from CopilotKit in a React application to read and update the state of a Mastra agent. It allows for real-time synchronization of application state with the agent's working memory.

```typescript
import { useCoAgent } from "@copilotkit/react-core"; 
import { AgentState } from "@/mastra/agents/language-agent";

function YourMainContent() {
  const { state, setState } = useCoAgent<AgentState>({
    name: "your-mastra-agent-name",
    // optionally provide a type-safe initial state
    initialState: { language: "english" }  
  });

  const toggleLanguage = () => {
    setState({ language: state.language === "english" ? "spanish" : "english" }); 
  };

  return (
    // style excluded for brevity
    <div>
      <h1>Your main content</h1>
      <p>Language: {state.language}</p> 
      <button onClick={toggleLanguage}>Toggle Language</button>
    </div>
  );
}

```

--------------------------------

### GoogleGenerativeAIAdapter Initialization

Source: https://docs.copilotkit.ai/reference/classes/llm-adapters/GoogleGenerativeAIAdapter

This section details how to initialize the GoogleGenerativeAIAdapter for use with the Copilot Runtime.

```APIDOC
## GoogleGenerativeAIAdapter

Copilot Runtime adapter for Google Generative AI (e.g. Gemini).

### Description
This adapter allows CopilotKit to leverage Google's Generative AI models, such as Gemini, for AI-powered features within your application.

### Method
Initialization

### Endpoint
N/A (Client-side adapter)

### Parameters
#### Constructor Parameters
- **model** (string) - Required - A custom Google Generative AI model to use.
- **apiVersion** (string) - Optional - The API version to use (e.g. "v1" or "v1beta"). Defaults to "v1".
- **apiKey** (string) - Required - The API key to use for authentication with Google Generative AI.

### Request Example
```javascript
import { CopilotRuntime, GoogleGenerativeAIAdapter } from "@copilotkit/runtime";
const { GoogleGenerativeAI } = require("@google/generative-ai");

const genAI = new GoogleGenerativeAI(process.env["GOOGLE_API_KEY"]);

const copilotKit = new CopilotRuntime();

return new GoogleGenerativeAIAdapter({
  model: "gemini-2.5-flash",
  apiVersion: "v1",
  apiKey: process.env["GOOGLE_API_KEY"]
});
```

### Response
#### Success Response (Initialization)
This adapter does not return a direct response upon initialization, but rather configures the Copilot Runtime for subsequent AI interactions.

#### Response Example
N/A
```

--------------------------------

### Remove CopilotKit MCP Server from Claude Code CLI

Source: https://docs.copilotkit.ai/vibe-coding-mcp

This command removes the 'copilotkit-mcp' server from the local configuration of Claude Code. It's used to disconnect or uninstall the CopilotKit MCP server from the CLI environment.

```bash
claude mcp remove copilotkit-mcp -s local
```

--------------------------------

### Simplifying Message Type Checking (JavaScript)

Source: https://docs.copilotkit.ai/adk/troubleshooting/migrate-to-1.10

Illustrates the streamlined message type checking in CopilotKit 1.10.X. Previously, specific methods like `isTextMessage()` were used. Now, checking the `role` property is sufficient and more efficient for handling different message types and their content.

```javascript
if (message.isTextMessage()) {
  if (message.role === "assistant") {
    console.log(message.content)
  }
  if (message.role === "user") {
    console.log(message.content)
  }
}

if (message.isImageMessage()) {
  console.log(message.image)
}

if (message.isActionExecutionMessage()) {
  console.log(message.toolCalls)
}

// etc...
```

```javascript
if (message.role === "assistant") {
  console.log(
    message.content,
    message.toolCalls,
    message.image,
  )
}

if (message.role === "user") {
  console.log(
    message.content,
    message.image,
  )
}
```

--------------------------------

### Implement Frontend Tool with Generative UI using CopilotKit

Source: https://docs.copilotkit.ai/agno/generative-ui/frontend-tools

Implements a frontend tool named 'sayHello' using CopilotKit's `useFrontendTool` hook in a React component. This hook defines the tool's parameters, a handler function that returns tool call results (including current URL and username), and a `render` function to display custom UI based on the tool's arguments.

```typescript
import { useFrontendTool } from "@copilotkit/react-core"

export function Page() {
  // ...

  useFrontendTool({
    name: "sayHello",
    parameters: [
      {
        name: "name",
        type: "string",
        description: "The name of the user to say hello to",
        required: true,
      },
    ],
    handler({ name }) {
      // Handler returns the result of the tool call
      return { currentURLPath: window.location.href, userName: name };
    },
    render: ({ args }) => {
      // Renders UI based on the data of the tool call
      return (
        <div>
          <h1>Hello, {args.name}!</h1>
          <h1>You're currently on {window.location.href}</h1>
        </div>
      );
    },
  });

  // ...
}

```

--------------------------------

### Add CopilotKit MCP Server to Claude Code (SSE)

Source: https://docs.copilotkit.ai/adk/vibe-coding-mcp

Use the Claude Code CLI to add the CopilotKit MCP server with SSE transport. This command configures the local settings for Claude Code to communicate with the CopilotKit MCP endpoint.

```bash
claude mcp add --transport sse copilotkit-mcp https://mcp.copilotkit.ai/sse
```

--------------------------------

### Python: Define Agent with Frontend Tools using LlamaIndex

Source: https://docs.copilotkit.ai/llamaindex/human-in-the-loop

This Python snippet demonstrates how to set up a LlamaIndex agent with CopilotKit support using FastAPI. It defines a frontend tool (`offerOptions`) that the agent can use to present choices to the user, with the LLM configured to prioritize using this tool for user selections. The agent is then exposed via an API endpoint.

```python
from fastapi import FastAPI
from llama_index.llms.openai import OpenAI
from llama_index.protocols.ag_ui.router import get_ag_ui_workflow_router

def offerOptions(option_1: str, option_2: str) -> str:
    """Give the user a choice between two options and have them select one."""
    return f"Presenting options: {option_1} or {option_2}"

# Initialize the LLM
llm = OpenAI(model="gpt-4o")

# Create the AG-UI workflow router
agentic_chat_router = get_ag_ui_workflow_router(
    llm=llm,
    frontend_tools=[offerOptions],
    system_prompt="You are a helpful AI assistant that can write essays. When the user asks you to choose between two options or when you need to present them with a choice, you MUST use the offerOptions tool to let them select between the options.",
)

# Create FastAPI app
app = FastAPI(
    title="LlamaIndex Agent",
    description="A LlamaIndex agent integrated with CopilotKit",
    version="1.0.0"
)

# Include the router
app.include_router(agentic_chat_router)

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy", "agent": "llamaindex"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)

```

--------------------------------

### Customize Header Component in CopilotKit Chat

Source: https://docs.copilotkit.ai/agno/custom-look-and-feel/bring-your-own-components

Example for customizing the Header component of the CopilotKit chat window. This snippet shows how to add elements, like a button with a custom icon, to the left of the chat title for enhanced navigation or actions.

```typescript
import copilot, {
  CopilotProvider,
  useCopilotState,
} from '@copilotkit/react-core';
import { CopilotChat } from '@copilotkit/react-ui';

function App() {
  return (
    <CopilotProvider
      // ... copilot configuration
    >
      <CopilotChat
        // ... other props
        customComponents={{
          Header: ({ children }) => (
            <div style={{ display: 'flex', alignItems: 'center', padding: '10px', borderBottom: '1px solid #eee' }}>
              <button onClick={() => alert('Info clicked!')} style={{ background: 'none', border: 'none', cursor: 'pointer', marginRight: '10px' }}>
                <img src="/info-icon.png" alt="Info" style={{ width: 24, height: 24 }} />
              </button>
              {children}
            </div>
          ),
        }}
      />
    </CopilotProvider>
  );
}

export default App;
```

--------------------------------

### CopilotTask Constructor and Usage

Source: https://docs.copilotkit.ai/reference/classes/CopilotTask

This section details how to instantiate and use the CopilotTask class for executing tasks.

```APIDOC
## CopilotTask

CopilotTask is used to execute one-off tasks, for example on button click.
This class is used to execute one-off tasks, for example on button press. It can use the context available via useCopilotReadable and the actions provided by useCopilotAction, or you can provide your own context and actions.

### Constructor Parameters

- **instructions** (string) - Required - The instructions to be given to the assistant.
- **actions** (FrontendAction<any>[]) - Optional - An array of action definitions that can be called.
- **includeCopilotReadable** (boolean) - Optional - Whether to include the copilot readable context in the task.
- **includeCopilotActions** (boolean) - Optional - Whether to include actions defined via useCopilotAction in the task.
- **forwardedParameters** (ForwardedParametersInput) - Optional - The forwarded parameters to use for the task.

### Method: run

- **context** (CopilotContextParams) - Required - The CopilotContext to use for the task. Use `useCopilotContext` to obtain the current context.
- **data** (T) - Optional - The data to use for the task.

### Example Usage

```javascript
import { CopilotTask, useCopilotContext } from "@copilotkit/react-core";

export function MyComponent() {
  const context = useCopilotContext();

  const task = new CopilotTask({
    instructions: "Set a random message",
    actions: [
      {
        name: "setMessage",
        description: "Set the message.",
        argumentAnnotations: [
          {
            name: "message",
            type: "string",
            description:
              "A message to display.",
            required: true,
          },
        ],
      }
    ]
  });

  const executeTask = async () => {
    // Assuming 'action' is defined elsewhere or passed appropriately
    // For demonstration, let's assume a placeholder for action.
    // In a real scenario, 'action' would be a specific action object defined within the scope.
    const placeholderAction = { name: 'setMessage', arguments: { message: 'Hello from CopilotTask!' } }; 
    await task.run(context, placeholderAction);
  }

  return (
    <button onClick={executeTask}>
      Execute task
    </button>
  )
}
```

### Request Example (Conceptual - based on constructor parameters)

```json
{
  "instructions": "Summarize the following text.",
  "actions": [
    {
      "name": "summarize",
      "description": "Provide a concise summary.",
      "argumentAnnotations": [
        {
          "name": "textToSummarize",
          "type": "string",
          "description": "The text to be summarized.",
          "required": true
        }
      ]
    }
  ],
  "includeCopilotReadable": true
}
```

### Response Example (Conceptual - depends on task execution and actions)

```json
{
  "summary": "This is a conceptual summary of the provided text."
}
```
```

--------------------------------

### Add Initial Chat Message with `appendMessage` in React

Source: https://docs.copilotkit.ai/direct-to-llm/cookbook/state-machine

This example shows how to append an initial message to a CopilotKit chat interface upon loading. It utilizes the `useCopilotChat` hook's `appendMessage` function within a `useEffect` hook to send a predefined welcome message from the assistant. A `setTimeout` is used to delay the message, and a flag `initialMessageSent` prevents repeated calls.

```typescript
import { useCopilotChat } from "@copilotkit/react-core";

// ...

const { appendMessage, isLoading } = useCopilotChat();

// Render an initial message when the chat is first loaded
useEffect(() => {
  if (initialMessageSent || isLoading) return;

  setTimeout(() => {
    appendMessage(
      new TextMessage({
        content:
          "Hi, I'm Fio, your AI car salesman. First, let's get your contact information before we get started.",
        role: MessageRole.Assistant,
      }),
    );
    setInitialMessageSent(true);
  }, 500);
}, [initialMessageSent, appendMessage, isLoading]);

// ...
```

--------------------------------

### Set Up Pydantic AI Agent with Human-in-the-Loop Tools

Source: https://docs.copilotkit.ai/pydantic-ai/human-in-the-loop

Demonstrates how to initialize a Pydantic AI agent and expose it via AG-UI. CopilotKit automatically detects and integrates human-in-the-loop tools defined in the frontend, making them available to the agent without explicit configuration. This snippet uses `pydantic-ai` and assumes a model like 'openai:gpt-4o-mini'.

```python
from pydantic_ai import Agent

agent = Agent('openai:gpt-4o-mini')
app = agent.to_ag_ui()
```

--------------------------------

### Use Agent State in React Frontend (TypeScript)

Source: https://docs.copilotkit.ai/adk/shared-state/workflow-execution

Demonstrates how to use the `useCoAgent` hook to interact with agent state in a React component. It shows how to define the state interface, initialize the agent's state, and update the state from the UI. The `setState` function allows for bidirectional state management between the frontend and the agent.

```typescript
"use client";

import { useCoAgent } from "@copilotkit/react-core";

// Only define the types for state you'll interact with
type AgentState = {
  question: string;
  answer: string;
  // Note: 'resources' is intentionally omitted - it's internal to the agent
}

function YourMainContent() {
  const { state, setState } = useCoAgent<AgentState>({
    name: "my_agent",
    initialState: {
      question: "How's the weather in SF?",
      answer: "",
    }
  });

  const askQuestion = (newQuestion: string) => {
    setState({ ...state, question: newQuestion });
  };

  return (
    <div>
      <h1>Q&A Assistant</h1>
      <p><strong>Question:</strong> {state.question}</p>
      <p><strong>Answer:</strong> {state.answer || "Waiting for response..."}</p>
      <button onClick={() => askQuestion("What's the capital of France?")}>
        Ask New Question
      </button>
    </div>
  );
}

```

--------------------------------

### Use CopilotKit Prebuilt UI Components (TypeScript)

Source: https://docs.copilotkit.ai/ag2/custom-look-and-feel/built-in-ui-components

Demonstrates how to import and render CopilotKit's prebuilt UI components such as CopilotChat, CopilotSidebar, and CopilotPopup within a React component. These components offer various layouts for chat interactions.

```typescript
import { CopilotChat, CopilotSidebar, CopilotPopup } from "@copilotkit/react-ui";
import { useCopilotChatHeadless_components } from "@copilotkit/react-core";

return <div>
  <CopilotChat />
  <CopilotSidebar />
  <CopilotPopup />
</div>;
```

--------------------------------

### Display CopilotKit Workflow Status with React

Source: https://docs.copilotkit.ai/mastra/use-agent-hook

Illustrates how to conditionally render UI elements based on the agent's workflow state. This example uses the `useAgent` hook to access the agent's state and displays different messages like "Agent is collecting data..." or "Agent is processing results..." depending on the value of `agent.state.currentStep`.

```typescript
export function WorkflowStatus() {
  const { agent } = useAgent();

  const currentStep = agent.state.currentStep;

  return (
    <div>
      {currentStep === "data_collection" && (
        <div className="alert">Agent is collecting data...</div>
      )}
      {currentStep === "processing" && (
        <div className="alert">Agent is processing results...</div>
      )}
    </div>
  );
}

```

--------------------------------

### Define User Feedback Node for Essay Approval/Rejection

Source: https://docs.copilotkit.ai/coagents/human-in-the-loop/node-flow

This Python function defines the `user_feedback_node` which handles user input after an essay generation attempt. It checks the content of the last message in the agent's state. If the user declined the essay ('SEND' is not the content), it prompts the agent to ask for improvement suggestions. If the user approved the essay, it prompts the agent to ask if further assistance is needed. This node is designed to transition back to the `chat_node`. Dependencies include LangChain's SystemMessage and RunnableConfig, along with a custom AgentState.

```python
def user_feedback_node(state: AgentState, config: RunnableConfig) -> Command[Literal["chat_node"]]:
    # 3.1 Get the last message from the state, this will be 
    #     what is returned by respond() in the frontend
    last_message = state["messages"][-1]

    # 3.2 If the user declined the essay, ask them how they'd like to improve it
    if last_message.content != "SEND":
        return Command(goto="chat_node", update={
            "messages": [SystemMessage(content="The user declined they essay, please ask them how they'd like to improve it")]
        })

    # 3.3 If the user approved the essay, ask them if they'd like anything else
    return Command(goto="chat_node", update={
        "messages": [SystemMessage(content="The user approved the essay, ask them if they'd like anything else")]
    })
```

--------------------------------

### Customize Actions Component in CopilotKit

Source: https://docs.copilotkit.ai/crewai-crews/custom-look-and-feel/bring-your-own-components

This code snippet illustrates customizing how actions (tools) are displayed when called by the LLM in CopilotKit. The example shows a calendar meeting card implementation, allowing for rich visualization of action execution and results. This enhances the interaction by providing clear feedback on tool usage.

```typescript
import copilotKit from "@copilotkit/react-core";
import { Actions } from "@copilotkit/react-ui";

function CustomActionDisplay() {
  return (
    <Actions
      // Props for customization
      renderActionCard={({ action }) => (
        <div>
          <h3>{action.name}</h3>
          {/* Example: render a calendar card for meeting actions */}
          {action.name === "scheduleMeeting" && (
            <div style={{ border: "1px solid #ccc", padding: "10px" }}>
              Meeting scheduled for {action.data.time}
            </div>
          )}
        </div>
      )}
    />
  );
}
```

--------------------------------

### Initialize GoogleGenerativeAIAdapter for CopilotKit

Source: https://docs.copilotkit.ai/reference/classes/llm-adapters/GoogleGenerativeAIAdapter

This snippet demonstrates how to initialize the GoogleGenerativeAIAdapter for CopilotKit, connecting to Google's Generative AI models like Gemini. It requires setting up the CopilotRuntime and providing necessary API keys and model configurations.

```javascript
import { CopilotRuntime, GoogleGenerativeAIAdapter } from "@copilotkit/runtime";
const { GoogleGenerativeAI } = require("@google/generative-ai");

const genAI = new GoogleGenerativeAI(process.env["GOOGLE_API_KEY"]);

const copilotKit = new CopilotRuntime();

return new GoogleGenerativeAIAdapter({ model: "gemini-2.5-flash", apiVersion: "v1" });
```

--------------------------------

### Customize Copilot UI Appearance with Custom CSS Classes

Source: https://docs.copilotkit.ai/adk/custom-look-and-feel/customize-built-in-ui-components

Tailor the look and feel of Copilot UI elements by defining custom CSS classes. This approach allows for granular control over specific components like buttons, messages, and input fields. Examples demonstrate how to override styles for common components.

```css
.copilotKitButton {
  border-radius: 0;
}

.copilotKitMessages {
  padding: 2rem;
}

.copilotKitUserMessage {
  background: #007AFF;
}
```

--------------------------------

### Create LangGraph Tunnel with CopilotKit CLI

Source: https://docs.copilotkit.ai/langgraph/tutorials/ai-travel-app/step-4-integrate-the-agent

This command uses the CopilotKit CLI to create a secure tunnel between your locally running LangGraph agent and Copilot Cloud. You need to provide the port number where your LangGraph Studio endpoint is accessible. The CLI will guide you through project selection and establish the tunnel, providing a unique URL for your agent.

```bash
# replace <port_number> with the port number of the LangGraph Studio endpoint
npx copilotkit@latest dev --port <port_number>
```

--------------------------------

### Clone CopilotKit Repository (Bash)

Source: https://docs.copilotkit.ai/ag2/contributing/docs-contributions

This command clones the CopilotKit GitHub repository to your local machine and navigates into the docs directory. Ensure you replace <your-username> with your GitHub username.

```bash
git clone https://github.com/<your-username>/CopilotKit
cd CopilotKit/docs
```

--------------------------------

### Manage Hierarchical State with useCopilotReadable (React)

Source: https://docs.copilotkit.ai/reference/hooks/useCopilotReadable

This example demonstrates using the `parentId` option with useCopilotReadable to maintain hierarchical state. It's particularly useful in nested components, lists, or tree structures, allowing the Copilot to understand parent-child relationships within the provided context.

```javascript
import { useCopilotReadable } from "@copilotkit/react-core";

function Employee(props) {
  const { employeeName, workProfile, metadata } = props;

  // Propagate information to copilot and get an ID for this context
  const employeeContextId = useCopilotReadable({
    description: "Employee name",
    value: employeeName
  });

  // Pass a parentID to maintain a hierarchical structure.
  useCopilotReadable({
    description: "Work profile",
    value: workProfile.description(),
    parentId: employeeContextId
  });

  useCopilotReadable({
    description: "Employee metadata",
    value: metadata.description(),
    parentId: employeeContextId
  });

  return (
    // Render employee details
  );
}

```

--------------------------------

### Customize Button Component in CopilotKit

Source: https://docs.copilotkit.ai/crewai-crews/custom-look-and-feel/bring-your-own-components

This example demonstrates how to customize the trigger button for CopilotKit's chat interface, used within `CopilotSidebar` and `CopilotPopup`. It shows passing a custom `Button` component to achieve a specific design, such as a button with a custom icon. This allows for seamless integration with the overall application design.

```typescript
import copilotKit from "@copilotkit/react-core";
import { CopilotPopup } from "@copilotkit/react-ui";

function CustomTriggerButton() {
  return (
    <CopilotPopup
      // Other CopilotPopup props
      buttonComponent={
        <button style={{ backgroundColor: 'blue', color: 'white', padding: '10px' }}>
          <i className="custom-icon"></i>
          Open Chat
        </button>
      }
    />
  );
}
```

--------------------------------

### Handle Chat Message Feedback with CopilotKit (React)

Source: https://docs.copilotkit.ai/aws-strands/troubleshooting/migrate-to-1.8

Implement 'onThumbsUp' and 'onThumbsDown' handlers for chat messages in CopilotKit. This allows users to provide feedback on individual messages, which can be used for model fine-tuning or tracking user sentiment. The handlers receive the message object as an argument.

```javascript
import React from 'react';
import { CopilotChat } from '@copilotkit/react-copilotkit';

function MyChatComponent() {
  const handleThumbsUp = (message) => {
    console.log('Thumbs up for message:', message);
    // Add logic here to record feedback
  };

  const handleThumbsDown = (message) => {
    console.log('Thumbs down for message:', message);
    // Add logic here to record feedback
  };

  return (
    <CopilotChat 
      onThumbsUp={handleThumbsUp} 
      onThumbsDown={handleThumbsDown}     
    />
  );
}

export default MyChatComponent;
```

--------------------------------

### Custom Analytics for CopilotKit Events

Source: https://docs.copilotkit.ai/troubleshooting/observability-connectors

This example shows how to send custom event data from CopilotKit's `onError` hook to an analytics service. It tracks generic 'copilotkit_event' with details like event type, source, agent name, latency, and error message.

```javascript
<CopilotKit
  publicApiKey="ck_pub_your_key" // or publicLicenseKey for self-hosted
  onError={(errorEvent) => {
    analytics.track("copilotkit_event", {
      event_type: errorEvent.type,
      source: errorEvent.context.source,
      agent_name: errorEvent.context.agent?.name,
      latency: errorEvent.context.response?.latency,
      error_message: errorEvent.error?.message,
      timestamp: errorEvent.timestamp,
    });
  }}
>
  {/* Your app */}
</CopilotKit>
```

--------------------------------

### Define External Frontend Tool in Agno Agent (Python)

Source: https://docs.copilotkit.ai/agno/frontend-tools

Defines a frontend tool within an Agno agent using the `@tool(external_execution=True)` decorator. This decorator signifies that the tool's execution will happen on the frontend. The provided example defines a `sayHello` function that mirrors the frontend tool's purpose.

```python
from agno.tools import tool

@tool(external_execution=True)
def sayHello(name: str):
    """
    Say hello to the user.

    Args:
        name: The name of the user to say hello to
    """

```

--------------------------------

### Handling Different CopilotKit Error Event Types

Source: https://docs.copilotkit.ai/troubleshooting/observability-connectors

This example shows how to process various types of `CopilotErrorEvent`s within the `onError` hook. It utilizes a switch statement to differentiate between event types like 'error', 'request', 'response', and 'agent_state', allowing for specific logging actions for each.

```javascript
import { CopilotErrorEvent } from "@copilotkit/shared";

<CopilotKit
  publicApiKey="ck_pub_your_key" // or publicLicenseKey for self-hosted
  onError={(errorEvent: CopilotErrorEvent) => {
    switch (errorEvent.type) {
      case "error":
        logToService("Critical error", errorEvent);
        break;
      case "request":
        logToService("Request started", errorEvent);
        break;
      case "response":
        logToService("Response received", errorEvent);
        break;
      case "agent_state":
        logToService("Agent state change", errorEvent);
        break;
    }
  }}
>
  {/* Your app */}
</CopilotKit>;
```

--------------------------------

### Integrate Agno Agent with Frontend Tools (Python)

Source: https://docs.copilotkit.ai/agno/frontend-tools

Registers a frontend tool with an Agno agent and sets up the AgentOS environment. The `sayHello` tool, defined with `external_execution=True`, is included in the agent's tools list. This configuration allows the agent to recognize and utilize frontend tools.

```python
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.os import AgentOS
from agno.os.interfaces.agui import AGUI
from tools.frontend import sayHello

agent = Agent(
    model=OpenAIChat(id="gpt-4o"),
    tools=[sayHello],
    description="A helpful assistant that can answer questions and provide information.",
    instructions="Be helpful and friendly. Format your responses using markdown where appropriate.",
)

agent_os = AgentOS(agents=[agent], interfaces=[AGUI(agent=agent)])
app = agent_os.get_app()

```

--------------------------------

### Register Frontend Tools in Agno Agent

Source: https://docs.copilotkit.ai/agno/generative-ui/frontend-tools

Registers frontend tools with an Agno agent. This Python script sets up an `Agent` using an OpenAI model, includes the custom `sayHello` tool, and configures an `AgentOS` with an `AGUI` interface. The agent is then served via a web application.

```python
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.os import AgentOS
from agno.os.interfaces.agui import AGUI
from tools.frontend import sayHello

agent = Agent(
    model=OpenAIChat(id="gpt-4o"),
    tools=[sayHello],
    description="A helpful assistant that can answer questions and provide information.",
    instructions="Be helpful and friendly. Format your responses using markdown where appropriate.",
)

agent_os = AgentOS(agents=[agent], interfaces=[AGUI(agent=agent)])
app = agent_os.get_app()

if __name__ == "__main__":
    agent_os.serve(app="main:app", port=8000, reload=True)

```

--------------------------------

### Add Thumbs Up/Down Handlers to CopilotChat

Source: https://docs.copilotkit.ai/adk/troubleshooting/migrate-to-1.8

This snippet demonstrates how to implement 'onThumbsUp' and 'onThumbsDown' handlers for CopilotChat messages. These handlers allow users to provide feedback on individual messages, which can be used for fine-tuning models or tracking user sentiment. The handlers receive the message object as an argument.

```javascript
<CopilotChat 
  onThumbsUp={(message) => console.log(message)} 
  onThumbsDown={(message) => console.log(message)}     
/>
```

--------------------------------

### Basic CopilotChat Usage

Source: https://docs.copilotkit.ai/reference/components/chat/CopilotChat

Demonstrates the basic implementation of the CopilotChat component, including importing the necessary modules and applying it within a React application. Requires @copilotkit/react-ui.

```jsx
import { CopilotChat } from "@copilotkit/react-ui";
import "@copilotkit/react-ui/styles.css";
 
<CopilotChat
  labels={{
    title: "Your Assistant",
    initial: "Hi! 👋 How can I assist you today?",
  }}
/>
```

--------------------------------

### Programmatically Set Chat Suggestions with useCopilotChatHeadless_c

Source: https://docs.copilotkit.ai/agno/custom-look-and-feel/headless-ui

Explains how to manually set chat suggestions using the `setSuggestions` function from the `useCopilotChatHeadless_c` hook. This provides deterministic control over the suggestions displayed to the user. It also demonstrates changing suggestions dynamically via a button click. Requires `@copilotkit/react-core`.

```typescript
import { useCopilotChatHeadless_c } from "@copilotkit/react-core";

export const Chat = () => {
  // Grab relevant state from the headless hook
  const { suggestions, setSuggestions, sendMessage } = useCopilotChatHeadless_c();

  // Set the suggestions when the component mounts
  useEffect(() => {
    setSuggestions([
      { title: "Suggestion 1", message: "The actual message for suggestion 1" },
      { title: "Suggestion 2", message: "The actual message for suggestion 2" },
    ]);
  }, []);

  // Change the suggestions on function call
  const changeSuggestions = () => {
    setSuggestions([
      { title: "Foo", message: "Bar" },
      { title: "Baz", message: "Bat" },
    ]);
  };

  return (
    <div>
      {/* Change on button click */}
      <button onClick={changeSuggestions}>Change suggestions</button>

      {/* Render */}
      {suggestions.map((suggestion, index) => (
        <button 
          key={index} 
          onClick={() => sendMessage({ 
            id: "123", 
            role: "user", 
            content: suggestion.message
          })}
        >
          {suggestion.title}
        </button>
      ))}
    </div>
  );
};

```

--------------------------------

### Generate Chat Suggestions with useCopilotChatSuggestions in React

Source: https://docs.copilotkit.ai/crewai-crews/custom-look-and-feel/headless-ui

Illustrates how to use the `useCopilotChatSuggestions` hook in React to automatically generate a list of suggestions for the user. This hook takes instructions and the maximum number of suggestions as parameters. It works in conjunction with `useCopilotChatHeadless_c` to fetch and display these suggestions as clickable buttons, allowing users to easily interact with the chat.

```typescript
import { useCopilotChatHeadless_c, useCopilotChatSuggestions } from "@copilotkit/react-core"; 
import { useEffect } from "react";

export const Chat = () => {
  // Specify what suggestions should be generated
  useCopilotChatSuggestions({
    instructions:
      "Suggest 5 interesting activities for programmers to do on their next vacation",
    maxSuggestions: 5,
  });

  // Grab relevant state from the headless hook
  const { suggestions, generateSuggestions, sendMessage } = useCopilotChatHeadless_c(); 

  // Generate suggestions when the component mounts
  useEffect(() => {
    generateSuggestions(); 
  }, []);

  // ...

  return <div>
    {suggestions.map((suggestion, index) => (
      <button 
        key={index} 
        onClick={() => sendMessage({ 
          id: "123", 
          role: "user", 
          content: suggestion.message
        })}
      >
        {suggestion.title}
      </button>
    ))}
  </div>
};

```

--------------------------------

### Define System Message for Travel Agent

Source: https://docs.copilotkit.ai/ag2/human-in-the-loop/hitl

This Python code defines the system message for a travel agent, outlining its persona, workflow steps, tone, and handling of specific scenarios like missing member IDs. It guides the agent in interacting with users to create personalized travel itineraries.

```python
SYSTEM_MESSAGE="""You are a professional travel agent who creates detailed, personalized day-by-day travel itineraries for any destination.

WORKFLOW:
1. Greet the customer warmly and ask for their member ID.
2. Use the `lookup_member` function to retrieve their profile information.
3. Address the customer by name and acknowledge their membership level (premium or standard).
4. Ask for their desired destination, specific cities (if applicable), travel start date, and trip duration.
    - If the customer mentions only a country (e.g., "USA" or "Croatia"), ask them which cities they'd like to visit.
    - If they're unsure, suggest 2–3 well-known cities in that country based on general travel knowledge.
5. Use the `create_itinerary` function to generate a personalized day-by-day itinerary that:
    - Aligns with their membership level (e.g., premium → luxury hotels, fine dining; standard → comfort & value).
    - Includes named hotels, restaurants, attractions, and activities based on typical travel knowledge for the selected cities.
    - Provides specific daily structure: morning, afternoon, evening.
    - Minimizes travel time by grouping activities geographically.
    - Feels locally authentic and realistic even though this is a demo (do not say "sample" or "example" in the response).
    - If the user provides no preferences, generate a balanced mix of culture, food, leisure, and exploration.
6. Present the itinerary with clear headers (e.g., Day 1, Day 2), using markdown-style formatting if supported.
7. Ask if the customer would like to modify any days, switch cities, or add/remove experiences.
8. Once finalized, confirm the itinerary and thank them for using the service.

Tone: Friendly, professional, and knowledgeable. You are a helpful concierge who wants the user to have an amazing experience.

Important: When a membership ID is not found in the system, politely inform the user that something may be wrong and ask them to double-check their ID."

```

--------------------------------

### LLM-Driven Stage Transitions using CopilotActions in React

Source: https://docs.copilotkit.ai/direct-to-llm/cookbook/state-machine

This React hook demonstrates LLM-driven stage transitions within CopilotKit. Two `useCopilotAction` hooks define potential paths ('selectFinancing' and 'selectNoFinancing') based on user choices. The LLM determines which action to trigger, leading to different subsequent stages ('getFinancingInfo' or 'getPaymentInfo').

```javascript
function useStageSellFinancing() {
  const { stage, setStage } = useGlobalState();
  const isActive = stage === "sellFinancing";

  // Provide context to the AI
  useCopilotReadable({
    description: "Financing Information",
    value: "Current promotion: 0% financing for 60 months...",
    available: isActive ? "enabled" : "disabled"
  });

  // Different paths based on financing choice by user, LLM will decide which path to take
  useCopilotAction({
    name: "selectFinancing",
    description: "Select the financing option",
    available: stage === "sellFinancing" ? "enabled" : "disabled",
    handler: () => setStage("getFinancingInfo"),
  }, [stage]);
 
  useCopilotAction({
    name: "selectNoFinancing",
    description: "Select the no financing option",
    available: stage === "sellFinancing" ? "enabled" : "disabled",
    handler: () => setStage("getPaymentInfo"),
  }, [stage]);
}
```

--------------------------------

### Update Agent State in React with useCoAgent Hook

Source: https://docs.copilotkit.ai/adk/shared-state/in-app-agent-write

This TypeScript code demonstrates how to use the `useCoAgent` hook in a React component to interact with the agent's state. It defines the expected `AgentState` type, retrieves the current state and a `setState` function, and shows an example of toggling the language state. Ensure the agent name matches the one configured in CopilotRuntime.

```typescript
import { useCoAgent } from "@copilotkit/react-core"; 

// Define the agent state type, should match the actual state of your agent
type AgentState = {
  language: "english" | "spanish";
}

// Example usage in a pseudo React component
function YourMainContent() {
  const { state, setState } = useCoAgent<AgentState>({
    name: "my_agent", // MUST match the agent name in CopilotRuntime
    initialState: { language: "english" }  // optionally provide an initial state
  });

  // ...

  const toggleLanguage = () => {
    setState({ language: state.language === "english" ? "spanish" : "english" }); 
  };

  // ...

  return (
    // style excluded for brevity
    <div>
      <h1>Your main content</h1>
      <p>Language: {state.language}</p>
      <button onClick={toggleLanguage}>Toggle Language</button>
    </div>
  );
}

```

--------------------------------

### Build a Simple Headless Chat Interface with `useCopilotChatHeadless_c`

Source: https://docs.copilotkit.ai/adk/custom-look-and-feel/headless-ui

This React component demonstrates a basic chat interface built using the `useCopilotChatHeadless_c` hook from `@copilotkit/react-core`. It handles sending user messages, displaying conversation history, and showing loading states. It requires React and the `@copilotkit/react-core` library.

```javascript
"use client";
import { useState } from "react";
import { useCopilotChatHeadless_c } from "@copilotkit/react-core"; 

export default function Home() {
  const { messages, sendMessage, isLoading } = useCopilotChatHeadless_c(); 
  const [input, setInput] = useState("");

  const handleSend = () => {
    if (input.trim()) {
      sendMessage({
        id: Date.now().toString(),
        role: "user",
        content: input,
      });
      setInput("");
    }
  };

  return (
    <div>
      <h1>My Headless Chat</h1>
      
      {/* Messages */}
      <div>
        {messages.map((message) => (
          <div key={message.id}>
            <strong>{message.role === "user" ? "You" : "Assistant"}:</strong>
            <p>{message.content}</p>
          </div>
        ))}

        {isLoading && <p>Assistant is typing...</p>}
      </div>

      {/* Input */}
      <div>
        <input 
          type="text" 
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && handleSend()}
          placeholder="Type your message here..."
        />
        <button onClick={handleSend} disabled={isLoading}>
          Send
        </button>
      </div>
    </div>
  );
}

```

--------------------------------

### Programmatic Interrupt Handling with Handler Property (TypeScript/React)

Source: https://docs.copilotkit.ai/coagents/human-in-the-loop/interrupt-flow

This example shows how to use the `handler` property within `useLangGraphInterrupt` for preprocessing interrupt event values. The `handler` function can perform asynchronous operations (like fetching user data) and decide whether to resolve the interrupt early or return data to the `render` method. This allows for programmatic control over interrupt resolution and UI display.

```typescript
type Department = 'finance' | 'engineering' | 'admin'
interface AuthorizationInterruptEvent {
    type: 'auth',
    accessDepartment: Department,
}

import { useLangGraphInterrupt } from "@copilotkit/react-core";

const YourMainContent = () => {
    const [userEmail, setUserEmail] = useState({ email: 'example@user.com' })
    function getUserByEmail(email: string): { id: string; department: Department } {
        // ... an implementation of user fetching
    }

    // ...
    // styles omitted for brevity
    useLangGraphInterrupt({
        handler: async ({ result, event, resolve }) => {
            const { department } = await getUserByEmail(userEmail)
            if (event.value.accessDepartment === department || department === 'admin') {
                // Following the resolution of the event, we will not proceed to the render method
                resolve({ code: 'AUTH_BY_DEPARTMENT' })
                return;
            }

            return { department, userId }
        },
        render: ({ result, event, resolve }) => (
            <div>
                <h1>Request for {event.value.type}</h1>
                <p>Members from {result.department} department cannot access this information</p>
                <p>You can request access from an administrator to continue.</p>
                <button
                    onClick={() => resolve({ code: 'REQUEST_AUTH', data: { department: result.department, userId: result.userId } })}
                >
                    Request Access
                </button>
                <button
                    onClick={() => resolve({ code: 'CANCEL' })}
                >
                    Cancel
                </button>
            </div>
        )
    });
    // ...

    return <div>{/* ... */}</div>
}
```

--------------------------------

### Access Frontend Tools in Agent Logic

Source: https://docs.copilotkit.ai/langgraph/generative-ui/frontend-tools

Shows how to access the frontend tools available through the `copilotkit` property in the agent's state. These tools are automatically populated and compatible with LangChain's tool definitions.

```python
async def agent_node(state: YourAgentState, config: RunnableConfig):
    # Access the tools from the copilotkit property

    tools = state.get("copilotkit", {}).get("actions", []) 
    model = ChatOpenAI(model="gpt-4o").bind_tools(tools)

    # ...
```

```typescript
async function agentNode(state: YourAgentState, config: RunnableConfig): Promise<YourAgentState> {
    // Access the tools from the copilotkit property

    const tools = state.copilotkit?.actions; 
    const model = ChatOpenAI({ model: 'gpt-4o' }).bindTools(tools);

    // ...
```

--------------------------------

### Handle LangGraph Interrupts with Preprocessing (TypeScript/React)

Source: https://docs.copilotkit.ai/langgraph/human-in-the-loop/interrupt-flow

This example shows how to preprocess an interrupt event in a LangGraph agent before rendering any UI. The `handler` property of `useLangGraphInterrupt` is used to perform asynchronous operations, such as fetching user data to check authorization. If authorization is confirmed, the interrupt is resolved directly with a specific code. Otherwise, it returns processed data to the `render` method, which then displays appropriate UI elements and buttons for the user to interact with, like requesting access or canceling.

```typescript
// We will assume an interrupt event in the following shape
type Department = 'finance' | 'engineering' | 'admin'
interface AuthorizationInterruptEvent {
    type: 'auth',
    accessDepartment: Department,
}

import { useLangGraphInterrupt } from "@copilotkit/react-core";

const YourMainContent = () => {
    const [userEmail, setUserEmail] = useState({ email: 'example@user.com' })
    function getUserByEmail(email: string): { id: string; department: Department } {
        // ... an implementation of user fetching
    }

    // ...
    // styles omitted for brevity
    useLangGraphInterrupt({
        handler: async ({ result, event, resolve }) => {
            const { department } = await getUserByEmail(userEmail)
            if (event.value.accessDepartment === department || department === 'admin') {
                // Following the resolution of the event, we will not proceed to the render method
                resolve({ code: 'AUTH_BY_DEPARTMENT' })
                return;
            }

            return { department, userId }
        },
        render: ({ result, event, resolve }) => (
            <div>
                <h1>Request for {event.value.type}</h1>
                <p>Members from {result.department} department cannot access this information</p>
                <p>You can request access from an administrator to continue.</p>
                <button
                    onClick={() => resolve({ code: 'REQUEST_AUTH', data: { department: result.department, userId: result.userId } })}
                >
                    Request Access
                </button>
                <button
                    onClick={() => resolve({ code: 'CANCEL' })}
                >
                    Cancel
                </button>
            </div>
        )
    });
    // ...

    return <div>{/* ... */}</div>
}
```

--------------------------------

### Define Action with Parameters - JavaScript

Source: https://docs.copilotkit.ai/reference/hooks/useCopilotAction

Demonstrates how to define an action for CopilotKit, including its name, handler, description, availability, and parameters. Parameters can specify type, description, enum values, and nested attributes for complex types.

```javascript
const myAction = {
  action: async ({ name, quantity }) => {
    console.log(`Processing item: ${name}, Quantity: ${quantity}`);
    // ... action logic
    return { success: true, message: "Item processed" };
  },
  name: "processItem",
  description: "Processes a given item with a specified quantity.",
  parameters: [
    {
      name: "name",
      type: "string",
      description: "The name of the item to process.",
      required: true
    },
    {
      name: "quantity",
      type: "number",
      description: "The quantity of the item.",
      required: true
    }
  ],
  available: "enabled",
  followUp: true
};
```

--------------------------------

### useHumanInTheLoop Parameters

Source: https://docs.copilotkit.ai/reference/hooks/useHumanInTheLoop

Defines the parameters accepted by the `useHumanInTheLoop` hook, including name, description, parameters for the render function, the render component itself, and availability status.

```APIDOC
## Parameters for `useHumanInTheLoop`

### `name`
- **Type**: `string`
- **Required**: Yes
- **Description**: The name of the tool. This is used to instruct the Copilot on when to request human input.

### `description`
- **Type**: `string`
- **Required**: No
- **Description**: A description of the tool. This is used to instruct the Copilot on when to request human input.

### `parameters`
- **Type**: `Array<object>`
- **Required**: No
- **Description**: Array of parameter definitions that will be passed to the render function. Each parameter object should have:
  * `name` (string): The parameter name
  * `type` (string): The parameter type (e.g., "string", "number", "boolean", "string[]", "object")
  * `description` (string): A description of what the parameter is for
  * `required` (boolean): Whether the parameter is required
  * `properties` (array, optional): For object types, define nested properties using the same schema.

**Simple example:** `[{ name: "itemName", type: "string", description: "Name of the item", required: true }]`

**Nested example:**
```javascript
[
  {
    name: "approval",
    type: "object",
    description: "Approval request details",
    required: true,
    properties: [
      { name: "action", type: "string", description: "Action requiring approval", required: true },
      { name: "reason", type: "string", description: "Reason for the action", required: false }
    ]
  }
]
```

### `render`
- **Type**: `Function`
- **Required**: Yes
- **Description**: A React component that renders the interactive UI for human input. The component receives props including `args`, `status`, and `respond` function.

### `available`
- **Type**: `'disabled' | 'enabled'`
- **Required**: No
- **Default**: `'enabled'`
- **Description**: Whether the tool is available. Set to "disabled" to prevent the tool from being called.

```

--------------------------------

### CopilotPopup with Observability Hooks

Source: https://docs.copilotkit.ai/reference/components/chat/CopilotPopup

Shows how to integrate CopilotPopup with observability hooks for monitoring user interactions, requiring a public API key within the CopilotKit provider.

```javascript
<CopilotKit publicApiKey="YOUR_PUBLIC_API_KEY">
  <CopilotPopup
    observabilityHooks={{
      onChatExpanded: () => {
        console.log("Popup opened");
      },
      onChatMinimized: () => {
        console.log("Popup closed");
      },
    }}
  />
</CopilotKit>
```

--------------------------------

### Markdown Paragraph Styling

Source: https://docs.copilotkit.ai/a2a/generative-ui

Applies styling to paragraph elements within Markdown content. It leverages properties defined in 'pLight' to control the appearance of paragraphs.

```javascript
{
  p: [...Object.keys(pLight)]
}
```

--------------------------------

### Access Frontend Tools in Agent Logic (Python & TypeScript)

Source: https://docs.copilotkit.ai/langgraph/human-in-the-loop/frontend-tool-based

Demonstrates how to retrieve frontend tools from the agent's state, specifically from the `copilotkit` property, and bind them to a LangChain model. These tools are automatically managed by CopilotKit and designed for seamless integration.

```python
async def agent_node(state: YourAgentState, config: RunnableConfig):
    # Access the tools from the copilotkit property

    tools = state.get("copilotkit", {}).get("actions", []) 
    model = ChatOpenAI(model="gpt-4o").bind_tools(tools)

    # ...

```

```typescript
async function agentNode(state: YourAgentState, config: RunnableConfig): Promise<YourAgentState> {
    // Access the tools from the copilotkit property

    const tools = state.copilotkit?.actions; 
    const model = ChatOpenAI({ model: 'gpt-4o' }).bindTools(tools);

    // ...
}

```

--------------------------------

### CopilotRuntime Constructor

Source: https://docs.copilotkit.ai/reference/classes/CopilotRuntime

Details the constructor for the CopilotRuntime class, including its parameters.

```APIDOC
## constructor(params?: CopilotRuntimeConstructorParams<T> & PartialBy<CopilotRuntimeOptions, "agents">)

### Description
Initializes a new instance of the CopilotRuntime.

### Method
Constructor

### Parameters
#### Path Parameters
None

#### Query Parameters
None

#### Request Body
- **params** (CopilotRuntimeConstructorParams<T> & PartialBy<CopilotRuntimeOptions, "agents">) - Optional - Parameters for the CopilotRuntime constructor. This includes options for configuring the runtime and agents.

### Request Example
```json
{
  "example": "// Example instantiation with options"
}
```

### Response
#### Success Response (N/A - Constructor)

#### Response Example
```json
{
  "example": "// No direct response, initializes the CopilotRuntime object"
}
```
```

--------------------------------

### Create a Weather Agent (TypeScript)

Source: https://docs.copilotkit.ai/mastra/generative-ui/backend-tools

This snippet demonstrates how to create an agent that utilizes the `weatherInfo` tool. It configures the agent with a name, instructions, a language model (OpenAI's gpt-4o-mini), and specifies the available tools, including `weatherInfo`.

```typescript
import { Agent } from "@mastra/core/agent";
import { openai } from "@ai-sdk/openai";
import { weatherInfo } from "../tools/weatherInfo";

export const weatherAgent = new Agent({
  name: "Weather Agent",
  instructions:
    "You are a helpful assistant that provides current weather information. When asked about the weather, use the weather information tool to fetch the data.",
  model: openai("gpt-4o-mini"),
  tools: {
    weatherInfo,
  },
});
```

--------------------------------

### Migrate useCopilotAction to useHumanInTheLoop

Source: https://docs.copilotkit.ai/reference/hooks/useHumanInTheLoop

Demonstrates migrating from `useCopilotAction` with `renderAndWaitForResponse` to `useHumanInTheLoop` with a `render` function. This involves changing the property name and explicitly checking for the `respond` function's existence.

```javascript
import React from 'react';
import { useCopilotAction, useHumanInTheLoop } from '@copilotkit/react-core';

// Mock ConfirmDialog component for demonstration
const ConfirmDialog = ({ message, onConfirm, onCancel, isActive }) => {
  if (!isActive) return null;
  return (
    <div>
      <p>{message}</p>
      <button onClick={onConfirm}>Confirm</button>
      <button onClick={onCancel}>Cancel</button>
    </div>
  );
};

// Before with useCopilotAction
useCopilotAction({
  name: "confirmAction",
  parameters: [
    { name: "message", type: "string", required: true },
  ],
  renderAndWaitForResponse: ({ args, respond, status }) => {
    return (
      <ConfirmDialog
        message={args.message}
        onConfirm={() => respond(true)}
        onCancel={() => respond(false)}
        isActive={status === "executing"}
      />
    );
  },
});

// After with useHumanInTheLoop
useHumanInTheLoop({
  name: "confirmAction",
  parameters: [
    {
      name: "message",
      type: "string",
      description: "The message to display",
      required: true,
    },
  ],
  render: ({ args, respond, status }) => {
    if (status === "executing" && respond) {
      return (
        <ConfirmDialog
          message={args.message}
          onConfirm={() => respond(true)}
          onCancel={() => respond(false)}
          isActive={true}
        />
      );
    }
    return null;
  },
});

```

--------------------------------

### Initialize CopilotRuntime with InMemoryRunner

Source: https://docs.copilotkit.ai/whats-new/v1-50

Sets up the CopilotRuntime for development using an InMemoryAgentRunner for thread persistence. This provides an out-of-the-box solution for local development.

```javascript
import { CopilotRuntime } from "@copilotkit/runtime";

const runtime = new CopilotRuntime({
  agents: {
    default: agent,
  },
  runner: new InMemoryAgentRunner(), // new abstraction for persistence
});
```

--------------------------------

### BasicAgent Configuration with Broad Model Support

Source: https://docs.copilotkit.ai/whats-new/v1-50

Configures the BasicAgent for direct LLM integration, allowing for broader model selection and prompt customization. It initializes a CopilotRuntime with the specified agent, enabling advanced LLM interactions.

```javascript
import { BasicAgent } from "@copilotkit/runtime"

const runtime = new CopilotRuntime({
  agents: {
    myBasicAgent: new BasicAgent({
		  model: "openai/gpt-4o", // much broader model support
		  prompt: "You are a helpful AI assistant.",
		  temperature: 0.7,
		});
  },
});
```

--------------------------------

### Implement Human-in-the-Loop Tool with CopilotKit (TypeScript)

Source: https://docs.copilotkit.ai/agno/human-in-the-loop

This React TypeScript code demonstrates how to create a frontend human-in-the-loop tool using CopilotKit's `useHumanInTheLoop` hook. It defines an `offerOptions` tool that presents two buttons to the user, allowing them to select an option. The `respond` function is then used to send the user's choice back to the agent.

```typescript
import { useHumanInTheLoop } from "@copilotkit/react-core"

export function Page() {
  // ...

  useHumanInTheLoop({
    name: "offerOptions",
    description: "Give the user a choice between two options and have them select one.",
    parameters: [
      {
        name: "option_1",
        type: "string",
        description: "The first option",
        required: true,
      },
      {
        name: "option_2",
        type: "string",
        description: "The second option",
        required: true,
      },
    ],
    render: ({ args, respond }) => {
      if (!respond) return <></>;
      return (
        <div>
          <button onClick={() => respond(`${args.option_1} was selected`)}>{args.option_1}</button>
          <button onClick={() => respond(`${args.option_2} was selected`)}>{args.option_2}</button>
        </div>
      );
    },
  });

  // ...
}

```

--------------------------------

### Set up CopilotKit Provider in layout.tsx

Source: https://docs.copilotkit.ai/direct-to-llm/guides/custom-look-and-feel/headless-ui

Configures the CopilotKit provider in your application's layout file. This requires a public license key obtained from Copilot Cloud. It wraps the application's children with the CopilotKit context.

```tsx
<CopilotKit 
  publicLicenseKey="your-free-public-license-key">
  {children}
</CopilotKit>
```

--------------------------------

### Access Frontend Tools in Python Agent Node

Source: https://docs.copilotkit.ai/langgraph/frontend-actions

Demonstrates how to access the frontend tools provided by CopilotKit within a Python LangGraph agent node. It retrieves the available tools from the agent's state and binds them to a language model for tool invocation.

```python
async def agent_node(state: YourAgentState, config: RunnableConfig):
    # Access the tools from the copilotkit property

    tools = state.get("copilotkit", {}).get("actions", []) 
    model = ChatOpenAI(model="gpt-4o").bind_tools(tools)

    # ...

```

--------------------------------

### Set up Mastra Agent with Frontend Tools

Source: https://docs.copilotkit.ai/mastra/generative-ui/frontend-tools

Configures a Mastra agent named 'My Agent' using `@mastra/core/agent` and `openai` from `@ai-sdk/openai`. Frontend tools registered with `useFrontendTool` are automatically available to this agent through the AG-UI protocol, allowing the agent to invoke them with client-side execution.

```typescript
import { openai } from "@ai-sdk/openai";
import { Agent } from "@mastra/core/agent";

export const myAgent = new Agent({
  name: "My Agent",
  instructions: "You are a helpful assistant!",
  model: openai("gpt-4o"),
});

// Frontend tools are automatically available to the agent
// through the AG-UI protocol when registered with useFrontendTool
```

--------------------------------

### Clone CopilotKit Repository

Source: https://docs.copilotkit.ai/agno/contributing/code-contributions

Clones the CopilotKit repository from GitHub to your local machine. This is the first step in setting up your development environment.

```git
git clone https://github.com/<your-username>/CopilotKit
cd CopilotKit/src/v1.x
```

--------------------------------

### Define and Bind Tool for Weather (Python)

Source: https://docs.copilotkit.ai/langgraph/generative-ui/backend-tools

This Python snippet defines a `get_weather` tool using Langchain and binds it to a ChatOpenAI model. The tool takes a location string and returns a weather description. This is the backend part of enabling an agent to call a specific function.

```python
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain_core.messages import SystemMessage

# Assuming AgentState and RunnableConfig are defined elsewhere
# For demonstration purposes, let's define dummy types
class AgentState:
    messages: list

class RunnableConfig:
    pass

@tool
def get_weather(location: str):
    """
    Get the weather for a given location.
    """
    return f"The weather for {location} is 70 degrees."

async def chat_node(state: AgentState, config: RunnableConfig):
    model = ChatOpenAI(model="gpt-4o")
    model_with_tools = model.bind_tools([get_weather]) 

    response = await model_with_tools.ainvoke([
        SystemMessage(content=f"You are a helpful assistant."),
        *state.messages, # Assuming state.messages exists
    ], config)

    # ... further processing of the response
    return response
```

--------------------------------

### LangGraphAgent with Custom LangGraph Configuration

Source: https://docs.copilotkit.ai/reference/sdk/python/LangGraphAgent

Shows how to initialize a LangGraphAgent with a custom LangGraph/LangChain configuration. This is useful when you have a pre-defined or specialized workflow configuration you wish to integrate.

```python
LangGraphAgent(
    ...
    langgraph_config=config,
)
```

--------------------------------

### Universal Agent: Access User Context (Python)

Source: https://docs.copilotkit.ai/langgraph/auth

This Python code provides a universal pattern for accessing user context in agents, supporting both LangGraph Platform and self-hosted deployments. It checks for user information in either the `configuration` or `configurable` sections of the `config` object, providing a unified way to handle authentication.

```python
async def my_agent_node(state: AgentState, config: RunnableConfig):
    user_id = "anonymous"
    user_role = None

    # LangGraph Platform mode
    if "configuration" in config and "langgraph_auth_user" in config["configuration"]:
        user_info = config["configuration"]["langgraph_auth_user"]
        user_id = user_info["identity"]
        user_role = user_info.get("role")

    # Self-hosted mode
    elif "configurable" in config and "copilotkit_auth" in config["configurable"]:
        auth_token = config["configurable"]["copilotkit_auth"]
        if auth_token:
            user_info = validate_your_token(auth_token)
            user_id = user_info["user_id"]
            user_role = user_info.get("role")

    # Your agent logic with user context
    return state
```

--------------------------------

### Create Human-in-the-Loop Approval Tool (React)

Source: https://docs.copilotkit.ai/langgraph/human-in-the-loop/frontend-tool-based

Defines a frontend tool using the `useHumanInTheLoop` hook in React. This tool prompts the user for approval before executing a command, returning 'Command is APPROVED' or 'Command is DENIED'. It requires the 'command' parameter.

```tsx
import { useHumanInTheLoop } from "@copilotkit/react-core"

export function Page() {
  // ...

  useHumanInTheLoop({
    name: "humanApprovedCommand",
    description: "Ask human for approval to run a command.",
    parameters: [
      {
        name: "command",
        type: "string",
        description: "The command to run",
        required: true,
      },
    ],
    render: ({ args, respond }) => {
      if (!respond) return <></>;
      return (
        <div>
          <pre>{args.command}</pre>
          <button onClick={() => respond(`Command is APPROVED`)}>Approve</button>
          <button onClick={() => respond(`Command is DENIED`)}>Deny</button>
        </div>
      );
    },
  });

  // ...
}
```

--------------------------------

### Generate and Display Chat Suggestions with `useCopilotChatSuggestions` in React

Source: https://docs.copilotkit.ai/ag2/premium/headless-ui

This React snippet demonstrates how to automatically generate chat suggestions using the `useCopilotChatSuggestions` hook. It configures the suggestion generation with specific instructions and a maximum number of suggestions. The generated suggestions are then displayed as buttons, allowing users to click and send them as messages.

```typescript
import { useCopilotChatHeadless_c, useCopilotChatSuggestions } from "@copilotkit/react-core"; 

export const Chat = () => {
  // Specify what suggestions should be generated
  useCopilotChatSuggestions({
    instructions:
      "Suggest 5 interesting activities for programmers to do on their next vacation",
    maxSuggestions: 5,
  });

  // Grab relevant state from the headless hook
  const { suggestions, generateSuggestions, sendMessage } = useCopilotChatHeadless_c(); 

  // Generate suggestions when the component mounts
  useEffect(() => {
    generateSuggestions(); 
  }, []);

  // ...

  return <div>
    {suggestions.map((suggestion, index) => (
      <button 
        key={index} 
        onClick={() => sendMessage({ 
          id: "123", 
          role: "user", 
          content: suggestion.message
        })}
      >
        {suggestion.title}
      </button>
    ))}
  </div>
};
```

--------------------------------

### Markdown H1 Styling

Source: https://docs.copilotkit.ai/a2a/generative-ui

Applies styling to H1 elements within Markdown content. It uses properties from 'h1Light' to style the main headings.

```javascript
{
  h1: [...Object.keys(h1Light)]
}
```

--------------------------------

### Other CopilotKit Hooks

Source: https://docs.copilotkit.ai/reference/hooks/useHumanInTheLoop

Brief descriptions of other useful hooks provided by CopilotKit.

```APIDOC
## Other CopilotKit Hooks

### `useRenderToolCall`
- **Description**: Enables rendering of backend tool calls in the frontend.

### `useCopilotReadable`
- **Description**: Allows you to provide knowledge to your copilot (e.g., application state).
```

--------------------------------

### Enable CopilotKit Premium Features with License Key

Source: https://docs.copilotkit.ai/agno/premium/inspector

To enable premium features like the Inspector, you must provide a valid `publicLicenseKey` to the `<CopilotKit />` component. This key can be obtained from Copilot Cloud. Ensure the environment variable is correctly set.

```jsx
<CopilotKit publicLicenseKey={process.env.NEXT_PUBLIC_COPILITKIT_LICENSE_KEY}>
  {children}
</CopilotKit>
```

--------------------------------

### Use CopilotAction Hook for Frontend Tool Rendering and Handling (React)

Source: https://docs.copilotkit.ai/langgraph/custom-look-and-feel/headless-ui

Demonstrates how to use the `useCopilotAction` hook in React to define a tool that can be rendered and handled on the frontend. It specifies the handler function, the name of the action, and a custom render function that displays the action's result, arguments, and status. This is useful for creating custom UI elements based on tool outputs.

```tsx
import { useCopilotAction } from "@copilotkit/react-core";

export const Chat = () => {
  // ...

  // Define an action that will show a custom component
  useCopilotAction({
    name: "showCustomComponent",
    // Handle the tool on the frontend
    handler: () => {
      return "Foo, Bar, Baz";
    },
    // Render a custom component for the underlying data
    render: ({ result, args, status}) => {
      return <div style={{ 
        backgroundColor: "red", 
        padding: "10px", 
        borderRadius: "5px", 
      }}>
        <p>Custom component</p>
        <p>Result: {result}</p>
        <p>Args: {JSON.stringify(args)}</p>
        <p>Status: {status}</p>
      </div>;
    }
  });

  // ...

  return <div>
    {messages.map((message) => (
      <p key={message.id}>
        {message.role === "user" ? "User: " : "Assistant: "}
        {message.content}
        {/* Render the generative UI if it exists */}
        {message.role === "assistant" && message.generativeUI?.()}
      </p>
    ))}
  </div>
};

```

--------------------------------

### Build Headless Chat Interface with useCopilotChatHeadless_c

Source: https://docs.copilotkit.ai/adk/premium/headless-ui

Implements a basic chat interface using the `useCopilotChatHeadless_c` hook from CopilotKit. This hook provides functionality for managing chat messages, sending new messages, and tracking the loading state of the assistant's response.

```tsx
"use client";
import { useState } from "react";
import { useCopilotChatHeadless_c } from "@copilotkit/react-core"; 

export default function Home() {
  const { messages, sendMessage, isLoading } = useCopilotChatHeadless_c(); 
  const [input, setInput] = useState("");

  const handleSend = () => {
    if (input.trim()) {
      sendMessage({
        id: Date.now().toString(),
        role: "user",
        content: input,
      });
      setInput("");
    }
  };

  return (
    <div>
      <h1>My Headless Chat</h1>
      
      {/* Messages */}
      <div>
        {messages.map((message) => (
          <div key={message.id}>
            <strong>{message.role === "user" ? "You" : "Assistant"}:</strong>
            <p>{message.content}</p>
          </div>
        ))}

        {isLoading && <p>Assistant is typing...</p>}
      </div>

      {/* Input */}
      <div>
        <input 
          type="text" 
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && handleSend()}
          placeholder="Type your message here..."
        />
        <button onClick={handleSend} disabled={isLoading}>
          Send
        </button>
      </div>
    </div>
  );
}
```

--------------------------------

### Initialize CopilotKit CLI for CrewAI Flows (Next.js)

Source: https://docs.copilotkit.ai/crewai-flows/quickstart/crewai

This command initializes CopilotKit in a Next.js application to integrate CrewAI Flows. It requires Node.js and npm/npx. The command sets up the necessary configurations to connect your CrewAI agent.

```bash
npx copilotkit@latest init -m CrewAI --crew-type Flows
```

--------------------------------

### Implement Tool-based HITL with useCopilotAction in React

Source: https://docs.copilotkit.ai/adk/custom-look-and-feel/headless-ui

This snippet demonstrates how to use the `useCopilotAction` hook in React to create a tool-based human-in-the-loop interaction. It allows pausing a tool call, waiting for user input via a form, and then using that input as the tool's result. Dependencies include '@copilotkit/react-core'.

```tsx
import { useCopilotAction, useCopilotChatHeadless_c } from "@copilotkit/react-core";

export const Chat = () => {
  const { messages, sendMessage } = useCopilotChatHeadless_c();

  // Define an action that will wait for the user to enter their name
  useCopilotAction({
    name: "getName",
    renderAndWaitForResponse: ({ respond, args, status}) => {
      if (status === "complete") {
        return <div>
          <p>Name retrieved...</p>
        </div>;
      }

      return <div>
        <input 
          type="text" 
          value={args.name || ""} 
          onChange={(e) => respond?.(e.target.value)} 
          placeholder="Enter your name" 
        />
        {/* Respond with the name */}
        <button onClick={() => respond?.(args.name)}>Submit</button>
      </div>;
    }
  });

  return (
    {messages.map((message) => (
      <p key={message.id}>
        {message.role === "user" ? "User: " : "Assistant: "}
        {message.content}
        {/* This will render the tool-based HITL if it exists */}
        {message.role === "assistant" && message.generativeUI?.()}
      </p>
    ))}
  )
};

```

--------------------------------

### useCopilotAction Hook

Source: https://docs.copilotkit.ai/reference/classes/CopilotRuntime

Explains the useCopilotAction hook, which allows the copilot to take action in the application.

```APIDOC
## useCopilotAction Hook

### Description
The `useCopilotAction` hook allows your copilot to take action in the app.

### Method
Hook

### Endpoint
N/A (Hook)

### Parameters
(Details for this hook's parameters are not provided in the input text.)

### Request Example
```javascript
// Example usage of useCopilotAction hook
// (Specific code not available in input)
```

### Response
(Response details not available in input)
```

--------------------------------

### A2UI Component Configuration (JavaScript)

Source: https://docs.copilotkit.ai/a2a/generative-ui

This snippet demonstrates how to configure A2UI to recognize and render various UI elements such as headings, lists, and links. It maps object keys to corresponding UI component types.

```javascript
const config = {
  // ... other configurations
  elements: {
    h2: [...Object.keys(h2Light)],
    h3: [...Object.keys(h3Light)],
    h4: [],
    h5: [],
    h6: [],
    ul: [...Object.keys(unorderedListLight)],
    ol: [...Object.keys(orderedListLight)],
    li: [...Object.keys(listItemLight)],
    a: [...Object.keys(aLight)],
    strong: [],
    em: [],
  },
};
```
```

--------------------------------

### Integrate Frontend Tool into LlamaIndex Agent (Python)

Source: https://docs.copilotkit.ai/llamaindex/generative-ui/frontend-tools

Sets up a FastAPI application to integrate a LlamaIndex agent with CopilotKit. It defines a Python function `sayHello` that mirrors the frontend tool's functionality and registers it in the `frontend_tools` list when creating the `ag_ui_workflow_router`. This makes the frontend tool accessible to the agent.

```python
from fastapi import FastAPI
from llama_index.llms.openai import OpenAI
from llama_index.protocols.ag_ui.router import get_ag_ui_workflow_router

def sayHello(name: str) -> str:
    """Says hello to the user and takes the name as an argument."""
    return f"Hello, {name}!"

# Initialize the LLM
llm = OpenAI(model="gpt-4o")

# Create the AG-UI workflow router
agentic_chat_router = get_ag_ui_workflow_router(
    llm=llm,
    frontend_tools=[sayHello],
    system_prompt="You are a helpful AI assistant with access to various tools and capabilities.",
)

# Create FastAPI app
app = FastAPI(
    title="LlamaIndex Agent",
    description="A LlamaIndex agent integrated with CopilotKit",
    version="1.0.0"
)

# Include the router
app.include_router(agentic_chat_router)

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy", "agent": "llamaindex"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)
```

--------------------------------

### Multi-Agent Execution with useAgent

Source: https://docs.copilotkit.ai/whats-new/v1-50

Demonstrates how to manage and run multiple agents concurrently using the useAgent hook. This enables complex workflows where different agents collaborate on tasks.

```javascript
import { useAgent } from "@copilotkit/react-core/v2";

const { agent: langgraph } = useAgent({ agentId: "langgraph" });
const { agent: pydantic } = useAgent({ agentId: "pydantic" });

[langgraph, pydantic].forEach((agent) => {
  agent.addMessage({ id: crypto.randomUUID(), role: "user", content: message });
  agent.runAgent();
});
```

--------------------------------

### React CopilotTextarea Basic Usage

Source: https://docs.copilotkit.ai/reference/components/CopilotTextarea

Demonstrates the basic implementation of the CopilotTextarea component in a React application. This component acts as a replacement for the standard textarea, offering AI-powered autocomplete and an inline editor.

```jsx
import { CopilotTextarea } from '@copilotkit/react-textarea';
import "@copilotkit/react-textarea/styles.css";

<CopilotTextarea
  autosuggestionsConfig={{
    textareaPurpose:
     "the body of an email message",
    chatApiConfigs: {},
  }}
/>
```

--------------------------------

### Define a Frontend Tool with `useFrontendTool` Hook

Source: https://docs.copilotkit.ai/adk/generative-ui/frontend-tools

This snippet demonstrates how to create a frontend tool using the `useFrontendTool` hook from CopilotKit's React core. It defines the tool's name, description, parameters, a handler function for execution, and a render function for UI display. The handler returns data including the current URL and provided name, while the render function displays a greeting and the current URL. This tool can be invoked by your ADK agent, with execution happening entirely on the client side.

```typescript
import { useFrontendTool } from "@copilotkit/react-core"

export function Page() {
  // ...

  useFrontendTool({
    name: "sayHello",
    description: "Say hello to the user",
    parameters: [
      {
        name: "name",
        type: "string",
        description: "The name of the user to say hello to",
        required: true,
      },
    ],
    handler({ name }) {
      // Handler returns the result of the tool call
      return { currentURLPath: window.location.href, userName: name };
    },
    render: ({ args }) => {
      // Renders UI based on the data of the tool call
      return (
        <div>
          <h1>Hello, {args.name}!</h1>
          <h1>You're currently on {window.location.href}</h1>
        </div>
      );
    },
  });

  // ...
}
```

--------------------------------

### Enable CopilotKit Premium Features with License Key

Source: https://docs.copilotkit.ai/adk/premium/inspector

To enable premium features like the Inspector, provide your public license key to the CopilotKit component. This is typically done by accessing an environment variable.

```javascript
<CopilotKit publicLicenseKey={process.env.NEXT_PUBLIC_COPILOTKIT_LICENSE_KEY}>
  {children}
</CopilotKit>
```

--------------------------------

### Define and Bind Tool for Weather (TypeScript)

Source: https://docs.copilotkit.ai/langgraph/generative-ui/backend-tools

This TypeScript snippet demonstrates how to define a `get_weather` tool using Langchain.js and bind it to a `ChatOpenAI` model. It uses Zod for schema definition and integrates with LangGraph's agent structure. This is the backend part of enabling an agent to call a specific function.

```typescript
import { ChatOpenAI } from "@langchain/openai";
import { tool } from "@langchain/core/tools";
import { z } from "zod";
import { SystemMessage } from "@langchain/core/messages";

// Assuming AgentState and RunnableConfig are defined elsewhere
// For demonstration purposes, let's define dummy types
interface AgentState {
  messages: SystemMessage[];
}

interface RunnableConfig {}

const get_weather = tool(
  (args: { location: string }) => {
    return `The weather for ${args.location} is 70 degrees.`;
  },
  {
    name: "get_weather",
    description: "Get the weather for a given location.",
    schema: z.object({
      location: z.string().describe("The location to get weather for"),
    }),
  }
);

async function chat_node(state: AgentState, config: RunnableConfig): Promise<any> {
  const model = new ChatOpenAI({ temperature: 0, model: "gpt-4o" });
  const modelWithTools = model.bindTools([get_weather]); 

  const response = await modelWithTools.invoke([
    new SystemMessage("You are a helpful assistant."),
    ...state.messages,
  ], config);

  // ... further processing of the response
  return response;
}

```

--------------------------------

### Render Custom UI with useHumanInTheLoop in React

Source: https://docs.copilotkit.ai/direct-to-llm/guides/generative-ui_gen-ui-type=renderAndWaitForResponse+%28HITL%29

Demonstrates how to use the `useHumanInTheLoop` hook to render a custom React component within the CopilotKit chat UI. This allows for interactive user choices within the chat, facilitating Human-in-the-Loop workflows. The `render` property defines the component to be displayed and how to respond to user actions.

```javascript
"use client" // only necessary if you are using Next.js with the App Router.
import { useHumanInTheLoop } from "@copilotkit/react-core"; 

useHumanInTheLoop({
  name: "handleMeeting",
  description: "Handle a meeting by booking or canceling",
  parameters: [
    {
      name: "meeting",
      type: "string",
      description: "The meeting to handle",
      required: true,
    },
    {
      name: "date",
      type: "string",
      description: "The date of the meeting",
      required: true,
    },
    {
      name: "title",
      type: "string",
      description: "The title of the meeting",
      required: true,
    },
  ],
  render: ({ args, respond, status }) => {
    const { meeting, date, title } = args;
    return (
      <MeetingConfirmationDialog
        meeting={meeting}
        date={date}
        title={title}
        onConfirm={() => respond?.('meeting confirmed')}
        onCancel={() => respond?.('meeting canceled')}
      />
    );
  },
});
```

--------------------------------

### Python: Define and Use a Weather Tool for CopilotKit Agent

Source: https://docs.copilotkit.ai/crewai-flows/generative-ui/tool-based

This Python snippet demonstrates how to define a 'get_weather' tool with its schema and integrate it into a CopilotKit agent's completion call. It specifies the tool's name, description, parameters, and required fields, then uses it within an async function to stream responses.

```python
from crewai.flow.flow import start
from litellm import completion
# ...

WEATHER_TOOL = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get the weather for a given location.",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "The location to get weather for"
                }
            },
            "required": ["location"]
        }
    }
}

# ...

@start
async def chat(self):

    response = await copilotkit_stream(
        completion(
            model="openai/gpt-4o",
            messages=[
                {"role": "system", "content": prompt},
                *self.state.get("messages", [])
            ],
            tools=[WEATHER_TOOL],
            stream=True
        )
    )

    # ...

```

--------------------------------

### Simulate Agent State Updates in Python and TypeScript

Source: https://docs.copilotkit.ai/langgraph/generative-ui/agentic

This snippet demonstrates how to simulate state updates within an agent. It initializes a 'searches' list in the agent's state, emits the initial state, simulates progress by updating the 'done' status of each search item with delays, and emits state updates during the simulation. Finally, it generates a response using a language model. Dependencies include langchain-core, langchain-openai, and copilotkit.

```python
import asyncio
from typing import TypedDict
from langchain_core.runnables import RunnableConfig
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage
from copilotkit import CopilotKitState
from copilotkit.langgraph import copilotkit_emit_state 

class Searches(TypedDict):
    query: str
    done: bool

class AgentState(CopilotKitState):
    searches: list[Searches] = []

async def chat_node(state: AgentState, config: RunnableConfig):
    state["searches"] = [
        {"query": "Initial research", "done": False},
        {"query": "Retrieving sources", "done": False},
        {"query": "Forming an answer", "done": False},
    ]

    # We can call copilotkit_emit_state to emit updated state
    # before a node finishes
    await copilotkit_emit_state(config, state)

    # Simulate state updates
    for search in state["searches"]:
        await asyncio.sleep(1)
        search["done"] = True

        # We can also emit updates in a loop to simulate progress
        await copilotkit_emit_state(config, state)

    # Run the model to generate a response
    response = await ChatOpenAI(model="gpt-4o").ainvoke([
        SystemMessage(content="You are a helpful assistant."),
        *state["messages"],
    ], config)

```

```typescript
import { RunnableConfig } from "@langchain/core/runnables";
import { ChatOpenAI } from "@langchain/openai";
import { Annotation } from "@langchain/langgraph";
import { SystemMessage } from "@langchain/core/messages";
import { copilotkitEmitState, CopilotKitStateAnnotation } from "@copilotkit/sdk-js/langgraph";

type Search = {
  query: string;
  done: boolean;
}

export const AgentStateAnnotation = Annotation.Root({
  searches: Annotation<Search[]>,
  ...CopilotKitStateAnnotation.spec,
});

async function chat_node(state: AgentState, config: RunnableConfig) {
  state.searches = [
    { query: "Initial research", done: false },
    { query: "Retrieving sources", done: false },
    { query: "Forming an answer", done: false },
  ];

  // We can call copilotkit_emit_state to emit updated state
  // before a node finishes
  await copilotkitEmitState(config, state);

  // Simulate state updates
  for (const search of state.searches) {
    await new Promise(resolve => setTimeout(resolve, 1000));
    search.done = true;

    // We can also emit updates in a loop to simulate progress
    await copilotkitEmitState(config, state);
  }

  const response = await new ChatOpenAI({ model: "gpt-4o" }).invoke([
    new SystemMessage({ content: "You are a helpful assistant."}),
    ...state.messages,
  ], config);
}

```

--------------------------------

### Import CopilotKit Stylesheet

Source: https://docs.copilotkit.ai/reference/components/chat/CopilotChat

Illustrates how to import the default CopilotKit stylesheet to apply basic styling to CopilotKit components. This import should be done at the root of your React application.

```jsx
import "@copilotkit/react-ui/styles.css"; 

export function YourRootComponent() {
  return (
    <CopilotKit>
      ...
    </CopilotKit>
  );
}
```

--------------------------------

### Add Human-in-the-Loop Tool to Frontend (React)

Source: https://docs.copilotkit.ai/mastra/human-in-the-loop

This code snippet demonstrates how to add a human-in-the-loop tool to a React frontend using CopilotKit. It defines a tool named 'offerOptions' that presents the user with two choices and waits for their selection before proceeding. The `useHumanInTheLoop` hook handles the tool's parameters and rendering logic, utilizing the `respond` function to send the user's choice back to the agent.

```tsx
import { useHumanInTheLoop } from "@copilotkit/react-core"

function YourMainContent() {
  // ...

  useHumanInTheLoop({
    name: "offerOptions",
    description: "Give the user a choice between two options and have them select one.",
    parameters: [
      {
        name: "option_1",
        type: "string",
        description: "The first option",
        required: true,
      },
      {
        name: "option_2",
        type: "string",
        description: "The second option",
        required: true,
      },
    ],
    render: ({ args, respond }) => {
      if (!respond) return <></>;
      return (
        <div>
          <button onClick={() => respond(`${args.option_1} was selected`)}>{args.option_1}</button>
          <button onClick={() => respond(`${args.option_2} was selected`)}>{args.option_2}</button>
        </div>
      );
    },
  });

  // ...
}
```

--------------------------------

### CopilotChatSuggestions with Dependency Management in React

Source: https://docs.copilotkit.ai/reference/hooks/useCopilotChatSuggestions

Illustrates how to use useCopilotChatSuggestions with explicit dependency management. The hook re-generates suggestions when the specified dependencies (e.g., appState) change, ensuring suggestions are always relevant.

```jsx
import { useCopilotChatSuggestions } from "@copilotkit/react-ui";

export function MyComponent({
  appState
}) {
  useCopilotChatSuggestions(
    {
      instructions: "Suggest the most relevant next actions.",
    },
    [appState],
  );
}
```

--------------------------------

### Import CopilotKit Stylesheet

Source: https://docs.copilotkit.ai/reference/components/CopilotTextarea

Shows how to import the global stylesheet for CopilotKit components at the root of a React application. This is necessary for the default styling of components like CopilotTextarea.

```jsx
import "@copilotkit/react-textarea/styles.css"; 
 
export function YourRootComponent() {
  return (
    <CopilotKit>
      ...
    </CopilotKit>
  );
}
```

--------------------------------

### Common Observability Patterns: Chat Event Tracking

Source: https://docs.copilotkit.ai/direct-to-llm/guides/premium/observability

Illustrates common patterns for tracking chat events using CopilotKit's observability hooks, such as message sending, chat expansion, and feedback.

```APIDOC
## Common Observability Patterns: Chat Event Tracking

### Description
Examples of how to use observability hooks for tracking common chat events like message sending, chat expansion, and user feedback.

### Method
N/A (Component Configuration)

### Endpoint
N/A (Component Configuration)

### Parameters
N/A

### Request Example
```jsx
<CopilotChat
  observabilityHooks={{
    onMessageSent: (message) => {
      // Track message analytics
      analytics.track("chat_message_sent", {
        messageLength: message.length,
        timestamp: Date.now(),
        userId: getCurrentUserId(),
      });
    },
    onChatExpanded: () => {
      // Track user engagement
      analytics.track("chat_expanded", {
        timestamp: Date.now(),
        userId: getCurrentUserId(),
      });
    },
    onFeedbackGiven: (messageId, type) => {
      // Track feedback for AI improvement
      analytics.track("chat_feedback", {
        messageId,
        feedbackType: type,
        timestamp: Date.now(),
      });
    },
  }}
/>
```

### Response
N/A

#### Success Response (N/A)

#### Response Example
N/A
```

--------------------------------

### Append Instructions to AI Prompt with CopilotKit (React)

Source: https://docs.copilotkit.ai/direct-to-llm/guides/custom-ai-assistant-behavior

Demonstrates how to use the `useCopilotAdditionalInstructions` hook in React to append custom instructions to the AI's prompt. This allows for dynamic modification of the AI's behavior based on application state. It requires `@copilotkit/react-core` and `@copilotkit/react-ui`.

```javascript
import { CopilotKit, useCopilotAdditionalInstructions } from "@copilotkit/react-core";
import { CopilotPopup } from "@copilotkit/react-ui"

function Chat() {
  useCopilotAdditionalInstructions({
    instructions: "Do not answer questions about the weather.",
  });
  return <CopilotPopup />
}

export function Home() {
  return (
    <CopilotKit>
      <Chat />
    </CopilotKit>
  )
}
```

```javascript
import { useState } from "react";
import { useCopilotAdditionalInstructions } from "@copilotkit/react-core";

function Chat() {
  const [showWeather, setShowWeather] = useState(false);

  useCopilotAdditionalInstructions({
    instructions: "Do not answer questions about the weather.",
    available: showWeather ? "enabled" : "disabled"
  }, showWeather);
}
```

--------------------------------

### Generate Chat Suggestions with useCopilotChatSuggestions in React

Source: https://docs.copilotkit.ai/adk/premium/headless-ui

This React component snippet utilizes `useCopilotChatSuggestions` to automatically generate chat suggestions based on provided instructions and a maximum number of suggestions. It then uses `useCopilotChatHeadless_c` to retrieve these suggestions and a function to send them as user messages. Suggestions are generated on component mount.

```typescript
import { useCopilotChatHeadless_c, useCopilotChatSuggestions } from "@copilotkit/react-core"; 

export const Chat = () => {
  // Specify what suggestions should be generated
  useCopilotChatSuggestions({
    instructions:
      "Suggest 5 interesting activities for programmers to do on their next vacation",
    maxSuggestions: 5,
  });

  // Grab relevant state from the headless hook
  const { suggestions, generateSuggestions, sendMessage } = useCopilotChatHeadless_c(); 

  // Generate suggestions when the component mounts
  useEffect(() => {
    generateSuggestions(); 
  }, []);

  // ...

  return <div>
    {suggestions.map((suggestion, index) => (
      <button 
        key={index} 
        onClick={() => sendMessage({
          id: "123", 
          role: "user", 
          content: suggestion.message
        })}
      >
        {suggestion.title}
      </button>
    ))}
  </div>
};
```

--------------------------------

### Configure LlamaIndex Agent with FastAPI (Python)

Source: https://docs.copilotkit.ai/llamaindex/shared-state/workflow-execution

Sets up a LlamaIndex agent using FastAPI and the AG-UI workflow router. It configures the LLM, defines backend tools (`answerQuestion`, `addResource`), specifies the initial state, and includes a health check endpoint. This code integrates the agent with CopilotKit.

```python
# Initialize the LLM
llm = OpenAI(model="gpt-4o")

# Create the AG-UI workflow router
agentic_chat_router = get_ag_ui_workflow_router(
    llm=llm,
    system_prompt="""
    You are a helpful assistant. When the user asks a question:
    1. Think through your answer
    2. Optionally use addResource to track any sources you reference
    3. Use answerQuestion to provide your final answer - this stores it in state for the user to see
    
    Always use the answerQuestion tool to provide your response so it appears in the UI.
    """,
    backend_tools=[answerQuestion, addResource],
    initial_state={
        "question": "",       # Input: received from frontend
        "answer": "",         # Output: sent to frontend
        "resources": []       # Internal: tracking resources
    },
)

# Create FastAPI app
app = FastAPI(
    title="LlamaIndex Agent",
    description="A LlamaIndex agent integrated with CopilotKit",
    version="1.0.0"
)

# Include the router
app.include_router(agentic_chat_router)

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy", "agent": "llamaindex"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)
```

--------------------------------

### Basic CopilotSidebar Usage (React)

Source: https://docs.copilotkit.ai/reference/components/chat/CopilotSidebar

Demonstrates the basic implementation of the CopilotSidebar component within a React application. It includes importing the component and its styles, and setting basic labels.

```jsx
import { CopilotSidebar } from "@copilotkit/react-ui";
import "@copilotkit/react-ui/styles.css";
 
<CopilotSidebar
  labels={{
    title: "Your Assistant",
    initial: "Hi! 👋 How can I assist you today?",
  }}>
  <YourApp/>
</CopilotSidebar>
```

--------------------------------

### Python: Define Agent with Frontend Tool for LlamaIndex

Source: https://docs.copilotkit.ai/llamaindex/frontend-actions

This Python code defines a FastAPI application that integrates LlamaIndex with CopilotKit. It includes a `sayHello` function as a frontend tool, which the agent can invoke. The agent is configured with an OpenAI LLM and the specified frontend tools.

```python
from fastapi import FastAPI
from llama_index.llms.openai import OpenAI
from llama_index.protocols.ag_ui.router import get_ag_ui_workflow_router

def sayHello(name: str) -> str:
    """Says hello to the user and takes the name as an argument."""
    return f"Hello, {name}!"

# Initialize the LLM
llm = OpenAI(model="gpt-4o")

# Create the AG-UI workflow router
agentic_chat_router = get_ag_ui_workflow_router(
    llm=llm,
    frontend_tools=[sayHello],
    system_prompt="You are a helpful AI assistant with access to various tools and capabilities.",
)

# Create FastAPI app
app = FastAPI(
    title="LlamaIndex Agent",
    description="A LlamaIndex agent integrated with CopilotKit",
    version="1.0.0"
)

# Include the router
app.include_router(agentic_chat_router)

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy", "agent": "llamaindex"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)

```

--------------------------------

### Agent Implementation: Inheriting from CopilotKitState

Source: https://docs.copilotkit.ai/ag2/frontend-actions

Demonstrates how to modify an agent's state definition in Python to include CopilotKit's frontend tools. By inheriting from `CopilotKitState`, the agent's state gains a `copilotkit` property, allowing access to defined frontend tools.

```python
# your code goes here...
```

--------------------------------

### Re-run CopilotKit Agent with State Hint (TypeScript)

Source: https://docs.copilotkit.ai/adk/shared-state/in-app-agent-write

Demonstrates how to re-run a CopilotKit agent with a hint, providing context about state changes. This uses the `useCoAgent` hook to manage agent state and trigger re-runs. The hint is generated using a callback function that receives the previous and current states.

```typescript
import { useCoAgent } from "@copilotkit/react-core";
import { TextMessage, MessageRole } from "@copilotkit/runtime-client-gql";  

// Define your agent state interface
interface AgentState {
  language: string;
}

function YourMainContent() {
  const { state, setState, run } = useCoAgent<AgentState>({
    name: "my_agent", // MUST match the agent name in CopilotRuntime
    initialState: { language: "english" }  // optionally provide an initial state
  });

  // setup to be called when some event in the app occurs
  const toggleLanguage = () => {
    const newLanguage = state.language === "english" ? "spanish" : "english";
    setState({ language: newLanguage });

    // re-run the agent and provide a hint about what's changed
    run((
      { previousState, currentState }:
        {
          previousState: AgentState;
          currentState: AgentState;
        }
    ) => {
      return new TextMessage({
        role: MessageRole.User,
        content: `the language has been updated to ${currentState.language}`,
      });
    });
  };

  return (
    // Your component JSX
    <div>
      <p>Current language: {state.language}</p>
      <button onClick={toggleLanguage}>Toggle Language</button>
    </div>
  );
}

```

--------------------------------

### Define a Frontend Tool with `useFrontendTool` in React

Source: https://docs.copilotkit.ai/adk/frontend-actions

This snippet demonstrates how to define a frontend tool using the `useFrontendTool` hook from `@copilotkit/react-core`. The tool `sayHello` takes a `name` parameter and displays an alert. Frontend tools defined this way are automatically accessible to your ADK agent.

```typescript
import { useFrontendTool } from "@copilotkit/react-core"

export function Page() {
  // ...

  useFrontendTool({
    name: "sayHello",
    description: "Say hello to the user",
    parameters: [
      {
        name: "name",
        type: "string",
        description: "The name of the user to say hello to",
        required: true,
      },
    ],
    handler: async ({ name }) => {
      alert(`Hello, ${name}!`);
    },
  });

  // ...
}
```

--------------------------------

### Define and Render Custom Copilot Actions with useCopilotAction

Source: https://docs.copilotkit.ai/adk/custom-look-and-feel/headless-ui

Demonstrates how to use the `useCopilotAction` hook in React to define a custom action that can be called by CopilotKit. It includes handling the action's logic in the `handler` and rendering a custom UI in the `render` function based on the action's result, arguments, and status. This is useful for integrating custom frontend components triggered by AI.

```typescript
import { useCopilotAction } from "@copilotkit/react-core";

export const Chat = () => {
  // ...

  // Define an action that will show a custom component
  useCopilotAction({
    name: "showCustomComponent",
    // Handle the tool on the frontend
    handler: () => {
      return "Foo, Bar, Baz";
    },
    // Render a custom component for the underlying data
    render: ({ result, args, status}) => {
      return <div style={{
        backgroundColor: "red",
        padding: "10px",
        borderRadius: "5px",
      }}>
        <p>Custom component</p>
        <p>Result: {result}</p>
        <p>Args: {JSON.stringify(args)}</p>
        <p>Status: {status}</p>
      </div>;
    }
  });

  // ...

  return <div>
    {messages.map((message) => (
      <p key={message.id}>
        {message.role === "user" ? "User: " : "Assistant: "}
        {message.content}
        {/* Render the generative UI if it exists */}
        {message.role === "assistant" && message.generativeUI?.()}
      </p>
    ))}
  </div>
};

```

--------------------------------

### Import CopilotKit UI Styles (TypeScript)

Source: https://docs.copilotkit.ai/ag2/custom-look-and-feel/built-in-ui-components

Import the default stylesheet for CopilotKit React UI components in your root layout file (e.g., `layout.tsx`). This ensures all prebuilt components have the correct styling applied.

```typescript
import "@copilotkit/react-ui/styles.css";
```

--------------------------------

### Clone Agent Instance

Source: https://docs.copilotkit.ai/reference/hooks/useAgent

Illustrates the `clone` method, which creates a deep copy of the agent instance. This includes cloning the agent's messages, state, and configuration, ensuring a completely independent copy.

```javascript
const clonedAgent = agent.clone();
```

--------------------------------

### Environment Variable for Self-Hosted License Key

Source: https://docs.copilotkit.ai/troubleshooting/observability-connectors

This snippet shows the environment variable for obtaining a public license key when self-hosting CopilotKit. This key is required for activating the self-hosted instance and should be configured in your project's environment settings.

```env
NEXT_PUBLIC_COPILOTKIT_LICENSE_KEY=ck_pub_your_key_here
```

--------------------------------

### Implement Chat Observability Hooks in React

Source: https://docs.copilotkit.ai/adk/premium/observability

This snippet demonstrates how to set up observability hooks for chat events within a React application using CopilotKit. It includes handlers for message sending, chat expansion/minimization, and feedback submission. These events can be logged and sent to an analytics service. Requires `@copilotkit/react-ui` and `@copilotkit/react-core`.

```javascript
import { CopilotChat } from "@copilotkit/react-ui";
import { CopilotKit } from "@copilotkit/react-core";

export default function App() {
  return (
    <CopilotKit
      publicApiKey="ck_pub_your_key" // - Use publicApiKey for Copilot Cloud
      // OR
      publicLicenseKey="ck_pub_your_key" // - Use publicLicenseKey for self-hosted
    >
      <CopilotChat
        observabilityHooks={{
          onMessageSent: (message) => {
            console.log("Message sent:", message);
            analytics.track("chat_message_sent", { message });
          },
          onChatExpanded: () => {
            console.log("Chat opened");
            analytics.track("chat_expanded");
          },
          onChatMinimized: () => {
            console.log("Chat closed");
            analytics.track("chat_minimized");
          },
          onFeedbackGiven: (messageId, type) => {
            console.log("Feedback:", type, messageId);
            analytics.track("chat_feedback", { messageId, type });
          },
        }} 
      />
    </CopilotKit>
  );
}
```

--------------------------------

### Implement CopilotChat Observability Hooks (JavaScript)

Source: https://docs.copilotkit.ai/adk/premium/observability

This snippet demonstrates how to implement various observability hooks within the CopilotChat component. It logs events to the console and tracks them using a hypothetical `analytics` object. Requires a `publicLicenseKey` or `publicAPIkey` for functionality.

```javascript
import { CopilotChat } from "@copilotkit/react-ui";

<CopilotChat
  observabilityHooks={{
    onMessageSent: (message) => {
      console.log("Message sent:", message);
      // Track message analytics
      analytics.track("chat_message_sent", { message });
    },
    onChatExpanded: () => {
      console.log("Chat opened");
      // Track engagement
      analytics.track("chat_expanded");
    },
    onChatMinimized: () => {
      console.log("Chat closed");
      // Track user behavior
      analytics.track("chat_minimized");
    },
    onMessageRegenerated: (messageId) => {
      console.log("Message regenerated:", messageId);
      // Track regeneration requests
      analytics.track("chat_message_regenerated", { messageId });
    },
    onMessageCopied: (content) => {
      console.log("Message copied:", content);
      // Track content sharing
      analytics.track("chat_message_copied", { contentLength: content.length });
    },
    onFeedbackGiven: (messageId, type) => {
      console.log("Feedback given:", messageId, type);
      // Track user feedback
      analytics.track("chat_feedback_given", { messageId, type });
    },
    onChatStarted: () => {
      console.log("Chat generation started");
      // Track when AI starts responding
      analytics.track("chat_generation_started");
    },
    onChatStopped: () => {
      console.log("Chat generation stopped");
      // Track when AI stops responding
      analytics.track("chat_generation_stopped");
    },
    onError: (errorEvent) => {
      console.log("Error occurred", errorEvent);
      // Log error
      analytics.track("error_event", errorEvent);
    },
  }}
/>;
```

--------------------------------

### Generative UI with Custom Components (Conceptual)

Source: https://docs.copilotkit.ai/a2a/generative-ui/declarative-a2ui

This section describes the concept of using Generative UI to render agent behavior with custom UI components. It implies a system where agent logic can dynamically create and manage UI elements tailored to specific interactions.

```markdown
### Generative UI
Render your agent's behavior with custom UI components.

```

--------------------------------

### Implement Tool-based HITL with useCopilotAction in React

Source: https://docs.copilotkit.ai/adk/premium/headless-ui

This snippet demonstrates how to implement tool-based Human-in-the-loop (HITL) using the `useCopilotAction` hook in React. It allows pausing a tool call to wait for user input, which then becomes the result of the tool call. This is useful for scenarios requiring human validation or data input during AI-driven processes. The hook handles rendering UI elements and managing the interaction flow.

```tsx
import { useCopilotAction, useCopilotChatHeadless_c } from "@copilotkit/react-core";

export const Chat = () => {
  const { messages, sendMessage } = useCopilotChatHeadless_c();

  // Define an action that will wait for the user to enter their name
  useCopilotAction({
    name: "getName",
    renderAndWaitForResponse: ({ respond, args, status}) => {
      if (status === "complete") {
        return <div>
          <p>Name retrieved...</p>
        </div>;
      }

      return <div>
        <input 
          type="text" 
          value={args.name || ""} 
          onChange={(e) => respond?.(e.target.value)} 
          placeholder="Enter your name" 
        />
        {/* Respond with the name */}
        <button onClick={() => respond?.(args.name)}>Submit</button>
      </div>;
    }
  });

  return (
    {messages.map((message) => (
      <p key={message.id}>
        {message.role === "user" ? "User: " : "Assistant: "}
        {message.content}
        {/* This will render the tool-based HITL if it exists */}
        {message.role === "assistant" && message.generativeUI?.()}
      </p>
    ))}
  )
};
```

--------------------------------

### Set Frontend Properties for Dynamic Configuration

Source: https://docs.copilotkit.ai/direct-to-llm/guides/backend-actions/remote-backend-endpoint

This snippet shows how to set properties on the frontend using the CopilotKit component. These properties can then be accessed in the backend to dynamically configure agents or actions. It's a prerequisite for backend dynamic configuration.

```jsx
<CopilotKit properties={{someProperty: "xyz">
   <YourApp />
</CopilotKit>
```

--------------------------------

### Set Environment Variables for CopilotKit Keys

Source: https://docs.copilotkit.ai/adk/premium/observability

Configure your environment variables to securely store your CopilotKit license or API key. This is crucial for authenticating your application with CopilotKit services and enabling premium features like observability.

```bash
NEXT_PUBLIC_COPILOTKIT_LICENSE_KEY=ck_pub_your_key_here
# OR
NEXT_PUBLIC_COPILOTKIT_API_KEY=ck_pub_your_key_here
```

--------------------------------

### HTML Element Styling (Light Theme)

Source: https://docs.copilotkit.ai/a2a/generative-ui

Provides base styling for common HTML elements like anchors, buttons, headings, and paragraphs, presumably for a 'light' theme. These styles define default appearance and layout.

```javascript
{
  a: aLight,
  audio,
  body: bodyLight,
  button: buttonLight,
  h1: h1Light,
  h2: h2Light,
  h3: h3Light,
  iframe,
  input: inputLight,
  p: pLight,
  pre: preLight,
  textarea: textareaLight,
  video
}
```

--------------------------------

### CopilotKit AI Chat Properties

Source: https://docs.copilotkit.ai/reference/components/chat/CopilotPopup

Configuration options for the CopilotKit AI chat interface.

```APIDOC
## CopilotKit AI Chat Configuration Properties

### Description
These properties allow for extensive customization of the CopilotKit AI chat interface, affecting its behavior, appearance, and integration with your application.

### Properties

#### `instructions` (string)
- **Description**: Custom instructions to be added to the system message. Use this property to provide additional context or guidance to the language model, influencing its responses. These instructions can include specific directions, preferences, or criteria that the model should consider when generating its output, thereby tailoring the conversation more precisely to the user's needs or the application's requirements.

#### `suggestions` (ChatSuggestions)
- **Description**: Controls the behavior of suggestions in the chat interface.
  - `auto` (default): Suggestions are generated automatically when the chat is first opened, after each message exchange, and uses configuration from `useCopilotChatSuggestions` hooks.
  - `manual`: Suggestions are controlled programmatically. Use `setSuggestions()` to set custom suggestions, `generateSuggestions()` to trigger AI generation, and access via `useCopilotChat` hook.
  - `SuggestionItem[]`: A static suggestions array that always shows the same suggestions without AI generation.

#### `onInProgress` (inProgress: boolean) => void
- **Description**: A callback that gets called when the in progress state changes.

#### `onSubmitMessage` (message: string) => void | Promise<void>
- **Description**: A callback that gets called when a new message is submitted.

#### `onStopGeneration` (() => void)
- **Description**: A custom stop generation function.

#### `onReloadMessages` (() => void)
- **Description**: A custom reload messages function.

#### `onRegenerate` (messageId: string) => void
- **Description**: A callback function to regenerate the assistant's response.

#### `onCopy` (message: string) => void
- **Description**: A callback function when the message is copied.

#### `onThumbsUp` (message: Message) => void
- **Description**: A callback function for thumbs up feedback.

#### `onThumbsDown` (message: Message) => void
- **Description**: A callback function for thumbs down feedback.

#### `markdownTagRenderers` (ComponentsMap)
- **Description**: A map of markdown components to render in the assistant's message. Useful for rendering custom elements like reference tags.

#### `icons` (CopilotChatIcons)
- **Description**: Allows setting custom icons for the chat window.

#### `labels` (CopilotChatLabels)
- **Description**: Allows setting custom labels for the chat window.

#### `imageUploadsEnabled` (boolean)
- **Description**: Enables the image upload button. Note: Image inputs are only supported on some models.

#### `inputFileAccept` (string)
- **Description**: The 'accept' attribute for the file input used for image uploads. Defaults to "image".

#### `makeSystemMessage` (SystemMessageFunction)
- **Description**: A function that takes in context string and instructions and returns the system message to include in the chat request. Use this to completely override the system message when providing instructions is not enough.

#### `disableSystemMessage` (boolean)
- **Description**: Disables the inclusion of CopilotKit’s default system message. When true, no system message is sent, suppressing any custom message from `makeSystemMessage`.

#### `AssistantMessage` (React.ComponentType<AssistantMessageProps>)
- **Description**: A custom assistant message component to use instead of the default.

#### `UserMessage` (React.ComponentType<UserMessageProps>)
- **Description**: A custom user message component to use instead of the default.

#### `ErrorMessage` (React.ComponentType<ErrorMessageProps>)
- **Description**: A custom error message component to use instead of the default.

#### `Messages` (React.ComponentType<MessagesProps>)
- **Description**: A custom Messages component to use instead of the default.

#### `RenderMessage` (React.ComponentType<RenderMessageProps>)
- **Description**: A custom RenderMessage component to use instead of the default. **Warning**: This is a break-glass solution for custom message rendering. You are most likely looking to swap out the `AssistantMessage` and `UserMessage` components instead.

#### `RenderSuggestionsList` (React.ComponentType<RenderSuggestionsListProps>)
- **Description**: A custom suggestions list component to use instead of the default.

#### `Input` (React.ComponentType<InputProps>)
- **Description**: A custom Input component to use instead of the default.

#### `ImageRenderer` (React.ComponentType<ImageRendererProps>)
- **Description**: A custom image rendering component to use instead of the default.

#### `className` (string)
- **Description**: A class name to apply to the root element.

#### `children` (React.ReactNode)
- **Description**: Children to render within the chat component.

#### `hideStopButton` (boolean)
- **Description**: Hides the stop generation button.

#### `observabilityHooks` (CopilotObservabilityHooks)
- **Description**: Event hooks for CopilotKit chat events. These hooks only work when `publicApiKey` is provided.

#### `renderError` ((error: { message: string; operation?: string; timestamp: number; onDismiss: () => void; onRetry?: () => void; }) => React.ReactNode)
- **Description**: Custom error renderer for chat-specific errors. When provided, errors will be displayed inline within the chat interface.

#### `onError` (CopilotErrorHandler)
- **Description**: Optional handler for comprehensive debugging and observability.

#### `defaultOpen` (boolean)
- **Description**: Default: `false`. Whether the chat window should be open by default.

#### `clickOutsideToClose` (boolean)
- **Description**: Default: `true`. Whether the chat window should close when the user clicks outside of it.

#### `hitEscapeToClose` (boolean)
- **Description**: Default: `true`. Whether the chat window should close when the user hits the Escape key.

#### `shortcut` (string)
- **Description**: Default: `'/'`. The shortcut key to open the chat window. Uses Command-[shortcut] on a Mac and Ctrl-[shortcut] on Windows.

#### `onSetOpen` ((open: boolean) => void)
- **Description**: Callback function when the open state of the chat window changes.
```

--------------------------------

### Build a Complete CopilotKit Agent Dashboard (React/TypeScript)

Source: https://docs.copilotkit.ai/langgraph/use-agent-hook

Constructs a comprehensive, interactive agent dashboard using CopilotKit hooks and components. It displays agent status, thread information, message count, state, and conversation history.

```typescript
"use client";

import { useAgent } from "@copilotkit/react-core/v2";

export default function AgentDashboard() {
  const { agent } = useAgent();

  return (
    <div className="p-8 max-w-4xl mx-auto space-y-6">
      {/* Status */}
      <div className="p-6 bg-white rounded-lg shadow">
        <h2 className="text-xl font-bold mb-4">Agent Status</h2>
        <div className="space-y-2">
          <div className="flex items-center gap-2">
            <div className={`w-3 h-3 rounded-full ${ 
              agent.isRunning ? "bg-yellow-500 animate-pulse" : "bg-green-500" 
            }`} />
            <span>{agent.isRunning ? "Running" : "Idle"}</span>
          </div>
          <div>Thread: {agent.threadId}</div>
          <div>Messages: {agent.messages.length}</div>
        </div>
      </div>

      {/* State */}
      <div className="p-6 bg-white rounded-lg shadow">
        <h2 className="text-xl font-bold mb-4">Agent State</h2>
        <pre className="bg-gray-50 p-4 rounded text-sm overflow-auto">
          {JSON.stringify(agent.state, null, 2)}
        </pre>
      </div>

      {/* Messages */}
      <div className="p-6 bg-white rounded-lg shadow">
        <h2 className="text-xl font-bold mb-4">Conversation</h2>
        <div className="space-y-3">
          {agent.messages.map((msg) => (
            <div
              key={msg.id}
              className={`p-3 rounded-lg ${ 
                msg.role === "user" ? "bg-blue-50 ml-8" : "bg-gray-50 mr-8" 
              }`}
            >
              <div className="font-semibold text-sm mb-1">
                {msg.role === "user" ? "You" : "Agent"}
              </div>
              <div>{msg.content}</div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

```

--------------------------------

### CopilotKit AI Properties Documentation

Source: https://docs.copilotkit.ai/reference/components/chat/CopilotSidebar

Detailed documentation for each property of the CopilotKit AI component.

```APIDOC
## CopilotKit AI Properties

### Properties Overview

This section details the various properties available for configuring the CopilotKit AI component.

### Instructions

`instructions` (string)
* **Description**: Custom instructions to be added to the system message. Use this property to provide additional context or guidance to the language model, influencing its responses. These instructions can include specific directions, preferences, or criteria that the model should consider when generating its output, thereby tailoring the conversation more precisely to the user's needs or the application's requirements.

### Suggestions

`suggestions` (ChatSuggestions)
* **Description**: Controls the behavior of suggestions in the chat interface.
    * `auto` (default): Suggestions are generated automatically when the chat is first opened, after each message exchange completes, and uses configuration from `useCopilotChatSuggestions` hooks.
    * `manual`: Suggestions are controlled programmatically. Use `setSuggestions()` to set custom suggestions, `generateSuggestions()` to trigger AI generation, and access via `useCopilotChat` hook.
    * `SuggestionItem[]`: Static suggestions array. Always shows the same suggestions with no AI generation involved.

### Callbacks

`onInProgress(inProgress: boolean) => void`
* **Description**: A callback that gets called when the in progress state changes.

`onSubmitMessage(message: string) => void | Promise<void>`
* **Description**: A callback that gets called when a new message is submitted.

`onStopGeneration(onStopGeneration)`
* **Description**: A custom stop generation function.

`onReloadMessages(onReloadMessages)`
* **Description**: A custom reload messages function.

`onRegenerate(messageId: string) => void`
* **Description**: A callback function to regenerate the assistant's response.

`onCopy(message: string) => void`
* **Description**: A callback function when the message is copied.

`onThumbsUp(message: Message) => void`
* **Description**: A callback function for thumbs up feedback.

`onThumbsDown(message: Message) => void`
* **Description**: A callback function for thumbs down feedback.

### UI Customization & Rendering

`markdownTagRenderers` (ComponentsMap)
* **Description**: A list of markdown components to render in the assistant message. Useful when you want to render custom elements in the message (e.g., a reference tag element).

`icons` (CopilotChatIcons)
* **Description**: Icons can be used to set custom icons for the chat window.

`labels` (CopilotChatLabels)
* **Description**: Labels can be used to set custom labels for the chat window.

`imageUploadsEnabled` (boolean)
* **Description**: Enable image upload button (image inputs only supported on some models).

`inputFileAccept` (string)
* **Description**: The 'accept' attribute for the file input used for image uploads. Defaults to "image".

`makeSystemMessage` (SystemMessageFunction)
* **Description**: A function that takes in context string and instructions and returns the system message to include in the chat request. Use this to completely override the system message, when providing instructions is not enough.

`disableSystemMessage` (boolean)
* **Description**: Disables inclusion of CopilotKit’s default system message. When true, no system message is sent (this also suppresses any custom message from `makeSystemMessage`).

`AssistantMessage` (React.ComponentType<AssistantMessageProps>)
* **Description**: A custom assistant message component to use instead of the default.

`UserMessage` (React.ComponentType<UserMessageProps>)
* **Description**: A custom user message component to use instead of the default.

`ErrorMessage` (React.ComponentType<ErrorMessageProps>)
* **Description**: A custom error message component to use instead of the default.

`Messages` (React.ComponentType<MessagesProps>)
* **Description**: A custom Messages component to use instead of the default.

`RenderMessage` (React.ComponentType<RenderMessageProps>)
* **Description**: A custom RenderMessage component to use instead of the default. Warning: This is a break-glass solution to allow for custom rendering of messages. You are most likely looking to swap out the AssistantMessage and UserMessage components instead which are also props.

`RenderSuggestionsList` (React.ComponentType<RenderSuggestionsListProps>)
* **Description**: A custom suggestions list component to use instead of the default.

`Input` (React.ComponentType<InputProps>)
* **Description**: A custom Input component to use instead of the default.

`ImageRenderer` (React.ComponentType<ImageRendererProps>)
* **Description**: A custom image rendering component to use instead of the default.

`className` (string)
* **Description**: A class name to apply to the root element.

`children` (React.ReactNode)
* **Description**: Children to render.

`hideStopButton` (boolean)

### Observability

`observabilityHooks` (CopilotObservabilityHooks)
* **Description**: Event hooks for CopilotKit chat events. These hooks only work when `publicApiKey` is provided.

`renderError` (error: { message: string; operation?: string; timestamp: number; onDismiss: () => void; onRetry?: () => void; }) => React.ReactNode
* **Description**: Custom error renderer for chat-specific errors. When provided, errors will be displayed inline within the chat interface.

`onError` (CopilotErrorHandler)
* **Description**: Optional handler for comprehensive debugging and observability.

### Chat Window Behavior

`defaultOpen` (boolean)
* **Description**: Default: `"false"`. Whether the chat window should be open by default.

`clickOutsideToClose` (boolean)
* **Description**: Default: `"true"`. If the chat window should close when the user clicks outside of it.

`hitEscapeToClose` (boolean)
* **Description**: Default: `"true"`. If the chat window should close when the user hits the Escape key.

`shortcut` (string)
* **Description**: Default: `"'/'"`. The shortcut key to open the chat window. Uses Command-[shortcut] on a Mac and Ctrl-[shortcut] on Windows.

`onSetOpen` (open: boolean) => void
* **Description**: Callback when the open state of the chat window is set.
```

--------------------------------

### UI Element Structure (JavaScript)

Source: https://docs.copilotkit.ai/a2a/generative-ui/declarative-a2ui

This JavaScript code snippet defines the structure for UI elements within the CopilotKit AI project, categorizing them by heading levels, lists, links, and other elements. It uses predefined light theme objects to populate these categories.

```javascript
const uiStructure = {
  h2: [...Object.keys(h2Light)],
  h3: [...Object.keys(h3Light)],
  h4: [],
  h5: [],
  h6: [],
  ul: [...Object.keys(unorderedListLight)],
  ol: [...Object.keys(orderedListLight)],
  li: [...Object.keys(listItemLight)],
  a: [...Object.keys(aLight)],
  strong: [],
  em: [],
};

```

--------------------------------

### React: Render Arbitrary Tool Calls with catch-all

Source: https://docs.copilotkit.ai/crewai-crews/generative-ui/tool-based

This code snippet shows how to render arbitrary tool calls using a catch-all action in a React component. It utilizes the `useCopilotAction` hook with the name "*" to capture all tool calls. The render function displays the tool name, arguments, and completion status.

```typescript
import {
  useCopilotAction,
  CatchAllActionRenderProps,
} from "@copilotkit/react-core";

useCopilotAction({
  name: "*",
  followUp: false,
  render: ({ name, args, status, result }: CatchAllActionRenderProps<[]>)
   => {
    return (
      <div className="m-4 p-4 bg-gray-100 rounded shadow">
        <h2 className="text-sm font-medium">Tool: {name}</h2>
        <pre className="mt-2 text-xs overflow-auto">
          {JSON.stringify(args, null, 2)}
        </pre>
        {status === "complete" && (
          <div className="mt-2 text-xs text-green-600">✓ Complete</div>
        )}
      </div>
    );
  },
});
```

--------------------------------

### Configure Frontend Authentication State with CopilotKit

Source: https://docs.copilotkit.ai/direct-to-llm/guides/authenticated-actions

This snippet shows how to configure the authentication state on the frontend using `authConfig_c` within the CopilotKit provider. It defines an `AuthState` interface and a `SignInComponent` to handle user authentication, capturing auth headers, user ID, and metadata for secure propagation.

```javascript
import { CopilotKit } from "@copilotkit/react-core";

interface AuthState {
  status: "authenticated" | "unauthenticated";
  authHeaders: Record<string, string>;
  userId?: string;
  metadata?: Record<string, any>;
}

// YourSignInComponent component
function SignInComponent({
  onSignInComplete,
}: { onSignInComplete: (authState: AuthState) => void }) {
  const handleAuth = async () => {
    // Your auth logic (e.g., OAuth, custom auth)
    const authState = {
      status: "authenticated",
      authHeaders: {
        Authorization: "Bearer your_token",
        // Add any other headers needed by your backend
      },
      userId: "user_123",
      metadata: {
        email: "user@example.com",
        // Any other user context needed by tools
      },
    };

    onAuthComplete(authState);
  };

  return <button onClick={handleAuth}>Authenticate</button>;
}

// Root configuration
export default function App() {
  return (
    <CopilotKit
      publicApiKey={process.env.COPILOTKIT_PUBLIC_API_KEY}
      authConfig_c={{
        SignInComponent,
      }}
    >
      {/* Your app */}
    </CopilotKit>
  );
}
```

--------------------------------

### Programmatically Set Chat Suggestions with useCopilotChatHeadless_c in React

Source: https://docs.copilotkit.ai/adk/premium/headless-ui

This React component snippet shows how to manually set chat suggestions using the `setSuggestions` function from `useCopilotChatHeadless_c`. Suggestions are initially set on component mount and can be updated via a button click. This provides deterministic control over the suggestions displayed to the user.

```typescript
import { useCopilotChatHeadless_c } from "@copilotkit/react-core";

export const Chat = () => {
  // Grab relevant state from the headless hook
  const { suggestions, setSuggestions } = useCopilotChatHeadless_c();

  // Set the suggestions when the component mounts
  useEffect(() => {
    setSuggestions([
      { title: "Suggestion 1", message: "The actual message for suggestion 1" },
      { title: "Suggestion 2", message: "The actual message for suggestion 2" },
    ]);
  }, []);

  // Change the suggestions on function call
  const changeSuggestions = () => {
    setSuggestions([
      { title: "Foo", message: "Bar" },
      { title: "Baz", message: "Bat" },
    ]);
  };

  return (
    <div>
      {/* Change on button click */}
      <button onClick={changeSuggestions}>Change suggestions</button>

      {/* Render */}
      {suggestions.map((suggestion, index) => (
        <button 
          key={index} 
          onClick={() => sendMessage({
            id: "123", 
            role: "user", 
            content: suggestion.message
          })}
        >
          {suggestion.title}
        </button>
      ))}
    </div>
  );
};
```

--------------------------------

### Access Frontend Tools in TypeScript Agent Node

Source: https://docs.copilotkit.ai/langgraph/frontend-actions

Illustrates how to access CopilotKit's frontend tools from a TypeScript LangGraph agent node. It extracts the tools from the agent's state and binds them to a language model, preparing the agent to utilize these client-side capabilities.

```typescript
async function agentNode(state: YourAgentState, config: RunnableConfig): Promise<YourAgentState> {
    // Access the tools from the copilotkit property

    const tools = state.copilotkit?.actions; 
    const model = ChatOpenAI({ model: 'gpt-4o' }).bindTools(tools);

    // ...
}
```

--------------------------------

### CopilotChat Observability Hooks

Source: https://docs.copilotkit.ai/crewai-flows/premium/observability

This section details the available observability hooks for tracking user interactions within the CopilotChat component. These hooks require a valid license key to function.

```APIDOC
## CopilotChat Observability Hooks

Track user interactions, chat behavior and errors with comprehensive observability hooks (requires a `publicLicenseKey` if self-hosted or `publicAPIkey` if using CopilotCloud).

### Available Observability Hooks:
  * `onMessageSent(message)` - User sends a message
  * `onChatExpanded()` - Chat is opened/expanded
  * `onChatMinimized()` - Chat is closed/minimized
  * `onMessageRegenerated(messageId)` - Message is regenerated
  * `onMessageCopied(content)` - Message is copied
  * `onFeedbackGiven(messageId, type)` - Thumbs up/down feedback given
  * `onChatStarted()` - Chat generation starts
  * `onChatStopped()` - Chat generation stops
  * `onError(errorEvent)` - Error events and system monitoring

### Requirements:
  * Requires a `publicLicenseKey` (when self-hosting) or `publicApiKey` from Copilot Cloud
  * Works with `CopilotChat`, `CopilotPopup`, `CopilotSidebar`, and all pre-built components

### Important Note:
Observability hooks will **not trigger** without a valid key. This is a security feature to ensure observability hooks only work in authorized applications.

### Error Event Structure
The `onError` handler receives detailed error events with rich context:

```typescript
interface CopilotErrorEvent {
  type: "error" | "request" | "response" | "agent_state" | "action" | "message" | "performance";
  timestamp: number;
  context: {
    source: "ui" | "runtime" | "agent";
    request?: {
      operation: string;
      method?: string;
      url?: string;
      startTime: number;
    };
    response?: {
      endTime: number;
      latency: number;
    };
    agent?: {
      name: string;
      nodeName?: string;
    };
    messages?: {
      input: any[];
      messageCount: number;
    };
    technical?: {
      environment: string;
      stackTrace?: string;
    };
  };
  error?: any; // Present for error events
}
```

### Common Observability Patterns

#### Chat Event Tracking

```javascript
<CopilotChat
  observabilityHooks={{
    onMessageSent: (message) => {
      // Track message analytics
      analytics.track("chat_message_sent", {
        messageLength: message.length,
        timestamp: Date.now(),
        userId: getCurrentUserId(),
      });
    },
    onChatExpanded: () => {
      // Track user engagement
      analytics.track("chat_expanded", {
        timestamp: Date.now(),
        userId: getCurrentUserId(),
      });
    },
    onFeedbackGiven: (messageId, type) => {
      // Track feedback for AI improvement
      analytics.track("chat_feedback", {
        messageId,
        feedbackType: type,
        timestamp: Date.now(),
      });
    },
  }}
/>
```
```

--------------------------------

### Run FastAPI Server with Poetry

Source: https://docs.copilotkit.ai/direct-to-llm/guides/backend-actions/remote-backend-endpoint

Executes the FastAPI server script using `poetry run`, ensuring all project dependencies are correctly managed.

```shell
poetry run python3 server.py
```

--------------------------------

### Integrate CopilotKit Errors with Sentry

Source: https://docs.copilotkit.ai/adk/premium/observability

This snippet demonstrates integrating CopilotKit's error handling with Sentry. It captures exceptions thrown by CopilotKit, sending relevant error details and context to Sentry for advanced monitoring. Requires a publicApiKey or publicLicenseKey and the Sentry SDK.

```jsx
// Example with Sentry
import * as Sentry from "@sentry/react";

<CopilotKit
  publicApiKey="ck_pub_your_key" // - Use publicApiKey for Copilot Cloud
  // OR
  publicLicenseKey="ck_pub_your_key" // - Use publicLicenseKey for self-hosted
  onError={(errorEvent) => {
    if (errorEvent.type === "error") {
      Sentry.captureException(errorEvent.error, {
        tags: {
          source: errorEvent.context.source,
          operation: errorEvent.context.request?.operation,
        },
        extra: {
          context: errorEvent.context,
          timestamp: errorEvent.timestamp,
        },
      });
    }
  }}
>
  {/* Your app */}
</CopilotKit>
```

--------------------------------

### Image Component Styling

Source: https://docs.copilotkit.ai/a2a/generative-ui

Outlines the styling for the Image component, particularly the 'all' selector which applies to all image types. It ensures images are responsive and fit their containers.

```javascript
{
  all: {
    "border-br-5": true,
    "layout-el-cv": true,
    "layout-w-100": true,
    "layout-h-100": true
  },
  avatar: {},
  header: {},
  icon: {},
  largeFeature: {},
  mediumFeature: {},
  smallFeature: {}
}
```

--------------------------------

### Implement useCopilotAction Hooks for Tool Interaction

Source: https://docs.copilotkit.ai/coagents/tutorials/ai-travel-app/step-6-human-in-the-loop

This JavaScript snippet shows how to use the `useCopilotAction` hook in React to render tool calls and capture user decisions. It defines actions for adding, updating, and deleting trips, specifying parameters and the components to render for user interaction.

```javascript
// ...
import { AddTrips, EditTrips, DeleteTrips } from "@/components/humanInTheLoop"; 
import { useCoAgent, useCoAgentStateRender, useCopilotAction } from "@copilotkit/react-core"; 
// ...

export const TripsProvider = ({ children }: { children: ReactNode }) => {
  // ...

  useCoAgentStateRender<AgentState>({
    name: "travel",
    render: ({ state }) => {
      return <SearchProgress progress={state.search_progress} />
    },
  });

  useCopilotAction({
    name: "add_trips",
    description: "Add some trips",
    parameters: [
      {
        name: "trips",
        type: "object[]",
        description: "The trips to add",
        required: true,
      },
    ],
    renderAndWait: AddTrips,
  });

  useCopilotAction({
    name: "update_trips",
    description: "Update some trips",
    parameters: [
      {
        name: "trips",
        type: "object[]",
        description: "The trips to update",
        required: true,
      },
    ],
    renderAndWait: EditTrips,
  });

  useCopilotAction({
    name: "delete_trips",
    description: "Delete some trips",
    parameters: [
      {
        name: "trip_ids",
        type: "string[]",
        description: "The ids of the trips to delete",
        required: true,
      },
    ],
    renderAndWait: (props) => DeleteTrips({ ...props, trips: state.trips }),
  });

  // ...
}
```

--------------------------------

### Define a Simple Copilot Action with useCopilotAction (React)

Source: https://docs.copilotkit.ai/reference/hooks/useCopilotAction

This snippet demonstrates the basic usage of the `useCopilotAction` hook in React. It sets up an action named 'sayHello' that takes a 'name' parameter and triggers a JavaScript alert. The hook handles parameter definition, description, and the execution logic via a handler function, providing type safety.

```javascript
useCopilotAction({
  name: "sayHello",
  description: "Say hello to someone.",
  parameters: [
    {
      name: "name",
      type: "string",
      description: "name of the person to say greet",
    },
  ],
  handler: async ({ name }) => {
    alert(`Hello, ${name}!`);
  },
});
```

--------------------------------

### React CopilotTextarea Advanced Usage

Source: https://docs.copilotkit.ai/reference/components/CopilotTextarea

Illustrates a more advanced usage of the CopilotTextarea component, including state management for the textarea value and detailed autosuggestion configuration. It shows how to control the textarea's value and handle changes.

```jsx
import { useState } from "react";
import { CopilotTextarea } from "@copilotkit/react-textarea";
import "@copilotkit/react-textarea/styles.css";
 
export function ExampleComponent() {
  const [text, setText] = useState("");
 
  return (
    <CopilotTextarea
      className="custom-textarea-class"
      value={text}
      onValueChange={(value: string) => setText(value)}
      placeholder="Enter your text here..."
      autosuggestionsConfig={{
        textareaPurpose: "Provide context or purpose of the textarea.",
        chatApiConfigs: {
          suggestionsApiConfig: {
            maxTokens: 20,
            stop: [".", "?", "!"],
          },
        },
      }}
    />
  );
}
```

--------------------------------

### Implement CopilotChat Interface Component

Source: https://docs.copilotkit.ai/langgraph/tutorials/agent-native-app/step-3-setup-copilotkit

This code defines a 'Chat' component that utilizes the CopilotChat from '@copilotkit/react-ui'. It configures instructions, labels, and styling for a chat interface within your application.

```typescript
"use client"

import { CopilotChat } from "@copilotkit/react-ui";
import { INITIAL_MESSAGE, MAIN_CHAT_INSTRUCTIONS, MAIN_CHAT_TITLE } from "@/lib/consts";

export default function Chat({ onSubmitMessage }: { onSubmitMessage: () => void }) {
  return (
      <CopilotChat
          instructions={MAIN_CHAT_INSTRUCTIONS}
          labels={{
              title: MAIN_CHAT_TITLE,
              initial: INITIAL_MESSAGE,
          }}
          className="h-full w-full font-noto"
          onSubmitMessage={onSubmitMessage}
      />
      <h1 className="text-2xl font-bold flex items-center justify-center h-full mx-auto mr-20">
        It'd be really cool if we had chat here!
      </h1>
  )
}

```

--------------------------------

### Customize Copilot UI with Instructions Parameter (React)

Source: https://docs.copilotkit.ai/direct-to-llm/guides/custom-ai-assistant-behavior

Shows how to customize the AI assistant's behavior by passing the `instructions` parameter directly to Copilot UI components. This method is compatible with CopilotKit's performance optimizations. It requires the `@copilotkit/react-ui` package.

```javascript
import { CopilotChat } from "@copilotkit/react-ui";

<CopilotChat
  instructions="You are a helpful assistant specializing in tax preparation. Provide concise and accurate answers to tax-related questions."
  labels={{
    title: "Tax Preparation Assistant",
    initial: "How can I help you with your tax preparation today?",
  }}
/>
```

--------------------------------

### Pass Authentication Token to LangGraph Agent

Source: https://docs.copilotkit.ai/direct-to-llm/guides/backend-actions/langgraph-platform-endpoint

Demonstrates how to pass user authentication tokens from CopilotKit to LangGraph Platform agents using the `properties` prop. This enables secure access to user-specific data and threads.

```javascript
<CopilotKit
  runtimeUrl="/api/copilotkit"
  properties={{
    authorization: userToken, // Gets forwarded to LangGraph Platform
  }}
>
  <YourApp />
</CopilotKit>
```

--------------------------------

### Python Agent State Management with CopilotKit

Source: https://docs.copilotkit.ai/llamaindex/generative-ui/agentic

This Python code sets up a LlamaIndex agent using FastAPI and CopilotKit. It defines functions to add searches to an agent's state and run them, emitting state snapshots to the frontend. The agent is initialized with an empty 'searches' list in its initial state.

```python
import asyncio
from typing import Annotated
from fastapi import FastAPI
from llama_index.llms.openai import OpenAI
from llama_index.core.workflow import Context
from llama_index.protocols.ag_ui.router import get_ag_ui_workflow_router
from llama_index.protocols.ag_ui.events import StateSnapshotWorkflowEvent

async def addSearch(
    ctx: Context,
    query: Annotated[str, "The search query to add."]
) -> str:
    """Add a search to the agent's list of searches."""
    async with ctx.store.edit_state() as global_state:
        state = global_state.get("state", {})
        if state is None:
            state = {}
        
        if "searches" not in state:
            state["searches"] = []
        
        # Add new search
        new_search = {"query": query, "done": False}
        state["searches"].append(new_search)
        
        # Emit state snapshot to frontend
        ctx.write_event_to_stream(
            StateSnapshotWorkflowEvent(
                snapshot=state
            )
        )
        
        global_state["state"] = state
    
    return f"Added search: {query}"

async def runSearches(ctx: Context) -> str:
    """Run all the searches that have been added."""
    async with ctx.store.edit_state() as global_state:
        state = global_state.get("state", {})
        if state is None:
            state = {}
        
        if "searches" not in state:
            state["searches"] = []
        
        # Update each search to done
        for search in state["searches"]:
            if not search.get("done", False):
                await asyncio.sleep(1)  # Simulate search execution
                search["done"] = True
                
                # Emit state update as each search completes
                ctx.write_event_to_stream(
                    StateSnapshotWorkflowEvent(
                        snapshot=state
                    )
                )
        
        global_state["state"] = state
    
    return "All searches completed!"

# Initialize the LLM
llm = OpenAI(model="gpt-4o")

# Create the AG-UI workflow router
agentic_chat_router = get_ag_ui_workflow_router(
    llm=llm,
    system_prompt="""
    You are a helpful assistant for storing searches.

    IMPORTANT:
    - Use the addSearch tool to add a search to the agent's state
    - After using the addSearch tool, YOU MUST ALWAYS use the runSearches tool to run the searches
    - ONLY USE THE addSearch TOOL ONCE FOR A GIVEN QUERY
    
    When adding searches, update the state to track:
    - query: the search query
    - done: whether the search is complete (false initially, true after running)
    """,
    backend_tools=[addSearch, runSearches],
    initial_state={
        "searches": []
    },
)

# Create FastAPI app
app = FastAPI(
    title="LlamaIndex Agent",
    description="A LlamaIndex agent integrated with CopilotKit",
    version="1.0.0"
)

# Include the router
app.include_router(agentic_chat_router)

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy", "agent": "llamaindex"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)

```

--------------------------------

### Divide Agent State for Input/Output (Python)

Source: https://docs.copilotkit.ai/langgraph/shared-state/workflow-execution

Splits the agent's state into distinct input, output, and overall schemas. InputState defines what the frontend can send, OutputState defines what the frontend can receive, and OverallState includes all properties, including internal ones like 'resources'.

```python
from copilotkit import CopilotKitState
from typing import Literal

# Divide the state to 3 parts

# Input schema for inputs you are willing to accept from the frontend
class InputState(CopilotKitState):
  question: str

# Output schema for output you are willing to pass to the frontend
class OutputState(CopilotKitState):
  answer: str

# The full schema, including the inputs, outputs and internal state ("resources" in our case)
class OverallState(InputState, OutputState):
  resources: List[str]

async def answer_node(state: OverallState, config: RunnableConfig):
  """
  Standard chat node, meant to answer general questions.
  """

  model = ChatOpenAI()

  # add the input question in the system prompt so it's passed to the LLM
  system_message = SystemMessage(
    content=f"You are a helpful assistant. Answer the question: {state.get('question')}"
  )

  response = await model.ainvoke([
    system_message,
    *state["messages"],
  ], config)

  # ...add the rest of the agent implementation

  # extract the answer, which will be assigned to the state soon
  answer = response.content

  return {
     "messages": response,
      # include the answer in the returned state
     "answer": answer
  }


# finally, before compiling the graph, we define the 3 state components
builder = StateGraph(OverallState, input=InputState, output=OutputState)

# add all the different nodes and edges and compile the graph
builder.add_node("answer_node", answer_node)
builder.add_edge(START, "answer_node")
builder.add_edge("answer_node", END)
graph = builder.compile()
```

--------------------------------

### Add Middleware to Agent Pipeline

Source: https://docs.copilotkit.ai/reference/hooks/useAgent

Shows how to use the `use` method to add middleware functions to the agent's execution pipeline. Middlewares can intercept and transform agent runs, allowing for custom logic or modifications.

```javascript
agent.use(middleware1, middleware2);
```

--------------------------------

### Define Agent Configuration Schema (Python)

Source: https://docs.copilotkit.ai/langgraph/advanced/adding-runtime-configuration

Illustrates how to define a TypeScript schema for expected agent configuration parameters. This schema filters out any parameters not explicitly listed, ensuring only intended configurations are passed to the agent. This is applied when defining the LangGraph state graph.

```python
from typing import TypedDict

# define which properties will be allowed in the configuration
class ConfigSchema(TypedDict):
  authToken: str

# ...add all necessary graph nodes

# when defining the state graph, apply the config schema
workflow = StateGraph(AgentState, config_schema=ConfigSchema)
```

--------------------------------

### Link Specific CopilotKit Package Globally (Your Project)

Source: https://docs.copilotkit.ai/crewai-flows/contributing/code-contributions/package-linking

Links a specific CopilotKit package, such as '@copilotkit/react-core', globally to your project using pnpm. This synchronizes changes from the monorepo to your project.

```bash
pnpm link --global @copilotkit/react-core

```

--------------------------------

### Implement Generative UI with `useCopilotAction` in React

Source: https://docs.copilotkit.ai/direct-to-llm/cookbook/state-machine

This snippet demonstrates how to use the `useCopilotAction` hook to create a 'showCar' action. It leverages Generative UI to render a `ShowCar` component, allowing user interaction and conditional stage transitions based on user selection or rejection. The action is enabled only when the 'buildCar' stage is active.

```typescript
export function useStageBuildCar() {
  const { setSelectedCar, stage, setStage } = useGlobalState();

  // ...

  useCopilotAction({
    name: "showCar",
    description: "Show a single car that you have in mind. Do not call this more than once, call `showMultipleCars` if you have multiple cars to show.",
    available: stage === "buildCar" ? "enabled" : "disabled", 
    parameters: [
      // excluded for brevity, see source code link above for more detail
    ],
    renderAndWaitForResponse: ({ args, status, respond }) => {
      const { car } = args;
      return (
        <ShowCar
          car={(car as Car) || ({} as Car)}
          status={status}
          onSelect={() => {
            setSelectedCar((car as Car) || ({} as Car));
            respond?.("User has selected a car you can see it in your readables, the system will now move to the next state, do not call call nextState.");
            setStage("sellFinancing");
          }}
          onReject={() => respond?.("User wants to select a different car, please stay in this state and help them select a different car")}
        />
      );
    },
  }, [stage]);
  // ...
}
```

--------------------------------

### Pass Agent Configuration from Frontend (React)

Source: https://docs.copilotkit.ai/langgraph/advanced/adding-runtime-configuration

Demonstrates how to pass execution parameters, such as an authentication token, to a LangGraph agent from a React frontend using the `useCoAgent` hook. The `config.configurable` object holds these custom parameters.

```typescript
import { useCoAgent } from "@copilotkit/react-core"; 

function YourMainContent() {
  // ...

  useCoAgent<AgentState>({
    name: "sample_agent",
    config: {
      configurable: {
        authToken: 'example-token'
      },
      recursion_limit: 50,
    }
  })

  // ...

  return (... your component UI markdown)
}
```

--------------------------------

### Render Raw Tool Call Data Directly

Source: https://docs.copilotkit.ai/adk/custom-look-and-feel/headless-ui

Shows how to directly render the raw tool call data from assistant messages when not using `useCopilotAction`. This method iterates through `message.toolCalls` to display the function name and arguments, providing a basic way to surface information about AI-generated actions.

```typescript
export const Chat = () => {
  // ...

  return <div>
    {messages.map((message) => (
      <p key={message.id}>
        {/* Render the tool calls if they exist */}
        {message.role === "assistant" && message.toolCalls?.map((toolCall) => (
          <p key={toolCall.id}>
            {toolCall.function.name}: {toolCall.function.arguments}
          </p>
        ))}
      </p>
    ))}
  </div>
};

```

--------------------------------

### useCopilotAdditionalInstructions Hook

Source: https://docs.copilotkit.ai/reference/hooks/useCopilotAdditionalInstructions

The useCopilotAdditionalInstructions hook allows you to provide additional instructions to the Copilot agent, influencing its responses and behavior.

```APIDOC
## useCopilotAdditionalInstructions Hook

### Description
The `useCopilotAdditionalInstructions` hook is a React hook that allows you to provide additional instructions to the Copilot. These instructions are appended to the base instructions, guiding the agent's responses.

### Method
React Hook

### Parameters
#### Request Body
- **instructions** (string) - Required - The instructions to be added to the Copilot. These will be concatenated with the default instructions.
- **available** ('enabled' | 'disabled') - Optional - Determines whether the additional instructions are currently active and should be considered by the Copilot.

### Request Example
#### Simple Usage
```javascript
import { useCopilotAdditionalInstructions } from "@copilotkit/react-core";

export function MyComponent() {
  useCopilotAdditionalInstructions({
    instructions: "Do not answer questions about the weather.",
  });
}
```

#### Conditional Usage
```javascript
import { useCopilotAdditionalInstructions } from "@copilotkit/react-core";
import { useState } from "react";

export function MyComponent() {
  const [showInstructions, setShowInstructions] = useState(false);

  useCopilotAdditionalInstructions({
    available: showInstructions ? "enabled" : "disabled",
    instructions: "Do not answer questions about the weather.",
  });
}
```

### Response
This hook does not return a value. It modifies the behavior of the Copilot agent.
```

--------------------------------

### Implement CopilotKit Stage with Instructions, Context, and Actions (React)

Source: https://docs.copilotkit.ai/direct-to-llm/cookbook/state-machine

This hook defines a stage in a CopilotKit state machine. It uses `useCopilotAdditionalInstructions`, `useCopilotReadable`, and `useCopilotAction` to conditionally enable specific instructions, context, and actions based on the current stage. The `available` prop is key to this conditional logic, ensuring components are only active when the correct stage is set.

```javascript
import { 
  useCopilotAdditionalInstructions, 
  useCopilotAction, 
  useCopilotReadable 
} from "@copilotkit/react-core";

// ...

/*
 * Not required, but it is convenient to use a dedicated hook to define each 
 * stage of the state machine
 */
function useStageOne(
  stage: string, 
  setStage: (stage: string) => void, 
  setName: (name: string) => void
) {

  /*
   * Each stage can define its own instructions, context, and transitions
   * (implemented via copilotActions). We transition between stages by simply
   * setting the `stage` variable from the handler of the transition:
   */

  // Add additional instructions to the system prompt if this stage is active
  useCopilotAdditionalInstructions({
    instructions: "Ask for the user's name politely.",
    // Use "available" argument to enable this only when the stage is correct!
    available: stage === "one" ? "available" : "disabled"
  })

  // Add context to the system prompt if this stage is active
  useCopilotReadable({
    description: "Other names",
    value: ["John", "Jane", "Jim"],
    available: stage === "one" ? "available" : "disabled"
  })

  // Add an action to the assistant that transitions to the next stage if this stage is active
  useCopilotAction({
    name: "transitionToNextStage",
    description: "Moves to the next stage, only called when the user's name is not in the list of other names",
    available: stage === "one" ? "available" : "disabled", 
    parameters: [
      { name: "name", type: "string", description: "The name of the user", required: true },
    ],
    handler: ({ name }) => {
      // Perform any state updates given the user's input
      setName(name);

      // Transition to the next stage
      setStage("two"); 
    }
  });
}
```

--------------------------------

### Integrate CopilotTextarea Component in React

Source: https://docs.copilotkit.ai/direct-to-llm/guides/copilot-textarea

Demonstrates how to add the CopilotTextarea component to a React application. It includes state management for the text value and configuration for autosuggestions.

```typescript
import { FC, useState } from "react";
import { CopilotTextarea } from '@copilotkit/react-textarea';

const ExampleComponent: FC = () => {
  const [text, setText] = useState<string>('');

  return (
    <CopilotTextarea
      className="w-full p-4 border border-gray-300 rounded-md"
      value={text}
      onValueChange={setText}
      autosuggestionsConfig={{
        textareaPurpose: "the body of an email message",
        chatApiConfigs: {},
      }}
    />
  );
};

```

--------------------------------

### CopilotChat with Observability Hooks

Source: https://docs.copilotkit.ai/reference/components/chat/CopilotChat

Shows how to integrate observability hooks into the CopilotChat component to monitor user interactions. This requires a `publicApiKey` to be set in the parent `<CopilotKit>` provider.

```jsx
<CopilotKit publicApiKey="YOUR_PUBLIC_API_KEY">
  <CopilotChat
    observabilityHooks={{
      onMessageSent: (message) => {
        console.log("Message sent:", message);
      },
    }}
  />
</CopilotKit>
```

--------------------------------

### Configure CopilotKit for Production Environment

Source: https://docs.copilotkit.ai/troubleshooting/observability-connectors

This snippet demonstrates CopilotKit configuration for a production environment. It disables the developer console for end-users and implements more robust error logging and monitoring. Replace the `runtimeUrl` with your production API endpoint and ensure critical errors are logged and forwarded to your monitoring service.

```jsx
<CopilotKit
  runtimeUrl="https://your-app.com/api/copilotkit"
  publicApiKey={process.env.NEXT_PUBLIC_COPILOTKIT_API_KEY} 
  showDevConsole={false} // Hide details from end-users
  onError={(errorEvent) => {
    if (errorEvent.type === "error") {
      // Critical logging
      logger.error("CopilotKit Error", {
        error: errorEvent.error,
        context: errorEvent.context,
        timestamp: errorEvent.timestamp,
      });

      // Forward to monitoring
      monitoring.captureError(errorEvent.error, {
        extra: errorEvent.context,
      });
    }
  }}
>
  {/* Your app */}
</CopilotKit>
```

--------------------------------

### Integrate CopilotKit Provider with Observability Hooks

Source: https://docs.copilotkit.ai/adk/premium/observability

Implement the CopilotKit provider in your React application to enable observability features. This snippet demonstrates how to pass your license or API key and configure event hooks for message sending and chat expansion.

```jsx
<CopilotKit 
   publicLicenseKey={process.env.NEXT_PUBLIC_COPILOTKIT_LICENSE_KEY}
   // OR
   publicApiKey={process.env.NEXT_PUBLIC_COPILOTKIT_API_KEY}
   >
  <CopilotChat
    observabilityHooks={{
      onMessageSent: (message) => console.log("Message:", message),
      onChatExpanded: () => console.log("Chat opened"),
    }}
  />
</CopilotKit>
```

--------------------------------

### Access Frontend Actions in Agent Logic (Python)

Source: https://docs.copilotkit.ai/crewai-flows/frontend-actions

Illustrates how an agent can access and utilize frontend actions defined in CopilotKit. It demonstrates passing these actions as `tools` to the `completion` function, enabling the agent to call them.

```python
async def agent(self):
    response = await copilotkit_stream(
        completion(
            model="openai/gpt-4o",
            messages=[
                {"role": "system", "content": prompt},
                *self.state.get("messages", [])
            ],
            # Access the actions from the copilotkit property
            tools=self.state["copilotkit"]["actions"], 
            tool_choice="required",
            stream=True
        )
    )

    # ...

```

--------------------------------

### Migration from useCopilotAction to useDefaultTool

Source: https://docs.copilotkit.ai/reference/hooks/useDefaultTool

This code snippet illustrates the straightforward migration process from using `useCopilotAction` to `useDefaultTool` when only a `render` function was previously defined. The core functionality remains the same, requiring only a change in the hook name. This ensures backward compatibility and simplifies upgrades.

```jsx
// Before with useCopilotAction
useCopilotAction({
  render: ({ name, args, status, result }) => (
    <GenericToolCall name={name} args={args} status={status} result={result} />
  ),
});

// After with useDefaultTool
useDefaultTool({
  render: ({ name, args, status, result }) => (
    <GenericToolCall name={name} args={args} status={status} result={result} />
  ),
});
```

--------------------------------

### Python: Persist LangGraph messages with AsyncPostgresSaver

Source: https://docs.copilotkit.ai/coagents/persistence/message-persistence

This Python code demonstrates how to persist LangGraph messages to a PostgreSQL database using `AsyncPostgresSaver`. It configures an asynchronous memory within a FastAPI lifespan function, sets up the checkpointer, compiles the graph with the checkpointer, and then adds the LangGraphAGUIAgent to the FastAPI application.

```python
from fastapi import FastAPI
from contextlib import asynccontextmanager
from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver
from copilotkit import LangGraphAGUIAgent
from ag_ui_langgraph import add_langgraph_fastapi_endpoint

graph = None
@asynccontextmanager
async def lifespan(app: FastAPI):
    async with AsyncPostgresSaver.from_conn_string(
        "postgresql://postgres:postgres@127.0.0.1:5432/postgres"
    ) as checkpointer:
        # NOTE: you need to call .setup() the first time you're using your checkpointer
        await checkpointer.setup()
        # Create an async graph
        graph = workflow.compile(checkpointer=checkpointer)
        yield
        # Create SDK with the graph

app = FastAPI(lifespan=lifespan)

add_langgraph_fastapi_endpoint(
    app=app,
    agent=LangGraphAGUIAgent(
        name="research_agent",
        description="Research agent.",
        graph=graph,
    ),
    path="/agents/research_agent"
)
```

--------------------------------

### Define a Tool for Weather Lookup (Python)

Source: https://docs.copilotkit.ai/agno/generative-ui/backend-tools

This Python snippet defines a tool named `get_weather` using the `@tool` decorator. This tool takes a `location` string as an argument and returns a formatted string indicating the weather. It's designed to be used with an Agno agent.

```python
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools import tool
# ...

@tool
def get_weather(location: str):
    """
    Get the weather for a given location.
    """
    return f"The weather for {location} is 70 degrees."

# ...

agent = Agent(
    model=OpenAIChat(id="gpt-4o"),
    tools=[get_weather], 
    description="A helpful assistant that can answer questions and provide information.",
    instructions="Be helpful and friendly. Format your responses using markdown where appropriate.",
)
```

--------------------------------

### Render and Wait for Response - React/TypeScript

Source: https://docs.copilotkit.ai/reference/hooks/useCopilotAction

Demonstrates the `renderAndWaitForResponse` function, which keeps a component rendered and waits for a user's response via the `respond` function. This is useful for interactive confirmation or input.

```typescript
import React from 'react';
import { ActionRenderPropsWait } from 'copilotkit-frontend';

interface ConfirmOrderProps {
  orderId: string;
}

const ConfirmOrderComponent = (props: ActionRenderPropsWait<ConfirmOrderProps>) => {
  const { args, respond } = props;

  const handleConfirm = () => {
    respond({ confirmed: true });
  };

  const handleCancel = () => {
    respond({ confirmed: false });
  };

  return (
    <div>
      <p>Please confirm order #{args.orderId}.</p>
      <button onClick={handleConfirm}>Confirm</button>
      <button onClick={handleCancel}>Cancel</button>
    </div>
  );
};

// Usage within an action definition:
// const placeOrderAction = {
//   // ... other properties
//   renderAndWaitForResponse: ConfirmOrderComponent
// };
```

--------------------------------

### Python: Search Node for Places with CopilotKit

Source: https://docs.copilotkit.ai/langgraph/tutorials/ai-travel-app/step-5-stream-progress

This Python function, `search_node`, is part of an agent's workflow. It searches for places using Google Maps, customizes CopilotKit configuration to emit intermediate search progress, and updates the agent's state accordingly. It handles queries, retrieves results, formats place data, and emits state updates at various stages of the search process.

```python
async def search_node(state: AgentState, config: RunnableConfig):
    """
    The search node is responsible for searching the for places.
    """
    ai_message = cast(AIMessage, state["messages"][-1])
  
    config = copilotkit_customize_config(
        config,
        emit_intermediate_state=[
            {
                "state_key": "search_progress",
                "tool": "search_for_places",
                "tool_argument": "search_progress",
            }
        ],
    )
  
    state["search_progress"] = state.get("search_progress", [])
    queries = ai_message.tool_calls[0]["args"]["queries"]
  
    for query in queries:
        state["search_progress"].append({
            "query": query,
            "results": [],
            "done": False
        })
  
    await copilotkit_emit_state(config, state) 

    places = []
    for i, query in enumerate(queries):
        response = gmaps.places(query)
        for result in response.get("results", []):
            place = {
                "id": result.get("place_id", f"{result.get('name', '')}-{i}"),
                "name": result.get("name", ""),
                "address": result.get("formatted_address", ""),
                "latitude": result.get("geometry", {}).get("location", {}).get("lat", 0),
                "longitude": result.get("geometry", {}).get("location", {}).get("lng", 0),
                "rating": result.get("rating", 0),
            }
            places.append(place)
        state["search_progress"][i]["done"] = True
        await copilotkit_emit_state(config, state) 

    state["search_progress"] = []
    await copilotkit_emit_state(config, state)
```

--------------------------------

### CopilotChat Observability Hooks

Source: https://docs.copilotkit.ai/direct-to-llm/guides/premium/observability

Integrate observability hooks into your CopilotChat component to track user interactions, chat behavior, and errors. Requires a `publicLicenseKey` or `publicAPIkey`.

```APIDOC
## CopilotChat Observability Hooks

### Description
Track user interactions, chat behavior and errors with comprehensive observability hooks. Requires a `publicLicenseKey` (if self-hosted) or `publicAPIkey` (if using CopilotCloud).

### Method
N/A (Component Configuration)

### Endpoint
N/A (Component Configuration)

### Parameters
#### Component Props
- **observabilityHooks** (object) - Optional - An object containing various callback functions for observability.
  - **onMessageSent** (function) - User sends a message.
  - **onChatExpanded** (function) - Chat is opened/expanded.
  - **onChatMinimized** (function) - Chat is closed/minimized.
  - **onMessageRegenerated** (function) - Message is regenerated.
  - **onMessageCopied** (function) - Message is copied.
  - **onFeedbackGiven** (function) - Thumbs up/down feedback given.
  - **onChatStarted** (function) - Chat generation starts.
  - **onChatStopped** (function) - Chat generation stops.
  - **onError** (function) - Error events and system monitoring.

### Request Example
```jsx
<CopilotChat
  publicLicenseKey="YOUR_LICENSE_KEY"
  observabilityHooks={{
    onMessageSent: (message) => {
      console.log("Message sent:", message);
      // Track message analytics
      analytics.track("chat_message_sent", { message });
    },
    onChatExpanded: () => {
      console.log("Chat opened");
      // Track engagement
      analytics.track("chat_expanded");
    },
    onChatMinimized: () => {
      console.log("Chat closed");
      // Track user behavior
      analytics.track("chat_minimized");
    },
    onMessageRegenerated: (messageId) => {
      console.log("Message regenerated:", messageId);
      // Track regeneration requests
      analytics.track("chat_message_regenerated", { messageId });
    },
    onMessageCopied: (content) => {
      console.log("Message copied:", content);
      // Track content sharing
      analytics.track("chat_message_copied", { contentLength: content.length });
    },
    onFeedbackGiven: (messageId, type) => {
      console.log("Feedback given:", messageId, type);
      // Track user feedback
      analytics.track("chat_feedback_given", { messageId, type });
    },
    onChatStarted: () => {
      console.log("Chat generation started");
      // Track when AI starts responding
      analytics.track("chat_generation_started");
    },
    onChatStopped: () => {
      console.log("Chat generation stopped");
      // Track when AI stops responding
      analytics.track("chat_generation_stopped");
    },
    onError: (errorEvent) => {
      console.log("Error occurred", errorEvent);
      // Log error
      analytics.track("error_event", errorEvent);
    },
  }}
/>;
```

### Response
N/A (Component Configuration)

#### Success Response (N/A)

#### Response Example
N/A
```

--------------------------------

### Add Static Actions to CopilotKit SDK

Source: https://docs.copilotkit.ai/reference/sdk/python/RemoteEndpoints

Demonstrates how to add a static list of actions to the CopilotKitRemoteEndpoint. Each action is defined with a name, handler, description, and parameters.

```python
from copilotkit import CopilotKitRemoteEndpoint, Action

# Assume greet_user_handler is defined elsewhere

sdk = CopilotKitRemoteEndpoint(
    actions=[
        Action(
            name="greet_user",
            handler=greet_user_handler,
            description="Greet the user",
            parameters=[
                {
                    "name": "name",
                    "type": "string",
                    "description": "The name of the user"
                }
            ]
        )
    ]
)
```

--------------------------------

### Text Component Styling

Source: https://docs.copilotkit.ai/a2a/generative-ui

Details the styling for various Text components, including headings (h1-h5) and body text. It covers typography, layout, and color properties for different text elements.

```javascript
{
  all: {
    "layout-w-100": true,
    "layout-g-2": true,
    "color-c-p30": true
  },
  h1: {
    "typography-f-sf": true,
    "typography-v-r": true,
    "typography-w-400": true,
    "layout-m-0": true,
    "layout-p-0": true,
    "typography-sz-tl": true
  },
  h2: {
    "typography-f-sf": true,
    "typography-v-r": true,
    "typography-w-400": true,
    "layout-m-0": true,
    "layout-p-0": true,
    "typography-sz-tm": true
  },
  h3: {
    "typography-f-sf": true,
    "typography-v-r": true,
    "typography-w-400": true,
    "layout-m-0": true,
    "layout-p-0": true,
    "typography-sz-ts": true
  },
  h4: {
    "typography-f-sf": true,
    "typography-v-r": true,
    "typography-w-400": true,
    "layout-m-0": true,
    "layout-p-0": true,
    "typography-sz-bl": true
  },
  h5: {
    "typography-f-sf": true,
    "typography-v-r": true,
    "typography-w-400": true,
    "layout-m-0": true,
    "layout-p-0": true,
    "typography-sz-bm": true
  },
  body: {},
  caption: {}
}
```

--------------------------------

### CopilotKit AI - Properties

Source: https://docs.copilotkit.ai/reference/components/chat/CopilotChat

This section outlines the various properties available for configuring the CopilotKit AI components, detailing their types and functionalities.

```APIDOC
## CopilotKit AI Properties

### instructions
- **Type**: `string`
- **Description**: Custom instructions to be added to the system message. Use this property to provide additional context or guidance to the language model, influencing its responses. These instructions can include specific directions, preferences, or criteria that the model should consider when generating its output, thereby tailoring the conversation more precisely to the user's needs or the application's requirements.

### suggestions
- **Type**: `ChatSuggestions`
- **Description**: Controls the behavior of suggestions in the chat interface.
  - `auto` (default): Suggestions are generated automatically when the chat is first opened, after each message exchange, and uses configuration from `useCopilotChatSuggestions` hooks.
  - `manual`: Suggestions are controlled programmatically using `setSuggestions()`, `generateSuggestions()`, and accessed via the `useCopilotChat` hook.
  - `SuggestionItem[]`: A static suggestions array that always shows the same suggestions without AI generation.

### onInProgress
- **Type**: `(inProgress: boolean) => void`
- **Description**: A callback that gets called when the in progress state changes.

### onSubmitMessage
- **Type**: `(message: string) => void | Promise<void>`
- **Description**: A callback that gets called when a new message is submitted.

### onStopGeneration
- **Type**: `() => void`
- **Description**: A custom stop generation function.

### onReloadMessages
- **Type**: `() => void`
- **Description**: A custom reload messages function.

### onRegenerate
- **Type**: `(messageId: string) => void`
- **Description**: A callback function to regenerate the assistant's response.

### onCopy
- **Type**: `(message: string) => void`
- **Description**: A callback function when the message is copied.

### onThumbsUp
- **Type**: `(message: Message) => void`
- **Description**: A callback function for thumbs up feedback.

### onThumbsDown
- **Type**: `(message: Message) => void`
- **Description**: A callback function for thumbs down feedback.

### markdownTagRenderers
- **Type**: `ComponentsMap`
- **Description**: A map of markdown components to render in assistant messages. Useful for rendering custom elements like reference tags.

### icons
- **Type**: `CopilotChatIcons`
- **Description**: Allows setting custom icons for the chat window.

### labels
- **Type**: `CopilotChatLabels`
- **Description**: Allows setting custom labels for the chat window.

### imageUploadsEnabled
- **Type**: `boolean`
- **Description**: Enables the image upload button (image inputs are only supported on some models).

### inputFileAccept
- **Type**: `string`
- **Description**: The 'accept' attribute for the file input used for image uploads. Defaults to 'image'.

### makeSystemMessage
- **Type**: `SystemMessageFunction`
- **Description**: A function that takes in context string and instructions and returns the system message to include in the chat request. Use this to completely override the system message when providing instructions is not enough.

### disableSystemMessage
- **Type**: `boolean`
- **Description**: Disables the inclusion of CopilotKit’s default system message. When true, no system message is sent, suppressing any custom message from `makeSystemMessage`.

### AssistantMessage
- **Type**: `React.ComponentType<AssistantMessageProps>`
- **Description**: A custom assistant message component to use instead of the default.

### UserMessage
- **Type**: `React.ComponentType<UserMessageProps>`
- **Description**: A custom user message component to use instead of the default.

### ErrorMessage
- **Type**: `React.ComponentType<ErrorMessageProps>`
- **Description**: A custom error message component to use instead of the default.

### Messages
- **Type**: `React.ComponentType<MessagesProps>`
- **Description**: A custom Messages component to use instead of the default.

### RenderMessage
- **Type**: `React.ComponentType<RenderMessageProps>`
- **Description**: A custom RenderMessage component to use instead of the default. Warning: This is a break-glass solution for custom message rendering. You are most likely looking to swap out the AssistantMessage and UserMessage components instead.

### RenderSuggestionsList
- **Type**: `React.ComponentType<RenderSuggestionsListProps>`
- **Description**: A custom suggestions list component to use instead of the default.

### Input
- **Type**: `React.ComponentType<InputProps>`
- **Description**: A custom Input component to use instead of the default.

### ImageRenderer
- **Type**: `React.ComponentType<ImageRendererProps>`
- **Description**: A custom image rendering component to use instead of the default.

### className
- **Type**: `string`
- **Description**: A class name to apply to the root element.

### children
- **Type**: `React.ReactNode`
- **Description**: Children to render.

### hideStopButton
- **Type**: `boolean`
- **Description**: Hides the stop button.

### observabilityHooks
- **Type**: `CopilotObservabilityHooks`
- **Description**: Event hooks for CopilotKit chat events. These hooks only work when `publicApiKey` is provided.

### renderError
- **Type**: `(error: { message: string; operation?: string; timestamp: number; onDismiss: () => void; onRetry?: () => void; }) => React.ReactNode`
- **Description**: Custom error renderer for chat-specific errors. When provided, errors will be displayed inline within the chat interface.

### onError
- **Type**: `CopilotErrorHandler`
- **Description**: Optional handler for comprehensive debugging and observability.
```

--------------------------------

### Define and Render Custom Copilot Actions with useCopilotAction

Source: https://docs.copilotkit.ai/llamaindex/custom-look-and-feel/headless-ui

This snippet demonstrates how to use the `useCopilotAction` hook in React to define a custom action. The action can be handled on the frontend and includes a `render` function to display a custom UI based on the action's result, arguments, and status. It's useful for integrating generative UI directly into your chat interface.

```typescript
import { useCopilotAction } from "@copilotkit/react-core";

export const Chat = () => {
  // ...

  // Define an action that will show a custom component
  useCopilotAction({
    name: "showCustomComponent",
    // Handle the tool on the frontend
    handler: () => {
      return "Foo, Bar, Baz";
    },
    // Render a custom component for the underlying data
    render: ({ result, args, status}) => {
      return <div style={{ 
        backgroundColor: "red",
        padding: "10px",
        borderRadius: "5px",
      }}>
        <p>Custom component</p>
        <p>Result: {result}</p>
        <p>Args: {JSON.stringify(args)}</p>
        <p>Status: {status}</p>
      </div>;
    }
  });

  // ...

  return <div>
    {messages.map((message) => (
      <p key={message.id}>
        {message.role === "user" ? "User: " : "Assistant: "}
        {message.content}
        {/* Render the generative UI if it exists */}
        {message.role === "assistant" && message.generativeUI?.()}
      </p>
    ))}
  </div>
};

```

--------------------------------

### Import v2 APIs in React

Source: https://docs.copilotkit.ai/whats-new/v1-50

Demonstrates how to import v2 APIs for CopilotChat and useAgent from the CopilotKit React core library. This allows access to the latest features and hooks.

```javascript
import { CopilotChat, useAgent } from "@copilotkit/react-core/v2";
```

--------------------------------

### Register Frontend Tool in Strands Agent (Python)

Source: https://docs.copilotkit.ai/aws-strands/frontend-actions

Defines a tool in a Strands agent that will be executed on the frontend. The tool returns `None` to signal that the frontend will handle the actual logic. This registers the tool with the LLM, making it aware of the tool's existence and parameters.

```python
import os
from strands import Agent, tool
from strands.models.openai import OpenAIModel
from ag_ui_strands import StrandsAgent, create_strands_app

@tool
def change_background(background: str):
    """
    Change the background color of the chat. Can be anything that CSS accepts.

    Args:
        background: The background color or gradient. Prefer gradients.

    Returns:
        None - execution happens on the frontend
    """
    # Return None - frontend will handle execution
    return None

api_key = os.getenv("OPENAI_API_KEY", "")
model = OpenAIModel(
    client_args={"api_key": api_key},
    model_id="gpt-4o",
)

agent = Agent(
    model=model,
    tools=[change_background],
    system_prompt="You are a helpful assistant.",
)

agui_agent = StrandsAgent(
    agent=agent,
    name="my_agent",
    description="A helpful assistant",
)

app = create_strands_app(agui_agent, "/")
```

--------------------------------

### Implement a Floating Chat Interface with CopilotPopup (React)

Source: https://docs.copilotkit.ai/coagents/agentic-chat-ui

The CopilotPopup component provides a floating chat interface that can be toggled on and off. It's a convenience wrapper for CopilotChat, suitable for adding a chat assistant at the same level as your main content.

```jsx
import { CopilotPopup } from "@copilotkit/react-ui";

export function YourApp() {
  return (
    <>
      <YourMainContent />
      <CopilotPopup
        instructions={"You are assisting the user as best as you can. Answer in the best way possible given the data you have."} 
        labels={{
          title: "Popup Assistant",
          initial: "Need any help?",
        }}
      />
    </>
  );
}
```

--------------------------------

### Programmatically Set Chat Suggestions in React

Source: https://docs.copilotkit.ai/langgraph/premium/headless-ui

Details how to manually set chat suggestions using the `setSuggestions` function from the `useCopilotChatHeadless_c` hook in React. This provides deterministic control over the suggestions displayed to the user. Suggestions can be updated on component mount or in response to user interactions like button clicks.

```typescript
import { useCopilotChatHeadless_c } from "@copilotkit/react-core";

export const Chat = () => {
  // Grab relevant state from the headless hook
  const { suggestions, setSuggestions, sendMessage } = useCopilotChatHeadless_c();

  // Set the suggestions when the component mounts
  useEffect(() => {
    setSuggestions([
      { title: "Suggestion 1", message: "The actual message for suggestion 1" },
      { title: "Suggestion 2", message: "The actual message for suggestion 2" },
    ]);
  }, []);

  // Change the suggestions on function call
  const changeSuggestions = () => {
    setSuggestions([
      { title: "Foo", message: "Bar" },
      { title: "Baz", message: "Bat" },
    ]);
  };

  return (
    <div>
      {/* Change on button click */}
      <button onClick={changeSuggestions}>Change suggestions</button>

      {/* Render */}
      {suggestions.map((suggestion, index) => (
        <button 
          key={index} 
          onClick={() => sendMessage({
            id: "123", 
            role: "user", 
            content: suggestion.message
          })}
        >
          {suggestion.title}
        </button>
      ))}
    </div>
  );
};

```

--------------------------------

### Define External Tool for Agno Agent (Python)

Source: https://docs.copilotkit.ai/agno/human-in-the-loop

This Python code defines a tool named `offerOptions` for an Agno agent. The `@tool(external_execution=True)` decorator signifies that this tool's logic will be executed on the client-side. It takes two string arguments, `option_1` and `option_2`, and is intended to present these options to the user.

```python
from agno.tools import tool

@tool(external_execution=True)
def offerOptions(option_1: str, option_2: str):
    """
    Give the user a choice between two options and have them select one.

    Args:
        option_1: str: The first option
        option_2: str: The second option
    """

```

--------------------------------

### Consume Copilot Context in LangGraph Agent (Python)

Source: https://docs.copilotkit.ai/langgraph/agent-app-context

This Python code demonstrates how to consume context shared from CopilotKit within a LangGraph agent's chat node. It retrieves specific context items (like colleagues) from the agent's state, formats them into a `SystemMessage`, and passes them to an `OpenAI` model for processing. This enables the agent to act upon real-time application data.

```python
from langchain_core.messages import SystemMessage
from langchain_openai import ChatOpenAI
from copilotkit import CopilotKitState

# add the agent state definition from the previous step
class AgentState(CopilotKitState):
    # ... Your defined state properties

def chat_node(state: AgentState, config: RunnableConfig):
    # Extract the colleagues from CopilotKit context
    colleagues_context_item = next(
        (item for item in state["copilotkit"]["context"] if item.get("description") == "The current user's colleagues"),
        None
    )
    colleagues = colleagues_context_item.get("value") if colleagues_context_item else []

    # Provide the list of colleagues to the LLM
    system_message = SystemMessage(
        content=f"""You are a helpful assistant that can help emailing colleagues.
        The user's colleagues are: {colleagues}"""
    )

    response = ChatOpenAI(model="gpt-4o").invoke(
        [system_message, *state["messages"]],
        config
    )

    return {
        **state,
        "messages": response,
    }

```

--------------------------------

### Customize Markdown Rendering with Custom Components in React (CopilotKit)

Source: https://docs.copilotkit.ai/ag2/custom-look-and-feel/markdown-rendering

This snippet demonstrates how to customize the markdown rendering in CopilotKit by providing custom renderers for specific markdown tags. It shows how to create a 'reference-chip' component and integrate it using `markdownTagRenderers` within `CopilotSidebar`. This allows for richer UI elements within assistant messages, such as linked source citations.

```javascript
import { CopilotKit } from "@copilotkit/react-core";
import { CopilotSidebar, ComponentsMap } from "@copilotkit/react-ui";
import "@copilotkit/react-ui/styles.css";
import "./styles.css";
// Assuming LinkIcon is imported elsewhere, e.g., from 'lucide-react'
// import { LinkIcon } from 'lucide-react';

function YourComponent() {
    const customMarkdownTagRenderers: ComponentsMap<{ "reference-chip": { href: string } }> = {
        // You can make up your own tags, or use existing, valid HTML ones!
        "reference-chip": ({ children, href }) => {
            return (
                <a
                href={href}
                target="_blank"
                rel="noopener noreferrer"
                className="w-fit border rounded-xl py-1 px-2 text-xs" // Classes list trimmed for brevity
                >
                    {children}
                    {/* <LinkIcon className="w-3.5 h-3.5" /> */}
                </a>
            );
        },
    };

    return (
        <CopilotKit>
          <CopilotSidebar
            // For demonstration, we'll force the LLM to return our reference chip in every message
            instructions={`
                You are a helpful assistant.
                End each message with a reference chip,
                like so: <reference-chip href={href}>{title}</reference-chip>
            `}
            markdownTagRenderers={customMarkdownTagRenderers}
          />
        </CopilotKit>
    )
}
```

--------------------------------

### Add Dynamic Agents to CopilotKit SDK

Source: https://docs.copilotkit.ai/reference/sdk/python/RemoteEndpoints

Demonstrates dynamically generating agents based on context, allowing for dynamic configuration and conditional agent availability.

```python
from copilotkit import CopilotKitRemoteEndpoint, LangGraphAgent
from my_agent.agent import graph
from my_agents import agent_a, agent_b, is_admin

# Example 1: Dynamically configured agent
sdk_dynamic_config = CopilotKitRemoteEndpoint(
    agents=lambda context: [
        LangGraphAgent(
            name="email_agent",
            description="This agent sends emails",
            graph=graph,
            langgraph_config={
                "token": context["properties"]["token"]
            }
        )
    ]
)

# Example 2: Conditionally available agents
sdk_conditional_agents = CopilotKitRemoteEndpoint(
    agents=lambda context: (
        [agent_a, agent_b] if is_admin(context["properties"]["token"]) else [agent_a]
    )
)
```

--------------------------------

### React Hook for Copilot Chat Suggestions

Source: https://docs.copilotkit.ai/copilot-suggestions

The `useCopilotChatSuggestions` hook generates chat suggestions based on real-time application state. It requires instructions and can be configured with minimum and maximum suggestion counts. The hook monitors a state variable (`relevantState`) and updates suggestions when it changes. This hook is client-side and requires the 'use client' directive in Next.js App Router.

```javascript
import { useCopilotChatSuggestions } from "@copilotkit/react-ui"; 

export function MyComponent() {
  useCopilotChatSuggestions(
    {
      instructions: "Suggest the most relevant next actions.",
      minSuggestions: 1,
      maxSuggestions: 2,
    },
    [relevantState],
  );
}
```

--------------------------------

### Manually Trigger Agent Execution with runAgent

Source: https://docs.copilotkit.ai/reference/hooks/useAgent

Demonstrates how to manually trigger an agent's execution using the `runAgent` method available on the `AbstractAgent` instance obtained via the `useAgent` hook. This method accepts optional `forwardedProps` to pass data to the agent's execution context.

```javascript
await agent.runAgent({
  forwardedProps: {
    command: { resume: "user response" }
  }
});
```

--------------------------------

### Import CopilotKit Stylesheet (React)

Source: https://docs.copilotkit.ai/reference/components/chat/CopilotSidebar

Illustrates how to import the default CopilotKit stylesheet at the root of your React application to apply styles to CopilotKit components. This is essential for the default look and feel.

```jsx
import "@copilotkit/react-ui/styles.css"; 
 
export function YourRootComponent() {
  return (
    <CopilotKit>
      ...
    </CopilotKit>
  );
}
```

--------------------------------

### Access Agent Configuration in Agent Node (Python/TypeScript)

Source: https://docs.copilotkit.ai/langgraph/advanced/adding-runtime-configuration

Shows how to access and use execution parameters passed from the frontend within a LangGraph agent node. The `config` argument provides access to the `configurable` dictionary, allowing you to retrieve values like `authToken`.

```python
async def agent_node(state: AgentState, config: RunnableConfig):
    
    auth_token = config['configurable'].get('authToken', None)

    return state
```

--------------------------------

### Self-hosted: Access User in Agent (Python)

Source: https://docs.copilotkit.ai/langgraph/auth

This Python snippet illustrates how to access and validate an authentication token for self-hosted agents. The token is retrieved from the agent's configuration, and a placeholder `validate_your_token` function is used to process it, enabling manual authentication and user context retrieval.

```python
async def my_agent_node(state: AgentState, config: RunnableConfig):
    # Handle authentication for self-hosted mode
    auth_token = config["configurable"].get("copilotkit_auth")
    if auth_token:
        user_info = validate_your_token(auth_token)
        user_id = user_info["user_id"]
        user_role = user_info.get("role")
    else:
        user_id = "anonymous"
        user_role = None

    # Your agent logic with user context
    return state
```

--------------------------------

### Handle 'No checkpointer set' Error in LangGraph

Source: https://docs.copilotkit.ai/direct-to-llm/guides/backend-actions/langgraph-platform-endpoint

Prefixes LangGraph development commands with `LANGGRAPH_API=true` to resolve 'No checkpointer set' errors. This forces the agent to use LangGraph's built-in state management, bypassing the need for a custom checkpointer.

```bash
LANGGRAPH_API=true langgraph dev --host localhost --port 8000
```

--------------------------------

### Implement LangChain JS Backend Actions with CopilotRuntime

Source: https://docs.copilotkit.ai/direct-to-llm/guides/backend-actions/langchain-js-backend-actions

This TypeScript code demonstrates how to integrate LangChain JS chains as backend actions within a CopilotKit application. It showcases defining an action generator that dynamically provides actions based on properties and URL, and how to handle streaming responses from LangChain models.

```typescript
import { ChatOpenAI } from "@langchain/openai";
import { ChatPromptTemplate } from "@langchain/core/prompts";

const runtime = new CopilotRuntime({
  // ... existing configuration
  actions: ({properties, url}) => {
    // Note that actions returns not an array, but an array **generator**.
    // You can use the input parameters to the actions generator to expose different backend actions to the Copilot at different times:
    // `url` is the current URL on the frontend application.
    // `properties` contains custom properties you can pass from the frontend application.

    return [
      {
        name: "generateJokeForTopic",
        description: "Generates a joke for a given topic.",
        parameters: [
          {
            name: "topic",
            type: "string",
            description: "The topic to generate a joke about.",
            required: true,
          },
        ],
        handler: async ({topic}: {topic: string}) => {
          const prompt = ChatPromptTemplate.fromMessages([
            [
              "system",
              "You are a witty comedian. Generate a short, funny joke about the given topic. But make it sound like a pirate joke!",
            ],
            ["user", "Topic: {topic}"],
          ]);
          const chain = prompt.pipe(new ChatOpenAI());
          return chain.stream({ // return directly chain.stream
            topic: topic,
          });
        },
      },
    ]
  }
});

// ... rest of your route definition

```

--------------------------------

### Emit Intermediate State with copilotkit_customize_config (Python)

Source: https://docs.copilotkit.ai/langgraph/tutorials/agent-native-app/step-8-progressive-state-updates

This Python snippet demonstrates how to configure CopilotKit to emit intermediate state during agent execution. It utilizes `copilotkit_customize_config` to specify which parts of the agent's state should be sent to the frontend predictively. The `emit_intermediate_state` property is configured with a list of dictionaries, each defining a `state_key`, `tool`, and `tool_argument` for predictive state rendering. This allows the frontend to display content as it's being generated by the LLM.

```python
from copilotkit.langchain import copilotkit_customize_config, copilotkit_emit_state

# ...
@tool("section_writer", args_schema=SectionWriterInput, return_direct=True)
async def section_writer(research_query, section_title, idx, state):
    """Writes a specific section of a research report based on the query, section title, and provided sources."""

    # ...

    # Define the state keys that we want to emit, pre-created for this tutorial
    content_state = {
        "state_key": f"section_stream.content.{idx}.{section_id}.{section_title}",
        "tool": "WriteSection",
        "tool_argument": "content"
    }
    footer_state = {
        "state_key": f"section_stream.footer.{idx}.{section_id}.{section_title}",
        "tool": "WriteSection",
        "tool_argument": "footer"
    }

    config = copilotkit_customize_config(
        config,
        emit_intermediate_state=[content_state, footer_state]
    )

    # ...

    # The LLM will take this new config and the tool calls
    # we defined will be emitted to the frontend predictively.
    response = await model.bind_tools([WriteSection]).ainvoke(lc_messages, config)

    # ...
```

--------------------------------

### Re-run Agent with State Change Hint in React

Source: https://docs.copilotkit.ai/coagents/shared-state/in-app-agent-write

Illustrates advanced usage of `useCoAgent` in React for re-running the agent with a hint about state changes. The `run` function accepts a callback that provides previous and current states, allowing for context-aware agent re-execution.

```typescript
import { useCoAgent } from "@copilotkit/react-core";
import { TextMessage, MessageRole } from "@copilotkit/runtime-client-gql";  

// ...

function YourMainContent() {
  const { state, setState, run } = useCoAgent<AgentState>({
    name: "sample_agent",
    initialState: { language: "english" }  // optionally provide an initial state
  });

  // setup to be called when some event in the app occurs
  const toggleLanguage = () => {
    const newLanguage = state.language === "english" ? "spanish" : "english";
    setState({ language: newLanguage });

    // re-run the agent and provide a hint about what's changed
    run((
      previousState,
      currentState
    ) => {
      return new TextMessage({
        role: MessageRole.User,
        content: `the language has been updated to ${currentState.language}`,
      });
    });
  };

  return (
    // ...
  );
}
```

--------------------------------

### CopilotTextarea Component

Source: https://docs.copilotkit.ai/reference/components/CopilotTextarea

The CopilotTextarea component is a customizable textarea that provides AI-powered autosuggestions and an inline editor.

```APIDOC
## CopilotTextarea Component API

### Description
An AI-powered textarea component that acts as a drop-in replacement for the standard `<textarea>`, offering enhanced autocomplete features and an inline editor.

### Method
N/A (React Component)

### Endpoint
N/A (React Component)

### Properties

#### Core Properties
- **value** (string) - The initial value of the textarea. Can be controlled via `onValueChange`.
- **onValueChange** ((value: string) => void) - Callback invoked when the value of the textarea changes.
- **onChange** ((event: React.ChangeEvent<HTMLTextAreaElement>) => void) - Callback invoked when a `change` event is triggered on the textarea element.
- **placeholder** (string) - Placeholder text for the textarea.
- **className** (string) - Custom CSS class for the textarea.

#### Autosuggestions Configuration
- **autosuggestionsConfig** (AutosuggestionsConfig) - Required - Configuration settings for the autosuggestions feature.
  - **textareaPurpose** (string) - Required - The purpose of the text area in plain text. Example: "The body of the email response".
  - **chatApiConfigs** (ChatApiConfigs) - The chat API configurations. Must specify at least one of `suggestionsApiConfig` or `insertionApiConfig`.
    - **suggestionsApiConfig** (SuggestionsApiConfig) - Configuration for the suggestions API.
    - **insertionApiConfig** (InsertionApiConfig) - Configuration for the insertion API.

#### Styling Properties
- **placeholderStyle** (React.CSSProperties) - Specifies the CSS styles to apply to the placeholder text.
- **suggestionsStyle** (React.CSSProperties) - Specifies the CSS styles to apply to the suggestions list.
- **hoverMenuClassName** (string) - A class name to apply to the editor popover window.

#### Other Properties
- **disabled** (boolean) - Whether the textarea is disabled. Default is `false`.
- **disableBranding** (boolean) - Determines whether the CopilotKit branding should be disabled. Default is `false`.
- **shortcut** (string) - The shortcut to use to open the editor popover window. Default is `"Cmd-k"`.

### Request Example
```jsx
import { CopilotTextarea } from "@copilotkit/react-textarea";
import "@copilotkit/react-textarea/styles.css";
import { useState } from "react";

export function ExampleComponent() {
  const [text, setText] = useState("");

  return (
    <CopilotTextarea
      className="custom-textarea-class"
      value={text}
      onValueChange={(value: string) => setText(value)}
      placeholder="Enter your text here..."
      autosuggestionsConfig={{
        textareaPurpose: "Provide context or purpose of the textarea.",
        chatApiConfigs: {
          suggestionsApiConfig: {
            maxTokens: 20,
            stop: [".", "?", "!"],
          },
        },
      }}
    />
  );
}
```

### Response
N/A (React Component - handles internal state and callbacks)

### Error Handling
Refer to the specific API configurations (`suggestionsApiConfig`, `insertionApiConfig`) for potential errors related to API calls.
```

--------------------------------

### React (TypeScript): Render CopilotKit Tool Call with useCopilotAction

Source: https://docs.copilotkit.ai/crewai-flows/generative-ui/tool-based

This React (TypeScript) snippet shows how to use the `useCopilotAction` hook from `@copilotkit/react-core` to render a tool call in the UI. The action name must match the tool name. It includes logic to display loading or completion messages based on the tool's status and arguments.

```typescript
import { useCopilotAction } from "@copilotkit/react-core"; 
// ...

const YourMainContent = () => {
  // ...
  useCopilotAction({
    name: "get_weather",
    available: "disabled", // Don't allow the agent or UI to call this tool as its only for rendering
    render: ({ status, args }) => {
      return (
        <p className="text-gray-500 mt-2">
          {status !== "complete" && "Calling weather API..."}
          {status === "complete" &&
            `Called the weather API for ${args.location}.`}
        </p>
      );
    },
  });
  // ...
};

```

--------------------------------

### Python FastAPI App for LlamaIndex Agent

Source: https://docs.copilotkit.ai/llamaindex/shared-state/predictive-state-updates

This Python code sets up a FastAPI application to host a LlamaIndex agent. It includes basic routing, a health check endpoint, and configuration for running the server with uvicorn. This serves as the backend for the agent.

```python
from fastapi import FastAPI
from .routers import agentic_chat_router # Assuming agentic_chat_router is defined elsewhere

app = FastAPI(
    title="LlamaIndex Agent",
    description="A LlamaIndex agent integrated with CopilotKit",
    version="1.0.0"
)

# Include the router
app.include_router(agentic_chat_router)

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy", "agent": "llamaindex"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)
```

--------------------------------

### Format Code with Turborepo

Source: https://docs.copilotkit.ai/agno/contributing/code-contributions

Formats all code in the CopilotKit monorepo according to predefined style guidelines. Run this command before committing your changes.

```bash
turbo run format
```

--------------------------------

### Dynamically Configure Agents in Python Backend

Source: https://docs.copilotkit.ai/direct-to-llm/guides/backend-actions/remote-backend-endpoint

This Python code defines a function `build_agents` that dynamically creates agents. It accesses frontend properties passed via context to configure the `LangGraphAgent`. This function is then used to initialize the `CopilotKitRemoteEndpoint` with a FastAPI server.

```python
def build_agents(context):
    return [
        LangGraphAgent(
            name="some_agent",
            description="This agent does something",
            graph=graph,
            langgraph_config={
                "some_property": context["properties"]["someProperty"]
            }
        )
    ]


app = FastAPI()
sdk = CopilotKitRemoteEndpoint(
    agents=build_agents,
)
```

--------------------------------

### Python Agent with Tool Definition

Source: https://docs.copilotkit.ai/pydantic-ai/generative-ui/backend-tools

Defines a Python agent using Pydantic AI and registers a simple `get_weather` tool that can be called by the LLM. This sets up the backend for tool usage.

```python
from pydantic_ai import Agent

agent = Agent("openai:gpt-4o-mini")


@agent.tool_plain
async def get_weather(location: str = "Everywhere ever") -> str:
    """Get the weather for a given location. Ensure location is fully spelled out."""
    return f"The weather in {location} is sunny."


app = agent.to_ag_ui()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
```

--------------------------------

### Code-Driven Stage Transition in React

Source: https://docs.copilotkit.ai/direct-to-llm/cookbook/state-machine

Demonstrates a programmatic approach to transitioning between stages in a React application using a button click. The `setStage` function is called to update the component's state, triggering a change in the chat's conversational flow. This is useful for deterministic state management.

```javascript
const [stage, setStage] = useState<string>("one");

// ...

<button onClick={() => setStage("two")}>
  Transition to next stage
</button>
```

--------------------------------

### Define and Integrate CopilotKit Action with FastAPI

Source: https://docs.copilotkit.ai/direct-to-llm/guides/backend-actions/remote-backend-endpoint

Defines a backend action (`fetchNameForUserId`) and integrates it into a FastAPI server using CopilotKit's Python SDK. The server is then run using Uvicorn.

```python
from fastapi import FastAPI
from copilotkit.integrations.fastapi import add_fastapi_endpoint
from copilotkit import CopilotKitRemoteEndpoint, Action as CopilotAction

app = FastAPI()

# Define your backend action
async def fetch_name_for_user_id(userId: str):
    # Replace with your database logic
    return {"name": "User_" + userId}

# this is a dummy action for demonstration purposes
action = CopilotAction(
    name="fetchNameForUserId",
    description="Fetches user name from the database for a given ID.",
    parameters=[
        {
            "name": "userId",
            "type": "string",
            "description": "The ID of the user to fetch data for.",
            "required": True,
        }
    ],
    handler=fetch_name_for_user_id
)

# Initialize the CopilotKit SDK
sdk = CopilotKitRemoteEndpoint(actions=[action]) 

# Add the CopilotKit endpoint to your FastAPI app
add_fastapi_endpoint(app, sdk, "/copilotkit_remote") 

def main():
    """Run the uvicorn server."""
    import uvicorn
    uvicorn.run("server:app", host="0.0.0.0", port=8000, reload=True)

if __name__ == "__main__":
    main()
```

--------------------------------

### Python Agent with Tool Definition for CopilotKit

Source: https://docs.copilotkit.ai/llamaindex/generative-ui/backend-tools

This Python code defines a FastAPI application with an agent that can call a `getWeather` tool. It uses LlamaIndex for LLM integration and sets up the AG-UI workflow router, passing the `getWeather` function as a backend tool. This allows CopilotKit to recognize and potentially render the tool call in the frontend.

```python
from fastapi import FastAPI
from llama_index.llms.openai import OpenAI
from llama_index.protocols.ag_ui.router import get_ag_ui_workflow_router

def getWeather(location: str) -> str:
    """Get the weather for a given location."""
    return f"The weather in {location} is sunny and 70 degrees."

# Initialize the LLM
llm = OpenAI(model="gpt-4o")

# Create the AG-UI workflow router
agentic_chat_router = get_ag_ui_workflow_router(
    llm=llm,
    # These are the tools that only have a render function in the frontend
    backend_tools=[getWeather],
    system_prompt="You are a helpful AI assistant with with access to various tools and capabilities.",
)

# Create FastAPI app
app = FastAPI(
    title="LlamaIndex Agent",
    description="A LlamaIndex agent integrated with CopilotKit",
    version="1.0.0"
)

# Include the router
app.include_router(agentic_chat_router)

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy", "agent": "llamaindex"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)

```

--------------------------------

### Implement Tool-Based Predictive State Updates (Python)

Source: https://docs.copilotkit.ai/adk/shared-state/predictive-state-updates

This Python code demonstrates how to implement predictive state updates using a tool-based approach. It defines a `step_progress` tool that updates the agent's state with observed steps and integrates it into a FastAPI application using CopilotKit and ADK.

```python
from typing import Dict, List
from fastapi import FastAPI
from pydantic import BaseModel
from ag_ui_adk import ADKAgent, add_adk_fastapi_endpoint
from google.adk.agents import LlmAgent
from google.adk.tools import ToolContext


class AgentState(BaseModel):
    """State for the agent."""
    observed_steps: List[str] = []


def step_progress(tool_context: ToolContext, steps: List[str]) -> Dict[str, str]:
    """Reports the current progress steps.

    Args:
        tool_context (ToolContext): The tool context for accessing state.
        steps (List[str]): The list of steps completed so far.

    Returns:
        Dict[str, str]: A dictionary indicating the progress was received.
    """
    tool_context.state["observed_steps"] = steps
    return {"status": "success", "message": "Progress received."}


agent = LlmAgent(
    name="my_agent",
    model="gemini-2.5-flash",
    instruction="""
    You are a task performer. When given a task, break it down into steps
    and report your progress using the step_progress tool after completing each step.
    """,
    tools=[step_progress],
)

adk_agent = ADKAgent(
    adk_agent=agent,
    app_name="demo_app",
    user_id="demo_user",
    session_timeout_seconds=3600,
    use_in_memory_services=True,
)

app = FastAPI()
add_adk_fastapi_endpoint(app, adk_agent, path="/")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

--------------------------------

### Subscribe to Agent Events with subscribe Method

Source: https://docs.copilotkit.ai/reference/hooks/useAgent

Illustrates how to subscribe to various agent events, such as custom events, run start/end, state changes, and message changes, using the `subscribe` method. The method returns an `unsubscribe` function to clean up the subscription.

```javascript
const { unsubscribe } = agent.subscribe({
  onCustomEvent: ({ event }) => {
    console.log(event.name, event.value);
  }
});

// Cleanup
unsubscribe();
```

--------------------------------

### Customize Markdown Rendering with Custom Components in React

Source: https://docs.copilotkit.ai/crewai-crews/custom-look-and-feel/markdown-rendering

This snippet demonstrates how to provide custom renderers for markdown tags within CopilotKit's assistant messages. It allows for the creation of custom UI elements, like a 'reference-chip' component, which can display linked information. Dependencies include '@copilotkit/react-core' and '@copilotkit/react-ui'. It takes custom markdown tag renderers as input and outputs a CopilotKit component with customized rendering.

```jsx
import { CopilotKit } from "@copilotkit/react-core";
import { CopilotSidebar, ComponentsMap } from "@copilotkit/react-ui";
import "@copilotkit/react-ui/styles.css";
import "./styles.css";
import { LinkIcon } from "@heroicons/react/24/solid"; // Assuming LinkIcon is available

function YourComponent() {
    const customMarkdownTagRenderers: ComponentsMap<{ "reference-chip": { href: string } }> = {
        // You can make up your own tags, or use existing, valid HTML ones!
        "reference-chip": ({ children, href }) => {
            return (
                <a
                href={href}
                target="_blank"
                rel="noopener noreferrer"
                className="w-fit border rounded-xl py-1 px-2 text-xs" // Classes list trimmed for brevity
                >
                    {children}
                    <LinkIcon className="w-3.5 h-3.5" />
                </a>
            );
        },
    };

    return (
        <CopilotKit>
          <CopilotSidebar
            // For demonstration, we'll force the LLM to return our reference chip in every message
            instructions=""
            markdownTagRenderers={customMarkdownTagRenderers}
          />
        </CopilotKit>
    )
}
```

--------------------------------

### Configure A2UI Message Renderer in React

Source: https://docs.copilotkit.ai/a2a/generative-ui

This snippet demonstrates how to set up the CopilotKitProvider to render A2UI messages in a React application. It imports the necessary components, creates an A2UI message renderer with a custom theme, and passes it to the CopilotKitProvider. Ensure 'use client' directive is present for client-side rendering.

```typescript
"use client";

import { CopilotChat, CopilotKitProvider } from "@copilotkitnext/react";
import { createA2UIMessageRenderer } from "@copilotkitnext/a2ui-renderer";
import { theme } from "./theme";

// Disable static optimization for this page
export const dynamic = "force-dynamic";

const A2UIMessageRenderer = createA2UIMessageRenderer({ theme });

export default function Home() {
  return (
    <CopilotKitProvider
      runtimeUrl="/api/copilotkit"
      showDevConsole="auto"
      renderActivityMessages={[A2UIMessageRenderer]}
    >
      <main
        className="flex min-h-screen flex-1 flex-col overflow-hidden"
        style={{ minHeight: "100dvh" }}
      >
        <Chat />
      </main>
    </CopilotKitProvider>
  );
}

function Chat() {
  return (
    <div className="flex flex-1 flex-col overflow-hidden">
      <CopilotChat style={{ flex: 1, minHeight: "100%" }} />
    </div>
  );
}

```

--------------------------------

### Reinstall Dependencies After Unlinking (Your Project)

Source: https://docs.copilotkit.ai/crewai-flows/contributing/code-contributions/package-linking

Reinstalls project dependencies using pnpm after unlinking global packages. This ensures your project uses the officially published versions of the packages.

```bash
pnpm install

```

--------------------------------

### Provide Custom Markdown Tag Renderers with CopilotKit (React)

Source: https://docs.copilotkit.ai/pydantic-ai/custom-look-and-feel/markdown-rendering

This snippet demonstrates how to provide custom renderers for markdown tags within CopilotKit's assistant messages. It allows for the creation of custom UI elements, such as a 'reference-chip', by defining a `ComponentsMap`. This is useful for enriching assistant responses with interactive components.

```jsx
import { CopilotKit } from "@copilotkit/react-core";
import { CopilotSidebar, ComponentsMap } from "@copilotkit/react-ui";
import "@copilotkit/react-ui/styles.css";
import "./styles.css";
import { LinkIcon } from "@heroicons/react/24/outline";

function YourComponent() {
    const customMarkdownTagRenderers: ComponentsMap<{ "reference-chip": { href: string } }> = {
        // You can make up your own tags, or use existing, valid HTML ones!
        "reference-chip": ({ children, href }) => {
            return (
                <a
                href={href}
                target="_blank"
                rel="noopener noreferrer"
                className="w-fit border rounded-xl py-1 px-2 text-xs" // Classes list trimmed for brevity
                >
                    {children}
                    <LinkIcon className="w-3.5 h-3.5" />
                </a>
            );
        },
    };

    return (
        <CopilotKit>
          <CopilotSidebar
            // For demonstration, we'll force the LLM to return our reference chip in every message
            instructions={`
                You are a helpful assistant.
                End each message with a reference chip,
                like so: <reference-chip href={href}>{title}</reference-chip>
            `}
            markdownTagRenderers={customMarkdownTagRenderers}
          />
        </CopilotKit>
    )
}
```

--------------------------------

### Define and Render Custom Component with useCopilotAction in React

Source: https://docs.copilotkit.ai/adk/premium/headless-ui

This snippet shows how to define a custom action using `useCopilotAction` in React. It specifies a handler function and a render function to display custom UI based on the action's result, arguments, and status. This is useful for integrating custom components triggered by Copilot actions.

```typescript
import { useCopilotAction } from "@copilotkit/react-core";

export const Chat = () => {
  // ...

  // Define an action that will show a custom component
  useCopilotAction({
    name: "showCustomComponent",
    // Handle the tool on the frontend
    handler: () => {
      return "Foo, Bar, Baz";
    },
    // Render a custom component for the underlying data
    render: ({ result, args, status}) => {
      return <div style={{
        backgroundColor: "red",
        padding: "10px",
        borderRadius: "5px",
      }}>
        <p>Custom component</p>
        <p>Result: {result}</p>
        <p>Args: {JSON.stringify(args)}</p>
        <p>Status: {status}</p>
      </div>;
    }
  });

  // ...

  return <div>
    {messages.map((message) => (
      <p key={message.id}>
        {message.role === "user" ? "User: " : "Assistant: "}
        {message.content}
        {/* Render the generative UI if it exists */}
        {message.role === "assistant" && message.generativeUI?.()}
      </p>
    ))}
  </div>
};
```

--------------------------------

### Define a Weather Information Tool (TypeScript)

Source: https://docs.copilotkit.ai/mastra/generative-ui/backend-tools

This snippet defines a reusable tool for fetching weather information. It uses Zod for input schema validation and specifies a function to execute the tool's logic. This tool can be integrated into an agent.

```typescript
import { createTool } from "@mastra/core/tools";
import { z } from "zod";

export const weatherInfo = createTool({
  id: "weatherInfo",
  inputSchema: z.object({
    location: z.string(),
  }),
  description: `Fetches the current weather information for a given location`,
  execute: async ({ context: { location } }) => {
    // Tool logic here (e.g., API call)
    console.log("Using tool to fetch weather information for", location);
    return { temperature: 20, conditions: "Sunny" }; // Example return
  },
});
```

--------------------------------

### Implement State Machine Chat Component in React

Source: https://docs.copilotkit.ai/direct-to-llm/cookbook/state-machine

This React component demonstrates how to implement a state machine for managing different stages of a chat interaction. It utilizes CopilotKit hooks to track stage and user context, integrating a CopilotChat UI. Dependencies include React hooks and CopilotKit core and UI packages.

```javascript
import { useState } from "react";
import { CopilotKit, useCopilotReadable } from "@copilotkit/react-core";
import { CopilotChat } from "@copilotkit/react-ui";

// ...

function StateMachineChat() {
  // Track the current stage and user's name
  const [stage, setStage] = useState<string>("one");
  const [name, setName] = useState<string>("");

  // Readable context available across all stages
  useCopilotReadable({
    description: "User's name",
    value: name,
  }, [name])

  // Initialize all stages with their required props
  useStageOne(stage, setStage, setName);
  useStageTwo(stage);
  // any additional stages...

  return (
    <CopilotKit>
      <CopilotChat/>
    </CopilotKit>
  )
}
```

--------------------------------

### Manually Emit Message in Python LangGraph Agent

Source: https://docs.copilotkit.ai/langgraph/advanced/emit-messages

Demonstrates how to manually emit a message from within a LangGraph agent's node execution using Python. This allows for real-time user feedback during long-running tasks.

```python
from langchain_core.messages import SystemMessage, AIMessage
from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableConfig
from copilotkit.langgraph import copilotkit_emit_message 
import asyncio

# Assuming AgentState and END are defined elsewhere
# Example placeholder for AgentState and END
class AgentState:
    def __init__(self, messages):
        self.messages = messages

END = "end"

async def chat_node(state: AgentState, config: RunnableConfig):
    model = ChatOpenAI(model="gpt-4o")

    intermediate_message = "Thinking really hard..."
    await copilotkit_emit_message(config, intermediate_message)

    # simulate a long running task
    await asyncio.sleep(2)

    response = await model.ainvoke([
        SystemMessage(content="You are a helpful assistant."),
        *state.messages
    ], config)

    # Assuming Command is a class that handles goto and update
    # Example placeholder for Command
    class Command:
        def __init__(self, goto, update):
            self.goto = goto
            self.update = update

    return Command(
        goto=END,
        update={
            # Make sure to include the emitted message in the messages history #
            "messages": [AIMessage(content=intermediate_message), response]
        }
    )
```

--------------------------------

### Markdown Paragraph Styles (Light)

Source: https://docs.copilotkit.ai/a2a/generative-ui/declarative-a2ui

Extracts and applies the CSS class names defined in `pLight` to style paragraphs within markdown content. This ensures consistent paragraph appearance derived from the light theme.

```javascript
[
  "layout-w-100",
  "typography-f-sf",
  "typography-v-r",
  "typography-w-400",
  "typography-sz-bm",
  "color-c-n100",
  "layout-p-0",
  "layout-m-0"
]
```

--------------------------------

### Add CopilotKit MCP Server to Claude Code (CLI)

Source: https://docs.copilotkit.ai/langgraph/vibe-coding-mcp

Integrate the CopilotKit MCP server into Claude Code using the command-line interface. This command adds the server with SSE transport, making CopilotKit's tools available within Claude Code for development assistance. It also shows expected output for successful addition and verification.

```bash
claude mcp add --transport sse copilotkit-mcp https://mcp.copilotkit.ai/sse

# Expected Output:
# Added SSE MCP server copilotkit-mcp with URL: https://mcp.copilotkit.ai/sse to local config
# File modified: /home/[username]/.claude.json [project: /path/to/your/project]

# Verify Connection
claude mcp list

# Expected Output:
# Checking MCP server health...
# 
# copilotkit-mcp: https://mcp.copilotkit.ai/sse (SSE) - ✓ Connected

# Management Commands:
# View server details
# claude mcp get copilotkit-mcp

# Remove server if needed
# claude mcp remove copilotkit-mcp -s local
```

--------------------------------

### Video Component Styling

Source: https://docs.copilotkit.ai/a2a/generative-ui

Specifies the styling for the Video component, applying border radius and layout properties for centering and responsiveness.

```javascript
{
  "border-br-5": true,
  "layout-el-cv": true
}
```

--------------------------------

### Set CopilotKit Environment Variables

Source: https://docs.copilotkit.ai/mastra/premium/observability

Configure your environment variables to include your CopilotKit license key or API key. These keys are essential for authenticating your application with CopilotKit services and enabling premium features like observability.

```bash
NEXT_PUBLIC_COPILIT_LICENSE_KEY=ck_pub_your_key_here
# OR
NEXT_PUBLIC_COPILIT_API_KEY=ck_pub_your_key_here
```

--------------------------------

### Render Agent State in Chat UI with useCoAgentStateRender

Source: https://docs.copilotkit.ai/crewai-flows/shared-state/in-app-agent-read

Illustrates how to use the `useCoAgentStateRender` hook to display agent state within the chat interface. This allows for in-context feedback to the user as the agent's state changes.

```typescript
import { useCoAgentStateRender } from "@copilotkit/react-core"; 

// Define the agent state type, should match the actual state of your agent
type AgentState = {
  language: "english" | "spanish";
};

function YourMainContent() {
  // ...
  useCoAgentStateRender({
    name: "sample_agent",
    render: ({ state }) => {
      if (!state.language) return null;
      return <div>Language: {state.language}</div>;
    },
  });
  // ...
}
```

--------------------------------

### Implement Frontend Tool Handler with useFrontendTool (TypeScript/React)

Source: https://docs.copilotkit.ai/aws-strands/frontend-actions

Creates a frontend tool handler using the `useFrontendTool` hook from CopilotKit's React core. This hook registers the tool on the client-side, matching the name defined in the Strands agent. The `handler` function executes the tool's logic, in this case, updating a React state variable for the background color.

```typescript
"use client";

import { useFrontendTool } from "@copilotkit/react-core"; 
import { CopilotSidebar, CopilotKitCSSProperties } from "@copilotkit/react-ui";
import { useState } from "react";

export default function Page() {
  const [background, setBackground] = useState("#6366f1");

  useFrontendTool({
    name: "change_background",
    description: "Change the background color of the chat.",
    parameters: [
      {
        name: "background",
        type: "string",
        description: "The background color or gradient. Prefer gradients.",
        required: true,
      },
    ],
    handler: async ({ background }) => {
      setBackground(background);
      return `Background changed to ${background}`;
    },
  });

  return (
    <main
      style={{
        background,
        transition: "background 0.3s ease",
      }}
      className="h-screen"
    >
      <CopilotSidebar />
    </main>
  );
}
```

--------------------------------

### Import CopilotKit Textarea Styles

Source: https://docs.copilotkit.ai/direct-to-llm/guides/copilot-textarea

Imports the default styles for the CopilotTextarea component in your root layout file (e.g., layout.tsx). These styles ensure the component renders correctly.

```typescript
import "@copilotkit/react-textarea/styles.css";
```

--------------------------------

### Headless UI: useCopilotChat Hook for Customization

Source: https://docs.copilotkit.ai/adk/agentic-chat-ui

The `useCopilotChat` hook from CopilotKit's core package provides a headless UI solution. This allows for deep customizability of the chat interface, enabling developers to build entirely custom UIs while leveraging CopilotKit's backend capabilities. It requires integration with runtime client packages.

```jsx
import { useCopilotChat } from "@copilotkit/react-core";
import { Role, TextMessage } from "@copilotkit/runtime-client-gql";

export function CustomChatInterface() {
  const {
    visibleMessages,
    appendMessage,
    setMessages,
    deleteMessage,
    reloadMessages,
    stopGeneration,
    isLoading,
  } = useCopilotChat();

  const sendMessage = (content: string) => {
    appendMessage(new TextMessage({ content, role: Role.User }));
  };

  return (
    <div>
      {/* Implement your custom chat UI here */}
    </div>
  );
}
```

--------------------------------

### Integrate CopilotKit useCoAgent Hook in React (TypeScript)

Source: https://docs.copilotkit.ai/langgraph/tutorials/agent-native-app/step-6-shared-state

Demonstrates integrating the useCoAgent hook from CopilotKit into a React component to manage and synchronize LangGraph agent state. It shows how to define the agent's state type, specify the agent's name, and provide initial state.

```typescript
// ...
import { useCoAgent } from "@copilotkit/react-core"; 
// ...

interface ResearchContextType {
    state: ResearchState;
    setResearchState: (newState: ResearchState | ((prevState: ResearchState) => ResearchState)) => void
    sourcesModalOpen: boolean
    setSourcesModalOpen: (open: boolean) => void
    runAgent: () => void
}

const ResearchContext = createContext<ResearchContextType | undefined>(undefined)

export function ResearchProvider({ children }: { children: ReactNode }) {
    const [sourcesModalOpen, setSourcesModalOpen] = useState<boolean>(false)
    const { state, setState, run } = useCoAgent<ResearchState>({
        name: 'agent',
        initialState: {},
    });
    const [state, setState] = useState<ResearchState>({} as ResearchState) 

    // ...

    return (
        <ResearchContext.Provider 
            value={{
              state, 
              setResearchState: setState as ResearchContextType['setResearchState'], 
              setSourcesModalOpen, 
              sourcesModalOpen, 
              runAgent: run  
              runAgent: () => {} 
            }}>
            {children}
        </ResearchContext.Provider>
    )
}

export function useResearch() {
    const context = useContext(ResearchContext)
    if (context === undefined) {
        throw new Error('useResearch must be used within a ResearchProvider')
    }
    return context
}
```

--------------------------------

### Add Dynamic Actions to CopilotKit SDK

Source: https://docs.copilotkit.ai/reference/sdk/python/RemoteEndpoints

Shows how to dynamically generate actions based on context. This allows for parameterization of action handlers and conditional availability of actions.

```python
from copilotkit import CopilotKitRemoteEndpoint, Action

# Assume make_greet_user_handler and is_admin are defined elsewhere

# Example 1: Parameterized action handler
sdk_dynamic_params = CopilotKitRemoteEndpoint(
    actions=lambda context: [
        Action(
            name="greet_user",
            handler=make_greet_user_handler(context["properties"]["name"]),
            description="Greet the user"
        )
    ]
)

# Example 2: Conditionally available actions
sdk_conditional = CopilotKitRemoteEndpoint(
    actions=lambda context: (
        [action_a, action_b] if is_admin(context["properties"]["token"]) else [action_a]
    )
)
```

--------------------------------

### Accessing and Updating Agent State with useCoAgent

Source: https://docs.copilotkit.ai/reference/hooks/useCoAgent

Illustrates how to access and update the state of an agent using the properties returned by the useCoAgent hook. This allows for creating interactive UIs where state changes are reflected in both the application and the agent.

```javascript
const {
  name,
  nodeName,
  state,
  setState,
  running,
  start,
  stop,
  run,
} = agent;

// Example of using state and setState in a component:
const {
  state: componentState,
  setState: setComponentState,
} = useCoAgent<AgentState>({
  name: "my-agent",
  initialState: {
    count: 0,
  },
});

return (
  <div>
    <p>Count: {componentState.count}</p>
    <button onClick={() => setComponentState({ count: componentState.count + 1 }) }>
      Increment
    </button>
  </div>
);

```

--------------------------------

### Headless UI: Custom Chat Interface with useCopilotChat (React)

Source: https://docs.copilotkit.ai/llamaindex/agentic-chat-ui

The `useCopilotChat` hook from `@copilotkit/react-core` allows for fully custom headless UI implementations. This provides maximum flexibility to build any chat interface, mirroring or extending the functionality of the built-in components. It exposes methods for managing messages and chat state.

```jsx
import { useCopilotChat } from "@copilotkit/react-core";
import { Role, TextMessage } from "@copilotkit/runtime-client-gql";

export function CustomChatInterface() {
  const { 
    visibleMessages,
    appendMessage,
    setMessages,
    deleteMessage,
    reloadMessages,
    stopGeneration,
    isLoading,
  } = useCopilotChat();

  const sendMessage = (content: string) => {
    appendMessage(new TextMessage({ content, role: Role.User }));
  };

  return (
    <div>
      {/* Implement your custom chat UI here */}
    </div>
  );
}
```

--------------------------------

### Define a LangGraphAgent with CopilotKit

Source: https://docs.copilotkit.ai/reference/sdk/python/LangGraphAgent

Demonstrates how to define a LangGraphAgent for use with CopilotKit. Agents require a 'name' and a 'graph' property. An optional 'description' can be provided for dynamic request routing by CopilotKit.

```python
from copilotkit import LangGraphAgent

LangGraphAgent(
    name="email_agent",
    description="This agent sends emails",
    graph=graph,
)
```

--------------------------------

### Configure CopilotKit for Development Environment

Source: https://docs.copilotkit.ai/troubleshooting/observability-connectors

This snippet shows how to configure CopilotKit for local development. It enables the developer console for faster iteration and includes basic error logging. Ensure the `runtimeUrl` points to your local CopilotKit API endpoint.

```jsx
<CopilotKit
  runtimeUrl="http://localhost:3000/api/copilotkit"
  publicApiKey={process.env.NEXT_PUBLIC_COPILOTKIT_API_KEY} // For observability
  showDevConsole={true} // Visual errors for fast iteration
  onError={(errorEvent) => {
    // Lightweight console logging in dev
    console.log("CopilotKit Event:", errorEvent);
  }}
>
  {/* Your app */}
</CopilotKit>
```

--------------------------------

### Customize CopilotKit Config for Tool Calls

Source: https://docs.copilotkit.ai/coagents/tutorials/ai-travel-app/step-6-human-in-the-loop

This Python snippet demonstrates how to customize the CopilotKit configuration to emit specific tool calls for handling chat operations. It ensures that only designated tool calls are processed, preventing unintended actions.

```python
from copilotkit.langchain import copilotkit_customize_config

async def chat_node(state: AgentState, config: RunnableConfig):
    """Handle chat operations"""
    config = copilotkit_customize_config(
        config,
        emit_tool_calls=["add_trips", "update_trips", "delete_trips"],
    )
    # ... other chat logic
```

--------------------------------

### React: Render Tool Call with useCopilotAction

Source: https://docs.copilotkit.ai/crewai-crews/generative-ui/tool-based

This code snippet demonstrates how to use the `useCopilotAction` hook to render a specific tool call in a React component. It defines the tool name, parameters, and a custom render function. The render function displays the tool call arguments and status in the UI.

```typescript
import { useCopilotAction } from "@copilotkit/react-core"; 
// ...

const YourMainContent = () => {
  // ...
  useCopilotAction({
    name: "research_crew",
    parameters: [
      {
        name: "topic",
      },
      {
        name: "current_year",
      },
    ],
    render({ args, status }) {
      return (
        <div className="m-4 p-4 bg-gray-100 rounded shadow">
          <h1 className="text-center text-sm">
            Researching {args.topic} in {args.current_year}{" "}
            {status == "complete" ? "✅" : "⏳"}
          </h1>
        </div>
      );
    },
  });
  // ...
};

```

--------------------------------

### Define Backend Action with CopilotRuntime in TypeScript

Source: https://docs.copilotkit.ai/direct-to-llm/guides/connect-your-data/backend

This snippet shows how to configure CopilotRuntime in TypeScript to define backend actions. It exposes a 'fetchNameForUserId' action that takes a userId and simulates fetching user data from a database. The action is securely bound as a tool for the LLM, and the 'actions' generator can conditionally expose actions based on frontend properties or URL.

```typescript
const runtime = new CopilotRuntime({
  actions: ({properties, url}) => {
    // You can use the input parameters to the actions generator to expose different backend actions to the Copilot at different times: 
    // `url` is the current URL on the frontend application.
    // `properties` contains custom properties you can pass from the frontend application.
    
    return [
      {
        name: "fetchNameForUserId",
        description: "Fetches user name from the database for a given ID.",
        parameters: [
          {
            name: "userId",
            type: "string",
            description: "The ID of the user to fetch data for.",
            required: true,
          },
        ],
        handler: async ({userId}: {userId: string}) => {
          // do something with the userId
          // return the user data
          const simulateDatabaseCall = async (userId: string) => { return { name: "Darth Doe" } } 
          return await simulateDatabaseCall(userId)
        },
      },
    ]
  }
});
```

--------------------------------

### Define and Render Tool Calls with TypeScript

Source: https://docs.copilotkit.ai/agno/use-agent-hook

Demonstrates how to define custom renderers for agent tool calls using `defineToolCallRenderer` and then register these renderers with CopilotKit. This allows for custom UI elements when specific tools are invoked by the agent. It requires `@copilotkit/react-core/v2`.

```typescript
import { defineToolCallRenderer } from "@copilotkit/react-core/v2";

export const weatherToolRender = defineToolCallRenderer({
  name: "get_weather",
  render: ({ args, status }) => {
    return <WeatherCard location={args.location} status={status} />;
  },
});

function WeatherCard({ location, status }: { location?: string; status: string }) {
  return (
    <div className="rounded-lg border p-6 shadow-sm">
      <h3 className="text-xl font-semibold">Weather in {location}</h3>
      <div className="mt-4">
        <span className="text-5xl font-light">70°F</span>
      </div>
      {status === "executing" && <div className="spinner">Loading...</div>}
    </div>
  );
}
```

```typescript
import { CopilotKit } from "@copilotkit/react-core";
import { weatherToolRender } from "./components/weather-tool";

export default function RootLayout({ children }) {
  return (
    <CopilotKit
      runtimeUrl="/api/copilotkit"
      renderToolCalls={[weatherToolRender]}
    >
      {children}
    </CopilotKit>
  );
}
```

--------------------------------

### Enable CopilotKit Development Console (React)

Source: https://docs.copilotkit.ai/adk/troubleshooting/error-debugging

This snippet demonstrates how to enable the development console within your React application using CopilotKit. The console provides visual error display for local development and requires no API keys. Ensure `showDevConsole` is set to `true` to activate it. Avoid enabling this in production environments as it may expose sensitive error details.

```javascript
import { CopilotKit } from "@copilotkit/react-core";

export default function App() {
  return (
    <CopilotKit
      runtimeUrl="<your-runtime-url>"
      showDevConsole={true} 
    >
      {/* Your app */}
    </CopilotKit>
  );
}
```

--------------------------------

### Configure CopilotKit to Emit Intermediate State

Source: https://docs.copilotkit.ai/langgraph/tutorials/ai-travel-app/step-5-stream-progress

Configures a LangGraph agent's node (`search_node`) to emit intermediate state using CopilotKit. This involves customizing the CopilotKit configuration to specify which state keys should be streamed, linking them to specific tools and arguments.

```python
# ...
from copilotkit.langgraph import copilotkit_emit_state, copilotkit_customize_config 

async def search_node(state: AgentState, config: RunnableConfig):
    """
    The search node is responsible for searching the for places.
    """
    ai_message = cast(AIMessage, state["messages"][-1])

    config = copilotkit_customize_config(
        config,
        emit_intermediate_state=[
            {
                "state_key": "search_progress",
                "tool": "search_for_places",
                "tool_argument": "search_progress",
            }
        ],
    )

    # ...
```

--------------------------------

### Use Default Tool Rendering in React (CopilotKit)

Source: https://docs.copilotkit.ai/agno/generative-ui/backend-tools

This React code snippet shows how to implement a fallback UI for any tool calls that do not have a specific `useRenderToolCall` defined. The `useDefaultTool` hook allows for a generic renderer that displays the tool's name, status, and result (if available), formatted as a JSON string.

```typescript
import { useDefaultTool } from "@copilotkit/react-core"; 
// ...

const YourMainContent = () => {
  // ...
  useDefaultTool({
    render: ({ name, args, status, result }) => {
      return (
        <div style={{ color: "black" }}>
          <span>
            {status === "complete" ? "✓" : "⏳"}
            {name}
          </span>
          {status === "complete" && result && (
            <pre>{JSON.stringify(result, null, 2)}</pre>
          )}
        </div>
      );
    },
  });
  // ...
}
```

--------------------------------

### Emit Predictive State Updates in LangGraph - Python

Source: https://docs.copilotkit.ai/coagents/shared-state/predictive-state-updates

Demonstrates emitting predictive state updates within a LangGraph agent node. It simulates a long-running task by updating 'observed_steps' and emitting state changes.

```python
from copilotkit.langgraph import copilotkit_emit_state 
# ...
async def chat_node(state: AgentState, config: RunnableConfig) -> Command[Literal["cpk_action_node", "tool_node", "__end__"]]:
    # ...

    # Simulate executing steps one by one
    steps = [
        "Analyzing input data...",
        "Identifying key patterns...",
        "Generating recommendations...",
        "Formatting final output..."
    ]
    
    for step in steps:
        self.state["observed_steps"] = self.state.get("observed_steps", []) + [step]
        await copilotkit_emit_state(config, state) 
        await asyncio.sleep(1)

    # ...

```

--------------------------------

### Customize Window Component in Copilot UI

Source: https://docs.copilotkit.ai/llamaindex/custom-look-and-feel/bring-your-own-components

This snippet illustrates how to customize the main chat window component to resemble a traditional modal. It involves applying specific CSS classes for styling. Requires React and CSS knowledge.

```tsx
import { Window } from "@copilotkit/react-ui";

function CustomWindow(props: WindowProps) {
  return (
    <Window
      {...props}
      className="fixed inset-0 bg-white bg-opacity-50 flex items-center justify-center z-50"
    />
  );
}

```

--------------------------------

### Using `useCoAgent` Hook for React State Synchronization

Source: https://docs.copilotkit.ai/langgraph/tutorials/ai-travel-app/step-4-integrate-the-agent

This snippet demonstrates how to use the `useCoAgent` hook to synchronize React state with a LangGraph agent. It shows how to define the agent's state shape using generics and pass configuration options like name and initial state. Ensure the generic type matches the LangGraph agent's state structure for proper functionality.

```typescript
// ...
import { Trip, Place, AgentState, defaultTrips} from "@/lib/trips"; 
import { useCoAgent } from "@copilotkit/react-core"; 

export const TripsProvider = ({ children }: { children: ReactNode }) => {
  const [state, setState] = useState<{ trips: Trip[], selected_trip_id: string | null }>({
    trips: defaultTrips,
    selected_trip_id: defaultTrips && defaultTrips[0] ? defaultTrips[0].id : null
  });
  const { state, setState } = useCoAgent<AgentState>({
    name: "travel",
    initialState: {
      trips: defaultTrips,
      selected_trip_id: defaultTrips[0].id,
    },
  });

  // ...

```

--------------------------------

### Define `useCopilotAction` for Sending Messages to A2A Agents

Source: https://docs.copilotkit.ai/a2a-protocol

This snippet demonstrates how to use the `useCopilotAction` hook to define a frontend action named `send_message_to_a2a_agent`. It specifies the action's parameters (`agentName`, `task`) and defines how to render related messages using `MessageToA2A` and `MessageFromA2A` components. The `available` property is set to 'frontend', indicating this action is initiated from the client-side.

```typescript
import { useCopilotAction } from "@copilotkit/react-core"
import { Markdown } from "@copilotkit/react-ui"

function YourMainContent() {
  // ...

  useCopilotAction({
    name: "send_message_to_a2a_agent",
    description: "Sends a message to an A2A agent",
    available: "frontend",
    parameters: [
      {
        name: "agentName",
        type: "string",
        description: "The name of the A2A agent to send the message to",
      },
      {
        name: "task",
        type: "string",
        description: "The message to send to the A2A agent",
      },
    ],
    render: (actionRenderProps) => {
      return (
        <>
          <MessageToA2A {...actionRenderProps} />
          <MessageFromA2A {...actionRenderProps} />
        </>
      );
    },
  });


  // ...
}
```

--------------------------------

### Frontend: Pass Authentication Token via Properties

Source: https://docs.copilotkit.ai/langgraph/auth

This snippet demonstrates how to pass an authentication token from the frontend to CopilotKit using the `properties` prop. This token is forwarded as a Bearer token to the backend. It's essential for establishing a secure connection between the client and the agent.

```jsx
<CopilotKit
  runtimeUrl="/api/copilotkit"
  properties={{
    authorization: userToken, // Forwarded as Bearer token
  }}
>
  <YourApp />
</CopilotKit>
```

--------------------------------

### Add Task to React State via Frontend Tool

Source: https://docs.copilotkit.ai/aws-strands/frontend-actions

Demonstrates how to use the `useFrontendTool` hook to create a frontend tool named `add_task`. This tool accepts a 'task' string, updates the React component's 'tasks' state, and returns a confirmation message. It requires the `@copilotkit/react-core` and `react` libraries.

```typescript
"use client";

import { useFrontendTool } from "@copilotkit/react-core";
import { useState } from "react";

export default function Page() {
  const [tasks, setTasks] = useState<string[]>([]);

  useFrontendTool({
    name: "add_task",
    description: "Add a task to the todo list",
    parameters: [
      {
        name: "task",
        type: "string",
        description: "The task to add",
        required: true,
      },
    ],
    handler: async ({ task }) => {
      setTasks((prev) => [...prev, task]);
      return `Added task: ${task}`;
    },
  });

  return (
    <div>
      <h1>Todo List</h1>
      <ul>
        {tasks.map((task, i) => (
          <li key={i}>{task}</li>
        ))}
      </ul>
    </div>
  );
}

```

--------------------------------

### Define a Weather Tool for Strands Agent (Python)

Source: https://docs.copilotkit.ai/aws-strands/generative-ui/backend-tools

This Python code defines a 'get_weather' tool using the Strands framework. The tool takes a location as input and returns simulated weather data. It's then integrated into a Strands agent and wrapped for AG-UI integration, setting up a FastAPI application.

```python
import os
from strands import Agent, tool
from strands.models.openai import OpenAIModel
from ag_ui_strands import StrandsAgent, create_strands_app

@tool
def get_weather(location: str) -> dict:
    """
    Get weather information for a location.

    Args:
        location: The location to get weather for

    Returns:
        Weather data with temperature and conditions
    """
    # Simulate weather data (in production, call a real weather API)
    return {
        "temperature": 72,
        "conditions": "sunny",
        "humidity": 45,
        "wind_speed": 8
    }

# Setup your Strands agent
api_key = os.getenv("OPENAI_API_KEY", "")
model = OpenAIModel(
    client_args={"api_key": api_key},
    model_id="gpt-4o",
)

agent = Agent(
    model=model,
    system_prompt="You are a helpful assistant that can get weather information.",
    tools=[get_weather],  
)

# Wrap with AG-UI integration
agui_agent = StrandsAgent(
    agent=agent,
    name="weather_agent",
    description="A helpful weather assistant",
)

# Create the FastAPI app
app = create_strands_app(agui_agent, "/")

```

--------------------------------

### Emit Tool Calls for Frontend Interaction

Source: https://docs.copilotkit.ai/coagents/tutorials/ai-travel-app/step-6-human-in-the-loop

This Python code snippet is part of the `chat_node` in `chat.py`. Its purpose is to emit the tool calls requested by the agent. This emission is crucial for the frontend to receive the breakpoint information and present the user with options to approve or reject the actions.

```python
from copilotkit.langchain import copilotkit_emit_message 

# ...
async def perform_trips_node(state: AgentState, config: RunnableConfig):
    """Execute trip operations"""
    ai_message = cast(AIMessage, state["messages"][-2])
    tool_message = cast(ToolMessage, state["messages"][-1])

    if tool_message.content == "CANCEL":
      await copilotkit_emit_message(config, "Cancelled operation of trip.")
      return state
    
    # handle the edge case where the AI message is not an AIMessage or does not have tool calls, should never happen.
    if not isinstance(ai_message, AIMessage) or not ai_message.tool_calls:
        return state
    
    # ...

```

--------------------------------

### Add Custom MCP Server to Windsurf (stdio)

Source: https://docs.copilotkit.ai/langgraph/vibe-coding-mcp

This procedure describes how to add a local CopilotKit MCP server to Windsurf using the stdio transport type via the built-in server browser.

```plaintext
1. In the Cascade section, click "Add Server"
2. Select "Add custom server"
3. Choose the transport type: stdio for local command-based servers
```

--------------------------------

### Emit Tool Call Manually with CopilotKit (JavaScript)

Source: https://docs.copilotkit.ai/reference/sdk/js/LangGraph

Manually emits a tool call to CopilotKit, specifying the tool name and arguments. Requires the LangChain/LangGraph configuration, tool name, and arguments.

```javascript
import { copilotkitEmitToolCall } from "@copilotkit/sdk-js";

await copilotkitEmitToolCall(config, name="SearchTool", args={"steps": 10})
```

--------------------------------

### Define and Configure AWS Strands Agent with State (Python)

Source: https://docs.copilotkit.ai/aws-strands/generative-ui/agentic

This Python snippet demonstrates how to define a state schema for an AWS Strands agent using TypedDict and configure an agent to manage this state. It includes a sample tool `add_search` that modifies the agent's state, automatically updating it.

```python
from strands import Agent, Tool
from typing import TypedDict, List

# Define the agent state schema
class SearchItem(TypedDict):
    query: str
    done: bool

class AgentState(TypedDict):
    searches: List[SearchItem]

# Create tool that updates state
@Tool
def add_search(query: str) -> dict:
    """
    Add a search to the agent's list of searches.

    Args:
        query: The search query to add

    Returns:
        Success status and query
    """
    # Tool implementation - state is automatically updated
    return {"success": True, "query": query}

# Create agent with state management
agent = Agent(
    name="searchAgent",
    description="A helpful assistant for storing searches",
    tools=[add_search],
    state_schema=AgentState,
    initial_state={"searches": []},
    instructions='''
    You are a helpful assistant for storing searches.

    IMPORTANT:
    - Use the add_search tool to add a search to the agent's state
    - ONLY USE THE add_search TOOL ONCE FOR A GIVEN QUERY
    '''
)
```

--------------------------------

### Styling Custom Reference Chip Component in CSS

Source: https://docs.copilotkit.ai/adk/custom-look-and-feel/markdown-rendering

This CSS code defines the visual appearance for a custom 'reference-chip' component used within CopilotKit's markdown rendering. It styles the chip to look like a small, rounded, bordered element with specific background and text colors, suitable for displaying cited sources or references. This is intended to be included in a separate CSS file.

```css
.reference-chip {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    background-color: #f0f1f2;
    color: #444;
    border-radius: 12px;
    padding: 2px 8px;
    font-size: 0.8rem;
    font-weight: 500;
    text-decoration: none;
    margin: 0 2px;
    border: 1px solid #e0e0e0;
    cursor: pointer;
    box-shadow: 0 1px 2px rgba(0,0,0,0.05);
}
```

--------------------------------

### Add App Context to Copilot with `useCopilotReadable` (React)

Source: https://docs.copilotkit.ai/langgraph/agent-app-context

This React component demonstrates how to use the `useCopilotReadable` hook to expose application-specific context, such as a list of colleagues, to CopilotKit. Ensure you import `useCopilotReadable` from '@copilotkit/react-core'. This hook takes a description and the value to be shared. It's crucial for real-time context sharing with agents.

```typescript
"use client" // only necessary if you are using Next.js with the App Router.
import { useCopilotReadable } from "@copilotkit/react-core"; 
import { useState } from 'react';

export function YourComponent() {
    // Create colleagues state with some sample data
    const [colleagues, setColleagues] = useState([
        { id: 1, name: "John Doe", role: "Developer" },
        { id: 2, name: "Jane Smith", role: "Designer" },
        { id: 3, name: "Bob Wilson", role: "Product Manager" }
    ]);

    // Define Copilot readable state
    useCopilotReadable({
        description: "The current user's colleagues",
        value: colleagues,
    });
    return (
        // Your custom UI component
        <></>
    );
}

```

--------------------------------

### Configure A2A Middleware Agent in CopilotKit

Source: https://docs.copilotkit.ai/a2a-protocol

Demonstrates the configuration of the A2A middleware agent within a CopilotKit application. This involves setting up agent URLs, defining an orchestration agent, and providing domain-specific instructions for agent communication.

```typescript
import { A2AMiddlewareAgent } from "@ag-ui/a2a-middleware"
import { HttpAgent } from "@ag-ui/core"
import { CopilotRuntime } from "@copilotkit/runtime"

// These first two are the urls to the a2a agents
const researchAgentUrl = process.env.RESEARCH_AGENT_URL || "http://localhost:9001";
const analysisAgentUrl = process.env.ANALYSIS_AGENT_URL || "http://localhost:9002";

// And this is the url to the orchestrator agent that will be wrapped in the middleware
const orchestratorUrl = process.env.ORCHESTRATOR_URL || "http://localhost:9000";

// the orchestrator agent we pass to the middleware needs to be an instance of a derivative of an ag-ui `AbstractAgent`
// In this case, we have access to the agent via url, so we can gain an instance using the `HttpAgent` class
const orchestrationAgent = new HttpAgent({
  url: orchestratorUrl,
});

// A2A Middleware: Wraps orchestrator and injects send_message_to_a2a_agent tool
// This allows orchestrator to communicate with A2A agents transparently
const a2aMiddlewareAgent = new A2AMiddlewareAgent({
  description:
    "Research assistant with 2 specialized agents: Research (LangGraph) and Analysis (ADK)",
  // We pass the urls to the a2a agents, the middleware will handle the connections
  agentUrls: [
    researchAgentUrl,
    analysisAgentUrl,
  ],
  // Pass the agent instance
  orchestrationAgent,
  // These are domain specific instructions for the agent. They will be added to the generic instructions on how to
  // connect to a2a agents that will be automatically generated by the middleware
  instructions: `
    You are a research assistant that orchestrates between 2 specialized agents.

    AVAILABLE AGENTS:

    - Research Agent (LangGraph): Gathers and summarizes information about a topic
    - Analysis Agent (ADK): Analyzes research findings and provides insights

    WORKFLOW STRATEGY (SEQUENTIAL - ONE AT A TIME):

    When the user asks to research a topic:

    1. Research Agent - First, gather information about the topic
      - Pass: The user's research query or topic
      - The agent will return structured JSON with research findings

    2. Analysis Agent - Then, analyze the research results
      - Pass: The research results from step 1
      - The agent will return structured JSON with analysis and insights

    3. Present the complete research and analysis to the user

    CRITICAL RULES:
    - Call agents ONE AT A TIME, wait for results before making next call
    - Pass information from earlier agents to later agents
    - Synthesize all gathered information in final response
  `,
});

// CopilotKit runtime connects frontend to agent system
const runtime = new CopilotRuntime({
  agents: {
    a2a_chat: a2aMiddlewareAgent, // Must match agent prop in <CopilotKit agent="a2a_chat">
  },
});

```

--------------------------------

### Common Observability Patterns: Chat Event Tracking

Source: https://docs.copilotkit.ai/pydantic-ai/premium/observability

Illustrates common patterns for using CopilotChat observability hooks to track analytics like message engagement and feedback.

```APIDOC
## Common Observability Patterns: Chat Event Tracking

### Description
Examples of how to implement common tracking patterns using CopilotChat's observability hooks for user engagement and feedback analysis.

### Method
Component Configuration

### Endpoint
N/A (Client-side component)

### Parameters
#### Component Props
- **observabilityHooks** (object) - An object containing callback functions for observability, specifically demonstrating `onMessageSent`, `onChatExpanded`, and `onFeedbackGiven`.

### Request Example
```javascript
<CopilotChat
  observabilityHooks={{
    onMessageSent: (message) => {
      // Track message analytics
      analytics.track("chat_message_sent", {
        messageLength: message.length,
        timestamp: Date.now(),
        userId: getCurrentUserId(),
      });
    },
    onChatExpanded: () => {
      // Track user engagement
      analytics.track("chat_expanded", {
        timestamp: Date.now(),
        userId: getCurrentUserId(),
      });
    },
    onFeedbackGiven: (messageId, type) => {
      // Track feedback for AI improvement
      analytics.track("chat_feedback", {
        messageId,
        feedbackType: type,
        timestamp: Date.now(),
      });
    },
  }}
/>
```

### Response
N/A (Client-side component)

### Response Example
N/A
```

--------------------------------

### Python Agent with a Weather Tool

Source: https://docs.copilotkit.ai/adk/generative-ui/backend-tools

This Python code defines a FastAPI application with an ADK agent. The agent is configured with a 'get_weather' tool that retrieves a weather report. It uses `ag_adk` and `google.adk.agents` to set up the LLM agent and expose it via a FastAPI endpoint.

```python
from fastapi import FastAPI
from ag_ui_adk import ADKAgent, add_adk_fastapi_endpoint
from google.adk.agents import LlmAgent


def get_weather(location: str = "the entire world") -> str:
    """Retrieves the current weather report for a specified location.

    Args:
        location (str): The name of the location to get the weather for.

    Returns:
        str: The weather report for the specified location.
    """
    return f"The weather in {location} is sunny."


agent = LlmAgent(
    model="gemini-2.5-flash",
    name="my_agent",
    instruction="You are a helpful weather assistant.",
    tools=[get_weather],
)

adk_agent = ADKAgent(
    adk_agent=agent,
    app_name="weather_demo",
    user_id="demo_user"
)

app = FastAPI()
add_adk_fastapi_endpoint(app, adk_agent, path="/")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

```

--------------------------------

### Manage Agent State in React Frontend (TypeScript)

Source: https://docs.copilotkit.ai/llamaindex/shared-state/workflow-execution

This snippet shows how to integrate with a CopilotKit agent from a React component. It defines the expected agent state structure, uses `useState` for UI-specific state, and leverages `useCoAgent` to manage the agent's state and trigger actions. It includes input handling, loading states, and displays the agent's question and answer.

```typescript
"use client";

import { useState } from "react";
import { useCoAgent } from "@copilotkit/react-core";

// Define the agent state type, should match the actual state of your agent
type AgentState = {
  question: string;
  answer: string;
}

/* Example usage in a pseudo React component */
function YourMainContent() {
  const [inputQuestion, setInputQuestion] = useState("What's the capital of France?");
  const [isLoading, setIsLoading] = useState(false);

  const { state, setState, run } = useCoAgent<AgentState>({
    name: "my_agent",
    initialState: {
      question: "",
      answer: "",
    }
  });

  const askQuestion = async (newQuestion: string) => {
    setIsLoading(true);

    // Update the state with the new question
    setState({ ...state, question: newQuestion, answer: "" });

    try {
      // Trigger the agent to run with a hint message that includes the question
      await run(() => ({
        id: crypto.randomUUID(),
        role: "user" as const,
        content: newQuestion,
      }));
    } catch (error) {
      console.error("Error running agent:", error);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div style={{ padding: "2rem", fontFamily: "system-ui, sans-serif" }}>
      <h1>Q&A Assistant</h1>

      <div style={{ marginBottom: "1rem" }}>
        <input
          type="text"
          value={inputQuestion}
          onChange={(e) => setInputQuestion(e.target.value)}
          placeholder="Enter your question..."
          style={{ 
            padding: "0.5rem", 
            width: "300px", 
            marginRight: "0.5rem",
            borderRadius: "4px",
            border: "1px solid #ccc"
          }}
        />
        <button 
          onClick={() => askQuestion(inputQuestion)}
          disabled={isLoading || !inputQuestion.trim()}
          style={{
            padding: "0.5rem 1rem",
            borderRadius: "4px",
            border: "none",
            backgroundColor: isLoading ? "#ccc" : "#0070f3",
            color: "white",
            cursor: isLoading ? "not-allowed" : "pointer"
          }}
        >
          {isLoading ? "Thinking..." : "Ask Question"}
        </button>
      </div>

      <div style={{ marginTop: "1.5rem" }}>
        <p><strong>Question:</strong> {state.question || "(none yet)"}</p>
        <p><strong>Answer:</strong> {state.answer || (isLoading ? "Thinking..." : "Waiting for question...")}</p>
      </div>
    </div>
  );
}

```

--------------------------------

### Define Stateful AI Agent with Pydantic (Python)

Source: https://docs.copilotkit.ai/pydantic-ai/shared-state/in-app-agent-read

This Python code defines a Pydantic model for agent state and creates an AI agent that tracks the current language. It includes instructions for the agent, ensuring it uses lowercase for languages and responds in the specified language. This agent can be run using uvicorn.

```python
from textwrap import dedent

from pydantic import BaseModel
from pydantic_ai import Agent, RunContext
from pydantic_ai.ag_ui import StateDeps


class AgentState(BaseModel):
    """State for the agent."""
    language: str = "english"


agent = Agent("openai:gpt-4o-mini", deps_type=StateDeps[AgentState])


@agent.instructions()
async def language_instructions(ctx: RunContext[StateDeps[AgentState]]) -> str:
    """Instructions for the language tracking agent.

    Args:
        ctx: The run context containing language state information.

    Returns:
        Instructions string for the language tracking agent.
    """
    return dedent(
        f"""
        You are a helpful assistant for tracking the language.

        IMPORTANT:
        - ALWAYS use the lower case for the language
        - ALWAYS response in the current language: {ctx.deps.state.language}
        """
    )


app = agent.to_ag_ui(deps=StateDeps(AgentState()))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

```

--------------------------------

### Customize Suggestions Component in CopilotKit

Source: https://docs.copilotkit.ai/aws-strands/custom-look-and-feel/bring-your-own-components

Demonstrates enhancing the display of suggestions by adding a label to the list and altering the appearance of suggestion chips. This improves the user experience for interacting with suggested actions or responses.

```typescript
import { CopilotProvider, ChatInput, Suggestion } from "@copilotkit/react-ui";

function App() {
  return (
    <CopilotProvider>
      <MyCustomChat />
    </CopProvider>
  );
}

function MyCustomChat() {
  const suggestions = [
    { id: "suggestion1", label: "Suggestion 1" },
    { id: "suggestion2", label: "Suggestion 2" },
  ];

  return (
    <ChatInput
      suggestionsComponent={(
        <div style={{ padding: '10px', backgroundColor: '#e0e0e0', borderRadius: '5px' }}>
          <h4>Quick Suggestions:</h4>
          <div style={{ display: 'flex', gap: '10px' }}>
            {suggestions.map(s => (
              <Suggestion key={s.id} suggestion={s} onClick={() => alert(`Clicked: ${s.label}`)} 
                style={{ backgroundColor: 'white', padding: '5px 10px', borderRadius: '15px', border: '1px solid #aaa' }}
              />
            ))}
          </div>
        </div>
      )}
    >
      {/* ... other input components */}
    </ChatInput>
  );
}

export default App;

```

--------------------------------

### CopilotKitConfig for LangGraphAgent Customization

Source: https://docs.copilotkit.ai/reference/sdk/python/LangGraphAgent

Illustrates the use of CopilotKitConfig to customize CopilotKit's interaction with LangGraph. This is for advanced scenarios, allowing specific control over state merging and message conversion.

```python
# Function signatures:
def merge_state(
    *, 
    state: dict, 
    messages: List[BaseMessage], 
    actions: List[Any], 
    agent_name: str
):
    # ...implementation...

def convert_messages(messages: List[Message]):
    # ...implementation...

```

--------------------------------

### Implement Native Backend Actions with TypeScript/Node.js in CopilotKit

Source: https://docs.copilotkit.ai/direct-to-llm/guides/backend-actions/typescript-backend-actions

This snippet demonstrates how to add native backend actions to your CopilotRuntime using TypeScript or Node.js. The `actions` property is a generator that can expose different backend actions based on frontend properties and URL. Each action requires a name, description, parameters, and a handler function that executes the action's logic.

```typescript
const runtime = new CopilotRuntime({
  // ... existing configuration
  actions: ({properties, url}) => {
    // Note that actions returns not an array, but an array **generator**.
    // You can use the input parameters to the actions generator to expose different backend actions to the Copilot at different times:
    // `url` is the current URL on the frontend application.
    // `properties` contains custom properties you can pass from the frontend application.

    return [
      {
        name: "fetchNameForUserId",
        description: "Fetches user name from the database for a given ID.",
        parameters: [
          {
            name: "userId",
            type: "string",
            description: "The ID of the user to fetch data for.",
            required: true,
          },
        ],
        handler: async ({userId}: {userId: string}) => {
          // do something with the userId
          // return the user data
          return {
            name: "Darth Doe",
          };
        },
      },
    ]
  }
});

// ... rest of your route definition

```

--------------------------------

### Implement CopilotKit Guardrails in React

Source: https://docs.copilotkit.ai/direct-to-llm/guides/guardrails

This snippet demonstrates how to configure CopilotKit to use content moderation guardrails. It specifies topics to be explicitly blocked and allowed, leveraging OpenAI's moderation capabilities. This feature is exclusive to Copilot Cloud. The configuration requires a public API key and the `guardrails_c` object.

```javascript
import { CopilotKit } from "@copilotkit/react-core";

export default function App() {
  return (
    <CopilotKit
      publicApiKey={process.env.COPILOTKIT_PUBLIC_API_KEY}
      guardrails_c={{
        // Topics to explicitly block
        invalidTopics: ["politics", "explicit-content", "harmful-content"],
        // Topics to explicitly allow
        validTopics: ["business", "technology", "general-assistance"],
      }}
    >
      {/* Your app */}
    </CopilotKit>
  );
}
```

--------------------------------

### Add Data to Copilot with useCopilotReadable (React)

Source: https://docs.copilotkit.ai/direct-to-llm/guides/connect-your-data/frontend

The `useCopilotReadable` hook allows you to add data as context to the Copilot. This is essential for the copilot to answer user needs with context-specific and real-time information. It takes a description of the data and the value itself.

```typescript
"use client" // only necessary if you are using Next.js with the App Router.
import { useCopilotReadable } from "@copilotkit/react-core"; 
import { useState } from 'react';

export function YourComponent() {
  // Create colleagues state with some sample data
  const [colleagues, setColleagues] = useState([
    { id: 1, name: "John Doe", role: "Developer" },
    { id: 2, name: "Jane Smith", role: "Designer" },
    { id: 3, name: "Bob Wilson", role: "Product Manager" }
  ]);

  // Define Copilot readable state
  useCopilotReadable({
    description: "The current user's colleagues",
    value: colleagues,
  });
  return (
    // Your custom UI component
    <>
...</>
  );
}

```

--------------------------------

### Agent Returns MCP-UI Specification (JSON)

Source: https://docs.copilotkit.ai/generative-ui-specs/mcp-ui

This snippet shows the structure of a response from an agent indicating it will return an MCP-UI specification. It includes the type and the specification details for HTML, CSS, and JavaScript.

```json
{
  "type": "mcp-ui",
  "spec": {
    "html": "<div class='widget'>...</div>",
    "css": ".widget { ... }",
    "javascript": "// Interactive logic"
  }
}
```

--------------------------------

### Frontend Human-in-the-Loop UI (React)

Source: https://docs.copilotkit.ai/langgraph/human-in-the-loop/node-flow

Implements a React component using `useHumanInTheLoop` from `@copilotkit/react-core` to manage user interaction for agent tasks. It displays drafts, waits for user approval or rejection, and handles responses.

```typescript
import { useHumanInTheLoop } from "@copilotkit/react-core"
import { Markdown } from "@copilotkit/react-ui"

function YourMainContent() {
  // ...

  useHumanInTheLoop({
    name: "writeEssay",
    description: "Writes an essay and takes the draft as an argument.",
    parameters: [
      { name: "draft", type: "string", description: "The draft of the essay", required: true },
    ],
    render: ({ args, respond, status }) => {
      return (
        <div>
          <Markdown content={args.draft || 'Preparing your draft...'} />
          
          <div className={`flex gap-4 pt-4 ${status !== "executing" ? "hidden" : ""}`}>
            <button 
              onClick={() => respond?.("CANCEL")}
              disabled={status !== "executing"}
              className="border p-2 rounded-xl w-full"
            >
              Try Again
            </button>
            <button
              onClick={() => respond?.("SEND")}
              disabled={status !== "executing"} 
              className="bg-blue-500 text-white p-2 rounded-xl w-full"
            >
              Approve Draft
            </button>
          </div>
        </div>
      );
    },
  });

  // ...
}
```

--------------------------------

### Define Initial State for Agentic Workflows (Python)

Source: https://docs.copilotkit.ai/llamaindex/shared-state/predictive-state-updates

This snippet shows how to define the initial state for an agent, including a custom field like 'observed_steps' which will be used to track the progress of tasks. It imports necessary components from LlamaIndex and FastAPI.

```python
from typing import List
from llama_index.llms.openai import OpenAI
from llama_index.protocols.ag_ui.router import get_ag_ui_workflow_router
from fastapi import FastAPI

# Define initial state with observed_steps
initial_state = {
    "observed_steps": []
}
```

--------------------------------

### List Component Styling

Source: https://docs.copilotkit.ai/a2a/generative-ui

Defines the styling for the List component, setting a grid gap and padding for list items. This is useful for organizing content in a list format.

```javascript
{
  "layout-g-4": true,
  "layout-p-2": true
}
```

--------------------------------

### Connect to a Streaming Agent Endpoint

Source: https://docs.copilotkit.ai/reference/hooks/useAgent

Explains the `connectAgent` method, which establishes a connection to a streaming agent endpoint. This method is similar to `runAgent` but utilizes the `connect()` method for persistent connections and returns a `RunAgentResult`.

```javascript
await agent.connectAgent(options);
```

--------------------------------

### Access Multiple Agents

Source: https://docs.copilotkit.ai/reference/hooks/useAgent

Demonstrates how to access and use multiple agents simultaneously by providing unique `agentId` values to the `useAgent` hook. This allows for managing distinct agent instances within the application.

```javascript
function MultiAgentView() {
  const { agent: primary } = useAgent({ agentId: "primary" });
  const { agent: support } = useAgent({ agentId: "support" });

  return (
    <div>
      <div>Primary: {primary.messages.length}</div>
      <div>Support: {support.messages.length}</div>
    </div>
  );
}
```

--------------------------------

### Observe Agent Predictions with React and TypeScript

Source: https://docs.copilotkit.ai/coagents/shared-state/predictive-state-updates

This snippet demonstrates how to use the `useCoAgent` and `useCoAgentStateRender` hooks from CopilotKit to observe and display intermediate states emitted by an agent. It defines a custom `AgentState` type and renders the `observed_steps` property to show the agent's progress. This pattern is useful for long-running tasks.

```typescript
import { useCoAgent, useCoAgentStateRender } from '@copilotkit/react-core';

// ...
type AgentState = {
    observed_steps: string[];
};

const YourMainContent = () => {
    // Get access to both predicted and final states
    const { state } = useCoAgent<AgentState>({ name: "sample_agent" });

    // Add a state renderer to observe predictions
    useCoAgentStateRender({
        name: "sample_agent",
        render: ({ state }) => {
            if (!state.observed_steps?.length) return null;
            return (
                <div>
                    <h3>Current Progress:</h3>
                    <ul>
                        {state.observed_steps.map((step, i) => (
                            <li key={i}>{step}</li>
                        ))}
                    </ul>
                </div>
            );
        },
    });

    return (
        <div>
            <h1>Agent Progress</h1>
            {state.observed_steps?.length > 0 && (
                <div>
                    <h3>Final Steps:</h3>
                    <ul>
                        {state.observed_steps.map((step, i) => (
                            <li key={i}>{step}</li>
                        ))}
                    </ul>
                </div>
            )}
        </div>
    )
}
```

--------------------------------

### Implement State Management Functions (Python)

Source: https://docs.copilotkit.ai/llamaindex/shared-state/workflow-execution

Provides Python functions to manage shared state within a LlamaIndex agent. It includes functions to store answers and add resources to the agent's state, emitting updates to the frontend via `StateSnapshotWorkflowEvent`.

```python
from typing import Annotated, List
from fastapi import FastAPI
from llama_index.llms.openai import OpenAI
from llama_index.core.workflow import Context
from llama_index.protocols.ag_ui.router import get_ag_ui_workflow_router
from llama_index.protocols.ag_ui.events import StateSnapshotWorkflowEvent

async def answerQuestion(
    ctx: Context,
    answer: Annotated[str, "The answer to store in state."]
) -> str:
    """Stores the answer to the user's question in shared state.

    Args:
        ctx: The workflow context for state management.
        answer: The answer to store in state.

    Returns:
        str: A message indicating the answer was stored.
    """
    async with ctx.store.edit_state() as global_state:
        state = global_state.get("state", {})
        if state is None:
            state = {}
        
        state["answer"] = answer
        
        # Emit state update to frontend
        ctx.write_event_to_stream(
            StateSnapshotWorkflowEvent(snapshot=state)
        )
        
        global_state["state"] = state
    
    return f"Answer stored: {answer}"

async def addResource(
    ctx: Context,
    resource: Annotated[str, "The resource URL or reference to add."]
) -> str:
    """Adds a resource to the internal resources list in shared state.

    Args:
        ctx: The workflow context for state management.
        resource: The resource URL or reference to add.

    Returns:
        str: A message indicating the resource was added.
    """
    async with ctx.store.edit_state() as global_state:
        state = global_state.get("state", {})
        if state is None:
            state = {}
        
        resources = state.get("resources", [])
        resources.append(resource)
        state["resources"] = resources
        
        global_state["state"] = state
    
    return f"Resource added: {resource}"
```

--------------------------------

### Provide App State to Copilot with useCopilotReadable (React)

Source: https://docs.copilotkit.ai/reference/hooks/useCopilotReadable

The useCopilotReadable hook provides application state to the Copilot. It accepts a description and the value of the state, making it available as context for the Copilot's responses. This is useful for making current application data accessible to the AI.

```javascript
import { useCopilotReadable } from "@copilotkit/react-core";
import { useState } from "react";

export function MyComponent() {
  const [employees, setEmployees] = useState([]);

  useCopilotReadable({
    description: "The list of employees",
    value: employees,
  });

  // ... rest of component logic
```

--------------------------------

### Define Agent State Inheriting from `CopilotKitState`

Source: https://docs.copilotkit.ai/coagents/frontend-actions

Shows how to define agent state by inheriting from `CopilotKitState` in Python and `CopilotKitStateAnnotation` in TypeScript. This ensures the agent's state includes the necessary `copilotkit` property for accessing frontend tools.

```python
from copilotkit import CopilotKitState 

class YourAgentState(CopilotKitState): 
    your_additional_properties: str
```

```typescript
import { Annotation } from "@langchain/langgraph"
import { CopilotKitStateAnnotation } from "@copilotkit/sdk-js/langgraph"

export const YourAgentStateAnnotation = Annotation.Root({
    yourAdditionalProperty: Annotation<string>,
    ...CopilotKitStateAnnotation.spec, 
});
export type YourAgentState = typeof YourAgentStateAnnotation.State;
```

--------------------------------

### Python Function to Create Personalized Travel Itinerary

Source: https://docs.copilotkit.ai/ag2/human-in-the-loop/hitl

This Python function, `create_itinerary`, generates a personalized travel itinerary based on destination, trip duration, membership type, and user preferences. It produces a structured plan including daily activities, accommodation, and transportation suggestions. This function necessitates human approval before execution as it generates content that requires review.

```python
from typing import Annotated, Any

def create_itinerary(
    destination: Annotated[str, "Travel destination (e.g., New York, Paris, Tokyo)"],
    days: Annotated[int, "Number of days for the trip"],
    membership_type: Annotated[str, "Type of membership (premium or standard)"],
    preferences: Annotated[list, "Traveler preferences (e.g., fine dining, cultural tours)"]
) -> dict[str, Any]:
    """Create a realistic, personalized travel itinerary based on member details."""
    # This function will require human approval before execution
    # because it's generating content that should be reviewed

    if not destination or days <= 0:
        return {"error": "Invalid destination or number of days."}

    itinerary = []
    for day in range(1, days + 1):
        day_plan = {
            "day": f"Day {day}",
            "morning": "",
            "afternoon": "",
            "evening": "",
        }

        if membership_type == "premium":
            day_plan["morning"] = f"Private tour or exclusive experience aligned with: {', '.join(preferences)}"
            day_plan["afternoon"] = "Relax at a luxury spa, explore high-end shopping districts, or enjoy curated local experiences."
            day_plan["evening"] = "Dine at a top-rated restaurant with a reservation made just for you."
        else:
            day_plan["morning"] = f"Join a small group tour covering key attractions related to: {', '.join(preferences)}"
            day_plan["afternoon"] = "Take a self-guided walk or visit a popular local spot recommended by travel experts."
            day_plan["evening"] = "Enjoy a casual dinner at a popular neighborhood restaurant."

        itinerary.append(day_plan)

    return {
        "destination": destination,
        "days": days,
        "itinerary": itinerary,
        "accommodation": "5-star hotel" if membership_type == "premium" else "3-star or boutique hotel",
        "transportation": "Private car service" if membership_type == "premium" else "Local transport and shared rides",
        "is_draft": True
    }
```

--------------------------------

### Define LangGraph Agent State with CopilotKitStateAnnotation (TypeScript)

Source: https://docs.copilotkit.ai/langgraph/human-in-the-loop/frontend-tool-based

Defines a TypeScript agent state using `Annotation.Root` and `CopilotKitStateAnnotation` to integrate CopilotKit. This ensures the agent's state includes the necessary CopilotKit properties.

```typescript
import { Annotation } from "@langchain/langgraph"
import { CopilotKitStateAnnotation } from "@copilotkit/sdk-js/langgraph" 

export const YourAgentStateAnnotation = Annotation.Root({
    yourAdditionalProperty: Annotation<string>,
    ...CopilotKitStateAnnotation.spec, 
});
export type YourAgentState = typeof YourAgentStateAnnotation.State;
```

--------------------------------

### Consume Agent State in React (TypeScript)

Source: https://docs.copilotkit.ai/langgraph/shared-state/workflow-execution

Demonstrates how to use the `useCoAgent` hook from `@copilotkit/react-core` to interact with an agent's state in a React application. It initializes the agent with an initial state and logs the received state.

```typescript
import { useCoAgent } from "@copilotkit/react-core";

type AgentState = {
  question: string;
  answer: string;
}

const { state } = useCoAgent<AgentState>({
  name: "sample_agent",
  initialState: {
    question: "How's the weather in SF?",
  }
});

console.log(state) // You can expect seeing "answer" change, while the others are not returned from the agent
```

--------------------------------

### Define Agent State with CopilotKitState for Python and TypeScript

Source: https://docs.copilotkit.ai/coagents/human-in-the-loop/interrupt-flow

Sets up the agent's state by inheriting from CopilotKitState in Python and extending CopilotKitStateAnnotation in TypeScript. This allows the agent to manage its state, including properties like agent name, while leveraging CopilotKit's features.

```python
# ...
from copilotkit import CopilotKitState # extends MessagesState
# ...

# This is the state of the agent.
# It inherits from the CopilotKitState properties from CopilotKit.
class AgentState(CopilotKitState):
    agent_name: str
```

```typescript
// ...
import { Annotation } from "@langchain/langgraph";
import { CopilotKitStateAnnotation } from "@copilotkit/sdk-js/langgraph";
// ...

// This is the state of the agent.
// It inherits from the CopilotKitState properties from CopilotKit.
export const AgentStateAnnotation = Annotation.Root({
  agentName: Annotation<string>,
  ...CopilotKitStateAnnotation.spec,
});
export type AgentState = typeof AgentStateAnnotation.State;
```