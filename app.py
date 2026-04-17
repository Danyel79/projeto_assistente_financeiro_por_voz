import streamlit as st
from gtts import gTTS
from finance import calcular_aporte_mensal
from audio import gravar_audio
from ia import transcrever_audio, gerar_resposta

st.title("💰 Assistente Financeiro por Voz")

st.write("Clique no botão e fale sua pergunta")

if st.button("🎤 Gravar áudio"):
    gravar_audio()

    texto = transcrever_audio("input.wav")
    st.write("Você disse:", texto)

    # Simples parsing (pode melhorar depois)
    try:
        numeros = [int(s) for s in texto.split() if s.isdigit()]
        
        meta = numeros[0]
        meses = numeros[1]
        taxa = numeros[2]

        valor = calcular_aporte_mensal(meta, taxa, meses)

        resposta = gerar_resposta(meta, meses, taxa, valor)

        st.write(resposta)

        tts = gTTS(resposta, lang='pt')
        tts.save("resposta.mp3")

        st.audio("resposta.mp3")

    except:
        st.error("Não consegui entender os valores. Tente algo como: '10 mil em 12 meses com 1 por cento'")