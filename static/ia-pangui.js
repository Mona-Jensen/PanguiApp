// static/js/ia-pangui.js

// Base de conocimiento de Pangui
const conocimientoPangui = {
    saludos: [
        "¡Hola! Soy Pangui, tu amigo explorador. ¿En qué puedo ayudarte hoy?",
        "¡Bienvenido! Estoy aquí para enseñarte sobre ciencia y naturaleza. ¿Qué quieres aprender?",
        "¡Hola! ¿Listo para una nueva aventura? Pregúntame lo que quieras."
    ],
    
    volcanes: [
        "Los volcanes son aberturas en la corteza terrestre por donde sale magma, ceniza y gases. ¡Son como las chimeneas de la Tierra!",
        "En la Araucanía hay varios volcanes importantes: el Villarrica, el Llaima y el Lonquimay. ¿Sabías que el Villarrica es uno de los más activos de Sudamérica?",
        "Los volcanes tienen diferentes niveles de alerta: Verde (calma), Amarillo (actividad moderada), Naranja (posible erupción) y Rojo (erupción en curso)."
    ],
    
    ciencia: [
        "La ciencia es una forma de entender el mundo haciendo preguntas y experimentos. ¡Tú también puedes ser científico!",
        "Los científicos usan el método científico: observan, preguntan, hipotetizan, experimentan y concluyen. ¿Quieres intentarlo?",
        "La ciencia de datos nos ayuda a analizar información para predecir fenómenos como erupciones volcánicas o el clima."
    ],
    
    juegos: [
        "En la zona de juegos puedes aprender mientras te diviertes. ¡Pruébalos todos!",
        "El juego de memoria ayuda a entrenar tu cerebro. ¿Puedes encontrar todas las parejas?",
        "StyleNet te enseña cómo las máquinas aprenden a clasificar objetos. ¡Es como tener un cerebro digital!"
    ],
    
    naturaleza: [
        "La naturaleza nos regala paisajes hermosos y recursos importantes. Debemos cuidarla y respetarla.",
        "Los bosques son los pulmones de nuestro planeta. Cada árbol produce oxígeno para que podamos respirar.",
        "El agua es vida. Los lagos y ríos de la Araucanía son hogar de muchas especies únicas."
    ],
    
    default: [
        "¡Qué interesante! ¿Puedes contarme más?",
        "Esa es una gran pregunta. ¡Sigamos explorando juntos!",
        "No tengo esa información aún, pero puedo ayudarte con volcanes, ciencia, juegos o naturaleza. ¿Qué te gustaría saber?"
    ]
};

// Respuestas rápidas según palabras clave
function obtenerRespuesta(pregunta) {
    const texto = pregunta.toLowerCase();
    
    if (texto.includes('hola') || texto.includes('buenas') || texto.includes('saludos')) {
        return conocimientoPangui.saludos[Math.floor(Math.random() * conocimientoPangui.saludos.length)];
    }
    
    if (texto.includes('volcán') || texto.includes('volcan') || texto.includes('erupción') || texto.includes('magma')) {
        return conocimientoPangui.volcanes[Math.floor(Math.random() * conocimientoPangui.volcanes.length)];
    }
    
    if (texto.includes('ciencia') || texto.includes('científico') || texto.includes('experimento') || texto.includes('datos')) {
        return conocimientoPangui.ciencia[Math.floor(Math.random() * conocimientoPangui.ciencia.length)];
    }
    
    if (texto.includes('juego') || texto.includes('jugar') || texto.includes('style') || texto.includes('memoria')) {
        return conocimientoPangui.juegos[Math.floor(Math.random() * conocimientoPangui.juegos.length)];
    }
    
    if (texto.includes('naturaleza') || texto.includes('bosque') || texto.includes('agua') || texto.includes('árbol')) {
        return conocimientoPangui.naturaleza[Math.floor(Math.random() * conocimientoPangui.naturaleza.length)];
    }
    
    return conocimientoPangui.default[Math.floor(Math.random() * conocimientoPangui.default.length)];
}

// Mostrar mensaje en el chat
function agregarMensaje(texto, tipo) {
    const chat = document.getElementById('chat-messages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${tipo === 'user' ? 'user-message' : 'bot-message'}`;
    messageDiv.innerHTML = tipo === 'user' ? `🧒 ${texto}` : `🐻 ${texto}`;
    chat.appendChild(messageDiv);
    chat.scrollTop = chat.scrollHeight;
}

// Enviar mensaje
function enviarMensaje() {
    const input = document.getElementById('ai-input');
    const pregunta = input.value.trim();
    
    if (pregunta === '') return;
    
    agregarMensaje(pregunta, 'user');
    input.value = '';
    
    // Simular que Pangui está pensando
    setTimeout(() => {
        const respuesta = obtenerRespuesta(pregunta);
        agregarMensaje(respuesta, 'bot');
    }, 500);
}

// Toggle del panel
function toggleAIPanel() {
    const panel = document.getElementById('ai-panel');
    panel.classList.toggle('minimized');
}

// Enviar con Enter
document.addEventListener('DOMContentLoaded', () => {
    const input = document.getElementById('ai-input');
    if (input) {
        input.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                enviarMensaje();
            }
        });
    }
    
    // Mensaje de bienvenida
    setTimeout(() => {
        agregarMensaje("¡Hola! Soy Pangui. ¿Qué quieres aprender hoy? Puedo ayudarte con volcanes, ciencia, juegos o naturaleza. ¡Pregúntame lo que quieras! 🐻", 'bot');
    }, 1000);
});