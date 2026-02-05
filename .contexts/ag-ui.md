# AG-UI Protocol Context

AG-UI is an open, lightweight, event-based protocol that standardizes how AI agents connect to user-facing applications. The protocol defines 26 standard event types that enable real-time, bidirectional communication between AI agents and frontends. It provides a transport-agnostic middleware layer that works with SSE, WebSockets, HTTP binary, and custom transports, allowing loose event format matching for broad interoperability. The protocol was born from CopilotKit's partnerships with LangGraph and CrewAI, bringing production-tested agent-user interaction patterns to the wider agentic ecosystem.

The core architecture centers around three main abstractions: AbstractAgent as the base class all agents implement, HttpAgent for standard HTTP connectivity, and an Observable event stream pattern using RxJS. Events follow predictable patterns including start-content-end for streaming (text messages, tool calls, thinking), snapshot-delta for state synchronization, chunk events for simplified streaming, and started-finished for lifecycle tracking. The protocol supports multiple sequential runs in a single stream, with message history accumulating across runs while state evolves continuously unless explicitly reset. Framework integrations translate native events to AG-UI protocol events, providing both TypeScript client and Python server implementations with support for multimodal content including text and binary data (images, files).

## Core Event Types

Standard AG-UI protocol events with Zod validation

```typescript
import {
  EventType,
  TextMessageStartEvent,
  TextMessageChunkEvent,
  ToolCallStartEvent,
  ToolCallChunkEvent,
  StateSnapshotEvent,
  ActivitySnapshotEvent,
  ActivityDeltaEvent,
  ThinkingStartEvent,
  ThinkingTextMessageStartEvent,
  ThinkingTextMessageContentEvent,
  ThinkingTextMessageEndEvent,
  ThinkingEndEvent
} from "@ag-ui/core";

// Lifecycle events
const runStartedEvent: RunStartedEvent = {
  type: EventType.RUN_STARTED,
  threadId: "thread-123",
  runId: "run-456",
  timestamp: Date.now()
};

const runFinishedEvent: RunFinishedEvent = {
  type: EventType.RUN_FINISHED,
  threadId: "thread-123",
  runId: "run-456",
  result: { status: "success", data: { answer: 42 } }
};

// Text message streaming (traditional start-content-end pattern)
const textStart: TextMessageStartEvent = {
  type: EventType.TEXT_MESSAGE_START,
  messageId: "msg-789",
  role: "assistant" // default role, can also be "developer", "system", "user"
};

const textContent: TextMessageContentEvent = {
  type: EventType.TEXT_MESSAGE_CONTENT,
  messageId: "msg-789",
  delta: "Hello, how can I " // chunk of text
};

const textEnd: TextMessageEndEvent = {
  type: EventType.TEXT_MESSAGE_END,
  messageId: "msg-789"
};

// Text message chunk (simplified streaming pattern)
const textChunk: TextMessageChunkEvent = {
  type: EventType.TEXT_MESSAGE_CHUNK,
  messageId: "msg-789", // optional
  role: "assistant", // optional
  delta: "Hello, world!" // optional
};

// Thinking events (for AI reasoning/planning visualization)
const thinkingStart: ThinkingStartEvent = {
  type: EventType.THINKING_START,
  title: "Planning approach" // optional title
};

const thinkingTextStart: ThinkingTextMessageStartEvent = {
  type: EventType.THINKING_TEXT_MESSAGE_START
};

const thinkingTextContent: ThinkingTextMessageContentEvent = {
  type: EventType.THINKING_TEXT_MESSAGE_CONTENT,
  delta: "First, I'll analyze the user's request..." // thinking content
};

const thinkingTextEnd: ThinkingTextMessageEndEvent = {
  type: EventType.THINKING_TEXT_MESSAGE_END
};

const thinkingEnd: ThinkingEndEvent = {
  type: EventType.THINKING_END
};

// Tool call streaming (traditional start-args-end pattern)
const toolStart: ToolCallStartEvent = {
  type: EventType.TOOL_CALL_START,
  toolCallId: "tool-001",
  toolCallName: "get_weather",
  parentMessageId: "msg-789"
};

const toolArgs: ToolCallArgsEvent = {
  type: EventType.TOOL_CALL_ARGS,
  toolCallId: "tool-001",
  delta: '{"location":"' // JSON fragment
};

const toolEnd: ToolCallEndEvent = {
  type: EventType.TOOL_CALL_END,
  toolCallId: "tool-001"
};

// Tool call chunk (simplified streaming pattern)
const toolChunk: ToolCallChunkEvent = {
  type: EventType.TOOL_CALL_CHUNK,
  toolCallId: "tool-001", // optional
  toolCallName: "get_weather", // optional
  parentMessageId: "msg-789", // optional
  delta: '{"location":"SF"}' // optional
};

const toolResult: ToolCallResultEvent = {
  type: EventType.TOOL_CALL_RESULT,
  messageId: "msg-790",
  toolCallId: "tool-001",
  content: '{"temperature":72,"conditions":"sunny"}',
  role: "tool"
};

// State management with JSON Patch
const stateSnapshot: StateSnapshotEvent = {
  type: EventType.STATE_SNAPSHOT,
  snapshot: { temperature: 72, location: "San Francisco", units: "F" }
};

const stateDelta: StateDeltaEvent = {
  type: EventType.STATE_DELTA,
  delta: [
    { op: "replace", path: "/temperature", value: 75 },
    { op: "add", path: "/humidity", value: 65 }
  ]
};

// Message history snapshot
const messagesSnapshot: MessagesSnapshotEvent = {
  type: EventType.MESSAGES_SNAPSHOT,
  messages: [
    { id: "msg-1", role: "user", content: "What's the weather?" },
    { id: "msg-2", role: "assistant", content: "It's 72°F and sunny." }
  ]
};

// Activity events (for generative UI and structured content)
const activitySnapshot: ActivitySnapshotEvent = {
  type: EventType.ACTIVITY_SNAPSHOT,
  messageId: "msg-activity-1",
  activityType: "chart",
  content: {
    chartType: "bar",
    data: [10, 20, 30],
    labels: ["A", "B", "C"]
  },
  replace: true // optional, defaults to true
};

const activityDelta: ActivityDeltaEvent = {
  type: EventType.ACTIVITY_DELTA,
  messageId: "msg-activity-1",
  activityType: "chart",
  patch: [
    { op: "add", path: "/data/-", value: 40 },
    { op: "add", path: "/labels/-", value: "D" }
  ]
};
```

