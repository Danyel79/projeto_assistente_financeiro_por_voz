import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def transcrever_audio(caminho_audio):
    with open(caminho_audio, "rb") as audio_file:
        transcricao = client.audio.transcriptions.create(
            model="gpt-4o-transcribe",
            file=audio_file
        )
    return transcricao.text


def gerar_resposta(meta, meses, taxa, valor_mensal):
    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Você é um especialista financeiro e explica de forma simples."},
            {"role": "user", "content": f"Explique para um iniciante: para atingir {meta} reais em {meses} meses com taxa de {taxa}%, precisa investir {valor_mensal} por mês."}
        ]
    )
    
    return resposta.choices[0].message.content