# 🧟 Call of Pythy 🔫

¡Bienvenido a **Call of Pythy**! Este videojuego fue desarrollado exclusivamente como un proyecto de **aprendizaje personal y entretenimiento**, diseñado con el propósito de servir como una práctica interactiva para entender a fondo cómo funciona la lógica, la gestión de entidades y la estructura detrás del desarrollo de videojuegos utilizando **Pygame**.

En este título de acción top-down, controlarás a un superviviente enfrentándose a constantes hordas de zombis mediante mecánicas de vectores dinámicos, balística en tiempo real y optimización de recursos en RAM.

---

## 🚀 Características Principales

* **Balística Inteligente:** Cuenta con dos modalidades de fuego, permitiéndote disparar de forma recta tradicional o activar ráfagas con trayectoria teledirigida.
* **Arsenal Modificable:** Equipado con un rifle de asalto y una escopeta de alta dispersión, cuyas cadencias de fuego pueden alterarse de forma dinámica durante la partida.
* **Optimización de Assets:** Todo el apartado gráfico y los efectos de sonido se precargan directamente en la memoria RAM desde el inicio para garantizar un rendimiento fluido.
* [cite_start]**Pipeline de Automatización:** Integra configuraciones avanzadas de empaquetado para generar una carpeta de juego limpia y libre de archivos basura temporales[cite: 49, 52].

---

## 🎮 Controles del Juego

¡Gestiona el campo de batalla directamente con tu teclado a través de estos comandos interactivos!

### 🏃 Movimiento y Cámara
* ⬅️ **`Rotar Izquierda`** — Gira la vista y el ángulo de apuntado del personaje hacia la izquierda.
* ➡️ **`Rotar Derecha`** — Gira la vista y el ángulo de apuntado del personaje hacia la derecha.
* ⬆️ **`Avanzar`** — Camina hacia adelante en la dirección actual de la mirada.
* ⬇️ **`Retroceder`** — Camina en reversa.
* 🖥️ **`F12`** — Alterna instantáneamente entre el modo de ventana y la pantalla completa.

### ⚔️ Combate y Sistema
* 🅵 **`Disparar Rifle`** — Abre fuego continuo con el fusil de asalto (mantenlo presionado para ráfagas automáticas).
* 🆂 **`Disparar Escopeta`** — Detona un perdigonazo de corto alcance con múltiples proyectiles simultáneos.
* ➕ / ➖ **`Ajustar Cadencia`** — Modifica la velocidad de disparo en tiempo real (presiona estos símbolos mientras mantienes pulsada la tecla 🅵 o 🆂).
* 🅰️ **`Modo Teledirigido`** — Alterna el estado de las balas (Seeking Bullets) para que persigan de forma automática al enemigo más cercano.
* 🆁 **`Reiniciar Partida`** — Limpia la pantalla, restablece la posición del jugador y regenera a los oponentes.
* 🅠 **`Salir del Juego`** — Cierra de forma inmediata la ventana de la aplicación.

---

## 🛠️ Cómo Ejecutar en Desarrollo

### Requisitos Previos
Asegúrate de contar con Python instalado en tu sistema junto con la biblioteca oficial de **Pygame**:

```bash
pip install pygame