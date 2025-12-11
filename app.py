from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import google.generativeai as genai
import os
from pathlib import Path
import tempfile
from typing import Optional
import io

# Configurar API do Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "sua-api-key-aqui")
genai.configure(api_key=GEMINI_API_KEY)

app = FastAPI(title="Audio Transcription & TTS API")

class TTSRequest(BaseModel):
    text: str
    voice: Optional[str] = "Puck"  # Vozes disponíveis: Puck, Charon, Kore, Fenrir, Aoede

@app.get("/")
async def root():
    return {
        "message": "API de Transcrição e TTS",
        "endpoints": {
            "POST /transcribe": "Transcreve áudio para texto",
            "POST /tts": "Converte texto para fala usando Gemini"
        }
    }

@app.post("/transcribe")
async def transcribe_audio(file: UploadFile = File(...)):
    """
    Transcreve um arquivo de áudio usando Gemini.
    Formatos suportados: mp3, wav, m4a, flac, opus, pcm, aac, ogg, webm
    """
    try:
        # Verificar tipo de arquivo
        allowed_types = [
            "audio/mpeg", "audio/mp3", "audio/wav", "audio/x-wav",
            "audio/m4a", "audio/x-m4a", "audio/flac", "audio/opus",
            "audio/pcm", "audio/aac", "audio/ogg", "audio/webm"
        ]
        
        if file.content_type not in allowed_types:
            raise HTTPException(
                status_code=400,
                detail=f"Tipo de arquivo não suportado: {file.content_type}"
            )
        
        # Salvar arquivo temporariamente
        with tempfile.NamedTemporaryFile(delete=False, suffix=Path(file.filename).suffix) as tmp_file:
            content = await file.read()
            tmp_file.write(content)
            tmp_path = tmp_file.name
        
        try:
            # Upload do arquivo para o Gemini
            audio_file = genai.upload_file(path=tmp_path)
            
            # Criar modelo e fazer transcrição
            model = genai.GenerativeModel("gemini-1.5-flash")
            response = model.generate_content([
                "Transcreva o áudio a seguir com precisão, mantendo pontuação e formatação adequadas:",
                audio_file
            ])
            
            transcription = response.text
            
            return {
                "success": True,
                "filename": file.filename,
                "transcription": transcription
            }
        
        finally:
            # Limpar arquivo temporário
            os.unlink(tmp_path)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro na transcrição: {str(e)}")

@app.post("/tts")
async def text_to_speech(request: TTSRequest):
    """
    Converte texto para fala usando Gemini TTS.
    Vozes disponíveis: Puck, Charon, Kore, Fenrir, Aoede
    """
    try:
        # Configurar modelo com voz específica
        model = genai.GenerativeModel("gemini-2.0-flash-exp")
        
        # Gerar áudio
        response = model.generate_content(
            request.text,
            generation_config=genai.GenerationConfig(
                response_modalities=["AUDIO"],
                speech_config=genai.SpeechConfig(
                    voice_config=genai.VoiceConfig(
                        prebuilt_voice_config=genai.PrebuiltVoiceConfig(
                            voice_name=request.voice
                        )
                    )
                )
            )
        )
        
        # Extrair dados de áudio
        if not response.candidates or not response.candidates[0].content.parts:
            raise HTTPException(status_code=500, detail="Falha ao gerar áudio")
        
        audio_data = response.candidates[0].content.parts[0].inline_data.data
        
        # Retornar como stream de áudio
        return StreamingResponse(
            io.BytesIO(audio_data),
            media_type="audio/wav",
            headers={
                "Content-Disposition": f"attachment; filename=tts_output.wav"
            }
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro no TTS: {str(e)}")

@app.get("/voices")
async def list_voices():
    """Lista as vozes disponíveis para TTS"""
    return {
        "voices": [
            {"name": "Puck", "description": "Voz padrão"},
            {"name": "Charon", "description": "Voz alternativa"},
            {"name": "Kore", "description": "Voz feminina"},
            {"name": "Fenrir", "description": "Voz masculina"},
            {"name": "Aoede", "description": "Voz melódica"}
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
