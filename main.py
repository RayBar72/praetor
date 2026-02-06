import streamlit as st
import streamlit_authenticator as stauth
from openai import OpenAI
import os
from funciones import obtener_respuesta, exportar_historial, nombre_archivo


key = os.environ['despacho']
client = OpenAI(api_key=key)

dicionario_legislacion = {
    'Federal': os.environ['VECTOR_FEDERAL'],
    'Local': os.environ['VECTOR_LOCAL']
}

if 'historial' not in st.session_state:
    st.session_state.historial = []
if 'anterior' not in st.session_state:
    st.session_state.anterior = None
if 'conversacion' not in st.session_state:
    st.session_state.conversacion = client.conversations.create()

st.title('Praetor - Legislación Mexicana')

with st.sidebar:
    escogidos = st.multiselect('Escoger legislación', ['Federal', 'Local'],
                               ['Federal'])
    vector_ids = []
    for escogido in escogidos:
        vector_ids.append(dicionario_legislacion[escogido])
    borrar = st.button('Borrar historial')
    if borrar:
        st.session_state.historial = []
        st.session_state.anterior = None
        del st.session_state['conversacion']

container = st.container(border=True)
with container:
    for historia in st.session_state.historial:
        with st.chat_message(historia["rol"]):
            st.markdown(historia["contenido"])

if prompt := st.chat_input("Pregunta: "):

    st.session_state.historial.append({"rol": "user", "contenido": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        respuesta = obtener_respuesta(prompt, vector_ids)
        salida = respuesta.output
        for s in salida:
            if s.type == 'message':
                mensaje = s.content[0].text
            if s.type == 'file_search_call':
                anotaciones = ''
                for r in s.results:
                    anotaciones += '-' * 25
                    anotaciones += f'\n\n{r.filename}'
                    anotaciones += f'\n\n{r.score}'
                    anotaciones += f'\n\n{r.text}'

        st.markdown(mensaje)
        with st.expander('Anotaciones'):
            st.markdown(anotaciones)
    
        st.session_state.historial.append({
            "rol": "assistant",
            "contenido": mensaje,
            "anotaciones": anotaciones
        })
        
st.download_button('Descargar historial',
                  data=exportar_historial(),
                  file_name=nombre_archivo()
                  )
