# 🎙️ Audio Transcription & TTS API

API FastAPI para transcrição de áudio e síntese de fala (TTS) usando Google Gemini.

## ✨ Funcionalidades

- **Transcrição de Áudio** - Converte áudio para texto usando Gemini 1.5 Flash
- **Text-to-Speech (TTS)** - Gera áudio a partir de texto com múltiplas vozes
- **Múltiplos Formatos** - Suporta MP3, WAV, M4A, FLAC, OGG, WebM e mais

## 📋 Endpoints

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| `GET` | `/` | Informações da API |
| `POST` | `/transcribe` | Transcreve áudio para texto |
| `POST` | `/tts` | Converte texto para fala |
| `GET` | `/voices` | Lista vozes disponíveis |

## 🚀 Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/tts-transcribe.git
cd tts-transcribe
```

### 2. Crie um ambiente virtual

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure a API Key do Gemini

```bash
# Linux/Mac
export GEMINI_API_KEY="sua-chave-aqui"

# Windows PowerShell
$env:GEMINI_API_KEY="sua-chave-aqui"

# Ou crie um arquivo .env
cp .env.example .env
# Edite o .env com sua chave
```

### 5. Execute o servidor

```bash
python app.py
```

O servidor estará disponível em: `http://localhost:8000`

## 📝 Exemplos de Uso

### Transcrever Áudio

```bash
curl -X POST "http://localhost:8000/transcribe" \
  -F "file=@audio.mp3"
```

**Resposta:**
```json
{
  "success": true,
  "filename": "audio.mp3",
  "transcription": "Texto transcrito do áudio..."
}
```

### Gerar TTS

```bash
curl -X POST "http://localhost:8000/tts" \
  -H "Content-Type: application/json" \
  -d '{"text": "Olá, isso é um teste de síntese de voz!", "voice": "Kore"}' \
  --output output.wav
```

### Listar Vozes Disponíveis

```bash
curl http://localhost:8000/voices
```

**Resposta:**
```json
{
  "voices": [
    {"name": "Puck", "description": "Voz padrão"},
    {"name": "Charon", "description": "Voz alternativa"},
    {"name": "Kore", "description": "Voz feminina"},
    {"name": "Fenrir", "description": "Voz masculina"},
    {"name": "Aoede", "description": "Voz melódica"}
  ]
}
```

## 🎤 Vozes Disponíveis

| Voz | Descrição |
|-----|-----------|
| Puck | Voz padrão |
| Charon | Voz alternativa |
| Kore | Voz feminina |
| Fenrir | Voz masculina |
| Aoede | Voz melódica |

## 🎵 Formatos de Áudio Suportados

- MP3 (`audio/mpeg`, `audio/mp3`)
- WAV (`audio/wav`, `audio/x-wav`)
- M4A (`audio/m4a`, `audio/x-m4a`)
- FLAC (`audio/flac`)
- Opus (`audio/opus`)
- PCM (`audio/pcm`)
- AAC (`audio/aac`)
- OGG (`audio/ogg`)
- WebM (`audio/webm`)

## 📚 Documentação da API

Acesse a documentação interativa em:
- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`

## 🛠️ Tecnologias

- [FastAPI](https://fastapi.tiangolo.com/) - Framework web moderno e rápido
- [Google Generative AI](https://ai.google.dev/) - API do Gemini para IA generativa
- [Uvicorn](https://www.uvicorn.org/) - Servidor ASGI de alta performance

## 📄 Licença

MIT License - veja [LICENSE](LICENSE) para detalhes.