## Message Types and Multimodal Support

AG-UI supports multiple message types including multimodal content

```typescript
import {
  Message,
  UserMessage,
  AssistantMessage,
  ActivityMessage,
  BinaryInputContent,
  TextInputContent
} from "@ag-ui/core";

// Text-only user message
const textMessage: UserMessage = {
  id: "msg-1",
  role: "user",
  content: "Analyze this image"
};

// Multimodal user message with text and images
const multimodalMessage: UserMessage = {
  id: "msg-2",
  role: "user",
  content: [
    {
      type: "text",
      text: "What's in this image?"
    },
    {
      type: "binary",
      mimeType: "image/png",
      url: "https://example.com/image.png"
    },
    {
      type: "binary",
      mimeType: "image/jpeg",
      data: "base64-encoded-image-data...",
      filename: "photo.jpg"
    }
  ]
};

// Assistant message with tool calls
const assistantMessage: AssistantMessage = {
  id: "msg-3",
  role: "assistant",
  content: "Let me search for that information.",
  toolCalls: [
    {
      id: "call-1",
      type: "function",
      function: {
        name: "web_search",
        arguments: '{"query":"latest news"}'
      }
    }
  ]
};

// Activity message for generative UI
const activityMessage: ActivityMessage = {
  id: "msg-4",
  role: "activity",
  activityType: "interactive_chart",
  content: {
    title: "Sales Data",
    data: [100, 200, 150],
    interactive: true
  }
};

// System message
const systemMessage: SystemMessage = {
  id: "msg-5",
  role: "system",
  content: "You are a helpful assistant with access to real-time data."
};

// Developer message (for model instructions)
const developerMessage: DeveloperMessage = {
  id: "msg-6",
  role: "developer",
  content: "Always respond in JSON format."
};

// Tool result message
const toolMessage: ToolMessage = {
  id: "msg-7",
  role: "tool",
  toolCallId: "call-1",
  content: '{"results":["article1","article2"]}',
  error: undefined // optional error field
};
```

## AbstractAgent Base Class

Core agent implementation with event processing pipeline

