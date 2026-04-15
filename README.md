# Onflyt Multi-Agent Template

Multi-agent team powered by [OpenAI Agents SDK](https://github.com/openai/openai-agents-python).

## How It Works

```
User Input
    ↓
┌──────────────────────────────────────┐
│         Orchestrator Agent           │
│  (coordinates the specialist agents) │
└──────────────────────────────────────┘
    ↓
┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│   Planner   │  │   Searcher  │  │   Writer    │
│  (as tool)  │  │  (as tool)  │  │  (as tool)  │
└─────────────┘  └─────────────┘  └─────────────┘
```

The orchestrator agent uses specialist agents as **tools** - the proper multi-agent pattern from the OpenAI Agents SDK.

## Features

- **Agents as Tools** - Proper SDK multi-agent pattern
- **Orchestrator** - Coordinates specialist agents
- **Specialist Agents** - Planner, Searcher, Writer
- **Step Tracking** - See what each agent did
- **OpenAI or Ollama** - Cloud or local inference

## Quick Start

### 1. Install Dependencies

```bash
pip install openai-agents fastapi uvicorn pydantic httpx
```

### 2. Choose Your Provider

**Option A: OpenAI (Cloud)**

```bash
echo "OPENAI_API_KEY=sk-..." > .env
```

**Option B: Ollama (Local, Free)**

```bash
# Install Ollama
curl -fsSL https://ollama.ai/install.sh | sh
ollama pull qwen2.5:3b

echo "USE_OLLAMA=1" > .env
echo "MODEL=qwen2.5:3b" >> .env
```

### 3. Run

```bash
uvicorn src.main:app --reload --port 8080 --env-file .env
```

## API Endpoints

### Health Check

```bash
curl http://localhost:8080/health
```

### Submit Task

```bash
curl -X POST http://localhost:8080/chat \
  -H "Content-Type: application/json" \
  -d '{"task": "Write a blog post about AI agents"}'
```

### Get Result

```bash
curl http://localhost:8080/chat/{thread_id}
```

## Environment Variables

### OpenAI (Cloud)

| Variable         | Required | Default | Description    |
| ---------------- | -------- | ------- | -------------- |
| `OPENAI_API_KEY` | Yes      | -       | OpenAI API key |
| `MODEL`          | No       | gpt-4o  | Model name     |

### Ollama (Local)

| Variable     | Required | Default    | Description          |
| ------------ | -------- | ---------- | -------------------- |
| `USE_OLLAMA` | Yes      | -          | Set to `1` to enable |
| `MODEL`      | No       | qwen2.5:3b | Ollama model         |

## Deploy on Onflyt

```bash
onflyt login
onflyt init --template multi-agent
onflyt deploy
```

## Project Structure

```
multi-agent/
├── src/
│   ├── main.py          # FastAPI app
│   ├── agents.py        # Agent definitions + orchestration
│   └── schemas.py       # Pydantic models
├── pyproject.toml
├── .env.example
├── onflyt.json
└── README.md
```

## License

MIT
