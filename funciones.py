import streamlit as st
from datetime import datetime
from openai import OpenAI
import os

llave = os.environ['despacho']
client = OpenAI(api_key=llave)


def obtener_respuesta(prompt: str, vector_ids: list[str]):
    try:
        stream = client.responses.create(
            conversation=st.session_state.conversacion.id,
            include=['file_search_call.results'],
            input=prompt,
            model='gpt-5.1',
            prompt={
                "id": "pmpt_68e04646bc1481938927d68e987393cb009987607c825b55",
                "version": "2"
            },
            reasoning={
                'effort': 'medium',
                'summary': 'auto'
            },
            service_tier='flex',
            # stream=True,
            temperature=1.0,
            tool_choice='required',
            tools=[{
                'type': 'file_search',
                'vector_store_ids': vector_ids,
                'max_num_results': 50,
                'ranking_options': {
                    'score_threshold': 0.5
                }
            }])
        return stream
    except Exception as e:
        return f'Error: {e}'


def exportar_historial():
    s = ''
    for i, historia in enumerate(st.session_state.historial):
        for k, v in historia.items():
            s += f'{k}: \n {v}\n'
            if k == 'anotaciones':
                s += '\n'
                s += '-' * 25
                s += '\n'
        s += '\n'
        s += '/' * 25
    return s


def nombre_archivo():
    fecha = datetime.isoformat(datetime.now())
    for x in ['.', ':']:
        fecha = fecha.replace(x, '_')
    fecha += '.txt'
    return fecha