```typescript
import { AbstractAgent, RunAgentInput, BaseEvent, Message, Tool, Context } from "@ag-ui/client";
import { Observable, of } from "rxjs";

// Custom agent implementation
class MyCustomAgent extends AbstractAgent {
  private apiKey: string;

  constructor(config: { url: string; apiKey: string; threadId?: string }) {
    super({
      threadId: config.threadId,
      description: "Custom agent for demonstration",
      initialState: { sessionStarted: Date.now() }
    });
    this.apiKey = config.apiKey;
  }

  // Required: implement run method to return event stream
  run(input: RunAgentInput): Observable<BaseEvent> {
    return new Observable((subscriber) => {
      // Emit run started
      subscriber.next({
        type: EventType.RUN_STARTED,
        threadId: input.threadId,
        runId: input.runId
      });

      // Emit text message
      subscriber.next({
        type: EventType.TEXT_MESSAGE_START,
        messageId: "msg-" + Date.now(),
        role: "assistant"
      });

      subscriber.next({
        type: EventType.TEXT_MESSAGE_CONTENT,
        messageId: "msg-" + Date.now(),
        delta: "Processing your request..."
      });

      // Emit run finished
      subscriber.next({
        type: EventType.RUN_FINISHED,
        threadId: input.threadId,
        runId: input.runId,
        result: { completed: true }
      });

      subscriber.complete();
    });
  }
}

// Usage example with full lifecycle
async function runAgentExample() {
  const agent = new MyCustomAgent({
    url: "https://api.example.com/agent",
    apiKey: "sk-xyz123",
    threadId: "conversation-001"
  });

  // Add message to conversation
  agent.addMessage({
    id: "user-msg-1",
    role: "user",
    content: "What's the weather in Paris?"
  });

  // Define tools and context
  const tools: Tool[] = [
    {
      name: "get_weather",
      description: "Get current weather for a location",
      parameters: {
        type: "object",
        properties: {
          location: { type: "string", description: "City name" },
          units: { type: "string", enum: ["celsius", "fahrenheit"] }
        },
        required: ["location"]
      }
    }
  ];

  const context: Context[] = [
    {
      description: "User's preferred temperature units",
      value: "celsius"
    }
  ];

  try {
    // Run agent with tools and subscriber
    const result = await agent.runAgent(
      {
        runId: "run-" + Date.now(),
        tools,
        context,
        forwardedProps: { userId: "user-123", timestamp: Date.now() }
      },
      {
        onTextMessageContentEvent: ({ event, textMessageBuffer }) => {
          console.log("Streaming:", textMessageBuffer);
          process.stdout.write(event.delta);
        },
        onToolCallStartEvent: ({ event }) => {
          console.log(`\n[Tool] Calling ${event.toolCallName}`);
        },
        onToolCallEndEvent: ({ toolCallName, toolCallArgs }) => {
          console.log(`[Tool] ${toolCallName} args:`, toolCallArgs);
        },
        onStateChanged: async ({ state }) => {
          console.log("State updated:", state);
          await saveStateToDatabase(state);
        }
      }
    );

    console.log("\n\nFinal result:", result.result);
    console.log("New messages:", result.newMessages);

    // Messages are automatically added to agent.messages
    console.log("All messages:", agent.messages);
  } catch (error) {
    console.error("Agent error:", error);
  }
}

// Helper function
async function saveStateToDatabase(state: any) {
  // Save to database
}
```

## HttpAgent for Remote Endpoints

HTTP client agent with SSE and binary protocol support

