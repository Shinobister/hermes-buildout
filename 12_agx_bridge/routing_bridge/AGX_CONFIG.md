# AGX Bridge — Routing Configuration

Connects the model router to Ollama on the AGX machine (10.0.4.69).

## Provider Entry

Add to `configs/router/providers.json`:

```json
"agx_ollama": {
  "type": "ollama",
  "base_url": "http://10.0.4.69:11434",
  "model": "qwen2.5-coder:14b",
  "enabled_by_default": true,
  "timeout": 60
}
```

## Available Models (19 total)

| Model | Size | Use Case |
|-------|------|----------|
| qwen3-coder-next:latest | 51 GB | Large code tasks |
| llama3.3:70b | 42 GB | General reasoning |
| qwen3.6:35b-a3b | 23 GB | Fast inference |
| gemma4:26b | 17 GB | Google Gemma 4 |
| qwen2.5-coder:32b | 19 GB | Code generation |
| qwen2.5-coder:14b | 9.0 GB | Code (balanced) |
| qwen2.5-coder:7b | 4.7 GB | Code (lightweight) |
| deepseek-coder-v2:16b | 8.9 GB | Code (specialized) |
| qwen2.5:32b | 19 GB | General |
| qwen2.5:14b | 9.0 GB | General (balanced) |
| qwen2.5:7b | 4.7 GB | General (lightweight) |
| qwen2.5:3b | 1.9 GB | Fast/simple |
| qwen2.5:1.5b | 986 MB | Minimal |
| gemma4:latest | 9.6 GB | Gemma 4 |
| gemma3:12b | 8.1 GB | Gemma 3 |
| glm4:latest | 5.5 GB | GLM-4 |
| devstral:latest | 14 GB | Devstral |
| laguna-xs.2:latest | 23 GB | Laguna |
| qwen3.6:latest | 23 GB | Qwen 3.6 |

## Connection

- **Host**: 10.0.4.69:11434 (direct HTTP)
- **SSH**: `ssh shino@10.0.4.69`
- **Auth**: SSH key (shino@windows key already authorized)
- **Status**: Reachable from current network

## Validation

Run `curl -s http://10.0.4.69:11434/api/tags` to verify connectivity.
