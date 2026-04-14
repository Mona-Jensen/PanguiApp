from flask import Flask, render_template_string
import os
import requests
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'pangui-2024'

# ============ FUNCIÓN PARA OBTENER CLIMA ============
def obtener_clima():
    try:
        url = "https://wttr.in/Santiago,Chile?format=%C|%t|%w|%h"
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            datos = response.text.split('|')
            return {
                'condicion': datos[0] if len(datos) > 0 else "Soleado",
                'temperatura': datos[1] if len(datos) > 1 else "18°C",
                'viento': datos[2] if len(datos) > 2 else "10 km/h",
                'humedad': datos[3] if len(datos) > 3 else "50%"
            }
    except:
        pass
    return {'condicion': '☀️ Soleado', 'temperatura': '18°C', 'viento': '10 km/h', 'humedad': '50%'}

# ============ PÁGINA PRINCIPAL ==========
INDEX_HTML = '''
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Pangui World - Aventuras Educativas</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
            min-height: 100vh;
            color: white;
        }
        .bg-video {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            object-fit: cover;
            z-index: -2;
            opacity: 0.4;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 40px 20px;
            position: relative;
            z-index: 1;
        }
        .avatar {
            text-align: center;
            margin-bottom: 40px;
            animation: float 3s ease-in-out infinite;
        }
        @keyframes float {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-20px); }
        }
        .avatar-img {
            width: 180px;
            height: 180px;
            border-radius: 50%;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 20px 40px rgba(0,0,0,0.3);
            border: 4px solid #ffd700;
            margin-bottom: 20px;
            overflow: hidden;
            background: linear-gradient(135deg, #d4a055, #8b5e2e);
        }
        .avatar-img img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }
        .avatar h1 { font-size: 2.5em; margin-bottom: 10px; }
        .avatar p { font-size: 1.2em; opacity: 0.9; }
        .card-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 25px;
            margin: 40px 0;
        }
        .card {
            background: rgba(255,255,255,0.1);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            padding: 30px;
            text-align: center;
            transition: all 0.3s ease;
            cursor: pointer;
            border: 1px solid rgba(255,255,255,0.2);
        }
        .card:hover {
            transform: translateY(-10px);
            box-shadow: 0 20px 40px rgba(0,0,0,0.3);
            background: rgba(255,255,255,0.2);
        }
        .card-icon { font-size: 3em; margin-bottom: 15px; }
        .card h3 { font-size: 1.5em; margin-bottom: 10px; }
        .card p { opacity: 0.8; margin-bottom: 20px; }
        .btn {
            background: linear-gradient(135deg, #d4a055, #8b5e2e);
            padding: 12px 30px;
            border: none;
            border-radius: 50px;
            color: white;
            font-weight: bold;
            cursor: pointer;
            transition: transform 0.3s;
        }
        .btn:hover { transform: scale(1.05); }
        .clima-panel {
            position: fixed;
            top: 20px;
            right: 20px;
            background: rgba(0,0,0,0.7);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            padding: 8px 15px;
            z-index: 1001;
            border: 1px solid #ffd700;
            font-size: 0.85em;
            text-align: center;
            font-family: monospace;
        }
        .clima-panel .fecha-hora { font-size: 0.75em; color: #ffd700; }
        .clima-panel .temperatura { font-size: 1.1em; font-weight: bold; }
        .ai-panel {
            position: fixed;
            bottom: 20px;
            right: 20px;
            width: 350px;
            background: rgba(0,0,0,0.95);
            border-radius: 20px;
            overflow: hidden;
            box-shadow: 0 10px 40px rgba(0,0,0,0.3);
            z-index: 1000;
        }
        .ai-header {
            background: linear-gradient(135deg, #d4a055, #8b5e2e);
            padding: 15px;
            cursor: pointer;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .ai-header .avatar-mini {
            width: 35px;
            height: 35px;
            border-radius: 50%;
            overflow: hidden;
        }
        .ai-header .avatar-mini img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }
        .ai-header h4 { flex: 1; margin: 0; }
        .ai-chat {
            height: 300px;
            overflow-y: auto;
            padding: 15px;
            display: flex;
            flex-direction: column;
            gap: 10px;
        }
        .message {
            max-width: 80%;
            padding: 10px 15px;
            border-radius: 15px;
            margin: 5px 0;
            display: flex;
            align-items: center;
            gap: 8px;
        }
        .user-message {
            background: #4ecdc4;
            align-self: flex-end;
            border-radius: 15px 15px 0 15px;
            flex-direction: row-reverse;
        }
        .bot-message {
            background: #2c3e50;
            align-self: flex-start;
            border-radius: 15px 15px 15px 0;
        }
        .bot-avatar {
            width: 30px;
            height: 30px;
            border-radius: 50%;
            overflow: hidden;
        }
        .bot-avatar img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }
        .ai-input {
            display: flex;
            padding: 15px;
            background: #1a1a2e;
            gap: 10px;
        }
        .ai-input input {
            flex: 1;
            padding: 10px;
            border: none;
            border-radius: 10px;
            background: #2c3e50;
            color: white;
        }
        .ai-input input::placeholder { color: #888; }
        .ai-input button {
            background: linear-gradient(135deg, #d4a055, #8b5e2e);
            border: none;
            border-radius: 10px;
            padding: 10px 20px;
            color: white;
            cursor: pointer;
        }
        .floating-btn {
            position: fixed;
            bottom: 20px;
            left: 20px;
            background: linear-gradient(135deg, #d4a055, #8b5e2e);
            width: 60px;
            height: 60px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            box-shadow: 0 5px 15px rgba(0,0,0,0.3);
            z-index: 1000;
            overflow: hidden;
        }
        .floating-btn img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }
        @media (max-width: 768px) {
            .ai-panel { width: 300px; }
            .avatar h1 { font-size: 1.8em; }
            .card-grid { grid-template-columns: 1fr; }
            .clima-panel { top: 10px; right: 10px; padding: 4px 10px; font-size: 0.7em; }
        }
    </style>
</head>
<body>
    <video class="bg-video" autoplay muted loop id="bgVideo">
        <source src="/static/assets/video/intro.mp4" type="video/mp4">
    </video>
    
    <div class="clima-panel" id="climaPanel">
        <div class="fecha-hora" id="fechaHora"></div>
        <div class="temperatura" id="temperatura">🌡️ Cargando...</div>
        <div id="climaInfo"></div>
    </div>
    
    <div class="container">
        <div class="avatar">
            <div class="avatar-img">
                <img src="/static/assets/images/pangui-avatar.png" alt="Pangui el Puma">
            </div>
            <h1>🌟 ¡Bienvenido a Pangui World! 🌟</h1>
            <p>Explora, aprende y juega conmigo, Pangui el puma explorador</p>
        </div>
        
        <div class="card-grid">
            <div class="card" onclick="location.href='/biblioteca'"><div class="card-icon">📚</div><h3>Biblioteca de Saberes</h3><p>Cuentos interactivos sobre naturaleza y ciencia</p><button class="btn">Explorar</button></div>
            <div class="card" onclick="location.href='/zona_juegos'"><div class="card-icon">🎮</div><h3>Zona de Desafíos</h3><p>Aprende jugando con nuestros juegos educativos</p><button class="btn">Jugar</button></div>
            <div class="card" onclick="location.href='/laboratorio'"><div class="card-icon">🔬</div><h3>Laboratorio de Ciencias</h3><p>Experimenta y descubre cómo funciona el mundo</p><button class="btn">Experimentar</button></div>
            <div class="card" onclick="location.href='/logros'"><div class="card-icon">🏆</div><h3>Mis Logros</h3><p>Certificados y reconocimientos</p><button class="btn">Ver logros</button></div>
            <div class="card" onclick="location.href='/chile_asombroso'"><div class="card-icon">🇨🇱</div><h3>Chile Asombroso</h3><p>Volcanes, récords y animales de Chile</p><button class="btn">Descubrir</button></div>
        </div>
    </div>
    
    <div class="floating-btn" onclick="toggleAIPanel()">
        <img src="/static/assets/images/pangui-avatar.png" alt="Pangui">
    </div>
    
    <div class="ai-panel" id="aiPanel">
        <div class="ai-header" onclick="toggleAIPanel()">
            <div class="avatar-mini">
                <img src="/static/assets/images/pangui-avatar.png" alt="Pangui">
            </div>
            <h4>Copiloto Pangui</h4>
            <button class="toggle-btn">▼</button>
        </div>
        <div class="ai-chat" id="chatMessages"></div>
        <div class="ai-input">
            <input type="text" id="aiInput" placeholder="Pregúntame sobre volcanes, ciencia, Chile...">
            <button onclick="enviarMensaje()">Enviar</button>
        </div>
    </div>
    
    <script>
        // ============ CLIMA EN TIEMPO REAL ============
        function actualizarFechaHora() {
            const ahora = new Date();
            const opciones = { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' };
            const fecha = ahora.toLocaleDateString('es-CL', opciones);
            const hora = ahora.toLocaleTimeString('es-CL');
            document.getElementById('fechaHora').innerHTML = `${fecha}<br>${hora}`;
        }
        
        function obtenerClima() {
            fetch('/api/clima')
                .then(response => response.json())
                .then(data => {
                    document.getElementById('temperatura').innerHTML = `🌡️ ${data.temperatura}`;
                    document.getElementById('climaInfo').innerHTML = `${data.condicion} | 💨 ${data.viento} | 💧 ${data.humedad}`;
                })
                .catch(() => {
                    document.getElementById('temperatura').innerHTML = '🌡️ 18°C';
                    document.getElementById('climaInfo').innerHTML = '☀️ Soleado';
                });
        }
        
        actualizarFechaHora();
        setInterval(actualizarFechaHora, 1000);
        obtenerClima();
        setInterval(obtenerClima, 600000);
        
        // ============ CHATBOT PANGUI IA ============
        const conocimientoPangui = {
            saludos: ["🐆 ¡Hola! Soy Pangui, tu puma explorador. ¿En qué puedo ayudarte hoy?", "🐆 ¡Bienvenido! Los pumas somos curiosos por naturaleza. ¿Qué quieres aprender?", "🐆 ¡Hola! ¿Listo para una nueva aventura educativa?", "🐆 ¡Hey! Me alegra verte. ¿Qué te gustaría saber sobre Chile o la naturaleza?"],
            volcanes: ["🌋 Los volcanes son aberturas en la corteza terrestre por donde sale magma, ceniza y gases.", "🌋 En Chile hay más de 2,000 volcanes, de los cuales 92 están activos.", "🌋 Los niveles de alerta volcánica son: Verde (calma), Amarillo (actividad), Naranja (peligro) y Rojo (erupción).", "🌋 El volcán más alto del mundo es el Ojos del Salado, en Chile, con 6,893 metros.", "🌋 El Villarrica es uno de los volcanes más activos de Sudamérica y tiene un lago de lava."],
            ciencia: ["🔬 La ciencia nos ayuda a entender el mundo. ¿Sabías que el método científico tiene 5 pasos?", "🔬 La fotosíntesis es el proceso donde las plantas convierten la luz del sol en energía.", "🔬 El agua puede existir en tres estados: sólido (hielo), líquido y gaseoso (vapor).", "🔬 El cuerpo humano tiene 206 huesos."],
            animales: ["🐾 El pudú es el ciervo más pequeño del mundo y vive en los bosques de Chile.", "🦅 El cóndor andino es el ave voladora más grande del mundo. ¡Puede pesar hasta 15 kilos!", "🐆 Los pumas somos felinos solitarios y podemos saltar hasta 5 metros de altura.", "🦊 El zorro de Darwin es una especie única que solo vive en Chile.", "🐸 La ranita de Darwin es famosa porque los papás crían a sus renacuajos en la boca."],
            chile: ["🇨🇱 Chile es el país más largo del mundo: 4,270 km de norte a sur.", "🏜️ El Desierto de Atacama es el más árido del planeta. ¡Hay lugares donde nunca ha llovido!", "🗿 La Isla de Pascua tiene más de 900 moais, las famosas estatuas de piedra.", "🏔️ La Cordillera de los Andes es la más larga del mundo y atraviesa todo Chile."],
            naturaleza: ["🌿 Los bosques nativos de Chile albergan araucarias, árboles que pueden vivir más de 1,000 años.", "💧 El agua es vida. Cada persona necesita beber 2 litros de agua al día.", "♻️ Reciclar ayuda a cuidar el planeta. ¿Sabías que el vidrio se puede reciclar infinitas veces?"],
            juegos: ["🎮 En la zona de juegos puedes entrenar tu memoria con animales chilenos.", "👕 StyleNet te enseña sobre moda sostenible mientras te diviertes.", "🌋 En Misión Volcán aprenderás los niveles de alerta para protegerte.", "🏆 Completa los juegos y obtendrás certificados especiales."],
            despedidas: ["🐆 ¡Hasta luego! Fue un placer ayudarte. ¡Vuelve pronto!", "🐆 ¡Chao! No olvides seguir explorando el mundo de la ciencia.", "🐆 ¡Nos vemos! Recuerda cuidar la naturaleza como los pumas cuidamos el bosque."],
            default: ["🐆 ¡Qué interesante! ¿Puedes contarme más?", "🐆 Eso es muy curioso. Dime más específicamente qué quieres aprender.", "🐆 Aún estoy aprendiendo, pero puedo ayudarte con volcanes, animales, ciencia o datos de Chile."]
        };
        
        function obtenerRespuestaInteligente(pregunta) {
            const texto = pregunta.toLowerCase();
            if (texto.match(/hola|buenas|saludos|hey|qué tal/i)) return conocimientoPangui.saludos[Math.floor(Math.random() * conocimientoPangui.saludos.length)];
            if (texto.match(/volcán|volcan|erupción|magma|lava|villarrica|llaima|calbuco|ojos del salado|tupungatito/i)) return conocimientoPangui.volcanes[Math.floor(Math.random() * conocimientoPangui.volcanes.length)];
            if (texto.match(/animal|pudú|puma|cóndor|zorro|ranita|huemul|guanaco|chinchilla|aves|felino|ciervo|ballena|pingüino/i)) return conocimientoPangui.animales[Math.floor(Math.random() * conocimientoPangui.animales.length)];
            if (texto.match(/chile|país|desierto|atacama|pascua|isla|cordillera|andes|patagonia|río|lago|valle|región/i)) return conocimientoPangui.chile[Math.floor(Math.random() * conocimientoPangui.chile.length)];
            if (texto.match(/ciencia|científico|experimento|fotosíntesis|agua|huesos|cuerpo|plantas|energía|química|física|biología/i)) return conocimientoPangui.ciencia[Math.floor(Math.random() * conocimientoPangui.ciencia.length)];
            if (texto.match(/naturaleza|bosque|árbol|reciclar|contaminación|medio ambiente|ecología|flora|fauna|conservación/i)) return conocimientoPangui.naturaleza[Math.floor(Math.random() * conocimientoPangui.naturaleza.length)];
            if (texto.match(/juego|jugar|memoria|stylenet|misión|desafío|zona/i)) return conocimientoPangui.juegos[Math.floor(Math.random() * conocimientoPangui.juegos.length)];
            if (texto.match(/adiós|chao|nos vemos|hasta luego|bye|salir|terminar/i)) return conocimientoPangui.despedidas[Math.floor(Math.random() * conocimientoPangui.despedidas.length)];
            if (texto.match(/pangui|quién eres|eres|presentación|aventura|qué haces|cómo te llamas|quien eres tu|puma|explorador/i)) return "🐆 ¡Yo soy Pangui! Un puma chileno explorador. Mi misión es ayudarte a aprender sobre ciencia, naturaleza y Chile de forma divertida. ¿Qué quieres saber hoy?";
            if (texto.match(/gracias|gracias pangui|te agradezco|good|excelente|perfecto|muy bien/i)) return "🐆 ¡De nada! Me alegra poder ayudarte. ¿Qué más quieres aprender hoy?";
            return conocimientoPangui.default[Math.floor(Math.random() * conocimientoPangui.default.length)];
        }
        
        function hablar(mensaje) {
            const utterance = new SpeechSynthesisUtterance(mensaje);
            utterance.lang = 'es-CL';
            utterance.rate = 0.9;
            utterance.pitch = 1.1;
            utterance.volume = 0.9;
            const voices = window.speechSynthesis.getVoices();
            const vozLatina = voices.find(v => v.lang === 'es-CL' || v.lang === 'es-MX' || v.lang === 'es-AR');
            if (vozLatina) utterance.voice = vozLatina;
            window.speechSynthesis.cancel();
            window.speechSynthesis.speak(utterance);
        }
        
        let panelMinimizado = false;
        function toggleAIPanel() {
            const panel = document.getElementById('aiPanel');
            panelMinimizado = !panelMinimizado;
            panel.style.transform = panelMinimizado ? 'translateY(calc(100% - 60px))' : 'translateY(0)';
        }
        
        function agregarMensaje(texto, tipo) {
            const chat = document.getElementById('chatMessages');
            const div = document.createElement('div');
            div.className = `message ${tipo === 'user' ? 'user-message' : 'bot-message'}`;
            if (tipo === 'bot') {
                div.innerHTML = `<div class="bot-avatar"><img src="/static/assets/images/pangui-avatar.png" alt="Pangui"></div><span>${texto}</span>`;
            } else {
                div.innerHTML = `<span>🧒 ${texto}</span>`;
            }
            chat.appendChild(div);
            chat.scrollTop = chat.scrollHeight;
        }
        
        function enviarMensaje() {
            const input = document.getElementById('aiInput');
            const pregunta = input.value.trim();
            if (pregunta === '') return;
            agregarMensaje(pregunta, 'user');
            input.value = '';
            setTimeout(() => {
                const respuesta = obtenerRespuestaInteligente(pregunta);
                agregarMensaje(respuesta, 'bot');
                hablar(respuesta);
            }, 600);
        }
        
        document.getElementById('aiInput').addEventListener('keypress', function(e) { if (e.key === 'Enter') enviarMensaje(); });
        setTimeout(() => {
            agregarMensaje("🐆 ¡Hola! Soy Pangui, tu puma explorador. ¿Qué quieres aprender hoy? Puedo ayudarte con volcanes 🌋, animales 🦊, ciencia 🔬, naturaleza 🌿 o datos increíbles de Chile 🇨🇱. ¡Pregúntame lo que quieras!", 'bot');
        }, 1000);
        
        // Precargar voces
        setTimeout(() => { window.speechSynthesis.getVoices(); }, 100);
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(INDEX_HTML)

@app.route('/api/clima')
def api_clima():
    clima = obtener_clima()
    return clima

# ============ BIBLIOTECA CON CUENTOS COMPLETOS ==========
@app.route('/biblioteca')
def biblioteca():
    return '''
    <!DOCTYPE html>
    <html>
    <head><title>Biblioteca - Pangui World</title>
    <style>
        body { font-family: 'Segoe UI', Arial; background: linear-gradient(135deg, #1a1a2e, #16213e); color: white; padding: 40px; }
        .container { max-width: 1200px; margin: 0 auto; }
        .avatar { text-align: center; margin-bottom: 40px; }
        .avatar-img { width: 100px; height: 100px; border-radius: 50%; overflow: hidden; display: inline-block; margin-bottom: 20px; }
        .avatar-img img { width: 100%; height: 100%; object-fit: cover; }
        .cuentos-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 25px; }
        .cuento { background: rgba(255,255,255,0.1); border-radius: 20px; padding: 25px; text-align: center; cursor: pointer; transition: transform 0.3s; }
        .cuento:hover { transform: scale(1.05); background: rgba(255,255,255,0.2); }
        .leido { border: 3px solid #ffd700; }
        .btn { background: linear-gradient(135deg, #d4a055, #8b5e2e); padding: 10px 20px; border: none; border-radius: 10px; color: white; cursor: pointer; margin-top: 15px; }
    </style>
    </head>
    <body>
    <div class="container">
        <div class="avatar"><div class="avatar-img"><img src="/static/assets/images/pangui-avatar.png" alt="Pangui"></div><h1>Biblioteca de Saberes</h1><p>Descubre cuentos llenos de aventura con Pangui el puma</p></div>
        <div class="cuentos-grid">
            <div class="cuento" id="cuento1" onclick="location.href='/cuento/bosque_luces'"><div style="font-size:3em;">🌳</div><h3>Pangui y el Bosque de las Luces</h3><p>Aprende sobre la biodiversidad</p><button class="btn">Leer</button></div>
            <div class="cuento" id="cuento2" onclick="location.href='/cuento/tres_vientos'"><div style="font-size:3em;">💨</div><h3>Pangui y el Susurro de los Tres Vientos</h3><p>Descubre los secretos del clima</p><button class="btn">Leer</button></div>
            <div class="cuento" id="cuento3" onclick="location.href='/cuento/espejos_agua'"><div style="font-size:3em;">💧</div><h3>Los Espejos de Agua</h3><p>Importancia del agua</p><button class="btn">Leer</button></div>
            <div class="cuento" id="cuento4" onclick="location.href='/cuento/gigantes_fuego'"><div style="font-size:3em;">🌋</div><h3>Los Gigantes de Fuego</h3><p>Conoce los volcanes</p><button class="btn">Leer</button></div>
        </div>
        <div style="text-align:center; margin-top:40px"><button class="btn" onclick="location.href='/'">← Volver</button></div>
    </div>
    <script>
        if (localStorage.getItem('cuento1_leido')==='true') document.getElementById('cuento1').classList.add('leido');
        if (localStorage.getItem('cuento2_leido')==='true') document.getElementById('cuento2').classList.add('leido');
        if (localStorage.getItem('cuento3_leido')==='true') document.getElementById('cuento3').classList.add('leido');
        if (localStorage.getItem('cuento4_leido')==='true') document.getElementById('cuento4').classList.add('leido');
    </script>
    </body>
    </html>
    '''

# ============ CUENTO 1 ==========
@app.route('/cuento/bosque_luces')
def cuento_bosque_luces():
    return '''
    <!DOCTYPE html>
    <html>
    <head><title>Pangui y el Bosque de las Luces</title>
    <style>
        body { font-family: 'Segoe UI', Arial; background: linear-gradient(135deg, #1a1a2e, #16213e); color: white; padding: 40px; }
        .container { max-width: 800px; margin: 0 auto; background: rgba(0,0,0,0.7); border-radius: 30px; padding: 40px; }
        .avatar-mini { width: 60px; height: 60px; border-radius: 50%; overflow: hidden; margin: 0 auto 20px; }
        .avatar-mini img { width: 100%; height: 100%; object-fit: cover; }
        h1 { text-align: center; }
        .cuento-texto { line-height: 1.8; font-size: 1.1em; text-align: justify; }
        .btn { background: linear-gradient(135deg, #d4a055, #8b5e2e); padding: 10px 20px; border: none; border-radius: 10px; color: white; cursor: pointer; margin: 10px; }
    </style>
    </head>
    <body>
    <div class="container">
        <div class="avatar-mini"><img src="/static/assets/images/pangui-avatar.png" alt="Pangui"></div>
        <h1>🌳 Pangui y el Bosque de las Luces 🌳</h1>
        <div class="cuento-texto">
            <p>En las profundas y húmedas tierras de la Araucanía, donde los antiguos árboles tocan el cielo, vivía Pangui, un puma de pelaje color arena y ojos brillantes como el sol. Pangui no solo era el cazador más ágil, sino también el guardián de los secretos de la naturaleza.</p>
            <p>Una noche de verano, cerca de las orillas del río Imperial, Pangui notó que el suelo del bosque comenzaba a parpadear. No era fuego, ni eran estrellas caídas.</p>
            <p>—¡Miren esto! —exclamó Pangui a los pequeños animales que lo seguían—. Son las candelillas y sus primos, los escarabajos elatéridos.</p>
            <p>De pronto, un escarabajo muy especial aterrizó en la zarpa de Pangui. Tenía dos puntos brillantes en su tórax, ¡parecían los focos de un auto minúsculo!</p>
            <p>—Este pequeño amigo —explicó Pangui con voz profunda— produce luz fría. Usa una receta mágica llamada luciferina y oxígeno para brillar sin quemarse. Lo hace para encontrar pareja o para decir: "¡Cuidado, no me coman!".</p>
            <p>Pero de repente, la luz del escarabajo se volvió tenue. A lo lejos, unas luces artificiales de una ciudad cercana brillaban tan fuerte que los insectos se confundían. Además, el aire traía un olor extraño a químicos y el suelo estaba seco.</p>
            <p>—¡Alerta de ecología! —rugió Pangui suavemente—. Si hay demasiada luz de ciudad, estos bichitos no pueden verse entre ellos. Y si el suelo está contaminado, sus larvas, los gusanos ferrocarril, no pueden crecer.</p>
            <p>¡Había que actuar! Pangui lideró una misión trepidante. Con sus poderosas garras, comenzó a mover ramas secas para crear refugios húmedos y oscuros.</p>
            <p>—¡Rápido! —decía Pangui mientras saltaba sobre un arroyo—. Necesitamos que este rincón sea el más limpio y oscuro de Chile. ¡Donde hay luz natural, hay vida sana!</p>
            <p>Los animales ayudaron a limpiar los restos de basura y a proteger las zonas de agua. Poco a poco, la oscuridad natural regresó al bosque y, con ella, ocurrió algo maravilloso: un destello verde comenzó a subir por los troncos. Eran las larvas de luz, los famosos "gusanos ferrocarril", que brillaban como trenes eléctricos entre el musgo.</p>
            <p>El bosque se transformó en una fiesta de bioluminiscencia. Luces amarillas en el abdomen de las luciérnagas y puntos verdes en los escarabajos crearon un paisaje sacado de un sueño.</p>
            <p>—Recuerden —concluyó Pangui, mientras los insectos danzaban a su alrededor—, estos bichitos son los termómetros del bosque. Si ellos brillan, significa que nuestro hogar está limpio, fértil y lleno de biodiversidad.</p>
            <p>Pangui se estiró como un gato gigante y, bajo la luz de las candelillas, vigiló el bosque para que el brillo de la ciencia nunca se apagara.</p>
        </div>
        <div style="text-align:center;"><button class="btn" onclick="marcarLeido(1)">✅ Marcar como leído</button><button class="btn" onclick="location.href='/biblioteca'">← Volver</button></div>
    </div>
    <script>
        function marcarLeido(id) { localStorage.setItem(`cuento${id}_leido`,'true'); alert('¡Cuento marcado como leído!'); location.href='/biblioteca'; }
    </script>
    </body>
    </html>
    '''

# ============ CUENTO 2 ==========
@app.route('/cuento/tres_vientos')
def cuento_tres_vientos():
    return '''
    <!DOCTYPE html>
    <html>
    <head><title>Pangui y el Susurro de los Tres Vientos</title>
    <style>
        body { font-family: 'Segoe UI', Arial; background: linear-gradient(135deg, #1a1a2e, #16213e); color: white; padding: 40px; }
        .container { max-width: 800px; margin: 0 auto; background: rgba(0,0,0,0.7); border-radius: 30px; padding: 40px; }
        .avatar-mini { width: 60px; height: 60px; border-radius: 50%; overflow: hidden; margin: 0 auto 20px; }
        .avatar-mini img { width: 100%; height: 100%; object-fit: cover; }
        h1 { text-align: center; }
        .cuento-texto { line-height: 1.8; font-size: 1.1em; text-align: justify; }
        .btn { background: linear-gradient(135deg, #d4a055, #8b5e2e); padding: 10px 20px; border: none; border-radius: 10px; color: white; cursor: pointer; margin: 10px; }
    </style>
    </head>
    <body>
    <div class="container">
        <div class="avatar-mini"><img src="/static/assets/images/pangui-avatar.png" alt="Pangui"></div>
        <h1>💨 Pangui y el Susurro de los Tres Vientos 💨</h1>
        <div class="cuento-texto">
            <p>En la cima de una alta montaña de los Andes, el puma Pangui se estiraba bajo el sol. Pangui no era un puma cualquiera; era un viajero que amaba entender por qué en un mismo país podías usar sandalias en un extremo y bufanda en el otro.</p>
            <p>—¡Hoy es un gran día para una carrera climática! —exclamó Pangui, ajustando sus bigotes.</p>
            <p>De pronto, un viento caliente y seco sopló desde el Norte. Era el Viento del Desierto.<br>—¡Ven conmigo, Pangui! —susurró el viento—. Aquí el sol siempre brilla sobre la arena roja y las rocas de Atacama. Casi nunca llueve, y el aire es tan seco que las estrellas se ven más brillantes que en ningún otro lugar.</p>
            <p>Pangui corrió hacia el norte, sintiendo el calor en sus patas. Vio volcanes y flamencos, pero pronto el calor le dio sed. Entonces, dio un gran salto hacia el Centro.</p>
            <p>—¡Bienvenido al equilibrio! —cantó el Viento Mediterráneo.<br>Aquí, Pangui encontró valles verdes y llenos de flores. El clima era amable: veranos cálidos para jugar y otoños con lluvia suave para que crecieran las uvas y los duraznos. Pero Pangui, que era muy curioso, escuchó un rugido que venía desde más abajo.</p>
            <p>Con un salto trepidante, Pangui llegó al Sur. Allí, el aire cambió de golpe.<br>—¡Prepárate para mojarte! —bramó el Viento de la Lluvia.<br>Enormes nubes grises cubrieron el cielo y las gotas empezaron a caer sobre los bosques de araucarias. Pangui sacudió su pelaje empapado. En esta zona, la lluvia era la jefa, alimentando ríos caudalosos y lagos de color azul profundo.</p>
            <p>—¡Es increíble! —gritó Pangui mientras corría entre la neblina—. ¡Pero aún siento que falta algo más frío!</p>
            <p>Pangui corrió hacia el Extremo Sur, donde la tierra se rompe en mil pedazos. Allí lo recibió el Viento del Hielo. El aire era tan frío que el aliento de Pangui parecía humo. Frente a él, gigantescas murallas de hielo azul, los glaciares, crujían como si estuvieran vivos.</p>
            <p>—Aquí guardamos el agua más pura de la Tierra —susurró el viento frío entre los pingüinos.</p>
            <p>Pangui, después de cruzar todo Chile en un solo día, regresó a su montaña. Se sentó a mirar cómo el sol se ponía sobre el mar.</p>
            <p>—¡Qué país tan asombroso! —pensó—. Desde el calor que quema la arena, pasando por el valle donde todo crece, hasta la lluvia que da vida al bosque y el hielo que guarda el frío eterno.</p>
            <p>Pangui cerró sus ojos, feliz de vivir en un lugar donde cada viento cuenta una historia diferente.</p>
        </div>
        <div style="text-align:center;"><button class="btn" onclick="marcarLeido(2)">✅ Marcar como leído</button><button class="btn" onclick="location.href='/biblioteca'">← Volver</button></div>
    </div>
    <script>
        function marcarLeido(id) { localStorage.setItem(`cuento${id}_leido`,'true'); alert('¡Cuento marcado como leído!'); location.href='/biblioteca'; }
    </script>
    </body>
    </html>
    '''

# ============ CUENTO 3 ==========
@app.route('/cuento/espejos_agua')
def cuento_espejos_agua():
    return '''
    <!DOCTYPE html>
    <html>
    <head><title>Pangui y los Espejos de Agua</title>
    <style>
        body { font-family: 'Segoe UI', Arial; background: linear-gradient(135deg, #1a1a2e, #16213e); color: white; padding: 40px; }
        .container { max-width: 800px; margin: 0 auto; background: rgba(0,0,0,0.7); border-radius: 30px; padding: 40px; }
        .avatar-mini { width: 60px; height: 60px; border-radius: 50%; overflow: hidden; margin: 0 auto 20px; }
        .avatar-mini img { width: 100%; height: 100%; object-fit: cover; }
        h1 { text-align: center; }
        .cuento-texto { line-height: 1.8; font-size: 1.1em; text-align: justify; }
        .btn { background: linear-gradient(135deg, #d4a055, #8b5e2e); padding: 10px 20px; border: none; border-radius: 10px; color: white; cursor: pointer; margin: 10px; }
    </style>
    </head>
    <body>
    <div class="container">
        <div class="avatar-mini"><img src="/static/assets/images/pangui-avatar.png" alt="Pangui"></div>
        <h1>💧 Pangui y los Espejos de Agua 💧</h1>
        <div class="cuento-texto">
            <p>En las altas cumbres de la cordillera, Pangui, el puma sabio, observaba con preocupación el horizonte. El sol brillaba con mucha fuerza y los glaciares, que eran los grandes "congeladores" de agua de Chile, se veían cada vez más pequeños.</p>
            <p>—¡El agua es el tesoro más valioso! —dijo Pangui, mirando su reflejo en una pequeña laguna que antes era un gran lago—. Si no la cuidamos, los espejos de agua desaparecerán.</p>
            <p>Pangui decidió emprender una misión trepidante cerro abajo. En su camino, encontró a una familia de vizcachas que intentaba beber de un arroyo que apenas llevaba un hilo de agua.</p>
            <p>—¡Pangui! —gritaron las vizcachas—. ¡El agua se está escondiendo!</p>
            <p>—No se está escondiendo —explicó Pangui con voz firme—. Chile enfrenta un déficit hídrico. Eso significa que cae menos nieve y lluvia que antes, y nosotros gastamos más de lo que la naturaleza nos entrega. ¡Cada gota cuenta como si fuera un diamante!</p>
            <p>Pangui comenzó a correr hacia los valles centrales, saltando sobre piedras secas. En el camino, vio a unos humanos dejando una manguera abierta mientras lavaban un auto y a otros que no reparaban una llave que goteaba: ¡ploc, ploc, ploc!</p>
            <p>—¡Alto ahí! —rugió Pangui con elegancia—. ¿Sabían que una llave que gotea puede desperdiciar baldes enteros de agua en un solo día? El agua que hoy botas es la que mañana les faltará a los árboles y a los animales del sur.</p>
            <p>Pangui les enseñó tres trucos de "Guardián del Agua": Cerrar la llave mientras te lavas los dientes (¡ahorras litros!). Regar las plantas cuando el sol se esconde para que el agua no se evapore. Ducharse rápido, ¡tan rápido como un puma corriendo por el bosque!</p>
            <p>De pronto, el cielo se puso gris y una lluvia suave comenzó a caer. Pangui no se escondió; al contrario, se puso a bailar bajo las gotas. Pero les advirtió a todos:</p>
            <p>—¡No se confíen! Aunque hoy llueva, la tierra está sedienta. Debemos aprender a vivir con menos y a proteger nuestros ríos y humedales.</p>
            <p>Al llegar al final del día, Pangui volvió a su montaña. Miró hacia abajo y vio que en el valle muchas personas habían comenzado a cuidar sus "espejos de agua". El puma sonrió, sabiendo que si todos trabajamos como un solo equipo, la vida seguirá brotando en cada rincón de Chile.</p>
            <p>Pangui bebió un sorbo de agua fresca y clara, prometiendo que siempre sería el primero en proteger la sangre de la tierra.</p>
        </div>
        <div style="text-align:center;"><button class="btn" onclick="marcarLeido(3)">✅ Marcar como leído</button><button class="btn" onclick="location.href='/biblioteca'">← Volver</button></div>
    </div>
    <script>
        function marcarLeido(id) { localStorage.setItem(`cuento${id}_leido`,'true'); alert('¡Cuento marcado como leído!'); location.href='/biblioteca'; }
    </script>
    </body>
    </html>
    '''

# ============ CUENTO 4 ==========
@app.route('/cuento/gigantes_fuego')
def cuento_gigantes_fuego():
    return '''
    <!DOCTYPE html>
    <html>
    <head><title>Pangui y los Gigantes de Fuego</title>
    <style>
        body { font-family: 'Segoe UI', Arial; background: linear-gradient(135deg, #1a1a2e, #16213e); color: white; padding: 40px; }
        .container { max-width: 800px; margin: 0 auto; background: rgba(0,0,0,0.7); border-radius: 30px; padding: 40px; }
        .avatar-mini { width: 60px; height: 60px; border-radius: 50%; overflow: hidden; margin: 0 auto 20px; }
        .avatar-mini img { width: 100%; height: 100%; object-fit: cover; }
        h1 { text-align: center; }
        .cuento-texto { line-height: 1.8; font-size: 1.1em; text-align: justify; }
        .btn { background: linear-gradient(135deg, #d4a055, #8b5e2e); padding: 10px 20px; border: none; border-radius: 10px; color: white; cursor: pointer; margin: 10px; }
    </style>
    </head>
    <body>
    <div class="container">
        <div class="avatar-mini"><img src="/static/assets/images/pangui-avatar.png" alt="Pangui"></div>
        <h1>🌋 Pangui y los Gigantes de Fuego 🌋</h1>
        <div class="cuento-texto">
            <p>En lo alto de la Cordillera de los Andes, el puma Pangui se sentaba a observar el horizonte. A lo lejos, vio unas montañas perfectas con sombreros de nieve, pero de algunas salía un pequeño hilo de humo blanco, como si la tierra estuviera fumando una pipa.</p>
            <p>—¡Despierten, pequeños! —exclamó Pangui a un grupo de zorritos—. Hoy vamos a conocer a los Gigantes de Fuego.</p>
            <p>Pangui les explicó que Chile es un país único en el mundo porque está sentado justo sobre el Cinturón de Fuego del Pacífico. ¡Tenemos más de 2.000 volcanes! Es como si bajo nuestros pies hubiera una cocina gigante siempre encendida.</p>
            <p>—¿Son peligrosos, Pangui? —preguntó un zorrito temblando un poco.</p>
            <p>—No hay que tenerles miedo, pero sí mucho respeto —respondió Pangui con sabiduría—. Son como abuelos que a veces roncan fuerte. En Chile tenemos 92 que están "despiertos". Los más famosos son el Villarrica, el Llaima y el Calbuco.</p>
            <p>De pronto, la tierra comenzó a vibrar suavemente: ¡rum-rum-rum! Pangui no se asustó; sabía que el Gigante estaba estirando sus músculos.</p>
            <p>—¡Miren! —señaló Pangui hacia el sur—. Debajo de nosotros, la placa de Nazca se mete bajo la placa Sudamericana. Eso genera mucha presión y calor, derritiendo la roca hasta convertirla en magma. Cuando el magma tiene mucha energía, sale a saludar por el cráter y se convierte en lava.</p>
            <p>Pangui lideró una carrera trepidante colina abajo, enseñándoles que, aunque los volcanes pueden lanzar cenizas y lava, también son creadores. Gracias a ellos, el suelo de Chile es muy fértil, las aguas de las termas son calientitas y las montañas tienen esas formas tan hermosas.</p>
            <p>—Si un volcán despierta de verdad —dijo Pangui mientras llegaban a una zona segura—, siempre hay que seguir las instrucciones de los expertos, alejarse de los ríos y mantener la calma. ¡Nosotros los pumas sabemos que la prevención es nuestro mejor superpoder!</p>
            <p>Al caer la noche, Pangui miró hacia el volcán Villarrica. En la cima, se veía un suave resplandor rojo, como una pequeña linterna natural en medio de la oscuridad. El puma se acurrucó en su cueva, agradecido de vivir en una tierra tan viva y poderosa, donde los gigantes de fuego cuidan el horizonte.</p>
            <p>¡Y con un rugido de buenas noches, Pangui se fue a soñar con montañas que lanzan chispas de colores!</p>
        </div>
        <div style="text-align:center;"><button class="btn" onclick="marcarLeido(4)">✅ Marcar como leído</button><button class="btn" onclick="location.href='/biblioteca'">← Volver</button></div>
    </div>
    <script>
        function marcarLeido(id) { localStorage.setItem(`cuento${id}_leido`,'true'); alert('¡Cuento marcado como leído!'); location.href='/biblioteca'; }
    </script>
    </body>
    </html>
    '''

# ============ ZONA DE JUEGOS ==========
@app.route('/zona_juegos')
def zona_juegos():
    return '''
    <!DOCTYPE html>
    <html>
    <head><title>Zona de Juegos - Pangui World</title>
    <style>
        body { font-family: 'Segoe UI', Arial; background: linear-gradient(135deg, #1a1a2e, #16213e); color: white; padding: 40px; }
        .container { max-width: 1200px; margin: 0 auto; }
        .avatar { text-align: center; margin-bottom: 40px; }
        .avatar-img { width: 100px; height: 100px; border-radius: 50%; overflow: hidden; display: inline-block; margin-bottom: 20px; }
        .avatar-img img { width: 100%; height: 100%; object-fit: cover; }
        .juegos-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 25px; }
        .juego { background: rgba(255,255,255,0.1); border-radius: 20px; padding: 30px; text-align: center; cursor: pointer; transition: transform 0.3s; }
        .juego:hover { transform: scale(1.05); background: rgba(255,255,255,0.2); }
        .card-icon { font-size: 3em; margin-bottom: 15px; }
        .btn { background: linear-gradient(135deg, #d4a055, #8b5e2e); padding: 10px 20px; border: none; border-radius: 10px; color: white; cursor: pointer; margin-top: 15px; }
    </style>
    </head>
    <body>
    <div class="container">
        <div class="avatar"><div class="avatar-img"><img src="/static/assets/images/pangui-avatar.png" alt="Pangui"></div><h1>Zona de Desafíos</h1><p>¡Aprende jugando con Pangui!</p></div>
        <div class="juegos-grid">
            <div class="juego" onclick="location.href='/juego_parejas'"><div class="card-icon">🧠</div><h3>Juego de Memoria</h3><p>Animales chilenos</p><button class="btn">Jugar</button></div>
            <div class="juego" onclick="location.href='/juego_stylenet'"><div class="card-icon">👕</div><h3>StyleNet: Moda Sostenible</h3><p>Arrastra el nombre a la prenda</p><button class="btn">Jugar</button></div>
            <div class="juego" onclick="location.href='/mision_volcan'"><div class="card-icon">🌋</div><h3>Misión Volcán</h3><p>Niveles de alerta y prevención</p><button class="btn">Comenzar</button></div>
        </div>
        <div style="text-align:center; margin-top:40px"><button class="btn" onclick="location.href='/'">← Volver</button></div>
    </div>
    </body>
    </html>
    '''

# ============ JUEGO DE MEMORIA ==========
@app.route('/juego_parejas')
def juego_parejas():
    return '''
    <!DOCTYPE html>
    <html>
    <head><title>Juego de Memoria - Animales Chilenos</title>
    <style>
        body { text-align: center; background: linear-gradient(135deg, #1a1a2e, #16213e); color: white; padding: 40px; font-family: Arial; }
        .avatar-mini { width: 60px; height: 60px; border-radius: 50%; overflow: hidden; margin: 0 auto 20px; }
        .avatar-mini img { width: 100%; height: 100%; object-fit: cover; }
        .tablero { display: grid; grid-template-columns: repeat(4, 1fr); gap: 15px; max-width: 800px; margin: 30px auto; }
        .carta { aspect-ratio: 1; background: linear-gradient(135deg, #d4a055, #8b5e2e); border-radius: 15px; cursor: pointer; display: flex; align-items: center; justify-content: center; transition: 0.3s; }
        .carta:hover { transform: scale(1.05); }
        .carta.volteada, .carta.encontrada { background: #ffd700; }
        .carta img { width: 80%; height: 80%; object-fit: contain; display: none; }
        .carta.volteada img, .carta.encontrada img { display: block; }
        .carta-back { font-size: 2.5em; }
        .btn { background: linear-gradient(135deg, #d4a055, #8b5e2e); padding: 10px 20px; border: none; border-radius: 10px; color: white; cursor: pointer; margin: 5px; }
        .stats { display: flex; justify-content: center; gap: 30px; margin: 20px; }
    </style>
    </head>
    <body>
    <div class="avatar-mini"><img src="/static/assets/images/pangui-avatar.png" alt="Pangui"></div>
    <h1>🧠 Juego de Memoria - Animales Chilenos</h1>
    <div class="stats"><div>🎯 Movimientos: <span id="movimientos">0</span></div><div>⭐ Parejas: <span id="puntaje">0</span>/6</div></div>
    <div class="tablero" id="tablero"></div>
    <button class="btn" onclick="reiniciar()">Reiniciar</button>
    <button class="btn" onclick="location.href='/zona_juegos'">Volver</button>
    <script>
        function playSound(t) { const a=new Audio(`/static/assets/audio/${t}.mp3`); a.volume=0.3; a.play().catch(()=>{}); }
        function hablar(m) { const u=new SpeechSynthesisUtterance(m); u.lang='es-CL'; u.rate=0.85; u.pitch=1.2; window.speechSynthesis.cancel(); window.speechSynthesis.speak(u); }
        function mostrarConfeti(){
            const c=document.createElement('div'); c.style.cssText='position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none;z-index:9999;';
            for(let i=0;i<100;i++){ const p=document.createElement('div'); p.style.cssText=`position:absolute;left:${Math.random()*100}%;background:hsl(${Math.random()*360},100%,50%);width:${Math.random()*10+5}px;height:${Math.random()*10+5}px;animation:cf 3s ease-out forwards;`; c.appendChild(p); }
            document.body.appendChild(c); setTimeout(()=>c.remove(),3000);
        }
        const style=document.createElement('style'); style.textContent='@keyframes cf{0%{transform:translateY(-100px) rotate(0deg);opacity:1;}100%{transform:translateY(100vh) rotate(360deg);opacity:0;}}'; document.head.appendChild(style);
        const animales = [
            { nombre:"Pudú", img:"/static/assets/images/animales/pudu.png" },
            { nombre:"Cóndor", img:"/static/assets/images/animales/condor.png" },
            { nombre:"Puma", img:"/static/assets/images/animales/puma.png" },
            { nombre:"Huemul", img:"/static/assets/images/animales/huemul.png" },
            { nombre:"Zorro de Darwin", img:"/static/assets/images/animales/zorro_de_darwin.png" },
            { nombre:"Ranita de Darwin", img:"/static/assets/images/animales/ranita de darwin.png" }
        ];
        let cartas=[], volteadas=[], bloqueado=false, parejas=0, movimientos=0;
        function iniciar(){
            let pares=[...animales,...animales];
            for(let i=pares.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [pares[i],pares[j]]=[pares[j],pares[i]]; }
            cartas=pares.map((a,idx)=>({id:idx, animal:a, volteada:false, encontrada:false}));
            volteadas=[]; bloqueado=false; parejas=0; movimientos=0;
            document.getElementById('puntaje').innerText='0'; document.getElementById('movimientos').innerText='0';
            render();
        }
        function render(){
            const t=document.getElementById('tablero'); t.innerHTML='';
            cartas.forEach((c,i)=>{
                const div=document.createElement('div'); div.className='carta';
                if(c.encontrada||c.volteada){ div.classList.add('volteada'); div.innerHTML=`<img src="${c.animal.img}" alt="${c.animal.nombre}">`; }
                else div.innerHTML='<div class="carta-back">?</div>';
                div.onclick=()=>seleccionar(i);
                t.appendChild(div);
            });
        }
        function seleccionar(i){
            if(bloqueado||cartas[i].encontrada||cartas[i].volteada) return;
            cartas[i].volteada=true; render(); volteadas.push(i);
            if(volteadas.length===2){
                bloqueado=true; movimientos++; document.getElementById('movimientos').innerText=movimientos;
                const [i1,i2]=volteadas;
                if(cartas[i1].animal.nombre===cartas[i2].animal.nombre){
                    playSound('correcto');
                    hablar('¡Muy bien! Encontraste una pareja');
                    cartas[i1].encontrada=true; cartas[i2].encontrada=true;
                    cartas[i1].volteada=false; cartas[i2].volteada=false;
                    parejas++; document.getElementById('puntaje').innerText=parejas;
                    volteadas=[]; bloqueado=false; render();
                    if(parejas===6){
                        playSound('victoria');
                        hablar('¡Felicidades! Completaste el juego');
                        mostrarConfeti();
                        setTimeout(()=>alert('🎉 ¡Ganaste! 🎉'),100);
                    }
                } else {
                    playSound('incorrecto');
                    hablar('¡Casi! Sigue intentando');
                    setTimeout(()=>{ cartas[i1].volteada=false; cartas[i2].volteada=false; volteadas=[]; bloqueado=false; render(); },800);
                }
            }
        }
        function reiniciar(){ iniciar(); }
        iniciar();
    </script>
    </body>
    </html>
    '''

# ============ STYLENET ==========
@app.route('/juego_stylenet')
def juego_stylenet():
    return '''
    <!DOCTYPE html>
    <html>
    <head><title>StyleNet - Moda Sostenible</title>
    <style>
        body { text-align: center; background: linear-gradient(135deg, #1a1a2e, #16213e); color: white; padding: 20px; font-family: 'Segoe UI', Arial; }
        .container { max-width: 1000px; margin: 0 auto; background: rgba(0,0,0,0.6); border-radius: 30px; padding: 30px; }
        .avatar-mini { width: 60px; height: 60px; border-radius: 50%; overflow: hidden; margin: 0 auto 20px; }
        .avatar-mini img { width: 100%; height: 100%; object-fit: cover; }
        .prendas-grid { display: grid; grid-template-columns: repeat(2,1fr); gap: 30px; margin: 30px auto; max-width: 800px; }
        .prenda-card { background: rgba(255,255,255,0.1); border-radius: 20px; padding: 20px; text-align: center; border: 2px solid transparent; }
        .prenda-card.correcto { border-color: #2ecc71; background: rgba(46,204,113,0.2); }
        .prenda-img { width: 150px; height: 150px; object-fit: contain; margin: 10px auto; background: rgba(0,0,0,0.3); border-radius: 15px; padding: 10px; }
        .nombres-container { display: flex; flex-wrap: wrap; justify-content: center; gap: 15px; margin: 30px 0; }
        .nombre-item { background: linear-gradient(135deg, #d4a055, #8b5e2e); padding: 12px 25px; border-radius: 50px; cursor: grab; font-weight: bold; }
        .nombre-item:active { cursor: grabbing; }
        .mensaje { margin: 20px; font-size: 1.2em; background: rgba(0,0,0,0.3); border-radius: 15px; padding: 15px; }
        .btn { background: linear-gradient(135deg, #d4a055, #8b5e2e); padding: 12px 30px; border: none; border-radius: 50px; color: white; font-weight: bold; cursor: pointer; margin: 10px; }
        .btn-siguiente { background: #2ecc71; }
        .oculto { display: none; }
        .victoria { position: fixed; top: 50%; left: 50%; transform: translate(-50%,-50%); background: rgba(0,0,0,0.95); padding: 40px; border-radius: 30px; border: 3px solid #ffd700; z-index: 1000; display: none; }
    </style>
    </head>
    <body>
    <div class="container">
        <div class="avatar-mini"><img src="/static/assets/images/pangui-avatar.png" alt="Pangui"></div>
        <h1>👕 StyleNet: Aventura de la Moda 👗</h1>
        <p>¡Arrastra el nombre de la prenda hacia la imagen correcta!</p>
        <div class="puntaje" style="font-size:1.5em;margin:20px;">🏆 Puntaje: <span id="puntaje">0</span> / <span id="totalPuntos">8</span></div>
        <div class="ronda">Ronda <span id="rondaActual">1</span> de <span id="totalRondas">2</span></div>
        <div id="prendasGrid" class="prendas-grid"></div>
        <div id="nombresContainer" class="nombres-container"></div>
        <div id="mensaje" class="mensaje"></div>
        <button id="btnSiguiente" class="btn btn-siguiente oculto" onclick="siguienteRonda()">➡️ Siguiente ronda</button>
        <button class="btn" onclick="reiniciarJuego()">🔄 Reiniciar juego</button>
        <button class="btn" onclick="location.href='/zona_juegos'">← Volver</button>
    </div>
    <div id="victoria" class="victoria"><div style="font-size:4em;">🏆👕🏆</div><h1>¡FELICIDADES!</h1><p>Completaste todas las rondas.</p><button class="btn" onclick="cerrarVictoria()">Jugar de nuevo</button><button class="btn" onclick="location.href='/zona_juegos'">Volver</button></div>
    <script>
        function playSound(t){ const a=new Audio(`/static/assets/audio/${t}.mp3`); a.volume=0.3; a.play().catch(()=>{}); }
        function hablar(m){ const u=new SpeechSynthesisUtterance(m); u.lang='es-CL'; u.rate=0.85; u.pitch=1.2; window.speechSynthesis.cancel(); window.speechSynthesis.speak(u); }
        function mostrarConfeti(){
            const c=document.createElement('div'); c.style.cssText='position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none;z-index:9999;';
            for(let i=0;i<100;i++){ const p=document.createElement('div'); p.style.cssText=`position:absolute;left:${Math.random()*100}%;background:hsl(${Math.random()*360},100%,50%);width:${Math.random()*10+5}px;height:${Math.random()*10+5}px;animation:cf 3s ease-out forwards;`; c.appendChild(p); }
            document.body.appendChild(c); setTimeout(()=>c.remove(),3000);
        }
        const style=document.createElement('style'); style.textContent='@keyframes cf{0%{transform:translateY(-100px) rotate(0deg);opacity:1;}100%{transform:translateY(100vh) rotate(360deg);opacity:0;}}'; document.head.appendChild(style);
        const prendas = [
            { nombre:"Bufanda", imagen:"/static/assets/images/prendas/bufanda.png", dato:"¿Sabías que una bufanda de lana puede tardar hasta 5 años en biodegradarse?" },
            { nombre:"Calcetín", imagen:"/static/assets/images/prendas/calcetin.png", dato:"Los calcetines de algodón reciclado ahorran 2,700 litros de agua." },
            { nombre:"Camisa", imagen:"/static/assets/images/prendas/camisa.png", dato:"Una camisa de vestir puede tener hasta 30 botones. ¡Recíclalos!" },
            { nombre:"Chaqueta", imagen:"/static/assets/images/prendas/chaqueta.png", dato:"Las chaquetas de plumón tardan más de 30 años en degradarse." },
            { nombre:"Gorro", imagen:"/static/assets/images/prendas/gorro.png", dato:"Los gorros de lana se pueden reciclar para hacer mantas." },
            { nombre:"Guantes", imagen:"/static/assets/images/prendas/guantes.png", dato:"Cada año se pierden millones de guantes. ¡Ponles nombre!" },
            { nombre:"Pantalón", imagen:"/static/assets/images/prendas/pantalon.png", dato:"Un pantalón vaquero necesita 7,500 litros de agua para fabricarse." },
            { nombre:"Polera", imagen:"/static/assets/images/prendas/polera.png", dato:"Una polera de algodón puede tardar 6 meses en biodegradarse." },
            { nombre:"Vestido", imagen:"/static/assets/images/prendas/vestido.png", dato:"Los vestidos de poliéster tardan 200 años en descomponerse." },
            { nombre:"Zapato", imagen:"/static/assets/images/prendas/zapato.png", dato:"Los zapatos de cuero pueden durar 50 años en un vertedero." }
        ];
        let prendasJuego=[], nombresDisponibles=[], puntajeTotal=0, ronda=1, totalRondas=2, aciertosRonda=0, dragSource=null;
        function shuffle(arr){ for(let i=arr.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [arr[i],arr[j]]=[arr[j],arr[i]]; } return arr; }
        function iniciarRonda(){
            let inicio=(ronda-1)*4, fin=ronda*4;
            prendasJuego=prendas.slice(inicio,fin);
            nombresDisponibles=prendasJuego.map(p=>p.nombre); shuffle(nombresDisponibles);
            aciertosRonda=0; renderizar();
        }
        function renderizar(){
            const grid=document.getElementById('prendasGrid'); grid.innerHTML='';
            prendasJuego.forEach((prenda,idx)=>{
                const card=document.createElement('div'); card.className='prenda-card'; card.setAttribute('data-nombre',prenda.nombre);
                card.innerHTML=`<img class="prenda-img" src="${prenda.imagen}" alt="${prenda.nombre}" draggable="false" onerror="this.src='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 width=%22100%22 height=%22100%22%3E%3Crect width=%22100%22 height=%22100%22 fill=%22%23d4a055%22/%3E%3Ctext x=%2250%22 y=%2250%22 text-anchor=%22middle%22 dy=%22.3em%22 fill=%22white%22 font-size=%2230%22%3E${prenda.nombre.charAt(0)}%3C/text%3E%3C/svg%3E';"><p>${prenda.nombre}</p>`;
                card.addEventListener('dragover',e=>e.preventDefault());
                card.addEventListener('drop',e=>{
                    e.preventDefault();
                    const nombreArrastrado=dragSource;
                    if(!nombreArrastrado) return;
                    const nombrePrenda=card.getAttribute('data-nombre');
                    if(nombreArrastrado===nombrePrenda && !card.classList.contains('correcto')){
                        playSound('correcto');
                        hablar('¡Excelente! Conoces la moda sostenible');
                        card.classList.add('correcto'); aciertosRonda++; puntajeTotal++;
                        document.getElementById('puntaje').innerText=puntajeTotal;
                        const prendaAcertada=prendasJuego.find(p=>p.nombre===nombrePrenda);
                        document.getElementById('mensaje').innerHTML=`✅ ¡Correcto! ${prendaAcertada.dato}`;
                        const nombreDiv=document.querySelector(`.nombre-item[data-nombre="${nombreArrastrado}"]`);
                        if(nombreDiv) nombreDiv.remove();
                        if(aciertosRonda===prendasJuego.length){
                            document.getElementById('mensaje').innerHTML+='<br>🎉 ¡Ronda completada! Haz clic en "Siguiente ronda".';
                            document.getElementById('btnSiguiente').classList.remove('oculto');
                            if(ronda===totalRondas && puntajeTotal===prendas.length){
                                playSound('victoria');
                                hablar('¡Eres un experto en moda sostenible!');
                                mostrarConfeti();
                                document.getElementById('victoria').style.display='block';
                            }
                        }
                    } else if(card.classList.contains('correcto')) document.getElementById('mensaje').innerHTML='⚠️ Ya emparejaste esta prenda.';
                    else { playSound('incorrecto'); hablar('¡Casi! Sigue intentando'); document.getElementById('mensaje').innerHTML='❌ Incorrecto. ¡Sigue intentando!'; }
                    dragSource=null;
                });
                grid.appendChild(card);
            });
            const nombresContainer=document.getElementById('nombresContainer'); nombresContainer.innerHTML='';
            nombresDisponibles.forEach(nombre=>{
                const div=document.createElement('div'); div.className='nombre-item'; div.innerText=nombre; div.setAttribute('data-nombre',nombre); div.setAttribute('draggable','true');
                div.addEventListener('dragstart',e=>{ dragSource=nombre; e.dataTransfer.setData('text/plain',nombre); });
                nombresContainer.appendChild(div);
            });
        }
        function siguienteRonda(){
            if(ronda<totalRondas){ ronda++; document.getElementById('rondaActual').innerText=ronda; document.getElementById('btnSiguiente').classList.add('oculto'); document.getElementById('mensaje').innerHTML=''; iniciarRonda(); }
            else if(puntajeTotal===prendas.length) document.getElementById('victoria').style.display='block';
            else alert('Completa todos los aciertos de esta ronda primero.');
        }
        function reiniciarJuego(){ puntajeTotal=0; ronda=1; aciertosRonda=0; document.getElementById('puntaje').innerText='0'; document.getElementById('rondaActual').innerText='1'; document.getElementById('btnSiguiente').classList.add('oculto'); document.getElementById('mensaje').innerHTML=''; document.getElementById('victoria').style.display='none'; iniciarRonda(); }
        function cerrarVictoria(){ document.getElementById('victoria').style.display='none'; reiniciarJuego(); }
        iniciarRonda();
    </script>
    </body>
    </html>
    '''

# ============ MISIÓN VOLCÁN ==========
@app.route('/mision_volcan')
def mision_volcan():
    return '''
    <!DOCTYPE html>
    <html>
    <head><title>Misión Volcán - Aprende con Pangui</title>
    <style>
        body { font-family: 'Segoe UI', Arial; background: linear-gradient(135deg, #1a1a2e, #16213e); color: white; text-align: center; padding: 40px; }
        .container { max-width: 900px; margin: 0 auto; background: rgba(0,0,0,0.6); border-radius: 30px; padding: 30px; }
        .avatar-mini { width: 60px; height: 60px; border-radius: 50%; overflow: hidden; margin: 0 auto 20px; }
        .avatar-mini img { width: 100%; height: 100%; object-fit: cover; }
        .volcan { font-size: 8em; transition: all 0.3s; margin: 20px; filter: drop-shadow(0 0 10px rgba(0,0,0,0.5)); }
        .volcan-verde { text-shadow: 0 0 20px #2ecc71; }
        .volcan-amarillo { text-shadow: 0 0 20px #f1c40f; }
        .volcan-naranja { text-shadow: 0 0 20px #e67e22; }
        .volcan-rojo { text-shadow: 0 0 20px #e74c3c; animation: palpitar 0.5s infinite alternate; }
        @keyframes palpitar { from { transform: scale(1); } to { transform: scale(1.1); } }
        .info-nivel { background: rgba(0,0,0,0.5); border-radius: 15px; padding: 15px; margin: 20px 0; font-size: 1.1em; }
        .niveles { display: flex; justify-content: center; gap: 15px; flex-wrap: wrap; margin: 30px 0; }
        .nivel { background: rgba(255,255,255,0.1); border-radius: 15px; padding: 15px; width: 120px; cursor: pointer; transition: 0.3s; border: 2px solid transparent; }
        .nivel:hover { transform: scale(1.05); background: rgba(255,255,255,0.2); }
        .nivel.seleccionado { border-color: #ffd700; background: rgba(255,215,0,0.3); }
        .verde-bg { background-color: #2ecc71; }
        .amarillo-bg { background-color: #f1c40f; color: #333; }
        .naranja-bg { background-color: #e67e22; }
        .rojo-bg { background-color: #e74c3c; }
        .pregunta { background: rgba(255,255,255,0.1); border-radius: 20px; padding: 20px; margin: 20px 0; }
        .opciones { display: flex; justify-content: center; gap: 15px; flex-wrap: wrap; margin: 20px 0; }
        .opcion { background: linear-gradient(135deg, #d4a055, #8b5e2e); padding: 12px 25px; border-radius: 50px; cursor: pointer; font-weight: bold; }
        .opcion:hover { transform: scale(1.05); }
        .opcion.correcta { background: #2ecc71; }
        .opcion.incorrecta { background: #e74c3c; text-decoration: line-through; }
        .puntaje { font-size: 1.5em; margin: 20px; background: rgba(0,0,0,0.3); display: inline-block; padding: 10px 25px; border-radius: 50px; }
        .btn { background: linear-gradient(135deg, #d4a055, #8b5e2e); padding: 12px 30px; border: none; border-radius: 50px; color: white; font-weight: bold; cursor: pointer; margin: 10px; }
        .mensaje-final { margin-top: 20px; font-size: 1.2em; padding: 15px; border-radius: 15px; background: rgba(46,204,113,0.3); }
        .oculto { display: none; }
    </style>
    </head>
    <body>
    <div class="container">
        <div class="avatar-mini"><img src="/static/assets/images/pangui-avatar.png" alt="Pangui"></div>
        <h1>🌋 Misión Volcán con Pangui 🌋</h1>
        <p>¡Aprende los niveles de alerta volcánica y protege a tu familia!</p>
        <div class="volcan" id="volcan">🌋</div>
        <div class="info-nivel" id="infoNivel">🔍 Haz clic en cada nivel para conocerlo. Luego responde las preguntas.</div>
        <div class="niveles">
            <div class="nivel" data-nivel="verde" onclick="mostrarNivel('verde')"><div class="verde-bg" style="padding:10px; border-radius:10px;">🟢</div><strong>VERDE</strong><br>Calma</div>
            <div class="nivel" data-nivel="amarillo" onclick="mostrarNivel('amarillo')"><div class="amarillo-bg" style="padding:10px; border-radius:10px;">🟡</div><strong>AMARILLO</strong><br>Actividad moderada</div>
            <div class="nivel" data-nivel="naranja" onclick="mostrarNivel('naranja')"><div class="naranja-bg" style="padding:10px; border-radius:10px;">🟠</div><strong>NARANJA</strong><br>Posible erupción</div>
            <div class="nivel" data-nivel="rojo" onclick="mostrarNivel('rojo')"><div class="rojo-bg" style="padding:10px; border-radius:10px;">🔴</div><strong>ROJO</strong><br>Erupción en curso</div>
        </div>
        <div class="puntaje">🏆 Puntaje: <span id="puntaje">0</span> / <span id="totalPreguntas">40</span></div>
        <div id="preguntaContainer" class="pregunta"><h3 id="preguntaTexto">Cargando pregunta...</h3><div id="opciones" class="opciones"></div></div>
        <div id="mensajeFinal" class="mensaje-final oculto"></div>
        <button class="btn" onclick="reiniciarJuego()">🔄 Reiniciar juego</button>
        <button class="btn" onclick="location.href='/zona_juegos'">← Volver a juegos</button>
    </div>
    <script>
        function playSound(t){ const a=new Audio(`/static/assets/audio/${t}.mp3`); a.volume=0.3; a.play().catch(()=>{}); }
        function hablar(m){ const u=new SpeechSynthesisUtterance(m); u.lang='es-CL'; u.rate=0.85; u.pitch=1.2; window.speechSynthesis.cancel(); window.speechSynthesis.speak(u); }
        function mostrarConfeti(){
            const c=document.createElement('div'); c.style.cssText='position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none;z-index:9999;';
            for(let i=0;i<100;i++){ const p=document.createElement('div'); p.style.cssText=`position:absolute;left:${Math.random()*100}%;background:hsl(${Math.random()*360},100%,50%);width:${Math.random()*10+5}px;height:${Math.random()*10+5}px;animation:cf 3s ease-out forwards;`; c.appendChild(p); }
            document.body.appendChild(c); setTimeout(()=>c.remove(),3000);
        }
        const style=document.createElement('style'); style.textContent='@keyframes cf{0%{transform:translateY(-100px) rotate(0deg);opacity:1;}100%{transform:translateY(100vh) rotate(360deg);opacity:0;}}'; document.head.appendChild(style);
        const nivelesInfo = {
            verde: { descripcion: "🟢 NIVEL VERDE: Volcán en calma. No hay peligro." },
            amarillo: { descripcion: "🟡 NIVEL AMARILLO: Actividad moderada. ¡Hay que estar atentos!" },
            naranja: { descripcion: "🟠 NIVEL NARANJA: Posible erupción. Se preparan evacuaciones." },
            rojo: { descripcion: "🔴 NIVEL ROJO: Erupción en curso. ¡Protege tu vida!" }
        };
        const preguntas = [
            { texto: "¿Qué nivel significa que el volcán está en calma?", nivel: "verde", opciones: ["Verde","Amarillo","Naranja","Rojo"] },
            { texto: "¿Qué nivel indica actividad moderada con pequeñas explosiones?", nivel: "amarillo", opciones: ["Verde","Amarillo","Naranja","Rojo"] },
            { texto: "¿Qué nivel significa 'posible erupción' y se preparan evacuaciones?", nivel: "naranja", opciones: ["Verde","Amarillo","Naranja","Rojo"] },
            { texto: "¿Qué nivel indica erupción en curso y evacuación obligatoria?", nivel: "rojo", opciones: ["Verde","Amarillo","Naranja","Rojo"] }
        ];
        let preguntaActual=0, puntaje=0, juegoTerminado=false;
        function mostrarNivel(nivel){
            document.getElementById('infoNivel').innerHTML=`📖 ${nivelesInfo[nivel].descripcion}`;
            const volcan=document.getElementById('volcan');
            volcan.className='volcan';
            if(nivel==='verde') volcan.classList.add('volcan-verde');
            else if(nivel==='amarillo') volcan.classList.add('volcan-amarillo');
            else if(nivel==='naranja') volcan.classList.add('volcan-naranja');
            else if(nivel==='rojo') volcan.classList.add('volcan-rojo');
            document.querySelectorAll('.nivel').forEach(el=>el.classList.remove('seleccionado'));
            document.querySelector(`.nivel[data-nivel="${nivel}"]`).classList.add('seleccionado');
        }
        function cargarPregunta(){
            if(preguntaActual>=preguntas.length){ finalizarJuego(); return; }
            const p=preguntas[preguntaActual];
            document.getElementById('preguntaTexto').innerText=p.texto;
            const opcionesDiv=document.getElementById('opciones'); opcionesDiv.innerHTML='';
            p.opciones.forEach(opcion=>{
                const btn=document.createElement('div'); btn.className='opcion'; btn.innerText=opcion;
                btn.onclick=()=>responder(opcion,p.nivel);
                opcionesDiv.appendChild(btn);
            });
        }
        function responder(opcionElegida, nivelCorrecto){
            if(juegoTerminado) return;
            let nivelElegido='';
            if(opcionElegida==='Verde') nivelElegido='verde';
            else if(opcionElegida==='Amarillo') nivelElegido='amarillo';
            else if(opcionElegida==='Naranja') nivelElegido='naranja';
            else if(opcionElegida==='Rojo') nivelElegido='rojo';
            const esCorrecto=(nivelElegido===nivelCorrecto);
            const botones=document.querySelectorAll('.opcion');
            botones.forEach(btn=>btn.style.pointerEvents='none');
            if(esCorrecto){
                puntaje+=10; document.getElementById('puntaje').innerText=puntaje;
                playSound('correcto');
                hablar('¡Correcto! Muy bien');
                botones.forEach(btn=>{ if(btn.innerText===opcionElegida) btn.classList.add('correcta'); });
                const mensajeDiv=document.getElementById('mensajeFinal');
                mensajeDiv.classList.remove('oculto');
                mensajeDiv.innerHTML=`✅ ¡Correcto! +10 puntos. ${nivelesInfo[nivelCorrecto].descripcion}`;
                mensajeDiv.style.background='rgba(46,204,113,0.3)';
            } else {
                playSound('incorrecto');
                hablar('¡Casi! Sigue aprendiendo');
                botones.forEach(btn=>{
                    if(btn.innerText===opcionElegida) btn.classList.add('incorrecta');
                    if(btn.innerText===(nivelCorrecto==='verde'?'Verde':nivelCorrecto==='amarillo'?'Amarillo':nivelCorrecto==='naranja'?'Naranja':'Rojo'))
                        btn.classList.add('correcta');
                });
                const mensajeDiv=document.getElementById('mensajeFinal');
                mensajeDiv.classList.remove('oculto');
                mensajeDiv.innerHTML=`❌ Incorrecto. La respuesta correcta es ${(nivelCorrecto==='verde'?'Verde':nivelCorrecto==='amarillo'?'Amarillo':nivelCorrecto==='naranja'?'Naranja':'Rojo')}. ${nivelesInfo[nivelCorrecto].descripcion}`;
                mensajeDiv.style.background='rgba(231,76,60,0.3)';
            }
            preguntaActual++;
            setTimeout(()=>{
                if(preguntaActual<preguntas.length){ cargarPregunta(); document.getElementById('mensajeFinal').classList.add('oculto'); }
                else finalizarJuego();
            },3000);
        }
        function finalizarJuego(){
            juegoTerminado=true;
            const mensajeDiv=document.getElementById('mensajeFinal');
            mensajeDiv.classList.remove('oculto');
            if(puntaje===40){
                playSound('victoria');
                hablar('¡Eres un guardián volcánico! Felicidades');
                mostrarConfeti();
                mensajeDiv.innerHTML='🎉 ¡FELICIDADES! Has completado la Misión Volcán con puntaje perfecto. 🌋🏆';
                mensajeDiv.style.background='rgba(255,215,0,0.3)';
            } else {
                mensajeDiv.innerHTML=`📋 Misión completada. Puntaje final: ${puntaje}/40. ¡Vuelve a intentarlo!`;
                mensajeDiv.style.background='rgba(255,255,255,0.2)';
            }
            document.getElementById('opciones').innerHTML='<p>Juego terminado. Reinicia para jugar de nuevo.</p>';
        }
        function reiniciarJuego(){
            preguntaActual=0; puntaje=0; juegoTerminado=false;
            document.getElementById('puntaje').innerText='0';
            document.getElementById('mensajeFinal').classList.add('oculto');
            cargarPregunta();
            const volcan=document.getElementById('volcan'); volcan.className='volcan';
            document.getElementById('infoNivel').innerHTML='🔍 Haz clic en cada nivel para conocerlo.';
            document.querySelectorAll('.nivel').forEach(el=>el.classList.remove('seleccionado'));
            mostrarNivel('verde');
        }
        cargarPregunta();
        mostrarNivel('verde');
    </script>
    </body>
    </html>
    '''

# ============ LABORATORIO ==========
@app.route('/laboratorio')
def laboratorio():
    return '''
    <!DOCTYPE html>
    <html>
    <head><title>Laboratorio de Ciencias - Pangui World</title>
    <style>
        body { font-family: 'Segoe UI', Arial; background: linear-gradient(135deg, #1a1a2e, #16213e); color: white; padding: 40px; }
        .container { max-width: 1000px; margin: 0 auto; }
        .avatar { text-align: center; margin-bottom: 40px; }
        .avatar-img { width: 100px; height: 100px; border-radius: 50%; overflow: hidden; display: inline-block; margin-bottom: 20px; }
        .avatar-img img { width: 100%; height: 100%; object-fit: cover; }
        .experimentos { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 25px; }
        .experimento { background: rgba(255,255,255,0.1); border-radius: 20px; padding: 20px; transition: 0.3s; cursor: pointer; }
        .experimento:hover { transform: scale(1.02); background: rgba(255,255,255,0.2); }
        .btn { background: linear-gradient(135deg, #d4a055, #8b5e2e); padding: 8px 15px; border: none; border-radius: 10px; color: white; cursor: pointer; margin-top: 10px; }
        .detalle { display: none; margin-top: 15px; padding: 15px; background: rgba(0,0,0,0.5); border-radius: 15px; text-align: left; font-size: 0.9em; }
    </style>
    </head>
    <body>
    <div class="container">
        <div class="avatar"><div class="avatar-img"><img src="/static/assets/images/pangui-avatar.png" alt="Pangui"></div><h1>🔬 Laboratorio de Ciencias 🔬</h1><p>¡Experimenta y descubre cómo funciona el mundo!</p></div>
        <div class="experimentos">
            <div class="experimento" onclick="toggleDetalle('volcan')">
                <h3>🧪 Volcán de vinagre y bicarbonato 🌋</h3>
                <p>Simula una erupción volcánica con una reacción química.</p>
                <div id="detalleVolcan" class="detalle"><p><strong>Materiales:</strong> Botella pequeña, 2 cucharaditas de bicarbonato, 1/4 vaso de vinagre, bandeja, colorante.<br><strong>Procedimiento:</strong> Llena la botella con agua hasta la mitad, añade bicarbonato y colorante. Decora la botella como un volcán. Vierte el vinagre y observa la erupción de espuma (CO₂).<br><strong>¿Qué ocurre?</strong> El vinagre (ácido) reacciona con el bicarbonato (base) produciendo dióxido de carbono.</p></div>
            </div>
            <div class="experimento" onclick="toggleDetalle('tornado')">
                <h3>💨 Tornado con dos botellas 🌪️</h3>
                <p>Crea un espectacular tornado de agua.</p>
                <div id="detalleTornado" class="detalle"><p><strong>Materiales:</strong> Dos botellas grandes, cinta adhesiva, agua, barrena.<br><strong>Procedimiento:</strong> Haz un agujero en los tapones. Llena una botella con agua, enróscala boca abajo sobre la vacía y une con cinta. Invierte y gira para crear el tornado.<br><strong>¿Qué ocurre?</strong> Al girar, se forma un vórtice que permite que el agua caiga rápido y el aire suba por el centro.</p></div>
            </div>
            <div class="experimento" onclick="toggleDetalle('apio')">
                <h3>🌿 Transporte de savia bruta (apio y colorante)</h3>
                <p>Observa cómo sube el agua por los tallos.</p>
                <div id="detalleApio" class="detalle"><p><strong>Materiales:</strong> Tallo de apio con hojas, colorante alimentario, vaso.<br><strong>Procedimiento:</strong> Coloca el apio en agua con colorante. Espera unas horas. Corta el tallo y observa los puntos de color.<br><strong>¿Qué ocurre?</strong> El agua sube por los vasos del xilema debido a la capilaridad y la transpiración.</p></div>
            </div>
            <div class="experimento" onclick="toggleDetalle('piruletas')">
                <h3>🍭 Piruletas de azúcar cristalizada</h3>
                <p>Prepara dulces cristales comestibles.</p>
                <div id="detallePiruletas" class="detalle"><p><strong>Materiales:</strong> Agua, azúcar (3-4 veces el volumen), palitos de helado, pinzas, vasos.<br><strong>Procedimiento:</strong> Calienta el agua y disuelve el azúcar hasta saturar. Baña los palitos en almíbar y sécalos. Vierte la mezcla en vasos, añade colorante y coloca los palitos. Espera 1-2 semanas.<br><strong>¿Qué ocurre?</strong> Al enfriarse, la disolución sobresaturada cristaliza el azúcar sobre los palitos.</p></div>
            </div>
            <div class="experimento" onclick="toggleDetalle('puma')">
                <h3>🐾 Huellas del Puma</h3>
                <p>¿Sabías que los pumas no dejan marcas de uñas?</p>
                <div id="detallePuma" class="detalle"><p>Los pumas tienen garras retráctiles que guardan en fundas de piel al caminar, protegiéndolas y manteniéndolas afiladas. Además, tienen almohadillas suaves y silenciosas, y a menudo pisan con la pata trasera sobre la huella delantera, difuminando su rastro.</p></div>
            </div>
        </div>
        <div style="text-align:center; margin-top:40px"><button class="btn" onclick="location.href='/'">← Volver</button></div>
    </div>
    <script>
        function toggleDetalle(id) { const d=document.getElementById('detalle'+id.charAt(0).toUpperCase()+id.slice(1)); d.style.display=(d.style.display==='none'||d.style.display==='')?'block':'none'; }
    </script>
    </body>
    </html>
    '''

# ============ LOGROS ==========
@app.route('/logros')
def logros():
    return '''
    <!DOCTYPE html>
    <html>
    <head><title>Mis Logros - Pangui World</title>
    <style>
        body { font-family: 'Segoe UI', Arial; background: linear-gradient(135deg, #1a1a2e, #16213e); color: white; padding: 40px; text-align: center; }
        .container { max-width: 800px; margin: 0 auto; }
        .avatar-img { width: 100px; height: 100px; border-radius: 50%; overflow: hidden; margin: 0 auto 20px; }
        .avatar-img img { width: 100%; height: 100%; object-fit: cover; }
        .logro { background: rgba(255,255,255,0.1); border-radius: 20px; padding: 20px; margin: 15px; display: inline-block; width: 200px; cursor: pointer; transition: 0.3s; }
        .logro:hover { transform: scale(1.05); }
        .logro.completado { background: linear-gradient(135deg, #ffd700, #ff8c00); color: #333; }
        .btn { background: linear-gradient(135deg, #d4a055, #8b5e2e); padding: 10px 20px; border: none; border-radius: 10px; color: white; cursor: pointer; margin: 5px; }
        .puntos { font-size: 1.2em; margin: 20px; }
        .certificado { margin-top: 30px; padding: 20px; background: rgba(255,215,0,0.2); border-radius: 20px; border: 2px solid #ffd700; }
        .btn-certificado { background: #ffd700; color: #333; font-weight: bold; }
    </style>
    </head>
    <body>
    <div class="container">
        <div class="avatar-img"><img src="/static/assets/images/pangui-avatar.png" alt="Pangui"></div>
        <h1>🏆 Mis Logros con Pangui 🏆</h1>
        <div class="puntos">🏅 Puntos totales: <span id="puntosTotales">0</span></div>
        <div class="logro" id="logro1" onclick="completarLogro(1,'cuento1_leido')"><h3>📚 Lector Explorador</h3><p>Lee un cuento</p><small>+10 pts</small></div>
        <div class="logro" id="logro2" onclick="completarLogro(2,'logro2')"><h3>🧠 Maestro Memoria</h3><p>Completa el juego de memoria</p><small>+20 pts</small></div>
        <div class="logro" id="logro3" onclick="completarLogro(3,'logro3')"><h3>🌋 Experto en Volcanes</h3><p>Completa Misión Volcán</p><small>+20 pts</small></div>
        <div class="logro" id="logro4" onclick="completarLogroEspecial()"><h3>🐾 Amigo de Pangui</h3><p>Completa todos los logros</p><small>+50 pts</small></div>
        <div class="certificado" id="certificadoSeccion" style="display:none;"><h2>🎓 ¡FELICIDADES!</h2><h3>Has obtenido el título de</h3><h1 style="color:#ffd700;">"EXPLORADOR DE PANGUI WORLD"</h1><button class="btn btn-certificado" onclick="descargarCertificado()">📜 DESCARGAR CERTIFICADO</button></div>
        <div><button class="btn" onclick="location.href='/'">← Volver</button><button class="btn" onclick="reiniciarLogros()">🔄 Reiniciar logros</button></div>
    </div>
    <script>
        function actualizarPuntos(){
            let p=0;
            if(localStorage.getItem('cuento1_leido')==='true') p+=10;
            if(localStorage.getItem('logro2')==='completado') p+=20;
            if(localStorage.getItem('logro3')==='completado') p+=20;
            if(localStorage.getItem('logro_especial')==='completado') p+=50;
            document.getElementById('puntosTotales').innerText=p;
            if(localStorage.getItem('logro_especial')==='completado') document.getElementById('certificadoSeccion').style.display='block';
        }
        function completarLogro(id,key){
            const el=document.getElementById(`logro${id}`);
            if(!el.classList.contains('completado')){
                localStorage.setItem(key, id===1?'true':'completado');
                el.classList.add('completado');
                alert(`🎉 Logro desbloqueado! +${id===1?10:20} puntos`);
                actualizarPuntos();
            }
        }
        function completarLogroEspecial(){
            const logro=document.getElementById('logro4');
            const c1=localStorage.getItem('cuento1_leido')==='true';
            const c2=localStorage.getItem('logro2')==='completado';
            const c3=localStorage.getItem('logro3')==='completado';
            if(c1&&c2&&c3&&!logro.classList.contains('completado')){
                localStorage.setItem('logro_especial','completado');
                logro.classList.add('completado');
                alert('🎉 ¡INCREÍBLE! Has completado todos los desafíos. ¡Eres un verdadero Amigo de Pangui! +50 pts');
                actualizarPuntos();
            } else if(logro.classList.contains('completado')) alert('Ya tienes este logro');
            else alert('⚠️ Completa primero los otros 3 logros.');
        }
        function descargarCertificado(){
            const nombre=prompt("Escribe tu nombre para el certificado:","Explorador");
            if(nombre){
                const html=`<!DOCTYPE html><html><head><title>Certificado Pangui</title><style>body{font-family:Georgia;background:#f5f0e1;display:flex;justify-content:center;align-items:center;height:100vh;}.certificado{width:800px;height:600px;background:white;border:20px solid #d4a055;border-radius:20px;padding:40px;text-align:center;}.nombre{font-size:2.5em;color:#8b5e2e;margin:30px;border-bottom:2px solid #d4a055;display:inline-block;}</style></head><body><div class="certificado"><h1>🏆 PANGUI WORLD</h1><h2>Certificado de Explorador</h2><div class="nombre">${nombre}</div><p>Por completar todos los desafíos educativos,</p><p>demostrando curiosidad, dedicación y amor por la naturaleza,</p><p><strong>¡Te conviertes oficialmente en un Amigo de Pangui!</strong></p><p>Fecha: ${new Date().toLocaleDateString('es-CL')}</p><div>🐾 Pangui el Puma</div></div></body></html>`;
                const blob=new Blob([html],{type:'text/html'});
                const link=document.createElement('a');
                link.href=URL.createObjectURL(blob);
                link.download=`certificado_${nombre}.html`;
                link.click();
            }
        }
        function reiniciarLogros(){ if(confirm('¿Borrar todo el progreso?')){ localStorage.clear(); location.reload(); } }
        if(localStorage.getItem('cuento1_leido')==='true') document.getElementById('logro1').classList.add('completado');
        if(localStorage.getItem('logro2')==='completado') document.getElementById('logro2').classList.add('completado');
        if(localStorage.getItem('logro3')==='completado') document.getElementById('logro3').classList.add('completado');
        if(localStorage.getItem('logro_especial')==='completado') document.getElementById('logro4').classList.add('completado');
        actualizarPuntos();
    </script>
    </body>
    </html>
    '''

# ============ CHILE ASOMBROSO ==========
@app.route('/chile_asombroso')
def chile_asombroso():
    return '''
    <!DOCTYPE html>
    <html>
    <head><title>Chile Asombroso - Pangui World</title>
    <style>
        body { font-family: 'Segoe UI', Arial; background: linear-gradient(135deg, #1a1a2e, #16213e); color: white; padding: 40px; }
        .container { max-width: 1000px; margin: 0 auto; }
        .avatar { text-align: center; margin-bottom: 40px; }
        .avatar-img { width: 100px; height: 100px; border-radius: 50%; overflow: hidden; display: inline-block; margin-bottom: 20px; }
        .avatar-img img { width: 100%; height: 100%; object-fit: cover; }
        .tabs { display: flex; justify-content: center; gap: 10px; margin-bottom: 30px; flex-wrap: wrap; }
        .tab-btn { background: rgba(255,255,255,0.2); padding: 10px 25px; border-radius: 30px; cursor: pointer; transition: 0.3s; border: none; color: white; font-size: 1em; }
        .tab-btn.activo { background: linear-gradient(135deg, #d4a055, #8b5e2e); }
        .tab-contenido { display: none; }
        .tab-contenido.activo { display: block; }
        .cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px; margin-top: 20px; }
        .card-chile { background: rgba(255,255,255,0.1); border-radius: 20px; padding: 20px; text-align: center; transition: 0.3s; }
        .card-chile:hover { transform: scale(1.03); background: rgba(255,255,255,0.2); }
        .card-chile .numero { font-size: 2.5em; font-weight: bold; color: #ffd700; }
        .btn { background: linear-gradient(135deg, #d4a055, #8b5e2e); padding: 10px 20px; border: none; border-radius: 10px; color: white; cursor: pointer; margin: 5px; }
    </style>
    </head>
    <body>
    <div class="container">
        <div class="avatar"><div class="avatar-img"><img src="/static/assets/images/pangui-avatar.png" alt="Pangui"></div><h1>🇨🇱 Chile Asombroso 🇨🇱</h1><p>¡Descubre los récords, volcanes y animales de nuestro hermoso país!</p></div>
        
        <div class="tabs">
            <button class="tab-btn activo" onclick="cambiarTab('records')">🏆 Récords de Chile</button>
            <button class="tab-btn" onclick="cambiarTab('volcanes')">🌋 Volcanes</button>
            <button class="tab-btn" onclick="cambiarTab('animales')">🦊 Animales en Peligro</button>
        </div>
        
        <div id="tab-records" class="tab-contenido activo">
            <div class="cards">
                <div class="card-chile"><div class="numero">4,270 km</div><p>🇨🇱 Chile es el <strong>país más largo del mundo</strong></p></div>
                <div class="card-chile"><div class="numero">6,893 m</div><p>🏔️ El <strong>Ojos del Salado</strong> es el volcán más alto del mundo</p></div>
                <div class="card-chile"><div class="numero">92</div><p>🌋 Volcanes activos en Chile</p></div>
                <div class="card-chile"><div class="numero">8,065 m</div><p>🌊 La <strong>Fosa de Atacama</strong> es la más profunda del Pacífico</p></div>
                <div class="card-chile"><div class="numero">3,200 km</div><p>🏜️ El <strong>Desierto de Atacama</strong> es el más árido del mundo</p></div>
            </div>
        </div>
        
        <div id="tab-volcanes" class="tab-contenido">
            <div class="cards">
                <div class="card-chile"><div class="numero">🌋 Tupungatito</div><p>Altitud: 5,600 m<br>Región Metropolitana</p></div>
                <div class="card-chile"><div class="numero">🌋 San José</div><p>Altitud: 5,856 m<br>Región Metropolitana</p></div>
                <div class="card-chile"><div class="numero">🌋 Maipo</div><p>Altitud: 5,264 m<br>Región Metropolitana</p></div>
                <div class="card-chile"><div class="numero">🌋 Villarrica</div><p>Altitud: 2,847 m<br>Región de La Araucanía</p></div>
                <div class="card-chile"><div class="numero">🌋 Llaima</div><p>Altitud: 3,125 m<br>Región de La Araucanía</p></div>
                <div class="card-chile"><div class="numero">🌋 Calbuco</div><p>Altitud: 2,015 m<br>Región de Los Lagos</p></div>
            </div>
        </div>
        
        <div id="tab-animales" class="tab-contenido">
            <div class="cards">
                <div class="card-chile"><div class="numero">🦌 Huemul</div><p>En peligro crítico<br>Es nuestro animal nacional</p></div>
                <div class="card-chile"><div class="numero">🦊 Zorro de Darwin</div><p>En peligro de extinción<br>Solo vive en Chiloé</p></div>
                <div class="card-chile"><div class="numero">🐧 Pingüino de Humboldt</div><p>Vulnerable<br>Cambio climático los afecta</p></div>
                <div class="card-chile"><div class="numero">🐆 Puma</div><p>Casi amenazado<br>Vive desde la cordillera hasta la Patagonia</p></div>
                <div class="card-chile"><div class="numero">🐸 Ranita de Darwin</div><p>En peligro crítico<br>Vive en bosques del sur</p></div>
            </div>
            <div style="text-align:center; margin-top:20px;"><p><strong>🌸 ¿Cómo podemos ayudar?</strong> Reciclando, cuidando los bosques y respetando su hábitat.</p></div>
        </div>
        
        <div style="text-align:center; margin-top:40px"><button class="btn" onclick="location.href='/'">← Volver al inicio</button></div>
    </div>
    <script>
        function cambiarTab(tabId) {
            document.querySelectorAll('.tab-contenido').forEach(tab => tab.classList.remove('activo'));
            document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('activo'));
            document.getElementById(`tab-${tabId}`).classList.add('activo');
            event.target.classList.add('activo');
        }
    </script>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)