```typescript
import { HttpAgent } from "@ag-ui/client";

// Create HTTP agent
const agent = new HttpAgent({
  url: "https://api.example.com/v1/agent",
  headers: {
    "Authorization": "Bearer sk-proj-abc123",
    "X-User-ID": "user-456"
  },
  threadId: "thread-789",
  initialMessages: [
    {
      id: "msg-1",
      role: "system",
      content: "You are a helpful assistant."
    }
  ],
  initialState: { userPreferences: { theme: "dark" } },
  debug: true // Enable debug logging
});

// Add user message with multimodal content
agent.addMessage({
  id: "msg-2",
  role: "user",
  content: [
    {
      type: "text",
      text: "Analyze this chart"
    },
    {
      type: "binary",
      mimeType: "image/png",
      url: "https://example.com/chart.png"
    }
  ]
});

// Define tools
const tools = [
  {
    name: "fetch_news",
    description: "Fetch latest news articles",
    parameters: {
      type: "object",
      properties: {
        category: {
          type: "string",
          enum: ["technology", "business", "sports"],
          description: "News category"
        },
        limit: {
          type: "number",
          description: "Number of articles to fetch"
        }
      },
      required: ["category"]
    }
  }
];

// Run with abort controller for cancellation
const abortController = new AbortController();

const runPromise = agent.runAgent(
  {
    tools,
    context: [
      { description: "User location", value: "New York, USA" },
      { description: "Preferred language", value: "English" }
    ],
    forwardedProps: { apiVersion: "v1", sessionId: "sess-xyz" }
  },
  {
    onTextMessageStartEvent: () => {
      console.log("\n🤖 Assistant:");
    },
    onTextMessageContentEvent: ({ event }) => {
      process.stdout.write(event.delta);
    },
    onTextMessageEndEvent: () => {
      console.log("\n");
    },
    onToolCallStartEvent: ({ event }) => {
      console.log(`\n🔧 Using tool: ${event.toolCallName}`);
    },
    onToolCallArgsEvent: ({ toolCallBuffer, partialToolCallArgs }) => {
      // Real-time argument parsing
      console.log("Partial args:", partialToolCallArgs);
    },
    onToolCallResultEvent: ({ event }) => {
      console.log("📊 Tool result:", event.content);
    },
    onStateSnapshotEvent: ({ event }) => {
      console.log("📸 State snapshot:", event.snapshot);
    },
    onStateDeltaEvent: ({ event }) => {
      console.log("🔄 State delta:", event.delta);
    },
    onActivitySnapshotEvent: ({ event }) => {
      console.log("🎨 Activity:", event.activityType, event.content);
    }
  },
  abortController
);

// Cancel after 10 seconds
setTimeout(() => {
  console.log("Aborting run...");
  agent.abortRun();
}, 10000);

try {
  const result = await runPromise;
  console.log("\n✅ Completed:", result);
} catch (error) {
  if (error.name === "AbortError") {
    console.log("❌ Run was cancelled");
  } else {
    console.error("❌ Error:", error);
  }
}

// Custom HTTP configuration
class CustomHttpAgent extends HttpAgent {
  protected requestInit(input: RunAgentInput): RequestInit {
    return {
      method: "POST",
      headers: {
        ...this.headers,
        "Content-Type": "application/json",
        "Accept": "text/event-stream",
        "X-Custom-Header": "custom-value",
        "X-Request-ID": crypto.randomUUID()
      },
      body: JSON.stringify({
        ...input,
        metadata: {
          timestamp: Date.now(),
          userAgent: "AG-UI Client/1.0"
        }
      }),
      signal: this.abortController.signal,
      keepalive: true
    };
  }
}
```

## AgentSubscriber Event Handling

Comprehensive event subscription with lifecycle hooks and state mutations

