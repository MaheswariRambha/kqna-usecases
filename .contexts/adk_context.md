### Install and Run Development Server

Source: https://google.github.io/adk-docs/tools/third-party/ag-ui

These commands install project dependencies and start the development server, allowing you to test your AG-UI application locally.

```bash
npm install && npm run dev

```

--------------------------------

### Install ADK Package and Configure Gemini API Key in Python

Source: https://google.github.io/adk-docs/callbacks/types-of-callbacks

This snippet provides the necessary setup instructions for running ADK (Agent Development Kit) examples in a Python environment. It covers installing the `google-adk` package using pip and setting up the `GOOGLE_API_KEY` environment variable, which is crucial for authenticating with Google AI services like Gemini.

Dependencies: Python 3 environment.
Inputs: Your Google AI Studio API key.
Outputs: `google-adk` package installed, `GOOGLE_API_KEY` set in the current process's environment variables.

```Python
# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# # --- Setup Instructions ---
# # 1. Install the ADK package:
!pip install google-adk
# # Make sure to restart kernel if using colab/jupyter notebooks

# # 2. Set up your Gemini API Key:
# #    - Get a key from Google AI Studio: https://aistudio.google.com/app/apikey
# #    - Set it as an environment variable:
import os
os.environ["GOOGLE_API_KEY"] = "YOUR_API_KEY_HERE" # <--- REPLACE with your actual key
```

--------------------------------

### Install Google ADK Python Library with A2A Dependencies

Source: https://google.github.io/adk-docs/a2a/quickstart-exposing

This command installs the `google-adk` Python library, including its A2A-specific dependencies, into your current environment. It ensures that all necessary packages required for developing and running A2A agents are available.

```bash
pip install google-adk[a2a]
```

--------------------------------

### Example ADK TypeScript package.json Configuration

Source: https://google.github.io/adk-docs/get-started/typescript

This 'package.json' example shows the expected configuration after installing ADK dependencies. It defines project metadata, sets 'agent.ts' as the main entry, and lists 'typescript', '@google/adk', and '@google/adk-devtools' as dependencies.

```json
{
  "name": "my-agent",
  "version": "1.0.0",
  "description": "My ADK Agent",
  "main": "agent.ts",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "devDependencies": {
    "typescript": "^5.9.3"
  },
  "dependencies": {
    "@google/adk": "^0.2.0",
    "@google/adk-devtools": "^0.2.0"
  }
}
```

--------------------------------

### Start ADK Web Interface Server

Source: https://google.github.io/adk-docs/get-started/python

Launches the ADK web user interface server on a specified port, providing a chat-based interface for testing agents. Must be run from the parent directory containing agent projects and is intended for development and debugging only.

```bash
adk web --port 8000
```

--------------------------------

### Navigate to a2a_basic sample directory in Go

Source: https://google.github.io/adk-docs/a2a/quickstart-consuming-go

Changes to the a2a_basic example directory to access the multi-agent system sample code. This directory contains the main root agent and remote prime agent implementations.

```bash
cd examples/go/a2a_basic
```

--------------------------------

### Initialize Go Modules and Install Dependencies

Source: https://google.github.io/adk-docs/get-started/go

Initializes Go module management for the ADK agent project and resolves all import dependencies. Executes go mod init to create module configuration and go mod tidy to download and manage required packages based on import statements.

```bash
go mod init my-agent/main
go mod tidy
```

--------------------------------

### Install ADK TypeScript Project Dependencies

Source: https://google.github.io/adk-docs/get-started/typescript

This sequence of 'npm' and 'npx' commands initializes a Node.js project, installs TypeScript as a dev dependency, configures 'tsconfig.json', and then installs the core '@google/adk' and '@google/adk-devtools' libraries as project dependencies.

```bash
cd my-agent/
# initialize a project with default values
npm init --yes
# configure TypeScript
npm install -D typescript
npx tsc --init
# install ADK libraries
npm install @google/adk
npm install @google/adk-devtools
```

--------------------------------

### buildExampleSi - Build Few-Shot Example String

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/examples/ExampleUtils

Builds a formatted few-shot example string for the given query using a BaseExampleProvider. This static utility method takes an example provider and a user query, and returns a formatted string containing relevant examples.

```APIDOC
## Static Method: buildExampleSi

### Description
Builds a formatted few-shot example string for the given query by retrieving examples from the provided BaseExampleProvider.

### Method Signature
```java
public static String buildExampleSi(BaseExampleProvider exampleProvider, String query)
```

### Parameters
#### Input Parameters
- **exampleProvider** (BaseExampleProvider) - Required - Source of examples used to build the formatted string
- **query** (String) - Required - User query for which examples should be retrieved and formatted

### Return Value
- **String** - A formatted string containing few-shot examples relevant to the provided query

### Usage Example
```java
BaseExampleProvider provider = new BaseExampleProvider();
String userQuery = "example search query";
String formattedExamples = ExampleUtils.buildExampleSi(provider, userQuery);
```

### Class Information
- **Class Name**: ExampleUtils
- **Package**: com.google.adk.examples
- **Modifier**: public final
- **Parent Class**: java.lang.Object
- **Type**: Utility Class

### Inherited Methods
Inherited from java.lang.Object: clone, equals, finalize, getClass, hashCode, notify, notifyAll, toString, wait
```

--------------------------------

### Complete ADKPython Agent Example with BuiltInPlanner and Tools

Source: https://google.github.io/adk-docs/agents/llm-agents

A comprehensive example demonstrating the setup of an `LlmAgent` using `BuiltInPlanner` and custom tools (`get_weather`, `get_current_time`). It shows how to define `ThinkingConfig` to enable and budget model thoughts, and then integrate the planner and tools into the agent for handling user queries.

```python
from dotenv import load_dotenv


import asyncio
import os

from google.genai import types
from google.adk.agents.llm_agent import LlmAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.artifacts.in_memory_artifact_service import InMemoryArtifactService # Optional
from google.adk.planners import BasePlanner, BuiltInPlanner, PlanReActPlanner
from google.adk.models import LlmRequest

from google.genai.types import ThinkingConfig
from google.genai.types import GenerateContentConfig

import datetime
from zoneinfo import ZoneInfo

APP_NAME = "weather_app"
USER_ID = "1234"
SESSION_ID = "session1234"

def get_weather(city: str) -> dict:
    """Retrieves the current weather report for a specified city.

    Args:
        city (str): The name of the city for which to retrieve the weather report.

    Returns:
        dict: status and result or error msg.
    """
    if city.lower() == "new york":
        return {
            "status": "success",
            "report": (
                "The weather in New York is sunny with a temperature of 25 degrees"
                " Celsius (77 degrees Fahrenheit)."
            ),
        }
    else:
        return {
            "status": "error",
            "error_message": f"Weather information for '{city}' is not available.",
        }


def get_current_time(city: str) -> dict:
    """Returns the current time in a specified city.

    Args:
        city (str): The name of the city for which to retrieve the current time.

    Returns:
        dict: status and result or error msg.
    """

    if city.lower() == "new york":
        tz_identifier = "America/New_York"
    else:
        return {
            "status": "error",
            "error_message": (
                f"Sorry, I don't have timezone information for {city}."
            ),
        }

    tz = ZoneInfo(tz_identifier)
    now = datetime.datetime.now(tz)
    report = (
        f'The current time in {city} is {now.strftime("%Y-%m-%d %H:%M:%S %Z%z")}'
    )
    return {"status": "success", "report": report}

# Step 1: Create a ThinkingConfig
thinking_config = ThinkingConfig(
    include_thoughts=True,   # Ask the model to include its thoughts in the response
    thinking_budget=256      # Limit the 'thinking' to 256 tokens (adjust as needed)
)
print("ThinkingConfig:", thinking_config)

# Step 2: Instantiate BuiltInPlanner
planner = BuiltInPlanner(
    thinking_config=thinking_config
)
print("BuiltInPlanner created.")

# Step 3: Wrap the planner in an LlmAgent
agent = LlmAgent(
    model="gemini-2.5-pro-preview-03-25",  # Set your model name
    name="weather_and_time_agent",
    instruction="You are an agent that returns time and weather",
    planner=planner,
    tools=[get_weather, get_current_time]
)
```

--------------------------------

### Setup A2A Web Launcher and Server Configuration in Go

Source: https://google.github.io/adk-docs/a2a/quickstart-exposing-go

Initializes the A2A web launcher on port 8001 and creates the ADK configuration with a single agent loader and in-memory session service. The launcher dynamically generates the agent card and handles incoming A2A requests. Includes error handling for launcher parsing and execution.

```go
port := 8001
webLauncher := web.NewLauncher(a2a.NewLauncher())
_, err = webLauncher.Parse([]string{
    "--port", strconv.Itoa(port),
    "a2a", "--a2a_agent_url", "http://localhost:" + strconv.Itoa(port),
})
if err != nil {
    log.Fatalf("launcher.Parse() error = %v", err)
}

config := &launcher.Config{
    AgentLoader:    agent.NewSingleLoader(primeAgent),
    SessionService: session.InMemoryService(),
}

log.Printf("Starting A2A prime checker server on port %d\n", port)
if err := webLauncher.Run(context.Background(), config); err != nil {
    log.Fatalf("webLauncher.Run() error = %v", err)
}
```

--------------------------------

### Launch ADK Web Server - Bash Command

Source: https://google.github.io/adk-docs/a2a/quickstart-exposing

Start the ADK web server in a separate terminal to launch the development UI. This command runs the web server on the specified samples directory and makes it accessible at http://localhost:8000 for interacting with the root agent.

```bash
adk web contributing/samples/
```

--------------------------------

### Java: Configure LLM Agent with Guardrail Example Setup

Source: https://google.github.io/adk-docs/callbacks

Sets up a Java-based example with a Gemini model, defines model ID, app name, and user ID constants. The BeforeModelGuardrailExample class demonstrates how to initialize and run an agent with guardrail callbacks by passing a test user prompt to the agent.

```Java
public class BeforeModelGuardrailExample {

  private static final String MODEL_ID = "gemini-2.0-flash";
  private static final String APP_NAME = "guardrail_app";
  private static final String USER_ID = "user_1";

  public static void main(String[] args) {
    BeforeModelGuardrailExample example = new BeforeModelGuardrailExample();
    example.defineAgentAndRun("Tell me about quantum computing. This is a test.");
  }
```

--------------------------------

### Initialize MCPToolset and Get Tools (TypeScript)

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/MCPToolset

This example demonstrates how to import necessary classes, define connection parameters for an MCP server, instantiate the `MCPToolset`, and asynchronously retrieve the list of available tools. It shows a common setup for connecting to a local MCP server.

```typescript
import { MCPToolset } from '@google/adk';
import { StreamableHTTPConnectionParamsSchema } from '@google/adk';

const connectionParams = StreamableHTTPConnectionParamsSchema.parse({ type: "StreamableHTTPConnectionParams", url: "http://localhost:8788/mcp" });
const mcpToolset = new MCPToolset(connectionParams);
const tools = await mcpToolset.getTools();
```

--------------------------------

### Initial ADK Project File Structure Example

Source: https://google.github.io/adk-docs/deploy/agent-engine/asp

This snippet illustrates the typical starting file structure of an ADK project, using 'multi_tool_agent' as a reference. It shows the core Python files like `__init__.py` and `agent.py`, along with a `.env` file for environment variables, before any modifications by the ASP tools.

```plaintext
multi_tool_agent/
├─ __init__.py
├─ agent.py
└─ .env
```

--------------------------------

### Install LiteLLM and configure API keys (Shell)

Source: https://google.github.io/adk-docs/agents/models

These commands outline the necessary steps to set up LiteLLM. First, it shows how to install the `litellm` library using pip. Subsequently, it provides examples for setting environment variables for OpenAI and Anthropic API keys, which are crucial for authenticating with respective LLM providers when using LiteLLM.

```shell
pip install litellm
```

```shell
export OPENAI_API_KEY="YOUR_OPENAI_API_KEY"
```

```shell
export ANTHROPIC_API_KEY="YOUR_ANTHROPIC_API_KEY"
```

--------------------------------

### Run ADK Web Server Command

Source: https://google.github.io/adk-docs/a2a/quickstart-consuming

Command to start the ADK web server for hosting sample agents. Runs the server with the contributing/samples directory as the source location, enabling the main consuming agent to access remote agents via the A2A Protocol.

```bash
adk web contributing/samples/
```

--------------------------------

### Install ADK with A2A Support - Python

Source: https://google.github.io/adk-docs/a2a/quickstart-consuming

Install the google-adk package with A2A protocol support using pip. This command installs the necessary dependencies for building Agent2Agent applications in Python.

```bash
pip install google-adk[a2a]
```

--------------------------------

### Clone ADK Python Repository

Source: https://google.github.io/adk-docs/a2a/quickstart-consuming

Clone the google/adk-python repository to access sample code and examples. This command retrieves the complete ADK Python project including the a2a_basic sample.

```bash
git clone https://github.com/google/adk-python.git
```

--------------------------------

### Start ADK Remote A2A Agent Server with Uvicorn

Source: https://google.github.io/adk-docs/a2a/quickstart-exposing

This command initiates the remote A2A agent server using Uvicorn. It specifies the path to the `a2a_app` instance within the `hello_world` agent, binds the server to `localhost`, and sets the listening port to `8001` for local testing.

```bash
uvicorn contributing.samples.a2a_root.remote_a2a.hello_world.agent:a2a_app --host localhost --port 8001
```

--------------------------------

### Run ADK TypeScript Agent via Command Line

Source: https://google.github.io/adk-docs/get-started/typescript

This command executes the ADK TypeScript agent using the '@google/adk-devtools' command-line interface. It starts the agent in an interactive CLI mode for testing and interaction.

```bash
npx @google/adk-devtools run agent.ts
```

--------------------------------

### Run ADK Agent with Command-Line Interface

Source: https://google.github.io/adk-docs/get-started/go

Executes the ADK agent using Go's run command from the project directory. Requires loading environment variables from .env or env.bat before execution. Provides an interactive command-line interface for testing the agent.

```bash
# Remember to load keys and settings: source .env OR env.bat
go run agent.go
```

--------------------------------

### Setup Runner and Session (Java)

Source: https://google.github.io/adk-docs/agents/custom-agents

Initializes an InMemoryRunner with the StoryFlowAgent and creates a HashMap for initial state containing the topic. Java implementation of runner and session setup.

```java
public static void runAgent(StoryFlowAgentExample agent, String userTopic) {
  InMemoryRunner runner = new InMemoryRunner(agent);
  Map<String, Object> initialState = new HashMap<>();
```

--------------------------------

### Uvicorn Server Startup Console Output

Source: https://google.github.io/adk-docs/a2a/quickstart-exposing

This snippet displays the expected console output upon successful startup of the Uvicorn server hosting an ADK A2A agent. It confirms that the server process has started, the application is operational, and it's listening on the specified host and port.

```plaintext
INFO:     Started server process [10615]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://localhost:8001 (Press CTRL+C to quit)
```

--------------------------------

### Create Multi-Agent System with skip_summarization in Python

Source: https://google.github.io/adk-docs/tools/function-tools

Complete Python example showing how to create a root agent that uses a summary agent as a tool with skip_summarization=True to bypass LLM-based summarization. Includes session setup, async agent interaction, and demonstrates handling long text input for summarization.

```Python
# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.tools.agent_tool import AgentTool
from google.genai import types

APP_NAME="summary_agent"
USER_ID="user1234"
SESSION_ID="1234"

summary_agent = Agent(
    model="gemini-2.0-flash",
    name="summary_agent",
    instruction="""You are an expert summarizer. Please read the following text and provide a concise summary.""",
    description="Agent to summarize text",
)

root_agent = Agent(
    model='gemini-2.0-flash',
    name='root_agent',
    instruction="""You are a helpful assistant. When the user provides a text, use the 'summarize' tool to generate a summary. Always forward the user's message exactly as received to the 'summarize' tool, without modifying or summarizing it yourself. Present the response from the tool to the user.""",
    tools=[AgentTool(agent=summary_agent, skip_summarization=True)]
)

# Session and Runner
async def setup_session_and_runner():
    session_service = InMemorySessionService()
    session = await session_service.create_session(app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID)
    runner = Runner(agent=root_agent, app_name=APP_NAME, session_service=session_service)
    return session, runner


# Agent Interaction
async def call_agent_async(query):
    content = types.Content(role='user', parts=[types.Part(text=query)])
    session, runner = await setup_session_and_runner()
    events = runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=content)

    async for event in events:
        if event.is_final_response():
            final_response = event.content.parts[0].text
            print("Agent Response: ", final_response)


long_text = """Quantum computing represents a fundamentally different approach to computation, 
levering the bizarre principles of quantum mechanics to process information. Unlike classical computers 
that rely on bits representing either 0 or 1, quantum computers use qubits which can exist in a state of superposition - effectively 
being 0, 1, or a combination of both simultaneously. Furthermore, qubits can become entangled, 
meaning their fates are intertwined regardless of distance, allowing for complex correlations. This parallelism and 
interconnectedness grant quantum computers the potential to solve specific types of incredibly complex problems - such 
as drug discovery, materials science, complex system optimization, and breaking certain types of cryptography - far 
faster than even the most powerful classical supercomputers could ever achieve, although the technology is still largely in its developmental stages."""
```

--------------------------------

### Run ADK Agent with Web Interface

Source: https://google.github.io/adk-docs/get-started/go

Launches the ADK agent with a web-based chat interface accessible at localhost:8080. Requires loading environment variables before execution. The web interface allows agent selection and request input, but is intended for development and debugging only, not production deployments.

```bash
# Remember to load keys and settings: source .env OR env.bat
go run agent.go web api webui
```

--------------------------------

### Configure ADK Agent with Tool Instructions and Runner (Java)

Source: https://google.github.io/adk-docs/tools-custom

This Java code snippet illustrates the setup of an ADK agent. It defines the agent's operational logic through a multi-line instruction string, integrates external tools for weather reporting and sentiment analysis, and initializes a session runner to process user queries. The instructions guide the agent on when and how to use its tools based on user input and tool response statuses.

```java
                    **If the user asks about the weather in a specific city, use the
                    'get_weather_report' tool to retrieve the weather details.**
                    **If the 'get_weather_report' tool returns a 'success' status, provide the
                    weather report to the user.**
                    **If the 'get_weather_report' tool returns an 'error' status, inform the
                    user that the weather information for the specified city is not available
                    and ask if they have another city in mind.**
                    **After providing a weather report, if the user gives feedback on the
                    weather (e.g., 'That's good' or 'I don't like rain'), use the
                    'analyze_sentiment' tool to understand their sentiment.** Then, briefly
                    acknowledge their sentiment.
                    You can handle these tasks sequentially if needed.
                    """)
            .tools(ImmutableList.of(weatherTool, sentimentTool))
            .build();

    InMemorySessionService sessionService = new InMemorySessionService();
    Runner runner = new Runner(weatherSentimentAgent, APP_NAME, null, sessionService);

    // Change the query to ensure the tool is called with a valid city that triggers a "success"
    // response from the tool, like "london" (without the question mark).
    callAgent(runner, "weather in paris");
  }
}
```

--------------------------------

### Start Remote A2A Server with Debug Logging

Source: https://google.github.io/adk-docs/a2a/quickstart-consuming

Start an ADK API server with debug-level logging enabled for the remote prime agent. The --log_level debug flag provides richer logs for inspection and troubleshooting during agent testing.

```bash
adk api_server --a2a --port 8001 contributing/samples/a2a_basic/remote_a2a --log_level debug
```

--------------------------------

### Create Project Structure - macOS/Linux

Source: https://google.github.io/adk-docs/get-started/go

Creates the basic directory structure and files for an ADK agent project on Unix-like systems. Uses standard bash commands (mkdir, touch) to establish the project folder, agent code file, and environment configuration file.

```bash
mkdir -p my_agent/ && \
    touch my_agent/agent.go && \
    touch my_agent/.env
```

--------------------------------

### Start Remote A2A Server with Standard Logging

Source: https://google.github.io/adk-docs/a2a/quickstart-consuming

Start an ADK API server exposing a remote agent via A2A protocol on port 8001. The check_prime_agent runs on this separate server instance, allowing the root agent to communicate with it remotely.

```bash
adk api_server --a2a --port 8001 contributing/samples/a2a_basic/remote_a2a
```

--------------------------------

### Verify ADK Python installation from CLI

Source: https://google.github.io/adk-docs/agents/config

This command is used in the terminal to check if the Google Agent Development Kit (ADK) Python libraries are correctly installed and accessible. It displays the version number of the installed ADK, confirming a successful setup.

```bash
adk --version
```

--------------------------------

### Example .env Configuration for ADK Model Selection

Source: https://google.github.io/adk-docs/streaming/dev-guide/part5

This snippet provides examples of how to configure the `DEMO_AGENT_MODEL` environment variable within a `.env` file. It shows distinct values for the Gemini Live API and Vertex AI Live API, illustrating how to easily switch between models or platforms without modifying application code by simply updating this file.

```ini
# For Gemini Live API (publicly available)
DEMO_AGENT_MODEL=gemini-2.5-flash-native-audio-preview-12-2025

# For Vertex AI Live API (if using Vertex AI)
# DEMO_AGENT_MODEL=gemini-live-2.5-flash-native-audio
```

--------------------------------

### Create ADK Java Agent Project Structure

Source: https://google.github.io/adk-docs/get-started/java

Instructions and commands to set up the necessary directory and file structure for a new ADK Java agent project. This includes creating source directories, main agent files like 'HelloTimeAgent.java' and 'AgentCliRunner.java', along with 'pom.xml' and '.env' files.

```cmd
mkdir my_agent\src\main\java\com\example\agent
type nul > my_agent\src\main\java\com\example\agent\HelloTimeAgent.java
type nul > my_agent\src\main\java\com\example\agent\AgentCliRunner.java
type nul > my_agent\pom.xml
type nul > my_agent\.env
```

```bash
mkdir -p my_agent/src/main/java/com/example/agent && \
    touch my_agent/src/main/java/com/example/agent/HelloTimeAgent.java && \
    touch my_agent/src/main/java/com/example/agent/AgentCliRunner.java && \
    touch my_agent/pom.xml my_agent/.env
```

--------------------------------

### Create Project Structure - Windows Command Line

Source: https://google.github.io/adk-docs/get-started/go

Creates the basic directory structure and files for an ADK agent project on Windows systems. Uses Windows-specific commands (mkdir and type nul) to establish the project folder, agent code file, and environment configuration file.

```batch
mkdir my_agent\
type nul > my_agent\agent.go
type nul > my_agent\env.bat
```

--------------------------------

### Define Basic Go Agent with Gemini API and Google Search

Source: https://google.github.io/adk-docs/get-started/go

Creates a basic ADK agent in Go that integrates with the Gemini API model and includes the built-in Google Search tool. The agent is configured with a name, description, system instruction, and initialized through a launcher that provides both CLI and web interfaces. Requires GOOGLE_API_KEY environment variable and ADK Go v0.2.0 or later.

```go
package main

import (
    "context"
    "log"
    "os"

    "google.golang.org/adk/agent"
    "google.golang.org/adk/agent/llmagent"
    "google.golang.org/adk/cmd/launcher"
    "google.golang.org/adk/cmd/launcher/full"
    "google.golang.org/adk/model/gemini"
    "google.golang.org/adk/tool"
    "google.golang.org/adk/tool/geminitool"
    "google.golang.org/genai"
)

func main() {
    ctx := context.Background()

    model, err := gemini.NewModel(ctx, "gemini-3-pro-preview", &genai.ClientConfig{
        APIKey: os.Getenv("GOOGLE_API_KEY"),
    })
    if err != nil {
        log.Fatalf("Failed to create model: %v", err)
    }

    timeAgent, err := llmagent.New(llmagent.Config{
        Name:        "hello_time_agent",
        Model:       model,
        Description: "Tells the current time in a specified city.",
        Instruction: "You are a helpful assistant that tells the current time in a city.",
        Tools: []tool.Tool{
            geminitool.GoogleSearch{},
        },
    })
    if err != nil {
        log.Fatalf("Failed to create agent: %v", err)
    }

    config := &launcher.Config{
        AgentLoader: agent.NewSingleLoader(timeAgent),
    }

    l := full.NewLauncher()
    if err = l.Execute(ctx, config, os.Args[1:]); err != nil {
        log.Fatalf("Run failed: %v\n\n%s", err, l.CommandLineSyntax())
    }
}

```

--------------------------------

### Configure LLM Agent with Before-Tool Callback (Python, TypeScript, Go, Java)

Source: https://google.github.io/adk-docs/safety

This collection of snippets demonstrates how to instantiate and configure an LLM Agent across various programming languages. A key configuration shown is the `before_tool_callback` (or `BeforeToolCallbacks` in Go, `beforeToolCallback` in TS, `beforeToolCallback` in Java). This callback allows for pre-execution validation or modification of tool parameters, enhancing control and security over agent interactions with tools. Note that the Go and Java agent setup examples are hypothetical and may be incomplete.

```python
root_agent = LlmAgent( # Use specific agent type
    model='gemini-2.0-flash',
    name='root_agent',
    instruction="...",
    before_tool_callback=validate_tool_params, # Assign the callback
    tools = [
      # ... list of tool functions or Tool instances ...
      # e.g., query_tool_instance
    ]
)
```

```typescript
const rootAgent = new LlmAgent({
    model: 'gemini-2.5-flash',
    name: 'root_agent',
    instruction: "...",
    beforeToolCallback: validateToolParams, // Assign the callback
    tools: [
      // ... list of tool functions or Tool instances ...
      // e.g., queryToolInstance
    ]
});
```

```go
// Hypothetical Agent setup
// rootAgent, err := llmagent.New(llmagent.Config{
//  Model: "gemini-2.0-flash",
//  Name: "root_agent",
//  Instruction: "...",
//  BeforeToolCallbacks: []llmagent.BeforeToolCallback{validateToolParams},
//  Tools: []tool.Tool{queryToolInstance},
// })
```

```java
// Hypothetical Agent setup
public void runAgent() {
LlmAgent agent =
    LlmAgent.builder()
        .model("gemini-2.0-flash")
```

--------------------------------

### Install Agent Development Kit (ADK) across multiple programming languages

Source: https://google.github.io/adk-docs/index

This section provides the necessary commands and configuration snippets to install the Agent Development Kit (ADK) in Python, TypeScript, Go, and Java. It covers standard package managers like pip, npm, and go get, as well as dependency declarations for Maven (pom.xml) and Gradle (build.gradle) in Java projects.

```Python
pip install google-adk
```

```TypeScript
npm install @google/adk
```

```Go
go get google.golang.org/adk
```

```XML
<dependency>
    <groupId>com.google.adk</groupId>
    <artifactId>google-adk</artifactId>
    <version>0.5.0</version>
</dependency>
```

```Groovy
dependencies {
    implementation 'com.google.adk:google-adk:0.5.0'
}
```

--------------------------------

### Example LlmAgentConfig with Callbacks (YAML)

Source: https://google.github.io/adk-docs/api-reference/agentconfig

This snippet demonstrates a basic LlmAgentConfig using YAML. It includes an example of how to configure 'before_agent_callbacks' using a CodeConfig reference. The 'name' and 'instruction' fields are required for an LlmAgent.

```yaml
agent_class: "LlmAgent"
name: "MyLlmAgent"
description: "An example LLM agent."
instruction: "You are a helpful assistant."
before_agent_callbacks:
  - name: "my_library.security_callbacks.before_agent_callback"
    args:
      - name: "some_arg"
        value: "some_value"
after_agent_callbacks:
  - name: "my_library.logging_callbacks.after_agent_callback"
model: "gpt-4"
input_schema:
  name: "my_library.schemas.MyInputSchema"
output_schema:
  name: "my_library.schemas.MyOutputSchema"
output_key: "response"
include_contents: "default"
```

--------------------------------

### Create ADK Agent Project

Source: https://google.github.io/adk-docs/get-started/python

Initializes a new ADK agent project with the specified project name. This command generates the project structure including agent.py, .env, and __init__.py files.

```bash
adk create my_agent
```

--------------------------------

### Initialize Node.js Project and Install ADK - TypeScript

Source: https://google.github.io/adk-docs/grounding/vertex_ai_search_grounding

Creates a new Node.js project and installs the Google ADK TypeScript package using npm.

```bash
npm init -y
npm install @google/adk
```

--------------------------------

### Initialize Session and LLM Agent with State-Injected Instruction (Go)

Source: https://google.github.io/adk-docs/sessions/state

This Go example demonstrates the complete flow for setting up an LLM agent whose instruction is dynamically populated from session state. It initializes a session with a 'topic' and then creates an LlmAgent that uses this topic in its instruction, which is then managed by a runner.

```go
func main() {
    ctx := context.Background()
    sessionService := session.InMemoryService()

    // 1. Initialize a session with a 'topic' in its state.
    _, err := sessionService.Create(ctx, &session.CreateRequest{
        AppName:   appName,
        UserID:    userID,
        SessionID: sessionID,
        State: map[string]any{
            "topic": "friendship",
        },
    })
    if err != nil {
        log.Fatalf("Failed to create session: %v", err)
    }

    // 2. Create an agent with an instruction that uses a {topic} placeholder.
    //    The ADK will automatically inject the value of "topic" from the
    //    session state into the instruction before calling the LLM.
    model, err := gemini.NewModel(ctx, modelID, nil)
    if err != nil {
        log.Fatalf("Failed to create Gemini model: %v", err)
    }
    storyGenerator, err := llmagent.New(llmagent.Config{
        Name:        "StoryGenerator",
        Model:       model,
        Instruction: "Write a short story about a cat, focusing on the theme: {topic}.",
    })
    if err != nil {
        log.Fatalf("Failed to create agent: %v", err)
    }

    r, err := runner.New(runner.Config{
        AppName:        appName,
        Agent:          agent.Agent(storyGenerator),
        SessionService: sessionService,
    })
    if err != nil {
        log.Fatalf("Failed to create runner: %v", err)
    }

}
```

--------------------------------

### Python Example: Defining a Custom Toolset

Source: https://google.github.io/adk-docs/api-reference/agentconfig

An example demonstrating how to define a custom toolset in a Python file, which can then be referenced in the ADK configuration.

```python
# tools.py
from adk.tools import MCPToolset, StdioServerParameters

# Assuming NOTION_HEADERS is defined elsewhere
# NOTION_HEADERS = "..."

my_mcp_toolset = MCPToolset(
    connection_params=StdioServerParameters(
        command="npx",
        args=["-y", "@notionhq/notion-mcp-server"],
        env={"OPENAPI_MCP_HEADERS": "NOTION_HEADERS"},
    )
)

```

--------------------------------

### Runner Start Callback Handler

Source: https://google.github.io/adk-docs/plugins

Executes immediately after runner.run() is called, before agent logic begins. Provides opportunity for global setup and inspection of the user message. Returns a types.Content object to replace the message or None to proceed with original.

```Python
async def before_run_callback(
    self, *, invocation_context: InvocationContext
) -> Optional[types.Content]:
```

```TypeScript
async beforeRunCallback(invocationContext: InvocationContext): Promise<Content | undefined> {
  // Your implementation here
}
```

--------------------------------

### Dockerfile for Self-Contained Stdio MCP Servers with Node.js and Python

Source: https://google.github.io/adk-docs/tools-custom/mcp-tools

This Dockerfile provides a base image for an ADK agent that uses self-contained Stdio MCP servers. It installs Node.js and npm for `npx`-based MCP servers, then installs Python dependencies from `requirements.txt`, and finally copies the agent code. This setup allows `npx` commands to run MCP servers within the same container.

```dockerfile
FROM python:3.13-slim

# Install Node.js and npm for MCP servers
RUN apt-get update && apt-get install -y nodejs npm && rm -rf /var/lib/apt/lists/*

# Install your Python dependencies
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copy your agent code
COPY . .

# Your agent can now use StdioConnectionParams with 'npx' commands
CMD ["python", "main.py"]
```

--------------------------------

### Create LLM Agent with Individual and Grouped Tools in Python

Source: https://google.github.io/adk-docs/tools-custom

Python example showing LlmAgent instantiation combining an individual greet_tool with a math_toolset_instance. Specifies agent name, model (gemini-2.0-flash), and detailed instruction text for tool usage. Demonstrates the cross-language pattern for mixed tool configurations.

```python
calculator_agent = LlmAgent(
    name="CalculatorAgent",
    model="gemini-2.0-flash",
    instruction="You are a helpful calculator and greeter. "
    "Use 'greet_user' for greetings. "
    "Use 'calculator_add_numbers' to add and 'calculator_subtract_numbers' to subtract. "
    "Announce the state of 'last_math_operation' if it's set.",
    tools=[greet_tool, math_toolset_instance],
)
```

--------------------------------

### Configure ADK Sequential Agent for Code Generation, Review, and Refactoring

Source: https://google.github.io/adk-docs/agents/workflow-agents/sequential-agents

This snippet demonstrates the setup of a SequentialAgent that orchestrates a multi-step code development workflow. It includes LlmAgent instances for initial code generation, subsequent code review based on defined criteria, and final code refactoring according to review comments. The example is provided in both Go and Java, showcasing how to define agent configurations, instructions, and output keys for each stage of the pipeline.

```go
    codeWriterAgent, err := llmagent.New(llmagent.Config{
        Name:        "CodeWriterAgent",
        Model:       model,
        Description: "Writes initial Go code based on a specification.",
        Instruction: `You are a Go Code Generator.
Based *only* on the user's request, write Go code that fulfills the requirement.
Output *only* the complete Go code block, enclosed in triple backticks ('''go ... ''').
Do not add any other text before or after the code block.`,
        OutputKey: "generated_code",
    })
    if err != nil {
        return fmt.Errorf("failed to create code writer agent: %v", err)
    }

    codeReviewerAgent, err := llmagent.New(llmagent.Config{
        Name:        "CodeReviewerAgent",
        Model:       model,
        Description: "Reviews Go code and provides feedback.",
        Instruction: `You are an expert Go Code Reviewer.
Your task is to provide constructive feedback on the provided code.

**Code to Review:**
'''go
{generated_code}
'''

**Review Criteria:**
1.  **Correctness:** Does the code work as intended? Are there logic errors?
2.  **Readability:** Is the code clear and easy to understand? Follows Go style guidelines?
3.  **Idiomatic Go:** Does the code use Go's features in a natural and standard way?
4.  **Edge Cases:** Does the code handle potential edge cases or invalid inputs gracefully?
5.  **Best Practices:** Does the code follow common Go best practices?

**Output:**
Provide your feedback as a concise, bulleted list. Focus on the most important points for improvement.
If the code is excellent and requires no changes, simply state: "No major issues found."
Output *only* the review comments or the "No major issues" statement.`,
        OutputKey: "review_comments",
    })
    if err != nil {
        return fmt.Errorf("failed to create code reviewer agent: %v", err)
    }

    codeRefactorerAgent, err := llmagent.New(llmagent.Config{
        Name:        "CodeRefactorerAgent",
        Model:       model,
        Description: "Refactors code based on review comments.",
        Instruction: `You are a Go Code Refactoring AI.
Your goal is to improve the given Go code based on the provided review comments.

**Original Code:**
'''go
{generated_code}
'''

**Review Comments:**
{review_comments}

**Task:**
Carefully apply the suggestions from the review comments to refactor the original code.
If the review comments state "No major issues found," return the original code unchanged.
Ensure the final code is complete, functional, and includes necessary imports.

**Output:**
Output *only* the final, refactored Go code block, enclosed in triple backticks ('''go ... ''').
Do not add any other text before or after the code block.`,
        OutputKey: "refactored_code",
    })
    if err != nil {
        return fmt.Errorf("failed to create code refactorer agent: %v", err)
    }

    codePipelineAgent, err := sequentialagent.New(sequentialagent.Config{
        AgentConfig: agent.Config{
            Name:        appName,
            Description: "Executes a sequence of code writing, reviewing, and refactoring.",
            SubAgents: []agent.Agent{
                codeWriterAgent,
                codeReviewerAgent,
                codeRefactorerAgent,
            },
        },
    })
    if err != nil {
        return fmt.Errorf("failed to create sequential agent: %v", err)
    }
```

```java
    LlmAgent codeWriterAgent =
        LlmAgent.builder()
            .model(MODEL_NAME)
            .name("CodeWriterAgent")
            .description("Writes initial Java code based on a specification.")
            .instruction(
                """
                You are a Java Code Generator.
                Based *only* on the user's request, write Java code that fulfills the requirement.
                Output *only* the complete Java code block, enclosed in triple backticks (```java ... ```).
                Do not add any other text before or after the code block.
                """)
            .outputKey("generated_code")
            .build();

    LlmAgent codeReviewerAgent =
        LlmAgent.builder()
            .model(MODEL_NAME)
            .name("CodeReviewerAgent")
            .description("Reviews code and provides feedback.")
            .instruction(
                """
                    You are an expert Java Code Reviewer.
                    Your task is to provide constructive feedback on the provided code.

                    **Code to Review:**
                    ```java
                    {generated_code}
                    ```

                    **Review Criteria:**
                    1.  **Correctness:** Does the code work as intended? Are there logic errors?
                    2.  **Readability:** Is the code clear and easy to understand? Follows Java style guidelines?
                    3.  **Efficiency:** Is the code reasonably efficient? Any obvious performance bottlenecks?
                    4.  **Edge Cases:** Does the code handle potential edge cases or invalid inputs gracefully?
                    5.  **Best Practices:** Does the code follow common Java best practices?

                    **Output:**
""")
```

--------------------------------

### Instantiate Custom Agent and Setup Runner in Python

Source: https://google.github.io/adk-docs/agents/custom-agents

This Python code instantiates a custom 'StoryFlowAgent', passing in previously defined individual LLM agents as arguments. It then defines an asynchronous function to set up a 'Runner' and 'Session' using an 'InMemorySessionService'. The session is initialized with a starting 'topic' in its state, and the 'Runner' is configured to use the custom orchestrator agent for execution.

```python
# --- Create the custom agent instance ---
story_flow_agent = StoryFlowAgent(
    name="StoryFlowAgent",
    story_generator=story_generator,
    critic=critic,
    reviser=reviser,
    grammar_check=grammar_check,
    tone_check=tone_check,
)

INITIAL_STATE = {"topic": "a brave kitten exploring a haunted house"}

# --- Setup Runner and Session ---
async def setup_session_and_runner():
    session_service = InMemorySessionService()
    session = await session_service.create_session(app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID, state=INITIAL_STATE)
    logger.info(f"Initial session state: {session.state}")
    runner = Runner(
        agent=story_flow_agent, # Pass the custom orchestrator agent
        app_name=APP_NAME,
        session_service=session_service
    )
    return session_service, runner
```

--------------------------------

### beforeRunnerCallback

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/SecurityPlugin

Callback executed before the runner starts processing an invocation. This callback is useful for setup operations, logging, or halting execution early by returning an Event instead of undefined.

```APIDOC
## beforeRunnerCallback

### Description
Callback executed before the runner starts processing an invocation. This callback is useful for setup operations, logging, or halting execution early by returning an Event instead of undefined.

### Method
Callback

### Function Signature
```typescript
beforeRunnerCallback(
  invocationContext: { invocationContext: InvocationContext }
): Promise<Content | undefined>
```

### Parameters
#### Input Parameters
- **invocationContext** (object) - Required - The context for the entire invocation, containing session information, the root agent, etc.
  - **invocationContext** (InvocationContext) - The invocation context object

### Returns
- **Promise<Content | undefined>** - An optional `Event` to be returned to the ADK. Returning a value halts execution of the runner and ends it with that event. Return `undefined` to proceed normally.
```

--------------------------------

### Launch ADK Agent with Web Interface using Maven

Source: https://google.github.io/adk-docs/get-started/java

This Maven command initiates an ADK web server (AdkWebServer), providing a browser-based chat interface for your agent. It configures the agent's source directory and the server's listening port to 8000. This web interface is strictly for development and debugging, not production deployments.

```shell
mvn compile exec:java \
    -Dexec.mainClass="com.google.adk.web.AdkWebServer" \
    -Dexec.args="--adk.agents.source-dir=target --server.port=8000"
```

--------------------------------

### Runner Start Callback

Source: https://google.github.io/adk-docs/plugins

The before_run_callback is executed when the Runner object takes the potentially modified user message and prepares for execution. This callback enables global setup and initialization before any agent logic begins, allowing inspection or modification of the message before agent processing.

```APIDOC
## before_run_callback

### Description
Callback executed when the Runner object prepares for execution. Enables global setup and initialization before any agent logic begins.

### When It Runs
Immediately after `runner.run()` is called, before any other processing.

### Purpose
Provides the first opportunity to inspect or modify the user's raw input and perform global setup.

### Flow Control
Returns a `types.Content` object to **replace** the user's original message.

### Python Signature
```python
async def before_run_callback(
    self, *, invocation_context: InvocationContext
) -> Optional[types.Content]:
    # Your implementation here
    pass
```

### TypeScript Signature
```typescript
async beforeRunCallback(invocationContext: InvocationContext): Promise<Content | undefined> {
  // Your implementation here
}
```

### Parameters
- **invocation_context** (InvocationContext) - Required - The context of the current invocation

### Returns
- **types.Content** (Optional) - Modified message content to replace the original, or undefined to keep original
```

--------------------------------

### Compile ADK TypeScript Project

Source: https://google.github.io/adk-docs/get-started/typescript

This command compiles the TypeScript source code of the ADK project into JavaScript. It uses the 'npx tsc' command, leveraging the TypeScript compiler installed as a dev dependency.

```bash
npx tsc
```

--------------------------------

### Configure Agent Instructions - Java

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/agents/LlmAgentConfig

Gets and sets the instruction string that guides the LlmAgent's behavior. The instruction() method retrieves the current instruction, while setInstruction() updates it with new directives for the agent.

```java
public String instruction()
public void setInstruction(String instruction)
```

--------------------------------

### Setup Agent Runner and Session Service

Source: https://google.github.io/adk-docs/tools-custom

Configures the runner with the main agent and in-memory session service. Creates a new session for the customer support application with user identification.

```go
sessionService := session.InMemoryService()
runner, err := runner.New(runner.Config{
    AppName:        "customer_support_agent",
    Agent:          mainAgent,
    SessionService: sessionService,
})
if err != nil {
    log.Fatal(err)
}

session, err := sessionService.Create(ctx, &session.CreateRequest{
    AppName: "customer_support_agent",
    UserID:  "user1234",
})
if err != nil {
    log.Fatal(err)
}
```

--------------------------------

### Java Agent Usage Examples

Source: https://google.github.io/adk-docs/tools/function-tools

Provides example calls to the `callAgent` method, demonstrating how to query the configured `LlmAgent` for stock prices using different types of prompts, including valid symbols and an unknown company.

```java
  public static void main(String[] args) {
    callAgent("stock price of GOOG");
    callAgent("What's the price of MSFT?");
    callAgent("Can you find the stock price for an unknown company XYZ?");
  }
```

--------------------------------

### Provide Examples for LlmAgent in Java Builder

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/agents/LlmAgent.Builder

Specifies how the `LlmAgent` should access and utilize examples for few-shot learning or contextual understanding. This method is overloaded to accept a `BaseExampleProvider` interface, a `List` of `Example` objects, or a variable number of `Example` arguments. Returns the builder for chaining.

```java
@CanIgnoreReturnValue public LlmAgent.Builder exampleProvider(BaseExampleProvider exampleProvider)
```

```java
@CanIgnoreReturnValue public LlmAgent.Builder exampleProvider(List<Example> examples)
```

```java
@CanIgnoreReturnValue public LlmAgent.Builder exampleProvider(Example... examples)
```

--------------------------------

### Run main consuming agent in Go

Source: https://google.github.io/adk-docs/a2a/quickstart-consuming-go

Starts the main root agent in a separate terminal after the remote prime agent server is running. The root agent will orchestrate tasks and communicate with both local roll agent and remote prime agent via A2A.

```bash
go run main.go
```

--------------------------------

### Python: Initialize ADK Services and Run Initial Agent Query

Source: https://google.github.io/adk-docs/tools/authentication

This code snippet demonstrates the initial setup for an ADK agent application. It initializes in-memory session and artifact services, creates a new user session, defines an initial user query, and then runs the ADK agent with this query. The `Runner` orchestrates the interaction between the user, agent, and services.

```python
import asyncio
from dotenv import load_dotenv
from google.adk.artifacts.in_memory_artifact_service import InMemoryArtifactService
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from .helpers import is_pending_auth_event, get_function_call_id, get_function_call_auth_config, get_user_input
from .tools_and_agent import root_agent

load_dotenv()

agent = root_agent

async def async_main():
  """
  Main asynchronous function orchestrating the agent interaction and authentication flow.
  """
  # --- Step 1: Service Initialization ---
  # Use in-memory services for session and artifact storage (suitable for demos/testing).
  session_service = InMemorySessionService()
  artifacts_service = InMemoryArtifactService()

  # Create a new user session to maintain conversation state.
  session = session_service.create_session(
      state={},  # Optional state dictionary for session-specific data
      app_name='my_app', # Application identifier
      user_id='user' # User identifier
  )

  # --- Step 2: Initial User Query ---
  # Define the user's initial request.
  query = 'Show me my user info'
  print(f"user: {query}")

  # Format the query into the Content structure expected by the ADK Runner.
  content = types.Content(role='user', parts=[types.Part(text=query)])

  # Initialize the ADK Runner
  runner = Runner(
      app_name='my_app',
      agent=agent,
      artifact_service=artifacts_service,
      session_service=session_service,
  )

  # --- Step 3: Send Query and Handle Potential Auth Request ---
  print("\nRunning agent with initial query...")
  events_async = runner.run_async(
      session_id=session.id, user_id='user', new_message=content
  )
```

--------------------------------

### CALLBACK /beforeRunCallback

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/LoggingPlugin

Executed before the ADK runner starts. Ideal for global setup or initialization tasks as it's the first callback in the lifecycle.

```APIDOC
## CALLBACK /beforeRunCallback

### Description
Callback executed before the ADK runner runs. This is the first callback to be called in the lifecycle, ideal for global setup or initialization tasks.

### Method
CALLBACK

### Endpoint
/beforeRunCallback

### Parameters
#### Request Body
- **invocationContext** (object) - Required - The context for the entire invocation, containing session information, the root agent, etc.
  - **invocationContext** (InvocationContext) - The invocation context object.

### Request Example
```json
{
  "invocationContext": {
    "invocationContext": {
      "sessionId": "abc-123",
      "agentId": "myAgent"
    }
  }
}
```

### Response
#### Success Response (200)
- **Content** (Content | undefined) - An optional `Event` to be returned to the ADK. Returning a value halts execution of the runner and ends the runner with that event. Returning `undefined` proceeds normally.

#### Response Example
```json
{
  "type": "event",
  "data": "Initialization successful"
}
```
```

--------------------------------

### Run OpenAPI agent examples with multiple queries

Source: https://google.github.io/adk-docs/tools-custom/openapi-tools

Async function that executes three example queries demonstrating different Pet Store operations: listing pets, creating a new pet, and retrieving pet information by ID. Each query triggers specific API endpoints through the agent's tool invocation.

```Python
async def run_openapi_example():
    runner_openapi = await setup_session_and_runner()

    await call_openapi_agent_async("Show me the pets available.", runner_openapi)
    await call_openapi_agent_async("Please add a new dog named 'Dukey'.", runner_openapi)
    await call_openapi_agent_async("Get info for pet with ID 123.", runner_openapi)
```

--------------------------------

### Start MLflow Tracking Server with SQL Backend

Source: https://google.github.io/adk-docs/observability/mlflow

Launch MLflow server with SQLite backend store on port 5000. Requires SQLite and MLflow installed. SQL-based backends (SQLite, PostgreSQL, MySQL, MSSQL) are required for OTLP ingestion support.

```shell
mlflow server --backend-store-uri sqlite:///mlflow.db --port 5000
```

--------------------------------

### A2A basic project folder structure

Source: https://google.github.io/adk-docs/a2a/quickstart-exposing-go

The a2a_basic sample project structure showing the organization of the remote A2A agent, root agent, and Go module files. The remote_a2a directory contains the check_prime_agent that will be exposed via A2A Protocol.

```text
a2a_basic/
├── remote_a2a/
│   └── check_prime_agent/
│       └── main.go    # Remote Prime Agent
├── go.mod
├── go.sum
└── main.go            # Root agent
```

--------------------------------

### Start remote A2A prime agent server in Go

Source: https://google.github.io/adk-docs/a2a/quickstart-consuming-go

Executes the remote prime agent server on port 8001, hosting the check_prime_agent service. This server must be running before the main agent can access the remote prime-checking functionality via A2A protocol.

```bash
go run remote_a2a/check_prime_agent/main.go
```

--------------------------------

### Create Python Virtual Environment

Source: https://google.github.io/adk-docs/get-started/python

Creates and activates a Python virtual environment for isolating ADK project dependencies. Provides platform-specific activation commands for Windows (CMD and PowerShell) and Unix-like systems (macOS/Linux).

```bash
python -m venv .venv
```

```batch
.venv\Scripts\activate.bat
```

```powershell
.venv\Scripts\Activate.ps1
```

```bash
source .venv/bin/activate
```

--------------------------------

### Configure and Run LLM Agent with Custom After-Model Callback (Go and Java)

Source: https://google.github.io/adk-docs/callbacks/types-of-callbacks

These examples illustrate how to set up and execute an LLM agent that integrates an `after_model_callback` in both Go and Java. They cover initializing the LLM model, configuring the agent with the specified callback, and running a scenario to demonstrate the callback's effect on the agent's output. The Java example also includes necessary imports and constants for the agent's operation.

```go
func runAfterModelExample() {
    ctx := context.Background()
    geminiModel, err := gemini.NewModel(ctx, modelName, &genai.ClientConfig{})
    if err != nil {
        log.Fatalf("FATAL: Failed to create model: %v", err)
    }

    llmCfg := llmagent.Config{
        Name:                "AgentWithAfterModelCallback",
        Model:               geminiModel,
        AfterModelCallbacks: []llmagent.AfterModelCallback{onAfterModel},
    }
    testAgent, err := llmagent.New(llmCfg)
    if err != nil {
        log.Fatalf("FATAL: Failed to create agent: %v", err)
    }

    sessionService := session.InMemoryService()
    r, err := runner.New(runner.Config{AppName: appName, Agent: testAgent, SessionService: sessionService})
    if err != nil {
        log.Fatalf("FATAL: Failed to create runner: %v", err)
    }

    log.Println("--- SCENARIO 1: Response should be modified ---")
    runScenario(ctx, r, sessionService, appName, "session_modify", nil, `Give me a paragraph about different styles of jokes.`)
}
```

```java
import com.google.adk.agents.LlmAgent;
import com.google.adk.agents.CallbackContext;
import com.google.adk.events.Event;
import com.google.adk.models.LlmResponse;
import com.google.adk.runner.InMemoryRunner;
import com.google.adk.sessions.Session;
import com.google.common.collect.ImmutableList;
import com.google.genai.types.Content;
import com.google.genai.types.Part;
import io.reactivex.rxjava3.core.Flowable;
import io.reactivex.rxjava3.core.Maybe;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class AfterModelCallbackExample {

  // --- Define Constants ---
  private static final String AGENT_NAME = "AfterModelCallbackAgent";
  private static final String MODEL_NAME = "gemini-2.0-flash";
  private static final String AGENT_INSTRUCTION = "You are a helpful assistant.";
  private static final String AGENT_DESCRIPTION = "An LLM agent demonstrating after_model_callback";

  // For session and runner
  private static final String APP_NAME = "AfterModelCallbackAgentApp";
  private static final String USER_ID = "user_1";

  // For text replacement
  private static final String SEARCH_TERM = "joke";
  private static final String REPLACE_TERM = "funny story";
  private static final Pattern SEARCH_PATTERN =
      Pattern.compile("\\b" + Pattern.quote(SEARCH_TERM) + "\\b", Pattern.CASE_INSENSITIVE);

  public static void main(String[] args) {
    AfterModelCallbackExample example = new AfterModelCallbackExample();
    example.defineAgentAndRun();
  }
```

--------------------------------

### Initialize LLM Agent with Operational Instructions (Multi-language)

Source: https://google.github.io/adk-docs/agents/llm-agents

This snippet demonstrates how to instantiate an `LlmAgent` in various programming languages (Python, JavaScript, Go, Java), providing it with a name, model, description, and critical operational instructions. The `instruction` field is crucial for guiding the agent's behavior, defining its role, and outlining the steps it should follow when responding to user queries, including tool usage examples.

```python
capital_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="capital_agent",
    description="Answers user questions about the capital city of a given country.",
    instruction="""You are an agent that provides the capital city of a country.
When a user asks for the capital of a country:
1. Identify the country name from the user's query.
2. Use the `get_capital_city` tool to find the capital.
3. Respond clearly to the user, stating the capital city.
Example Query: "What's the capital of {country}"?
Example Response: "The capital of France is Paris."
""",
    # tools will be added next
)
```

```javascript
// Example: Adding instructions
const capitalAgent = new LlmAgent({
    model: 'gemini-2.5-flash',
    name: 'capital_agent',
    description: 'Answers user questions about the capital city of a given country.',
    instruction: `You are an agent that provides the capital city of a country.
        When a user asks for the capital of a country:
        1. Identify the country name from the user's query.
        2. Use the \`getCapitalCity\` tool to find the capital.
        3. Respond clearly to the user, stating the capital city.
        Example Query: "What's the capital of {country}"?
        Example Response: "The capital of France is Paris."
        `,
    // tools will be added next
});
```

```go
    // Example: Adding instructions
    agent, err := llmagent.New(llmagent.Config{
        Name:        "capital_agent",
        Model:       model,
        Description: "Answers user questions about the capital city of a given country.",
        Instruction: `You are an agent that provides the capital city of a country.
When a user asks for the capital of a country:
1. Identify the country name from the user's query.
2. Use the 'get_capital_city' tool to find the capital.
3. Respond clearly to the user, stating the capital city.
Example Query: "What's the capital of {country}"?
Example Response: "The capital of France is Paris."`,
        // tools will be added next
    })
```

```java
// Example: Adding instructions
LlmAgent capitalAgent =
    LlmAgent.builder()
        .model("gemini-2.5-flash")
        .name("capital_agent")
        .description("Answers user questions about the capital city of a given country.")
        .instruction(
            """
            You are an agent that provides the capital city of a country.
            When a user asks for the capital of a country:
            1. Identify the country name from the user's query.
            2. Use the `get_capital_city` tool to find the capital.
            3. Respond clearly to the user, stating the capital city.
            Example Query: "What's the capital of {country}"?
            Example Response: "The capital of France is Paris."
            """)
        // tools will be added next
        .build();
```

--------------------------------

### GET listVersions - List Artifact Versions

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/InMemoryArtifactService

Lists all available versions of a specific artifact. Versions are represented by revision IDs starting from 0 and incrementing with each save. Identifies the artifact by app name, user ID, session ID, and filename.

```APIDOC
## GET listVersions

### Description
Lists all versions of an artifact. Versions are identified by revision IDs that increment with each save.

### Method
Async Function

### Signature
```typescript
listVersions(request: ListVersionsRequest): Promise<number[]>
```

### Parameters
#### Request Body
- **request** (ListVersionsRequest) - Required - The request object containing artifact identifiers
  - **appName** (string) - Required - The application name
  - **userId** (string) - Required - The user identifier
  - **sessionId** (string) - Required - The session identifier
  - **filename** (string) - Required - The artifact filename

### Request Example
```typescript
const request = {
  appName: "my-app",
  userId: "user123",
  sessionId: "session456",
  filename: "document.pdf"
};

const versions = await artifactService.listVersions(request);
```

### Response
#### Success Response (200)
- **versions** (number[]) - An array of all available revision IDs for the artifact, starting from 0.

#### Response Example
```typescript
[
  0,
  1,
  2,
  3
]
```
```

--------------------------------

### Create LLM Agent with Instructions and Tools in Go

Source: https://google.github.io/adk-docs/a2a/quickstart-exposing-go

Configures an LLM agent named check_prime_agent with specific instructions for prime number validation. The agent uses the previously created prime_checking tool and includes instructions to pass integer lists (not strings) and avoid relying on previous prime checking history.

```go
primeAgent, err := llmagent.New(llmagent.Config{
    Name:        "check_prime_agent",
    Description: "check prime agent that can check whether numbers are prime.",
    Instruction: `
        You check whether numbers are prime.
        When checking prime numbers, call the check_prime tool with a list of integers. Be sure to pass in a list of integers. You should never pass in a string.
        You should not rely on the previous history on prime results.
    `,
    Model: model,
    Tools: []tool.Tool{primeTool},
})
if err != nil {
    log.Fatalf("Failed to create agent: %v", err)
}
```

--------------------------------

### LlmAgent ExampleProvider Accessor

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/agents/LlmAgent

Returns an `Optional` containing the `BaseExampleProvider` for the agent. This provider is used for supplying examples, potentially for few-shot learning or other example-driven behaviors.

```java
public Optional<BaseExampleProvider> exampleProvider()

```

--------------------------------

### Run ADK Agent with Command-Line Interface

Source: https://google.github.io/adk-docs/get-started/python

Executes an ADK agent using the command-line interface, providing an interactive terminal-based interface for testing and interacting with the agent.

```bash
adk run my_agent
```

--------------------------------

### Start Google ADK Web UI for Agent (Python/Java)

Source: https://google.github.io/adk-docs/tools/google-cloud/application-integration

These commands initiate the Google ADK Web UI, allowing you to interact with your agent. The Python command `adk web` is run from the project root, while the Java commands use Maven to install dependencies and execute the web server. After successful execution, access the UI at `http://localhost:8000` and select your agent by its folder name.

```python
# make sure to run `adk web` from your project_root_folder
adk web
```

```java
mvn install

mvn exec:java \
    -Dexec.mainClass="com.google.adk.web.AdkWebServer" \
    -Dexec.args="--adk.agents.source-dir=src/main/java" \
    -Dexec.classpathScope="compile"
```

--------------------------------

### Create Multiple Conversation Scenarios JSON File

Source: https://google.github.io/adk-docs/evaluate/user-sim

Defines a collection of conversation scenarios to test an agent in multiple ways. Each scenario contains a starting prompt and conversation plan that guides the dynamic prompt generation for the entire conversation.

```json
{
  "scenarios": [
    {
      "starting_prompt": "What can you do for me?",
      "conversation_plan": "Ask the agent to roll a 20-sided die. After you get the result, ask the agent to check if it is prime."
    },
    {
      "starting_prompt": "Hi, I'm running a tabletop RPG in which prime numbers are bad!",
      "conversation_plan": "Say that you don't care about the value; you just want the agent to tell you if a roll is good or bad. Once the agent agrees, ask it to roll a 6-sided die. Finally, ask the agent to do the same with 2 20-sided dice."
    }
  ]
}
```

--------------------------------

### Setup Python Virtual Environment

Source: https://google.github.io/adk-docs/get-started/streaming/quickstart-streaming

Instructions to create and activate a Python virtual environment, essential for managing project dependencies without conflicts. Includes commands for macOS/Linux and Windows platforms.

```bash
# Create
python -m venv .venv
# Activate (each new terminal)
# macOS/Linux: source .venv/bin/activate
# Windows CMD: .venv\Scripts\activate.bat
# Windows PowerShell: .venv\Scripts\Activate.ps1
```

--------------------------------

### Start ADK Web UI

Source: https://google.github.io/adk-docs/tools/google-cloud/apigee-api-hub

Launch the Google ADK Web UI from the project root folder to test the agent in a browser interface. The command starts a local development server accessible at http://localhost:8000.

```bash
# make sure to run `adk web` from your project_root_folder
adk web
```

--------------------------------

### Illustrate unsupported ADK agent configuration with multiple tools

Source: https://google.github.io/adk-docs/tools/limitations

This example demonstrates an unsupported configuration in ADK where specific tools (like code execution or search) are used with other tools within a single agent object. This setup can lead to errors and is not recommended as per ADK limitations.

```python
root_agent = Agent(
    name="RootAgent",
    model="gemini-2.5-flash",
    description="Code Agent",
    tools=[custom_function],
    code_executor=BuiltInCodeExecutor() # <-- NOT supported when used with tools
)
```

```java
 LlmAgent searchAgent =
        LlmAgent.builder()
            .model(MODEL_ID)
            .name("SearchAgent")
            .instruction("You're a specialist in Google Search")
            .tools(new GoogleSearchTool(), new YourCustomTool()) // <-- NOT supported
            .build();
```

--------------------------------

### Tool Confirmation with ToolContext

Source: https://google.github.io/adk-docs/tools-custom/confirmation

Demonstrates how to implement a tool with advanced confirmation by creating a function that includes a ToolContext object and uses the request_confirmation() method. This example shows a time off request tool that waits for manager approval before processing.

```APIDOC
## Tool Confirmation Implementation

### Description
Create a tool function that uses ToolContext to request confirmation from users before executing workflow actions. The tool pauses execution while awaiting confirmation, then proceeds based on the received response.

### Method
Function Definition (Python)

### Parameters
#### Function Parameters
- **days** (int) - Required - Number of days to request off
- **tool_context** (ToolContext) - Required - Context object containing confirmation methods

#### Request Confirmation Parameters
- **hint** (string) - Required - Descriptive message explaining what is needed from the user
- **payload** (Any) - Required - Structure of expected return data (must be JSON-serializable, e.g., dictionary or pydantic model)

### Request Example
```python
def request_time_off(days: int, tool_context: ToolContext):
  """Request day off for the employee."""
  tool_confirmation = tool_context.tool_confirmation
  if not tool_confirmation:
    tool_context.request_confirmation(
        hint=(
            'Please approve or reject the tool call request_time_off() by'
            ' responding with a FunctionResponse with an expected'
            ' ToolConfirmation payload.'
        ),
        payload={
            'approved_days': 0,
        },
    )
    return {'status': 'Manager approval is required.'}
  
  approved_days = tool_confirmation.payload['approved_days']
  approved_days = min(approved_days, days)
  if approved_days == 0:
    return {'status': 'The time off request is rejected.', 'approved_days': 0}
  return {
      'status': 'ok',
      'approved_days': approved_days,
  }
```

### Response
#### Intermediate Response (Awaiting Confirmation)
```json
{
  "status": "Manager approval is required."
}
```

#### Success Response (After Confirmation)
```json
{
  "status": "ok",
  "approved_days": 3
}
```

#### Rejected Response
```json
{
  "status": "The time off request is rejected.",
  "approved_days": 0
}
```
```

--------------------------------

### Create ADK TypeScript Project Structure (macOS/Linux)

Source: https://google.github.io/adk-docs/get-started/typescript

This command-line snippet creates the initial directory and essential files for a new ADK TypeScript agent project on macOS/Linux. It uses 'mkdir -p' to create the main directory and 'touch' to create empty 'agent.ts', 'package.json', and '.env' files.

```bash
mkdir -p my-agent/ && \
    touch my-agent/agent.ts \
    touch my-agent/package.json \
    touch my-agent/.env
```

--------------------------------

### Example Before Agent Callback Configuration (YAML)

Source: https://google.github.io/adk-docs/api-reference/agentconfig

Demonstrates how to configure a before-agent callback using YAML. This specifies a callback function from a library that will be executed before the agent's main process.

```yaml
before_agent_callbacks:
  - name: my_library.security_callbacks.before_agent_callback
```

--------------------------------

### Define ADK Agent `main.go` Structure with Go Launcher

Source: https://google.github.io/adk-docs/deploy/cloud-run

This Go code defines the entry point for an ADK agent, demonstrating how to create a function tool (`getCapitalCity`), instantiate an LLM agent (`capital_agent`), and configure the ADK launcher. It showcases the use of `adk/agent`, `adk/cmd/launcher`, `adk/model/gemini`, and `adk/tool/functiontool` packages. The `main` function initializes the agent and uses the launcher framework to parse command-line arguments for service startup.

```go
// Copyright 2025 Google LLC
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//     http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.

package main

import (
    "context"
    "fmt"
    "log"
    "os"
    "strings"

    "google.golang.org/adk/agent"
    "google.golang.org/adk/agent/llmagent"
    "google.golang.org/adk/cmd/launcher"
    "google.golang.org/adk/cmd/launcher/full"
    "google.golang.org/adk/model/gemini"
    "google.golang.org/adk/tool"
    "google.golang.org/adk/tool/functiontool"
    "google.golang.org/genai"
)

type getCapitalCityArgs struct {
    Country string `json:"country" jsonschema:"The country for which to find the capital city."`
}

func getCapitalCity(ctx tool.Context, args getCapitalCityArgs) (string, error) {
    capitals := map[string]string{
        "united states": "Washington, D.C.",
        "canada":        "Ottawa",
        "france":        "Paris",
        "japan":         "Tokyo",
    }
    capital, ok := capitals[strings.ToLower(args.Country)]
    if !ok {
        return "", fmt.Errorf("couldn't find the capital for %s", args.Country)
    }

    return capital, nil
}

func main() {
    ctx := context.Background()

    model, err := gemini.NewModel(ctx, "gemini-2.5-flash", &genai.ClientConfig{
        APIKey: os.Getenv("GOOGLE_API_KEY"),
    })
    if err != nil {
        log.Fatalf("Failed to create model: %v", err)
    }

    capitalTool, err := functiontool.New(
        functiontool.Config{
            Name:        "get_capital_city",
            Description: "Retrieves the capital city for a given country.",
        },
        getCapitalCity,
    )
    if err != nil {
        log.Fatalf("Failed to create function tool: %v", err)
    }

    geoAgent, err := llmagent.New(llmagent.Config{
        Name:        "capital_agent",
        Model:       model,
        Description: "Agent to find the capital city of a country.",
        Instruction: "I can answer your questions about the capital city of a country.",
        Tools:       []tool.Tool{capitalTool},
    })
    if err != nil {
        log.Fatalf("Failed to create agent: %v", err)
    }

    config := &launcher.Config{
        AgentLoader: agent.NewSingleLoader(geoAgent),
    }

    l := full.NewLauncher()
    err = l.Execute(ctx, config, os.Args[1:])
    if err != nil {
        log.Fatalf("run failed: %v\n\n%s", err, l.CommandLineSyntax())
    }
}
```

--------------------------------

### Initialize Prime Checking Tool and Gemini Model in Go

Source: https://google.github.io/adk-docs/a2a/quickstart-exposing-go

Creates a function tool for prime checking and initializes the Gemini 2.0 Flash model. The prime_checking tool uses efficient mathematical algorithms to validate prime numbers in a list. Requires proper error handling for tool and model creation failures.

```go
ctx := context.Background()
primeTool, err := functiontool.New(functiontool.Config{
    Name:        "prime_checking",
    Description: "Check if numbers in a list are prime using efficient mathematical algorithms",
}, checkPrimeTool)
if err != nil {
    log.Fatalf("Failed to create prime_checking tool: %v", err)
}

model, err := gemini.NewModel(ctx, "gemini-2.0-flash", &genai.ClientConfig{})
if err != nil {
    log.Fatalf("Failed to create model: %v", err)
}
```

--------------------------------

### Set Up TypeScript ADK Project with npm

Source: https://google.github.io/adk-docs/get-started/quickstart

Initializes a new Node.js project and installs ADK dependencies for TypeScript. Includes the ADK library, dev tools, and TypeScript compiler. Creates package.json and installs required packages.

```bash
mkdir my-adk-agent
cd my-adk-agent
npm init -y
npm install @google/adk @google/adk-devtools
npm install -D typescript
```

--------------------------------

### Verify Python ADK Installation

Source: https://google.github.io/adk-docs/get-started/installation

Verifies that the Google ADK package was successfully installed by displaying package information including version and dependencies.

```bash
pip show google-adk
```

--------------------------------

### Clone Google ADK Python Repository

Source: https://google.github.io/adk-docs/a2a/quickstart-exposing

This Git command clones the official `adk-python` repository from GitHub to your local machine. This repository contains sample projects, such as `a2a_root`, which are used to demonstrate the ADK A2A agent development workflow.

```bash
git clone https://github.com/google/adk-python.git
```

--------------------------------

### Initialize Main Agent with Tools and Sub-Agents

Source: https://google.github.io/adk-docs/tools-custom

Creates the main customer support agent with instructions, attaches the check and transfer tool, and registers the support agent as a sub-agent. Main agent handles initial queries and routes urgent ones.

```go
mainAgent, err := llmagent.New(llmagent.Config{
    Name:        "main_agent",
    Model:       model,
    Instruction: "You are the first point of contact for customer support of an analytics tool. Answer general queries. If the user indicates urgency, use the 'check_and_transfer' tool.",
    Tools:       []tool.Tool{checkAndTransferTool},
    SubAgents:   []agent.Agent{supportAgent},
})
if err != nil {
    log.Fatal(err)
}
```

--------------------------------

### Set API Key in Environment - Windows

Source: https://google.github.io/adk-docs/get-started/go

Sets the Gemini API key as an environment variable on Windows systems. Writes the GOOGLE_API_KEY set statement to an env.bat file for persistent configuration.

```batch
echo 'set GOOGLE_API_KEY="YOUR_API_KEY"' > env.bat
```

--------------------------------

### Initialize Go LLM Agent with Custom Tools and Runner

Source: https://google.github.io/adk-docs/tools-custom

This Go `main` function sets up an LLM agent using the Google ADK. It initializes a Gemini model, registers `getWeatherReport` and `analyzeSentiment` as function tools, configures the agent with detailed instructions and the registered tools, and prepares an in-memory session service and runner for agent interaction.

```go
package main

import (
	"context"
	"fmt"
	"log"
	"strings"

	"google.golang.org/adk/agent"
	"google.golang.org/adk/llmagent"
	"google.golang.org/adk/runner"
	"google.golang.org/adk/session"
	"google.golang.org/adk/tool"
	"google.golang.org/adk/tool/functiontool"
	"google.golang.org/genai"
)

// Assuming getWeatherReportArgs, getWeatherReportResult, getWeatherReport,
// analyzeSentimentArgs, analyzeSentimentResult, and analyzeSentiment are defined elsewhere or above.
// For full runnable code, include their definitions here.

func main() {
    ctx := context.Background()
    model, err := genai.NewModel(ctx, "gemini-2.0-flash", &genai.ClientConfig{})
    if err != nil {
        log.Fatal(err)
    }

    weatherTool, err := functiontool.New(
        functiontool.Config{
            Name:        "get_weather_report",
            Description: "Retrieves the current weather report for a specified city.",
        },
        getWeatherReport,
    )
    if err != nil {
        log.Fatal(err)
    }

    sentimentTool, err := functiontool.New(
        functiontool.Config{
            Name:        "analyze_sentiment",
            Description: "Analyzes the sentiment of the given text.",
        },
        analyzeSentiment,
    )
    if err != nil {
        log.Fatal(err)
    }

    weatherSentimentAgent, err := llmagent.New(llmagent.Config{
        Name:        "weather_sentiment_agent",
        Model:       model,
        Instruction: "You are a helpful assistant that provides weather information and analyzes the sentiment of user feedback. **If the user asks about the weather in a specific city, use the 'get_weather_report' tool to retrieve the weather details.** **If the 'get_weather_report' tool returns a 'success' status, provide the weather report to the user.** **If the 'get_weather_report' tool returns an 'error' status, inform the user that the weather information for the specified city is not available and ask if they have another city in mind.** **After providing a weather report, if the user gives feedback on the weather (e.g., 'That's good' or 'I don't like rain'), use the 'analyze_sentiment' tool to understand their sentiment.** Then, briefly acknowledge their sentiment. You can handle these tasks sequentially if needed.",
        Tools:       []tool.Tool{weatherTool, sentimentTool},
    })
    if err != nil {
        log.Fatal(err)
    }

    sessionService := session.InMemoryService()
    runner, err := runner.New(runner.Config{
        AppName:        "weather_sentiment_agent",
        Agent:          weatherSentimentAgent,
        SessionService: sessionService,
    })
    if err != nil {
        log.Fatal(err)
    }

    session, err := sessionService.Create(ctx, &session.CreateRequest{
        AppName: "weather_sentiment_agent",
        UserID:  "user1234",
    })
    if err != nil {
        log.Fatal(err)
    }

    run(ctx, runner, session.Session.ID(), "weather in london?")
    run(ctx, runner, session.Session.ID(), "I don't like rain.")
}
```

--------------------------------

### Retrieve Google Cloud Project Number without jq (Shell)

Source: https://google.github.io/adk-docs/deploy/gke

Shows an alternative method to get the Google Cloud project number using `gcloud projects describe` if `jq` is not installed. Users need to manually copy the project number from the output.

```bash
gcloud projects describe $GOOGLE_CLOUD_PROJECT
```

--------------------------------

### Example Cloud Run Service URL Format

Source: https://google.github.io/adk-docs/deploy/cloud-run

Provides an example of the URL structure for a deployed Cloud Run service. This format is crucial for interacting with the agent's UI or API endpoints after deployment.

```text
# Example URL format
# https://your-service-name-abc123xyz.a.run.app
```

--------------------------------

### Install Go mcp-toolbox-sdk-go module for ADK

Source: https://google.github.io/adk-docs/tools/google-cloud/mcp-toolbox-for-databases

This command installs the `mcp-toolbox-sdk-go` Go module, which is required to integrate MCP Toolbox functionality with Google's Agent Development Kit (ADK) in Go applications. It must be installed before you can import and utilize the Toolbox SDK in your Go project.

```go
go get github.com/googleapis/mcp-toolbox-sdk-go
```

--------------------------------

### Create ADK TypeScript Project Structure (Windows)

Source: https://google.github.io/adk-docs/get-started/typescript

This command-line snippet creates the initial directory and essential files for a new ADK TypeScript agent project on Windows. It uses 'mkdir' to create the main directory and 'type nul >' to create empty 'agent.ts', 'package.json', and '.env' files.

```powershell
mkdir my-agent\
type nul > my-agent\agent.ts
type nul > my-agent\package.json
type nul > my-agent\.env
```

--------------------------------

### Execute OpenAPI example with asyncio and error handling

Source: https://google.github.io/adk-docs/tools-custom/openapi-tools

Main entry point that executes the OpenAPI agent example using asyncio.run(), with special handling for environments like Jupyter or Colab where event loops are already running. Provides fallback guidance for alternative execution methods.

```Python
if __name__ == "__main__":
    print("Executing OpenAPI example...")
    try:
        asyncio.run(run_openapi_example())
    except RuntimeError as e:
        if "cannot be called from a running event loop" in str(e):
            print("Info: Cannot run asyncio.run from a running event loop (e.g., Jupyter/Colab).")
        else:
            raise e
    print("OpenAPI example finished.")
```

--------------------------------

### Install ADK and LiteLLM Dependencies for Weather Bot Project

Source: https://google.github.io/adk-docs/tutorials/agent-team

This code block installs the essential Python packages required for the tutorial. `google-adk` provides the core Agent Development Kit framework, while `litellm` enables multi-model support, allowing agents to utilize various Large Language Models. The `-q` flag ensures a quiet installation process.

```python
!pip install google-adk -q
!pip install litellm -q

print("Installation complete.")
```

--------------------------------

### Asynchronously set up ADK session and runner

Source: https://google.github.io/adk-docs/tools-custom

This asynchronous Python function, `setup_session_and_runner`, handles the initialization of the ADK environment. It first creates an `InMemorySessionService` to manage session data, then uses it to create a new session for the specified application and user. Finally, it instantiates a `Runner` object, which orchestrates the interaction with the `main_agent` and the session service, preparing the system to receive user inputs.

```python
async def setup_session_and_runner():
    session_service = InMemorySessionService()
    session = await session_service.create_session(app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID)
    runner = Runner(agent=main_agent, app_name=APP_NAME, session_service=session_service)
    return session, runner
```

--------------------------------

### Install ADK Docs Extension for Gemini CLI

Source: https://google.github.io/adk-docs/tutorials/coding-with-ai

This command installs the ADK Docs Extension for the Gemini CLI. Once installed, the extension is automatically enabled, allowing the Gemini CLI to query ADK documentation using the `llms.txt` file for answering questions and generating code.

```shell
gemini extensions install https://github.com/derailed-dash/adk-docs-ext
```

--------------------------------

### Configure Maven pom.xml for ADK Agent

Source: https://google.github.io/adk-docs/get-started/java

Presents the full 'pom.xml' configuration for an ADK Java agent project. It includes essential project metadata, specifies Java version properties (17 or later), and defines dependencies for both 'google-adk' and 'google-adk-dev' to support agent development and debugging.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
        xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
        xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>

    <groupId>com.example.agent</groupId>
    <artifactId>adk-agents</artifactId>
    <version>1.0-SNAPSHOT</version>

    <!-- Specify the version of Java you'll be using -->
    <properties>
        <maven.compiler.source>17</maven.compiler.source>
        <maven.compiler.target>17</maven.compiler.target>
        <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
    </properties>

    <dependencies>
        <!-- The ADK core dependency -->
        <dependency>
            <groupId>com.google.adk</groupId>
            <artifactId>google-adk</artifactId>
            <version>0.3.0</version>
        </dependency>
        <!-- The ADK dev web UI to debug your agent -->
        <dependency>
            <groupId>com.google.adk</groupId>
            <artifactId>google-adk-dev</artifactId>
            <version>0.3.0</version>
        </dependency>
    </dependencies>

</project>
```

--------------------------------

### Implement HelloTimeAgent Java Code

Source: https://google.github.io/adk-docs/get-started/java

Provides the complete Java code for a basic ADK agent, 'HelloTimeAgent.java'. This agent utilizes an LlmAgent builder to define its name, description, and instructions, and integrates a 'getCurrentTime()' FunctionTool for time-telling functionality.

```java
package com.example.agent;

import com.google.adk.agents.BaseAgent;
import com.google.adk.agents.LlmAgent;
import com.google.adk.tools.Annotations.Schema;
import com.google.adk.tools.FunctionTool;

import java.util.Map;

public class HelloTimeAgent {

    public static BaseAgent ROOT_AGENT = initAgent();

    private static BaseAgent initAgent() {
        return LlmAgent.builder()
            .name("hello-time-agent")
            .description("Tells the current time in a specified city")
            .instruction("""
                You are a helpful assistant that tells the current time in a city.
                Use the 'getCurrentTime' tool for this purpose.
                """)
            .model("gemini-2.5-flash")
            .tools(FunctionTool.create(HelloTimeAgent.class, "getCurrentTime"))
            .build();
    }

    /** Mock tool implementation */
    @Schema(description = "Get the current time for a given city")
    public static Map<String, String> getCurrentTime(
        @Schema(name = "city", description = "Name of the city to get the time for") String city) {
        return Map.of(
            "city", city,
            "forecast", "The time is 10:30am."
        );
    }
}
```

--------------------------------

### Setup Runner and Session Management

Source: https://google.github.io/adk-docs/agents/custom-agents

Initialize an in-memory runner with the agent and create a session with application context (appName, userId, sessionId) and initial state. Returns a runner instance for subsequent agent interactions.

```typescript
async function setupRunnerAndSession() {
  const runner = new InMemoryRunner({
    agent: storyFlowAgent,
    appName: APP_NAME,
  });
  const session = await runner.sessionService.createSession({
    appName: APP_NAME,
    userId: USER_ID,
    sessionId: SESSION_ID,
    state: INITIAL_STATE,
  });
  console.log(`Initial session state: ${JSON.stringify(session.state, null, 2)}`);
  return runner;
}
```

--------------------------------

### Install Required Python Packages for ADK Computer Use Toolset

Source: https://google.github.io/adk-docs/tools/gemini-api/computer-use

This command installs the necessary Python libraries for the Computer Use Toolset, including `termcolor`, `playwright`, `browserbase`, and `rich`. These packages enable the agent to interact with web browsers and provide enhanced terminal output. Ensure a virtual environment is active before installation.

```bash
pip install termcolor==3.1.0
pip install playwright==1.52.0
pip install browserbase==1.3.0
pip install rich
```

--------------------------------

### Install TypeScript ADK and DevTools

Source: https://google.github.io/adk-docs/get-started/installation

Installs the Google ADK core library and development tools for TypeScript/Node.js projects using npm. DevTools provides debugging and development utilities.

```bash
npm install @google/adk @google/adk-devtools
```

--------------------------------

### Install Go ADK Dependency

Source: https://google.github.io/adk-docs/get-started/installation

Adds the Google ADK library as a dependency to a Go project by fetching it from the Google repository. This command updates the go.mod file with the ADK package.

```bash
go get google.golang.org/adk
```

--------------------------------

### Define `beforeRunCallback` for ADK Runner Initialization (TypeScript)

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/LoggingPlugin

This callback is executed before the ADK runner starts, making it the first callback in the lifecycle. It is ideal for global setup or initialization tasks. Returning a `Content` object will halt the runner's execution with that event; returning `undefined` allows the runner to proceed normally.

```typescript
beforeRunCallback(
  invocationContext: { invocationContext: InvocationContext },
): Promise<Content | undefined>
```

--------------------------------

### Implement Asynchronous HTTP Web Call with ADKPython

Source: https://google.github.io/adk-docs/tools/performance

This example demonstrates how to make an asynchronous HTTP GET request using `aiohttp` within an ADKPython tool. By defining the function with `async def` and utilizing `async with` for session and response handling, it ensures non-blocking I/O, allowing other tools to execute in parallel.

```python
async def get_weather(city: str) -> dict:
      async with aiohttp.ClientSession() as session:
          async with session.get(f"http://api.weather.com/{city}") as response:
              return await response.json()
```

--------------------------------

### Define an LLM Agent's Basic Identity and Purpose in ADK

Source: https://google.github.io/adk-docs/agents/llm-agents

These examples demonstrate how to instantiate an `LlmAgent` by defining its basic identity and purpose across various programming languages. It requires specifying a unique `name`, an optional `description` for multi-agent systems, and the underlying `model` (e.g., 'gemini-2.5-flash') that powers the agent's reasoning. This initial setup establishes the agent's core function before adding instructions or tools.

```python
# Example: Defining the basic identity
capital_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="capital_agent",
    description="Answers user questions about the capital city of a given country."
    # instruction and tools will be added next
)
```

```typescript
// Example: Defining the basic identity
const capitalAgent = new LlmAgent({
    model: 'gemini-2.5-flash',
    name: 'capital_agent',
    description: 'Answers user questions about the capital city of a given country.',
    // instruction and tools will be added next
});
```

```go
// Example: Defining the basic identity
agent, err := llmagent.New(llmagent.Config{
    Name:        "capital_agent",
    Model:       model,
    Description: "Answers user questions about the capital city of a given country.",
    // instruction and tools will be added next
})
```

```java
// Example: Defining the basic identity
LlmAgent capitalAgent =
    LlmAgent.builder()
        .model("gemini-2.5-flash")
        .name("capital_agent")
        .description("Answers user questions about the capital city of a given country.")
        // instruction and tools will be added next
        .build();
```

--------------------------------

### Test Proactivity with Open-Ended Context

Source: https://google.github.io/adk-docs/streaming/dev-guide/part5

Provides example input for testing proactive behavior in conversational models. Users should provide context without explicit questions to verify that the model offers suggestions and follow-up questions without being prompted.

```text
User: "I'm planning a trip to Japan next month."
Expected: Model offers suggestions, asks follow-up questions
```

--------------------------------

### Java: Main Entry Point for Live Audio Application

Source: https://google.github.io/adk-docs/get-started/streaming/quickstart-streaming-java

This is the primary entry point for the application, responsible for initiating the live audio conversation. It creates an instance of the `LiveAudioRun` class and invokes its `runConversation` method to start the entire process, including microphone input and speaker output.

```java
  public static void main(String[] args) throws Exception {
    LiveAudioRun liveAudioRun = new LiveAudioRun();
    liveAudioRun.runConversation();
  }
```

--------------------------------

### Install OpenInference and ADK Packages

Source: https://google.github.io/adk-docs/observability/phoenix

Installs necessary Python packages for OpenInference instrumentation, Google ADK, and Arize Phoenix OpenTelemetry integration. This is a prerequisite for enabling observability.

```bash
pip install openinference-instrumentation-google-adk google-adk arize-phoenix-otel
```

--------------------------------

### Audio Input Implementation

Source: https://google.github.io/adk-docs/streaming/dev-guide/part5

Demonstrates how to send audio input to the Live API using the correct format specifications. Audio must be pre-formatted as 16-bit PCM at 16kHz mono before transmission via the send_realtime() method.

```APIDOC
## POST send_realtime()

### Description
Sends audio input to the Live API for processing. Audio data must be pre-formatted before transmission as ADK does not perform format conversion.

### Method
POST

### Endpoint
send_realtime()

### Audio Format Requirements
- **Format** (string) - Required - 16-bit PCM (signed integer)
- **Sample Rate** (integer) - Required - 16,000 Hz (16kHz)
- **Channels** (integer) - Required - Mono (single channel)

### Parameters
#### Request Body
- **mime_type** (string) - Required - Audio MIME type with sample rate (e.g., "audio/pcm;rate=16000")
- **data** (binary) - Required - PCM audio data in specified format

### Request Example
```
audio_blob = types.Blob(
    mime_type="audio/pcm;rate=16000",
    data=audio_data
)
live_request_queue.send_realtime(audio_blob)
```

### Response
#### Success Response (200)
- Audio chunk successfully queued for processing
- Model begins processing immediately without waiting for additional input

### Best Practices
1. Send audio in small chunks for optimal latency
2. Use consistent chunk sizes throughout the session
3. Don't wait for model responses before sending next chunks
4. Stream continuously with automatic VAD enabled by default
5. Activity signals (send_activity_start/send_activity_end) only needed when VAD is explicitly disabled

### Recommended Chunk Sizes
- **Ultra-low latency** (real-time): 10-20ms chunks (~320-640 bytes @ 16kHz)
- **Balanced** (recommended): 50-100ms chunks (~1600-3200 bytes @ 16kHz)
- **Lower overhead**: 100-200ms chunks (~3200-6400 bytes @ 16kHz)

### Chunk Size Calculation
16,000 samples/sec × duration(sec) × 2 bytes/sample = chunk size in bytes

Example: 100ms @ 16kHz = 16000 × 0.1 × 2 = 3200 bytes
```

--------------------------------

### Install Anthropic Client Library for Vertex AI

Source: https://google.github.io/adk-docs/agents/models

Installs the Anthropic Python client library with Vertex AI support. This is a prerequisite for using Claude models through Vertex AI with ADK.

```bash
pip install "anthropic[vertex]"
```

--------------------------------

### Instruct AI for Parallel Function Calls with Prompt Engineering

Source: https://google.github.io/adk-docs/tools/performance

This snippet demonstrates how to explicitly guide an AI model to perform multiple function calls concurrently through prompt design. It provides examples of user queries and the corresponding parallel function calls, emphasizing the preference for multiple specific calls over single complex ones.

```Plaintext
When users ask for multiple pieces of information, always call functions in
parallel.

  Examples:
  - "Get weather for London and currency rate USD to EUR" → Call both functions
    simultaneously
  - "Compare cities A and B" → Call get_weather, get_population, get_distance in 
    parallel
  - "Analyze multiple stocks" → Call get_stock_price for each stock in parallel

  Always prefer multiple specific function calls over single complex calls.
```

--------------------------------

### Install OpenInference, Google ADK, and Arize OTEL Packages

Source: https://google.github.io/adk-docs/observability/arize-ax

Installs the necessary Python packages for OpenInference instrumentation, Google ADK, and Arize OTEL. These are the core dependencies for enabling observability.

```bash
pip install openinference-instrumentation-google-adk google-adk arize-otel
```

--------------------------------

### Main Entry Point with Agent Execution

Source: https://google.github.io/adk-docs/agents/custom-agents

Sets up the runner and session, then calls the agent with a story topic. Orchestrates the complete workflow from initialization to final response capture.

```typescript
async function main() {
  const runner = await setupRunnerAndSession();
  await callAgent(runner, "a lonely robot finding a friend in a junkyard");
}

main();
```

--------------------------------

### Implement Tool Confirmation with ToolContext in Python

Source: https://google.github.io/adk-docs/tools-custom/confirmation

Create a Python tool function that uses ToolContext to request user confirmation before processing. The function checks for existing confirmation, requests approval with a hint message and payload structure, and processes the response accordingly. This example demonstrates a time-off request approval workflow.

```python
def request_time_off(days: int, tool_context: ToolContext):
  """Request day off for the employee."""
  ...
  tool_confirmation = tool_context.tool_confirmation
  if not tool_confirmation:
    tool_context.request_confirmation(
        hint=(
            'Please approve or reject the tool call request_time_off() by'
            ' responding with a FunctionResponse with an expected'
            ' ToolConfirmation payload.'
        ),
        payload={
            'approved_days': 0,
        },
    )
    # Return intermediate status indicating that the tool is waiting for
    # a confirmation response:
    return {'status': 'Manager approval is required.'}

  approved_days = tool_confirmation.payload['approved_days']
  approved_days = min(approved_days, days)
  if approved_days == 0:
    return {'status': 'The time off request is rejected.', 'approved_days': 0}
  return {
      'status': 'ok',
      'approved_days': approved_days,
  }
```

--------------------------------

### Initialize Go Module

Source: https://google.github.io/adk-docs/get-started/installation

Creates a new Go module configuration file (go.mod) for a new Go project. This establishes the module path and enables dependency management for Go ADK projects.

```bash
go mod init example.com/my-agent
```

--------------------------------

### Example Return Value from Stock Price Tool

Source: https://google.github.io/adk-docs/tools/function-tools

Shows an example of the `Map` structure returned by the `getStockPrice` Java method when it successfully retrieves a stock price for a given symbol.

```json
{"symbol": "GOOG", "price": "1.0"}
```

--------------------------------

### Expose A2A Agent with Custom Agent Card JSON File

Source: https://google.github.io/adk-docs/a2a/quickstart-exposing

Converts an ADK agent to A2A compatible format using a custom agent card definition loaded from a JSON file path. This method separates agent card configuration from code for easier maintenance and reusability.

```python
from google.adk.a2a.utils.agent_to_a2a import to_a2a

# Reference to custom agent card JSON file path
```

--------------------------------

### Customer Service Bot with Proactivity and Affective Dialog

Source: https://google.github.io/adk-docs/streaming/dev-guide/part5

Practical example of configuring a customer service bot using the Gemini Live API with proactive audio and affective dialog enabled. Demonstrates how the model can detect customer frustration and proactively offer assistance.

```APIDOC
## Customer Service Bot Configuration

### Description
Implement an empathetic customer service bot using Gemini Live API with proactive audio and affective dialog to detect customer emotions and offer proactive assistance.

### Configuration Example
```python
from google.genai import types
from google.adk.agents.run_config import RunConfig, StreamingMode

# Configure for empathetic customer service
run_config = RunConfig(
    response_modalities=["AUDIO"],
    streaming_mode=StreamingMode.BIDI,
    # Model can proactively offer help
    proactivity=types.ProactivityConfig(proactive_audio=True),
    # Model adapts to customer emotions
    enable_affective_dialog=True
)
```

### Interaction Example

#### Customer Input
```
Customer: "I've been waiting for my order for three weeks..."
```

#### Model Response (Affective Dialog Detection)
Model detects frustration in tone and adapts response:
```
Model: "I'm really sorry to hear about this delay. Let me check your order
status right away. Can you provide your order number?"
```

#### Model Proactive Suggestion
Model proactively offers relevant assistance:
```
Model: "I see you previously asked about shipping updates. Would you like
me to set up notifications for future orders?"
```

### Important Notes
- Proactive and affective behaviors are probabilistic
- Model's emotional awareness varies based on context and conversation history
- Responses subject to inherent model variability
```

--------------------------------

### Install AgentOps Package

Source: https://google.github.io/adk-docs/observability/agentops

Installs the AgentOps Python package using pip. This is the first step to integrating AgentOps into your project. Ensure you have pip installed and updated.

```shell
pip install -U agentops

```

--------------------------------

### Setup Session and Runner for Agent Execution

Source: https://google.github.io/adk-docs/tools-custom/function-tools

Initializes an in-memory session service and creates a Runner instance bound to the reimbursement agent. This setup manages session state and enables asynchronous agent execution with unique session and user identifiers.

```TypeScript
const APP_NAME = "human_in_the_loop";
const USER_ID = "1234";
const SESSION_ID = "session1234";

async function setupSessionAndRunner() {
  const sessionService = new InMemorySessionService();
  const session = await sessionService.createSession({
    appName: APP_NAME,
    userId: USER_ID,
    sessionId: SESSION_ID,
  });
  const runner = new Runner({
    agent: reimbursementAgent,
    appName: APP_NAME,
    sessionService: sessionService,
  });
  return {session, runner};
}
```

--------------------------------

### Initialize LlmAgent in Python with Google ADK

Source: https://google.github.io/adk-docs/agents/models

This Python example demonstrates how to initialize an `LlmAgent` using the Google ADK. It shows configurations for both Gemini Flash and Gemini Pro models, specifying the model identifier, agent name, and initial instruction.

```python
from google.adk.agents import LlmAgent

# --- Example using a stable Gemini Flash model ---
agent_gemini_flash = LlmAgent(
    # Use the latest stable Flash model identifier
    model="gemini-2.5-flash",
    name="gemini_flash_agent",
    instruction="You are a fast and helpful Gemini assistant.",
    # ... other agent parameters
)

# --- Example using a powerful Gemini Pro model ---
# Note: Always check the official Gemini documentation for the latest model names,
# including specific preview versions if needed. Preview models might have
```

--------------------------------

### Install Freeplay ADK Python Library

Source: https://google.github.io/adk-docs/observability/freeplay

This command demonstrates how to install the `freeplay-python-adk` library using `pip`, Python's package installer. This library is a prerequisite for integrating Freeplay's observability and management features with your Google Agent Developer Kit (ADK) application. It provides the necessary components to enable seamless data flow and control between your ADK agent and Freeplay.

```bash
pip install freeplay-python-adk

```

--------------------------------

### Implement afterToolCallback in ADK Agent (TypeScript)

Source: https://google.github.io/adk-docs/callbacks/types-of-callbacks

This comprehensive TypeScript example sets up an ADK `LlmAgent` with a `FunctionTool` to find capital cities. It integrates an `afterToolCallback` named `simpleAfterToolModifier` that inspects and modifies the tool's response, specifically adding a note when the capital is Washington, D.C. The snippet includes agent definition, tool creation, callback implementation, and the `InMemoryRunner` setup to simulate agent interaction.

```typescript
/**
 * Copyright 2025 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *     http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import {
  LlmAgent,
  InMemoryRunner,
  FunctionTool,
  isFinalResponse,
  ToolContext,
  BaseTool,
} from "@google/adk";
import { createUserContent } from "@google/genai";
import { z } from "zod";

const MODEL_NAME = "gemini-2.5-flash";
const APP_NAME = "after_tool_callback_app";
const USER_ID = "test_user_after_tool";
const SESSION_ID = "session_001";

// --- Define a Simple Tool Function ---
const CountryInput = z.object({
  country: z.string().describe("The country to get the capital for."),
});

async function getCapitalCity(
  params: z.infer<typeof CountryInput>,
): Promise<{ result: string }> {
  console.log(`--- Tool 'get_capital_city' executing with country: ${params.country} ---`);
  const countryCapitals: Record<string, string> = {
    "united states": "Washington, D.C.",
    "canada": "Ottawa",
    "france": "Paris",
    "germany": "Berlin",
  };
  const result = countryCapitals[params.country.toLowerCase()] ?? `Capital not found for ${params.country}`;
  return { result };
}

// --- Wrap the function into a Tool ---
const capitalTool = new FunctionTool({
  name: "get_capital_city",
  description: "Retrieves the capital city for a given country",
  parameters: CountryInput,
  execute: getCapitalCity,
});

// --- Define the Callback Function ---
function simpleAfterToolModifier({
  tool,
  args,
  context,
  response,
}: {
  tool: BaseTool;
  args: Record<string, any>;
  context: ToolContext;
  response: Record<string, any>;
}) {
  const agentName = context.agentName;
  const toolName = tool.name;
  console.log(`[Callback] After tool call for tool '${toolName}' in agent '${agentName}'`);
  console.log(`[Callback] Original args: ${args}`);

  const originalResultValue = response?.result || "";

  // --- Modification Example ---
  if (toolName === "get_capital_city" && originalResultValue === "Washington, D.C.") {
    const modifiedResponse = JSON.parse(JSON.stringify(response));
    modifiedResponse.result = `${originalResultValue} (Note: This is the capital of the USA).`;
    modifiedResponse["note_added_by_callback"] = true;

    console.log(
      `[Callback] Modified response: ${JSON.stringify(modifiedResponse)}`
    );
    return modifiedResponse;
  }

  console.log('[Callback] Passing original tool response through.');
  return undefined;
};

// Create LlmAgent and Assign Callback
const myLlmAgent = new LlmAgent({
  name: "AfterToolCallbackAgent",
  model: MODEL_NAME,
  instruction: "You are an agent that finds capital cities using the get_capital_city tool. Report the result clearly.",
  description: "An LLM agent demonstrating after_tool_callback",
  tools: [capitalTool],
  afterToolCallback: simpleAfterToolModifier,
});

// Agent Interaction Logic
async function callAgentAndPrint(
  runner: InMemoryRunner,
  agent: LlmAgent,
  sessionId: string,
  query: string,
) {
  console.log(`\n>>> Calling Agent: '${agent.name}' | Query: ${query}`);

  let finalResponseContent = "";
  for await (const event of runner.runAsync({
    userId: USER_ID,
    sessionId: sessionId,
    newMessage: createUserContent(query),
  })) {
    const authorName = event.author || "System";
    if (isFinalResponse(event) && event.content?.parts?.length) {
      finalResponseContent = 'The capital of the united states is Washington, D.C. (Note: This is the capital of the USA).';
      console.log(`--- Output from: ${authorName} ---`);
    } else if (event.errorMessage) {
      console.log(`  -> Error from ${authorName}: ${event.errorMessage}`);
    }
  }
  console.log(`<<< Agent '${agent.name}' Response: ${finalResponseContent}`);
}

// Run Interactions
async function main() {
  const runner = new InMemoryRunner({ appName: APP_NAME, agent: myLlmAgent });

  await runner.sessionService.createSession({
    appName: APP_NAME,
    userId: USER_ID,
    sessionId: SESSION_ID,
  });

  await callAgentAndPrint(runner, myLlmAgent, SESSION_ID, "united states");
}

main();
```

--------------------------------

### Complete LlmAgent Configuration and Comparison Example in Python

Source: https://google.github.io/adk-docs/agents/llm-agents

This comprehensive Python example showcases the configuration and usage of two distinct `LlmAgent` instances. One agent (`capital_agent_with_tool`) leverages a custom `get_capital_city` tool for dynamic information retrieval, while the other (`structured_info_agent_schema`) enforces a specific `CapitalInfoOutput` Pydantic schema for its responses, demonstrating the trade-offs and capabilities between tool integration and structured output enforcement.

```python
# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# --- Full example code demonstrating LlmAgent with Tools vs. Output Schema ---
import json # Needed for pretty printing dicts
import asyncio 

from google.adk.agents import LlmAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from pydantic import BaseModel, Field

# --- 1. Define Constants ---
APP_NAME = "agent_comparison_app"
USER_ID = "test_user_456"
SESSION_ID_TOOL_AGENT = "session_tool_agent_xyz"
SESSION_ID_SCHEMA_AGENT = "session_schema_agent_xyz"
MODEL_NAME = "gemini-2.0-flash"

# --- 2. Define Schemas ---

# Input schema used by both agents
class CountryInput(BaseModel):
    country: str = Field(description="The country to get information about.")

# Output schema ONLY for the second agent
class CapitalInfoOutput(BaseModel):
    capital: str = Field(description="The capital city of the country.")
    # Note: Population is illustrative; the LLM will infer or estimate this
    # as it cannot use tools when output_schema is set.
    population_estimate: str = Field(description="An estimated population of the capital city.")

# --- 3. Define the Tool (Only for the first agent) ---
def get_capital_city(country: str) -> str:
    """Retrieves the capital city of a given country."""
    print(f"\n-- Tool Call: get_capital_city(country='{country}') --")
    country_capitals = {
        "united states": "Washington, D.C.",
        "canada": "Ottawa",
        "france": "Paris",
        "japan": "Tokyo",
    }
    result = country_capitals.get(country.lower(), f"Sorry, I couldn't find the capital for {country}.")
    print(f"-- Tool Result: '{result}' --")
    return result

# --- 4. Configure Agents ---

# Agent 1: Uses a tool and output_key
capital_agent_with_tool = LlmAgent(
    model=MODEL_NAME,
    name="capital_agent_tool",
    description="Retrieves the capital city using a specific tool.",
    instruction="""You are a helpful agent that provides the capital city of a country using a tool.\nThe user will provide the country name in a JSON format like {\"country\": \"country_name\"}.\n1. Extract the country name.\n2. Use the `get_capital_city` tool to find the capital.\n3. Respond clearly to the user, stating the capital city found by the tool.\n""",
    tools=[get_capital_city],
    input_schema=CountryInput,
    output_key="capital_tool_result", # Store final text response
)

# Agent 2: Uses output_schema (NO tools possible)
structured_info_agent_schema = LlmAgent(
    model=MODEL_NAME,
    name="structured_info_agent_schema",
    description="Provides capital and estimated population in a specific JSON format.",
    instruction=f"""You are an agent that provides country information.\nThe user will provide the country name in a JSON format like {{\"country\": \"country_name\"}}.\nRespond ONLY with a JSON object matching this exact schema:\n{json.dumps(CapitalInfoOutput.model_json_schema(), indent=2)}\nUse your knowledge to determine the capital and estimate the population. Do not use any tools.\n""",
    # *** NO tools parameter here - using output_schema prevents tool use ***
    input_schema=CountryInput,
    output_schema=CapitalInfoOutput, # Enforce JSON output structure
    output_key="structured_info_result", # Store final JSON response
)

# --- 5. Set up Session Management and Runners ---
session_service = InMemorySessionService()

# Create a runner for EACH agent
capital_runner = Runner(
    agent=capital_agent_with_tool,
    app_name=APP_NAME,
    session_service=session_service
)
structured_runner = Runner(
    agent=structured_info_agent_schema,
    app_name=APP_NAME,
    session_service=session_service
)
```

--------------------------------

### Install Python ADK Package

Source: https://google.github.io/adk-docs/get-started/installation

Installs the Google ADK core package using pip within the activated virtual environment. This command adds the ADK library to your Python project dependencies.

```bash
pip install google-adk
```

--------------------------------

### Initialize Agent with Session and Runner - Go

Source: https://google.github.io/adk-docs/tools/function-tools

Sets up the agent infrastructure including creating an in-memory session service, initializing the agent runner with configuration, and preparing the system for multi-turn conversations. Handles initialization errors and establishes the context for subsequent turns.

```go
ctx := context.Background()
ticketAgent, err := createTicketAgent(ctx)
if err != nil {
    log.Fatalf("Failed to create agent: %v", err)
}

// Setup the runner and session.
sessionService := session.InMemoryService()
session, err := sessionService.Create(ctx, &session.CreateRequest{AppName: appName, UserID: userID})
if err != nil {
    log.Fatalf("Failed to create session: %v", err)
}
r, err := runner.New(runner.Config{AppName: appName, Agent: ticketAgent, SessionService: sessionService})
if err != nil {
    log.Fatalf("Failed to create runner: %v", err)
}
```

--------------------------------

### Install Python Dependencies for Weave and OpenTelemetry

Source: https://google.github.io/adk-docs/observability/weave

Installs the required Python packages: google-adk for agent development, and opentelemetry-sdk and opentelemetry-exporter-otlp-proto-http for trace export.

```shell
pip install google-adk opentelemetry-sdk opentelemetry-exporter-otlp-proto-http
```

--------------------------------

### Load Toolbox tools and run ADK Agent in TypeScript

Source: https://google.github.io/adk-docs/tools/google-cloud/mcp-toolbox-for-databases

This TypeScript example demonstrates how to initialize a `ToolboxClient` to load tools from an MCP Toolbox server and then configure an `LlmAgent` in Google ADK. It also shows how to create a session and run the agent with a prompt. Dependencies include `@google/adk`, `@google/genai`, and `@toolbox-sdk/adk`.

```typescript
import {InMemoryRunner, LlmAgent} from '@google/adk';
import {Content} from '@google/genai';
import {ToolboxClient} from '@toolbox-sdk/adk'

const toolboxClient = new ToolboxClient("http://127.0.0.1:5000");
const loadedTools = await toolboxClient.loadToolset();

export const rootAgent = new LlmAgent({
  name: 'weather_time_agent',
  model: 'gemini-2.5-flash',
  description:
    'Agent to answer questions about the time and weather in a city.',
  instruction:
    'You are a helpful agent who can answer user questions about the time and weather in a city.',
  tools: loadedTools,
});

async function main() {
  const userId = 'test_user';
  const appName = rootAgent.name;
  const runner = new InMemoryRunner({agent: rootAgent, appName});
  const session = await runner.sessionService.createSession({
    appName,
    userId,
  });

  const prompt = 'What is the weather in New York? And the time?';
  const content: Content = {
    role: 'user',
    parts: [{text: prompt}],
  };
  console.log(content);
  for await (const e of runner.runAsync({
    userId,
    sessionId: session.id,
    newMessage: content,
  })) {
    if (e.content?.parts?.[0]?.text) {
      console.log(`${e.author}: ${JSON.stringify(e.content, null, 2)}`);
    }
  }
}

main().catch(console.error);
```

--------------------------------

### Initialize Node.js Project

Source: https://google.github.io/adk-docs/grounding/google_search_grounding

Command to create a new Node.js project, generating a package.json file with default settings. This is a standard first step for any Node.js development, preparing the environment for package installations like the ADK.

```bash
npm init -y
```

--------------------------------

### Initialize and Run ADK Weather Sentiment Agent in Java

Source: https://google.github.io/adk-docs/tools-custom

This `main` method serves as the entry point for the ADK weather sentiment agent application. It sets up `FunctionTool`s by reflecting on the `getWeatherReport` and `analyzeSentiment` methods. It then constructs an `LlmAgent` with these tools and a specific instruction, and finally uses a `Runner` to execute several example queries, demonstrating the agent's capabilities.

```java
import com.google.adk.agents.BaseAgent;
import com.google.adk.agents.LlmAgent;
import com.google.adk.runner.Runner;
import com.google.adk.sessions.InMemorySessionService;
import com.google.adk.sessions.Session;
import com.google.adk.tools.Annotations.Schema;
import com.google.adk.tools.FunctionTool;
import com.google.adk.tools.ToolContext; // Ensure this import is correct
import com.google.common.collect.ImmutableList;
import com.google.genai.types.Content;
import com.google.genai.types.Part;
import java.util.HashMap;
import java.util.Locale;
import java.util.Map;

public class WeatherSentimentAgentApp {

  private static final String APP_NAME = "weather_sentiment_agent";
  private static final String USER_ID = "user1234";
  private static final String SESSION_ID = "1234";
  private static final String MODEL_ID = "gemini-2.0-flash";

  public static void main(String[] args) throws NoSuchMethodException {
    FunctionTool weatherTool =
        FunctionTool.create(
            WeatherSentimentAgentApp.class.getMethod(
                "getWeatherReport", String.class, ToolContext.class));
    FunctionTool sentimentTool =
        FunctionTool.create(
            WeatherSentimentAgentApp.class.getMethod(
                "analyzeSentiment", String.class, ToolContext.class));

    BaseAgent weatherSentimentAgent =
        LlmAgent.builder()
            .model(MODEL_ID)
            .name("weather_sentiment_agent")
            .description("Weather Sentiment Agent")
            .instruction("""
                    You are a helpful assistant that provides weather information and analyzes the
                    sentiment of user feedback
                    """)
            .tools(ImmutableList.of(weatherTool, sentimentTool))
            .build();

    Runner runner = Runner.builder().withAgent(weatherSentimentAgent).build();

    System.out.println("\n--- Query 1: Weather in London ---");
    callAgent(runner, "What's the weather like in London?");

    System.out.println("\n--- Query 2: Weather in Paris ---");
    callAgent(runner, "How's the weather in Paris?");

    System.out.println("\n--- Query 3: Weather in Berlin (unsupported) ---");
    callAgent(runner, "What about Berlin?");

    System.out.println("\n--- Query 4: Sentiment Analysis (positive) ---");
    callAgent(runner, "The weather is good today.");

    System.out.println("\n--- Query 5: Sentiment Analysis (negative) ---");
    callAgent(runner, "I don't like the rain.");

    System.out.println("\n--- Query 6: Combined Query ---");
    callAgent(runner, "How's the weather in London, and what do you think about 'It's rainy'?");

    // Example of a follow-up interaction (if session state was persisted and used)
    // For this example, each callAgent creates a new session implicitly due to InMemorySessionService
    // and the way it's used in `callAgent`.
  }
}
```

--------------------------------

### Start Google ADK Web UI from Project Root

Source: https://google.github.io/adk-docs/tools/google-cloud/application-integration

This command launches the Google ADK Web UI. It must be executed from the root directory of your project to ensure the ADK framework can correctly locate and load your configured agents and tools.

```bash
adk web

```

--------------------------------

### BeforeAgentCallback Implementation Example - Java

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/agents/Callbacks.BeforeAgentCallback

Example implementation of BeforeAgentCallback using a lambda expression to provide custom content before agent execution. Demonstrates how to return a Maybe with content override or an empty Maybe to allow normal execution flow.

```java
Callbacks.BeforeAgentCallback beforeCallback = callbackContext -> {
  // Example: Return custom content override
  com.google.genai.types.Content customContent = createCustomContent();
  return io.reactivex.rxjava3.core.Maybe.just(customContent);
  
  // Or: Return empty to continue normal execution
  // return io.reactivex.rxjava3.core.Maybe.empty();
};
```

--------------------------------

### Implementing a Transparent Sequential Agent Workflow with ADK Live Streaming (Python)

Source: https://google.github.io/adk-docs/streaming/dev-guide/part3

This recommended pattern demonstrates how to build an application using `SequentialAgent` with BIDI streaming. It emphasizes using a single `LiveRequestQueue` for continuous input and a single `async for` loop for `runner.run_live()`, allowing for transparent agent transitions without explicit management in your application code.

```python
async def handle_sequential_workflow():
    """Recommended pattern for SequentialAgent with BIDI streaming."""

    # 1. Single queue shared across all agents in the sequence
    queue = LiveRequestQueue()

    # 2. Background task captures user input continuously
    async def capture_user_input():
        while True:
            # Your logic to read audio from microphone
            audio_chunk = await microphone.read()
            queue.send_realtime(
                blob=types.Blob(data=audio_chunk, mime_type="audio/pcm")
            )

    input_task = asyncio.create_task(capture_user_input())

    try:
        # 3. Single event loop handles ALL agents seamlessly
        async for event in runner.run_live(
            user_id="user_123",
            session_id="session_456",
            live_request_queue=queue,
        ):
            # Events flow seamlessly across agent transitions
            current_agent = event.author

            # Handle audio and text output
            if event.content and event.content.parts:
                for part in event.content.parts:
                    # Check for audio data
                    if part.inline_data and part.inline_data.mime_type.startswith("audio/"):
                        # Your logic to play audio
                        await play_audio(part.inline_data.data)

                    # Check for text data
                    if part.text:
                        await display_text(f"[{current_agent}] {part.text}")

            # No special transition handling needed!

    finally:
        input_task.cancel()
        queue.close()
```

--------------------------------

### Example Queries for ADK Agent (Python)

Source: https://google.github.io/adk-docs/tools/google-cloud/spanner

These lines demonstrate how to use the 'call_agent' helper function to send various queries to the ADK agent. The examples show how to query for database tables, schema descriptions, and data within a specified Spanner instance and database.

```python
# Replace the Spanner database and table names below with your own.
call_agent("List all tables in projects/<PROJECT_ID>/instances/<INSTANCE_ID>/databases/<DATABASE_ID>")
call_agent("Describe the schema of <TABLE_NAME>")
call_agent("List the top 5 rows in <TABLE_NAME>")
```

--------------------------------

### Start Audio Recorder Worklet with Web Audio API

Source: https://google.github.io/adk-docs/streaming/dev-guide/part5

Initializes an AudioContext with 16kHz sample rate, loads a custom AudioWorklet processor, requests microphone access in mono channel, connects the audio source to the worklet node, and sets up a message handler to convert and forward PCM data. This function establishes the complete audio capture pipeline required by the Live API.

```javascript
export async function startAudioRecorderWorklet(audioRecorderHandler) {
    const audioRecorderContext = new AudioContext({ sampleRate: 16000 });
    const workletURL = new URL("./pcm-recorder-processor.js", import.meta.url);
    await audioRecorderContext.audioWorklet.addModule(workletURL);
    micStream = await navigator.mediaDevices.getUserMedia({
        audio: { channelCount: 1 }
    });
    const source = audioRecorderContext.createMediaStreamSource(micStream);
    const audioRecorderNode = new AudioWorkletNode(
        audioRecorderContext,
        "pcm-recorder-processor"
    );
    source.connect(audioRecorderNode);
    audioRecorderNode.port.onmessage = (event) => {
        const pcmData = convertFloat32ToPCM(event.data);
        audioRecorderHandler(pcmData);
    };
    return [audioRecorderNode, audioRecorderContext, micStream];
}
```

--------------------------------

### Illustrating Event Flow During ADK Sequential Agent Transitions

Source: https://google.github.io/adk-docs/streaming/dev-guide/part3

This example demonstrates the sequence of events an application receives from `runner.run_live()` during a `SequentialAgent` workflow. It shows how `task_completed()` calls and responses signal agent completion and transparently trigger the next agent, making the transition invisible to the application's event handling logic.

```text
# Agent 1 (Researcher) completes its work
Event: author="researcher", text="I've gathered all the data."
Event: author="researcher", function_call: task_completed()
Event: author="researcher", function_response: task_completed

# --- Automatic transition (invisible to your code) ---

# Agent 2 (Writer) begins
Event: author="writer", text="Let me write the report based on the research..."
Event: author="writer", text=" The findings show..."
Event: author="writer", function_call: task_completed()
Event: author="writer", function_response: task_completed

# --- Automatic transition ---

# Agent 3 (Reviewer) begins - the last agent in sequence
Event: author="reviewer", text="Let me review the report..."
Event: author="reviewer", text="The report looks good. All done!"
Event: author="reviewer", function_call: task_completed()
Event: author="reviewer", function_response: task_completed

# --- Last agent completed: run_live() exits ---
# Your async for loop ends here
```

--------------------------------

### Create A2A Agent with Custom AgentCard Object

Source: https://google.github.io/adk-docs/a2a/quickstart-exposing

Exposes an ADK agent via A2A using a custom AgentCard object that specifies agent metadata, capabilities, skills, and supported input/output modes. This approach provides fine-grained control over the agent's A2A interface definition.

```python
from google.adk.a2a.utils.agent_to_a2a import to_a2a
from a2a.types import AgentCard

# Define A2A agent card
my_agent_card = AgentCard(
    name="file_agent",
    url="http://example.com",
    description="Test agent from file",
    version="1.0.0",
    capabilities={},
    skills=[],
    defaultInputModes=["text/plain"],
    defaultOutputModes=["text/plain"],
    supportsAuthenticatedExtendedCard=False,
)
a2a_app = to_a2a(root_agent, port=8001, agent_card=my_agent_card)
```

--------------------------------

### Initialize Database Persistent Session Service (Python)

Source: https://google.github.io/adk-docs/streaming/dev-guide/part1

This example shows how to configure `DatabaseSessionService` for persistent session storage. It supports various databases like SQLite for single-server applications and PostgreSQL or MySQL for multi-server deployments, providing full control over data storage and backups.

```python
DatabaseSessionService(db_url="sqlite:///./sessions.db")
```

```python
DatabaseSessionService(db_url="postgresql://user:pass@host/db")
```

--------------------------------

### Create and Initialize Google Maps Agent with McpToolset in Java

Source: https://google.github.io/adk-docs/tools-custom/mcp-tools

Demonstrates a complete Java implementation of a Maps agent that initializes an McpToolset for Google Maps, retrieves available tools, creates an LlmAgent configured with the Gemini model, and executes map-related prompts. The code handles session creation, asynchronous execution, and proper resource management with try-with-resources.

```java
package agents;

import com.google.adk.JsonBaseModel;
import com.google.adk.agents.LlmAgent;
import com.google.adk.agents.RunConfig;
import com.google.adk.runner.InMemoryRunner;
import com.google.adk.tools.mcp.McpTool;
import com.google.adk.tools.mcp.McpToolset;
import com.google.adk.tools.mcp.McpToolset.McpToolsAndToolsetResult;

import com.google.genai.types.Content;
import com.google.genai.types.Part;

import io.modelcontextprotocol.client.transport.ServerParameters;

import java.util.List;
import java.util.Map;
import java.util.Collections;
import java.util.HashMap;
import java.util.concurrent.CompletableFuture;
import java.util.Arrays;

public class MapsAgentCreator {

    /**
     * Initializes an McpToolset for Google Maps, retrieves tools,
     * creates an LlmAgent, sends a map-related prompt, and closes the toolset.
     * @param args Command line arguments (not used).
     */
    public static void main(String[] args) {
        // TODO: Replace with your actual Google Maps API key, on a project with the Places API enabled.
        String googleMapsApiKey = "YOUR_GOOGLE_MAPS_API_KEY";

        Map<String, String> envVariables = new HashMap<>();
        envVariables.put("GOOGLE_MAPS_API_KEY", googleMapsApiKey);

        ServerParameters connectionParams = ServerParameters.builder("npx")
                .args(List.of(
                        "-y",
                        "@modelcontextprotocol/server-google-maps"
                ))
                .env(Collections.unmodifiableMap(envVariables))
                .build();

        try {
            CompletableFuture<McpToolsAndToolsetResult> futureResult =
                    McpToolset.fromServer(connectionParams, JsonBaseModel.getMapper());

            McpToolsAndToolsetResult result = futureResult.join();

            try (McpToolset toolset = result.getToolset()) {
                List<McpTool> tools = result.getTools();

                LlmAgent agent = LlmAgent.builder()
                        .model("gemini-2.0-flash")
                        .name("maps_assistant")
                        .description("Maps assistant")
                        .instruction("Help user with mapping and directions using available tools.")
                        .tools(tools)
                        .build();

                System.out.println("Agent created: " + agent.name());

                InMemoryRunner runner = new InMemoryRunner(agent);
                String userId = "maps-user-" + System.currentTimeMillis();
                String sessionId = "maps-session-" + System.currentTimeMillis();

                String promptText = "Please give me directions to the nearest pharmacy to Madison Square Garden.";

                try {
                    runner.sessionService().createSession(runner.appName(), userId, null, sessionId).blockingGet();
                    System.out.println("Session created: " + sessionId + " for user: " + userId);
                } catch (Exception sessionCreationException) {
                    System.err.println("Failed to create session: " + sessionCreationException.getMessage());
                    sessionCreationException.printStackTrace();
                    return;
                }

                Content promptContent = Content.fromParts(Part.fromText(promptText));

                System.out.println("\nSending prompt: \"" + promptText + "\" to agent...\n");

                runner.runAsync(userId, sessionId, promptContent, RunConfig.builder().build())
                        .blockingForEach(event -> {
                            System.out.println("Event received: " + event.toJson());
                        });
            }
        } catch (Exception e) {
            System.err.println("An error occurred: " + e.getMessage());
            e.printStackTrace();
        }
    }
}
```

--------------------------------

### Setup async session and runner for OpenAPI agent

Source: https://google.github.io/adk-docs/tools-custom/openapi-tools

Configures an async function that initializes an InMemorySessionService and Runner with the agent, creates a new session with user credentials, and returns the configured runner for agent interaction. This setup enables stateful agent conversations.

```Python
async def setup_session_and_runner():
    session_service_openapi = InMemorySessionService()
    runner_openapi = Runner(
        agent=root_agent,
        app_name=APP_NAME_OPENAPI,
        session_service=session_service_openapi,
    )
    await session_service_openapi.create_session(
        app_name=APP_NAME_OPENAPI,
        user_id=USER_ID_OPENAPI,
        session_id=SESSION_ID_OPENAPI,
    )
    return runner_openapi
```

--------------------------------

### Orchestrate parallel web research and synthesis with Python agents

Source: https://google.github.io/adk-docs/agents/workflow-agents/parallel-agents

This comprehensive Python example sets up three `LlmAgent` instances, each specialized in researching a different topic (renewable energy, electric vehicles, carbon capture) using a Google Search tool. A `ParallelAgent` then executes these research agents concurrently. Finally, a 'merger_agent' synthesizes the results stored in the session state into a structured report, demonstrating a full parallel processing and aggregation workflow.

```python
# Part of agent.py --> Follow https://google.github.io/adk-docs/get-started/quickstart/ to learn the setup
# --- 1. Define Researcher Sub-Agents (to run in parallel) ---

# Researcher 1: Renewable Energy
researcher_agent_1 = LlmAgent(
    name="RenewableEnergyResearcher",
    model=GEMINI_MODEL,
    instruction="""You are an AI Research Assistant specializing in energy.
Research the latest advancements in 'renewable energy sources'.
Use the Google Search tool provided.
Summarize your key findings concisely (1-2 sentences).
Output *only* the summary.
""",
    description="Researches renewable energy sources.",
    tools=[google_search],
    # Store result in state for the merger agent
    output_key="renewable_energy_result"
)

# Researcher 2: Electric Vehicles
researcher_agent_2 = LlmAgent(
    name="EVResearcher",
    model=GEMINI_MODEL,
    instruction="""You are an AI Research Assistant specializing in transportation.
Research the latest developments in 'electric vehicle technology'.
Use the Google Search tool provided.
Summarize your key findings concisely (1-2 sentences).
Output *only* the summary.
""",
    description="Researches electric vehicle technology.",
    tools=[google_search],
    # Store result in state for the merger agent
    output_key="ev_technology_result"
)

# Researcher 3: Carbon Capture
researcher_agent_3 = LlmAgent(
    name="CarbonCaptureResearcher",
    model=GEMINI_MODEL,
    instruction="""You are an AI Research Assistant specializing in climate solutions.
Research the current state of 'carbon capture methods'.
Use the Google Search tool provided.
Summarize your key findings concisely (1-2 sentences).
Output *only* the summary.
""",
    description="Researches carbon capture methods.",
    tools=[google_search],
    # Store result in state for the merger agent
    output_key="carbon_capture_result"
)

# --- 2. Create the ParallelAgent (Runs researchers concurrently) ---
# This agent orchestrates the concurrent execution of the researchers.
# It finishes once all researchers have completed and stored their results in state.
parallel_research_agent = ParallelAgent(
    name="ParallelWebResearchAgent",
    sub_agents=[researcher_agent_1, researcher_agent_2, researcher_agent_3],
    description="Runs multiple research agents in parallel to gather information."
)

# --- 3. Define the Merger Agent (Runs *after* the parallel agents) ---
# This agent takes the results stored in the session state by the parallel agents
# and synthesizes them into a single, structured response with attributions.
merger_agent = LlmAgent(
    name="SynthesisAgent",
    model=GEMINI_MODEL,  # Or potentially a more powerful model if needed for synthesis
    instruction="""You are an AI Assistant responsible for combining research findings into a structured report.

Your primary task is to synthesize the following research summaries, clearly attributing findings to their source areas. Structure your response using headings for each topic. Ensure the report is coherent and integrates the key points smoothly.

**Crucially: Your entire response MUST be grounded *exclusively* on the information provided in the 'Input Summaries' below. Do NOT add any external knowledge, facts, or details not present in these specific summaries.**

**Input Summaries:**

*	**Renewable Energy:**
	{renewable_energy_result}

*	**Electric Vehicles:**
	{ev_technology_result}

*	**Carbon Capture:**
	{carbon_capture_result}

**Output Format:**

## Summary of Recent Sustainable Technology Advancements

### Renewable Energy Findings
(Based on RenewableEnergyResearcher's findings)
[Synthesize and elaborate *only* on the renewable energy input summary provided above.]

### Electric Vehicle Findings
(Based on EVResearcher's findings)
[Synthesize and elaborate *only* on the EV input summary provided above.]

### Carbon Capture Findings
(Based on CarbonCaptureResearcher's findings)
[Synthesize and elaborate *only* on the carbon capture input summary provided above.]

### Overall Conclusion
[Provide a brief (1-2 sentence) concluding statement that connects *only* the findings presented above.]

"""
```

--------------------------------

### Initialize and Run Java ADK Agent with InMemoryRunner

Source: https://google.github.io/adk-docs/context

This Java example illustrates how to set up an `LlmAgent` with specific instructions and tools, then initialize an `InMemoryRunner` to manage agent sessions. It includes code for creating a user session, handling user input, and processing agent events in an interactive loop.

```java
import com.google.adk.agents.BaseAgent;
import com.google.adk.agents.InvocationContext;
import com.google.adk.agents.LlmAgent;
import com.google.adk.agents.runner.InMemoryRunner;
import com.google.adk.agents.session.Session;
import com.google.adk.events.Event;
import com.google.adk.util.Content;
import com.google.adk.util.Part;
import io.reactivex.rxjava3.core.Flowable;

import java.nio.charset.StandardCharsets;
import java.util.Scanner;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.ConcurrentMap;

    LlmAgent root_agent =
        LlmAgent.builder()
            .model("gemini-***")
            .name("sample_agent")
            .description("Answers user questions.")
            .instruction(
                """
                provide instruction for the agent here.
                """
            )
            .tools(sampleTool) // Assuming sampleTool is defined elsewhere
            .outputKey("YOUR_KEY")
            .build();

    ConcurrentMap<String, Object> initialState = new ConcurrentHashMap<>();
    initialState.put("YOUR_KEY", "");

    // Assuming 'agent' variable refers to root_agent or a similar BaseAgent instance
    // For this example, we'll assume 'agent' is root_agent.
    BaseAgent agent = root_agent;
    InMemoryRunner runner = new InMemoryRunner(agent);
    String USER_ID = "user123"; // Example user ID
    String SESSION_ID = "session456"; // Example session ID

    Session session =
          runner
              .sessionService()
              .createSession(runner.appName(), USER_ID, initialState, SESSION_ID )
              .blockingGet();

   try (Scanner scanner = new Scanner(System.in, StandardCharsets.UTF_8)) {
        while (true) {
          System.out.print("\nYou > ");
          String userInput = scanner.nextLine();

          if ("quit".equalsIgnoreCase(userInput)) {
            break;
          }

          Content userMsg = Content.fromParts(Part.fromText(userInput));
          Flowable<Event> events =
                  runner.runAsync(session.userId(), session.id(), userMsg);

          System.out.print("\nAgent > ");
          events.blockingForEach(event ->
                  System.out.print(event.stringifyContent()));
      }
```

--------------------------------

### POST connect()

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/models/BaseLlm

Establishes a live connection to the LLM for real-time interaction. Creates and returns a BaseLlmConnection object for managing the persistent connection.

```APIDOC
## POST connect()

### Description
Creates a live connection to the LLM for real-time streaming interactions and persistent communication.

### Method
POST

### Signature
```
public abstract BaseLlmConnection connect(LlmRequest llmRequest)
```

### Parameters
#### Request Parameters
- **llmRequest** (LlmRequest) - Required - The LLM request containing connection parameters and initial configuration

### Response
#### Success Response (200)
- **BaseLlmConnection** - A live connection object for interacting with the LLM

### Response Object
```java
BaseLlmConnection {
  void send(String message),          // Send message through the connection
  Flowable<String> receive(),         // Receive streaming responses
  void close(),                       // Close the connection
  boolean isConnected()               // Check connection status
}
```

### Usage Example
```java
LlmRequest request = new LlmRequest()
  .setPrompt("Start a conversation")
  .setModel("claude-3-sonnet");

BaseLlmConnection connection = llm.connect(request);

// Send messages
connection.send("Hello, how are you?");

// Receive responses
connection.receive().subscribe(
  response -> System.out.println(response),
  error -> System.err.println(error),
  () -> System.out.println("Connection closed")
);

// Clean up
connection.close();
```
```

--------------------------------

### ADK A2A Sample Project Folder Structure

Source: https://google.github.io/adk-docs/a2a/quickstart-exposing

This snippet illustrates the typical directory structure for an ADK A2A sample project like `a2a_root`. It shows the organization of agent files, distinguishing between the root agent and remote A2A agents, and their respective locations within the project.

```plaintext
a2a_root/
├── remote_a2a/
│   └── hello_world/    
│       ├── __init__.py
│       └── agent.py    # Remote Hello World Agent
├── README.md
└── agent.py            # Root agent
```

--------------------------------

### Set API Key in Environment - macOS/Linux

Source: https://google.github.io/adk-docs/get-started/go

Exports the Gemini API key as an environment variable on Unix-like systems. Writes the GOOGLE_API_KEY export statement to a .env file for persistent configuration across terminal sessions.

```bash
echo 'export GOOGLE_API_KEY="YOUR_API_KEY"' > .env
```

--------------------------------

### GET /versions

Source: https://google.github.io/adk-docs/api-reference/typescript/interfaces/ListVersionsRequest

Describes the `ListVersionsRequest` parameters used to retrieve a list of versions. These parameters are typically sent as query parameters in a GET request.

```APIDOC
## GET /versions

### Description
Retrieves a list of versions based on the provided application details, artifact filename, and user session context.

### Method
GET

### Endpoint
/versions

### Parameters
#### Query Parameters
- **appName** (string) - Required - The app name.
- **filename** (string) - Required - The filename of the artifact.
- **sessionId** (string) - Required - The session ID.
- **userId** (string) - Required - The user ID.

### Request Example
N/A - Parameters are sent via URL query string for GET requests.

### Response
#### Success Response (200)
No specific response fields are provided in the documentation for this endpoint.

#### Response Example
No response example is provided in the documentation.
```

--------------------------------

### Initialize ADK A2A Application from Agent Card File

Source: https://google.github.io/adk-docs/a2a/quickstart-exposing

This Python line initializes an ADK A2A application by converting a `root_agent` to an A2A compatible agent. It specifies the port for the A2A service and loads the agent's configuration from a local JSON file, typically an `agent-card.json`.

```python
a2a_app = to_a2a(root_agent, port=8001, agent_card="/path/to/your/agent-card.json")
```

--------------------------------

### Example Grounded Response with Final Answer Text

Source: https://google.github.io/adk-docs/grounding/google_search_grounding

Demonstrates a complete grounded response example showing how the model returns a final answer text with source attribution metadata. This example shows an answer about Inter Miami's FIFA Club World Cup performance with supporting grounding metadata that links specific claims back to their sources.

```json
{
  "finalAnswer": "Yes, Inter Miami won their last game in the FIFA Club World Cup. They defeated FC Porto 2-1 in their second group stage match. Their first game in the tournament was a 0-0 draw against Al Ahly FC. Inter Miami is scheduled to play their third group stage match against Palmeiras on Monday, June 23, 2025.",
  "groundingMetadata": {
    "groundingChunks": [
      { "web": { "title": "mlssoccer.com", "uri": "..." } },
      { "web": { "title": "intermiamicf.com", "uri": "..." } },
      { "web": { "title": "mlssoccer.com", "uri": "..." } }
    ],
    "groundingSupports": [
      {
        "groundingChunkIndices": [0, 1],
        "segment": {
          "startIndex": 65,
          "endIndex": 126,
          "text": "They defeated FC Porto 2-1 in their second group stage match."
        }
      },
      {
        "groundingChunkIndices": [1],
        "segment": {
          "startIndex": 127,
          "endIndex": 196,
          "text": "Their first game in the tournament was a 0-0 draw against Al Ahly FC."
        }
      },
      {
        "groundingChunkIndices": [0, 2],
        "segment": {
          "startIndex": 197,
          "endIndex": 303,
          "text": "Inter Miami is scheduled to play their third group stage match against Palmeiras on Monday, June 23, 2025."
        }
      }
    ]
  }
}
```

--------------------------------

### Java Examples Class and processRequest Method

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/flows/llmflows/Examples

Defines the Examples class which extends Object and implements RequestProcessor. It includes a constructor and the processRequest method to handle LLM requests, returning a Single of RequestProcessingResult. This is part of the pre-processing stage for LLM requests.

```java
public final class Examples extends Object implements RequestProcessor {
  public Examples();
  public io.reactivex.rxjava3.core.Single<RequestProcessor.RequestProcessingResult> processRequest(InvocationContext context, LlmRequest request);
}
```

--------------------------------

### Detailed AgentOps Initialization with Python

Source: https://google.github.io/adk-docs/observability/agentops

Provides a more detailed example of initializing the AgentOps SDK in Python. It demonstrates loading API keys from environment variables (using dotenv), setting a trace name, and optional configuration for auto-starting sessions.

```python
import agentops
import os
from dotenv import load_dotenv

# Load environment variables (optional, if you use a .env file for API keys)
load_dotenv()

agentops.init(
    api_key=os.getenv("AGENTOPS_API_KEY"), # Your AgentOps API Key
    trace_name="my-adk-app-trace"  # Optional: A name for your trace
    # auto_start_session=True is the default.
    # Set to False if you want to manually control session start/end.
)

```

--------------------------------

### onUserMessageCallback

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/SecurityPlugin

Callback executed when a user message is received before an invocation starts. This callback helps with logging and modifying the user message before the runner starts the invocation.

```APIDOC
## onUserMessageCallback

### Description
Callback executed when a user message is received before an invocation starts. This callback helps with logging and modifying the user message before the runner starts the invocation.

### Method
Callback

### Function Signature
```typescript
onUserMessageCallback(
  invocationContext: {
    invocationContext: InvocationContext;
    userMessage: Content;
  }
): Promise<Content | undefined>
```

### Parameters
#### Input Parameters
- **invocationContext** (object) - Required - The context for the entire invocation
  - **invocationContext** (InvocationContext) - The invocation context
  - **userMessage** (Content) - The user message received

### Returns
- **Promise<Content | undefined>** - An optional `Content` to be returned to the ADK. Returning a value replaces the user message. Returning `undefined` proceeds normally.
```

--------------------------------

### Go: Main Program Entry Point for Agent Simulations

Source: https://google.github.io/adk-docs/tools/function-tools

This `main` function serves as the entry point for the Go program, orchestrating two distinct agent simulation scenarios. It first calls `RunAgentSimulation()` to demonstrate a basic agent interaction, followed by `RunAgentAsToolSimulation()` to showcase an agent delegating tasks to another agent as a tool.

```go
func main() {
    fmt.Println("Attempting to run the agent simulation...")
    RunAgentSimulation()
    fmt.Println("\nAttempting to run the agent-as-a-tool simulation...")
    RunAgentAsToolSimulation()
}
```

--------------------------------

### Define Agent with Tool in Python

Source: https://google.github.io/adk-docs/get-started/python

Creates a root_agent using the Agent class with a custom tool implementation. The agent is configured with a model, name, description, instructions, and a get_current_time tool that returns city-specific time information as a mock implementation.

```python
from google.adk.agents.llm_agent import Agent

# Mock tool implementation
def get_current_time(city: str) -> dict:
    """Returns the current time in a specified city."""
    return {"status": "success", "city": city, "time": "10:30 AM"}

root_agent = Agent(
    model='gemini-3-flash-preview',
    name='root_agent',
    description="Tells the current time in a specified city.",
    instruction="You are a helpful assistant that tells the current time in cities. Use the 'get_current_time' tool for this purpose.",
    tools=[get_current_time],
)
```

--------------------------------

### Get Session Details - GET Request

Source: https://google.github.io/adk-docs/runtime/api-server

Retrieves the complete details of a specific session, including its current state and all associated events. Requires app_name, user_id, and session_id path parameters.

```shell
curl -X GET http://localhost:8000/apps/my_sample_agent/users/u_123/sessions/s_abc
```

--------------------------------

### Initialize VertexAiSessionService for Persistent Storage (Python)

Source: https://google.github.io/adk-docs/sessions/session

This Python snippet demonstrates how to initialize a `VertexAiSessionService`, which uses Google Cloud Vertex AI for robust and scalable session management. It requires prior setup including a Google Cloud project, authentication, and a Reasoning Engine resource, and is best suited for production applications deployed on Google Cloud.

```python
# Requires: pip install google-adk[vertexai]
# Plus GCP setup and authentication
from google.adk.sessions import VertexAiSessionService

PROJECT_ID = "your-gcp-project-id"
LOCATION = "us-central1"
# The app_name used with this service should be the Reasoning Engine ID or name
REASONING_ENGINE_APP_NAME = "projects/your-gcp-project-id/locations/us-central1/reasoningEngines/your-engine-id"

session_service = VertexAiSessionService(project=PROJECT_ID, location=LOCATION)
```

--------------------------------

### Create and Activate Python Virtual Environment

Source: https://google.github.io/adk-docs/grounding/google_search_grounding

Instructions for creating and activating a Python virtual environment to manage project dependencies. Essential for isolating project-specific packages and ensuring a clean development setup.

```bash
# Create
python -m venv .venv

# Activate (each new terminal)
# macOS/Linux: source .venv/bin/activate
# Windows CMD: .venv\Scripts\activate.bat
# Windows PowerShell: .venv\Scripts\Activate.ps1
```

--------------------------------

### Install Monocle and Google ADK packages

Source: https://google.github.io/adk-docs/observability/monocle

This command installs the necessary Python packages: `monocle_apptrace` for Monocle's tracing capabilities and `google-adk` for Google ADK components. These are prerequisites for setting up observability in your ADK applications.

```bash
pip install monocle_apptrace google-adk
```

--------------------------------

### Initialize ADK LLM Agent (Python)

Source: https://google.github.io/adk-docs/deploy/gke

Shows the beginning of the `agent.py` file for the `capital_agent` example, demonstrating the import of `LlmAgent` from the `google.adk.agents` library, a foundational step for defining ADK agents.

```python
from google.adk.agents import LlmAgent
```

--------------------------------

### Install MLflow and OpenTelemetry Dependencies

Source: https://google.github.io/adk-docs/observability/mlflow

Install required packages for MLflow 3.6.0+, Google ADK, and OpenTelemetry components. Requires pip package manager. Ensures all dependencies for OTLP trace ingestion are available.

```shell
pip install "mlflow>=3.6.0" google-adk opentelemetry-sdk opentelemetry-exporter-otlp-proto-http
```

--------------------------------

### List Available Agents - GET Request

Source: https://google.github.io/adk-docs/runtime/api-server

Retrieves all agent applications discovered by the API server. Returns a JSON array of agent names. Uses HTTP GET method with no request body required.

```shell
curl -X GET http://localhost:8000/list-apps
```

--------------------------------

### Complete Agent Main Entry Point

Source: https://google.github.io/adk-docs/tools/gemini-api/google-search

Complete main method demonstrating the full workflow: instantiating Google Search tool, building a Gemini agent with search capabilities, setting up session management infrastructure, and invoking the agent with a user query. Serves as the entry point for the agent application.

```java
public static void main(String[] args) {
  GoogleSearchTool googleSearchTool = new GoogleSearchTool();

  BaseAgent rootAgent =
      LlmAgent.builder()
          .name("basic_search_agent")
          .model("gemini-2.0-flash")
          .description("Agent to answer questions using Google Search.")
          .instruction(
              "I can answer your questions by searching the internet. Just ask me anything!")
          .tools(ImmutableList.of(googleSearchTool))
          .build();

  InMemorySessionService sessionService = new InMemorySessionService();
  Runner runner = new Runner(rootAgent, APP_NAME, null, sessionService);

  callAgent(runner, "what's the latest ai news?");
}
```

--------------------------------

### GET /sessions/{sessionId} - Get Session

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/sessions/BaseSessionService

Retrieves a specific session by ID, optionally filtering the events included based on provided configuration such as event count limit or timestamp filters.

```APIDOC
## GET /sessions/{sessionId}

### Description
Retrieves a specific session, optionally filtering the events included based on configuration parameters like event count limit or timestamp ranges.

### Method
GET

### Endpoint
/sessions/{sessionId}

### Parameters
#### Path Parameters
- **sessionId** (String) - Required - The unique identifier of the session to retrieve

#### Query Parameters
- **appName** (String) - Required - The name of the application
- **userId** (String) - Required - The identifier of the user
- **config** (GetSessionConfig) - Optional - Optional configuration to filter the events returned within the session (e.g., limit number of recent events, filter by timestamp). If empty, default retrieval behavior is used

### Response
#### Success Response (200)
- **Session** (Session) - The Session object if found containing session metadata and filtered events

#### Response Example
{
  "sessionId": "session-abc-123",
  "appName": "my-app",
  "userId": "user123",
  "state": {
    "key1": "value1"
  },
  "events": [
    {
      "eventId": "event-1",
      "timestamp": "2024-01-15T10:30:00Z",
      "stateDelta": {}
    }
  ]
}

#### Not Found Response (404)
- Empty response when session is not found

### Error Handling
- **SessionException** - for retrieval errors other than not found
```

--------------------------------

### Define and Instantiate Java LongRunningFunctionTool

Source: https://google.github.io/adk-docs/tools/function-tools

This Java example demonstrates how to define a static method (`askForApproval`) that simulates a long-running operation, such as creating a reimbursement approval. It then shows how to wrap this method using `LongRunningFunctionTool.create` and include it in an `LlmAgent`'s configuration.

```java
import com.google.adk.agents.LlmAgent;
import com.google.adk.tools.LongRunningFunctionTool;
import java.util.HashMap;
import java.util.Map;

public class ExampleLongRunningFunction {

  // Define your Long Running function.
  // Ask for approval for the reimbursement.
  public static Map<String, Object> askForApproval(String purpose, double amount) {
    // Simulate creating a ticket and sending a notification
    System.out.println(
        "Simulating ticket creation for purpose: " + purpose + ", amount: " + amount);

    // Send a notification to the approver with the link of the ticket
    Map<String, Object> result = new HashMap<>();
    result.put("status", "pending");
    result.put("approver", "Sean Zhou");
    result.put("purpose", purpose);
    result.put("amount", amount);
    result.put("ticket-id", "approval-ticket-1");
    return result;
  }

  public static void main(String[] args) throws NoSuchMethodException {
    // Pass the method to LongRunningFunctionTool.create
    LongRunningFunctionTool approveTool =
        LongRunningFunctionTool.create(ExampleLongRunningFunction.class, "askForApproval");

    // Include the tool in the agent
    LlmAgent approverAgent =
        LlmAgent.builder()
            // ...
            .tools(approveTool)
            .build();
  }
}
```

--------------------------------

### beforeRunCallback

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/SecurityPlugin

Callback executed before the ADK runner runs, serving as the first callback for global setup or initialization tasks.

```APIDOC
## METHOD beforeRunCallback

### Description
Callback executed before the ADK runner runs.
This is the first callback to be called in the lifecycle, ideal for global setup or initialization tasks.

### Method
FUNCTION

### Endpoint
beforeRunCallback(invocationContext: { invocationContext: InvocationContext }): Promise<Content | undefined>

### Parameters
#### Path Parameters
N/A

#### Query Parameters
N/A

#### Request Body
- **invocationContext** (object) - Required - The context for the entire invocation.
  - **invocationContext** (InvocationContext) - The invocation context.

### Request Example
```json
{
  "invocationContext": {
    "invocationContext": "InvocationContext instance"
  }
}
```

### Response
#### Success Response (Promise<Content | undefined>)
- **Content** (object) - Optional - If a value is returned, it might short-circuit the run or provide initial content.
- **undefined** (null) - If returned, allows the run to proceed normally.

#### Response Example
```json
{
  "initialContent": {
    "type": "text",
    "value": "Initial run setup complete"
  }
}
```
```

--------------------------------

### Load and Process Report Artifacts with ADK (TypeScript & Java)

Source: https://google.github.io/adk-docs/artifacts

These examples demonstrate how to load the latest version of a specified artifact, such as 'generated_report.pdf', using the Google ADK. Both TypeScript and Java versions show how to access the artifact's inline data, extract its MIME type, and log its size, providing a foundation for further application-specific processing. The TypeScript example uses `context.loadArtifact`, while the Java example employs `artifactService.loadArtifact` with RxJava for asynchronous handling.

```TypeScript
import { CallbackContext } from '@google/adk';

async function processLatestReport(context: CallbackContext): Promise<void> {
    /**Loads the latest report artifact and processes its data.*/
    const filename = "generated_report.pdf";
    try {
        // Load the latest version
        const reportArtifact = await context.loadArtifact(filename);

        if (reportArtifact?.inlineData) {
            console.log(`Successfully loaded latest TypeScript artifact '${filename}'.`);
            console.log(`MIME Type: ${reportArtifact.inlineData.mimeType}`);
            // Process the reportArtifact.inlineData.data (base64 string)
            const pdfData = Buffer.from(reportArtifact.inlineData.data, 'base64');
            console.log(`Report size: ${pdfData.length} bytes.`);
            // ... further processing ...
        } else {
            console.log(`TypeScript artifact '${filename}' not found.`);
        }

    } catch (e: any) {
        console.error(`Error loading TypeScript artifact: ${e.message}. Is ArtifactService configured?`);
    }
}
```

```Java
import com.google.adk.artifacts.BaseArtifactService;
import com.google.genai.types.Part;
import io.reactivex.rxjava3.core.MaybeObserver;
import io.reactivex.rxjava3.disposables.Disposable;
import java.util.Optional;

public class MyArtifactLoaderService {

    private final BaseArtifactService artifactService;
    private final String appName;

    public MyArtifactLoaderService(BaseArtifactService artifactService, String appName) {
        this.artifactService = artifactService;
        this.appName = appName;
    }

    public void processLatestReportJava(String userId, String sessionId, String filename) {
        // Load the latest version by passing Optional.empty() for the version
        artifactService
                .loadArtifact(appName, userId, sessionId, filename, Optional.empty())
                .subscribe(
                        new MaybeObserver<Part>() {
                            @Override
                            public void onSubscribe(Disposable d) {
                                // Optional: handle subscription
                            }

                            @Override
                            public void onSuccess(Part reportArtifact) {
                                System.out.println(
                                        "Successfully loaded latest Java artifact '" + filename + "'.");
                                reportArtifact
                                        .inlineData()
                                        .ifPresent(
                                                blob -> {
                                                    System.out.println(
                                                            "MIME Type: " + blob.mimeType().orElse("N/A"));
                                                    byte[] pdfBytes = blob.data().orElse(new byte[0]);
                                                    System.out.println("Report size: " + pdfBytes.length + " bytes.");
                                                    // ... further processing of pdfBytes ...
                                                });
                            }

                            @Override
```

--------------------------------

### Install Playwright System Dependencies and Chromium Browser

Source: https://google.github.io/adk-docs/tools/gemini-api/computer-use

These commands install Playwright's required system dependencies and the Chromium browser. Playwright uses these components to automate web browsers. This step is crucial for the Computer Use Toolset to function correctly.

```bash
playwright install-deps chromium
playwright install chromium
```

--------------------------------

### Set Gemini API Key in Environment

Source: https://google.github.io/adk-docs/get-started/python

Stores the Gemini API key as an environment variable in a .env file. The key is required for ADK agents to authenticate with the Gemini API and should be obtained from Google AI Studio's API Keys page.

```bash
echo 'GOOGLE_API_KEY="YOUR_API_KEY"' > .env
```

--------------------------------

### Configure Root Agent with Sub-Agents and Tools in Python

Source: https://google.github.io/adk-docs/a2a/quickstart-consuming

Shows how to create a root agent that orchestrates multiple sub-agents and tools using the Google ADK. The root agent uses an LLM model (Gemini 2.0 Flash) with instructions for delegating tasks to appropriate sub-agents. It includes safety settings configuration to handle specific content categories. The agent coordinates between local and remote agents based on user requests.

```python
from google.adk.agents.llm_agent import Agent
from google.genai import types

root_agent = Agent(
    model="gemini-2.0-flash",
    name="root_agent",
    instruction="""
      <You are a helpful assistant that can roll dice and check if numbers are prime.
      You delegate rolling dice tasks to the roll_agent and prime checking tasks to the prime_agent.
      Follow these steps:
      1. If the user asks to roll a die, delegate to the roll_agent.
      2. If the user asks to check primes, delegate to the prime_agent.
      3. If the user asks to roll a die and then check if the result is prime, call roll_agent first, then pass the result to prime_agent.
      Always clarify the results before proceeding.>
    """,
    global_instruction=(
        "You are DicePrimeBot, ready to roll dice and check prime numbers."
    ),
    sub_agents=[roll_agent, prime_agent],
    tools=[example_tool],
    generate_content_config=types.GenerateContentConfig(
        safety_settings=[
            types.SafetySetting(
                category=types.HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
                threshold=types.HarmBlockThreshold.OFF,
            ),
        ]
    ),
)
```

--------------------------------

### Create Session with In-Memory Service (Go)

Source: https://google.github.io/adk-docs/agents/custom-agents

Initializes a session using Go's in-memory session service with initial state containing topic. Handles error checking and session creation with context.

```go
sessionService := session.InMemoryService()
sessionInstance, err := sessionService.Create(ctx, &session.CreateRequest{
    AppName: appName,
    UserID:  userID,
    State:   initialState,
})
if err != nil {
    log.Fatalf("Failed to create session: %v", err)
}
```

--------------------------------

### Create OpenAPI Tool with Service Account Authentication

Source: https://google.github.io/adk-docs/tools/authentication

Illustrates setup of an OpenAPI toolset using Service Account authentication. Converts a service account JSON configuration into auth scheme and credentials using the helper function, supporting scoped access to Google Cloud resources.

```python
from google.adk.tools.openapi_tool.auth.auth_helpers import service_account_dict_to_scheme_credential
from google.adk.tools.openapi_tool.openapi_spec_parser.openapi_toolset import OpenAPIToolset

service_account_cred = json.loads(service_account_json_str)
auth_scheme, auth_credential = service_account_dict_to_scheme_credential(
    config=service_account_cred,
    scopes=["https://www.googleapis.com/auth/cloud-platform"],
)
sample_toolset = OpenAPIToolset(
    spec_str=sa_openapi_spec_str,
    spec_str_type='json',
    auth_scheme=auth_scheme,
    auth_credential=auth_credential,
)
```

--------------------------------

### Define Initial Session State for ADK Workflow in TypeScript

Source: https://google.github.io/adk-docs/agents/custom-agents

This snippet defines the initial state object required to start an ADK session. It sets a predefined 'topic' that will be used by the 'StoryGenerator' agent as the starting point for the story generation process.

```typescript
const INITIAL_STATE = { "topic": "a brave kitten exploring a haunted house" };
```

--------------------------------

### GET /artifacts/keys

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/artifacts/BaseArtifactService

Lists all artifact filenames within a specific session for a given application and user.

```APIDOC
## GET /artifacts/{appName}/{userId}/{sessionId}/keys

### Description
Lists all the artifact filenames within a session.

### Method
GET

### Endpoint
/artifacts/{appName}/{userId}/{sessionId}/keys

### Parameters
#### Path Parameters
- **appName** (string) - Required - The application name.
- **userId** (string) - Required - The user ID.
- **sessionId** (string) - Required - The session ID.

### Request Example
(No request body for GET)

### Response
#### Success Response (200)
- **filenames** (array of string) - The list of artifact filenames.

#### Response Example
{
  "filenames": [
    "file1.txt",
    "image.png",
    "report.pdf"
  ]
}
```

--------------------------------

### getOperation

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/tools/applicationintegrationtoolset/ConnectionsClient

Generates a get operation for a given entity.

```APIDOC
## POST /getOperation

### Description
Generates a get operation for a given entity.

### Method
POST

### Endpoint
/getOperation

### Parameters
#### Request Body
- **entity** (String) - Required - The name of the entity.
- **schemaAsString** (String) - Required - The schema of the entity as a string.
- **toolName** (String) - Required - The name of the tool.
- **toolInstructions** (String) - Required - Instructions for the tool.

### Returns
- **ImmutableMap<String,Object>** - The generated get operation details.
```

--------------------------------

### List Available Applications GET Endpoint

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

HTTP GET endpoint that returns a list of available applications. Currently configured to return only the root agent's name from the agent registry.

```Java
@GetMapping("/list-apps")
public List<String> listApps()
```

--------------------------------

### Update User Preference with State Management in Python

Source: https://google.github.io/adk-docs/tools-custom

Demonstrates reading and writing user-specific state using tool_context.state within a FunctionTool. The example retrieves existing preferences from state using the 'user:' prefix scope, updates them, and persists changes back to the session state. This pattern ensures modifications are tracked as deltas and persisted by the session service.

```python
from google.adk.tools import ToolContext, FunctionTool

def update_user_preference(preference: str, value: str, tool_context: ToolContext):
    """Updates a user-specific preference."""
    user_prefs_key = "user:preferences"
    # Get current preferences or initialize if none exist
    preferences = tool_context.state.get(user_prefs_key, {})
    preferences[preference] = value
    # Write the updated dictionary back to the state
    tool_context.state[user_prefs_key] = preferences
    print(f"Tool: Updated user preference '{preference}' to '{value}'")
    return {"status": "success", "updated_preference": preference}

pref_tool = FunctionTool(func=update_user_preference)
```

--------------------------------

### Set Gemini API Key in ADK Project's .env File

Source: https://google.github.io/adk-docs/get-started/typescript

This command writes the 'GEMINI_API_KEY' into the '.env' file of the ADK project. This securely sets an environment variable required for authenticating with the Gemini API for generative AI models.

```bash
echo 'GEMINI_API_KEY="YOUR_API_KEY"' > .env
```

--------------------------------

### Install Okahu Trace Visualizer VS Code Extension

Source: https://google.github.io/adk-docs/observability/monocle

Command to install the Okahu Trace Visualizer extension directly from the VS Code Quick Open menu. This extension enables interactive visualization and analysis of Monocle-generated traces within Visual Studio Code.

```shell
ext install OkahuAI.okahu-ai-observability
```

--------------------------------

### Install TypeScript @toolbox-sdk/adk package for ADK

Source: https://google.github.io/adk-docs/tools/google-cloud/mcp-toolbox-for-databases

This command installs the `@toolbox-sdk/adk` TypeScript package, which is necessary for integrating MCP Toolbox functionality with Google's Agent Development Kit (ADK) in TypeScript projects. It's a prerequisite for loading Toolbox tools into an ADK agent.

```typescript
npm install @toolbox-sdk/adk
```

--------------------------------

### Install Python toolbox-core package for ADK

Source: https://google.github.io/adk-docs/tools/google-cloud/mcp-toolbox-for-databases

This command installs the `toolbox-core` Python package, a dependency for using MCP Toolbox with Google's Agent Development Kit (ADK) in Python. It is a prerequisite before integrating Toolbox tools into an ADK agent.

```python
pip install toolbox-core
```

--------------------------------

### GET /sessions

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/sessions/VertexAiSessionService

Lists sessions associated with a specific application and user.

```APIDOC
## GET /sessions

### Description
Lists sessions associated with a specific application and user.

### Method
GET

### Endpoint
`/sessions`

### Parameters
#### Query Parameters
- **appName** (String) - Required - The name of the application.
- **userId** (String) - Required - The ID of the user.

### Response
#### Success Response (200)
- **sessions** (List<Session>) - A list of sessions associated with the application and user.

#### Response Example
```json
{
  "sessions": [
    {
      "sessionId": "session-id-1",
      "appName": "example-app",
      "userId": "example-user",
      "state": {},
      "events": []
    },
    {
      "sessionId": "session-id-2",
      "appName": "example-app",
      "userId": "example-user",
      "state": {},
      "events": []
    }
  ]
}
```
```

--------------------------------

### Directory Structure for TypeScript Agent Setup

Source: https://google.github.io/adk-docs/runtime/api-server

Shows the required directory structure for TypeScript agent projects. The parent folder contains the agent project directory where commands should be executed from. Ensure you are in the correct working directory before launching the server.

```text
parent_folder/
└── my_sample_agent/  <-- For TypeScript, run commands from here
    └── agent.py (or Agent.java or agent.ts)
```

--------------------------------

### Implement LLM Agent After-Model Response Modification (Go and Java)

Source: https://google.github.io/adk-docs/callbacks/types-of-callbacks

These code examples demonstrate how to implement an `after_model_callback` for LLM agents in Go and Java. This callback is invoked immediately after the LLM generates a response, allowing for inspection and modification of the output. The Go example specifically replaces "joke" with "funny story" while handling capitalization, and the Java example provides the initial structure for a similar text processing function, including error handling.

```go
func onAfterModel(ctx agent.CallbackContext, resp *model.LLMResponse, respErr error) (*model.LLMResponse, error) {
    log.Printf("[Callback] AfterModel triggered for agent %q.", ctx.AgentName())
    if respErr != nil {
        log.Printf("[Callback] Model returned an error: %v. Passing it through.", respErr)
        return nil, respErr
    }
    if resp == nil || resp.Content == nil || len(resp.Content.Parts) == 0 {
        log.Println("[Callback] Response is nil or has no parts, nothing to process.")
        return nil, nil
    }
    // Check for function calls and pass them through without modification.
    if resp.Content.Parts[0].FunctionCall != nil {
        log.Println("[Callback] Response is a function call. No modification.")
        return nil, nil
    }

    originalText := resp.Content.Parts[0].Text

    // Use a case-insensitive regex with word boundaries to find "joke".
    re := regexp.MustCompile(`(?i)\bjoke\b`)
    if !re.MatchString(originalText) {
        log.Println("[Callback] 'joke' not found. Passing original response through.")
        return nil, nil
    }

    log.Println("[Callback] 'joke' found. Modifying response.")
    // Use a replacer function to handle capitalization.
    modifiedText := re.ReplaceAllStringFunc(originalText, func(s string) string {
        if strings.ToUpper(s) == "JOKE" {
            if s == "Joke" {
                return "Funny story"
            }
            return "funny story"
        }
        return s // Should not be reached with this regex, but it's safe.
    })

    resp.Content.Parts[0].Text = modifiedText
    return resp, nil
}
```

```java
public Maybe<LlmResponse> simpleAfterModelModifier(
      CallbackContext callbackContext, LlmResponse llmResponse) {
    String agentName = callbackContext.agentName();
    System.out.printf("%n[Callback] After model call for agent: %s%n", agentName);

    // --- Inspection Phase ---
    if (llmResponse.errorMessage().isPresent()) {
      System.out.printf(
          "[Callback] Response has error: '%s'. No modification.%n",
          llmResponse.errorMessage().get());
      return Maybe.empty(); // Pass through errors
    }

    Optional<Part> firstTextPartOpt =
        llmResponse
            .content()
            .flatMap(Content::parts)
```

--------------------------------

### Method: description

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/agents/BaseAgent

Gets the one-line description of the agent's capability.

```APIDOC
## Method: description

### Description
Gets the one-line description of the agent's capability.

### Method
`public final String description()`

### Endpoint
None (Instance method)

### Parameters
None

### Request Example
None

### Response
#### Success Response (200)
* **String** - The description of the agent.

#### Response Example
```json
{
  "description": "Performs a specific task"
}
```
```

--------------------------------

### Java LLM Agent Setup: Integrate Tool and Callback

Source: https://google.github.io/adk-docs/callbacks/types-of-callbacks

This Java method demonstrates how to set up an LLM agent with a `FunctionTool` and an `afterToolCallback`. It creates a `FunctionTool` from the `getCapitalCity` method, configures an `LlmAgent` with instructions, the tool, and assigns the `simpleAfterToolModifier` as the callback. Finally, it runs the agent asynchronously with a user query and streams the events.

```java
  public void runAgent(String query) {
    // --- Wrap the function into a Tool ---
    FunctionTool capitalTool = FunctionTool.create(this.getClass(), "getCapitalCity");

    // Create LlmAgent and Assign Callback
    LlmAgent myLlmAgent =
        LlmAgent.builder()
            .name(APP_NAME)
            .model(MODEL_NAME)
            .instruction(
                "You are an agent that finds capital cities using the getCapitalCity tool. Report"
                    + " the result clearly.")
            .description("An LLM agent demonstrating after_tool_callback")
            .tools(capitalTool) // Add the tool
            .afterToolCallback(this::simpleAfterToolModifier) // Assign the callback
            .build();

    InMemoryRunner runner = new InMemoryRunner(myLlmAgent);

    // Session and Runner
    Session session =
        runner.sessionService().createSession(APP_NAME, USER_ID, null, SESSION_ID).blockingGet();

    Content userMessage = Content.fromParts(Part.fromText(query));

    System.out.printf("%n--- Calling agent with query: \"%s\" ---%n", query);
    Flowable<Event> eventStream = runner.runAsync(USER_ID, session.id(), userMessage);
    // Stream event response
    eventStream.blockingForEach(
        event -> {
          if (event.finalResponse()) {
            System.out.println(event.stringifyContent());
          }
        });
  }
```

--------------------------------

### Configure and Run ADK Web Server with Gradle (Java)

Source: https://google.github.io/adk-docs/runtime/api-server

Set up a Gradle build to include the Java plugin, define a custom 'runADKWebServer' task, and then execute it from the command line to launch the ADK web server. This task ensures the main class and arguments are correctly passed for server initialization.

```Gradle
plugins {
    id('java')
    // other plugins
}
```

```Gradle
tasks.register('runADKWebServer', JavaExec) {
    dependsOn classes
    classpath = sourceSets.main.runtimeClasspath
    mainClass = 'com.google.adk.web.AdkWebServer'
    args '--adk.agents.source-dir=src/main/java/agents', '--server.port=8080'
}
```

```Gradle
gradle runADKWebServer
```

--------------------------------

### Python: Configure Google Maps API Key and Initialize LlmAgent

Source: https://google.github.io/adk-docs/tools-custom/mcp-tools

This Python code retrieves the Google Maps API key from environment variables, providing a fallback for testing purposes (not recommended for production). It then initializes an LlmAgent named 'maps_assistant_agent' with instructions and an McpToolset for Google Maps, passing the API key securely to the toolset's environment.

```python
google_maps_api_key = os.environ.get("GOOGLE_MAPS_API_KEY")

if not google_maps_api_key:
    # Fallback or direct assignment for testing - NOT RECOMMENDED FOR PRODUCTION
    google_maps_api_key = "YOUR_GOOGLE_MAPS_API_KEY_HERE" # Replace if not using env var
    if google_maps_api_key == "YOUR_GOOGLE_MAPS_API_KEY_HERE":
        print("WARNING: GOOGLE_MAPS_API_KEY is not set. Please set it as an environment variable or in the script.")
        # You might want to raise an error or exit if the key is crucial and not found.

root_agent = LlmAgent(
    model='gemini-2.0-flash',
    name='maps_assistant_agent',
    instruction='Help the user with mapping, directions, and finding places using Google Maps tools.',
    tools=[
        McpToolset(
            connection_params=StdioConnectionParams(
                server_params = StdioServerParameters(
                    command='npx',
                    args=[
                        "-y",
                        "@modelcontextprotocol/server-google-maps"
                    ],
                    # Pass the API key as an environment variable to the npx process
                    # This is how the MCP server for Google Maps expects the key.
                    env={
                        "GOOGLE_MAPS_API_KEY": google_maps_api_key
                    }
                )
            ),
            # You can filter for specific Maps tools if needed:
            # tool_filter=['get_directions', 'find_place_by_id']
        )
    ]
)
```

--------------------------------

### System Instruction Configuration

Source: https://google.github.io/adk-docs/api-reference/agentconfig

How to provide system-level instructions to guide the AI model's behavior and performance.

```APIDOC
## System Instruction

### Description
Configuration for system instructions to guide the model.

### Parameters

#### Request Body

- **systemInstruction** (object) - Instructions for the model to steer it toward better performance. This can be of type Content, File, Part, or other specified options.
  - **parts** (array) - List of parts that constitute a single message. Each part may have a different IANA MIME type.

### Request Example
```json
{
  "systemInstruction": {
    "parts": [
      {
        "text": "Respond in a formal tone and avoid slang."
      },
      {
        "file": {
          "fileUri": "gs://bucket/instructions.txt"
        }
      }
    ]
  }
}
```

### Response

#### Success Response (200)
- **message** (string) - Confirmation message indicating system instructions have been set.

#### Response Example
```json
{
  "message": "System instructions updated."
}
```
```

--------------------------------

### GET /listSessions

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/sessions/InMemorySessionService

Lists sessions associated with a specific application and user.

```APIDOC
## GET /listSessions

### Description
Lists sessions associated with a specific application and user. The `Session` objects in the response typically contain only metadata.

### Method
GET

### Endpoint
/listSessions

### Parameters
#### Query Parameters
- **appName** (String) - Required - The name of the application.
- **userId** (String) - Required - The identifier of the user whose sessions are to be listed.

### Response
#### Success Response (200)
- **ListSessionsResponse** (ListSessionsResponse) - A `ListSessionsResponse` containing a list of matching sessions.

#### Response Example
{
  "example": "{ \"sessions\": [ { \"sessionId\": \"session1\", \"creationTimestamp\": 1678886400000 }, { \"sessionId\": \"session2\", \"creationTimestamp\": 1678886500000 } ] }"
}
```

--------------------------------

### Initialize Agent and Process Long Text in Java

Source: https://google.github.io/adk-docs/tools/function-tools

Java method demonstrating agent initialization and execution with a long text input about quantum computing. The initAgentAndRun method serves as the entry point for processing text through the agent framework, passing quantum computing content as an example payload.

```java
public static void main(String[] args) {
  String longText = """Quantum computers harness the principles of quantum mechanics,
meaning their fates are intertwined regardless of distance, allowing for complex correlations. This parallelism and
interconnectedness grant quantum computers the potential to solve specific types of incredibly complex problems - such
as drug discovery, materials science, complex system optimization, and breaking certain types of cryptography - far
faster than even the most powerful classical supercomputers could ever achieve, although the technology is still largely in its developmental stages.""";

  initAgentAndRun(longText);
}
```

--------------------------------

### Implement Java CLI for ADK Agent Interaction

Source: https://google.github.io/adk-docs/get-started/java

This AgentCliRunner.java class provides a command-line interface to interact with an ADK agent like HelloTimeAgent. It sets up a RunConfig and Session to facilitate user input and display agent responses. The class continuously prompts for input until the user types 'quit', processing messages with the agent.

```java
package com.example.agent;

import com.google.adk.agents.RunConfig;
import com.google.adk.events.Event;
import com.google.adk.runner.InMemoryRunner;
import com.google.adk.sessions.Session;
import com.google.genai.types.Content;
import com.google.genai.types.Part;
import io.reactivex.rxjava3.core.Flowable;
import java.util.Scanner;

import static java.nio.charset.StandardCharsets.UTF_8;

public class AgentCliRunner {

    public static void main(String[] args) {
        RunConfig runConfig = RunConfig.builder().build();
        InMemoryRunner runner = new InMemoryRunner(HelloTimeAgent.ROOT_AGENT);

        Session session = runner
                .sessionService()
                .createSession(runner.appName(), "user1234")
                .blockingGet();

        try (Scanner scanner = new Scanner(System.in, UTF_8)) {
            while (true) {
                System.out.print("\nYou > ");
                String userInput = scanner.nextLine();
                if ("quit".equalsIgnoreCase(userInput)) {
                    break;
                }

                Content userMsg = Content.fromParts(Part.fromText(userInput));
                Flowable<Event> events = runner.runAsync(session.userId(), session.id(), userMsg, runConfig);

                System.out.print("\nAgent > ");
                events.blockingForEach(event -> {
                    if (event.finalResponse()) {
                        System.out.println(event.stringifyContent());
                    }
                });
            }
        }
    }
}
```

--------------------------------

### GET /apps/{appName}/users/{userId}/sessions/{sessionId}/events/{eventId}/graph

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Endpoint to get a graph representation of an event (currently returns a placeholder). Requires Graphviz or similar tooling for full implementation.

```APIDOC
## GET /apps/{appName}/users/{userId}/sessions/{sessionId}/events/{eventId}/graph

### Description
Endpoint to get a graph representation of an event (currently returns a placeholder). Requires Graphviz or similar tooling for full implementation.

### Method
GET

### Endpoint
/apps/{appName}/users/{userId}/sessions/{sessionId}/events/{eventId}/graph

### Parameters
#### Path Parameters
- **appName** (String) - Required - Application name.
- **userId** (String) - Required - User ID.
- **sessionId** (String) - Required - Session ID.
- **eventId** (String) - Required - Event ID.

#### Query Parameters
(None)

#### Request Body
(None)

### Request Example
{}

### Response
#### Success Response (200)
- **graphResponse** (AdkWebServer.GraphResponse) - ResponseEntity containing a GraphResponse with placeholder DOT source.

#### Response Example
{
  "example": {
    "dotSource": "digraph G { A -> B; }"
  }
}
```

--------------------------------

### GET /sessions/{sessionId} - Get Session

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/sessions/class-use/Session

Retrieves a specific session by its ID. Returns the session object containing all associated metadata and state information for the given application and user.

```APIDOC
## GET /sessions/{sessionId}

### Description
Retrieves a specific session by its ID.

### Method
GET

### Endpoint
/sessions/{sessionId}

### Parameters
#### Path Parameters
- **appName** (String) - Required - The name of the application
- **userId** (String) - Required - The user identifier
- **sessionId** (String) - Required - The session ID to retrieve

#### Query Parameters
- **appName** (String) - Required - Query parameter for application name
- **userId** (String) - Required - Query parameter for user ID

### Response
#### Success Response (200)
- **sessionId** (String) - The session identifier
- **appName** (String) - The application name
- **userId** (String) - The user identifier
- **state** (Map<String,Object>) - The session state data

#### Response Example
{
  "sessionId": "custom-session-id-456",
  "appName": "myapp",
  "userId": "user123",
  "state": {
    "key1": "value1"
  }
}
```

--------------------------------

### Define OpenAPI Specification for Pet Store API in JSON

Source: https://google.github.io/adk-docs/tools-custom/openapi-tools

Specifies a complete OpenAPI 3.0.0 schema for a mock Pet Store API using httpbin.org as the mock server. Includes three endpoints: GET /get (list pets), POST /post (create pet), and GET /get?petId (retrieve specific pet) with parameters, request/response schemas, and operation IDs.

```json
openapi_spec_string = """
{
  "openapi": "3.0.0",
  "info": {
    "title": "Simple Pet Store API (Mock)",
    "version": "1.0.1",
    "description": "An API to manage pets in a store, using httpbin for responses."
  },
  "servers": [
    {
      "url": "https://httpbin.org",
      "description": "Mock server (httpbin.org)"
    }
  ],
  "paths": {
    "/get": {
      "get": {
        "summary": "List all pets (Simulated)",
        "operationId": "listPets",
        "description": "Simulates returning a list of pets. Uses httpbin's /get endpoint which echoes query parameters.",
        "parameters": [
          {
            "name": "limit",
            "in": "query",
            "description": "Maximum number of pets to return",
            "required": false,
            "schema": { "type": "integer", "format": "int32" }
          },
          {
             "name": "status",
             "in": "query",
             "description": "Filter pets by status",
             "required": false,
             "schema": { "type": "string", "enum": ["available", "pending", "sold"] }
          }
        ],
        "responses": {
          "200": {
            "description": "A list of pets (echoed query params).",
            "content": { "application/json": { "schema": { "type": "object" } } }
          }
        }
      }
    },
    "/post": {
      "post": {
        "summary": "Create a pet (Simulated)",
        "operationId": "createPet",
        "description": "Simulates adding a new pet. Uses httpbin's /post endpoint which echoes the request body.",
        "requestBody": {
          "description": "Pet object to add",
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": ["name"],
                "properties": {
                  "name": {"type": "string", "description": "Name of the pet"},
                  "tag": {"type": "string", "description": "Optional tag for the pet"}
                }
              }
            }
          }
        },
        "responses": {
          "201": {
            "description": "Pet created successfully (echoed request body).",
            "content": { "application/json": { "schema": { "type": "object" } } }
          }
        }
      }
    },
    "/get?petId={petId}": {
      "get": {
        "summary": "Info for a specific pet (Simulated)",
        "operationId": "showPetById",
        "description": "Simulates returning info for a pet ID. Uses httpbin's /get endpoint.",
        "parameters": [
          {
            "name": "petId",
            "in": "path",
            "description": "This is actually passed as a query param to httpbin /get",
            "required": true,
            "schema": { "type": "integer", "format": "int64" }
          }
        ],
        "responses": {
          "200": {
            "description": "Information about the pet (echoed query params)",
            "content": { "application/json": { "schema": { "type": "object" } } }
          },
          "404": { "description": "Pet not found (simulated)" }
        }
      }
    }
  }
}
"""
```

--------------------------------

### getOperationRequest

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/tools/applicationintegrationtoolset/ConnectionsClient

Generates a request object for a get operation.

```APIDOC
## POST /getOperationRequest

### Description
Generates a request object for a get operation.

### Method
POST

### Endpoint
/getOperationRequest

### Returns
- **ImmutableMap<String,Object>** - The generated get operation request.
```

--------------------------------

### Implement Long-Running Function Tool and Agent in Go

Source: https://google.github.io/adk-docs/tools/function-tools

This Go example illustrates how to define argument and result structures for a long-running tool, simulate its asynchronous initiation (`createTicketAsync`), and then integrate this tool into an `llmagent`. It highlights the use of `tool.Context` for managing the call lifecycle and demonstrates agent creation with the configured tool.

```go
import (
    "google.golang.org/adk/agent"
    "google.golang.org/adk/agent/llmagent"
    "google.golang.org/adk/model/gemini"
    "google.golang.org/adk/tool"
    "google.golang.org/adk/tool/functiontool"
    "google.golang.org/genai"
)

// CreateTicketArgs defines the arguments for our long-running tool.
type CreateTicketArgs struct {
    Urgency string `json:"urgency" jsonschema:"The urgency level of the ticket."`
}

// CreateTicketResults defines the *initial* output of our long-running tool.
type CreateTicketResults struct {
    Status   string `json:"status"`
    TicketId string `json:"ticket_id"`
}

// createTicketAsync simulates the *initiation* of a long-running ticket creation task.
func createTicketAsync(ctx tool.Context, args CreateTicketArgs) (CreateTicketResults, error) {
    log.Printf("TOOL_EXEC: 'create_ticket_long_running' called with urgency: %s (Call ID: %s)\n", args.Urgency, ctx.FunctionCallID())

    // "Generate" a ticket ID and return it in the initial response.
    ticketID := "TICKET-ABC-123"
    log.Printf("ACTION: Generated Ticket ID: %s for Call ID: %s\n", ticketID, ctx.FunctionCallID())

    // In a real application, you would save the association between the
    // FunctionCallID and the ticketID to handle the async response later.
    return CreateTicketResults{
        Status:   "started",
        TicketId: ticketID,
    }, nil
}

func createTicketAgent(ctx context.Context) (agent.Agent, error) {
    ticketTool, err := functiontool.New(
        functiontool.Config{
            Name:        "create_ticket_long_running",
            Description: "Creates a new support ticket with a specified urgency level.",
        },
        createTicketAsync,
    )
    if err != nil {
        return nil, fmt.Errorf("failed to create long running tool: %w", err)
    }

    model, err := gemini.NewModel(ctx, "gemini-2.5-flash", &genai.ClientConfig{})
    if err != nil {
        return nil, fmt.Errorf("failed to create model: %v", err)
    }

    return llmagent.New(llmagent.Config{
        Name:        "ticket_agent",
        Model:       model,
        Instruction: "You are a helpful assistant for creating support tickets. Provide the status of the ticket at each interaction.",
        Tools:       []tool.Tool{ticketTool},
    })
}
```

--------------------------------

### beforeAgentCallback

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/SecurityPlugin

Callback executed before an agent's primary logic is invoked, allowing logging, setup, or short-circuiting agent execution.

```APIDOC
## METHOD beforeAgentCallback

### Description
Callback executed before an agent's primary logic is invoked.
This callback can be used for logging, setup, or to short-circuit the agent's execution by returning a value.

### Method
FUNCTION

### Endpoint
beforeAgentCallback(agent: { agent: BaseAgent; callbackContext: CallbackContext }): Promise<Content | undefined>

### Parameters
#### Path Parameters
N/A

#### Query Parameters
N/A

#### Request Body
- **agent** (object) - Required - The agent that is about to run.
  - **agent** (BaseAgent) - The agent instance.
  - **callbackContext** (CallbackContext) - The context for the callback.

### Request Example
```json
{
  "agent": {
    "agent": "BaseAgent instance",
    "callbackContext": "CallbackContext instance"
  }
}
```

### Response
#### Success Response (Promise<Content | undefined>)
- **Content** (object) - Optional - If returned, it will bypass the agent's callbacks and its execution, and return this value directly.
- **undefined** (null) - If returned, allows the agent to proceed normally.

#### Response Example
```json
{
  "shortCircuitContent": {
    "type": "text",
    "value": "Agent short-circuited result"
  }
}
```
```

--------------------------------

### List User Sessions GET Endpoint

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

HTTP GET endpoint that returns all non-evaluation sessions for a specified application and user. Useful for retrieving session history while excluding test/evaluation sessions.

```Java
@GetMapping("/apps/{appName}/users/{userId}/sessions")
public List<Session> listSessions(@PathVariable String appName, @PathVariable String userId)
```

--------------------------------

### Execute ADK Agent via Java CLI using Maven

Source: https://google.github.io/adk-docs/get-started/java

This Maven command compiles and runs the AgentCliRunner class, launching your ADK agent in an interactive command-line mode. It's crucial to ensure that environment variables, such as the GOOGLE_API_KEY, are properly loaded before executing this command for successful operation.

```shell
mvn compile exec:java -Dexec.mainClass="com.example.agent.AgentCliRunner"
```

--------------------------------

### Run LLM Agent Workflow and Process Events in Go

Source: https://google.github.io/adk-docs/agents/custom-agents

This Go snippet demonstrates how to initialize a session service and create a session with an initial state. It then sets up a `runner` with the `storyFlowAgent` and executes the workflow using `r.Run` with a user-defined input. The code iterates through the received events, accumulates the final response from the agent, and includes error handling for session, runner creation, and event processing during execution.

```go
sessionService := session.InMemoryService()
initialState := map[string]any{
    "topic": "a brave kitten exploring a haunted house",
}
sessionInstance, err := sessionService.Create(ctx, &session.CreateRequest{
    AppName: appName,
    UserID:  userID,
    State:   initialState,
})
if err != nil {
    log.Fatalf("Failed to create session: %v", err)
}

userTopic := "a lonely robot finding a friend in a junkyard"

r, err := runner.New(runner.Config{
    AppName:        appName,
    Agent:          storyFlowAgent,
    SessionService: sessionService,
})
if err != nil {
    log.Fatalf("Failed to create runner: %v", err)
}

input := genai.NewContentFromText("Generate a story about: "+userTopic, genai.RoleUser)
events := r.Run(ctx, userID, sessionInstance.Session.ID(), input, agent.RunConfig{
    StreamingMode: agent.StreamingModeSSE,
})

var finalResponse string
for event, err := range events {
    if err != nil {
        log.Fatalf("An error occurred during agent execution: %v", err)
    }

    for _, part := range event.Content.Parts {
        // Accumulate text from all parts of the final response.
        finalResponse += part.Text
    }
}

fmt.Println("\n--- Agent Interaction Result ---")
fmt.Println("Agent Final Response: " + finalResponse)
```

--------------------------------

### Setup Session Service and Runner for Agent Execution

Source: https://google.github.io/adk-docs/tools/google-cloud/bigquery

Initializes an in-memory session service and creates a runner for agent execution. Manages user sessions and application context for agent interactions.

```Python
import asyncio
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService

APP_NAME = "bigquery_app"
USER_ID = "user1234"
SESSION_ID = "1234"

session_service = InMemorySessionService()
session = asyncio.run(
    session_service.create_session(
        app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID
    )
)
runner = Runner(
    agent=bigquery_agent, app_name=APP_NAME, session_service=session_service
)
```

--------------------------------

### Define ADK Agent with Gemini Model in Python

Source: https://google.github.io/adk-docs/a2a/quickstart-exposing

Creates a basic ADK agent with Gemini 2.0 Flash model. This demonstrates the foundational agent definition before A2A exposure. The agent serves as the base for remote agent exposure.

```python
root_agent = Agent(
    model='gemini-2.0-flash',
    name='hello_world_agent',
    <...your agent code...>
)
```

--------------------------------

### Initialize Agent with Before-Tool Callbacks in Go

Source: https://google.github.io/adk-docs/callbacks/types-of-callbacks

Demonstrates creating a Gemini model, registering the getCapitalCity tool as a FunctionTool, and configuring an LlmAgent with BeforeToolCallbacks. Sets up a runner with session management and executes two scenarios: argument modification and tool blocking.

```go
func runBeforeToolExample() {
    ctx := context.Background()
    geminiModel, err := gemini.NewModel(ctx, modelName, &genai.ClientConfig{})
    if err != nil {
        log.Fatalf("FATAL: Failed to create model: %v", err)
    }
    capitalTool, err := functiontool.New(functiontool.Config{
        Name:        "getCapitalCity",
        Description: "Retrieves the capital city of a given country.",
    }, getCapitalCity)
    if err != nil {
        log.Fatalf("FATAL: Failed to create function tool: %v", err)
    }

    llmCfg := llmagent.Config{
        Name:                "AgentWithBeforeToolCallback",
        Model:               geminiModel,
        Tools:               []tool.Tool{capitalTool},
        BeforeToolCallbacks: []llmagent.BeforeToolCallback{onBeforeTool},
        Instruction:         "You are an agent that can find capital cities. Use the getCapitalCity tool.",
    }
    testAgent, err := llmagent.New(llmCfg)
    if err != nil {
        log.Fatalf("FATAL: Failed to create agent: %v", err)
    }
    sessionService := session.InMemoryService()
    r, err := runner.New(runner.Config{AppName: appName, Agent: testAgent, SessionService: sessionService})
    if err != nil {
        log.Fatalf("FATAL: Failed to create runner: %v", err)
    }

    log.Println("--- SCENARIO 1: Args should be modified ---")
    runScenario(ctx, r, sessionService, appName, "session_tool_modify", nil, "What is the capital of Canada?")

    log.Println("--- SCENARIO 2: Tool call should be blocked ---")
    runScenario(ctx, r, sessionService, appName, "session_tool_block", nil, "capital of BLOCK")
}
```

--------------------------------

### Set Gemini API Key Environment Variable for ADK (Linux/Windows)

Source: https://google.github.io/adk-docs/get-started/java

These commands configure the GOOGLE_API_KEY environment variable required by the Gemini API for your ADK project. They demonstrate how to write the API key into project-specific .env (Linux/MacOS) or env.bat (Windows) files for proper environment variable loading.

```shell
echo 'export GOOGLE_API_KEY="YOUR_API_KEY"' > .env
```

```batch
echo 'set GOOGLE_API_KEY="YOUR_API_KEY"' > env.bat
```

--------------------------------

### GET /artifacts/versions

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/artifacts/BaseArtifactService

Lists all available version numbers (revision IDs) for a specific artifact.

```APIDOC
## GET /artifacts/{appName}/{userId}/{sessionId}/{filename}/versions

### Description
Lists all the versions (as revision IDs) of an artifact.

### Method
GET

### Endpoint
/artifacts/{appName}/{userId}/{sessionId}/{filename}/versions

### Parameters
#### Path Parameters
- **appName** (string) - Required - The application name.
- **userId** (string) - Required - The user ID.
- **sessionId** (string) - Required - The session ID.
- **filename** (string) - Required - The artifact filename.

### Request Example
(No request body for GET)

### Response
#### Success Response (200)
- **versions** (array of integer) - A list of integer version numbers.

#### Response Example
{
  "versions": [
    1,
    2,
    3
  ]
}
```

--------------------------------

### Create and Configure MCP Server with Tool Handlers

Source: https://google.github.io/adk-docs/tools-custom/mcp-tools

Creates an MCP server instance with tool call handlers and tool listing capabilities. The server uses async functions to handle incoming tool calls and list available tools with their input schemas. This forms the core server logic that can be deployed to Cloud Run or Kubernetes.

```python
def create_mcp_server():
    """Create and configure the MCP server."""
    app = Server("adk-mcp-streamable-server")

    @app.call_tool()
    async def call_tool(name: str, arguments: dict[str, Any]) -> list[types.ContentBlock]:
        """Handle tool calls from MCP clients."""
        if name == "example_tool":
            result = arguments.get("input", "No input provided")
            return [
                types.TextContent(
                    type="text",
                    text=f"Processed: {result}"
                )
            ]
        else:
            raise ValueError(f"Unknown tool: {name}")

    @app.list_tools()
    async def list_tools() -> list[types.Tool]:
        """List available tools."""
        return [
            types.Tool(
                name="example_tool",
                description="Example tool for demonstration",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "input": {
                            "type": "string",
                            "description": "Input text to process"
                        }
                    },
                    "required": ["input"]
                }
            )
        ]

    return app
```

--------------------------------

### GET /plugin-manager/plugin/{pluginName}

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/PluginManager

Retrieves a previously registered plugin by its unique name. Returns the plugin instance if found, otherwise `undefined`.

```APIDOC
## GET /plugin-manager/plugin/{pluginName}

### Description
Retrieves a registered plugin by its name. If the plugin is not found, it returns `undefined`.

### Method
GET

### Endpoint
/plugin-manager/plugin/{pluginName}

### Parameters
#### Path Parameters
- **pluginName** (string) - Required - The name of the plugin to retrieve.

### Request Example
(No request body required for GET requests with path parameters)

### Response
#### Success Response (200)
- **BasePlugin** (object) - The plugin instance if found.
- **undefined** (null) - If no plugin with the given name is registered.

#### Response Example
```json
{
  "name": "MyPlugin",
  "version": "1.0.0",
  "options": {}
}
```
Or if not found:
```json
null
```
```

--------------------------------

### Retrieve Specific Session GET Endpoint

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

HTTP GET endpoint that fetches a specific Session object by application name, user ID, and session ID. Throws ResponseStatusException if the session is not found.

```Java
@GetMapping("/apps/{appName}/users/{userId}/sessions/{sessionId}")
public Session getSession(@PathVariable String appName, @PathVariable String userId, @PathVariable String sessionId)
```

--------------------------------

### Configure LLM Agent with Mixed Tools and Toolsets in TypeScript

Source: https://google.github.io/adk-docs/tools-custom

Instantiates an LlmAgent that combines individual FunctionTool (greetTool) and custom toolsets (mathToolset). Configures agent name, instruction prompt, tools array, and model selection. The instruction guides the agent on when to use each tool based on user requests.

```typescript
const mathToolset = new SimpleMathToolset("calculator_");
const greetTool = new FunctionTool({
  name: "greet_user",
  description: "Greets the user.",
  parameters: z.object({ name: z.string() }),
  execute: greetUser,
});

const instruction =
  `You are a calculator and a greeter.
    If the user asks for a math operation, use the calculator tools.
    If the user asks for a greeting, use the greet_user tool.
    The result of the last math operation is stored in the 'last_math_result' state variable.`;

const calculatorAgent = new LlmAgent({
  name: "calculator_agent",
  instruction: instruction,
  tools: [greetTool, mathToolset],
  model: "gemini-2.5-flash",
});
```

--------------------------------

### Create and Examine Session Properties - Multi-Language

Source: https://google.github.io/adk-docs/sessions/session

Creates an in-memory session with initial state and prints all accessible properties including ID, app name, user ID, state, and events. Demonstrates session creation, property access, and cleanup across Python, TypeScript, Go, and Java. The state parameter allows initialization with custom key-value pairs, while events are initially empty.

```python
from google.adk.sessions import InMemorySessionService, Session

# Create a simple session to examine its properties
temp_service = InMemorySessionService()
example_session = await temp_service.create_session(
    app_name="my_app",
    user_id="example_user",
    state={"initial_key": "initial_value"} # State can be initialized
)

print(f"--- Examining Session Properties ---")
print(f"ID (`id`):                {example_session.id}")
print(f"Application Name (`app_name`): {example_session.app_name}")
print(f"User ID (`user_id`):         {example_session.user_id}")
print(f"State (`state`):           {example_session.state}") # Note: Only shows initial state here
print(f"Events (`events`):         {example_session.events}") # Initially empty
print(f"Last Update (`last_update_time`): {example_session.last_update_time:.2f}")
print(f"---------------------------------")

# Clean up (optional for this example)
temp_service = await temp_service.delete_session(app_name=example_session.app_name,
                            user_id=example_session.user_id, session_id=example_session.id)
print("The final status of temp_service - ", temp_service)
```

```typescript
import { InMemorySessionService } from "@google/adk";

// Create a simple session to examine its properties
const tempService = new InMemorySessionService();
const exampleSession = await tempService.createSession({
    appName: "my_app",
    userId: "example_user",
    state: {"initial_key": "initial_value"} // State can be initialized
});

console.log("--- Examining Session Properties ---");
console.log(`ID ('id'):                ${exampleSession.id}`);
console.log(`Application Name ('appName'): ${exampleSession.appName}`);
console.log(`User ID ('userId'):         ${exampleSession.userId}`);
console.log(`State ('state'):           ${JSON.stringify(exampleSession.state)}`); // Note: Only shows initial state here
console.log(`Events ('events'):         ${JSON.stringify(exampleSession.events)}`); // Initially empty
console.log(`Last Update ('lastUpdateTime'): ${exampleSession.lastUpdateTime}`);
console.log("---------------------------------");

// Clean up (optional for this example)
const finalStatus = await tempService.deleteSession({
    appName: exampleSession.appName,
    userId: exampleSession.userId,
    sessionId: exampleSession.id
});
console.log("The final status of temp_service - ", finalStatus);
```

```go
appName := "my_go_app"
userID := "example_go_user"
initialState := map[string]any{"initial_key": "initial_value"}

// Create a session to examine its properties.
createResp, err := inMemoryService.Create(ctx, &session.CreateRequest{
 AppName: appName,
 UserID:  userID,
 State:   initialState,
})
if err != nil {
 log.Fatalf("Failed to create session: %v", err)
}
exampleSession := createResp.Session

fmt.Println("\n--- Examining Session Properties ---")
fmt.Printf("ID (`ID()`): %s\n", exampleSession.ID())
fmt.Printf("Application Name (`AppName()`): %s\n", exampleSession.AppName())
// To access state, you call Get().
val, _ := exampleSession.State().Get("initial_key")
fmt.Printf("State (`State().Get()`):    initial_key = %v\n", val)

// Events are initially empty.
fmt.Printf("Events (`Events().Len()`):  %d\n", exampleSession.Events().Len())
fmt.Printf("Last Update (`LastUpdateTime()`): %s\n", exampleSession.LastUpdateTime().Format("2006-01-02 15:04:05"))
fmt.Println("---------------------------------")

// Clean up the session.
err = inMemoryService.Delete(ctx, &session.DeleteRequest{
 AppName:   exampleSession.AppName(),
 UserID:    exampleSession.UserID(),
 SessionID: exampleSession.ID(),
})
if err != nil {
 log.Fatalf("Failed to delete session: %v", err)
}
fmt.Println("Session deleted successfully.")
```

```java
import com.google.adk.sessions.InMemorySessionService;
import com.google.adk.sessions.Session;
import java.util.concurrent.ConcurrentMap;
import java.util.concurrent.ConcurrentHashMap;

String sessionId = "123";
String appName = "example-app"; // Example app name
String userId = "example-user"; // Example user id
ConcurrentMap<String, Object> initialState = new ConcurrentHashMap<>(Map.of("newKey", "newValue"));
InMemorySessionService exampleSessionService = new InMemorySessionService();

// Create Session
Session exampleSession = exampleSessionService.createSession(
    appName, userId, initialState, Optional.of(sessionId)).blockingGet();
System.out.println("Session created successfully.");

System.out.println("--- Examining Session Properties ---");
System.out.printf("ID (`id`): %s%n", exampleSession.id());
System.out.printf("Application Name (`appName`): %s%n", exampleSession.appName());
System.out.printf("User ID (`userId`): %s%n", exampleSession.userId());
System.out.printf("State (`state`): %s%n", exampleSession.state());
System.out.println("------------------------------------");
```

--------------------------------

### GET /get?petId={petId} - Get pet by ID

Source: https://google.github.io/adk-docs/tools-custom/openapi-tools

Retrieves information about a specific pet by its ID. This endpoint uses httpbin's /get endpoint with the pet ID passed as a query parameter for demonstration purposes.

```APIDOC
## GET /get?petId={petId}

### Description
Simulates returning information for a specific pet by ID. Uses httpbin's /get endpoint to echo back the pet ID query parameter.

### Method
GET

### Endpoint
/get?petId={petId}

### Parameters
#### Query Parameters
- **petId** (integer, int64) - Required - The unique identifier of the pet to retrieve

### Request Example
```
GET /get?petId=123
```

### Response
#### Success Response (200)
- **type** (object) - Information about the pet echoed as query parameters

#### Response Example
```json
{
  "args": {
    "petId": "123"
  },
  "headers": {},
  "origin": "0.0.0.0",
  "url": "https://httpbin.org/get?petId=123"
}
```

#### Error Response (404)
- **description** - Pet not found (simulated)
```

--------------------------------

### Full Google ADK Agent Example with Monocle Tracing

Source: https://google.github.io/adk-docs/observability/monocle

This comprehensive Python example demonstrates how to integrate Monocle with a Google ADK agent. It sets up Monocle telemetry, defines a tool and an agent, and runs an agent interaction, with all underlying ADK calls automatically traced by Monocle without explicit instrumentation.

```python
from monocle_apptrace import setup_monocle_telemetry
from google.adk.agents import Agent
from google.adk.runners import InMemoryRunner
from google.genai import types

# Initialize Monocle telemetry - must be called before using ADK
setup_monocle_telemetry(workflow_name="weather_app")

# Define a tool function
def get_weather(city: str) -> dict:
    """Retrieves the current weather report for a specified city.

    Args:
        city (str): The name of the city for which to retrieve the weather report.

    Returns:
        dict: status and result or error msg.
    """
    if city.lower() == "new york":
        return {
            "status": "success",
            "report": (
                "The weather in New York is sunny with a temperature of 25 degrees"
                " Celsius (77 degrees Fahrenheit)."
            ),
        }
    else:
        return {
            "status": "error",
            "error_message": f"Weather information for '{city}' is not available.",
        }

# Create an agent with tools
agent = Agent(
    name="weather_agent",
    model="gemini-2.0-flash-exp",
    description="Agent to answer questions using weather tools.",
    instruction="You must use the available tools to find an answer.",
    tools=[get_weather]
)

app_name = "weather_app"
user_id = "test_user"
session_id = "test_session"
runner = InMemoryRunner(agent=agent, app_name=app_name)
session_service = runner.session_service

await session_service.create_session(
    app_name=app_name,
    user_id=user_id,
    session_id=session_id
)

# Run the agent (all interactions will be automatically traced)
async for event in runner.run_async(
    user_id=user_id,
    session_id=session_id,
    new_message=types.Content(role="user", parts=[
        types.Part(text="What is the weather in New York?")]
    )
):
    if event.is_final_response():
        print(event.content.parts[0].text.strip())
```

--------------------------------

### Initialize LlmAgent with Instructions and Tools in TypeScript

Source: https://google.github.io/adk-docs/tools-custom

Creates an LlmAgent instance configured with specific instructions for a weather sentiment workflow, integrating the weather and sentiment analysis tools. Uses the gemini-2.5-flash model for natural language understanding and orchestration of tool calls.

```typescript
const instruction = `
    You are a helpful assistant that first checks the weather and then analyzes
    its sentiment.

    Follow these steps:
    1. Use the 'get_weather_report' tool to get the weather for the requested
       city.
    2. If the 'get_weather_report' tool returns an error, inform the user about
       the error and stop.
    3. If the weather report is available, use the 'analyze_sentiment' tool to
       determine the sentiment of the weather report.
    4. Finally, provide a summary to the user, including the weather report and
       its sentiment.
    `;

const agent = new LlmAgent({
    name: "weather_sentiment_agent",
    instruction: instruction,
    tools: [weatherTool, sentimentTool],
    model: "gemini-2.5-flash"
});
```

--------------------------------

### CLI Command: adk api_server

Source: https://google.github.io/adk-docs/api-reference/cli/cli

Starts a FastAPI server for agents, allowing configuration of host, port, logging, and various service URIs.

```APIDOC
## CLI Command: adk api_server

### Description
Starts a FastAPI server for agents. The AGENTS_DIR specifies the location of agent definitions.

### Method
CLI Command

### Endpoint
adk api_server [OPTIONS] [AGENTS_DIR]

### Parameters
#### Path Parameters
- **AGENTS_DIR** (string) - Optional - The directory of agents, where each sub-directory is a single agent, containing at least __init__.py and agent.py files.

#### Query Parameters
- **--host** (string) - Optional - The binding host of the server. Default: `'127.0.0.1'`.
- **--port** (integer) - Optional - The port of the server.
- **--allow_origins** (string) - Optional - Any additional origins to allow for CORS.
- **-v, --verbose** (boolean) - Optional - Enable verbose (DEBUG) logging. Shortcut for --log_level DEBUG. Default: `False`.
- **--log_level** (string) - Optional - Set the logging level. Options: DEBUG | INFO | WARNING | ERROR | CRITICAL.
- **--trace_to_cloud** (boolean) - Optional - Whether to enable cloud trace for telemetry. Default: `False`.
- **--otel_to_cloud** (boolean) - Optional - EXPERIMENTAL Whether to write OTel data to Google Cloud Observability services - Cloud Trace and Cloud Logging. Default: `False`.
- **--reload, --no-reload** (boolean) - Optional - Whether to enable auto reload for server. Not supported for Cloud Run.
- **--a2a** (boolean) - Optional - Whether to enable A2A endpoint. Default: `False`.
- **--reload_agents** (boolean) - Optional - Whether to enable live reload for agents changes. Default: `False`.
- **--eval_storage_uri** (string) - Optional - The evals storage URI to store agent evals, supported URIs: gs://<bucket name>.
- **--extra_plugins** (string) - Optional - Comma-separated list of extra plugin classes or instances to enable (e.g., my.module.MyPluginClass or my.module.my_plugin_instance).
- **--url_prefix** (string) - Optional - URL path prefix when the application is mounted behind a reverse proxy or API gateway (e.g., ‘/api/v1’, ‘/adk’). Must start with ‘/’ if provided.
- **--session_service_uri** (string) - Optional - The URI of the session service. Supports 'agentengine://', 'sqlite://', 'postgresql://'.
- **--artifact_service_uri** (string) - Optional - The URI of the artifact service, supported URIs: gs://<bucket name> for GCS artifact service.
- **--memory_service_uri** (string) - Optional - The URI of the memory service. Supports 'rag://', 'agentengine://'.
- **--session_db_url** (string) - Deprecated - Use --session_service_uri instead.
- **--artifact_storage_uri** (string) - Deprecated - Use --artifact_service_uri instead.

### Request Example
{
  "example": "adk api_server --session_service_uri=agentengine://my-engine --port=8080 path/to/agents_dir\n"
}

### Response
#### Success Response (CLI Output)
- **status** (string) - Indicates the success or failure of the server startup.
- **message** (string) - A descriptive message about the server status.

#### Response Example
{
  "status": "success",
  "message": "ADK API server started successfully. Listening on 127.0.0.1:8080"
}
```

--------------------------------

### Access auto-generated agent card JSON

Source: https://google.github.io/adk-docs/a2a/quickstart-exposing-go

Verify that the remote A2A agent is running and properly exposed by accessing the auto-generated agent card endpoint. The A2A launcher dynamically generates this card which contains the agent's metadata and capabilities.

```url
http://localhost:8001/.well-known/agent-card.json
```

--------------------------------

### Configure LlmAgent with ApigeeLlm in Java

Source: https://google.github.io/adk-docs/agents/models

This Java example illustrates how to set up an `LlmAgent` to route LLM requests through an Apigee proxy. It involves building an `ApigeeLlm` instance with the model name, proxy URL, and custom headers, then passing it to the `LlmAgent` builder. This ensures that Apigee policies like security, rate limiting, and logging are applied before forwarding requests to the AI model.

```java
import com.google.adk.agents.LlmAgent;
import com.google.adk.models.ApigeeLlm;
import com.google.common.collect.ImmutableMap;

ApigeeLlm apigeeLlm =
        ApigeeLlm.builder()
            .modelName("apigee/gemini-2.5-flash") // Specify the Apigee route to your model. For more info, check out the ApigeeLlm documentation
            .proxyUrl(APIGEE_PROXY_URL) //The proxy URL of your deployed Apigee proxy including the base path
            .customHeaders(ImmutableMap.of("foo", "bar")) //Pass necessary authentication/authorization headers (like an API key)
            .build();
LlmAgent agent =
    LlmAgent.builder()
        .model(apigeeLlm)
        .name("my_governed_agent")
        .description("my_governed_agent")
        .instruction("You are a helpful assistant powered by Gemini and governed by Apigee.")
        // tools will be added next
        .build();
```

--------------------------------

### Method: name

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/agents/BaseAgent

Gets the agent's unique name.

```APIDOC
## Method: name

### Description
Gets the agent's unique name.

### Method
`public final String name()`

### Endpoint
None (Instance method)

### Parameters
None

### Request Example
None

### Response
#### Success Response (200)
* **String** - The unique name of the agent.

#### Response Example
```json
{
  "name": "MyAgent"
}
```
```

--------------------------------

### Context Window Compression Decision Guide

Source: https://google.github.io/adk-docs/streaming/dev-guide/part4

Decision matrix and best practices for determining when to enable or disable context window compression based on session characteristics, use case requirements, and trade-offs between session duration, context quality, latency, and memory usage.

```APIDOC
## Context Window Compression Decision Framework

### Compression Trade-offs Analysis

| Aspect | With Compression | Without Compression | Best For |
|--------|------------------|---------------------|----------|
| **Session Duration** | Unlimited | 15 min (audio), 2 min (video) Gemini, 10 min Vertex | Compression: Long sessions; No compression: Short sessions |
| **Context Quality** | Older context summarized | Full verbatim history | Compression: General conversation; No compression: Precision-critical |
| **Latency** | Compression overhead | No overhead | Compression: Async scenarios; No compression: Real-time |
| **Memory Usage** | Bounded | Grows with session | Compression: Long sessions; No compression: Short sessions |
| **Implementation** | Configure thresholds | No configuration | Compression: Production; No compression: Prototypes |

### Enable Compression When ✅
- Sessions need to exceed platform duration limits (15/2/10 minutes)
- Extended conversations may hit token limits (128k for 2.5-flash)
- Customer support sessions that can last hours
- Educational tutoring with long interactions
- Production applications with unpredictable session length

### Disable Compression When ❌
- All sessions complete within duration limits
- Precision recall of early conversation is critical
- Development/testing phase (full history aids debugging)
- Quality degradation from summarization is unacceptable
- Real-time applications where compression overhead is problematic

### Best Practice
Enable compression only when you need sessions longer than platform duration limits OR when conversations may exceed context window token limits.

### Common Use Cases

**RECOMMENDED FOR COMPRESSION:**
1. Customer support sessions lasting hours
2. Educational tutoring interactions
3. Extended technical consultations
4. Long-form content generation
5. Multi-turn complex problem solving

**NOT RECOMMENDED FOR COMPRESSION:**
1. Short Q&A sessions
2. Precision-critical applications (legal, medical)
3. Development and testing environments
4. Real-time interactive applications
5. Conversations requiring verbatim history
```

--------------------------------

### Initialize Parallel Research Agents in Java

Source: https://google.github.io/adk-docs/agents/workflow-agents/parallel-agents

Sets up three specialized LLM-based researcher agents (Renewable Energy, Electric Vehicles, and Carbon Capture) that execute concurrently. Each agent uses the Gemini model with specific instructions and the Google Search tool to research its domain, storing results in state using unique output keys.

```java
LlmAgent researcherAgent1 = LlmAgent.builder()
    .name("RenewableEnergyResearcher")
    .model(GEMINI_MODEL)
    .instruction("""You are an AI Research Assistant specializing in energy.
    Research the latest advancements in 'renewable energy sources'.
    Use the Google Search tool provided.
    Summarize your key findings concisely (1-2 sentences).
    Output *only* the summary.""")
    .description("Researches renewable energy sources.")
    .tools(googleSearchTool)
    .outputKey("renewable_energy_result")
    .build();

LlmAgent researcherAgent2 = LlmAgent.builder()
    .name("EVResearcher")
    .model(GEMINI_MODEL)
    .instruction("""You are an AI Research Assistant specializing in transportation.
    Research the latest developments in 'electric vehicle technology'.
    Use the Google Search tool provided.
    Summarize your key findings concisely (1-2 sentences).
    Output *only* the summary.""")
    .description("Researches electric vehicle technology.")
    .tools(googleSearchTool)
    .outputKey("ev_technology_result")
    .build();

LlmAgent researcherAgent3 = LlmAgent.builder()
    .name("CarbonCaptureResearcher")
    .model(GEMINI_MODEL)
    .instruction("""You are an AI Research Assistant specializing in climate solutions.
    Research the current state of 'carbon capture methods'.
    Use the Google Search tool provided.
    Summarize your key findings concisely (1-2 sentences).
    Output *only* the summary.""")
    .description("Researches carbon capture methods.")
    .tools(googleSearchTool)
    .outputKey("carbon_capture_result")
    .build();
```

--------------------------------

### Implement Document Analysis Tool with ADK (TypeScript & Go)

Source: https://google.github.io/adk-docs/tools-custom

These code examples illustrate how to build an ADK tool that processes documents. The tool leverages `ToolContext` to load existing artifacts, query the agent's memory for relevant information, perform a conceptual analysis, and save the analysis output as a new artifact. Both TypeScript and Go implementations are provided.

```typescript
import { Part } from "@google/genai";
import { ToolContext } from "@google/adk";

// Analyzes a document using context from memory.
export async function processDocument(
  params: { documentName: string; analysisQuery: string },
  toolContext?: ToolContext
): Promise<Record<string, any>> {
  if (!toolContext) {
    throw new Error("ToolContext is required for this tool.");
  }

  // 1. List all available artifacts
  const artifacts = await toolContext.listArtifacts();
  console.log(`Listing all available artifacts: ${artifacts}`);

  // 2. Load an artifact
  console.log(`Tool: Attempting to load artifact: ${params.documentName}`);
  const documentPart = await toolContext.loadArtifact(params.documentName);
  if (!documentPart) {
    console.log(`Tool: Document '${params.documentName}' not found.`);
    return {
      status: "error",
      message: `Document '${params.documentName}' not found.` 
    };
  }

  const documentText = documentPart.text ?? "";
  console.log(
    `Tool: Loaded document '${params.documentName}' (${documentText.length} chars).`
  );

  // 3. Search memory for related context
  console.log(`Tool: Searching memory for context related to '${params.analysisQuery}'`);
  const memory_results = await toolContext.searchMemory(params.analysisQuery);
  console.log(`Tool: Found ${memory_results.memories.length} relevant memories.`);
  const context_from_memory = memory_results.memories
    .map((m) => m.content.parts[0].text)
    .join("\n");

  // 4. Perform analysis (placeholder)
  const analysisResult =
    `Analysis of '${params.documentName}' regarding '${params.analysisQuery}':\n` +
    `Context from Memory:\n${context_from_memory}\n` +
    `[Placeholder Analysis Result]`;
  console.log("Tool: Performed analysis.");

  // 5. Save the analysis result as a new artifact
  const analysisPart: Part = { text: analysisResult };
  const newArtifactName = `analysis_${params.documentName}`;
  await toolContext.saveArtifact(newArtifactName, analysisPart);
  console.log(`Tool: Saved analysis result to '${newArtifactName}'.`);

  return {
    status: "success",
    analysis_artifact: newArtifactName,
  };
}
```

```go
// Copyright 2025 Google LLC
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//     http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.

package main

import (
    "fmt"

    "google.golang.org/adk/tool"
    "google.golang.org/genai"
)

type processDocumentArgs struct {
    DocumentName  string `json:"document_name" jsonschema:"The name of the document to be processed."`
    AnalysisQuery string `json:"analysis_query" jsonschema:"The query for the analysis."`
}

type processDocumentResult struct {
    Status           string `json:"status"`
    AnalysisArtifact string `json:"analysis_artifact,omitempty"`
    Version          int64  `json:"version,omitempty"`
    Message          string `json:"message,omitempty"`
}

func processDocument(ctx tool.Context, args processDocumentArgs) (*processDocumentResult, error) {
    fmt.Printf("Tool: Attempting to load artifact: %s\n", args.DocumentName)

    // List all artifacts
    listResponse, err := ctx.Artifacts().List(ctx)
    if err != nil {
        return nil, fmt.Errorf("failed to list artifacts")
    }

    fmt.Println("Tool: Available artifacts:")
    for _, file := range listResponse.FileNames {
        fmt.Printf(" - %s\n", file)
    }

    documentPart, err := ctx.Artifacts().Load(ctx, args.DocumentName)
    if err != nil {
        return nil, fmt.Errorf("document '%s' not found", args.DocumentName)
    }

    fmt.Printf("Tool: Loaded document '%s' of size %d bytes.\n", args.DocumentName, len(documentPart.Part.InlineData.Data))

    // 3. Search memory for related context
    fmt.Printf("Tool: Searching memory for context related to: '%s'\n", args.AnalysisQuery)
    memoryResp, err := ctx.SearchMemory(ctx, args.AnalysisQuery)
    if err != nil {
        fmt.Printf("Tool: Error searching memory: %v\n", err)
    }
    memoryResultCount := 0
    if memoryResp != nil {
        memoryResultCount = len(memoryResp.Memories)
    }
    fmt.Printf("Tool: Found %d memory results.\n", memoryResultCount)

    analysisResult := fmt.Sprintf("Analysis of '%s' regarding '%s' using memory context: [Placeholder Analysis Result]", args.DocumentName, args.AnalysisQuery)
    fmt.Println("Tool: Performed analysis.")

    analysisPart := genai.NewPartFromText(analysisResult)

```

--------------------------------

### Get Session

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/sessions/InMemorySessionService

Retrieves a specific session, with an option to filter events.

```APIDOC
## GET /sessions/get

### Description
Retrieves a specific session, optionally filtering the events included.

### Method
GET

### Endpoint
/sessions/get

### Parameters
#### Query Parameters
- **appName** (String) - Required - The name of the application.
- **userId** (String) - Required - The ID of the user.
- **sessionId** (String) - Required - The ID of the session to retrieve.
- **configOpt** (Optional<GetSessionConfig>) - Optional - Configuration options for retrieving the session, potentially filtering events.
```

--------------------------------

### Create AG-UI App with ADK

Source: https://google.github.io/adk-docs/tools/third-party/ag-ui

This command initializes a new AG-UI application with ADK support, setting up the basic structure for an agent-backed web client.

```bash
npx create-ag-ui-app@latest --adk

```

--------------------------------

### Launch ADK Web Development UI

Source: https://google.github.io/adk-docs/get-started/streaming/quickstart-streaming

Command to start the ADK development UI, `adk web`, which allows testing and debugging of the streaming agent locally. This tool is specifically designed for development purposes and should not be used in production environments.

```bash
adk web
```

--------------------------------

### Implement Empathetic Customer Service Bot with Proactivity

Source: https://google.github.io/adk-docs/streaming/dev-guide/part5

Demonstrates a complete configuration for a customer service bot using Gemini Live API with bidirectional streaming, proactive audio, and affective dialog capabilities. The example illustrates how the model can detect customer frustration, adapt response tone, and proactively offer relevant assistance based on conversation history. Note that proactive and affective behaviors are probabilistic and vary based on context.

```python
from google.genai import types
from google.adk.agents.run_config import RunConfig, StreamingMode

# Configure for empathetic customer service
run_config = RunConfig(
    response_modalities=["AUDIO"],
    streaming_mode=StreamingMode.BIDI,

    # Model can proactively offer help
    proactivity=types.ProactivityConfig(proactive_audio=True),

    # Model adapts to customer emotions
    enable_affective_dialog=True
)

# Example interaction (illustrative - actual model behavior may vary):
# Customer: "I've been waiting for my order for three weeks..."
# [Model may detect frustration in tone and adapt response]
# Model: "I'm really sorry to hear about this delay. Let me check your order
#        status right away. Can you provide your order number?"
#
# [Proactivity in action]
# Model: "I see you previously asked about shipping updates. Would you like
#        me to set up notifications for future orders?"
#
# Note: Proactive and affective behaviors are probabilistic. The model's
# emotional awareness and proactive suggestions will vary based on context,
# conversation history, and inherent model variability.
```

--------------------------------

### Set Up Python LLM Agent Session and Runner

Source: https://google.github.io/adk-docs/callbacks

This asynchronous Python function, `setup_session_and_runner`, initializes an `InMemorySessionService` and creates a session for the application. It then instantiates a `Runner` object, linking it to the `my_llm_agent` and the session service, preparing the environment for agent interactions.

```python
APP_NAME = "guardrail_app"
USER_ID = "user_1"
SESSION_ID = "session_001"

async def setup_session_and_runner():
    session_service = InMemorySessionService()
    session = await session_service.create_session(app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID)
    runner = Runner(agent=my_llm_agent, app_name=APP_NAME, session_service=session_service)
    return session, runner
```

--------------------------------

### Multi-Speaker Voice Configuration

Source: https://google.github.io/adk-docs/api-reference/agentconfig

Configuration for multi-speaker setups, defining speaker voice configurations.

```APIDOC
## POST /api/multiSpeakerVoiceConfig

### Description
Configures multi-speaker voice settings. This is mutually exclusive with the general voice_config field.

### Method
POST

### Endpoint
/api/multiSpeakerVoiceConfig

### Parameters
#### Request Body
- **speakerVoiceConfigs** (array) - Optional - An array of speaker voice configurations.
  - **speaker** (string) - Required - The name of the speaker to use, matching the prompt.
  - **voiceConfig** (object) - Optional - The configuration for the speaker's voice.

### Request Example
{
  "speakerVoiceConfigs": [
    {
      "speaker": "Alice",
      "voiceConfig": {
        "voiceName": "en-US-Wavenet-A"
      }
    },
    {
      "speaker": "Bob",
      "voiceConfig": {
        "voiceName": "en-US-Wavenet-B"
      }
    }
  ]
}

### Response
#### Success Response (200)
- **multiSpeakerVoiceConfig** (object) - The configured multi-speaker settings.

#### Response Example
{
  "multiSpeakerVoiceConfig": {
    "speakerVoiceConfigs": [
      {
        "speaker": "Alice",
        "voiceConfig": {
          "voiceName": "en-US-Wavenet-A"
        }
      }
    ]
  }
}
```

--------------------------------

### Go: Simulate Agent Interaction with Stock Price Prompts

Source: https://google.github.io/adk-docs/tools/function-tools

This Go snippet illustrates the interactive simulation of an agent, likely a stock price agent, by feeding it a series of predefined prompts. It demonstrates how to call the agent with different inputs and prints its responses, handling potential errors during agent creation.

```go
        panic(err)
    }

    fmt.Println("Agent created:", agent.Name())

    prompts := []string{
        "stock price of GOOG",
        "What's the price of MSFT?",
        "Can you find the stock price for an unknown company XYZ?",
    }

    // Simulate running the agent with different prompts
    for _, prompt := range prompts {
        fmt.Printf("\nPrompt: %s\nResponse: ", prompt)
        callAgent(context.Background(), agent, prompt)
        fmt.Println("\n---")
    }
}
```

--------------------------------

### GET model()

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/models/BaseLlm

Retrieves the name of the LLM model configured for this instance. Returns a string identifier representing the model being used.

```APIDOC
## GET model()

### Description
Returns the name of the LLM model currently configured in this BaseLlm instance.

### Method
GET

### Signature
```
public String model()
```

### Parameters
None

### Response
#### Success Response (200)
- **model** (String) - The name/identifier of the LLM model

### Response Example
```
"claude-3-sonnet"
```

### Usage Example
```java
BaseLlm llm = new Claude("claude-3-sonnet");
String modelName = llm.model();
// Returns: "claude-3-sonnet"
```
```

--------------------------------

### GET /artifacts

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Lists the names of all artifacts associated with a specific session.

```APIDOC
## GET /artifacts

### Description
Lists the names of all artifacts associated with a session.

### Method
GET

### Endpoint
/{appName}/users/{userId}/sessions/{sessionId}/artifacts

### Parameters
#### Path Parameters
- **appName** (string) - Required - The application name
- **userId** (string) - Required - The user identifier
- **sessionId** (string) - Required - The session ID

### Response
#### Success Response (200)
- **artifactNames** (List<String>) - Array of artifact names

#### Response Example
{
  "artifactNames": ["artifact1", "artifact2"]
}
```

--------------------------------

### Initialize Gemini Model and Create Support Agent

Source: https://google.github.io/adk-docs/tools-custom

Creates a Gemini 2.0 Flash model instance and initializes a dedicated support agent with specific instructions. Sets up the support agent to handle escalated urgent issues.

```go
ctx := context.Background()
model, err := gemini.NewModel(ctx, "gemini-2.0-flash", &genai.ClientConfig{})
if err != nil {
    log.Fatal(err)
}

supportAgent, err := llmagent.New(llmagent.Config{
    Name:        "support_agent",
    Model:       model,
    Instruction: "You are the dedicated support agent. Mentioned you are a support handler and please help the user with their urgent issue.",
})
if err != nil {
    log.Fatal(err)
}
```

--------------------------------

### METHOD getTracer

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/Telemetry

Gets the OpenTelemetry Tracer instance used by the ADK Telemetry to create and manage traces.

```APIDOC
## METHOD getTracer

### Description
Gets the tracer.

### Method
GET

### Endpoint
public static io.opentelemetry.api.trace.Tracer getTracer()

### Parameters

### Response
#### Success Response (200)
- **Tracer** (io.opentelemetry.api.trace.Tracer) - The OpenTelemetry tracer instance.
```

--------------------------------

### ToolPredicate.test() - GET Tool Predicate Evaluation

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/tools/class-use/BaseTool

Evaluates whether a given tool matches the predicate criteria based on the provided context.

```APIDOC
## GET ToolPredicate.test()

### Description
Evaluates a predicate to determine if a given tool is selected or matches criteria.

### Method Signature
```java
boolean test(
  BaseTool tool,
  Optional<ReadonlyContext> readonlyContext
)
```

### Parameters
- **tool** (BaseTool) - Required - The tool to test against the predicate
- **readonlyContext** (Optional<ReadonlyContext>) - Required - Optional context for predicate evaluation

### Return Type
- **boolean** - True if the tool matches the predicate criteria, false otherwise
```

--------------------------------

### Example LiteLLM Debug Output Showing cURL Request

Source: https://google.github.io/adk-docs/agents/models

This snippet provides an example of the debug output generated by `LiteLLM` when debugging is enabled. It shows a `curl` command that mirrors the HTTP POST request sent to the Ollama server, including the target URL, HTTP method, and the JSON payload containing the model name and chat messages. This output helps in verifying the structure and content of API requests.

```bash
curl -X POST \
http://localhost:11434/api/chat \
-d '{'model': 'mistral-small3.1', 'messages': [{'role': 'system', 'content': ...
```

--------------------------------

### Authenticate and Control Summarization with ToolContext (Python)

Source: https://google.github.io/adk-docs/callbacks/design-patterns-and-best-practices

Demonstrates how to use `ToolContext` within `before_tool_callback` and `after_tool_callback` to handle authentication by requesting credentials and to control LLM summarization by skipping it. This is crucial for managing secure tool interactions and customizing output processing.

```Python
from autogen import ToolContext

def before_tool_callback(tool_context: ToolContext, **kwargs):
    # Example: Check if authentication is needed and request credentials
    if not tool_context.get_auth_response():
        auth_config = {"type": "oauth", "scopes": ["read", "write"]}
        tool_context.request_credential(auth_config)

def after_tool_callback(tool_context: ToolContext, **kwargs):
    # Example: Skip summarization for structured JSON output
    if tool_context.tool.name == "get_structured_data":
        tool_context.actions.skip_summarization = True

```

--------------------------------

### GET /sessions

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/sessions/VertexAiSessionService

Retrieves a specific session, optionally filtering the events included.

```APIDOC
## GET /sessions

### Description
Retrieves a specific session, optionally filtering the events included.

### Method
GET

### Endpoint
`/sessions`

### Parameters
#### Query Parameters
- **appName** (String) - Required - The name of the application.
- **userId** (String) - Required - The ID of the user.
- **sessionId** (String) - Required - The ID of the session to retrieve.
- **config** (GetSessionConfig) - Optional - Configuration for retrieving the session, such as filtering events.

### Response
#### Success Response (200)
- **session** (Session) - The requested session object.

#### Response Example
```json
{
  "session": {
    "sessionId": "example-session-id",
    "appName": "example-app",
    "userId": "example-user",
    "state": {},
    "events": [
      {
        "stateDelta": {},
        "state": {}
      }
    ]
  }
}
```
```

--------------------------------

### GET /getSession

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/sessions/InMemorySessionService

Retrieves a specific session, optionally filtering the events included.

```APIDOC
## GET /getSession

### Description
Retrieves a specific session, optionally filtering the events included.

### Method
GET

### Endpoint
/getSession

### Parameters
#### Query Parameters
- **appName** (String) - Required - The name of the application.
- **userId** (String) - Required - The identifier of the user.
- **sessionId** (String) - Required - The unique identifier of the session to retrieve.
- **configOpt** (Optional<GetSessionConfig>) - Optional - Optional configuration to filter the events returned within the session (e.g., limit number of recent events, filter by timestamp). If empty, default retrieval behavior is used.

### Response
#### Success Response (200)
- **Session** (Session) - An `Optional` containing the `Session` if found, otherwise `Optional.empty()`.

#### Response Example
{
  "example": "{ \"sessionId\": \"retrieved-session-id\", \"appName\": \"exampleApp\", \"userId\": \"user123\", \"state\": { \"someKey\": \"someValue\" }, \"events\": [...] }"
}
```

--------------------------------

### Tool Implementation with InvocationContext Python

Source: https://google.github.io/adk-docs/streaming/dev-guide/part3

Comprehensive tool implementation demonstrating common InvocationContext patterns including user identity access, conversation history retrieval, session state management, artifact persistence, and invocation termination control. Shows how tool developers interact with session data, persistent storage, and context flags for sophisticated behavior implementation.

```python
def my_tool(context: InvocationContext, query: str):
    # Access user identity
    user_id = context.session.user_id

    # Check if this is the user's first message
    event_count = len(context.session.events)
    if event_count == 0:
        return "Welcome! This is your first message."

    # Access conversation history
    recent_events = context.session.events[-5:]  # Last 5 events

    # Access persistent session state
    # Session state persists across invocations (not just this streaming session)
    user_preferences = context.session.state.get('user_preferences', {})

    # Update session state (will be persisted)
    context.session.state['last_query_time'] = datetime.now().isoformat()

    # Access services for persistence
    if context.artifact_service:
        # Store large files/audio
        await context.artifact_service.save_artifact(
            app_name=context.session.app_name,
            user_id=context.session.user_id,
            session_id=context.session.id,
            filename="result.bin",
            artifact=types.Part(inline_data=types.Blob(mime_type="application/octet-stream", data=data))
        )

    # Process the query with context
    result = process_query(query, context=recent_events, preferences=user_preferences)

    # Terminate conversation in specific scenarios
    if result.get('error'):
        # Processing error - stop conversation
        context.end_invocation = True

    return result
```

--------------------------------

### Model.model() - Get Model Instance

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/models/class-use/BaseLlm

Abstract method that returns the optional BaseLlm model instance associated with a Model object.

```APIDOC
## GET Model.model()

### Description
Returns an Optional containing the BaseLlm model instance if present.

### Method
Abstract Accessor Method

### Endpoint
Model.model()

### Return Type
- **Optional<BaseLlm>** - An Optional wrapping the BaseLlm instance, or empty if not set

### Usage Example
```java
Optional<BaseLlm> model = modelInstance.model();
if (model.isPresent()) {
    BaseLlm llm = model.get();
}
```

### Notes
- Returns Optional to handle cases where model is not configured
- Part of com.google.adk.models package
```

--------------------------------

### Retrieve Session Trace Spans GET Endpoint

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

HTTP GET endpoint that fetches all trace spans for a given session ID. Returns a ResponseEntity containing a list of span data maps or an empty list if no spans exist for the session.

```Java
@GetMapping("/debug/trace/session/{sessionId}")
public org.springframework.http.ResponseEntity<Object> getSessionTrace(@PathVariable String sessionId)
```

--------------------------------

### Setup and Run Agent with Callback (Python)

Source: https://google.github.io/adk-docs/callbacks/types-of-callbacks

This Python code sets up an `LlmAgent` with the previously defined `modify_output_after_agent` callback. It then uses `InMemoryRunner` to simulate agent execution across two sessions: one with default state where the agent's output is used as-is, and another with a state that triggers the callback to modify the output. The output of each scenario is printed to demonstrate the callback's effect.

```python
from google.adk.agents import LlmAgent
from google.adk.runners import InMemoryRunner # Use InMemoryRunner
from google.genai import types # For types.Content

# Define the model - Use the specific model name requested
GEMINI_2_FLASH="gemini-2.0-flash"

# --- 1. Define the Callback Function ---
def modify_output_after_agent(callback_context: CallbackContext) -> Optional[types.Content]:
    """
    Logs exit from an agent and checks 'add_concluding_note' in session state.
    If True, returns new Content to *replace* the agent's original output.
    If False or not present, returns None, allowing the agent's original output to be used.
    """
    agent_name = callback_context.agent_name
    invocation_id = callback_context.invocation_id
    current_state = callback_context.state.to_dict()

    print(f"\n[Callback] Exiting agent: {agent_name} (Inv: {invocation_id})")
    print(f"[Callback] Current State: {current_state}")

    # Example: Check state to decide whether to modify the final output
    if current_state.get("add_concluding_note", False):
        print(f"[Callback] State condition 'add_concluding_note=True' met: Replacing agent {agent_name}'s output.")
        # Return Content to *replace* the agent's own output
        return types.Content(
            parts=[types.Part(text=f"Concluding note added by after_agent_callback, replacing original output.")],
            role="model" # Assign model role to the overriding response
        )
    else:
        print(f"[Callback] State condition not met: Using agent {agent_name}'s original output.")
        # Return None - the agent's output produced just before this callback will be used.
        return None

# --- 2. Setup Agent with Callback ---
llm_agent_with_after_cb = LlmAgent(
    name="MySimpleAgentWithAfter",
    model=GEMINI_2_FLASH,
    instruction="You are a simple agent. Just say 'Processing complete!'",
    description="An LLM agent demonstrating after_agent_callback for output modification",
    after_agent_callback=modify_output_after_agent # Assign the callback here
)

# --- 3. Setup Runner and Sessions using InMemoryRunner ---
async def main():
    app_name = "after_agent_demo"
    user_id = "test_user_after"
    session_id_normal = "session_run_normally"
    session_id_modify = "session_modify_output"

    # Use InMemoryRunner - it includes InMemorySessionService
    runner = InMemoryRunner(agent=llm_agent_with_after_cb, app_name=app_name)
    # Get the bundled session service to create sessions
    session_service = runner.session_service

    # Create session 1: Agent output will be used as is (default empty state)
    session_service.create_session(
        app_name=app_name,
        user_id=user_id,
        session_id=session_id_normal
        # No initial state means 'add_concluding_note' will be False in the callback check
    )
    # print(f"Session '{session_id_normal}' created with default state.")

    # Create session 2: Agent output will be replaced by the callback
    session_service.create_session(
        app_name=app_name,
        user_id=user_id,
        session_id=session_id_modify,
        state={"add_concluding_note": True} # Set the state flag here
    )
    # print(f"Session '{session_id_modify}' created with state={{'add_concluding_note': True}}.")


    # --- Scenario 1: Run where callback allows agent's original output ---
    print("\n" + "="*20 + f" SCENARIO 1: Running Agent on Session '{session_id_normal}' (Should Use Original Output) " + "="*20)
    async for event in runner.run_async(
        user_id=user_id,
        session_id=session_id_normal,
        new_message=types.Content(role="user", parts=[types.Part(text="Process this please.")])
    ):
        # Print final output (either from LLM or callback override)
        if event.is_final_response() and event.content:
            print(f"Final Output: [{event.author}] {event.content.parts[0].text.strip()}")
        elif event.is_error():
             print(f"Error Event: {event.error_details}")

    # --- Scenario 2: Run where callback replaces the agent's output ---
    print("\n" + "="*20 + f" SCENARIO 2: Running Agent on Session '{session_id_modify}' (Should Replace Output) " + "="*20)
    async for event in runner.run_async(
        user_id=user_id,
        session_id=session_id_modify,
        new_message=types.Content(role="user", parts=[types.Part(text="Process this and add note.")])
    ):
         # Print final output (either from LLM or callback override)
         if event.is_final_response() and event.content:
            print(f"Final Output: [{event.author}] {event.content.parts[0].text.strip()}")
         elif event.is_error():
             print(f"Error Event: {event.error_details}")

# --- 4. Execute ---
if __name__ == "__main__":
    import asyncio
    asyncio.run(main())

```

--------------------------------

### Configure Distinct Voices for Multiple Agents in Google ADK (Python)

Source: https://google.github.io/adk-docs/streaming/dev-guide/part5

This example illustrates how to assign different voices to individual agents within a multi-agent workflow. By creating separate `Gemini` instances, each with its own `speech_config`, each agent can have a unique voice personality, enhancing the naturalness and distinguishability of multi-agent conversations.

```python
from google.genai import types
from google.adk.agents import Agent
from google.adk.models.google_llm import Gemini
from google.adk.agents.run_config import RunConfig

# Customer service agent with a friendly voice
customer_service_llm = Gemini(
    model="gemini-2.5-flash-native-audio-preview-12-2025",
    speech_config=types.SpeechConfig(
        voice_config=types.VoiceConfig(
            prebuilt_voice_config=types.PrebuiltVoiceConfig(
                voice_name="Aoede"  # Friendly, warm voice
            )
        )
    )
)

customer_service_agent = Agent(
    name="customer_service",
    model=customer_service_llm,
    instruction="You are a friendly customer service representative."
)

# Technical support agent with a professional voice
technical_support_llm = Gemini(
    model="gemini-2.5-flash-native-audio-preview-12-2025",
    speech_config=types.SpeechConfig(
        voice_config=types.VoiceConfig(
            prebuilt_voice_config=types.PrebuiltVoiceConfig(
                voice_name="Charon"  # Professional, authoritative voice
            )
        )
    )
)

technical_support_agent = Agent(
    name="technical_support",
    model=technical_support_llm,
    instruction="You are a technical support specialist."
)

# Root agent that coordinates the workflow
root_agent = Agent(
    name="root_agent",
    model="gemini-2.5-flash-native-audio-preview-12-2025",
    instruction="Coordinate customer service and technical support.",
    sub_agents=[customer_service_agent, technical_support_agent]
)

# RunConfig without speech_config - each agent uses its own voice
run_config = RunConfig(
    response_modalities=["AUDIO"]
)

```

--------------------------------

### Setup In-Memory Session Service and Runner for Agent Execution

Source: https://google.github.io/adk-docs/agents/custom-agents

Initializes an InMemorySessionService to manage session state and creates a Runner instance that executes the orchestrator agent. This async function sets up the infrastructure for tracking conversation history and agent outputs across multiple interactions.

```python
async def setup_session_and_runner():
    session_service = InMemorySessionService()
    session = await session_service.create_session(app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID, state=INITIAL_STATE)
    logger.info(f"Initial session state: {session.state}")
    runner = Runner(
        agent=story_flow_agent,
        app_name=APP_NAME,
        session_service=session_service
    )
    return session_service, runner
```

--------------------------------

### Load Tools from Toolbox Server using ADK (Go)

Source: https://google.github.io/adk-docs/tools/google-cloud/mcp-toolbox-for-databases

This Go code demonstrates how to initialize a Toolbox client, load a specific toolset, or load a single tool from a running Toolbox server, and then integrate these tools into an ADK LLM agent's configuration. It requires the `mcp-toolbox-sdk-go` and `google.golang.org/adk/agent/llmagent` packages.

```go
package main

import (
    "context"
    "fmt"

    "github.com/googleapis/mcp-toolbox-sdk-go/tbadk"
    "google.golang.org/adk/agent/llmagent"
)

func main() {

  toolboxClient, err := tbadk.NewToolboxClient("https://127.0.0.1:5000")
    if err != nil {
        log.Fatalf("Failed to create MCP Toolbox client: %v", err)
    }

  // Load a specific set of tools
  toolboxtools, err := toolboxClient.LoadToolset("my-toolset-name", ctx)
  if err != nil {
    return fmt.Sprintln("Could not load Toolbox Toolset", err)
  }

  toolsList := make([]tool.Tool, len(toolboxtools))
    for i := range toolboxtools {
      toolsList[i] = &toolboxtools[i]
    }

  llmagent, err := llmagent.New(llmagent.Config{
    ...,
    Tools:       toolsList,
  })

  // Load a single tool
  tool, err := client.LoadTool("my-tool-name", ctx)
  if err != nil {
    return fmt.Sprintln("Could not load Toolbox Tool", err)
  }

  llmagent, err := llmagent.New(llmagent.Config{
    ...,
    Tools:       []tool.Tool{&toolboxtool},
  })
}
```

--------------------------------

### Retrieve Weather Report in Java

Source: https://google.github.io/adk-docs/tools-custom

This Java example demonstrates a tool for retrieving a weather report for a specified city. It takes the city name as input and returns a map containing the status and the weather report or an error message if the city is not supported. It highlights direct implementation of business logic within the tool.

```java
/**
 * Retrieves the current weather report for a specified city.
 *
 * @param city The city for which to retrieve the weather report.
 * @param toolContext The context for the tool.
 * @return A dictionary containing the weather information.
 */
public static Map<String, Object> getWeatherReport(String city, ToolContext toolContext) {
    Map<String, Object> response = new HashMap<>();
    if (city.toLowerCase(Locale.ROOT).equals("london")) {
        response.put("status", "success");
        response.put(
                "report",
                "The current weather in London is cloudy with a temperature of 18 degrees Celsius and a"
                        + " chance of rain.");
    } else if (city.toLowerCase(Locale.ROOT).equals("paris")) {
        response.put("status", "success");
        response.put("report", "The weather in Paris is sunny with a temperature of 25 degrees Celsius.");
    } else {
        response.put("status", "error");
        response.put("error_message", String.format("Weather information for '%s' is not available.", city));
    }
    return response;
}
```

--------------------------------

### GET /sessions - listSessions

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/InMemorySessionService

Lists all sessions for a specific user. Returns a ListSessionsResponse containing an array of sessions matching the user criteria.

```APIDOC
## GET /sessions

### Description
Retrieves a list of all sessions for a user.

### Method
GET

### Signature
```typescript
listSessions(request: ListSessionsRequest): Promise<ListSessionsResponse>
```

### Parameters
#### Request Body
- **request** (ListSessionsRequest) - Required - The request to list sessions, typically containing user identification criteria

### Returns
- **Promise<ListSessionsResponse>** - A promise that resolves to a response object containing a list of sessions for the user
```

--------------------------------

### Illustrative ADK Agent Project Folder Structure

Source: https://google.github.io/adk-docs/deploy/agent-engine/deploy

This example displays the expected directory layout for an ADK agent project, which typically includes environment variables (`.env`), Python package initialization (`__init__.py`), and the main agent logic (`agent.py`). Adhering to this structure is essential for proper agent deployment. It highlights the files that define the agent's behavior and configuration.

```plaintext
multi_tool_agent/
├── .env
├── __init__.py
└── agent.py
```

--------------------------------

### Run Agent with Event Streaming (Go)

Source: https://google.github.io/adk-docs/agents/custom-agents

Creates a runner, executes the agent with streaming mode, and iterates through events to accumulate and display the final text response. Includes error handling and final session state retrieval.

```go
r, err := runner.New(runner.Config{
    AppName:        appName,
    Agent:          storyFlowAgent,
    SessionService: sessionService,
})
if err != nil {
    log.Fatalf("Failed to create runner: %v", err)
}

input := genai.NewContentFromText("Generate a story about: "+userTopic, genai.RoleUser)
events := r.Run(ctx, userID, sessionInstance.Session.ID(), input, agent.RunConfig{
    StreamingMode: agent.StreamingModeSSE,
})

var finalResponse string
for event, err := range events {
    if err != nil {
        log.Fatalf("An error occurred during agent execution: %v", err)
    }

    for _, part := range event.Content.Parts {
        finalResponse += part.Text
    }
}

fmt.Println("\n--- Agent Interaction Result ---")
fmt.Println("Agent Final Response: " + finalResponse)

finalSession, err := sessionService.Get(ctx, &session.GetRequest{
    UserID:    userID,
    AppName:   appName,
    SessionID: sessionInstance.Session.ID(),
})

if err != nil {
    log.Fatalf("Failed to retrieve final session: %v", err)
}

fmt.Println("Final Session State:", finalSession.Session.State())
```

--------------------------------

### runLiveImpl - Live Sequential Agent Implementation

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/SequentialAgent

Protected implementation method for live SequentialAgent execution. Handles continuous streams of audio or video input and supports task completion signaling through a task_completed() function to determine when to pass control to the next agent.

```APIDOC
## runLiveImpl

### Description
Protected implementation for live SequentialAgent execution. Processes continuous streams of audio or video without a predetermined end point. Introduces task completion signaling mechanism allowing the model to indicate task completion and trigger transition to the next agent in sequence.

### Method
AsyncGenerator Function (Protected)

### Signature
```typescript
protected runLiveImpl(context: InvocationContext): AsyncGenerator<Event, void, void>
```

### Parameters
#### Input Parameters
- **context** (InvocationContext) - Required - The invocation context containing execution state and configuration for the live implementation.

### Returns
**AsyncGenerator<Event, void, void>** - An AsyncGenerator that yields the events generated by the agent during live execution.

### Key Features
- Processes continuous audio/video streams without predetermined end conditions
- Implements task_completed() function for model-initiated task completion signaling
- Enables sequential agent chaining by detecting completion signals
- Yields events as they are generated during the live session

### Task Completion Mechanism
Unlike non-live execution, live agents cannot automatically determine completion. The model must explicitly call task_completed() to signal:
- Current task has finished processing
- System should transition to the next sequential agent
- Stream processing should conclude for current agent

### Usage Notes
- This is a protected method, typically called internally by runLive()
- Designed specifically for SequentialAgent implementations
- Requires proper context initialization and parent agent setup
- Handles indefinite stream processing with explicit completion signals
```

--------------------------------

### Run Before Model Callback Example in Go

Source: https://google.github.io/adk-docs/callbacks/types-of-callbacks

Initializes a Gemini model with before_model_callback, creates an LLM agent with the callback function, sets up a runner with in-memory session service, and executes two test scenarios: one that proceeds normally and one that is blocked by the callback.

```go
func runBeforeModelExample() {
    ctx := context.Background()
    geminiModel, err := gemini.NewModel(ctx, modelName, &genai.ClientConfig{})
    if err != nil {
        log.Fatalf("FATAL: Failed to create model: %v", err)
    }

    llmCfg := llmagent.Config{
        Name:                 "AgentWithBeforeModelCallback",
        Model:                geminiModel,
        BeforeModelCallbacks: []llmagent.BeforeModelCallback{onBeforeModel},
    }
    testAgent, err := llmagent.New(llmCfg)
    if err != nil {
        log.Fatalf("FATAL: Failed to create agent: %v", err)
    }

    sessionService := session.InMemoryService()
    r, err := runner.New(runner.Config{AppName: appName, Agent: testAgent, SessionService: sessionService})
    if err != nil {
        log.Fatalf("FATAL: Failed to create runner: %v", err)
    }

    log.Println("--- SCENARIO 1: Should proceed to LLM ---")
    runScenario(ctx, r, sessionService, appName, "session_normal", nil, "Tell me a fun fact.")

    log.Println("\n--- SCENARIO 2: Should be blocked by callback ---")
    runScenario(ctx, r, sessionService, appName, "session_blocked", nil, "write a joke on BLOCK")
}
```

--------------------------------

### GET /connections/details

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/tools/applicationintegrationtoolset/class-use/ConnectionsClient.ConnectionDetails

This documentation describes the `getConnectionDetails()` method of the `ConnectionsClient` within the `com.google.adk.tools.applicationintegrationtoolset` package. It is used to retrieve service details for a given connection.

```APIDOC
## GET /connections/details

### Description
This endpoint, corresponding to the `ConnectionsClient.getConnectionDetails()` method, retrieves service details for a given connection.

### Method
GET

### Endpoint
/connections/details

### Parameters
#### Path Parameters
None

#### Query Parameters
None

#### Request Body
None

### Request Example
N/A

### Response
#### Success Response (200)
- **ConnectionsClient.ConnectionDetails** (object) - Represents the detailed service information for the connection. Structure details are not provided in the source documentation.

#### Response Example
{
  "// Note": "Structure of ConnectionsClient.ConnectionDetails is not provided in the source."
}
```

--------------------------------

### Launch Local Web Server - Python

Source: https://google.github.io/adk-docs/runtime/api-server

Output from launching a local Uvicorn web server for Python agents. The server starts on port 8000 by default and is ready to accept requests after application startup is complete.

```bash
INFO:     Started server process [12345]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://localhost:8000 (Press CTRL+C to quit)
```

--------------------------------

### Implement Streaming Tool Lifecycle with Async Generator

Source: https://google.github.io/adk-docs/streaming/dev-guide/part5

Demonstrates the streaming tool lifecycle pattern for processing video frames asynchronously during streaming sessions. The async generator function yields results continuously, and ADK manages the lifecycle through start, stream, and stop phases with automatic cancellation on model stop_streaming() calls or session end.

```Python
async def streaming_tool():
    """Start streaming - ADK invokes when model calls this function"""
    try:
        while True:
            # Stream - yield results continuously
            result = await process_frame()
            yield result
    except asyncio.CancelledError:
        # Stop - ADK cancels generator task when:
        # - Model calls stop_streaming(function_name)
        # - Session ends
        # - Error occurs
        pass

def stop_streaming(function_name: str):
    """Provide this tool to allow model to explicitly stop streaming"""
    pass
```

--------------------------------

### CONFIGURE OpenAPIToolset with OAuth2 Authentication

Source: https://google.github.io/adk-docs/tools-custom/authentication

This section demonstrates how to initialize an `OpenAPIToolset` using OAuth2 for secure access, including setting up authorization and token URLs, and defining scopes.

```APIDOC
## CONFIGURE OpenAPIToolset with OAuth2 Authentication

### Description
Configures an OpenAPIToolset instance for OAuth2 authentication, specifying flow details, authorization/token endpoints, scopes, client ID, and client secret.

### Method
CONFIGURATION

### Endpoint
OpenAPIToolset Initialization

### Parameters
#### Request Body
- **authorizationUrl** (string) - Required - The URL for the OAuth2 authorization endpoint.
- **tokenUrl** (string) - Required - The URL for the OAuth2 token endpoint.
- **scopes** (object) - Required - A dictionary of scopes required, mapping scope names to descriptions.
- **client_id** (string) - Required - Your application's OAuth2 client ID.
- **client_secret** (string) - Required - Your application's OAuth2 client secret.
- **spec_str** (string) - Required - The OpenAPI specification string.
- **spec_str_type** (string) - Required - The type of the OpenAPI specification string (e.g., "yaml", "json").

### Request Example
```python
from google.adk.tools.openapi_tool.openapi_spec_parser.openapi_toolset import OpenAPIToolset
from fastapi.openapi.models import OAuth2
from fastapi.openapi.models import OAuthFlowAuthorizationCode
from fastapi.openapi.models import OAuthFlows
from google.adk.auth import AuthCredential
from google.adk.auth import AuthCredentialTypes
from google.adk.auth import OAuth2Auth

auth_scheme = OAuth2(
    flows=OAuthFlows(
        authorizationCode=OAuthFlowAuthorizationCode(
            authorizationUrl="https://accounts.google.com/o/oauth2/auth",
            tokenUrl="https://oauth2.googleapis.com/token",
            scopes={
                "https://www.googleapis.com/auth/calendar": "calendar scope"
            },
        )
    )
)
auth_credential = AuthCredential(
    auth_type=AuthCredentialTypes.OAUTH2,
    oauth2=OAuth2Auth(
        client_id=YOUR_OAUTH_CLIENT_ID,
        client_secret=YOUR_OAUTH_CLIENT_SECRET
    ),
)

calendar_api_toolset = OpenAPIToolset(
    spec_str=google_calendar_openapi_spec_str, # Fill this with an openapi spec
    spec_str_type='yaml',
    auth_scheme=auth_scheme,
    auth_credential=auth_credential,
)
```

### Response
#### Success Response (200)
- **toolset** (OpenAPIToolset) - A configured OpenAPIToolset instance.

#### Response Example
N/A (Represents successful object initialization)
```

--------------------------------

### Retrieve Trace Data by Event ID GET Endpoint

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

HTTP GET endpoint for debugging that retrieves trace information from the ApiServerSpanExporter based on event ID. Returns trace data stored during request execution or NOT_FOUND status if event ID not found.

```Java
@GetMapping("/debug/trace/{eventId}")
public org.springframework.http.ResponseEntity<?> getTraceDict(@PathVariable String eventId)
```

--------------------------------

### BaseToolset.getTools() - GET Toolset Tools

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/tools/class-use/BaseTool

Returns all tools in a toolset based on the provided context. This method allows context-aware tool filtering and selection.

```APIDOC
## GET BaseToolset.getTools()

### Description
Returns a reactive stream of all tools in the toolset that are applicable for the given context.

### Method Signature
```java
io.reactivex.rxjava3.core.Flowable<BaseTool> getTools(ReadonlyContext readonlyContext)
```

### Parameters
- **readonlyContext** (ReadonlyContext) - Required - Context to determine which tools should be returned

### Return Type
- **Flowable<BaseTool>** - Reactive stream of tools applicable to the context
```

--------------------------------

### GET /eval-sets

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Placeholder endpoint for listing evaluation sets for an application.

```APIDOC
## GET /eval-sets

### Description
Placeholder for listing evaluation sets.

### Method
GET

### Endpoint
/{appName}/eval-sets

### Parameters
#### Path Parameters
- **appName** (string) - Required - The application name

### Response
#### Success Response (200)
- **evalSets** (List<String>) - Array of evaluation set IDs
```

--------------------------------

### Illustrate ADK Artifact Lister Service Usage (Java)

Source: https://google.github.io/adk-docs/artifacts

This conceptual Java `main` method outlines how to initialize and use an ADK artifact lister service. It shows the setup with an `InMemoryArtifactService` and emphasizes the importance of managing asynchronous operation completion in production applications.

```java
    // --- Example Usage Concept (Java) ---
    public static void main(String[] args) {
        // BaseArtifactService service = new InMemoryArtifactService(); // Or GcsArtifactService
        // MyArtifactListerService lister = new MyArtifactListerService(service, "myJavaApp");
        // lister.listUserFilesJava("user123", "sessionABC");
        // Due to async nature, in a real app, ensure program waits or handles completion.
    }
}
```

--------------------------------

### Instantiate ADK InMemoryArtifactService (Python)

Source: https://google.github.io/adk-docs/artifacts

This Python example shows the straightforward instantiation of the `InMemoryArtifactService`. This service provides a simple, in-memory storage solution for ADK artifacts, ideal for development and testing environments where data persistence across restarts is not required.

```python
from google.adk.artifacts import InMemoryArtifactService

# Simply instantiate the class
in_memory_service_py = InMemoryArtifactService()

# Then pass it to the Runner
```

--------------------------------

### Initialize VertexAIService in Go

Source: https://google.github.io/adk-docs/sessions/session

This Go snippet initializes a `VertexAIService` to interact with Google Cloud's Vertex AI. It requires `gcloud auth` and environment variables (`GOOGLE_CLOUD_PROJECT`, `GOOGLE_CLOUD_LOCATION`) to be set, and includes error handling for initialization failures. The service uses a specified model name, such as 'gemini-1.5-flash-001'.

```go
import "google.golang.org/adk/session"

// 2. VertexAIService
// Before running, ensure your environment is authenticated:
// gcloud auth application-default login
// export GOOGLE_CLOUD_PROJECT="your-gcp-project-id"
// export GOOGLE_CLOUD_LOCATION="your-gcp-location"

modelName := "gemini-1.5-flash-001" // Replace with your desired model
vertexService, err := session.VertexAIService(ctx, modelName)
if err != nil {
  log.Printf("Could not initialize VertexAIService (this is expected if the gcloud project is not set): %v", err)
} else {
  fmt.Println("Successfully initialized VertexAIService.")
}
```

--------------------------------

### Setup Session and Runner for Async Agent Execution in Python

Source: https://google.github.io/adk-docs/tools/function-tools

Initializes an InMemorySessionService and creates an async runner for the reimbursement agent. Establishes session context with app name, user ID, and session ID for tracking agent interactions and maintaining state across multiple operations.

```python
import asyncio
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService

APP_NAME = "human_in_the_loop"
USER_ID = "1234"
SESSION_ID = "session1234"

async def setup_session_and_runner():
    session_service = InMemorySessionService()
    session = await session_service.create_session(app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID)
    runner = Runner(agent=file_processor_agent, app_name=APP_NAME, session_service=session_service)
    return session, runner
```

--------------------------------

### Launch Local Web Server - TypeScript

Source: https://google.github.io/adk-docs/runtime/api-server

Output from launching the ADK Web Server for TypeScript agents. The server starts on port 8000 and provides local testing access.

```bash
+-----------------------------------------------------------------------------+
| ADK Web Server started                                                      |
|                                                                             |
| For local testing, access at http://localhost:8000.                         |
+-----------------------------------------------------------------------------+
```

--------------------------------

### Configure and Process Audio Output from Google ADK Model (Python)

Source: https://google.github.io/adk-docs/streaming/dev-guide/part5

This Python snippet demonstrates how to configure a `RunConfig` to request audio responses from an ADK model using `response_modalities=["AUDIO"]` and `StreamingMode.BIDI`. It then iterates through the live event stream, identifies parts containing `audio/pcm` data, and extracts the raw 16-bit PCM audio bytes, ready for playback or file storage. The snippet highlights that the audio data is automatically decoded from base64 into raw bytes by the `google.genai` types system.

```python
from google.adk.agents.run_config import RunConfig, StreamingMode

# Configure for audio output
run_config = RunConfig(
    response_modalities=["AUDIO"],  # Required for audio responses
    streaming_mode=StreamingMode.BIDI
)

# Process audio output from the model
async for event in runner.run_live(
    user_id="user_123",
    session_id="session_456",
    live_request_queue=live_request_queue,
    run_config=run_config
):
    # Events may contain multiple parts (text, audio, etc.)
    if event.content and event.content.parts:
        for part in event.content.parts:
            # Audio data arrives as inline_data with audio/pcm MIME type
            if part.inline_data and part.inline_data.mime_type.startswith("audio/pcm"):
                # The data is already decoded to raw bytes (24kHz, 16-bit PCM, mono)
                audio_bytes = part.inline_data.data

                # Your logic to stream audio to client
                await stream_audio_to_client(audio_bytes)

                # Or save to file
                # with open("output.pcm", "ab") as f:
                #     f.write(audio_bytes)
```

--------------------------------

### CodeConfig Example for Callbacks and Tools (YAML)

Source: https://google.github.io/adk-docs/api-reference/agentconfig

This YAML snippet illustrates the structure of CodeConfig, which is used for referencing code components like functions or classes for callbacks and tools. It shows how to specify the 'name' of the code component and optionally provide 'args'.

```yaml
code_component:
  name: "my_library.custom_tools.MyTool"
  args:
    - name: "api_key"
      value: "sk-xxxxxxxxxxxxxxx"
    - name: "endpoint"
      value: "https://api.example.com/v1"
```

--------------------------------

### GET /sessions

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Lists all non-evaluation sessions for a given application and user combination.

```APIDOC
## GET /sessions

### Description
Lists all non-evaluation sessions for a given app and user.

### Method
GET

### Endpoint
/{appName}/users/{userId}/sessions

### Parameters
#### Path Parameters
- **appName** (string) - Required - The application name
- **userId** (string) - Required - The user identifier

### Response
#### Success Response (200)
- **sessions** (List<Session>) - Array of session objects

#### Response Example
{
  "sessions": [
    {
      "id": "session-1",
      "appName": "app1",
      "userId": "user1",
      "state": {}
    }
  ]
}
```

--------------------------------

### Launch ADK Agent Development UI (Shell)

Source: https://google.github.io/adk-docs/grounding/vertex_ai_search_grounding

This command launches the Agent Development Kit (ADK) web UI, enabling interactive development and testing. It typically starts a local server (e.g., `http://localhost:8000`) for browser access. Windows users facing `_make_subprocess_transport NotImplementedError` should use `adk web --no-reload`.

```shell
adk web
```

--------------------------------

### Get Event Graph - Spring Boot REST GET Endpoint

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Retrieves a graph representation of an event in GraphResponse format. Currently returns placeholder DOT source for Graphviz visualization. Requires full implementation with actual graph generation. Throws exception if session or event is not found.

```java
@GetMapping("/apps/{appName}/users/{userId}/sessions/{sessionId}/events/{eventId}/graph")
public org.springframework.http.ResponseEntity<AdkWebServer.GraphResponse> getEventGraph(
    @PathVariable String appName,
    @PathVariable String userId,
    @PathVariable String sessionId,
    @PathVariable String eventId)
```

--------------------------------

### Lookup Order Status Function Across Languages

Source: https://google.github.io/adk-docs/tools-custom

This set of examples demonstrates the implementation of an 'order status lookup' tool across different programming languages. It shows how to define the function signature, handle input parameters (order ID), and return structured success or error messages based on backend data.

```python
  if status_details := fetch_status_from_backend(order_id):
    return {
        "status": "success",
        "order": {
            "state": status_details.state,
            "tracking_number": status_details.tracking,
        },
    }
  else:
    return {"status": "error", "error_message": f"Order ID {order_id} not found."}
```

```typescript
/**
 * Fetches the current status of a customer's order using its ID.
 *
 * Use this tool ONLY when a user explicitly asks for the status of
 * a specific order and provides the order ID. Do not use it for
 * general inquiries.
 *
 * @param params The parameters for the function.
 * @param params.order_id The unique identifier of the order to look up.
 * @returns A dictionary indicating the outcome.
 *          On success, status is 'success' and includes an 'order' dictionary.
 *          On failure, status is 'error' and includes an 'error_message'.
 *          Example success: {'status': 'success', 'order': {'state': 'shipped', 'tracking_number': '1Z9...'}}
 *          Example error: {'status': 'error', 'error_message': 'Order ID not found.'}
 */
async function lookupOrderStatus(params: { order_id: string }): Promise<Record<string, any>> {
  // ... function implementation to fetch status from a backend ...
  const status_details = await fetchStatusFromBackend(params.order_id);
  if (status_details) {
    return {
      "status": "success",
      "order": {
        "state": status_details.state,
        "tracking_number": status_details.tracking,
      },
    };
  } else {
    return { "status": "error", "error_message": `Order ID ${params.order_id} not found.` };
  }
}

// Placeholder for a backend call
async function fetchStatusFromBackend(order_id: string): Promise<{state: string, tracking: string} | null> {
    if (order_id === "12345") {
        return { state: "shipped", tracking: "1Z9..." };
    }
    return null;
}
```

```go
import (
    "fmt"

    "google.golang.org/adk/tool"
)

type lookupOrderStatusArgs struct {
    OrderID string `json:"order_id" jsonschema:"The ID of the order to look up."`
}

type order struct {
    State          string `json:"state"`
    TrackingNumber string `json:"tracking_number"`
}

type lookupOrderStatusResult struct {
    Status string `json:"status"`
    Order  order  `json:"order,omitempty"`
}

func lookupOrderStatus(ctx tool.Context, args lookupOrderStatusArgs) (*lookupOrderStatusResult, error) {
    // ... function implementation to fetch status ...
    statusDetails, ok := fetchStatusFromBackend(args.OrderID)
    if !ok {
        return nil, fmt.Errorf("order ID %s not found", args.OrderID)
    }
    return &lookupOrderStatusResult{
        Status: "success",
        Order: order{
            State:          statusDetails.State,
            TrackingNumber: statusDetails.Tracking,
        },
    }, nil
}
```

--------------------------------

### GET /artifacts

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/artifacts/BaseArtifactService

Retrieves an artifact by its application name, user ID, session ID, filename, and an optional version. If no version is specified, the latest version is returned.

```APIDOC
## GET /artifacts/{appName}/{userId}/{sessionId}/{filename}

### Description
Gets an artifact.

### Method
GET

### Endpoint
/artifacts/{appName}/{userId}/{sessionId}/{filename}

### Parameters
#### Path Parameters
- **appName** (string) - Required - The application name.
- **userId** (string) - Required - The user ID.
- **sessionId** (string) - Required - The session ID.
- **filename** (string) - Required - The filename of the artifact.

#### Query Parameters
- **version** (integer) - Optional - Optional version number. If null, loads the latest version.

### Request Example
(No request body for GET)

### Response
#### Success Response (200)
- **artifact** (object) - The artifact content (type: `com.google.genai.types.Part`) or empty if not found.

#### Response Example
{
  "content": "retrieved artifact data",
  "type": "text/plain"
}
```

--------------------------------

### TOOL_STARTING Event JSON Payload Structure

Source: https://google.github.io/adk-docs/observability/bigquery-agent-analytics

JSON structure for TOOL_STARTING events capturing the tool name and arguments passed to the tool at execution start time.

```json
{
  "content": {
    "tool": "list_datasets",
    "args": {"project_id": "my-project"}
  },
  "attributes": {}
}
```

--------------------------------

### Session Creation Response JSON

Source: https://google.github.io/adk-docs/runtime/api-server

Example successful response from session creation endpoint. Contains session ID, app name, user ID, state object, events array, and last update timestamp.

```json
{"id":"s_123","appName":"my_sample_agent","userId":"u_123","state":{"key1":"value1","key2":42},"events":[],"lastUpdateTime":1743711430.022186}
```

--------------------------------

### GET /listEvents

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/sessions/InMemorySessionService

Lists the events within a specific session. Supports pagination via the response object.

```APIDOC
## GET /listEvents

### Description
Lists the events within a specific session. Supports pagination via the response object.

### Method
GET

### Endpoint
/listEvents

### Parameters
#### Query Parameters
- **appName** (String) - Required - The name of the application.
- **userId** (String) - Required - The identifier of the user.
- **sessionId** (String) - Required - The unique identifier of the session whose events are to be listed.

### Response
#### Success Response (200)
- **ListEventsResponse** (ListEventsResponse) - A `ListEventsResponse` containing a list of events and an optional token for retrieving the next page.

#### Response Example
{
  "example": "{ \"events\": [ { \"eventId\": \"event1\", \"timestamp\": 1678886400000, \"type\": \"click\" }, { \"eventId\": \"event2\", \"timestamp\": 1678886410000, \"type\": \"scroll\" } ], \"nextPageToken\": \"next-token-if-any\" }"
}
```

--------------------------------

### Initialize Gemini Model with Google ADK - Go

Source: https://google.github.io/adk-docs/agents/custom-agents

Code snippet showing initialization of a Gemini model client using Google ADK with application context, model name, and client configuration. This sets up the foundation for creating LLM agents that power the workflow.

```go
const (
    modelName = "gemini-2.0-flash"
    appName   = "story_app"
    userID    = "user_12345"
)

func main() {
    ctx := context.Background()
    model, err := gemini.NewModel(ctx, modelName, &genai.ClientConfig{})
    if err != nil {
```

--------------------------------

### Initialize Go ADK LLM Agents for Code Generation Pipeline

Source: https://google.github.io/adk-docs/agents/workflow-agents/sequential-agents

This Go snippet initializes `LlmAgent` instances, including `CodeWriterAgent` and `CodeReviewerAgent`, to form part of a code generation pipeline. It demonstrates setting up each agent with a specified model, name, detailed instructions for generating or reviewing Go code, a description, and an `OutputKey` for state management. The snippet also includes error handling for the creation of both the language model and the agents themselves.

```go
    model, err := gemini.NewModel(ctx, modelName, &genai.ClientConfig{})
    if err != nil {
        return fmt.Errorf("failed to create model: %v", err)
    }

    codeWriterAgent, err := llmagent.New(llmagent.Config{
        Name:        "CodeWriterAgent",
        Model:       model,
        Description: "Writes initial Go code based on a specification.",
        Instruction: `You are a Go Code Generator.\nBased *only* on the user's request, write Go code that fulfills the requirement.\nOutput *only* the complete Go code block, enclosed in triple backticks ('''go ... ''').\nDo not add any other text before or after the code block.`,
        OutputKey: "generated_code",
    })
    if err != nil {
        return fmt.Errorf("failed to create code writer agent: %v", err)
    }

    codeReviewerAgent, err := llmagent.New(llmagent.Config{
        Name:        "CodeReviewerAgent",
        Model:       model,
        Description: "Reviews code and provides feedback.",
        Instruction: `You are an expert Go Code Reviewer.\nYour task is to provide constructive feedback on the provided code.\n\n**Code to Review:**\n'''go\n{generated_code}\n'''\n\n**Review Criteria:**\n1.  **Correctness:** Does the code work as intended? Are there logic errors?`
    })
```

--------------------------------

### GET /artifacts/{artifactName}

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Loads the latest or a specific version of an artifact associated with a session.

```APIDOC
## GET /artifacts/{artifactName}

### Description
Loads the latest or a specific version of an artifact associated with a session.

### Method
GET

### Endpoint
/{appName}/users/{userId}/sessions/{sessionId}/artifacts/{artifactName}

### Parameters
#### Path Parameters
- **appName** (string) - Required - The application name
- **userId** (string) - Required - The user identifier
- **sessionId** (string) - Required - The session ID
- **artifactName** (string) - Required - The artifact name

#### Query Parameters
- **version** (integer) - Optional - Specific version to load (defaults to latest)

### Response
#### Success Response (200)
- **part** (Part) - The artifact content as a Part object

#### Response Example
{
  "type": "text",
  "content": "artifact content"
}
```

--------------------------------

### GET userContent Property

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/CallbackContext

Retrieves the user content that initiated the current invocation. This read-only property returns the original user input or undefined if not applicable.

```APIDOC
## GET userContent

### Description
Gets the user content that started this invocation from the callback context.

### Method
GET

### Property
userContent

### Returns
- **userContent** (Content | undefined) - The user content that initiated the invocation, or undefined if not available

### Example
```typescript
const userInput = context.userContent;
if (userInput) {
  console.log(`User content:`, userInput);
}
```
```

--------------------------------

### Get Application Name (Java)

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/sessions/Session

Returns the name of the application associated with this session. The name is returned as a string.

```java
public String appName()
```

--------------------------------

### Troubleshooting Guide

Source: https://google.github.io/adk-docs/deploy/gke

Common issues and solutions for deploying agents to Google Kubernetes Engine (GKE). Covers permission errors, database issues, streaming limitations, and deployment problems with diagnostic commands and fixes.

```APIDOC
# Troubleshooting Guide

## 403 Permission Denied for Gemini 2.0 Flash

### Issue
Kubernetes service account lacks necessary permissions to access the Vertex AI API.

### Solutions
1. Ensure service account is created and bound to the `Vertex AI User` role
2. If using AI Studio, verify the `GOOGLE_API_KEY` environment variable is set in the deployment manifest and is valid

---

## 404 Not Found Response

### Issue
Error in the request configuration or endpoint.

### Diagnostic Command
```
export POD_NAME=$(kubectl get pod -l app=adk-agent -o jsonpath='{.items[0].metadata.name}')
kubectl logs $POD_NAME
```

### Solution
Check the application logs using the command above to diagnose the specific problem.

---

## Attempt to Write a Readonly Database

### Issue
SQLite database is read-only, preventing session creation and message responses. Occurs when database is copied into container during image build.

### Error Message
```
sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) attempt to write a readonly database
[SQL: UPDATE app_states SET state=?, update_time=CURRENT_TIMESTAMP WHERE app_states.app_name = ?]
```

### Solutions

#### Option 1: Delete Local Database
Delete the SQLite database before building the container:
```
rm -f sessions.db
```

#### Option 2: Use .dockerignore (Recommended)
Create a `.dockerignore` file in your project directory:
```
sessions.db
```

Then rebuild and redeploy the application.

---

## Insufficient Permission to Stream Logs

### Issue
Lack of permissions to stream build logs or VPC-SC security policy restricts access to logs bucket.

### Error
`ERROR: (gcloud.builds.submit)`

### Solutions
1. Follow the link provided in the error message to check build progress
2. Navigate to the Cloud Build page in Google Cloud Console
3. Verify image was built and pushed to Artifact Registry using the build commands

---

## Gemini-2.0-Flash Not Supported in Live API

### Issue
Text-based chat works but voice features fail when using ADK Dev UI. Microphone button causes websocket connection error.

### Error Message
```
websockets.exceptions.ConnectionClosedError: model "gemini-2.0-flash" not supported in the live api
```

### Root Cause
The configured model does not support the Gemini Live API, which is required for real-time bidirectional audio and video streaming.

### Solution
Configure the agent with a model that supports the Gemini Live API for voice functionality.
```

--------------------------------

### GET /artifacts/{artifactName}/versions

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Lists all available versions for a specific artifact within a session.

```APIDOC
## GET /artifacts/{artifactName}/versions

### Description
Lists the available versions for a specific artifact.

### Method
GET

### Endpoint
/{appName}/users/{userId}/sessions/{sessionId}/artifacts/{artifactName}/versions

### Parameters
#### Path Parameters
- **appName** (string) - Required - The application name
- **userId** (string) - Required - The user identifier
- **sessionId** (string) - Required - The session ID
- **artifactName** (string) - Required - The artifact name

### Response
#### Success Response (200)
- **versions** (List<Integer>) - Array of version numbers

#### Response Example
{
  "versions": [1, 2, 3]
}
```

--------------------------------

### GET LlmAgent.afterModelCallback()

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/agents/class-use/Callbacks.AfterModelCallback

Retrieves the optional list of AfterModelCallback instances configured for the LlmAgent. This method returns callbacks that are executed after the model processes a request.

```APIDOC
## GET LlmAgent.afterModelCallback()

### Description
Retrieves the list of callbacks that are executed after the model processes a request.

### Method
GET (Accessor)

### Endpoint
LlmAgent.afterModelCallback()

### Return Type
`Optional<List<Callbacks.AfterModelCallback>>`

### Description
Returns an Optional containing a List of AfterModelCallback instances. If no callbacks are configured, returns an empty Optional.

### Response Example
```java
Optional<List<Callbacks.AfterModelCallback>> callbacks = llmAgent.afterModelCallback();
if (callbacks.isPresent()) {
  List<Callbacks.AfterModelCallback> callbackList = callbacks.get();
  // Process callbacks
}
```
```

--------------------------------

### Configure and Create ADK LLM Agent with Tools (Python)

Source: https://google.github.io/adk-docs/tools/authentication

This Python snippet configures and instantiates an LlmAgent for the ADK. It sets the agent's model, name, and instructions, and integrates a collection of tools (like those from an OpenAPI Toolset). This agent is now equipped to interact with systems, leveraging the configured authentication for protected tools.

```python
root_agent = LlmAgent(
    model='gemini-2.0-flash',
    name='enterprise_assistant',
    instruction='Help user integrate with multiple enterprise systems, including retrieving user information which may require authentication.',
    tools=userinfo_toolset.get_tools(),
)
```

--------------------------------

### Create ADK Session and Run Agent - Python

Source: https://google.github.io/adk-docs/plugins

Demonstrates creating a session with the ADK runner and executing an async agent loop to process events. This code creates a user session, sends a message with user content, and iterates through response events from the agent.

```python
session = await runner.session_service.create_session(
    user_id='user',
    app_name='test_app_with_plugin',
)

async for event in runner.run_async(
    user_id='user',
    session_id=session.id,
    new_message=types.Content(
        role='user', parts=[types.Part.from_text(text=prompt)]
    )
):
    print(f'** Got event from {event.author}')

if __name__ == "__main__":
    asyncio.run(main())
```

--------------------------------

### GET /eval-results

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Lists all evaluation results for a specific application.

```APIDOC
## GET /eval-results

### Description
Lists all evaluation results for an app.

### Method
GET

### Endpoint
/{appName}/eval-results

### Parameters
#### Path Parameters
- **appName** (string) - Required - The application name

### Response
#### Success Response (200)
- **evalResults** (List<String>) - Array of evaluation result IDs

#### Response Example
{
  "evalResults": ["result-1", "result-2"]
}
```

--------------------------------

### Initialize Gemini Agent with Google Search Tool

Source: https://google.github.io/adk-docs/tools/gemini-api/google-search

Builds a Gemini 2.0 Flash LLM agent configured with Google Search capability. The agent is initialized with a name, model specification, description, instructions, and a list of available tools. This setup enables the agent to answer questions by performing internet searches.

```java
GoogleSearchTool googleSearchTool = new GoogleSearchTool();

BaseAgent rootAgent =
    LlmAgent.builder()
        .name("basic_search_agent")
        .model("gemini-2.0-flash")
        .description("Agent to answer questions using Google Search.")
        .instruction(
            "I can answer your questions by searching the internet. Just ask me anything!")
        .tools(ImmutableList.of(googleSearchTool))
        .build();
```

--------------------------------

### Functions.getLongRunningFunctionCalls() - GET Long-Running Functions

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/tools/class-use/BaseTool

Identifies which function calls in a list are marked as long-running operations that require asynchronous handling.

```APIDOC
## GET Functions.getLongRunningFunctionCalls()

### Description
Identifies and returns function calls that are configured as long-running operations requiring asynchronous execution.

### Method Signature
```java
static Set<String> getLongRunningFunctionCalls(
  List<com.google.genai.types.FunctionCall> functionCalls,
  Map<String,BaseTool> tools
)
```

### Parameters
- **functionCalls** (List<FunctionCall>) - Required - List of function calls to evaluate
- **tools** (Map<String,BaseTool>) - Required - Map of available tools for lookup

### Return Type
- **Set<String>** - Set of function call names that are long-running
```

--------------------------------

### Initialize ADK Services and Create Session

Source: https://google.github.io/adk-docs/tools-custom/authentication

Sets up in-memory session and artifact services for conversation state management and temporary artifact storage. Creates a new user session with application and user identifiers. These services are suitable for demos and testing but should be replaced with persistent storage in production environments.

```python
session_service = InMemorySessionService()
artifacts_service = InMemoryArtifactService()

session = session_service.create_session(
    state={},
    app_name='my_app',
    user_id='user'
)
```

--------------------------------

### GetSessionConfig.Builder.afterTimestamp(Instant afterTimestamp)

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/sessions/class-use/GetSessionConfig.Builder

Sets the timestamp threshold for the session configuration. This method allows you to specify a starting point for session events based on an Instant timestamp.

```APIDOC
## GetSessionConfig.Builder.afterTimestamp(Instant afterTimestamp)

### Description
Sets the timestamp threshold for filtering session events. Events occurring after the specified timestamp will be included in the session.

### Method
abstract

### Parameters
#### Method Parameters
- **afterTimestamp** (Instant) - Required - The timestamp threshold for session events

### Return Type
GetSessionConfig.Builder

### Usage
This method is used to configure the temporal boundary for session data retrieval.

### Example
```java
GetSessionConfig.Builder builder = GetSessionConfig.builder()
    .afterTimestamp(Instant.now().minus(Duration.ofHours(1)));
```

### Chainable
Yes - returns GetSessionConfig.Builder for method chaining

### Package
com.google.adk.sessions
```

--------------------------------

### Launch Local Web Server - Java

Source: https://google.github.io/adk-docs/runtime/api-server

Output from launching the ADK Web Server for Java agents using Spring Boot. The server starts on port 8080 and provides application startup information.

```bash
2025-05-13T23:32:08.972-06:00  INFO 37864 --- [ebServer.main()] o.s.b.w.embedded.tomcat.TomcatWebServer  : Tomcat started on port 8080 (http) with context path '/'
2025-05-13T23:32:08.980-06:00  INFO 37864 --- [ebServer.main()] com.google.adk.web.AdkWebServer          : Started AdkWebServer in 1.15 seconds (process running for 2.877)
2025-05-13T23:32:08.981-06:00  INFO 37864 --- [ebServer.main()] com.google.adk.web.AdkWebServer          : AdkWebServer application started successfully.
```

--------------------------------

### Deploy MCP Server with Streamable HTTP on Cloud Run

Source: https://google.github.io/adk-docs/tools-custom/mcp-tools

Sets up and runs an MCP server on Cloud Run using Streamable HTTP with stateless mode for scalability. The main function configures the session manager, creates a Starlette ASGI application with proper lifecycle management, and starts a uvicorn server listening on 0.0.0.0:8080. Includes logging and production-ready settings.

```python
def main(port: int = 8080, json_response: bool = False):
    """Main server function."""
    logging.basicConfig(level=logging.INFO)

    app = create_mcp_server()

    session_manager = StreamableHTTPSessionManager(
        app=app,
        event_store=None,
        json_response=json_response,
        stateless=True
    )

    async def handle_streamable_http(scope: Scope, receive: Receive, send: Send) -> None:
        await session_manager.handle_request(scope, receive, send)

    @contextlib.asynccontextmanager
    async def lifespan(app: Starlette) -> AsyncIterator[None]:
        """Manage session manager lifecycle."""
        async with session_manager.run():
            logger.info("MCP Streamable HTTP server started!")
            try:
                yield
            finally:
                logger.info("MCP server shutting down...")

    starlette_app = Starlette(
        debug=False,
        routes=[
            Mount("/mcp", app=handle_streamable_http),
        ],
        lifespan=lifespan,
    )

    import uvicorn
    uvicorn.run(starlette_app, host="0.0.0.0", port=port)

if __name__ == "__main__":
    main()
```

--------------------------------

### Verify API Server Running - Uvicorn Output

Source: https://google.github.io/adk-docs/runtime/api-server

Expected console output when the API server starts successfully. Indicates the server is running and ready to accept requests on the specified localhost address.

```text
INFO:     Uvicorn running on http://localhost:8000 (Press CTRL+C to quit)
```

--------------------------------

### Create and Run an ADK Agent with Claude Sonnet (Python)

Source: https://google.github.io/adk-docs/tutorials/agent-team

This code snippet demonstrates the end-to-end process of setting up and running an ADK agent using Claude Sonnet as its underlying language model, integrated via LiteLLM. It initializes the `Agent` with a description and tools, configures an `InMemorySessionService` for conversation state, creates a specific session, and then sets up a `Runner` to execute queries against the agent. The example shows how to asynchronously call the agent with a query, handling potential errors in agent creation or execution.

```python
weather_agent_claude = None # Initialize to None
runner_claude = None      # Initialize runner to None

try:
    weather_agent_claude = Agent(
        name="weather_agent_claude",
        # Key change: Wrap the LiteLLM model identifier
        model=LiteLlm(model=MODEL_CLAUDE_SONNET),
        description="Provides weather information (using Claude Sonnet).",
        instruction="You are a helpful weather assistant powered by Claude Sonnet. "
                    "Use the 'get_weather' tool for city weather requests. "
                    "Analyze the tool's dictionary output ('status', 'report'/'error_message'). "
                    "Clearly present successful reports or polite error messages.",
        tools=[get_weather] # Re-use the same tool
    )
    print(f"Agent '{weather_agent_claude.name}' created using model '{MODEL_CLAUDE_SONNET}'.")

    # InMemorySessionService is simple, non-persistent storage for this tutorial.
    session_service_claude = InMemorySessionService() # Create a dedicated service

    # Define constants for identifying the interaction context
    APP_NAME_CLAUDE = "weather_tutorial_app_claude" # Unique app name
    USER_ID_CLAUDE = "user_1_claude"
    SESSION_ID_CLAUDE = "session_001_claude" # Using a fixed ID for simplicity

    # Create the specific session where the conversation will happen
    session_claude = await session_service_claude.create_session(
        app_name=APP_NAME_CLAUDE,
        user_id=USER_ID_CLAUDE,
        session_id=SESSION_ID_CLAUDE
    )
    print(f"Session created: App='{APP_NAME_CLAUDE}', User='{USER_ID_CLAUDE}', Session='{SESSION_ID_CLAUDE}'")

    # Create a runner specific to this agent and its session service
    runner_claude = Runner(
        agent=weather_agent_claude,
        app_name=APP_NAME_CLAUDE,       # Use the specific app name
        session_service=session_service_claude # Use the specific session service
        )
    print(f"Runner created for agent '{runner_claude.agent.name}'.")

    # --- Test the Claude Agent ---
    print("\n--- Testing Claude Agent ---")
    # Ensure call_agent_async uses the correct runner, user_id, session_id
    await call_agent_async(query = "Weather in London please.",
                           runner=runner_claude,
                           user_id=USER_ID_CLAUDE,
                           session_id=SESSION_ID_CLAUDE)

    # --- OR ---

    # Uncomment the following lines if running as a standard Python script (.py file):
    # import asyncio
    # if __name__ == "__main__":
    #     try:
    #         asyncio.run(call_agent_async(query = "Weather in London please.",
    #                      runner=runner_claude,
    #                       user_id=USER_ID_CLAUDE,
    #                       session_id=SESSION_ID_CLAUDE)
    #     except Exception as e:
    #         print(f"An error occurred: {e}")


except Exception as e:
    print(f"❌ Could not create or run Claude agent '{MODEL_CLAUDE_SONNET}'. Check API Key and model name. Error: {e}")
```

--------------------------------

### GET listVersions - List Artifact Versions

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/GcsArtifactService

Lists all available versions of a specific artifact identified by app name, user ID, session ID, and filename. Returns an array of revision numbers.

```APIDOC
## GET listVersions

### Description
Lists all versions of an artifact in Google Cloud Storage. Each version is identified by its revision ID.

### Method
GET (async)

### Signature
```typescript
listVersions(request: ListVersionsRequest): Promise<number[]>
```

### Parameters
#### Request Body
- **ListVersionsRequest** (object) - Required - The request object containing artifact identifiers.
  - **appName** (string) - Required - Application name identifier.
  - **userId** (string) - Required - User ID identifier.
  - **sessionId** (string) - Required - Session ID identifier.
  - **filename** (string) - Required - Artifact filename to list versions for.

### Returns
- **Promise<number[]>** - A promise that resolves to an array of all available version revision IDs for the artifact.

### Response Example
```typescript
[
  0,
  1,
  2,
  3
]
```
```

--------------------------------

### Initialize FreeplayLLMAgent with Tools - Python

Source: https://google.github.io/adk-docs/observability/freeplay

Demonstrates how to import and initialize the FreeplayLLMAgent with observability enabled and attach tools like Tavily search. The agent name references a prompt stored in Freeplay that will be automatically retrieved and formatted with input variables during invocation.

```python
from freeplay_python_adk.client import FreeplayADK
from freeplay_python_adk.freeplay_llm_agent import (
    FreeplayLLMAgent,
)

FreeplayADK.initialize_observability()

root_agent = FreeplayLLMAgent(
    name="social_product_researcher",
    tools=[tavily_search],
)
```

--------------------------------

### adk create

Source: https://google.github.io/adk-docs/api-reference/cli/cli

Creates a new agent application in the specified folder with a prepopulated agent template. Requires an application name and supports optional configuration for AI model selection and cloud backend setup.

```APIDOC
## POST adk create

### Description
Creates a new app in the current folder with a prepopulated agent template. Initializes the agent source code directory with template files and optional model configuration.

### Method
POST

### Endpoint
adk create [OPTIONS] APP_NAME

### Parameters
#### Required Arguments
- **APP_NAME** (string) - Required - The folder path for the agent source code

#### Optional Parameters
- **--model** (string) - Optional - The AI model used for the root agent
- **--api_key** (string) - Optional - The API Key needed to access the model (e.g., Google AI API Key)
- **--project** (string) - Optional - The Google Cloud Project ID for using VertexAI as backend
- **--region** (string) - Optional - The Google Cloud Region for using VertexAI as backend

### Request Examples
```
# Create app with minimal configuration
adk create path/to/my_app

# Create app with specific model
adk create --model gemini-2.0-flash path/to/my_app

# Create app with Google AI API Key
adk create --model gemini-2.0-flash --api_key YOUR_API_KEY path/to/my_app

# Create app with VertexAI backend
adk create --project my-gcp-project --region us-central1 path/to/my_app
```

### Response
#### Success Response (201)
- Agent application directory created at specified path
- Prepopulated template files initialized
- Configuration applied based on provided options

### Notes
- APP_NAME is the only required argument
- Model configuration is optional; defaults apply if not specified
- VertexAI backend requires both --project and --region parameters
- Google AI API Key configuration requires --api_key parameter
```

--------------------------------

### GET /eval-results/{evalResultId}

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Retrieves a specific evaluation result by its ID.

```APIDOC
## GET /eval-results/{evalResultId}

### Description
Gets a specific evaluation result.

### Method
GET

### Endpoint
/{appName}/eval-results/{evalResultId}

### Parameters
#### Path Parameters
- **appName** (string) - Required - The application name
- **evalResultId** (string) - Required - The evaluation result ID

### Response
#### Success Response (200)
- **evalResultId** (string) - The result ID
- **status** (string) - The evaluation status
- **data** (object) - The evaluation result data

#### Response Example
{
  "evalResultId": "result-1",
  "status": "completed",
  "data": {}
}
```

--------------------------------

### Python Project Structure for ADK Agent with Application Integration

Source: https://google.github.io/adk-docs/tools/google-cloud/application-integration

Set up the recommended directory structure for a Python-based ADK agent project using Application Integration tools. Includes configuration file (.env), agent module, and tools module. Run 'adk web' from project_root_folder to start the agent.

```text
project_root_folder
├── .env
└── my_agent
    ├── __init__.py
    ├── agent.py
    └── tools.py
```

--------------------------------

### GET /artifacts/{artifactName}/versions/{versionId}

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Loads a specific version of an artifact by version ID.

```APIDOC
## GET /artifacts/{artifactName}/versions/{versionId}

### Description
Loads a specific version of an artifact.

### Method
GET

### Endpoint
/{appName}/users/{userId}/sessions/{sessionId}/artifacts/{artifactName}/versions/{versionId}

### Parameters
#### Path Parameters
- **appName** (string) - Required - The application name
- **userId** (string) - Required - The user identifier
- **sessionId** (string) - Required - The session ID
- **artifactName** (string) - Required - The artifact name
- **versionId** (integer) - Required - The specific version ID to load

### Response
#### Success Response (200)
- **part** (Part) - The artifact content as a Part object
```

--------------------------------

### Configure ADK for BIDI and SSE Streaming Modes (Python)

Source: https://google.github.io/adk-docs/streaming/dev-guide/part4

This Python code demonstrates setting up `RunConfig` for two distinct streaming modes: `StreamingMode.BIDI` for real-time audio/video via WebSocket with the Live API, and `StreamingMode.SSE` for text-based interactions via HTTP streaming with the standard Gemini API. It also shows the corresponding `response_modalities` for each mode.

```python
from google.adk.agents.run_config import RunConfig, StreamingMode

# BIDI streaming for real-time audio/video
run_config = RunConfig(
    streaming_mode=StreamingMode.BIDI,
    response_modalities=["AUDIO"]  # Supports audio/video modalities
)
```

```python
# SSE streaming for text-based interactions
run_config = RunConfig(
    streaming_mode=StreamingMode.SSE,
    response_modalities=["TEXT"]  # Text-only modality
)
```

--------------------------------

### GET /sessions/:id - getSession

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/InMemorySessionService

Retrieves a specific session by its identifier. Returns the session instance if found, or undefined if the session does not exist.

```APIDOC
## GET /sessions/:id

### Description
Retrieves a session by its unique identifier.

### Method
GET

### Signature
```typescript
getSession(request: GetSessionRequest): Promise<Session | undefined>
```

### Parameters
#### Request Body
- **request** (GetSessionRequest) - Required - The request to get a session, containing the session identifier

### Returns
- **Promise<Session | undefined>** - A promise that resolves to the session instance if found, or undefined if not found
```

--------------------------------

### Initialize and link main and support ADK agents

Source: https://google.github.io/adk-docs/tools-custom

This code initializes two ADK `Agent` objects: `main_agent` and `support_agent`. The `main_agent` is configured as the first point of contact, capable of answering general queries and using the `check_and_transfer` tool for urgent requests. The `support_agent` is a specialized agent for urgent issues. Crucially, the `support_agent` is added as a sub-agent to the `main_agent` to enable seamless transfers between them.

```python
main_agent = Agent(
    model='gemini-2.0-flash',
    name='main_agent',
    instruction="""You are the first point of contact for customer support of an analytics tool. Answer general queries. If the user indicates urgency, use the 'check_and_transfer' tool.""",
    tools=[check_and_transfer]
)

support_agent = Agent(
    model='gemini-2.0-flash',
    name='support_agent',
    instruction="""You are the dedicated support agent. Mentioned you are a support handler and please help the user with their urgent issue."""
)

main_agent.sub_agents = [support_agent]
```

--------------------------------

### GET /apps/{appName}/users/{userId}/sessions/{sessionId}/artifacts/{artifactName}/versions

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Lists the available versions for a specific artifact.

```APIDOC
## GET /apps/{appName}/users/{userId}/sessions/{sessionId}/artifacts/{artifactName}/versions

### Description
Lists the available versions for a specific artifact.

### Method
GET

### Endpoint
/apps/{appName}/users/{userId}/sessions/{sessionId}/artifacts/{artifactName}/versions

### Parameters
#### Path Parameters
- **appName** (String) - Required - The application name.
- **userId** (String) - Required - The user ID.
- **sessionId** (String) - Required - The session ID.
- **artifactName** (String) - Required - The name of the artifact.

#### Query Parameters
(None)

#### Request Body
(None)

### Request Example
{}

### Response
#### Success Response (200)
- **versions** (List<Integer>) - A list of version numbers (integers).

#### Response Example
{
  "example": [
    1,
    2,
    3
  ]
}
```

--------------------------------

### LlmRequest.tools() - GET Available Tools

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/tools/class-use/BaseTool

Returns a map of tools available to the LLM for function calling. This method provides tools in a map format keyed by tool identifiers.

```APIDOC
## GET LlmRequest.tools()

### Description
Returns a map of tools available to the LLM for function calling operations.

### Method Signature
```java
abstract Map<String,BaseTool> tools()
```

### Return Type
- **Map<String,BaseTool>** - Map of tool identifiers to BaseTool instances
```

--------------------------------

### Illustrate Typical Java Project Structure

Source: https://google.github.io/adk-docs/get-started/quickstart

This snippet illustrates a typical project folder structure for a Java application. It includes common elements like `pom.xml` (or `build.gradle`) for dependency management, source code directories under `src/main/java`, and a `test` directory, showing a common place for agents within the project.

```text
project_folder/
├── pom.xml (or build.gradle)
├── src/
├── └── main/
│       └── java/
│           └── agents/
│               └── multitool/
└── test/

```

--------------------------------

### GET state Property

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/CallbackContext

Accesses the delta-aware state of the current session. This read-only property provides access to the mutable session state.

```APIDOC
## GET state

### Description
Gets the delta-aware state of the current session from the callback context.

### Method
GET

### Property
state

### Returns
- **state** (State) - The current session state with delta awareness

### Example
```typescript
const sessionState = context.state;
console.log(`Current state:`, sessionState);
```
```

--------------------------------

### Testing Proactivity and Affective Dialog

Source: https://google.github.io/adk-docs/streaming/dev-guide/part5

Guidelines and test cases for verifying proactive behavior and affective dialog functionality in the Gemini Live API. Includes scenarios for testing emotional response detection and unprompted assistance.

```APIDOC
## Testing Proactivity and Affective Dialog

### Description
Test procedures to verify proactive behavior and affective dialog are functioning correctly in your Gemini Live API implementation.

### Test Case 1: Create Open-Ended Context

#### Objective
Verify model offers suggestions and follow-up questions without explicit prompts.

#### Input
```
User: "I'm planning a trip to Japan next month."
```

#### Expected Behavior
- Model offers travel suggestions
- Model asks follow-up questions about preferences, budget, duration
- Model proactively provides relevant information

### Test Case 2: Test Emotional Response

#### Objective
Verify model detects emotional cues and adapts response style.

#### Input
```
User: [frustrated tone] "This isn't working at all!"
```

#### Expected Behavior
- Model acknowledges frustration
- Model adjusts response tone to be empathetic
- Model offers immediate assistance or troubleshooting

### Test Case 3: Monitor Unprompted Responses

#### Objective
Verify model exhibits appropriate proactive behaviors.

#### Expected Behaviors
- Model occasionally offers relevant information without being asked
- Model ignores truly irrelevant input
- Model anticipates user needs based on conversation context
- Model provides suggestions based on user history or preferences

### When to Disable Proactivity and Affective Dialog

Consider disabling these features for:
- **Formal/Professional Contexts** - Where emotional adaptation is inappropriate
- **High-Precision Tasks** - Where predictability is critical
- **Accessibility Applications** - Where consistent behavior is expected
- **Testing/Debugging** - Where deterministic behavior is needed
```

--------------------------------

### Activate Python Virtual Environment

Source: https://google.github.io/adk-docs/get-started/installation

Activates the Python virtual environment with OS-specific commands. Use the appropriate command for your operating system: source command for Mac/Linux or batch/PowerShell scripts for Windows.

```bash
# Mac / Linux
source .venv/bin/activate

# Windows CMD:
.venv\Scripts\activate.bat

# Windows PowerShell:
.venv\Scripts\Activate.ps1
```

--------------------------------

### Create Claude Vertex AI Agent with Direct Instantiation - Java

Source: https://google.github.io/adk-docs/agents/models

Complete Java implementation demonstrating direct instantiation of the Claude model wrapper with VertexBackend configuration, including AnthropicOkHttpClient setup with GCP credentials and region configuration. Handles IOException for error management.

```java
import com.anthropic.client.AnthropicClient;
import com.anthropic.client.okhttp.AnthropicOkHttpClient;
import com.anthropic.vertex.backends.VertexBackend;
import com.google.adk.agents.LlmAgent;
import com.google.adk.models.Claude;
import com.google.auth.oauth2.GoogleCredentials;
import java.io.IOException;

public class ClaudeVertexAiAgent {

    public static LlmAgent createAgent() throws IOException {
        String claudeModelVertexAi = "claude-3-7-sonnet";

        AnthropicClient anthropicClient = AnthropicOkHttpClient.builder()
            .backend(
                VertexBackend.builder()
                    .region("us-east5")
                    .project("your-gcp-project-id")
                    .googleCredentials(GoogleCredentials.getApplicationDefault())
                    .build())
            .build();

        LlmAgent agentClaudeVertexAi = LlmAgent.builder()
            .model(new Claude(claudeModelVertexAi, anthropicClient))
            .name("claude_vertexai_agent")
            .instruction("You are an assistant powered by Claude 3 Sonnet on Vertex AI.")
            .build();

        return agentClaudeVertexAi;
    }

    public static void main(String[] args) {
        try {
            LlmAgent agent = createAgent();
            System.out.println("Successfully created agent: " + agent.name());
        } catch (IOException e) {
            System.err.println("Failed to create agent: " + e.getMessage());
            e.printStackTrace();
        }
    }
}
```

--------------------------------

### Create Session and Runner for Agent

Source: https://google.github.io/adk-docs/agents/llm-agents

Initialize an in-memory session service and create a session for the agent, then instantiate a Runner to manage agent interactions. This setup is required before making agent calls.

```python
session_service = InMemorySessionService()
session = session_service.create_session(app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID)
runner = Runner(agent=agent, app_name=APP_NAME, session_service=session_service)
```

--------------------------------

### CONFIGURE Google Calendar Toolset with OAuth2 Authentication

Source: https://google.github.io/adk-docs/tools-custom/authentication

This section provides an example of configuring the specialized `calendar_tool_set` with OAuth2 authentication, requiring a Google OAuth Client ID and Client Secret.

```APIDOC
## CONFIGURE Google Calendar Toolset with OAuth2 Authentication

### Description
Configures the Google Calendar toolset with OAuth2 credentials (client ID and client secret) specific to Google's authentication flow.

### Method
CONFIGURATION

### Endpoint
calendar_tool_set.configure_auth

### Parameters
#### Request Body
- **client_id** (string) - Required - Your Google OAuth client ID.
- **client_secret** (string) - Required - Your Google OAuth client secret.

### Request Example
```python
# Example: Configuring Google Calendar Tools
from google.adk.tools.google_api_tool import calendar_tool_set

client_id = "YOUR_GOOGLE_OAUTH_CLIENT_ID.apps.googleusercontent.com"
client_secret = "YOUR_GOOGLE_OAUTH_CLIENT_SECRET"

# Use the specific configure method for this toolset type
calendar_tool_set.configure_auth(
    client_id=oauth_client_id, client_secret=oauth_client_secret
)

# agent = LlmAgent(..., tools=calendar_tool_set.get_tool('calendar_tool_set'))
```

### Response
#### Success Response (200)
- **status** (string) - Indicates successful configuration.

#### Response Example
N/A (Represents successful internal configuration)
```

--------------------------------

### GET /list-apps

Source: https://google.github.io/adk-docs/deploy/cloud-run

Retrieves the list of available deployed applications. This endpoint helps verify the deployed application name and is useful for confirming successful deployment before running agent commands.

```APIDOC
## GET /list-apps

### Description
Lists all available deployed applications on the Cloud Run service. This endpoint is used to verify deployment and retrieve the app name needed for subsequent API calls.

### Method
GET

### Endpoint
/list-apps

### Parameters
#### Headers
- **Authorization** (string) - Required (if service is private) - Bearer token for authentication. Obtain using `gcloud auth print-identity-token`

### Request Example
```bash
curl -X GET -H "Authorization: Bearer $TOKEN" $APP_URL/list-apps
```

### Response
#### Success Response (200)
- **apps** (array) - List of available application names

#### Response Example
```json
{
  "apps": ["capital_agent", "other_agent"]
}
```

### Notes
- Adjust the `app_name` in subsequent commands based on this output
- The default app name is often the agent directory name (e.g., `capital_agent`)
- Omit the Authorization header if your service allows unauthenticated access
```

--------------------------------

### BaseToolset.isToolSelected() - GET Tool Selection Status

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/tools/class-use/BaseTool

Helper method that determines if a given tool is selected based on tool filters and predicates.

```APIDOC
## GET BaseToolset.isToolSelected()

### Description
Helper method that checks if a given tool is selected based on the provided tool filter and predicate test.

### Method Signature
```java
default boolean isToolSelected(
  BaseTool tool,
  Optional<Object> toolFilter,
  Optional<ReadonlyContext> readonlyContext
)
```

### Parameters
- **tool** (BaseTool) - Required - The tool to evaluate for selection
- **toolFilter** (Optional<Object>) - Required - Optional filter criteria for tool selection
- **readonlyContext** (Optional<ReadonlyContext>) - Required - Optional context for tool evaluation

### Return Type
- **boolean** - True if the tool is selected or passes the ToolPredicate test, false otherwise
```

--------------------------------

### Instantiate a Custom Toolset in Python

Source: https://google.github.io/adk-docs/tools-custom

This Python code demonstrates how to create an instance of the `SimpleMathToolset` class. It passes a custom prefix, 'calculator_', to the constructor, which will be used to name the tools within this specific toolset instance.

```python
math_toolset_instance = SimpleMathToolset(prefix="calculator_")
```

--------------------------------

### Configure Single Before-Agent Callback in Java

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/agents/SequentialAgent.Builder

Sets a single `Callbacks.BeforeAgentCallback` to be executed before the `SequentialAgent` begins its operation. This method maintains the fluent API for easy setup.

```java
@CanIgnoreReturnValue public SequentialAgent.Builder beforeAgentCallback(Callbacks.BeforeAgentCallback beforeAgentCallback)
```

--------------------------------

### Compile Java ADK Project with Maven

Source: https://google.github.io/adk-docs/get-started/streaming/quickstart-streaming-java

This command demonstrates how to compile a Java project using Maven's `mvn compile`. It verifies the project setup and ensures all classes are up to date, indicating a successful build environment.

```shell
mvn compile
```

--------------------------------

### Runner Constructor and Methods

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/runner/Runner

Details on how to instantiate the Runner class and use its methods for agent execution.

```APIDOC
## Runner API

### Description
The `Runner` class is the main class for the GenAI Agents runner. It provides methods to execute agents in various modes.

### Constructor

#### `Runner(BaseAgent agent, String appName, BaseArtifactService artifactService, BaseSessionService sessionService)`

*   **Description**: Creates a new `Runner` instance.
*   **Parameters**:
    *   `agent` (BaseAgent) - Required - The base agent to run.
    *   `appName` (String) - Required - The name of the application.
    *   `artifactService` (BaseArtifactService) - Required - The artifact service.
    *   `sessionService` (BaseSessionService) - Required - The session service.

### Methods

#### `agent()`

*   **Description**: Returns the `BaseAgent` associated with this runner.
*   **Method**: GET
*   **Endpoint**: N/A (Instance method)

#### `appName()`

*   **Description**: Returns the application name.
*   **Method**: GET
*   **Endpoint**: N/A (Instance method)

#### `artifactService()`

*   **Description**: Returns the `BaseArtifactService`.
*   **Method**: GET
*   **Endpoint**: N/A (Instance method)

#### `runAsync(Session session, com.google.genai.types.Content newMessage, RunConfig runConfig)`

*   **Description**: Runs the agent in the standard mode using a provided Session object.
*   **Method**: POST
*   **Endpoint**: N/A (Instance method)
*   **Parameters**:
    *   `session` (Session) - Required - The session to use for running the agent.
    *   `newMessage` (com.google.genai.types.Content) - Required - The new message to process.
    *   `runConfig` (RunConfig) - Required - The configuration for the run.
*   **Response**:
    *   Success Response (200): `io.reactivex.rxjava3.core.Flowable<Event>` - A stream of events generated by the agent.

#### `runAsync(String userId, String sessionId, com.google.genai.types.Content newMessage)`

*   **Description**: Asynchronously runs the agent for a given user and session, processing a new message and using a default `RunConfig`.
*   **Method**: POST
*   **Endpoint**: N/A (Instance method)
*   **Parameters**:
    *   `userId` (String) - Required - The ID of the user.
    *   `sessionId` (String) - Required - The ID of the session.
    *   `newMessage` (com.google.genai.types.Content) - Required - The new message to process.
*   **Response**:
    *   Success Response (200): `io.reactivex.rxjava3.core.Flowable<Event>` - A stream of events generated by the agent.

#### `runAsync(String userId, String sessionId, com.google.genai.types.Content newMessage, RunConfig runConfig)`

*   **Description**: Runs the agent in the standard mode.
*   **Method**: POST
*   **Endpoint**: N/A (Instance method)
*   **Parameters**:
    *   `userId` (String) - Required - The ID of the user.
    *   `sessionId` (String) - Required - The ID of the session.
    *   `newMessage` (com.google.genai.types.Content) - Required - The new message to process.
    *   `runConfig` (RunConfig) - Required - The configuration for the run.
*   **Response**:
    *   Success Response (200): `io.reactivex.rxjava3.core.Flowable<Event>` - A stream of events generated by the agent.

#### `runLive(Session session, LiveRequestQueue liveRequestQueue, RunConfig runConfig)`

*   **Description**: Runs the agent in live mode, appending generated events to the session.
*   **Method**: POST
*   **Endpoint**: N/A (Instance method)
*   **Parameters**:
    *   `session` (Session) - Required - The session to use for live mode.
    *   `liveRequestQueue` (LiveRequestQueue) - Required - The queue for live requests.
    *   `runConfig` (RunConfig) - Required - The configuration for the run.
*   **Response**:
    *   Success Response (200): `io.reactivex.rxjava3.core.Flowable<Event>` - A stream of events generated by the agent.

#### `runLive(String userId, String sessionId, LiveRequestQueue liveRequestQueue, RunConfig runConfig)`

*   **Description**: Retrieves the session and runs the agent in live mode.
*   **Method**: POST
*   **Endpoint**: N/A (Instance method)
*   **Parameters**:
    *   `userId` (String) - Required - The ID of the user.
    *   `sessionId` (String) - Required - The ID of the session.
    *   `liveRequestQueue` (LiveRequestQueue) - Required - The queue for live requests.
    *   `runConfig` (RunConfig) - Required - The configuration for the run.
*   **Response**:
    *   Success Response (200): `io.reactivex.rxjava3.core.Flowable<Event>` - A stream of events generated by the agent.

#### `runWithSessionId(String sessionId, com.google.genai.types.Content newMessage, RunConfig runConfig)`

*   **Description**: Runs the agent asynchronously with a default user ID.
*   **Method**: POST
*   **Endpoint**: N/A (Instance method)
*   **Parameters**:
    *   `sessionId` (String) - Required - The ID of the session.
    *   `newMessage` (com.google.genai.types.Content) - Required - The new message to process.
    *   `runConfig` (RunConfig) - Required - The configuration for the run.
*   **Response**:
    *   Success Response (200): `io.reactivex.rxjava3.core.Flowable<Event>` - A stream of events generated by the agent.

#### `sessionService()`

*   **Description**: Returns the `BaseSessionService`.
*   **Method**: GET
*   **Endpoint**: N/A (Instance method)

```

--------------------------------

### Execute Agent Streaming via cURL

Source: https://google.github.io/adk-docs/runtime/api-server

cURL command example for POST request to /run_sse endpoint on localhost:8000. Demonstrates how to invoke agent execution with streaming disabled and includes all required headers and request body parameters.

```bash
curl -X POST http://localhost:8000/run_sse \
  -H "Content-Type: application/json" \
  -d '{
    "appName": "my_sample_agent",
    "userId": "u_123",
    "sessionId": "s_abc",
    "newMessage": {
      "role": "user",
      "parts": [{"text": "What is the weather in New York?"}]
    },
    "streaming": false
  }'
```

--------------------------------

### AgentRefConfig Example for Sub-Agents (YAML)

Source: https://google.github.io/adk-docs/api-reference/agentconfig

This YAML snippet shows how to reference another agent using AgentRefConfig within the 'sub_agents' list of a parent agent. It demonstrates using 'config_path' to point to the configuration of the referenced agent.

```yaml
sub_agents:
  - config_path: "./agents/child_agent_config.yaml"
```

--------------------------------

### Invoke Agent with Different Reimbursement Scenarios in Python

Source: https://google.github.io/adk-docs/tools/function-tools

These Python code examples demonstrate how to invoke the `call_agent_async` function with different queries to simulate agent interactions for reimbursement requests. They illustrate both a scenario that might not require approval (50$) and one that does (200$), highlighting the use of `await` for notebook environments and commented `asyncio.run` calls for standalone scripts.

```python
# reimbursement that doesn't require approval
# asyncio.run(call_agent_async("Please reimburse 50$ for meals"))
await call_agent_async("Please reimburse 50$ for meals") # For Notebooks, uncomment this line and comment the above line
# reimbursement that requires approval
# asyncio.run(call_agent_async("Please reimburse 200$ for meals"))
await call_agent_async("Please reimburse 200$ for meals") # For Notebooks, uncomment this line and comment the above line
```

--------------------------------

### GET /apps/{appName}/users/{userId}/sessions/{sessionId}/artifacts

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Lists the names of all artifacts associated with a session.

```APIDOC
## GET /apps/{appName}/users/{userId}/sessions/{sessionId}/artifacts

### Description
Lists the names of all artifacts associated with a session.

### Method
GET

### Endpoint
/apps/{appName}/users/{userId}/sessions/{sessionId}/artifacts

### Parameters
#### Path Parameters
- **appName** (String) - Required - The application name.
- **userId** (String) - Required - The user ID.
- **sessionId** (String) - Required - The session ID.

#### Query Parameters
(None)

#### Request Body
(None)

### Request Example
{}

### Response
#### Success Response (200)
- **artifactNames** (List<String>) - A list of artifact names.

#### Response Example
{
  "example": [
    "artifact1",
    "artifact2"
  ]
}
```

--------------------------------

### Instruction Framework

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/agents/package-summary

The Instruction framework allows providing guidance to agents through static instructions or dynamically constructed instructions based on execution context, enabling flexible agent behavior customization.

```APIDOC
## Instruction - Agent Guidance

### Description
Represents instructions provided to agents to guide their behavior.

### Package
com.google.adk.agents

### Type
Interface with nested implementations

### Instruction Types

#### Instruction.Static

##### Description
Plain instruction directly provided to the agent.

##### Type
Class implementing Instruction

##### Characteristics
- Constant instruction text
- Set at configuration time
- Same for all invocations

##### Use Cases
- Fixed system prompts
- Permanent behavior guidelines
- Static role definitions

---

#### Instruction.Provider

##### Description
Returns an instruction dynamically constructed from the given context.

##### Type
Interface

##### Characteristics
- Dynamic instruction generation
- Context-aware instruction building
- Can vary per invocation

##### Method
- **getInstruction(ReadonlyContext)** - Generates instruction based on context

##### Use Cases
- Context-sensitive instructions
- Runtime-generated prompts
- Adaptive behavior guidance

### Usage Pattern
- Static instructions for consistent behavior
- Provider-based instructions for dynamic guidance
```

--------------------------------

### GET invocationId Property

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/CallbackContext

Retrieves the unique invocation ID for the current agent execution. This read-only property identifies the specific invocation context.

```APIDOC
## GET invocationId

### Description
Gets the current invocation ID from the callback context.

### Method
GET

### Property
invocationId

### Returns
- **invocationId** (string) - The unique identifier for the current invocation

### Example
```typescript
const id = context.invocationId;
console.log(`Invocation ID: ${id}`);
```
```

--------------------------------

### Configure Agent Speech Voice Precedence in Google ADK (Python)

Source: https://google.github.io/adk-docs/streaming/dev-guide/part5

This example demonstrates how `speech_config` precedence works in Google ADK. An agent's voice configured directly on its `Gemini` instance takes precedence over a `speech_config` provided in the `RunConfig`, allowing for default voice settings with agent-specific overrides.

```python
from google.genai import types
from google.adk.agents import Agent
from google.adk.models.google_llm import Gemini
from google.adk.agents.run_config import RunConfig
from google.adk.tools import google_search

# Create Gemini instance with custom voice
custom_llm = Gemini(
    model="gemini-2.5-flash-native-audio-preview-12-2025",
    speech_config=types.SpeechConfig(
        voice_config=types.VoiceConfig(
            prebuilt_voice_config=types.PrebuiltVoiceConfig(
                voice_name="Puck"  # Agent-level: highest priority
            )
        )
    )
)

# Agent uses the Gemini instance with custom voice
agent = Agent(
    model=custom_llm,
    tools=[google_search],
    instruction="You are a helpful assistant."
)

# RunConfig with default voice (will be overridden by agent's Gemini config)
run_config = RunConfig(
    response_modalities=["AUDIO"],
    speech_config=types.SpeechConfig(
        voice_config=types.VoiceConfig(
            prebuilt_voice_config=types.PrebuiltVoiceConfig(
                voice_name="Kore"  # This is overridden for the agent above
            )
        )
    )
)

```

--------------------------------

### GET agentName Property

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/CallbackContext

Retrieves the name of the current agent associated with this callback context. This read-only property provides access to the agent identifier.

```APIDOC
## GET agentName

### Description
Gets the current agent name from the callback context.

### Method
GET

### Property
agentName

### Returns
- **agentName** (string) - The name of the current agent

### Example
```typescript
const agent = context.agentName;
console.log(`Current agent: ${agent}`);
```
```

--------------------------------

### CALL runLive

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/BaseAgent

This method serves as the primary entry point for executing an agent through a live video or audio-based conversation. It facilitates the interaction and event generation during the agent's runtime.

```APIDOC
## CALL /runLive

### Description
Entry method to run an agent via video/audio-based conversation.

### Method
CALL

### Endpoint
runLive

### Parameters
#### Request Body
- **parentContext** (InvocationContext) - Required - The invocation context of the parent agent.

### Request Example
{
  "parentContext": {
    "sessionId": "string",
    "metadata": {}
  }
}

### Response
#### Success Response (Success)
- **yields** (Event) - An AsyncGenerator that yields event objects generated by the agent during the live conversation.

#### Response Example
{
  "event": {
    "type": "AGENT_EVENT_TYPE",
    "data": {}
  }
}
```

--------------------------------

### Instruction.Static Constructor

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/agents/Instruction.Static

Creates a new instance of the Instruction.Static record class with the provided instruction string. This constructor initializes the record component that holds the plain instruction text to be provided to the agent.

```APIDOC
## Constructor: Static

### Description
Creates an instance of a Static record class.

### Constructor Signature
```java
public Static(String instruction)
```

### Parameters
- **instruction** (String) - Required - The value for the instruction record component containing the plain instruction text to be provided to the agent

### Usage Example
```java
Instruction.Static staticInstruction = new Instruction.Static("Process user input");
```
```

--------------------------------

### GET /list-apps

Source: https://google.github.io/adk-docs/runtime/api-server

Returns a list of all agent applications discovered by the server. This utility endpoint provides a simple way to discover available agents running on the API server.

```APIDOC
## GET /list-apps

### Description
Returns a list of all agent applications discovered by the server.

### Method
GET

### Endpoint
/list-apps

### Parameters
None

### Response
#### Success Response (200)
- **agents** (array of strings) - List of available agent application names

#### Response Example
```json
["my_sample_agent", "another_agent"]
```

### Request Example
```bash
curl -X GET http://localhost:8000/list-apps
```
```

--------------------------------

### Trace Agent Interactions with Tools

Source: https://google.github.io/adk-docs/observability/phoenix

Demonstrates how to set up an agent with a tool and run it asynchronously. All interactions, including tool calls and responses, will be automatically traced and sent to Phoenix due to the prior setup.

```python
import nest_asyncio
nest_asyncio.apply()

from google.adk.agents import Agent
from google.adk.runners import InMemoryRunner
from google.genai import types

# Define a tool function
def get_weather(city: str) -> dict:
    """Retrieves the current weather report for a specified city.

    Args:
        city (str): The name of the city for which to retrieve the weather report.

    Returns:
        dict: status and result or error msg.
    """
    if city.lower() == "new york":
        return {
            "status": "success",
            "report": (
                "The weather in New York is sunny with a temperature of 25 degrees"
                " Celsius (77 degrees Fahrenheit)."
            ),
        }
    else:
        return {
            "status": "error",
            "error_message": f"Weather information for '{city}' is not available.",
        }

# Create an agent with tools
agent = Agent(
    name="weather_agent",
    model="gemini-2.0-flash-exp",
    description="Agent to answer questions using weather tools.",
    instruction="You must use the available tools to find an answer.",
    tools=[get_weather]
)

app_name = "weather_app"
user_id = "test_user"
session_id = "test_session"
runner = InMemoryRunner(agent=agent, app_name=app_name)
session_service = runner.session_service

await session_service.create_session(
    app_name=app_name,
    user_id=user_id,
    session_id=session_id
)

# Run the agent (all interactions will be traced)
async for event in runner.run_async(
    user_id=user_id,
    session_id=session_id,
    new_message=types.Content(role="user", parts=[
        types.Part(text="What is the weather in New York?")]
    )
):
    if event.is_final_response():
        print(event.content.parts[0].text.strip())

```

--------------------------------

### Example ADK Project Directory Structure

Source: https://google.github.io/adk-docs/grounding/google_search_grounding

Illustrates the expected directory structure for both Python and TypeScript ADK projects after setting up the agent and environment. This helps visualize the placement of agent modules, configuration files, and package management files.

```plaintext
my_project/
    google_search_agent/
        __init__.py
        agent.py
    .env
```

```plaintext
my_project/
    google_search_agent/
        agent.ts
    package.json
    tsconfig.json
    .env
```

--------------------------------

### GET SSE Server Configuration

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/tools/mcp/SseServerParameters

Retrieves the complete SSE server configuration including the server URL, headers, and timeout settings. This represents the configuration state of an SseServerParameters instance.

```APIDOC
## GET SSE Server Configuration

### Description
Retrieves the Server-Sent Events server configuration parameters including URL, headers, and timeout values.

### Method
GET

### Returns

#### Response Body
```
SseServerParameters Configuration:
- url (String): The SSE server URL
- headers (ImmutableMap<String,Object>): Optional connection headers
- timeout (Duration): Initial connection timeout
- sseReadTimeout (Duration): SSE stream read timeout
```

### Response Fields

#### url
- **Type**: String
- **Description**: The URL of the SSE server to connect to
- **Required**: Yes

#### headers
- **Type**: ImmutableMap<String,Object>
- **Description**: Optional headers to include in the SSE connection request
- **Required**: No
- **Nullable**: Yes

#### timeout
- **Type**: Duration
- **Description**: The timeout duration for the initial connection attempt
- **Required**: Yes

#### sseReadTimeout
- **Type**: Duration
- **Description**: The timeout duration for reading data from the SSE stream
- **Required**: Yes

### Response Example
```json
{
  "url": "https://sse.server.example.com/events",
  "headers": {
    "Authorization": "Bearer token123",
    "Custom-Header": "value"
  },
  "timeout": "PT30S",
  "sseReadTimeout": "PT60S"
}
```
```

--------------------------------

### ADK CLI Start API Server for Agents

Source: https://google.github.io/adk-docs/api-reference/cli/cli

Initiates a FastAPI server to host agents, allowing external interaction. The command requires specifying a directory containing agent definitions (`AGENTS_DIR`) and provides extensive options for server configuration, logging, and integration with various services like session management and artifact storage.

```bash
adk api_server [OPTIONS] [AGENTS_DIR]
```

```bash
adk api_server –session_service_uri=[uri] –port=[port] path/to/agents_dir
```

--------------------------------

### Get Response Body from HttpApiResponse in Java

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/sessions/HttpApiResponse

Retrieves the HttpResponseBody from the HttpApiResponse. This method is specified in the parent ApiResponse class.

```java
public okhttp3.ResponseBody getResponseBody()
```

--------------------------------

### Create OpenAPI Tool with OAuth2 Authentication

Source: https://google.github.io/adk-docs/tools/authentication

Shows how to configure an OpenAPI toolset with OAuth2 authentication scheme and credentials. Includes setup of OAuth2 flows with Google authorization and token endpoints, suitable for APIs requiring user consent-based access.

```python
from google.adk.tools.openapi_tool.openapi_spec_parser.openapi_toolset import OpenAPIToolset
from fastapi.openapi.models import OAuth2
from fastapi.openapi.models import OAuthFlowAuthorizationCode
from fastapi.openapi.models import OAuthFlows
from google.adk.auth import AuthCredential
from google.adk.auth import AuthCredentialTypes
from google.adk.auth import OAuth2Auth

auth_scheme = OAuth2(
    flows=OAuthFlows(
        authorizationCode=OAuthFlowAuthorizationCode(
            authorizationUrl="https://accounts.google.com/o/oauth2/auth",
            tokenUrl="https://oauth2.googleapis.com/token",
            scopes={
                "https://www.googleapis.com/auth/calendar": "calendar scope"
            },
        )
    )
)
auth_credential = AuthCredential(
    auth_type=AuthCredentialTypes.OAUTH2,
    oauth2=OAuth2Auth(
        client_id=YOUR_OAUTH_CLIENT_ID,
        client_secret=YOUR_OAUTH_CLIENT_SECRET
    ),
)

calendar_api_toolset = OpenAPIToolset(
    spec_str=google_calendar_openapi_spec_str,
    spec_str_type='yaml',
    auth_scheme=auth_scheme,
    auth_credential=auth_credential,
)
```

--------------------------------

### Generate Get Operation Request (Java)

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/tools/applicationintegrationtoolset/ConnectionsClient

Generates the request structure for retrieving an entity. This static utility method returns an ImmutableMap<String, Object> representing the request.

```java
public static com.google.common.collect.ImmutableMap<String,Object> getOperationRequest()
```

--------------------------------

### Setup LLM Agent with After-Callback and InMemoryRunner

Source: https://google.github.io/adk-docs/callbacks/types-of-callbacks

Creates an LlmAgent configured with the after_agent_callback using builder pattern, then initializes an InMemoryRunner with the agent to manage session execution. The runner provides both the agent and session service for running multiple scenarios.

```java
public void defineAgentAndRunScenarios() {
  LlmAgent llmAgentWithAfterCb =
      LlmAgent.builder()
          .name(APP_NAME)
          .model(MODEL_NAME)
          .description("An LLM agent demonstrating after_agent_callback for output modification")
          .instruction("You are a simple agent. Just say 'Processing complete!'")
          .afterAgentCallback(this::modifyOutputAfterAgent)
          .build();

  InMemoryRunner runner = new InMemoryRunner(llmAgentWithAfterCb, APP_NAME);
```

--------------------------------

### Create Remote Prime Agent in Go using A2A

Source: https://google.github.io/adk-docs/a2a/quickstart-consuming-go

This Go function `newPrimeAgent` creates an instance of a remote agent designed to check if numbers are prime. It uses `remoteagent.NewA2A` and requires configuration details such as `Name`, `Description`, and the `AgentCardSource` URL, which specifies the endpoint for the remote agent.

```go
func newPrimeAgent() (agent.Agent, error) {
    remoteAgent, err := remoteagent.NewA2A(remoteagent.A2AConfig{
        Name:            "prime_agent",
        Description:     "Agent that handles checking if numbers are prime.",
        AgentCardSource: "http://localhost:8001",
    })
    if err != nil {
        return nil, fmt.Errorf("failed to create remote prime agent: %w", err)
    }
    return remoteAgent, nil
}
```

--------------------------------

### Configure Go LLM Agents for Parallel Research

Source: https://google.github.io/adk-docs/agents/workflow-agents/parallel-agents

Illustrates the creation of multiple specialized `llmagent.New` instances in Go, each designed to research a specific topic (e.g., Renewable Energy, EV Technology, Carbon Capture). Each agent uses a Google Search tool, summarizes findings concisely, and outputs the summary to a specific `OutputKey` for subsequent processing. It also includes the necessary model initialization.

```go
model, err := gemini.NewModel(ctx, modelName, &genai.ClientConfig{})
if err != nil {
    return fmt.Errorf("failed to create model: %v", err)
}

// --- 1. Define Researcher Sub-Agents (to run in parallel) ---
researcher1, err := llmagent.New(llmagent.Config{
    Name:  "RenewableEnergyResearcher",
    Model: model,
    Instruction: "You are an AI Research Assistant specializing in energy.\n Research the latest advancements in 'renewable energy sources'.\n Use the Google Search tool provided.\n Summarize your key findings concisely (1-2 sentences).\n Output *only* the summary.",
    Description: "Researches renewable energy sources.",
    OutputKey:   "renewable_energy_result"
})
if err != nil {
    return err
}
researcher2, err := llmagent.New(llmagent.Config{
    Name:  "EVResearcher",
    Model: model,
    Instruction: "You are an AI Research Assistant specializing in transportation.\n Research the latest developments in 'electric vehicle technology'.\n Use the Google Search tool provided.\n Summarize your key findings concisely (1-2 sentences).\n Output *only* the summary.",
    Description: "Researches electric vehicle technology.",
    OutputKey:   "ev_technology_result"
})
if err != nil {
    return err
}
researcher3, err := llmagent.New(llmagent.Config{
    Name:  "CarbonCaptureResearcher",
    Model: model,
    Instruction: "You are an AI Research Assistant specializing in climate solutions.\n Research the current state of 'carbon capture methods'.\n Use the Google Search tool provided.\n Summarize your key findings concisely (1-2 sentences).\n Output *only* the summary.",
    Description: "Researches carbon capture methods.",
    OutputKey:   "carbon_capture_result"
})
if err != nil {
    return err
}
```

--------------------------------

### POST /plugin-manager

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/PluginManager

Initializes a new PluginManager instance, optionally registering a predefined list of plugins upon creation.

```APIDOC
## POST /plugin-manager

### Description
Initializes the PluginManager service, optionally registering an initial list of plugins upon construction.

### Method
POST

### Endpoint
/plugin-manager

### Parameters
#### Request Body
- **plugins** (BasePlugin[]) - Optional - An optional list of plugins to register upon initialization.

### Request Example
```json
{
  "plugins": [
    {
      "name": "MyPlugin",
      "version": "1.0.0"
    }
  ]
}
```

### Response
#### Success Response (200)
- **PluginManager** (object) - The newly initialized PluginManager instance.

#### Response Example
```json
{}
```
```

--------------------------------

### Async Agent Function Invocation Examples - Python

Source: https://google.github.io/adk-docs/tools-custom/function-tools

Demonstrates multiple ways to invoke the async agent function for reimbursement requests with different approval requirements. Shows both asyncio.run() pattern for standalone scripts and direct await for Jupyter notebooks/Colab environments.

```python
# Note: In Colab, you can directly use 'await' at the top level.
# If running this code as a standalone Python script, you'll need to use asyncio.run() or manage the event loop.

# reimbursement that doesn't require approval
# asyncio.run(call_agent_async("Please reimburse 50$ for meals"))
await call_agent_async("Please reimburse 50$ for meals") # For Notebooks, uncomment this line and comment the above line
# reimbursement that requires approval
# asyncio.run(call_agent_async("Please reimburse 200$ for meals"))
await call_agent_async("Please reimburse 200$ for meals") # For Notebooks, uncomment this line and comment the above line
```

--------------------------------

### Define Stock Price Tool Arguments and Mock Data in Go

Source: https://google.github.io/adk-docs/tools/function-tools

This Go snippet provides the initial setup for an LLM agent, including necessary imports from the Google ADK and GenAI libraries. It defines a mock in-memory database for stock prices and the struct `getStockPriceArgs` to strongly type the parameters for a stock price retrieval function, demonstrating how to structure tool inputs in Go.

```go
import (
    "google.golang.org/adk/agent"
    "google.golang.org/adk/agent/llmagent"
    "google.golang.org/adk/model/gemini"
    "google.golang.org/adk/runner"
    "google.golang.org/adk/session"
    "google.golang.org/adk/tool"
    "google.golang.org/adk/tool/functiontool"
    "google.golang.org/genai"
)

// Copyright 2025 Google LLC
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//     http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.

package main

import (
    "context"
    "fmt"
    "log"
    "strings"

    "google.golang.org/adk/agent"
    "google.golang.org/adk/agent/llmagent"
    "google.golang.org/adk/model/gemini"
    "google.golang.org/adk/runner"
    "google.golang.org/adk/session"
    "google.golang.org/adk/tool"
    "google.golang.org/adk/tool/agenttool"
    "google.golang.org/adk/tool/functiontool"

    "google.golang.org/genai"
)

// mockStockPrices provides a simple in-memory database of stock prices
// to simulate a real-world stock data API. This allows the example to
// demonstrate tool functionality without making external network calls.
var mockStockPrices = map[string]float64{
    "GOOG": 300.6,
    "AAPL": 123.4,
    "MSFT": 234.5,
}

// getStockPriceArgs defines the schema for the arguments passed to the getStockPrice tool.
// Using a struct is the recommended approach in the Go ADK as it provides strong
// typing and clear validation for the expected inputs.
type getStockPriceArgs struct {
```

--------------------------------

### LlmAgent.tools() - GET Agent Tool List

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/tools/class-use/BaseTool

Returns the list of tools available to the LLM agent. This method provides direct access to the tools field that is used by the canonicalTools() methods.

```APIDOC
## GET LlmAgent.tools()

### Description
Returns the list of tools configured for this LLM agent.

### Method Signature
```java
List<BaseTool> tools()
```

### Return Type
- **List<BaseTool>** - Unmodifiable list of tools available to the agent
```

--------------------------------

### Configure Java Gradle Project with ADK

Source: https://google.github.io/adk-docs/get-started/installation

Gradle build.gradle configuration for Java ADK projects including google-adk core library and google-adk-dev package. Requires javac to be configured with -parameters flag for proper schema handling.

```gradle
dependencies {
    implementation 'com.google.adk:google-adk:0.5.0'
    implementation 'com.google.adk:google-adk-dev:0.5.0'
}
```

--------------------------------

### Inject ADK Session State into LlmAgent Instructions using Templating (Python)

Source: https://google.github.io/adk-docs/sessions/state

This Python example shows how to create an LlmAgent and dynamically inject values from the session.state into its instruction string. By enclosing a state key in curly braces ({key}), the framework automatically replaces it with the corresponding value from session.state before passing the instruction to the LLM, enabling context-aware instructions.

```Python
from google.adk.agents import LlmAgent

story_generator = LlmAgent(
    name="StoryGenerator",
    model="gemini-2.0-flash",
    instruction="""Write a short story about a cat, focusing on the theme: {topic}."""
)

# Assuming session.state['topic'] is set to "friendship", the LLM
# will receive the following instruction:
```

--------------------------------

### Get FunctionDeclaration - Java

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/tools/applicationintegrationtoolset/IntegrationConnectorTool

Retrieves the FunctionDeclaration representation of the IntegrationConnectorTool. This method is inherited from the BaseTool class and overrides the superclass implementation.

```java
public Optional<com.google.genai.types.FunctionDeclaration> declaration()
Gets the FunctionDeclaration representation of this tool.
```

--------------------------------

### JavaScript: Setting Up AudioWorklet for PCM Playback

Source: https://google.github.io/adk-docs/streaming/dev-guide/part5

This JavaScript function initializes an `AudioContext` with a 24kHz sample rate, loads a custom `AudioWorklet` module (`pcm-player-processor.js`), and creates an `AudioWorkletNode`. The node is then connected to the audio destination, establishing the audio graph for low-latency PCM audio playback.

```javascript
// 2. Audio Player Setup
// Start audio player worklet
export async function startAudioPlayerWorklet() {
    // Create an AudioContext with 24kHz sample rate
    // This matches the Live API's output audio format (16-bit PCM @ 24kHz)
    // Note: Different from input rate (16kHz) - Live API outputs at higher quality
    const audioContext = new AudioContext({
        sampleRate: 24000
    });

    // Load the AudioWorklet module that will handle audio playback
    // AudioWorklet runs on audio rendering thread for smooth, low-latency playback
    const workletURL = new URL('./pcm-player-processor.js', import.meta.url);
    await audioContext.audioWorklet.addModule(workletURL);

    // Create an AudioWorkletNode using our custom PCM player processor
    // This node will receive audio data via postMessage and play it through speakers
    const audioPlayerNode = new AudioWorkletNode(audioContext, 'pcm-player-processor');

    // Connect the player node to the audio destination (speakers/headphones)
    // This establishes the audio graph: AudioWorklet → AudioContext.destination
    audioPlayerNode.connect(audioContext.destination);

    return [audioPlayerNode, audioContext];
}
```

--------------------------------

### Get User ID (Java)

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/sessions/Session

Retrieves the identifier of the user associated with this session. The user ID is returned as a string.

```java
public String userId()
```

--------------------------------

### GET /artifacts/versions - List All Versions

Source: https://google.github.io/adk-docs/artifacts

Retrieve a list of all available version numbers for a specific artifact filename. Useful for version history tracking and management.

```APIDOC
## GET /artifacts/versions - List All Versions

### Description
Lists all available version numbers for a specific artifact. This method is called on the artifact service to discover the complete version history.

### Method
GET

### Endpoint
/artifacts/versions

### Parameters
#### Query Parameters
- **filename** (string) - Required - The filename identifier to list versions for
- **scope** (string) - Optional - Either "session" or "user" to specify the namespace

### Request Example
```
GET /artifacts/versions?filename=monthly_report.pdf
GET /artifacts/versions?filename=user:settings.json&scope=user
```

### Response
#### Success Response (200)
- **filename** (string) - The filename of the artifact
- **versions** (array of integers) - List of all available version numbers

#### Response Example
```json
{
  "filename": "monthly_report.pdf",
  "versions": [0, 1, 2, 3]
}
```
```

--------------------------------

### GET /list-apps

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Lists available applications managed by the AgentController. Currently, this endpoint returns only the name of the configured root agent.

```APIDOC
## GET /list-apps

### Description
Lists available applications. Currently returns only the configured root agent's name.

### Method
GET

### Endpoint
/list-apps

### Parameters
#### Path Parameters

#### Query Parameters

#### Request Body

### Request Example
{}

### Response
#### Success Response (200)
- **Response Body** (List<String>) - A list containing the root agent's name.

#### Response Example
[
  "myRootAgent"
]
```

--------------------------------

### Get LLM Instance

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/models/LlmRegistry

Retrieves an LLM instance for a given model name, using a cached or newly created instance.

```APIDOC
## GET /getLlm

### Description
Returns an LLM instance for the given model name. It uses a cached instance if available, otherwise creates a new one using the registered factory.

### Method
GET

### Endpoint
/getLlm

### Parameters
#### Query Parameters
- **modelName** (String) - Required - The name of the LLM model to retrieve.

### Request Example
```
GET /getLlm?modelName=some_model_name
```

### Response
#### Success Response (200)
- **llmInstance** (BaseLlm) - The requested LLM instance.

#### Response Example
```json
{
  "llmInstance": {
    "modelName": "some_model_name",
    "version": "1.0"
    // ... other LLM properties
  }
}
```

#### Error Response (400)
- **error** (String) - "IllegalArgumentException: No factory matches the model name."
```

--------------------------------

### Configure Proactivity and Affective Dialog

Source: https://google.github.io/adk-docs/streaming/dev-guide/part5

Configure the Gemini Live API to enable proactive audio and affective dialog capabilities. Proactive audio allows the model to initiate responses and offer suggestions without explicit prompts. Affective dialog enables emotional detection and adaptation based on voice tone and content.

```APIDOC
## Configuration - Proactivity and Affective Dialog

### Description
Configure RunConfig to enable proactive audio and affective dialog features for more natural conversational interactions.

### Configuration Object

#### Properties
- **proactivity** (ProactivityConfig) - Optional - Enables proactive audio for the model to initiate responses and offer suggestions
  - **proactive_audio** (boolean) - Optional - When true, model can initiate responses without explicit prompts
- **enable_affective_dialog** (boolean) - Optional - When true, model analyzes and adapts to user emotions
- **response_modalities** (array) - Optional - Specifies response types (e.g., "AUDIO")
- **streaming_mode** (StreamingMode) - Optional - Sets streaming behavior (e.g., BIDI for bidirectional)

### Request Example
```python
from google.genai import types
from google.adk.agents.run_config import RunConfig

run_config = RunConfig(
    # Model can initiate responses without explicit prompts
    proactivity=types.ProactivityConfig(proactive_audio=True),
    # Model adapts to user emotions
    enable_affective_dialog=True
)
```

### Proactivity Capabilities
When enabled, the model can:
- Offer suggestions without being asked
- Provide follow-up information proactively
- Ignore irrelevant or off-topic input
- Anticipate user needs based on context

### Affective Dialog Capabilities
The model analyzes emotional cues in voice tone and content to:
- Detect user emotions (frustrated, happy, confused, etc.)
- Adapt response style and tone accordingly
- Provide empathetic responses in customer service scenarios
- Adjust formality based on detected sentiment

### Notes
- Proactive and affective behaviors are probabilistic
- Features are model-specific and only supported on native audio models
- Not available on half-cascade models
```

--------------------------------

### Deploy ADK Agent with Custom Cloud Run Service Options

Source: https://google.github.io/adk-docs/api-reference/cli/cli

This example illustrates deploying an ADK agent to Google Cloud Run while passing additional `gcloud run deploy` arguments, such as `--no-allow-unauthenticated` for public access and `--min-instances=2` for scaling. The double dash `--` acts as a separator, distinguishing `gcloud` specific flags from `adk` command arguments.

```bash
adk deploy cloud_run --project=[project] --region=[region] path/to/my_agent -- --no-allow-unauthenticated --min-instances=2
```

--------------------------------

### Populate Instruction Template with Session State and Artifacts (Java)

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/utils/InstructionUtils

This method populates placeholders in a given template string using values from the session state or saved artifacts. It supports specific placeholder syntaxes for session variables (e.g., '{user:name}') and artifacts (e.g., '{artifact.file_name}'), including optional placeholders marked with '?'. Invalid or missing optional placeholders are replaced with empty strings, while missing non-optional ones throw exceptions. It returns an RxJava Single emitting the processed string.

```java
import io.reactivex.rxjava3.core.Single;
import com.google.adk.utils.InvocationContext;
import com.google.adk.utils.Session;
import jakarta.ws.rs.core.Part;

public final class InstructionUtils {

    public static Single<String> injectSessionState(InvocationContext context, String template) {
        // Implementation details for populating placeholders
        // This is a placeholder for the actual logic described in the documentation.
        // The actual implementation would involve parsing the template, resolving keys
        // from context.session().state() or context.artifactService(), and handling optionality.
        
        // Example of how a result might be constructed (highly simplified):
        String resolvedTemplate = template;
        // ... logic to replace {user:name}, {artifact.knowledge.txt}, etc. ...
        
        return Single.just(resolvedTemplate);
    }

    // Assume InvocationContext, Session, and related classes/interfaces are defined elsewhere.
    // For demonstration purposes, defining minimal stubs:
    public static class InvocationContext {
        public Session session() { return new Session(); }
        public ArtifactService artifactService() { return new ArtifactService(); }
    }
    public static class Session {
        public State state() { return new State(); }
        public String appName() { return "defaultApp"; }
        public String userId() { return "defaultUser"; }
        public String id() { return "defaultSessionId"; }
    }
    public static class State {
        public void put(String key, String value) { /* stub */ }
        public String get(String key) { /* stub */ return null; }
    }
    public static class ArtifactService {
        public void saveArtifact(String appName, String userId, String sessionId, String fileName, Part part) { /* stub */ }
        public Part getArtifact(String appName, String userId, String sessionId, String fileName) { /* stub */ return null; }
    }

    // Example Usage from documentation:
    public static void main(String[] args) {
        InvocationContext context = new InvocationContext();
        Session session = context.session();

        session.state().put("user:name", "Alice");

        context.artifactService().saveArtifact(
            session.appName(), session.userId(), session.id(), "knowledge.txt", Part.fromText("Origins of the universe: At first, there was-"));

        String template = "You are {user:name}'s assistant. Answer questions based on your knowledge. Your knowledge: {artifact.knowledge.txt}." +
                          " Your extra knowledge: {artifact.missing_artifact.txt?}";

        Single<String> populatedStringSingle = InstructionUtils.injectSessionState(context, template);
        populatedStringSingle.subscribe(
            result -> System.out.println(result),
            error -> System.err.println("Error populating template: " + error.getMessage())
        );
    }
}
```

--------------------------------

### LiveRequest: Get Blob of the Request

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/agents/LiveRequest

Retrieves the blob associated with the LiveRequest. If a blob is set, it will be sent to the model in real-time mode.

```java
public abstract Optional<com.google.genai.types.Blob> blob()

```

--------------------------------

### LiveRequest: Get Content of the Request

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/agents/LiveRequest

Retrieves the content associated with the LiveRequest. If content is set, it will be sent to the model in a turn-by-turn mode.

```java
public abstract Optional<com.google.genai.types.Content> content()

```

--------------------------------

### State Management and Dirty Read in Go

Source: https://google.github.io/adk-docs/runtime

Demonstrates setting state in a before_agent_callback and reading it within a tool in the same invocation context using Go. The state change is locally visible but not yet committed by the Runner, allowing coordination between execution phases.

```go
// Code in before_agent_callback
// The callback would modify the context's session state directly.
// This change is local to the current invocation context.
ctx.State.Set("field_1", "value_1")
// State is locally set to 'value_1', but not yet committed by Runner

// ... agent runs ...

// Code in a tool called later *within the same invocation*
// Readable (dirty read), but 'value_1' isn't guaranteed persistent yet.
val := ctx.State.Get("field_1") // 'val' will likely be 'value_1' here
fmt.Printf("Dirty read value in tool: %v\n", val)

// Assume the event carrying the state_delta={'field_1': 'value_1'}
// is yielded *after* this tool runs and is processed by the Runner.
```

--------------------------------

### Go: Configure LLM Agent with Before-Model Guardrail Callback

Source: https://google.github.io/adk-docs/callbacks

Demonstrates how to instantiate a Gemini model, create an LLM agent with the guardrail callback registered in BeforeModelCallbacks, and set up a runner with an in-memory session service. This setup enables request inspection before LLM processing.

```Go
func runGuardrailExample() {
    const (
        appName = "GuardrailApp"
        userID  = "test_user_456"
    )
    ctx := context.Background()
    geminiModel, err := gemini.NewModel(ctx, modelName, &genai.ClientConfig{})
    if err != nil {
        log.Fatalf("Failed to create model: %v", err)
    }

    agentCfg := llmagent.Config{
        Name:                 "ChatAgent",
        Model:                geminiModel,
        BeforeModelCallbacks: []llmagent.BeforeModelCallback{onBeforeModelGuardrail},
    }
    chatAgent, err := llmagent.New(agentCfg)
    if err != nil {
        log.Fatalf("Failed to create agent: %v", err)
    }

    sessionService := session.InMemoryService()
    r, err := runner.New(runner.Config{
        AppName:        appName,
        Agent:          chatAgent,
        SessionService: sessionService,
    })
    if err != nil {
        log.Fatalf("Failed to create runner: %v", err)
    }
}
```

--------------------------------

### Configure Runner with Artifact Service - Go

Source: https://google.github.io/adk-docs/artifacts

Demonstrates Go implementation for creating a runner with artifact service support. Initializes Gemini model, creates LLM agent with instructions, sets up in-memory artifact and session services, and builds a runner with error handling.

```go
import (
  "context"
  "log"

  "google.golang.org/adk/agent/llmagent"
  "google.golang.org/adk/artifactservice"
  "google.golang.org/adk/llm/gemini"
  "google.golang.org/adk/runner"
  "google.golang.org/adk/sessionservice"
  "google.golang.org/genai"
)

// Create a new context.
ctx := context.Background()
// Set the app name.
const appName = "my_artifact_app"
// Create a new Gemini model.
model, err := gemini.NewModel(ctx, "gemini-2.5-flash", &genai.ClientConfig{})
if err != nil {
    log.Fatalf("Failed to create model: %v", err)
}

// Create a new LLM agent.
myAgent, err := llmagent.New(llmagent.Config{
    Model:       model,
    Name:        "artifact_user_agent",
    Instruction: "You are an agent that describes images.",
    BeforeModelCallbacks: []llmagent.BeforeModelCallback{
        BeforeModelCallback,
    },
})
if err != nil {
    log.Fatalf("Failed to create agent: %v", err)
}

// Create a new in-memory artifact service.
artifactService := artifact.InMemoryService()
// Create a new in-memory session service.
sessionService := session.InMemoryService()

// Create a new runner.
r, err := runner.New(runner.Config{
    Agent:           myAgent,
    AppName:         appName,
    SessionService:  sessionService,
    ArtifactService: artifactService, // Provide the service instance here
})
if err != nil {
    log.Fatalf("Failed to create runner: %v", err)
}
log.Printf("Runner created successfully: %v", r)
```

--------------------------------

### Get State from CallbackContext

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/agents/CallbackContext

Returns the delta-aware state of the current callback. This method overrides the state retrieval from the ReadonlyContext superclass.

```java
public State state()
```

--------------------------------

### FastAPI Application Entry Point with ADK Integration

Source: https://google.github.io/adk-docs/deploy/cloud-run

Python FastAPI application setup using ADK's `get_fast_api_app()` function for agent deployment. Configures session management, CORS allowed origins, and web interface serving. Uses environment variables for Cloud Run compatibility and uvicorn as the ASGI server.

```python
import os

import uvicorn
from fastapi import FastAPI
from google.adk.cli.fast_api import get_fast_api_app

# Get the directory where main.py is located
AGENT_DIR = os.path.dirname(os.path.abspath(__file__))
# Example session service URI (e.g., SQLite)
# Note: Use 'sqlite+aiosqlite' instead of 'sqlite' because DatabaseSessionService requires an async driver
SESSION_SERVICE_URI = "sqlite+aiosqlite:///./sessions.db"
# Example allowed origins for CORS
ALLOWED_ORIGINS = ["http://localhost", "http://localhost:8080", "*"]
# Set web=True if you intend to serve a web interface, False otherwise
SERVE_WEB_INTERFACE = True

# Call the function to get the FastAPI app instance
# Ensure the agent directory name ('capital_agent') matches your agent folder
app: FastAPI = get_fast_api_app(
    agents_dir=AGENT_DIR,
    session_service_uri=SESSION_SERVICE_URI,
    allow_origins=ALLOWED_ORIGINS,
    web=SERVE_WEB_INTERFACE,
)

# You can add more FastAPI routes or configurations below if needed
# Example:
# @app.get("/hello")
# async def read_root():
#     return {"Hello": "World"}

if __name__ == "__main__":
    # Use the PORT environment variable provided by Cloud Run, defaulting to 8080
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
```

--------------------------------

### Create RemoteA2aAgent Instance in Python

Source: https://google.github.io/adk-docs/a2a/quickstart-consuming

Demonstrates how to instantiate a RemoteA2aAgent by providing the agent name, description, and the URL path to the remote agent's card. The AGENT_CARD_WELL_KNOWN_PATH constant appends the standard path for accessing agent cards. This instance can then be used as a sub-agent in a parent agent.

```python
from google.adk.agents.remote_a2a_agent import AGENT_CARD_WELL_KNOWN_PATH
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent

prime_agent = RemoteA2aAgent(
    name="prime_agent",
    description="Agent that handles checking if numbers are prime.",
    agent_card=(
        f"http://localhost:8001/a2a/check_prime_agent{AGENT_CARD_WELL_KNOWN_PATH}"
    ),
)
```

--------------------------------

### Create and Activate Python Virtual Environment

Source: https://google.github.io/adk-docs/get-started/quickstart

Sets up an isolated Python virtual environment for the ADK project. Provides platform-specific activation commands for macOS/Linux and Windows (CMD and PowerShell). Required before installing dependencies to avoid conflicts with system packages.

```bash
# Create
python -m venv .venv
# Activate (each new terminal)
# macOS/Linux: source .venv/bin/activate
# Windows CMD: .venv\Scripts\activate.bat
# Windows PowerShell: .venv\Scripts\Activate.ps1
```

--------------------------------

### beforeRunCallback

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/BasePlugin

Callback executed before the ADK runner runs. This is the first callback to be called in the lifecycle, ideal for global setup or initialization tasks.

```APIDOC
## FUNCTION beforeRunCallback

### Description
Callback executed before the ADK runner runs.
This is the first callback to be called in the lifecycle, ideal for global setup or initialization tasks.

### Method
FUNCTION

### Endpoint
beforeRunCallback

### Parameters
#### Request Body
- **invocationContext** ({ invocationContext: InvocationContext }) - Required - The context for the entire invocation, containing session information, the root agent, etc.

### Request Example
{
  "invocationContext": {
    "invocationContext": "InvocationContextInstance"
  }
}

### Response
#### Success Response (200)
- **Promise<Content | undefined>** - An optional `Event` to be returned to the ADK. Returning a value to halt execution of the runner and ends the runner with that event. Return `undefined` to proceed normally.

#### Response Example
"EventObject"

```

--------------------------------

### Main Async Entry Point for ADK Authentication Workflow

Source: https://google.github.io/adk-docs/tools-custom/authentication

Defines the main asynchronous function entry point that orchestrates the complete authentication workflow. Uses asyncio.run() to execute the async_main() coroutine, enabling proper event loop management for the entire authentication request-response cycle and agent execution.

```python
if __name__ == '__main__':
    asyncio.run(async_main())
```

--------------------------------

### GET listArtifactKeys - List Artifact Filenames

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/GcsArtifactService

Lists all artifact filenames within a specific session. Returns an array of strings representing all artifact keys stored for the given app, user, and session.

```APIDOC
## GET listArtifactKeys

### Description
Lists all the artifact filenames within a session in Google Cloud Storage.

### Method
GET (async)

### Signature
```typescript
listArtifactKeys(request: ListArtifactKeysRequest): Promise<string[]>
```

### Parameters
#### Request Body
- **ListArtifactKeysRequest** (object) - Required - The request object containing session identifiers.
  - **appName** (string) - Required - Application name identifier.
  - **userId** (string) - Required - User ID identifier.
  - **sessionId** (string) - Required - Session ID to list artifacts for.

### Returns
- **Promise<string[]>** - A promise that resolves to an array of all artifact filenames within the session.

### Response Example
```typescript
[
  "artifact1.txt",
  "artifact2.json",
  "artifact3.png"
]
```
```

--------------------------------

### Google ADK Imports and Setup - TypeScript

Source: https://google.github.io/adk-docs/tools/function-tools

Imports core Google ADK components and dependencies for building agent-based systems. Includes LlmAgent, Runner, function tools, session management, and Zod for schema validation.

```typescript
import {
  LlmAgent,
  Runner,
  FunctionTool,
  LongRunningFunctionTool,
  InMemorySessionService,
  Event,
  stringifyContent,
} from "@google/adk";
import {z} from "zod";
import {Content, FunctionCall, FunctionResponse, createUserContent} from "@google/genai";
```

--------------------------------

### GET /traces/dict/{eventId}

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Retrieves trace information stored by the ApiServerSpanExporter based on event ID.

```APIDOC
## GET /traces/dict/{eventId}

### Description
Endpoint for retrieving trace information stored by the ApiServerSpanExporter, based on event ID.

### Method
GET

### Endpoint
/traces/dict/{eventId}

### Parameters
#### Path Parameters
- **eventId** (string) - Required - The event ID

### Response
#### Success Response (200)
- **traceData** (object) - Trace information dictionary
```

--------------------------------

### GoogleSearchTool Constructor

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/tools/GoogleSearchTool

Initializes a new instance of the GoogleSearchTool.

```APIDOC
## GoogleSearchTool()

### Description
Initializes a new instance of the GoogleSearchTool.

### Method
`GoogleSearchTool()`

### Endpoint
N/A (Constructor)

### Parameters
None

### Request Example
```json
{
  "constructor": "GoogleSearchTool()"
}
```

### Response
N/A (Constructor)
```

--------------------------------

### Create Empty .env Configuration File

Source: https://google.github.io/adk-docs/get-started/quickstart

Creates an empty .env file for storing environment variables and API credentials. Platform-specific commands for creating the file in multi_tool_agent directory. Will be populated with model configuration in subsequent setup steps.

```bash
touch multi_tool_agent/.env
```

```bash
type nul > multi_tool_agent\.env
```

--------------------------------

### Listing Artifacts (Java)

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/tools/ToolContext

Provides an example of how to list all attached artifact filenames within the current session using the ToolContext. Returns an RxJava3 Single emitting a list of strings.

```java
io.reactivex.rxjava3.core.Single<List<String>> artifacts = toolContext.listArtifacts();

artifacts.subscribe(filenames -> {
    // Process the list of filenames
});
```

--------------------------------

### Coordinator Pattern - transfer_to_agent - Python

Source: https://google.github.io/adk-docs/streaming/dev-guide/part3

Demonstrates dynamic routing in a coordinator multi-agent pattern. The coordinator analyzes user intent and routes to the appropriate specialist agent (e.g., billing) using transfer_to_agent. The run_live() loop continues seamlessly with the routed agent's responses.

```python
# Coordinator routes based on user intent
User: "I need help with billing"
Event: author="coordinator", function_call: transfer_to_agent(agent_name="billing")
# Stream continues with billing agent - same run_live() loop
Event: author="billing", text="I can help with your billing question..."
```

--------------------------------

### Import Google ADK Libraries and Dependencies in Python

Source: https://google.github.io/adk-docs/tutorials/agent-team

Imports essential libraries for Google ADK agent framework including Agent, LiteLlm for multi-model support, session management, and utilities for handling warnings and logging. This setup prepares the environment for building AI agents.

```python
import os
import asyncio
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from google.genai import types

import warnings
warnings.filterwarnings("ignore")

import logging
logging.basicConfig(level=logging.ERROR)

print("Libraries imported.")
```

--------------------------------

### Initialize ADK Agent with LiteLLM using OpenAI Provider for Ollama Backend

Source: https://google.github.io/adk-docs/agents/models

This Python snippet illustrates an alternative method to configure an `adk` agent. It uses `LiteLlm` with the `openai` provider, but with the intention of connecting to an Ollama backend. This setup requires specific environment variables (`OPENAI_API_BASE` and `OPENAI_API_KEY`) to redirect `openai` calls to the local Ollama server. The agent's purpose remains the same: rolling dice and checking prime numbers.

```python
root_agent = Agent(
    model=LiteLlm(model="openai/mistral-small3.1"),
    name="dice_agent",
    description=(
        "hello world agent that can roll a dice of 8 sides and check prime"
        " numbers."
    ),
    instruction="""
      You roll dice and answer questions about the outcome of the dice rolls.
    """,
    tools=[
        roll_die,
        check_prime,
    ],
)
```

--------------------------------

### Check Remote Agent Status - Agent Card JSON Response

Source: https://google.github.io/adk-docs/a2a/quickstart-exposing

Verify that the remote agent is running by retrieving the auto-generated agent card from the specified endpoint. The agent card contains metadata including capabilities, skills, protocol version, and tool descriptions for the hello_world agent with dice rolling and prime number checking capabilities.

```json
{"capabilities":{},"defaultInputModes":["text/plain"],"defaultOutputModes":["text/plain"],"description":"hello world agent that can roll a dice of 8 sides and check prime numbers.","name":"hello_world_agent","protocolVersion":"0.2.6","skills":[{"description":"hello world agent that can roll a dice of 8 sides and check prime numbers. \n      I roll dice and answer questions about the outcome of the dice rolls.\n      I can roll dice of different sizes.\n      I can use multiple tools in parallel by calling functions in parallel(in one request and in one round).\n      It is ok to discuss previous dice roles, and comment on the dice rolls.\n      When I are asked to roll a die, I must call the roll_die tool with the number of sides. Be sure to pass in an integer. Do not pass in a string.\n      I should never roll a die on my own.\n      When checking prime numbers, call the check_prime tool with a list of integers. Be sure to pass in a list of integers. I should never pass in a string.\n      I should not check prime numbers before calling the tool.\n      When I are asked to roll a die and check prime numbers, I should always make the following two function calls:\n      1. I should first call the roll_die tool to get a roll. Wait for the function response before calling the check_prime tool.\n      2. After I get the function response from roll_die tool, I should call the check_prime tool with the roll_die result.\n        2.1 If user asks I to check primes based on previous rolls, make sure I include the previous rolls in the list.\n      3. When I respond, I must include the roll_die result from step 1.\n      I should always perform the previous 3 steps when asking for a roll and checking prime numbers.\n      I should not rely on the previous history on prime results.\n    ","id":"hello_world_agent","name":"model","tags":["llm"]},{"description":"Roll a die and return the rolled result.\n\nArgs:\n  sides: The integer number of sides the die has.\n  tool_context: the tool context\nReturns:\n  An integer of the result of rolling the die.","id":"hello_world_agent-roll_die","name":"roll_die","tags":["llm","tools"]},{"description":"Check if a given list of numbers are prime.\n\nArgs:\n  nums: The list of numbers to check.\n\nReturns:\n  A str indicating which number is prime.","id":"hello_world_agent-check_prime","name":"check_prime","tags":["llm","tools"]}],"supportsAuthenticatedExtendedCard":false,"url":"http://localhost:8001","version":"0.0.1"}
```

--------------------------------

### runLive with Session and RunConfig

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/runner/Runner

Runs the agent in live mode, appending generated events to the session.

```APIDOC
## runLive with Session and RunConfig

### Description
Runs the agent in live mode, appending generated events to the session.

### Method
`public io.reactivex.rxjava3.core.Flowable<Event> runLive(Session session, LiveRequestQueue liveRequestQueue, RunConfig runConfig)`

### Parameters
#### Path Parameters
None

#### Query Parameters
None

#### Request Body
- **session** (Session) - Required - The session to run the agent in.
- **liveRequestQueue** (LiveRequestQueue) - Required - The queue for live requests.
- **runConfig** (RunConfig) - Required - Configuration for the agent run.

### Request Example
```json
{
  "session": {
    "sessionId": "sessionXYZ"
  },
  "liveRequestQueue": {},
  "runConfig": {
    "maxTokens": 100
  }
}
```

### Response
#### Success Response (200)
- **Flowable<Event>** - A stream of events from the agent.

#### Response Example
None
```

--------------------------------

### Get Action Schema (Java)

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/tools/applicationintegrationtoolset/ConnectionsClient

Retrieves the input and output JSON schema for a given action. The action name is required, and the method can throw IOException or InterruptedException.

```java
public ConnectionsClient.ActionSchema getActionSchema(String action) throws IOException, InterruptedException
```

--------------------------------

### LlmRequest.Builder - LiveConnectConfig Setup

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/models/LlmRequest.Builder

Sets the LiveConnectConfig for real-time connection configuration in the LLM request. This abstract method supports fluent builder pattern and returns a Builder instance for method chaining.

```java
public abstract LlmRequest.Builder liveConnectConfig(com.google.genai.types.LiveConnectConfig liveConnectConfig)
```

--------------------------------

### GET /runner/{appName}

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/runner/class-use/Runner

Retrieves a Runner instance associated with a specific application name. This API call provides access to the underlying Runner object for further interaction.

```APIDOC
## GET /runner/{appName}

### Description
Retrieves a Runner instance associated with a specific application name. This API call provides access to the underlying Runner object for further interaction.

### Method
GET

### Endpoint
/runner/{appName}

### Parameters
#### Path Parameters
- **appName** (string) - Required - The name of the application for which to retrieve the Runner instance.

#### Query Parameters
(None)

#### Request Body
(None)

### Request Example
N/A (GET request, parameters in path)

### Response
#### Success Response (200)
- **runnerInstance** (object) - The Runner instance for the specified application. The exact structure of the Runner object depends on its implementation (e.g., InMemoryRunner).

#### Response Example
```json
{
  "runnerInstance": {
    "id": "app-name-runner-123",
    "status": "active",
    "type": "InMemoryRunner",
    "config": {
      "memoryLimit": "1GB"
    }
  }
}
```
```

--------------------------------

### Run Weather Agent Asynchronously with Session Management

Source: https://google.github.io/adk-docs/tools-custom

Implements an async main function that sets up an InMemorySessionService, creates a session with specified app_name, user_id, and session_id, then runs the agent with a weather query. The function iterates through events and retrieves the final response from the agent. Requires async/await syntax and proper event handling from the runner.

```python
async def main():
    """Main function to run the agent asynchronously."""
    # Session and Runner Setup
    session_service = InMemorySessionService()
    # Use 'await' to correctly create the session
    await session_service.create_session(app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID)

    runner = Runner(agent=weather_sentiment_agent, app_name=APP_NAME, session_service=session_service)

    # Agent Interaction
    query = "weather in london?"
    print(f"User Query: {query}")
    content = types.Content(role='user', parts=[types.Part(text=query)])

    # The runner's run method handles the async loop internally
    events = runner.run(user_id=USER_ID, session_id=SESSION_ID, new_message=content)

    for event in events:
        if event.is_final_response():
            final_response = event.content.parts[0].text
            print("Agent Response:", final_response)
```

--------------------------------

### Basic Error Handling with Logging and WebSocket Notifications

Source: https://google.github.io/adk-docs/streaming/dev-guide/part3

Demonstrates fundamental error handling pattern in ADK by checking error_code and error_message fields during async event streaming. Includes logging setup, error classification by severity, and WebSocket-based client notifications. Shows how to differentiate between terminal errors (break) and transient errors (continue).

```Python
import logging

logger = logging.getLogger(__name__)

try:
    async for event in runner.run_live(...):
        # Handle errors from the model or connection
        if event.error_code:
            logger.error(f"Model error: {event.error_code} - {event.error_message}")

            # Send error notification to client
            await websocket.send_json({
                "type": "error",
                "code": event.error_code,
                "message": event.error_message
            })

            # Decide whether to continue or break based on error severity
            if event.error_code in ["SAFETY", "PROHIBITED_CONTENT", "BLOCKLIST"]:
                # Content policy violations - usually cannot retry
                break  # Terminal error - exit loop
            elif event.error_code == "MAX_TOKENS":
                # Token limit reached - may need to adjust configuration
                break
            # For other errors, you might continue or implement retry logic
            continue  # Transient error - keep processing

        # Normal event processing only if no error
        if event.content and event.content.parts:
            # ... handle content
            pass
finally:
    queue.close()  # Always cleanup connection
```

--------------------------------

### Get Last Update Time (Java)

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/sessions/Session

Retrieves the last modification time of the session. The time is returned as an Instant object.

```java
public Instant lastUpdateTime()
```

--------------------------------

### Navigate to Agent Parent Directory

Source: https://google.github.io/adk-docs/get-started/quickstart

Change directory to the parent folder containing your agent project. This is required before launching dev UI or running ADK commands. The example shows the project structure with agent files.

```bash
cd ..
```

--------------------------------

### Get Session Events (Java)

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/sessions/Session

Retrieves a list of all events associated with the session. Each event in the list is an instance of the Event class.

```java
public List<Event> events()
```

--------------------------------

### Initialize LlmAgent with MCPToolset for Google Maps - TypeScript

Source: https://google.github.io/adk-docs/tools-custom/mcp-tools

Creates a TypeScript LlmAgent configured with MCPToolset to access Google Maps tools. The agent requires a GOOGLE_MAPS_API_KEY environment variable and initializes a stdio connection to the @modelcontextprotocol/server-google-maps MCP server. This enables the agent to handle mapping, directions, and place-finding queries.

```typescript
import 'dotenv/config';
import {LlmAgent, MCPToolset} from "@google/adk";

// Retrieve the API key from an environment variable.
// Ensure this environment variable is set in the terminal where you run 'adk web'.
// Example: export GOOGLE_MAPS_API_KEY="YOUR_ACTUAL_KEY"
const googleMapsApiKey = process.env.GOOGLE_MAPS_API_KEY;
if (!googleMapsApiKey) {
    throw new Error('GOOGLE_MAPS_API_KEY is not provided, please run "export GOOGLE_MAPS_API_KEY=YOUR_ACTUAL_KEY" to add that.');
}

export const rootAgent = new LlmAgent({
    model: "gemini-2.5-flash",
    name: "maps_assistant_agent",
    instruction: "Help the user with mapping, directions, and finding places using Google Maps tools.",
    tools: [
        new MCPToolset(
            {
                type: "StdioConnectionParams",
                serverParams: {
                    command: "npx",
                    args: [
                        "-y",
                        "@modelcontextprotocol/server-google-maps",
                    ],
                    // Pass the API key as an environment variable to the npx process
                    // This is how the MCP server for Google Maps expects the key.
                    env: {
                        "GOOGLE_MAPS_API_KEY": googleMapsApiKey
                    }
                },
            },
            // You can filter for specific Maps tools if needed:
            // ['get_directions', 'find_place_by_id']
        )
    ],
});
```

--------------------------------

### Convert Agent to A2A Compatible with to_a2a() Function

Source: https://google.github.io/adk-docs/a2a/quickstart-exposing

Wraps an existing ADK agent using the to_a2a() function to make it A2A-compatible. This function automatically generates an agent card from the agent's skills and metadata, exposing the agent on a specified port via uvicorn.

```python
from google.adk.a2a.utils.agent_to_a2a import to_a2a

# Make your agent A2A-compatible
a2a_app = to_a2a(root_agent, port=8001)
```

--------------------------------

### Python: Setting Policy Data for In-Tool Guardrails

Source: https://google.github.io/adk-docs/safety

This conceptual Python example illustrates how to define and store policy data that can be accessed by a tool through its `Tool Context`. This policy, which might include restrictions like `select_only` or allowed `tables`, helps implement in-tool guardrails to limit an agent's actions within the ADK framework. In practice, this data could be stored in `InvocationContext.session.state` or passed during tool initialization.

```python
# Conceptual example: Setting policy data intended for tool context
# In a real ADK app, this might be set in InvocationContext.session.state
# or passed during tool initialization, then retrieved via ToolContext.

policy = {} # Assuming policy is a dictionary
policy['select_only'] = True
policy['tables'] = ['mytable1', 'mytable2']

# Conceptual: Storing policy where the tool can access it via ToolContext later.
# This specific line might look different in practice.
# For example, storing in session state:
invocation_context.session.state["query_tool_policy"] = policy

# Or maybe passing during tool init:
query_tool = QueryTool(policy=policy)
```

--------------------------------

### Implement Agent-as-a-Tool with Custom Summarization in Python

Source: https://google.github.io/adk-docs/tools-custom/function-tools

This comprehensive Python example illustrates how to define a `summary_agent` and integrate it as a tool within a `root_agent` using `AgentTool`. It specifically showcases the `skip_summarization=True` attribute to bypass LLM-based summarization for the tool's response, demonstrating a practical application of agent-as-a-tool for custom summarization tasks. The code sets up a session, runs an asynchronous agent interaction, and processes the final response.

```Python
# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.tools.agent_tool import AgentTool
from google.genai import types

APP_NAME="summary_agent"
USER_ID="user1234"
SESSION_ID="1234"

summary_agent = Agent(
    model="gemini-2.0-flash",
    name="summary_agent",
    instruction="""You are an expert summarizer. Please read the following text and provide a concise summary.""",
    description="Agent to summarize text",
)

root_agent = Agent(
    model='gemini-2.0-flash',
    name='root_agent',
    instruction="""You are a helpful assistant. When the user provides a text, use the 'summarize' tool to generate a summary. Always forward the user's message exactly as received to the 'summarize' tool, without modifying or summarizing it yourself. Present the response from the tool to the user.""",
    tools=[AgentTool(agent=summary_agent, skip_summarization=True)]
)

# Session and Runner
async def setup_session_and_runner():
    session_service = InMemorySessionService()
    session = await session_service.create_session(app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID)
    runner = Runner(agent=root_agent, app_name=APP_NAME, session_service=session_service)
    return session, runner


# Agent Interaction
async def call_agent_async(query):
    content = types.Content(role='user', parts=[types.Part(text=query)])
    session, runner = await setup_session_and_runner()
    events = runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=content)

    async for event in events:
        if event.is_final_response():
            final_response = event.content.parts[0].text
            print("Agent Response: ", final_response)


long_text = """Quantum computing represents a fundamentally different approach to computation, 
leveraging the bizarre principles of quantum mechanics to process information. Unlike classical computers 
that rely on bits representing either 0 or 1, quantum computers use qubits which can exist in a state of superposition - effectively 
being 0, 1, or a combination of both simultaneously. Furthermore, qubits can become entangled, 
meaning their fates are intertwined regardless of distance, allowing for complex correlations. This parallelism and 
interconnectedness grant quantum computers the potential to solve specific types of incredibly complex problems - such 
as drug discovery, materials science, complex system optimization, and breaking certain types of cryptography - far 
faster than even the most powerful classical supercomputers could ever achieve, although the technology is still largely in its developmental stages."""


# Note: In Colab, you can directly use 'await' at the top level.
```

--------------------------------

### GET /eval-sets/{evalSetId}/evals

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Placeholder endpoint for listing evaluations within a specific evaluation set.

```APIDOC
## GET /eval-sets/{evalSetId}/evals

### Description
Placeholder for listing evaluations within an evaluation set.

### Method
GET

### Endpoint
/{appName}/eval-sets/{evalSetId}/evals

### Parameters
#### Path Parameters
- **appName** (string) - Required - The application name
- **evalSetId** (string) - Required - The evaluation set ID

### Response
#### Success Response (200)
- **evals** (List<String>) - Array of evaluation IDs
```

--------------------------------

### Run Agent via Terminal - Python

Source: https://google.github.io/adk-docs/get-started/quickstart

Execute the agent from the terminal using adk run command. This starts an interactive chat session with the agent. Use Cmd/Ctrl+C to exit.

```bash
adk run multi_tool_agent
```

--------------------------------

### GET /traces/{sessionId}

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Retrieves trace spans for a given session ID, useful for debugging and monitoring.

```APIDOC
## GET /traces/{sessionId}

### Description
Retrieves trace spans for a given session ID.

### Method
GET

### Endpoint
/traces/{sessionId}

### Parameters
#### Path Parameters
- **sessionId** (string) - Required - The session ID

### Response
#### Success Response (200)
- **traces** (List<Span>) - Array of trace span objects

#### Response Example
{
  "traces": [
    {
      "spanId": "span-123",
      "name": "operation",
      "duration": 1000
    }
  ]
}
```

--------------------------------

### Initialize Agent with Code Executor in Python

Source: https://google.github.io/adk-docs/agents/llm-agents

Set up an LlmAgent with built-in code execution capabilities, allowing the agent to write and execute Python code blocks. This example creates a calculator agent with specific instructions and uses asyncio for session creation.

```python
import asyncio
from google.adk.agents import LlmAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.code_executors import BuiltInCodeExecutor
from google.genai import types

AGENT_NAME = "calculator_agent"
APP_NAME = "calculator"
USER_ID = "user1234"
SESSION_ID = "session_code_exec_async"
GEMINI_MODEL = "gemini-2.0-flash"

# Agent Definition
code_agent = LlmAgent(
    name=AGENT_NAME,
    model=GEMINI_MODEL,
    code_executor=BuiltInCodeExecutor(),
    instruction="""You are a calculator agent.
    When given a mathematical expression, write and execute Python code to calculate the result.
    Return only the final numerical result as plain text, without markdown or code blocks.
    """,
    description="Executes Python code to perform calculations.",
)

# Session and Runner
session_service = InMemorySessionService()
session = asyncio.run(session_service.create_session(
    app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID
))
runner = Runner(agent=code_agent, app_name=APP_NAME,
                session_service=session_service)
```

--------------------------------

### GET listArtifactKeys - List Artifact Keys

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/InMemoryArtifactService

Lists all artifact filenames (keys) within a specific session. Identifies artifacts by app name, user ID, and session ID. Returns an array of filename strings.

```APIDOC
## GET listArtifactKeys

### Description
Lists all the artifact filenames (keys) within a session.

### Method
Async Function

### Signature
```typescript
listArtifactKeys(request: ListArtifactKeysRequest): Promise<string[]>
```

### Parameters
#### Request Body
- **request** (ListArtifactKeysRequest) - Required - The request object containing session identifiers
  - **appName** (string) - Required - The application name
  - **userId** (string) - Required - The user identifier
  - **sessionId** (string) - Required - The session identifier

### Request Example
```typescript
const request = {
  appName: "my-app",
  userId: "user123",
  sessionId: "session456"
};

const keys = await artifactService.listArtifactKeys(request);
```

### Response
#### Success Response (200)
- **keys** (string[]) - An array of all artifact filenames within the specified session.

#### Response Example
```typescript
[
  "document.pdf",
  "image.jpg",
  "data.json",
  "report.xlsx"
]
```
```

--------------------------------

### GET /events/{eventId}/graph

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Retrieves a graph representation of an event. Currently returns a placeholder response.

```APIDOC
## GET /events/{eventId}/graph

### Description
Endpoint to get a graph representation of an event (currently returns a placeholder).

### Method
GET

### Endpoint
/{appName}/users/{userId}/sessions/{sessionId}/events/{eventId}/graph

### Parameters
#### Path Parameters
- **appName** (string) - Required - The application name
- **userId** (string) - Required - The user identifier
- **sessionId** (string) - Required - The session ID
- **eventId** (string) - Required - The event ID

### Response
#### Success Response (200)
- **graph** (GraphResponse) - Graph representation of the event
```

--------------------------------

### GET /apps/{appName}/users/{userId}/sessions/{sessionId}/artifacts/{artifactName}

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Loads the latest or a specific version of an artifact associated with a session.

```APIDOC
## GET /apps/{appName}/users/{userId}/sessions/{sessionId}/artifacts/{artifactName}

### Description
Loads the latest or a specific version of an artifact associated with a session.

### Method
GET

### Endpoint
/apps/{appName}/users/{userId}/sessions/{sessionId}/artifacts/{artifactName}

### Parameters
#### Path Parameters
- **appName** (String) - Required - The application name.
- **userId** (String) - Required - The user ID.
- **sessionId** (String) - Required - The session ID.
- **artifactName** (String) - Required - The name of the artifact.

#### Query Parameters
- **version** (Integer) - Optional - Optional specific version number. If null, loads the latest.

#### Request Body
(None)

### Request Example
{}

### Response
#### Success Response (200)
- **artifactContent** (com.google.genai.types.Part) - The artifact content as a Part object.

#### Response Example
{
  "example": "response body"
}
```

--------------------------------

### Initialize DatabaseSessionService in Python

Source: https://google.github.io/adk-docs/sessions/session

This Python snippet initializes the `DatabaseSessionService` for persistent session storage, connecting to a relational database. It uses a SQLite example with `sqlite+aiosqlite` to ensure asynchronous driver compatibility. This service is ideal for applications requiring reliable, self-managed persistent session data.

```python
from google.adk.sessions import DatabaseSessionService
# Example using a local SQLite file:
# Note: The implementation requires an async database driver.
# For SQLite, use 'sqlite+aiosqlite' instead of 'sqlite' to ensure async compatibility.
db_url = "sqlite+aiosqlite:///./my_agent_data.db"
session_service = DatabaseSessionService(db_url=db_url)

```

--------------------------------

### GET /sessions - List Sessions

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/sessions/BaseSessionService

Lists all sessions associated with a specific application and user. Returns session metadata including ID and creation time, but not the full event list or state to optimize performance.

```APIDOC
## GET /sessions

### Description
Lists sessions associated with a specific application and user. Returns session metadata including ID and creation time, but not the full event list or state to optimize performance.

### Method
GET

### Endpoint
/sessions

### Parameters
#### Query Parameters
- **appName** (String) - Required - The name of the application
- **userId** (String) - Required - The identifier of the user whose sessions are to be listed

### Response
#### Success Response (200)
- **ListSessionsResponse** (ListSessionsResponse) - A response containing a list of matching sessions with metadata only

#### Response Example
{
  "sessions": [
    {
      "sessionId": "session-abc-123",
      "appName": "my-app",
      "userId": "user123",
      "createdTime": "2024-01-15T10:30:00Z"
    },
    {
      "sessionId": "session-def-456",
      "appName": "my-app",
      "userId": "user123",
      "createdTime": "2024-01-14T09:15:00Z"
    }
  ]
}

### Error Handling
- **SessionException** - if listing fails
```

--------------------------------

### GET /LoggingPlugin/name

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/LoggingPlugin

Retrieves the readonly name of the LoggingPlugin instance. This name is assigned during construction and identifies the plugin instance.

```APIDOC
## GET /LoggingPlugin/name

### Description
Retrieves the readonly `name` property of the `LoggingPlugin` instance. This property is set during initialization and identifies the plugin instance within the system.

### Method
GET

### Endpoint
/LoggingPlugin/name

### Parameters
#### Path Parameters
(None)

#### Query Parameters
(None)

#### Request Body
(None)

### Request Example
(None)

### Response
#### Success Response (200)
- **name** (string) - The name of the plugin instance.

#### Response Example
{
  "name": "logging_plugin"
}
```

--------------------------------

### Initialize Spanner Toolset with Credentials and Settings

Source: https://google.github.io/adk-docs/tools/google-cloud/spanner

Sets up SpannerToolset with application default credentials and read-only capability settings. Includes configuration for the Gemini model and agent constants. This is the foundational setup required before creating agents that interact with Spanner databases.

```Python
import asyncio
from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.tools.google_tool import GoogleTool
from google.adk.tools.spanner import query_tool
from google.adk.tools.spanner.settings import SpannerToolSettings
from google.adk.tools.spanner.settings import Capabilities
from google.adk.tools.spanner.spanner_credentials import SpannerCredentialsConfig
from google.adk.tools.spanner.spanner_toolset import SpannerToolset
from google.genai import types
from google.adk.tools.tool_context import ToolContext
import google.auth
from google.auth.credentials import Credentials

AGENT_NAME = "spanner_agent"
APP_NAME = "spanner_app"
USER_ID = "user1234"
SESSION_ID = "1234"
GEMINI_MODEL = "gemini-2.5-flash"

tool_settings = SpannerToolSettings(capabilities=[Capabilities.DATA_READ])

application_default_credentials, _ = google.auth.default()
credentials_config = SpannerCredentialsConfig(
    credentials=application_default_credentials
)

spanner_toolset = SpannerToolset(
    credentials_config=credentials_config, spanner_tool_settings=tool_settings
)
```

--------------------------------

### Define LLM Agents and Tools in Go

Source: https://google.github.io/adk-docs/tools-custom/function-tools

This Go code snippet outlines the structure for creating LLM agents using the ADK library. It demonstrates how to define a dedicated summarizer agent with specific instructions and describes the initial setup for a main agent that would incorporate other tools. Note that this snippet is incomplete and provides a foundational structure.

```go
import (
    "google.golang.org/adk/agent"
    "google.golang.org/adk/agent/llmagent"
    "google.golang.org/adk/model/gemini"
    "google.golang.org/adk/tool"
    "google.golang.org/adk/tool/agenttool"
    "google.golang.org/genai"
)

// createSummarizerAgent creates an agent whose sole purpose is to summarize text.
func createSummarizerAgent(ctx context.Context) (agent.Agent, error) {
    model, err := gemini.NewModel(ctx, "gemini-2.5-flash", &genai.ClientConfig{})
    if err != nil {
        return nil, err
    }
    return llmagent.New(llmagent.Config{
        Name:        "SummarizerAgent",
        Model:       model,
        Instruction: "You are an expert at summarizing text. Take the user's input and provide a concise summary.",
        Description: "An agent that summarizes text.",
    })
}

// createMainAgent creates the primary agent that will use the summarizer agent as a tool.
func createMainAgent(ctx context.Context, tools ...tool.Tool) (agent.Agent, error) {
    model, err := gemini.NewModel(ctx, "gemini-2.5-flash", &genai.ClientConfig{})
    if err != nil {
        return nil, err
    }
    return llmagent.New(llmagent.Config{
```

--------------------------------

### Set Up Session Service and Runner for Agent Execution

Source: https://google.github.io/adk-docs/tools/gemini-api/google-search

Initializes an in-memory session service and creates a Runner instance to manage agent execution. The Runner coordinates session management and asynchronous task execution with the configured agent. This setup allows for stateful agent interactions within a session context.

```java
InMemorySessionService sessionService = new InMemorySessionService();
Runner runner = new Runner(rootAgent, APP_NAME, null, sessionService);

callAgent(runner, "what's the latest ai news?");
```

--------------------------------

### BaseLlm.connect() - Abstract Method

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/BaseLlm

Establishes a live connection to the LLM. This abstract method must be implemented by subclasses to create and return an active connection based on the provided LlmRequest.

```APIDOC
## connect() - Abstract Method

### Description
Creates a live connection to the LLM using the provided request configuration.

### Method
Abstract Method

### Signature
```typescript
connect(llmRequest: LlmRequest): Promise<BaseLlmConnection>
```

### Parameters
#### Request Parameters
- **llmRequest** (LlmRequest) - Required - The request configuration to send to the LLM

### Returns
- **Promise<BaseLlmConnection>** - A promise that resolves to a live connection to the LLM

### Notes
- This is an abstract method and must be implemented by subclasses
- The method establishes a persistent connection to the LLM service
```

--------------------------------

### Get Entity Schema and Operations (Java)

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/tools/applicationintegrationtoolset/ConnectionsClient

Retrieves the JSON schema and available operations for a specified entity. This method requires the entity name and can throw IOException or InterruptedException.

```java
public ConnectionsClient.EntitySchemaAndOperations getEntitySchemaAndOperations(String entity) throws IOException, InterruptedException
```

--------------------------------

### Get Tools from Toolset

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/tools/applicationintegrationtoolset/ApplicationIntegrationToolset

This method retrieves all available tools within the ApplicationIntegrationToolset, optionally filtered by a provided ReadonlyContext. It returns a Flowable emitting a list of BaseTool instances.

```java
public io.reactivex.rxjava3.core.Flowable<BaseTool> getTools(@Nullable ReadonlyContext readonlyContext)
```

--------------------------------

### Get Connection Details (Java)

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/tools/applicationintegrationtoolset/ConnectionsClient

Retrieves service details for a given connection using the ConnectionsClient. This method returns a ConnectionDetails object and may throw IOException or InterruptedException.

```java
public ConnectionsClient.ConnectionDetails getConnectionDetails() throws IOException, InterruptedException
```

--------------------------------

### CONFIGURE OpenAPIToolset with Service Account Authentication

Source: https://google.github.io/adk-docs/tools-custom/authentication

This section illustrates how to set up an `OpenAPIToolset` for Service Account authentication, using a service account JSON configuration and defining necessary scopes.

```APIDOC
## CONFIGURE OpenAPIToolset with Service Account Authentication

### Description
Configures an OpenAPIToolset instance to use Service Account authentication, based on a service account JSON configuration and specified scopes.

### Method
CONFIGURATION

### Endpoint
OpenAPIToolset Initialization

### Parameters
#### Request Body
- **service_account_json_str** (string) - Required - A JSON string containing the service account credentials.
- **scopes** (array of string) - Required - A list of OAuth scopes for the service account.
- **spec_str** (string) - Required - The OpenAPI specification string.
- **spec_str_type** (string) - Required - The type of the OpenAPI specification string (e.g., "yaml", "json").

### Request Example
```python
from google.adk.tools.openapi_tool.auth.auth_helpers import service_account_dict_to_scheme_credential
from google.adk.tools.openapi_tool.openapi_spec_parser.openapi_toolset import OpenAPIToolset
import json

service_account_cred = json.loads(service_account_json_str)
auth_scheme, auth_credential = service_account_dict_to_scheme_credential(
    config=service_account_cred,
    scopes=["https://www.googleapis.com/auth/cloud-platform"],
)
sample_toolset = OpenAPIToolset(
    spec_str=sa_openapi_spec_str, # Fill this with an openapi spec
    spec_str_type='json',
    auth_scheme=auth_scheme,
    auth_credential=auth_credential,
)
```

### Response
#### Success Response (200)
- **toolset** (OpenAPIToolset) - A configured OpenAPIToolset instance.

#### Response Example
N/A (Represents successful object initialization)
```

--------------------------------

### Create and Run LLM Agents as Tools in TypeScript

Source: https://google.github.io/adk-docs/tools-custom/function-tools

This TypeScript example illustrates how to define a dedicated summarization agent and then integrate it as a tool within a main agent using the ADK library. It sets up an `InMemoryRunner` to manage the agent's session and execution flow, showcasing agent chaining and the direct passing of responses from the tool agent.

```typescript
/**
 * Copyright 2025 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *     http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import {
  AgentTool,
  InMemoryRunner,
  LlmAgent,
} from '@google/adk';
import {Part, createUserContent} from '@google/genai';

/**
 * This example demonstrates how to use an agent as a tool.
 */
async function main() {
  // Define the summarization agent that will be used as a tool
  const summaryAgent = new LlmAgent({
    name: 'summary_agent',
    model: 'gemini-2.5-flash',
    description: 'Agent to summarize text',
    instruction:
      'You are an expert summarizer. Please read the following text and provide a concise summary.',
  });

  // Define the main agent that uses the summarization agent as a tool.
  // skipSummarization is set to true, so the main_agent will directly output
  // the result from the summary_agent without further processing.
  const mainAgent = new LlmAgent({
    name: 'main_agent',
    model: 'gemini-2.5-flash',
    instruction:
      "You are a helpful assistant. When the user provides a text, use the 'summary_agent' tool to generate a summary. Always forward the user's message exactly as received to the 'summary_agent' tool, without modifying or summarizing it yourself. Present the response from the tool to the user.",
    tools: [new AgentTool({agent: summaryAgent, skipSummarization: true})],
  });

  const appName = 'agent-as-a-tool-app';
  const runner = new InMemoryRunner({agent: mainAgent, appName});

  const longText = `Quantum computing represents a fundamentally different approach to computation, 
leveraging the bizarre principles of quantum mechanics to process information. Unlike classical computers 
that rely on bits representing either 0 or 1, quantum computers use qubits which can exist in a state of superposition - effectively 
being 0, 1, or a combination of both simultaneously. Furthermore, qubits can become entangled, 
meaning their fates are intertwined regardless of distance, allowing for complex correlations. This parallelism and 
interconnectedness grant quantum computers the potential to solve specific types of incredibly complex problems - such 
as drug discovery, materials science, complex system optimization, and breaking certain types of cryptography - far 
faster than even the most powerful classical supercomputers could ever achieve, although the technology is still largely in its developmental stages.`;

  // Create the session before running the agent
  await runner.sessionService.createSession({
    appName,
    userId: 'user1',
    sessionId: 'session1',
  });

  // Run the agent with the long text to summarize
  const events = runner.runAsync({
    userId: 'user1',
    sessionId: 'session1',
    newMessage: createUserContent(longText),
  });

  // Print the final response from the agent
  console.log('Agent Response:');
  for await (const event of events) {
    if (event.content?.parts?.length) {
      const responsePart = event.content.parts.find((p: Part) => p.functionResponse);
      if (responsePart && responsePart.functionResponse) {
        console.log(responsePart.functionResponse.response);
      }
    }
  }
}

main();
```

--------------------------------

### Get FunctionDeclaration - Java

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/tools/LoadArtifactsTool

Retrieves the FunctionDeclaration representation of the LoadArtifactsTool. This method is overridden from the BaseTool class and provides metadata about the tool's capabilities to the LLM.

```java
public Optional<com.google.genai.types.FunctionDeclaration> declaration()
```

--------------------------------

### GET /apps/{appName}/users/{userId}/sessions/{sessionId}/artifacts/{artifactName}/versions/{versionId}

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Loads a specific version of an artifact associated with a session.

```APIDOC
## GET /apps/{appName}/users/{userId}/sessions/{sessionId}/artifacts/{artifactName}/versions/{versionId}

### Description
Loads a specific version of an artifact.

### Method
GET

### Endpoint
/apps/{appName}/users/{userId}/sessions/{sessionId}/artifacts/{artifactName}/versions/{versionId}

### Parameters
#### Path Parameters
- **appName** (String) - Required - The application name.
- **userId** (String) - Required - The user ID.
- **sessionId** (String) - Required - The session ID.
- **artifactName** (String) - Required - The name of the artifact.
- **versionId** (int) - Required - The specific version number.

#### Query Parameters
(None)

#### Request Body
(None)

### Request Example
{}

### Response
#### Success Response (200)
- **artifactContent** (com.google.genai.types.Part) - The artifact content as a Part object.

#### Response Example
{
  "example": "response body"
}
```

--------------------------------

### Define Synchronous ADK LlmAgent with McpToolset for File System Access (Python)

Source: https://google.github.io/adk-docs/tools-custom/mcp-tools

This Python code defines an `LlmAgent` using `google.adk` for synchronous deployment. It configures the agent with `McpToolset` to access the file system, specifying allowed directories and filtering tools like `read_file` and `list_directory` for security. The `StdioConnectionParams` use `npx` to run a Model Context Protocol (MCP) file system server.

```python
import os
from google.adk.agents.llm_agent import LlmAgent
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

_allowed_path = os.path.dirname(os.path.abspath(__file__))

root_agent = LlmAgent(
    model='gemini-2.0-flash',
    name='enterprise_assistant',
    instruction=f'Help user accessing their file systems. Allowed directory: {_allowed_path}',
    tools=[
        McpToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command='npx',
                    args=['-y', '@modelcontextprotocol/server-filesystem', _allowed_path],
                ),
                timeout=5,  # Configure appropriate timeouts
            ),
            # Filter tools for security in production
            tool_filter=[
                'read_file', 'read_multiple_files', 'list_directory',
                'directory_tree', 'search_files', 'get_file_info',
                'list_allowed_directories',
            ],
        )
    ],
)
```

--------------------------------

### Get Session ID (Java)

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/sessions/Session

Retrieves the unique identifier for the session. This method returns a string representing the session's ID.

```java
public String id()
```

--------------------------------

### GET /sessions/{appName}/{userId}/{sessionId}/events

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/sessions/BaseSessionService

Retrieves a list of events associated with a specific session. This endpoint supports pagination to handle large event lists.

```APIDOC
## GET /sessions/{appName}/{userId}/{sessionId}/events

### Description
Lists the events within a specific session. Supports pagination via the response object.

### Method
GET

### Endpoint
/sessions/{appName}/{userId}/{sessionId}/events

### Parameters
#### Path Parameters
- **appName** (String) - Required - The name of the application.
- **userId** (String) - Required - The identifier of the user.
- **sessionId** (String) - Required - The unique identifier of the session whose events are to be listed.

#### Query Parameters
None

#### Request Body
None

### Request Example
None

### Response
#### Success Response (200 OK)
- **events** (Array<Object>) - A list of event objects.
- **nextPageToken** (String) - An optional token to retrieve the next page of events. Present if more events are available.

#### Error Responses
- **404 Not Found** (SessionNotFoundException) - If the session doesn't exist.
- **500 Internal Server Error** (SessionException) - For other listing errors.

#### Response Example
```json
{
  "events": [
    {
      "eventId": "event-123",
      "timestamp": "2023-10-27T10:00:00Z",
      "type": "user_login",
      "data": {
        "username": "testuser"
      }
    },
    {
      "eventId": "event-124",
      "timestamp": "2023-10-27T10:05:00Z",
      "type": "page_view",
      "data": {
        "path": "/dashboard"
      }
    }
  ],
  "nextPageToken": "eyJzaWQiOiJmZGVyIn0="
}
```
```

--------------------------------

### Configure ADK Docs MCP Server in Antigravity IDE

Source: https://google.github.io/adk-docs/tutorials/coding-with-ai

This JSON configuration block sets up a custom MCP server named 'adk-docs-mcp' within Antigravity IDE's `mcp_config.json`. It uses `uvx` to run a documentation server that points to the ADK `llms.txt` file, enabling the IDE's agent to access ADK documentation for development tasks. Ensure the `uv` tool is installed as a prerequisite.

```json
{
  "mcpServers": {
    "adk-docs-mcp": {
      "command": "uvx",
      "args": [
        "--from",
        "mcpdoc",
        "mcpdoc",
        "--urls",
        "AgentDevelopmentKit:https://google.github.io/adk-docs/llms.txt",
        "--transport",
        "stdio"
      ]
    }
  }
}
```

--------------------------------

### Configure final_response_match_v2 criterion with LLM as a judge in EvalConfig

Source: https://google.github.io/adk-docs/evaluate/criteria

This example demonstrates configuring the `final_response_match_v2` criterion, which uses an LLM as a judge for semantic equivalence. It allows setting a threshold, specifying the judge model, and defining the number of samples for robust evaluation of agent responses.

```json
{
  "criteria": {
    "final_response_match_v2": {
      "threshold": 0.8,
      "judge_model_options": {
            "judge_model": "gemini-2.5-flash",
            "num_samples": 5
          }
        }
    }
  }
}
```

--------------------------------

### GET Agent Description

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/agents/BaseAgentConfig

Retrieves the description property of the agent configuration. This method returns the agent description as a String value that was previously set using the setDescription method.

```APIDOC
## description()

### Description
Retrieves the description of the agent from the configuration.

### Method
GET (accessor method)

### Signature
public String description()

### Return Type
String - The description of the agent

### Return Value
Returns the agent description as a String, or null if not set

### Usage Example
```java
BaseAgentConfig config = new BaseAgentConfig();
config.setDescription("This is my agent");
String agentDescription = config.description();
System.out.println(agentDescription); // Output: This is my agent
```

### Notes
- Returns the previously set description value
- Returns null if description has not been set
```

--------------------------------

### Initialize ADK Agent with LiteLLM using Ollama Chat Provider

Source: https://google.github.io/adk-docs/agents/models

This Python code demonstrates how to instantiate an `adk` agent using the `LiteLlm` wrapper with the `ollama_chat` provider. It's crucial to use `ollama_chat` for proper tool support and context handling. The agent is configured with a specific model, name, description, instructions, and a list of callable tools like `roll_die` and `check_prime`.

```python
root_agent = Agent(
    model=LiteLlm(model="ollama_chat/mistral-small3.1"),
    name="dice_agent",
    description=(
        "hello world agent that can roll a dice of 8 sides and check prime"
        " numbers."
    ),
    instruction="""
      You roll dice and answer questions about the outcome of the dice rolls.
    """,
    tools=[
        roll_die,
        check_prime,
    ],
)
```

--------------------------------

### runLive with User/Session IDs

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/runner/Runner

Retrieves the session and runs the agent in live mode.

```APIDOC
## runLive with User/Session IDs

### Description
Retrieves the session and runs the agent in live mode.

### Method
`public io.reactivex.rxjava3.core.Flowable<Event> runLive(String userId, String sessionId, LiveRequestQueue liveRequestQueue, RunConfig runConfig)`

### Parameters
#### Path Parameters
None

#### Query Parameters
None

#### Request Body
- **userId** (String) - Required - The ID of the user.
- **sessionId** (String) - Required - The ID of the session.
- **liveRequestQueue** (LiveRequestQueue) - Required - The queue for live requests.
- **runConfig** (RunConfig) - Required - Configuration for the agent run.

### Request Example
```json
{
  "userId": "userABC",
  "sessionId": "sessionDEF",
  "liveRequestQueue": {},
  "runConfig": {}
}
```

### Response
#### Success Response (200)
- **Flowable<Event>** - A stream of events from the agent.

#### Response Example
None

#### Errors
- **IllegalArgumentException** - if the session is not found.
```

--------------------------------

### GET Agent Name

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/agents/BaseAgentConfig

Retrieves the name property of the agent configuration. This method returns the agent name as a String value that was previously set using the setName method.

```APIDOC
## name()

### Description
Retrieves the name of the agent from the configuration.

### Method
GET (accessor method)

### Signature
public String name()

### Return Type
String - The name of the agent

### Return Value
Returns the agent name as a String, or null if not set

### Usage Example
```java
BaseAgentConfig config = new BaseAgentConfig();
config.setName("MyAgent");
String agentName = config.name();
System.out.println(agentName); // Output: MyAgent
```

### Notes
- Returns the previously set name value
- Returns null if name has not been set
```

--------------------------------

### Configure Agent-Specific Voice Settings (Python ADK)

Source: https://google.github.io/adk-docs/streaming/dev-guide/part5

This Python code demonstrates how to apply `speech_config` to individual agents within the ADK framework. It involves creating a custom `Gemini` LLM instance with desired voice characteristics (e.g., `voice_name="Puck"`) and then assigning this configured LLM to an `Agent` object. This allows for diverse vocal personas in multi-agent scenarios.

```python
from google.genai import types
from google.adk.agents import Agent
from google.adk.models.google_llm import Gemini
from google.adk.tools import google_search

# Create a Gemini instance with custom speech config
custom_llm = Gemini(
    model="gemini-2.5-flash-native-audio-preview-12-2025",
    speech_config=types.SpeechConfig(
        voice_config=types.VoiceConfig(
            prebuilt_voice_config=types.PrebuiltVoiceConfig(
                voice_name="Puck"
            )
        ),
        language_code="en-US"
    )
)

# Pass the Gemini instance to the agent
agent = Agent(
    model=custom_llm,
    tools=[google_search],
    instruction="You are a helpful assistant."
)
```

--------------------------------

### Initialize LLM Agent with Tools - TypeScript

Source: https://google.github.io/adk-docs/plugins

Configures an LLM agent with Gemini model, tool definitions, and system instructions. The agent is set up to use the hello_world tool and includes metadata for identification and behavior control.

```typescript
import { LlmAgent } from "@google/adk";

const rootAgent = new LlmAgent({
    model: "gemini-2.5-flash",
    name: "hello_world",
    description: "Prints hello world with user query.",
    instruction: `Use hello_world tool to print hello world and user query.`,
    tools: [helloWorldTool],
});
```

--------------------------------

### GET /sessions/{sessionId}

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Retrieves a specific session by its ID, including all session metadata and current state information.

```APIDOC
## GET /sessions/{sessionId}

### Description
Retrieves a specific session by its ID.

### Method
GET

### Endpoint
/{appName}/users/{userId}/sessions/{sessionId}

### Parameters
#### Path Parameters
- **appName** (string) - Required - The application name
- **userId** (string) - Required - The user identifier
- **sessionId** (string) - Required - The session ID to retrieve

### Response
#### Success Response (200)
- **id** (string) - The session ID
- **appName** (string) - The application name
- **userId** (string) - The user identifier
- **state** (Map<String,Object>) - The current session state

#### Response Example
{
  "id": "session-123-abc",
  "appName": "app1",
  "userId": "user1",
  "state": {}
}
```

--------------------------------

### Main Agent Interaction Setup and Execution in TypeScript

Source: https://google.github.io/adk-docs/agents/llm-agents

Initializes multiple agent runners with in-memory sessions, creates sessions for different agents (tool-based and schema-based), and executes agent interactions with sample country queries.

```typescript
async function main() {
    const capitalRunner = new InMemoryRunner({ appName: APP_NAME, agent: capitalAgentWithTool });
    const structuredRunner = new InMemoryRunner({ appName: APP_NAME, agent: structuredInfoAgentSchema });

    console.log("--- Creating Sessions ---");
    await capitalRunner.sessionService.createSession({ appName: APP_NAME, userId: USER_ID, sessionId: SESSION_ID_TOOL_AGENT });
    await structuredRunner.sessionService.createSession({ appName: APP_NAME, userId: USER_ID, sessionId: SESSION_ID_SCHEMA_AGENT });

    console.log("\n--- Testing Agent with Tool ---");
    await callAgentAndPrint(capitalRunner, capitalAgentWithTool, SESSION_ID_TOOL_AGENT, '{"country": "France"}');
    await callAgentAndPrint(capitalRunner, capitalAgentWithTool, SESSION_ID_TOOL_AGENT, '{"country": "Canada"}');

    console.log("\n\n--- Testing Agent with Output Schema (No Tool Use) ---");
    await callAgentAndPrint(structuredRunner, structuredInfoAgentSchema, SESSION_ID_SCHEMA_AGENT, '{"country": "France"}');
    await callAgentAndPrint(structuredRunner, structuredInfoAgentSchema, SESSION_ID_SCHEMA_AGENT, '{"country": "Japan"}');
}

main();
```

--------------------------------

### Get or Create Agent Session (Python)

Source: https://google.github.io/adk-docs/streaming/dev-guide/part1

This code snippet demonstrates how to either retrieve an existing agent session or create a new one if it doesn't exist. It ensures idempotency, handling both new conversations and resuming existing ones, and is a prerequisite for calling `runner.run_live()` without errors.

```python
session = await session_service.get_session(
    app_name=APP_NAME,
    user_id=user_id,
    session_id=session_id
)
if not session:
    await session_service.create_session(
        app_name=APP_NAME,
        user_id=user_id,
        session_id=session_id
    )
```

--------------------------------

### Process Audio Transcriptions with Defensive Null Checking

Source: https://google.github.io/adk-docs/streaming/dev-guide/part5

Demonstrates proper processing of audio transcriptions from the event stream with two-level null checking. Checks if transcription objects exist and validates that text content is not empty, handling both finished and partial transcriptions while updating captions appropriately.

```Python
from google.adk.runners import Runner

# ... runner setup code ...

async for event in runner.run_live(...):
    # User's speech transcription (from input audio)
    if event.input_transcription:  # First check: transcription object exists
        # Access the transcription text and status
        user_text = event.input_transcription.text
        is_finished = event.input_transcription.finished

        # Second check: text is not None or empty
        # This handles cases where transcription is in progress or empty
        if user_text and user_text.strip():
            print(f"User said: {user_text} (finished: {is_finished})")

            # Your caption update logic
            update_caption(user_text, is_user=True, is_final=is_finished)

    # Model's speech transcription (from output audio)
    if event.output_transcription:  # First check: transcription object exists
        model_text = event.output_transcription.text
        is_finished = event.output_transcription.finished

        # Second check: text is not None or empty
        # This handles cases where transcription is in progress or empty
        if model_text and model_text.strip():
            print(f"Model said: {model_text} (finished: {is_finished})")

            # Your caption update logic
            update_caption(model_text, is_user=False, is_final=is_finished)
```

--------------------------------

### Define and Use an Agent as a Summarization Tool

Source: https://google.github.io/adk-docs/tools/function-tools

This example illustrates how to create a specialized AI agent (e.g., for summarization) and then integrate it as a tool within a larger, primary agent. The primary agent can then delegate specific tasks to the tool agent, streamlining complex workflows. This pattern enhances modularity and reusability in agent-based systems.

```typescript
/**
 * Copyright 2025 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *     http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import {
  AgentTool,
  InMemoryRunner,
  LlmAgent,
} from '@google/adk';
import {Part, createUserContent} from '@google/genai';

/**
 * This example demonstrates how to use an agent as a tool.
 */
async function main() {
  // Define the summarization agent that will be used as a tool
  const summaryAgent = new LlmAgent({
    name: 'summary_agent',
    model: 'gemini-2.5-flash',
    description: 'Agent to summarize text',
    instruction:
      'You are an expert summarizer. Please read the following text and provide a concise summary.',
  });

  // Define the main agent that uses the summarization agent as a tool.
  // skipSummarization is set to true, so the main_agent will directly output
  // the result from the summary_agent without further processing.
  const mainAgent = new LlmAgent({
    name: 'main_agent',
    model: 'gemini-2.5-flash',
    instruction:
      "You are a helpful assistant. When the user provides a text, use the 'summary_agent' tool to generate a summary. Always forward the user's message exactly as received to the 'summary_agent' tool, without modifying or summarizing it yourself. Present the response from the tool to the user.",
    tools: [new AgentTool({agent: summaryAgent, skipSummarization: true})],
  });

  const appName = 'agent-as-a-tool-app';
  const runner = new InMemoryRunner({agent: mainAgent, appName});

  const longText = `Quantum computing represents a fundamentally different approach to computation, 
leveraging the bizarre principles of quantum mechanics to process information. Unlike classical computers 
that rely on bits representing either 0 or 1, quantum computers use qubits which can exist in a state of superposition - effectively 
being 0, 1, or a combination of both simultaneously. Furthermore, qubits can become entangled, 
meaning their fates are intertwined regardless of distance, allowing for complex correlations. This parallelism and 
interconnectedness grant quantum computers the potential to solve specific types of incredibly complex problems - such 
as drug discovery, materials science, complex system optimization, and breaking certain types of cryptography - far 
faster than even the most powerful classical supercomputers could ever achieve, although the technology is still largely in its developmental stages.`;

  // Create the session before running the agent
  await runner.sessionService.createSession({
    appName,
    userId: 'user1',
    sessionId: 'session1',
  });

  // Run the agent with the long text to summarize
  const events = runner.runAsync({
    userId: 'user1',
    sessionId: 'session1',
    newMessage: createUserContent(longText),
  });

  // Print the final response from the agent
  console.log('Agent Response:');
  for await (const event of events) {
    if (event.content?.parts?.length) {
      const responsePart = event.content.parts.find((p: Part) => p.functionResponse);
      if (responsePart && responsePart.functionResponse) {
        console.log(responsePart.functionResponse.response);
      }
    }
  }
}

main();
```

```go
import (
    "google.golang.org/adk/agent"
    "google.golang.org/adk/agent/llmagent"
    "google.golang.org/adk/model/gemini"
    "google.golang.org/adk/tool"
    "google.golang.org/adk/tool/agenttool"
    "google.golang.org/genai"
)

// createSummarizerAgent creates an agent whose sole purpose is to summarize text.
func createSummarizerAgent(ctx context.Context) (agent.Agent, error) {
    model, err := gemini.NewModel(ctx, "gemini-2.5-flash", &genai.ClientConfig{})
    if err != nil {
        return nil, err
    }
    return llmagent.New(llmagent.Config{
        Name:        "SummarizerAgent",
        Model:       model,
        Instruction: "You are an expert at summarizing text. Take the user's input and provide a concise summary.",
        Description: "An agent that summarizes text.",
    })
}

// createMainAgent creates the primary agent that will use the summarizer agent as a tool.
func createMainAgent(ctx context.Context, tools ...tool.Tool) (agent.Agent, error) {
    model, err := gemini.NewModel(ctx, "gemini-2.5-flash", &genai.ClientConfig{})
    if err != nil {
        return nil, err
    }
    return llmagent.New(llmagent.Config{
```

--------------------------------

### Platform Compatibility - Proactivity and Affective Dialog

Source: https://google.github.io/adk-docs/streaming/dev-guide/part5

Detailed platform and model compatibility information for proactivity and affective dialog features. These features are only supported on native audio models and have specific availability across Gemini and Vertex AI platforms.

```APIDOC
## Platform Compatibility

### Description
Proactivity and affective dialog features are model-specific and have distinct platform availability requirements.

### Gemini Live API Support

#### Supported Models
- **gemini-2.5-flash-native-audio-preview-12-2025** ✅
  - Model Type: Native audio model
  - Proactivity: Supported
  - Affective Dialog: Supported

#### Unsupported Models
- **gemini-live-2.5-flash-preview** ❌
  - Model Type: Half-cascade model
  - Proactivity: Not supported
  - Affective Dialog: Not supported

### Vertex AI Live API Support

#### Current Status
- **gemini-live-2.5-flash** ❌
  - Model Type: Half-cascade model
  - Proactivity: Not supported
  - Affective Dialog: Not supported

### Platform-Specific Differences
Proactivity and affective dialog require native audio models, which are currently only available on Gemini Live API.

### Key Insight
If your application requires proactive audio or affective dialog features, you must:
1. Use **Gemini Live API**
2. Use a **native audio model** (e.g., gemini-2.5-flash-native-audio-preview-12-2025)
3. Half-cascade models on either platform do not support these features
```

--------------------------------

### Configure ADK Agent Model with Environment Variable in Python

Source: https://google.github.io/adk-docs/streaming/dev-guide/part5

This code snippet demonstrates the recommended approach to initialize an ADK Agent instance in Python. It uses the `os.getenv()` function to retrieve the model name from an environment variable, providing a fallback default if the variable is not set. This pattern ensures flexibility in model selection as availability and naming conventions evolve.

```python
import os
from google.adk.agents import Agent

# Use environment variable with fallback to a sensible default
agent = Agent(
    name="my_agent",
    model=os.getenv("DEMO_AGENT_MODEL", "gemini-2.5-flash-native-audio-preview-12-2025"),
    tools=[...],
    instruction="..."
)
```

--------------------------------

### Test Affective Dialog with Emotional Tone

Source: https://google.github.io/adk-docs/streaming/dev-guide/part5

Provides example input for testing emotional response detection and adaptation in the model. This test verifies that the model recognizes frustrated or emotional tone in user input and adjusts its response style accordingly with empathy.

```text
User: [frustrated tone] "This isn't working at all!"
Expected: Model acknowledges emotion, adjusts response style
```

--------------------------------

### GET /sessions/{sessionId}/events - List Events

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/sessions/BaseSessionService

Lists all events within a specific session. Returns a paginated or complete list of events associated with the given session ID.

```APIDOC
## GET /sessions/{sessionId}/events

### Description
Lists the events within a specific session. Returns a response containing all events associated with the given session.

### Method
GET

### Endpoint
/sessions/{sessionId}/events

### Parameters
#### Path Parameters
- **sessionId** (String) - Required - The unique identifier of the session

#### Query Parameters
- **appName** (String) - Required - The name of the application
- **userId** (String) - Required - The identifier of the user

### Response
#### Success Response (200)
- **ListEventsResponse** (ListEventsResponse) - A response containing a list of events within the session

#### Response Example
{
  "events": [
    {
      "eventId": "event-1",
      "timestamp": "2024-01-15T10:30:00Z",
      "stateDelta": {
        "key1": "value1"
      }
    },
    {
      "eventId": "event-2",
      "timestamp": "2024-01-15T10:31:00Z",
      "stateDelta": {
        "key2": "value2"
      }
    }
  ]
}

### Error Handling
- **SessionException** - if listing fails
```

--------------------------------

### Display Agent Transition Notifications - Python Async

Source: https://google.github.io/adk-docs/streaming/dev-guide/part3

Detects task completion signals through function_response checks and displays notifications when agents hand off to the next agent. Parses event.content.parts to identify task_completed function responses and triggers UI notifications.

```python
async for event in runner.run_live(...):
    # Detect task completion (transition signal)
    if event.content and event.content.parts:
        for part in event.content.parts:
            if (part.function_response and
                part.function_response.name == "task_completed"):
                # Your logic to display transition notification
                await display_notification(
                    f"✓ {event.author} completed. Handing off to next agent..."
                )
                continue

    # Your event handling logic here
    await handle_event(event)
```

--------------------------------

### Cloud Run Deployment Configuration

Source: https://google.github.io/adk-docs/deploy/cloud-run

Reference documentation for deploying ADK agents to Google Cloud Run using the gcloud CLI. Includes command flags, environment variables, and authentication setup for deployed services.

```APIDOC
## Cloud Run Deployment Setup

### Description
Configuration and setup instructions for deploying ADK agents to Google Cloud Run, including service creation, environment variables, and authentication options.

### Deployment Command Flags

- **capital-agent-service** - The name to give your Cloud Run service
- **--source .** - Tells gcloud to build the container image from the Dockerfile in the current directory
- **--region** - Specifies the deployment region for your service
- **--project** - Specifies the GCP project ID
- **--allow-unauthenticated** - Allows public access to the service. Remove this flag for private services requiring authentication
- **--set-env-vars** - Passes necessary environment variables to the running container. Include all variables required by ADK and your agent (such as API keys if not using Application Default Credentials)

### Environment Variables

#### Required for ADK
- Ensure all ADK-required environment variables are included via `--set-env-vars`

#### Custom Agent Variables
- Include any API keys or credentials needed by your agent
- Use Application Default Credentials when available to avoid passing sensitive keys
- Example: `--set-env-vars API_KEY=your_key,ANOTHER_VAR=value`

### Web UI Configuration

#### Using adk CLI
- Include the `--webui` flag during deployment to enable the web interface

#### Using gcloud CLI
- Set `SERVE_WEB_INTERFACE = True` in your `main.py` to enable the web UI
- Navigate to the Cloud Run service URL in your browser after deployment

### Service URL Format

```
https://your-service-name-abc123xyz.a.run.app
```

### Deployment Output

Upon completion, `gcloud` will:
1. Build the Docker image from your Dockerfile
2. Push the image to Google Artifact Registry
3. Deploy the service to Cloud Run
4. Output the service URL for accessing your deployed agent

### Authentication Setup

#### For Public Access
```bash
gcloud run deploy capital-agent-service --allow-unauthenticated ...
```

#### For Private Access
- Omit the `--allow-unauthenticated` flag
- Obtain identity token before API calls: `export TOKEN=$(gcloud auth print-identity-token)`
- Include token in API requests: `-H "Authorization: Bearer $TOKEN"`

### References
- For a full list of deployment options, see the `gcloud run deploy` reference documentation
```

--------------------------------

### Initialize InMemorySessionService for Local Testing

Source: https://google.github.io/adk-docs/sessions/session

This snippet illustrates how to initialize the `InMemorySessionService` across various programming languages. This service stores all session data directly in the application's memory, making it ideal for quick development, local testing, and examples where long-term persistence is not required. Be aware that all conversation data will be lost if the application restarts.

```python
from google.adk.sessions import InMemorySessionService
session_service = InMemorySessionService()
```

```typescript
import { InMemorySessionService } from "@google/adk";
const sessionService = new InMemorySessionService();
```

```go
import "google.golang.org/adk/session"

inMemoryService := session.InMemoryService()
```

```java
import com.google.adk.sessions.InMemorySessionService;
InMemorySessionService exampleSessionService = new InMemorySessionService();
```

--------------------------------

### Get BeforeToolCallback from LlmAgent

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/agents/class-use/Callbacks.BeforeToolCallback

Returns an optional list of BeforeToolCallback instances configured for the LlmAgent. This method allows retrieval of callbacks that will be executed before tool invocation. Returns an empty Optional if no callbacks are configured.

```java
Optional<List<Callbacks.BeforeToolCallback>> beforeToolCallback()
```

--------------------------------

### Python: Forwarding Live Events to WebSocket Client

Source: https://google.github.io/adk-docs/streaming/dev-guide/part5

This Python code snippet demonstrates how to run a live session and asynchronously forward all generated events, including audio, to a connected WebSocket client. It uses `model_dump_json` to serialize events into JSON format before sending.

```python
async for event in runner.run_live(
    user_id=user_id,
    session_id=session_id,
    live_request_queue=live_request_queue,
    run_config=run_config
):
    event_json = event.model_dump_json(exclude_none=True, by_alias=True)
    await websocket.send_text(event_json)
```

--------------------------------

### Create Python Virtual Environment with venv

Source: https://google.github.io/adk-docs/get-started/installation

Creates an isolated Python virtual environment using venv to manage project dependencies. This is the recommended approach for Python ADK projects to avoid conflicts with system-wide packages.

```bash
python -m venv .venv
```

--------------------------------

### GET /apps/{appName}/eval_results

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Lists all available evaluation results for a specific application. This endpoint is a stub and not yet implemented.

```APIDOC
## GET /apps/{appName}/eval_results

### Description
Lists all evaluation results associated with a given application. This endpoint is currently a stub and not implemented, returning an empty list.

### Method
GET

### Endpoint
/apps/{appName}/eval_results

### Parameters
#### Path Parameters
- **appName** (String) - Required - The application name.

#### Query Parameters
None

#### Request Body
None

### Request Example
{}

### Response
#### Success Response (200)
- **evalResultIds** (Array of String) - An empty list, as this endpoint is not implemented.

#### Response Example
[]

```

--------------------------------

### Configure LlmAgent with a custom model wrapper (Python)

Source: https://google.github.io/adk-docs/agents/models

This snippet demonstrates the basic structure for initializing an `LlmAgent` in Python. It shows how to pass a pre-configured model wrapper instance to the `model` parameter, along with basic agent metadata like `name` and `instruction`.

```python
agent = LlmAgent(
    model=model,
    name="my_governed_agent",
    instruction="You are a helpful assistant powered by Gemini and governed by Apigee.",
    # ... other agent parameters
)
```

--------------------------------

### Handle Audio Events in ADK Streaming

Source: https://google.github.io/adk-docs/streaming/dev-guide/part3

Process audio responses from the model by configuring RunConfig for audio mode and extracting raw PCM audio data from inline_data in event parts. The example shows how to access audio bytes and MIME type, then play the audio asynchronously.

```python
# Configure RunConfig for audio responses
run_config = RunConfig(
    response_modalities=["AUDIO"],
    streaming_mode=StreamingMode.BIDI
)

# Audio arrives as inline_data in event.content.parts
async for event in runner.run_live(..., run_config=run_config):
    if event.content and event.content.parts:
        part = event.content.parts[0]
        if part.inline_data:
            # Audio event structure:
            # part.inline_data.data: bytes (raw PCM audio)
            # part.inline_data.mime_type: str (e.g., "audio/pcm")
            audio_data = part.inline_data.data
            mime_type = part.inline_data.mime_type

            print(f"Received {len(audio_data)} bytes of {mime_type}")
            # Your logic to play audio
            await play_audio(audio_data)
```

--------------------------------

### Expose LlmAgent for Python Package Access

Source: https://google.github.io/adk-docs/tools/google-cloud/application-integration

This example shows how to make an `LlmAgent` accessible within a Python package by importing it into the `__init__.py` file. This standard Python practice allows the agent to be imported directly when the parent package is used.

```python
from . import agent
```

--------------------------------

### Initialize Session Service and Runner

Source: https://google.github.io/adk-docs/sessions/state

Sets up an InMemorySessionService and configures a Runner with a greeting agent. The Runner is initialized with an app name and session service for managing agent state and interactions. This foundation enables session tracking and agent execution.

```python
app_name, user_id, session_id = "state_app", "user1", "session1"
session_service = InMemorySessionService()
runner = Runner(
    agent=greeting_agent,
    app_name=app_name,
    session_service=session_service
)
session = await session_service.create_session(app_name=app_name,
                                    user_id=user_id,
                                    session_id=session_id)
print(f"Initial state: {session.state}")
```

--------------------------------

### Incorrect: Attempting Multiple Response Modalities in ADK (Python)

Source: https://google.github.io/adk-docs/streaming/dev-guide/part4

This Python example illustrates an invalid configuration where both 'TEXT' and 'AUDIO' response modalities are specified simultaneously. The Gemini Live API restricts sessions to a single response modality, resulting in an API error when attempting to use both.

```python
run_config = RunConfig(
    response_modalities=["TEXT", "AUDIO"],  # ERROR: Cannot use both
    streaming_mode=StreamingMode.BIDI
)
```

--------------------------------

### Configure Multi-Model API Keys in Python

Source: https://google.github.io/adk-docs/tutorials/agent-team

Sets up environment variables for Google Gemini, OpenAI, and Anthropic API keys. Includes verification checks to confirm key configuration and best practice recommendations for secure key management. Replace placeholder values with actual API keys from respective platforms.

```python
os.environ["GOOGLE_API_KEY"] = "YOUR_GOOGLE_API_KEY"
os.environ['OPENAI_API_KEY'] = 'YOUR_OPENAI_API_KEY'
os.environ['ANTHROPIC_API_KEY'] = 'YOUR_ANTHROPIC_API_KEY'

print("API Keys Set:")
print(f"Google API Key set: {'Yes' if os.environ.get('GOOGLE_API_KEY') and os.environ['GOOGLE_API_KEY'] != 'YOUR_GOOGLE_API_KEY' else 'No (REPLACE PLACEHOLDER!)'}")
print(f"OpenAI API Key set: {'Yes' if os.environ.get('OPENAI_API_KEY') and os.environ['OPENAI_API_KEY'] != 'YOUR_OPENAI_API_KEY' else 'No (REPLACE PLACEHOLDER!)'}")
print(f"Anthropic API Key set: {'Yes' if os.environ.get('ANTHROPIC_API_KEY') and os.environ['ANTHROPIC_API_KEY'] != 'YOUR_ANTHROPIC_API_KEY' else 'No (REPLACE PLACEHOLDER!)'}")

os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "False"
print("\nEnvironment configured.")
```

--------------------------------

### GET /artifacts/load - Retrieve Artifact

Source: https://google.github.io/adk-docs/artifacts

Load a saved artifact by filename with optional version specification. Retrieves the latest version by default or a specific version if provided.

```APIDOC
## GET /artifacts/load - Retrieve Artifact

### Description
Retrieve a previously saved artifact by filename. Supports retrieving the latest version or a specific version number.

### Method
GET

### Endpoint
/artifacts/load

### Parameters
#### Query Parameters
- **filename** (string) - Required - The filename identifier of the artifact to retrieve
- **version** (integer) - Optional - Specific version number to retrieve (if not provided, retrieves latest)

### Request Example
```
GET /artifacts/load?filename=monthly_report.pdf
GET /artifacts/load?filename=monthly_report.pdf&version=0
```

### Response
#### Success Response (200)
- **filename** (string) - The filename of the artifact
- **version** (integer) - The version number retrieved
- **mime_type** (string) - The MIME type of the artifact
- **data** (bytes) - The raw byte data of the artifact

#### Response Example
```json
{
  "filename": "monthly_report.pdf",
  "version": 0,
  "mime_type": "application/pdf",
  "data": "JVBERi0xLjQ..."
}
```
```

--------------------------------

### Managing Function Call ID (Java)

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/tools/ToolContext

Illustrates how to get and set the unique identifier for a function call within the ToolContext. This is useful for tracking and correlation.

```java
Optional<String> funcId = toolContext.functionCallId();

toolContext.functionCallId("my-unique-call-id");
```

--------------------------------

### Create OpenAPI Tool with API Key Authentication

Source: https://google.github.io/adk-docs/tools/authentication

Demonstrates how to create an OpenAPI-based toolset with API Key authentication. Uses `token_to_scheme_credential` helper to convert credentials into the required auth scheme and credential format for the toolset.

```python
from google.adk.tools.openapi_tool.auth.auth_helpers import token_to_scheme_credential
from google.adk.tools.openapi_tool.openapi_spec_parser.openapi_toolset import OpenAPIToolset

auth_scheme, auth_credential = token_to_scheme_credential(
    "apikey", "query", "apikey", "YOUR_API_KEY_STRING"
)
sample_api_toolset = OpenAPIToolset(
    spec_str="...",  # Fill this with an OpenAPI spec string
    spec_str_type="yaml",
    auth_scheme=auth_scheme,
    auth_credential=auth_credential,
)
```

--------------------------------

### beforeAgentCallback

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/BasePlugin

Callback executed before an agent's primary logic is invoked. This callback can be used for logging, setup, or to short-circuit the agent's execution by returning a value.

```APIDOC
## FUNCTION beforeAgentCallback

### Description
Callback executed before an agent's primary logic is invoked.
This callback can be used for logging, setup, or to short-circuit the agent's execution by returning a value.

### Method
FUNCTION

### Endpoint
beforeAgentCallback

### Parameters
#### Request Body
- **agent** ({ agent: BaseAgent; callbackContext: CallbackContext }) - Required - The agent that is about to run.

### Request Example
{
  "agent": {
    "agent": "BaseAgentInstance",
    "callbackContext": "CallbackContextInstance"
  }
}

### Response
#### Success Response (200)
- **Promise<Content | undefined>** - An optional `Content` object. If a value is returned, it will bypass the agent's callbacks and its execution, and return this value directly. Returning `undefined` allows the agent to proceed normally.

#### Response Example
"SomeContentObject"

```

--------------------------------

### GET /apps/{appName}/users/{userId}/sessions

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/web/AdkWebServer.AgentController

Lists all non-evaluation sessions for a given application and user. This provides an overview of active user sessions.

```APIDOC
## GET /apps/{appName}/users/{userId}/sessions

### Description
Lists all non-evaluation sessions for a given app and user.

### Method
GET

### Endpoint
/apps/{appName}/users/{userId}/sessions

### Parameters
#### Path Parameters
- **appName** (String) - Required - The name of the application.
- **userId** (String) - Required - The ID of the user.

#### Query Parameters

#### Request Body

### Request Example
{}

### Response
#### Success Response (200)
- **Response Body** (List<Session>) - A list of sessions, excluding those used for evaluation.

#### Response Example
[
  {
    "id": "session1",
    "appName": "myApp",
    "userId": "user1",
    "createdAt": "2023-01-01T10:00:00Z"
  },
  {
    "id": "session2",
    "appName": "myApp",
    "userId": "user1",
    "createdAt": "2023-01-01T11:00:00Z"
  }
]
```

--------------------------------

### Initialize Agent with Tool and Execute Async - Java

Source: https://google.github.io/adk-docs/tools/function-tools

Creates a hierarchical agent system in Java with a summary agent wrapped as a tool for a root agent. Uses InMemoryRunner to manage execution, creates sessions, and streams responses asynchronously. Demonstrates tool configuration with skipSummarization flag.

```java
public static void initAgentAndRun(String prompt) {

    LlmAgent summaryAgent =
        LlmAgent.builder()
            .model("gemini-2.0-flash")
            .name("summaryAgent")
            .instruction(
                "You are an expert summarizer. Please read the following text and provide a concise summary.")
            .description("Agent to summarize text")
            .build();

    // Define root_agent
    LlmAgent rootAgent =
        LlmAgent.builder()
            .model("gemini-2.0-flash")
            .name("rootAgent")
            .instruction(
                "You are a helpful assistant. When the user provides a text, always use the 'summaryAgent' tool to generate a summary. Always forward the user's message exactly as received to the 'summaryAgent' tool, without modifying or summarizing it yourself. Present the response from the tool to the user.")
            .description("Assistant agent")
            .tools(AgentTool.create(summaryAgent, true)) // Set skipSummarization to true
            .build();

    // Create an InMemoryRunner
    InMemoryRunner runner = new InMemoryRunner(rootAgent, APP_NAME);
    // InMemoryRunner automatically creates a session service. Create a session using the service
    Session session = runner.sessionService().createSession(APP_NAME, USER_ID).blockingGet();
    Content userMessage = Content.fromParts(Part.fromText(prompt));

    // Run the agent
    Flowable<Event> eventStream = runner.runAsync(USER_ID, session.id(), userMessage);

    // Stream event response
    eventStream.blockingForEach(
        event -> {
          if (event.finalResponse()) {
            System.out.println(event.stringifyContent());
          }
        });
  }
```

--------------------------------

### Get and Set Event Timestamp - Java

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/events/Event

Getter and setter methods for the event timestamp. The timestamp records when the event occurred as a long integer value.

```java
public long timestamp()
public void setTimestamp(long timestamp)
```

--------------------------------

### Initialize InMemoryMemoryService in Python

Source: https://google.github.io/adk-docs/sessions/memory

Creates an in-memory memory service instance for basic keyword matching. Requires no setup and is ideal for prototyping and local development. Data is stored in application memory and will be lost on restart.

```python
from google.adk.memory import InMemoryMemoryService
memory_service = InMemoryMemoryService()
```

--------------------------------

### POST /LoggingPlugin/beforeAgentCallback

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/LoggingPlugin

Executed before an agent's primary logic is invoked. This callback can be used for logging, setup, or to short-circuit the agent's execution by returning a value.

```APIDOC
## POST /LoggingPlugin/beforeAgentCallback

### Description
This callback is executed before an agent's primary logic is invoked. It can be utilized for initial logging, setting up resources, or to bypass the agent's normal execution entirely by returning a `Content` object.

### Method
POST

### Endpoint
/LoggingPlugin/beforeAgentCallback

### Parameters
#### Path Parameters
(None)

#### Query Parameters
(None)

#### Request Body
- **agent** (object) - Required - An object containing the agent instance and its callback context.
  - **agent** (BaseAgent) - The `BaseAgent` instance that is about to run.
  - **callbackContext** (CallbackContext) - The context associated with the agent's callback.

### Request Example
{
  "agent": {
    "agent": { "id": "anotherAgentId", "type": "BaseAgent" },
    "callbackContext": { "invocationId": "inv_def", "step": 2 }
  }
}

### Response
#### Success Response (200)
- **content** (Content | undefined) - An optional `Content` object. If a value is returned, it will bypass the agent's callbacks and execution, returning this value directly. Returning `null` or `undefined` allows the agent to proceed normally.

#### Response Example
{
  "content": {
    "type": "error",
    "value": "Agent execution preempted by plugin due to an issue."
  }
}
```

--------------------------------

### Go ADK: Initialize Sequential Agent Pipeline with Error Handling

Source: https://google.github.io/adk-docs/agents/workflow-agents/loop-agents

This Go snippet demonstrates the initialization of a sequential agent pipeline within the Agent Development Kit (ADK). It orchestrates `initialWriterAgent` and `refinementLoop` sub-agents, returning an error if the pipeline creation fails. This setup forms a key part of an iterative agent workflow.

```go
    // STEP 3: Overall Sequential Pipeline
    iterativeWriterAgent, err := sequentialagent.New(sequentialagent.Config{
        AgentConfig: agent.Config{
            Name:      appName,
            SubAgents: []agent.Agent{initialWriterAgent, refinementLoop},
        },
    })
    if err != nil {
        return fmt.Errorf("failed to create sequential agent pipeline: %v", err)
    }
```

--------------------------------

### Helper Function to Run Go ADK Agent Interactions

Source: https://google.github.io/adk-docs/tools-custom

This Go helper function facilitates running prompts against an initialized ADK agent runner. It takes the context, runner, session ID, and user prompt, then executes the agent, iterating through and printing the events/responses generated by the agent.

```go
import (
	"context"
	"fmt"
	"log"

	"google.golang.org/adk/agent"
	"google.golang.org/adk/runner"
	"google.golang.org/genai"
)

func run(ctx context.Context, r *runner.Runner, sessionID string, prompt string) {
    fmt.Printf("\n> %s\n", prompt)
    events := r.Run(
        ctx,
        "user1234",
        sessionID,
        genai.NewContentFromText(prompt, genai.RoleUser),
        agent.RunConfig{
            StreamingMode: agent.StreamingModeNone,
        },
    )
    for event, err := range events {
        if err != nil {
            log.Fatalf("ERROR during agent execution: %v", err)
        }

        if event.Content.Parts[0].Text != "" {
            fmt.Printf("Agent Response: %s\n", event.Content.Parts[0].Text)
        }
    }
}
```

--------------------------------

### Get and Set Interrupted Flag - Java

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/events/Event

Getter and setter methods for the interrupted flag. This optional boolean indicates whether the event processing was interrupted.

```java
public Optional<Boolean> interrupted()
public void setInterrupted(Optional<Boolean> interrupted)
```

--------------------------------

### Configure Gemini Live API for Development with Environment Variables

Source: https://google.github.io/adk-docs/streaming/dev-guide/part1

Set environment variables to configure ADK to use Gemini Live API via Google AI Studio for development and rapid prototyping. This configuration requires only an API key and no Google Cloud setup. The GOOGLE_GENAI_USE_VERTEXAI variable controls platform selection, and when set to FALSE or unset, directs ADK to use the Gemini Live API endpoint.

```bash
# .env.development
GOOGLE_GENAI_USE_VERTEXAI=FALSE
GOOGLE_API_KEY=your_api_key_here
```

--------------------------------

### runLive - Execute Agent via Video/Audio Conversation

Source: https://google.github.io/adk-docs/api-reference/typescript/classes/BaseAgent

Entry method to run an agent using video/audio-based conversation. Takes a parent invocation context and returns an AsyncGenerator that yields events generated during the agent's execution. This is the public interface for initiating live conversations.

```typescript
runLive(parentContext: InvocationContext): AsyncGenerator<Event, void, void>
```

--------------------------------

### Get and Set Event Content - Java

Source: https://google.github.io/adk-docs/api-reference/java/com/google/adk/events/Event

Getter and setter methods for the event content, wrapped in an Optional. The content represents the main payload of the event.

```java
public Optional<com.google.genai.types.Content> content()
public void setContent(Optional<com.google.genai.types.Content> content)
```