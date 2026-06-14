# API Integration Guide

## Contoh Integrasi dengan Sistem Existing

### 1. Python Integration

```python
import requests

class MayoraAIClient:
    def __init__(self, api_url="http://localhost:8000"):
        self.api_url = api_url
        self.session = requests.Session()
    
    def ask(self, question: str):
        response = self.session.post(
            f"{self.api_url}/api/v1/chat/ask",
            json={"question": question}
        )
        return response.json()
    
    def get_modules(self):
        response = self.session.get(
            f"{self.api_url}/api/v1/modules/"
        )
        return response.json()

# Usage
client = MayoraAIClient()
result = client.ask("Bagaimana workflow penerimaan barang?")
print(result["answer"])
```

### 2. JavaScript/Node.js Integration

```javascript
const axios = require('axios');

class MayoraAIClient {
  constructor(apiUrl = 'http://localhost:8000') {
    this.apiUrl = apiUrl;
    this.client = axios.create({ baseURL: this.apiUrl });
  }

  async ask(question) {
    const response = await this.client.post('/api/v1/chat/ask', {
      question
    });
    return response.data;
  }

  async getModules() {
    const response = await this.client.get('/api/v1/modules/');
    return response.data;
  }
}

// Usage
const client = new MayoraAIClient();
const result = await client.ask('Bagaimana workflow penerimaan barang?');
console.log(result.answer);
```

### 3. cURL Integration

```bash
# Ask question
curl -X POST http://localhost:8000/api/v1/chat/ask \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Bagaimana workflow penerimaan barang?"
  }'

# List modules
curl http://localhost:8000/api/v1/modules/

# Search
curl -X POST "http://localhost:8000/api/v1/search/semantic?query=penerimaan%20barang"
```

### 4. CLI Integration

```bash
# Ask question
python cli-integration/main.py ask "Bagaimana workflow penerimaan barang?"

# List modules
python cli-integration/main.py modules

# Search
python cli-integration/main.py search "penerimaan barang"

# Batch processing
python cli-integration/main.py batch cli-integration/examples/batch_questions.json --output results.json

# With Docker
docker exec mayora_blackbox_cli python main.py ask "Bagaimana workflow penerimaan barang?"
```

## Webhook Integration

```python
# Contoh webhook untuk notifikasi
@app.post("/api/v1/webhooks/question-answered")
async def webhook_question_answered(payload: dict):
    # Lakukan sesuatu ketika pertanyaan dijawab
    question_id = payload.get("question_id")
    answer = payload.get("answer")
    # ...
    return {"status": "received"}
```