```typescript
import { AgentSubscriber, AgentStateMutation } from "@ag-ui/client";

// Full-featured subscriber with all event handlers
const comprehensiveSubscriber: AgentSubscriber = {
  // Lifecycle hooks (can modify state)
  onRunInitialized: async ({ messages, state, agent, input }) => {
    console.log("🚀 Run initialized");

    // Enrich state before run starts
    const userProfile = await fetchUserProfile(input.forwardedProps?.userId);

    return {
      state: {
        ...state,
        userProfile,
        runStartTime: Date.now()
      },
      messages: [
        ...messages,
        {
          id: "system-msg-" + Date.now(),
          role: "system",
          content: `User timezone: ${userProfile.timezone}`
        }
      ]
    } as AgentStateMutation;
  },

  onRunFailed: async ({ error, messages, state }) => {
    console.error("❌ Run failed:", error);
    await logErrorToMonitoring(error);

    return {
      messages: [
        ...messages,
        {
          id: "error-msg-" + Date.now(),
          role: "assistant",
          content: "I encountered an error. Please try again."
        }
      ],
      stopPropagation: true // Stop error propagation
    };
  },

  onRunFinalized: async ({ messages, state }) => {
    console.log("🏁 Run finalized");
    const duration = Date.now() - state.runStartTime;
    console.log(`Duration: ${duration}ms`);
    await saveConversationHistory(messages);
  },

  // Generic event handler
  onEvent: ({ event, messages, state }) => {
    console.log(`[Event] ${event.type}`, event);

    // Monitor for specific patterns
    if (event.type === EventType.TOOL_CALL_START &&
        event.toolCallName === "sensitive_operation") {
      console.warn("⚠️ Sensitive operation detected");
      return {
        stopPropagation: true // Block this event
      };
    }
  },

  // Run lifecycle events
  onRunStartedEvent: ({ event }) => {
    console.log(`▶️ Run ${event.runId} started`);
  },

  onRunFinishedEvent: ({ event, result }) => {
    console.log(`✅ Run ${event.runId} finished`);
    console.log("Result:", result);
  },

  onRunErrorEvent: ({ event }) => {
    console.error(`💥 Run error: ${event.message} (${event.code})`);
  },

  // Step tracking
  onStepStartedEvent: ({ event }) => {
    console.log(`  ⏩ Step started: ${event.stepName}`);
  },

  onStepFinishedEvent: ({ event }) => {
    console.log(`  ✓ Step finished: ${event.stepName}`);
  },

  // Text message streaming
  onTextMessageStartEvent: ({ event }) => {
    console.log(`\n💬 Message ${event.messageId} (${event.role}):`);
  },

  onTextMessageContentEvent: ({ event, textMessageBuffer }) => {
    // textMessageBuffer contains accumulated text
    process.stdout.write(event.delta);

    // Real-time text analysis
    if (textMessageBuffer.includes("ERROR")) {
      console.warn("\n⚠️ Error keyword detected");
    }
  },

  onTextMessageEndEvent: ({ event, textMessageBuffer }) => {
    console.log(`\n✓ Message complete (${textMessageBuffer.length} chars)`);
  },

  // Tool call tracking with detailed logging
  onToolCallStartEvent: ({ event, state }) => {
    console.log(`\n🔧 Tool: ${event.toolCallName} [${event.toolCallId}]`);

    // Track tool usage in state
    return {
      state: {
        ...state,
        toolCallsCount: (state.toolCallsCount || 0) + 1
      }
    };
  },

  onToolCallArgsEvent: ({ event, toolCallBuffer, partialToolCallArgs }) => {
    // Progressive argument parsing
    console.log("  Args buffer:", toolCallBuffer);
    console.log("  Parsed so far:", partialToolCallArgs);
  },

  onToolCallEndEvent: ({ event, toolCallName, toolCallArgs }) => {
    console.log(`  ✓ ${toolCallName} complete`);
    console.log("  Final args:", JSON.stringify(toolCallArgs, null, 2));
  },

  onToolCallResultEvent: ({ event }) => {
    console.log(`  📊 Result for ${event.toolCallId}:`, event.content);
  },

  // State synchronization
  onStateSnapshotEvent: ({ event, state }) => {
    console.log("📸 State snapshot received:", event.snapshot);

    // Validate state structure
    if (!validateStateSchema(event.snapshot)) {
      console.error("Invalid state schema");
    }
  },

  onStateDeltaEvent: ({ event, state }) => {
    console.log("🔄 State delta:", event.delta);

    // Apply patches are automatically handled, but you can track them
    event.delta.forEach(patch => {
      console.log(`  ${patch.op} ${patch.path}:`, patch.value);
    });
  },

  onMessagesSnapshotEvent: ({ event }) => {
    console.log(`💾 Messages snapshot: ${event.messages.length} messages`);
  },

  // Activity events (for generative UI)
  onActivitySnapshotEvent: ({ event }) => {
    console.log(`🎨 Activity snapshot: ${event.activityType}`);
    console.log("Content:", event.content);
  },

  onActivityDeltaEvent: ({ event }) => {
    console.log(`🎨 Activity delta: ${event.activityType}`);
    console.log("Patch:", event.patch);
  },

  // State change notifications
  onMessagesChanged: async ({ messages, state, agent }) => {
    console.log(`📝 Messages changed: ${messages.length} total`);
    await syncMessagesToUI(messages);
  },

  onStateChanged: async ({ state, messages, agent }) => {
    console.log("📊 State changed:", state);
    await updateStateDisplay(state);
  },

  onNewMessage: async ({ message, messages, state }) => {
    console.log(`➕ New message: ${message.role} - ${message.content?.substring(0, 50)}`);

    // Handle assistant messages with tool calls
    if (message.role === "assistant" && message.toolCalls) {
      console.log(`   Contains ${message.toolCalls.length} tool calls`);
    }

    // Handle activity messages
    if (message.role === "activity") {
      console.log(`   Activity type: ${message.activityType}`);
    }
  },

  onNewToolCall: async ({ toolCall, messages, state }) => {
    console.log(`➕ New tool call: ${toolCall.function.name}`);

    // Parse tool call arguments
    const args = JSON.parse(toolCall.function.arguments);
    console.log("   Args:", args);
  },

  // Special events
  onRawEvent: ({ event }) => {
    console.log("📦 Raw event from external system:", event.event);
    console.log("   Source:", event.source);
  },

  onCustomEvent: ({ event }) => {
    console.log(`🎨 Custom event: ${event.name}`, event.value);

    // Handle application-specific events
    if (event.name === "user_feedback") {
      handleUserFeedback(event.value);
    }
  }
};

// Helper functions
async function fetchUserProfile(userId: string) {
  return { id: userId, timezone: "America/New_York", preferences: {} };
}

async function logErrorToMonitoring(error: Error) {
  console.error("Logging to monitoring:", error);
}

async function saveConversationHistory(messages: Message[]) {
  console.log(`Saving ${messages.length} messages to database`);
}

function validateStateSchema(state: any): boolean {
  return typeof state === "object" && state !== null;
}

async function syncMessagesToUI(messages: Message[]) {
  console.log("Syncing to UI");
}

async function updateStateDisplay(state: any) {
  console.log("Updating state display");
}

function handleUserFeedback(value: any) {
  console.log("Handling feedback:", value);
}

// Usage: attach subscriber to agent
agent.subscribe(comprehensiveSubscriber);

// Or use for single run
await agent.runAgent({ tools }, comprehensiveSubscriber);
```

