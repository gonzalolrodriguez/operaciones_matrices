# ============================================================
# SERVIDOR Python - Suma y Multiplicación de Matrices
# Para ejecutar: python server.py
# Luego abrir en el navegador: http://localhost:3000
# No requiere librerías externas (solo módulos estándar de Python)
# ============================================================

import http.server   # Para crear el servidor HTTP
import json          # Para leer y enviar JSON
import os            # Para rutas de archivos

PUERTO = 3000

# ============================================================
# ALGORITMOS
# ============================================================

def sumar_matrices(A, B):
    """Suma elemento a elemento dos matrices del mismo tamaño."""
    filas    = len(A)
    columnas = len(A[0])
    resultado = []

    for i in range(filas):
        fila = []
        for j in range(columnas):
            fila.append(A[i][j] + B[i][j])
        resultado.append(fila)

    return resultado


def multiplicar_matrices(A, B):
    """
    Multiplica dos matrices.
    A es de tamaño m×n, B es de tamaño n×p.
    El resultado es de tamaño m×p.
    """
    m = len(A)           # filas de A
    n = len(A[0])        # columnas de A = filas de B
    p = len(B[0])        # columnas de B

    # Crear matriz resultado llena de ceros
    resultado = []
    for i in range(m):
        fila = [0] * p
        resultado.append(fila)

    # Calcular: resultado[i][j] = suma de A[i][k] * B[k][j]
    for i in range(m):
        for j in range(p):
            suma = 0
            for k in range(n):
                suma = suma + A[i][k] * B[k][j]
            resultado[i][j] = suma

    return resultado


# ============================================================
# MANEJADOR de peticiones HTTP
# ============================================================

class ManejadorHTTP(http.server.BaseHTTPRequestHandler):

    # Silenciar los logs del servidor en consola (opcional, podés comentar esto para ver logs)
    def log_message(self, format, *args):
        pass

    # ---------- GET: servir el HTML ----------
    def do_GET(self):
        if self.path == '/':
            # Leer el archivo index.html de la misma carpeta
            ruta_html = os.path.join(os.path.dirname(__file__), 'index.html')
            with open(ruta_html, 'rb') as archivo:
                contenido = archivo.read()

            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(contenido)

        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b'No encontrado')

    # ---------- POST /calcular: recibir matrices y operar ----------
    def do_POST(self):
        if self.path == '/calcular':
            try:
                # Leer el cuerpo de la petición
                longitud = int(self.headers['Content-Length'])
                cuerpo = self.rfile.read(longitud)
                datos = json.loads(cuerpo)

                matrizA   = datos['matrizA']
                matrizB   = datos['matrizB']
                operacion = datos['operacion']

                # Calcular según la operación pedida
                if operacion == 'suma':
                    resultado = sumar_matrices(matrizA, matrizB)

                elif operacion == 'multiplicacion':
                    # Validar compatibilidad de dimensiones
                    if len(matrizA[0]) != len(matrizB):
                        self._responder_error('Dimensiones incompatibles para multiplicar')
                        return
                    resultado = multiplicar_matrices(matrizA, matrizB)

                else:
                    self._responder_error('Operación desconocida: ' + operacion)
                    return

                # Responder con el resultado en JSON
                self._responder_json({'resultado': resultado})

            except Exception as e:
                self._responder_error('Error del servidor: ' + str(e))

        else:
            self.send_response(404)
            self.end_headers()

    # ---------- Métodos auxiliares ----------
    def _responder_json(self, datos):
        respuesta = json.dumps(datos).encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(respuesta)))
        self.end_headers()
        self.wfile.write(respuesta)

    def _responder_error(self, mensaje):
        respuesta = json.dumps({'error': mensaje}).encode('utf-8')
        self.send_response(400)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(respuesta)))
        self.end_headers()
        self.wfile.write(respuesta)


# ============================================================
# INICIAR SERVIDOR
# ============================================================

if __name__ == '__main__':
    servidor = http.server.HTTPServer(('localhost', PUERTO), ManejadorHTTP)
    print('Servidor corriendo en http://localhost:{}'.format(PUERTO))
    print('Presioná Ctrl+C para detenerlo.')
    servidor.serve_forever()
