// ============================================================
// SERVIDOR Node.js - Suma y Multiplicación de Matrices
// Para ejecutar: node server.js
// Luego abrir en el navegador: http://localhost:3000
// ============================================================

// Módulos de Node.js (no necesitan instalación, vienen incluidos)
const http = require('http');
const fs   = require('fs');
const path = require('path');

const PUERTO = 3000;

// ============================================================
// ALGORITMOS (igual que en el cliente, pero ahora en el servidor)
// ============================================================

// Suma: suma elemento a elemento
function sumarMatrices(A, B) {
  let resultado = [];
  for (let i = 0; i < A.length; i++) {
    let fila = [];
    for (let j = 0; j < A[0].length; j++) {
      fila.push(A[i][j] + B[i][j]);
    }
    resultado.push(fila);
  }
  return resultado;
}

// Multiplicación: resultado[i][j] = suma de A[i][k] * B[k][j]
function multiplicarMatrices(A, B) {
  let m = A.length;
  let n = A[0].length;
  let p = B[0].length;

  // Crear resultado de ceros
  let resultado = [];
  for (let i = 0; i < m; i++) {
    let fila = [];
    for (let j = 0; j < p; j++) {
      fila.push(0);
    }
    resultado.push(fila);
  }

  // Calcular
  for (let i = 0; i < m; i++) {
    for (let j = 0; j < p; j++) {
      let suma = 0;
      for (let k = 0; k < n; k++) {
        suma = suma + A[i][k] * B[k][j];
      }
      resultado[i][j] = suma;
    }
  }
  return resultado;
}

// ============================================================
// LEER BODY de una petición POST (viene como stream)
// ============================================================
function leerBody(req) {
  return new Promise((resolve, reject) => {
    let body = '';
    req.on('data', trozo => { body += trozo.toString(); });
    req.on('end', () => resolve(body));
    req.on('error', reject);
  });
}

// ============================================================
// SERVIDOR HTTP
// ============================================================
const servidor = http.createServer(async (req, res) => {

  // --- Ruta: GET / → servir el archivo HTML ---
  if (req.method === 'GET' && req.url === '/') {
    let archivoHTML = fs.readFileSync(path.join(__dirname, 'index.html'));
    res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
    res.end(archivoHTML);
    return;
  }

  // --- Ruta: POST /calcular → recibir matrices y operar ---
  if (req.method === 'POST' && req.url === '/calcular') {

    try {
      // Leer el JSON que manda el cliente
      let bodyTexto = await leerBody(req);
      let datos = JSON.parse(bodyTexto);

      let { matrizA, matrizB, operacion } = datos;

      // Validación básica del servidor
      if (!matrizA || !matrizB || !operacion) {
        res.writeHead(400, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ error: 'Faltan datos: matrizA, matrizB u operacion' }));
        return;
      }

      let matrizResultado;

      if (operacion === 'suma') {
        matrizResultado = sumarMatrices(matrizA, matrizB);

      } else if (operacion === 'multiplicacion') {
        // Validar compatibilidad
        if (matrizA[0].length !== matrizB.length) {
          res.writeHead(400, { 'Content-Type': 'application/json' });
          res.end(JSON.stringify({ error: 'Dimensiones incompatibles para multiplicar' }));
          return;
        }
        matrizResultado = multiplicarMatrices(matrizA, matrizB);

      } else {
        res.writeHead(400, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ error: 'Operacion desconocida: ' + operacion }));
        return;
      }

      // Responder con el resultado en JSON
      res.writeHead(200, { 'Content-Type': 'application/json' });
      res.end(JSON.stringify({ resultado: matrizResultado }));

    } catch (e) {
      res.writeHead(500, { 'Content-Type': 'application/json' });
      res.end(JSON.stringify({ error: 'Error del servidor: ' + e.message }));
    }
    return;
  }

  // --- Cualquier otra ruta → 404 ---
  res.writeHead(404);
  res.end('No encontrado');
});

servidor.listen(PUERTO, () => {
  console.log('Servidor corriendo en http://localhost:' + PUERTO);
});