## Middleware System

Event transformation and filtering middleware

```typescript
import { Middleware, FunctionMiddleware, FilterToolCallsMiddleware } from "@ag-ui/client";
import { Observable } from "rxjs";
import { map, filter } from "rxjs/operators";

// Function middleware for simple transformations
const loggingMiddleware = new FunctionMiddleware((event$) => {
  return event$.pipe(
    map(event => {
      console.log(`[Middleware] ${event.type}`);
      return event;
    })
  );
});

// Filter tool calls middleware
const toolFilterMiddleware = new FilterToolCallsMiddleware({
  allowedTools: ["get_weather", "search_web"],
  onFiltered: (toolName) => {
    console.log(`🚫 Blocked tool: ${toolName}`);
  }
});

// Custom middleware class
class MetricsMiddleware extends Middleware {
  private metrics = { events: 0, tokens: 0 };

  apply(event$: Observable<BaseEvent>): Observable<BaseEvent> {
    return event$.pipe(
      map(event => {
        this.metrics.events++;

        if (event.type === EventType.TEXT_MESSAGE_CONTENT) {
          this.metrics.tokens += event.delta.split(/\s+/).length;
        }

        return event;
      })
    );
  }

  getMetrics() {
    return { ...this.metrics };
  }
}

// Apply middleware to agent
const agent = new HttpAgent({
  url: "https://api.example.com/agent",
  threadId: "thread-123"
});

const metricsMiddleware = new MetricsMiddleware();

agent.use(loggingMiddleware);
agent.use(toolFilterMiddleware);
agent.use(metricsMiddleware);

await agent.runAgent({ tools });

console.log("Metrics:", metricsMiddleware.getMetrics());

// Backward compatibility middleware
import { BackwardCompatibility_0_0_39 } from "@ag-ui/client";

// Use for agents running older protocol versions
const legacyAgent = new HttpAgent({
  url: "https://legacy-agent.example.com",
  threadId: "thread-456"
});

legacyAgent.use(new BackwardCompatibility_0_0_39());
```

## CLI Client Example

Terminal-based interactive chat client with streaming

```typescript
import * as readline from "readline";
import { MastraAgent } from "@ag-ui/mastra";
import { Agent } from "@mastra/core/agent";
import { openai } from "@ai-sdk/openai";
import { randomUUID } from "crypto";

// Define tools
const weatherTool = {
  name: "get_weather",
  description: "Get current weather for a location",
  parameters: {
    type: "object",
    properties: {
      location: { type: "string", description: "City name" }
    },
    required: ["location"]
  },
  execute: async ({ location }: { location: string }) => {
    // Simulate API call
    return {
      location,
      temperature: 72,
      conditions: "sunny",
      humidity: 65
    };
  }
};

const browserTool = {
  name: "browse_web",
  description: "Browse a website and return its content",
  parameters: {
    type: "object",
    properties: {
      url: { type: "string", description: "Full URL to browse" }
    },
    required: ["url"]
  },
  execute: async ({ url }: { url: string }) => {
    const response = await fetch(url);
    const text = await response.text();
    return { url, content: text.substring(0, 1000) };
  }
};

// Create agent
const agent = new MastraAgent({
  agent: new Agent({
    name: "CLI Assistant",
    instructions: `You are a helpful assistant in a CLI application.

