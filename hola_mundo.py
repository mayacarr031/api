from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/api/saludo", response_class=HTMLResponse)
def obtener_saludo():
    html_content = """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>API - Acceso Seguro</title>
        <style>
            * {
                box-sizing: border-box;
                transition: all 0.3s ease;
            }
            body {
                font-family: '-apple-system', BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                background-color: #0b0f19;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
            }
            /* Tarjeta moderna con efecto cristal */
            .card-moderna {
                background: rgba(255, 255, 255, 0.03);
                border: 1px solid rgba(255, 255, 255, 0.08);
                backdrop-filter: blur(16px);
                -webkit-backdrop-filter: blur(16px);
                padding: 40px;
                border-radius: 24px;
                box-shadow: 0 20px 40px rgba(0, 0, 0, 0.4);
                width: 100%;
                max-width: 360px;
                text-align: center;
            }
            h2 {
                color: #ffffff;
                font-size: 24px;
                font-weight: 500;
                margin: 0 0 25px 0;
                letter-spacing: -0.5px;
            }
            /* Inputs elegantes y minimalistas */
            .grupo-input {
                margin-bottom: 20px;
                text-align: left;
            }
            label {
                color: #8a99ad;
                font-size: 12px;
                display: block;
                margin-bottom: 6px;
                text-transform: uppercase;
                letter-spacing: 1px;
            }
            input {
                width: 100%;
                padding: 12px 16px;
                background: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 10px;
                color: white;
                font-size: 15px;
                outline: none;
            }
            input:focus {
                border-color: #a5b4fc;
                background: rgba(255, 255, 255, 0.08);
                box-shadow: 0 0 0 3px rgba(165, 180, 252, 0.1);
            }
            /* Botón premium */
            button {
                width: 100%;
                padding: 14px;
                background: linear-gradient(135deg, #6366f1 0%, #4f46e5 100%);
                border: none;
                border-radius: 10px;
                color: white;
                font-size: 15px;
                font-weight: 600;
                cursor: pointer;
                margin-top: 10px;
                box-shadow: 0 4px 12px rgba(79, 70, 229, 0.3);
            }
            button:hover {
                transform: translateY(-1px);
                box-shadow: 0 6px 16px rgba(79, 70, 229, 0.4);
            }
            /* Mensaje de error sutil */
            .error-msg {
                color: #f87171;
                font-size: 14px;
                margin-top: 15px;
                display: none;
            }
            /* Pantalla del Hola Mundo (oculta al inicio) */
            .contenido-api {
                display: none;
            }
            .contenido-api h1 {
                color: #ffffff;
                font-size: 42px;
                font-weight: 600;
                letter-spacing: -1px;
                margin: 0;
                background: linear-gradient(135deg, #ffffff 0%, #a5b4fc 100%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }
        </style>
    </head>
    <body>

        <div class="card-moderna" id="loginCard">
            <div id="formularioLogin">
                <h2>Iniciar Sesión</h2>
                <div class="grupo-input">
                    <label>Usuario</label>
                    <input type="text" id="usuario" placeholder="admin">
                </div>
                <div class="grupo-input">
                    <label>Contraseña</label>
                    <input type="password" id="password" placeholder="••••••••">
                </div>
                <button onclick="validarAcceso()">Ingresar</button>
                <div class="error-msg" id="error">Credenciales incorrectas erróneas 🔒</div>
            </div>

            <div class="contenido-api" id="holaMundoContainer">
                <h1>¡Hola Mundo!</h1>
            </div>
        </div>

        <script>
            function validarAcceso() {
                const userIn = document.getElementById('usuario').value;
                const passIn = document.getElementById('password').value;
                const errorDiv = document.getElementById('error');
                
                // Credenciales de prueba
                if (userIn === 'admin' && passIn === '1234') {
                    // Transición oculta el login y muestra el Hola Mundo
                    document.getElementById('formularioLogin').style.display = 'none';
                    
                    const holaMundo = document.getElementById('holaMundoContainer');
                    holaMundo.style.display = 'block';
                    
                    // Ajustamos un poco el tamaño de la tarjeta para el Hola Mundo
                    document.getElementById('loginCard').style.maxWidth = '500px';
                    document.getElementById('loginCard').style.padding = '50px 70px';
                } else {
                    errorDiv.style.display = 'block';
                    // Pequeño efecto de vibración visual al fallar
                    document.getElementById('loginCard').style.transform = 'scale(0.98)';
                    setTimeout(() => {
                        document.getElementById('loginCard').style.transform = 'scale(1)';
                    }, 100);
                }
            }
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content, status_code=200)