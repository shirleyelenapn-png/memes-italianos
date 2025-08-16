import streamlit as st
import random
from typing import Dict, List

st.set_page_config(page_title="Quiz de Memes Italianos", page_icon="🇮🇹", layout="centered")

# --------------------- Banco de preguntas ---------------------
# Cada ítem: pregunta, opciones, respuesta_correcta, explicacion (opcional)
PREGUNTAS: List[Dict] = [
    {
        "pregunta": "¿De qué sketch viral proviene la frase 'Saluta Andonio!'?",
        "opciones": [
            "Casa Surace",
            "Checco Zalone",
            "The Jackal",
            "Gomorra – La Serie",
        ],
        "respuesta": "Casa Surace",
        "explicacion": "'Saluta Andonio' es un saludo meme popularizado por los videos de Casa Surace.",
    },
    {
        "pregunta": "La expresión 'Ma che ca**o dici?' se volvió meme por su uso exagerado. ¿Qué significa en español?",
        "opciones": [
            "¿Qué estás diciendo?",
            "¿Dónde estás?",
            "¿Por qué gritas?",
            "¿Quién eres?",
        ],
        "respuesta": "¿Qué estás diciendo?",
        "explicacion": "Es una expresión coloquial para mostrar sorpresa o desacuerdo: '¿Qué estás diciendo?'.",
    },
    {
        "pregunta": "En la jerga meme italiana, 'cringe' a menudo se expresa con…",
        "opciones": [
            "Imbarazzo cosmico",
            "Maledizione eterna",
            "Risata sarda",
            "Pasta fredda",
        ],
        "respuesta": "Imbarazzo cosmico",
        "explicacion": "'Imbarazzo cosmico' (vergüenza cósmica) se usa humorísticamente para cosas muy 'cringe'.",
    },
    {
        "pregunta": "'Mamma mia' es un clásico. En memes, ¿qué tono suele tener?",
        "opciones": [
            "Sorpresa o exasperación",
            "Despedida",
            "Saludo formal",
            "Expresión de hambre",
        ],
        "respuesta": "Sorpresa o exasperación",
        "explicacion": "Se usa para enfatizar sorpresa, cansancio o exasperación, con tono dramático y humorístico.",
    },
    {
        "pregunta": "¿Cuál de estas NO es una muletilla típica que aparece en memes italianos?",
        "opciones": [
            "Boh",
            "Allora",
            "Va bene",
            "Konnichiwa",
        ],
        "respuesta": "Konnichiwa",
        "explicacion": "'Boh', 'Allora' y 'Va bene' son muletillas comunes; 'Konnichiwa' es japonés.",
    },
    {
        "pregunta": "En memes, 'raga' es abreviatura de…",
        "opciones": [
            "Ragazzi (chicos)",
            "Ragù (salsa)",
            "Ragione (razón)",
            "Ragosta (langosta)",
        ],
        "respuesta": "Ragazzi (chicos)",
        "explicacion": "'Raga' es jerga para 'ragazzi', equivalente a 'chicos' o 'amigos'.",
    },
    {
        "pregunta": "La frase 'Andiamo a comandare' se volvió meme por una canción viral. ¿Qué artista la popularizó?",
        "opciones": [
            "Fabio Rovazzi",
            "Fedez",
            "Jovanotti",
            "Mahmood",
        ],
        "respuesta": "Fabio Rovazzi",
        "explicacion": "La canción de Fabio Rovazzi (2016) impulsó la frase como meme.",
    },
]

# --------------------- Utilidades ---------------------
def elegir_pregunta(indice_excluir: int | None = None) -> Dict:
    indices = list(range(len(PREGUNTAS)))
    if indice_excluir is not None and indice_excluir in indices:
        indices.remove(indice_excluir)
    idx = random.choice(indices)
    q = PREGUNTAS[idx].copy()
    opciones = q["opciones"][:]
    random.shuffle(opciones)
    q["opciones"] = opciones
    q["idx"] = idx
    return q


def reiniciar_quiz():
    q = elegir_pregunta(st.session_state.get("ultimo_idx"))
    st.session_state.pregunta_actual = q
    st.session_state.seleccion = None
    st.session_state.verificado = False
    st.session_state.correcto = None


# --------------------- Estado inicial ---------------------
if "pregunta_actual" not in st.session_state:
    reiniciar_quiz()

# --------------------- UI ---------------------
st.title("Quiz de Memes Italianos 🇮🇹")
st.caption("Responde preguntas rápidas sobre frases, jerga y cultura meme italiana.")

# Mostrar pregunta
q = st.session_state.pregunta_actual
st.subheader("Pregunta")
st.markdown(
    f"<div style='font-size:20px; font-weight:600; padding:10px 12px; border:1px solid #e5e7eb; border-radius:12px'>{q['pregunta']}</div>",
    unsafe_allow_html=True,
)

# Opciones
st.write("")
seleccion = seleccion = st.radio(
    label="Elige una opción:",
    options=q["opciones"],
    key="seleccion",
)

col1, col2 = st.columns(2)

with col1:
    verificar = st.button("✅ Verificar respuesta", use_container_width=True)
with col2:
    nuevo = st.button("🔄 Volver a preguntar", use_container_width=True)

if nuevo:
    st.session_state.ultimo_idx = q.get("idx")
    reiniciar_quiz()
    st.rerun()

if verificar:
    st.session_state.verificado = True
    st.session_state.correcto = (st.session_state.seleccion == PREGUNTAS[q["idx"]]["respuesta"])

# Feedback
if st.session_state.get("verificado"):
    correcta = PREGUNTAS[q["idx"]]["respuesta"]
    if st.session_state.correcto:
        st.success("🎉 ¡Correcto!")
    else:
        st.error("❌ Incorrecto.")
    with st.expander("Ver explicación"):
        st.markdown(PREGUNTAS[q["idx"]].get("explicacion", ""))
        st.markdown(f"**Respuesta correcta:** {correcta}")

st.divider()
st.caption("Hecho con ❤️ en Streamlit. Agrega más preguntas editando la lista `PREGUNTAS`. ")