When helping with weather, always ask for location if not provided.
When browsing, ensure URLs are complete with https://.
Keep responses concise but informative.`,
    model: openai("gpt-4o-mini"),
    tools: { weatherTool, browserTool }
  }),
  threadId: "cli-session-" + randomUUID()
});

// Setup readline interface
const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

// Main chat loop
async function chatLoop() {
  console.log("🤖 AG-UI Chat Client");
  console.log("━".repeat(50));
  console.log("Type your messages and press Enter.");
  console.log("Press Ctrl+D to quit.\n");

  return new Promise<void>((resolve) => {
    const promptUser = () => {
      rl.question("> ", async (input) => {
        if (input.trim() === "") {
          promptUser();
          return;
        }

        console.log("");
        rl.pause();

        // Add user message
        agent.addMessage({
          id: randomUUID(),
          role: "user",
          content: input.trim()
        });

        try {
          // Run agent with subscriber for streaming output
          await agent.runAgent(
            {},
            {
              onTextMessageStartEvent() {
                process.stdout.write("🤖 Assistant: ");
              },

              onTextMessageContentEvent({ event }) {
                process.stdout.write(event.delta);
              },

              onTextMessageEndEvent() {
                console.log("\n");
              },

              onToolCallStartEvent({ event }) {
                console.log(`🔧 Calling tool: ${event.toolCallName}`);
              },

              onToolCallArgsEvent({ partialToolCallArgs }) {
                // Show arguments as they're parsed
                if (Object.keys(partialToolCallArgs).length > 0) {
                  process.stdout.write(".");
                }
              },

              onToolCallEndEvent({ toolCallName, toolCallArgs }) {
                console.log(`\n   ${toolCallName}(${JSON.stringify(toolCallArgs)})`);
              },

              onToolCallResultEvent({ event }) {
                const result = JSON.parse(event.content);
                console.log("📊 Result:", JSON.stringify(result, null, 2));
              },

              onStateChanged({ state }) {
                // Track state updates silently
                if (state.error) {
                  console.error("⚠️ State error:", state.error);
                }
              },

              onRunErrorEvent({ event }) {
                console.error(`\n❌ Error: ${event.message}`);
              }
            }
          );
        } catch (error) {
          console.error("❌ Error running agent:", error.message);
        }

        rl.resume();
        promptUser();
      });
    };

    rl.on("close", () => {
      console.log("\n👋 Goodbye!");

      // Show conversation summary
      console.log(`\nConversation summary:`);
      console.log(`  Messages: ${agent.messages.length}`);
      console.log(`  State keys: ${Object.keys(agent.state).length}`);

      resolve();
    });

    promptUser();
  });
}

// Error handling
process.on("unhandledRejection", (error) => {
  console.error("Unhandled error:", error);
  process.exit(1);
});

// Run
chatLoop().catch(console.error);
```

## Framework Integration Pattern

LangGraph integration demonstrating protocol compliance

```typescript
import { ChatOpenAI } from "@langchain/openai";
import { SystemMessage } from "@langchain/core/messages";
import { RunnableConfig } from "@langchain/core/runnables";
import {
  Annotation,
  MessagesAnnotation,
  StateGraph,
  Command,
  START,
  END
} from "@langchain/langgraph";

// Define agent state
const AgentStateAnnotation = Annotation.Root({
  tools: Annotation<any[]>({
    reducer: (x, y) => y ?? x,
    default: () => []
  }),
  ...MessagesAnnotation.spec
});

type AgentState = typeof AgentStateAnnotation.State;

// ReAct pattern chat node
async function chatNode(state: AgentState, config?: RunnableConfig) {
  // 1. Initialize model
  const model = new ChatOpenAI({
    model: "gpt-4o",
    temperature: 0.7
  });

  if (!config) {
    config = { recursionLimit: 25 };
  }

  // 2. Bind tools (disable parallel calls to avoid race conditions)
  const modelWithTools = model.bindTools(state.tools, {
    parallel_tool_calls: false
  });

  // 3. Define system prompt
  const systemMessage = new SystemMessage({
    content: `You are a helpful assistant.

Current date: ${new Date().toISOString()}
Use available tools to answer questions accurately.
If you don't know something, say so.`
  });

  // 4. Generate response
  const response = await modelWithTools.invoke(
    [systemMessage, ...state.messages],
    config
  );

  // 5. Return command to end graph
  return new Command({
    goto: END,
    update: { messages: [response] }
  });
}

// Build and compile graph
const workflow = new StateGraph(AgentStateAnnotation)
  .addNode("chat_node", chatNode)
  .addEdge(START, "chat_node");

export const agenticChatGraph = workflow.compile();

// Integration with AG-UI
import { AbstractAgent, RunAgentInput, BaseEvent } from "@ag-ui/client";
import { Observable } from "rxjs";

class LangGraphAgent extends AbstractAgent {
  private graph: CompiledStateGraph;

  constructor(config: { graph: CompiledStateGraph; threadId?: string }) {
    super({
      threadId: config.threadId,
      description: "LangGraph-powered agent"
    });
    this.graph = config.graph;
  }

  run(input: RunAgentInput): Observable<BaseEvent> {
    return new Observable((subscriber) => {
      (async () => {
        try {
          // Emit RUN_STARTED
          subscriber.next({
            type: EventType.RUN_STARTED,
            threadId: input.threadId,
            runId: input.runId
          });

          // Convert AG-UI input to LangGraph format
          const graphInput = {
            messages: input.messages.map(msg => ({
              role: msg.role,
              content: msg.content
            })),
            tools: input.tools
          };

          // Stream LangGraph events
          const stream = await this.graph.stream(
            graphInput,
            { configurable: { thread_id: input.threadId } }
          );

          for await (const chunk of stream) {
            // Convert LangGraph events to AG-UI events
            if (chunk.messages) {
              const lastMessage = chunk.messages[chunk.messages.length - 1];

              if (lastMessage.content) {
                subscriber.next({
                  type: EventType.TEXT_MESSAGE_START,
                  messageId: lastMessage.id,
                  role: lastMessage.role
                });

                subscriber.next({
                  type: EventType.TEXT_MESSAGE_CONTENT,
                  messageId: lastMessage.id,
                  delta: lastMessage.content
                });

                subscriber.next({
                  type: EventType.TEXT_MESSAGE_END,
                  messageId: lastMessage.id
                });
              }

              if (lastMessage.tool_calls) {
                for (const toolCall of lastMessage.tool_calls) {
                  subscriber.next({
                    type: EventType.TOOL_CALL_START,
                    toolCallId: toolCall.id,
                    toolCallName: toolCall.name,
                    parentMessageId: lastMessage.id
                  });

                  subscriber.next({
                    type: EventType.TOOL_CALL_ARGS,
                    toolCallId: toolCall.id,
                    delta: JSON.stringify(toolCall.args)
                  });

                  subscriber.next({
                    type: EventType.TOOL_CALL_END,
                    toolCallId: toolCall.id
                  });
                }
              }
            }
          }

          // Emit RUN_FINISHED
          subscriber.next({
            type: EventType.RUN_FINISHED,
            threadId: input.threadId,
            runId: input.runId,
            result: { status: "success" }
          });

          subscriber.complete();
        } catch (error) {
          subscriber.next({
            type: EventType.RUN_ERROR,
            message: error.message,
            code: error.code
          });
          subscriber.error(error);
        }
      })();
    });
  }
}

// Usage
const agent = new LangGraphAgent({
  graph: agenticChatGraph,
  threadId: "conversation-123"
});

agent.addMessage({
  id: "user-1",
  role: "user",
  content: "What's the capital of France?"
});

const result = await agent.runAgent({
  tools: [
    {
      name: "search",
      description: "Search for information",
      parameters: {
        type: "object",
        properties: {
          query: { type: "string" }
        },
        required: ["query"]
      }
    }
  ]
});
```

## Summary

AG-UI serves as a universal protocol for connecting AI agents to user interfaces, providing production-tested patterns for agentic chat, generative UI, human-in-the-loop workflows, and real-time state synchronization. The protocol's event-based architecture enables framework-agnostic implementations while maintaining type safety through Zod schemas. Key use cases include building conversational AI applications with streaming responses, creating agent orchestration systems with tool integration, implementing multi-agent workflows with shared state, visualizing AI reasoning through thinking events, building interactive generative UI with activity events, and developing framework integrations that translate native events to AG-UI protocol events. The protocol supports multimodal content including text and binary data (images, files, documents) for rich agent-user interactions.

The protocol's design emphasizes practical integration patterns: HttpAgent provides immediate connectivity to remote agent endpoints with SSE streaming, AbstractAgent enables custom implementations with full control over event generation, and AgentSubscriber offers comprehensive lifecycle hooks for state mutations and error recovery. The middleware system allows event transformation, filtering, and backward compatibility through pluggable components. Framework integrations demonstrate how to bridge existing agent frameworks (LangGraph, CrewAI, Mastra, Pydantic AI, LlamaIndex, Google ADK, Agno, AG2, Microsoft Agent Framework) to AG-UI events, while the CLI example showcases building interactive applications. The snapshot-delta state management pattern efficiently handles large state objects, JSON Patch operations minimize bandwidth, and both traditional start-content-end and simplified chunk streaming patterns provide flexibility. Activity events enable generative UI by allowing agents to emit structured content for dynamic frontend rendering, while thinking events provide transparency into agent reasoning processes, enhancing user trust and understanding.
