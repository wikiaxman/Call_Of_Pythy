# 🧟 Call of Pythy 🔫

<p align="center">
  <a href="#-english"><b>English</b></a> • <a href="#-español"><b>Español</b></a>
</p>

---

## 🇺🇸 English

Welcome to **Call of Pythy**! This top-down 2D shooter was developed as an interactive **learning and entertainment project**, created to explore game logic, entity management, dynamic vector physics, and game architecture using **Pygame**.

Take control of a survivor facing ever-growing hordes of zombies, featuring real-time ballistics, homing bullets, dynamic fire rates, and optimized asset management.

### 🚀 Key Features

* **Smart Ballistics**: Toggle between standard straight-line trajectories and homing ("Seeking") bullets that actively track and chase the nearest target.
* **Dynamic Modifiable Arsenal**: Equip both an Assault Rifle and a high-spread Shotgun, each with real-time in-game fire rate customization.
* **Preloaded RAM Assets**: All audio effects, background music, and sprite textures are cached directly into memory upon initialization for smooth performance.
* **Entity & Boundary Systems**: Vector-based rotation and movement with screen-boundary clamping and radius-based collision detection.

### 🎮 Game Controls

Control the battlefield directly with your keyboard:

#### 🏃 Movement & Aiming
* ⬅️ **`Left Arrow`** — Rotates the character and crosshair counterclockwise.
* ➡️ **`Right Arrow`** — Rotates the character and crosshair clockwise.
* ⬆️ **`Up Arrow`** — Moves forward in the direction the character is currently facing.
* ⬇️ **`Down Arrow`** — Moves backward (in reverse).
* 🛡️ *Note: Movement is automatically clamped within the screen boundaries.*

#### ⚔️ Weapons & Combat
* 🅵 **`Fire Rifle`** — Fires continuous rounds with spread drift (`-6°` to `+6°`). Hold down for automatic fire at your current fire rate.
* 🆂 **`Fire Shotgun`** — Fires a blast of 5 simultaneous pellets with wide spread drift (`-18°` to `+18°`).
* 🅰️ **`Toggle Seeking Bullets`** *(Key Release)* — Toggles homing projectile mode on/off. When enabled, bullets within range will veer and chase the closest zombie.

#### ⚙️ Fire Rate Tuning (Real-Time)
Adjust fire rates on the fly by combining weapon keys with the plus/minus keys:
* 🅵 + ➕ — **Increases rifle fire rate** by `+1` shot/second (decreases fire delay).
* 🅵 + ➖ — **Decreases rifle fire rate** by `-1` shot/second (minimum limit of `1` shot/second).
* 🆂 + ➕ — **Increases shotgun fire rate** by `+0.1` shots/second.
* 🆂 + ➖ — **Decreases shotgun fire rate** by `-0.1` shots/second (minimum limit of `0.1` shots/second).

#### 🛠️ System & Spawning Controls
* ➕ **`Spawn Enemies`** *(without pressing F or S)* — Instantly spawns 10 additional zombies at random locations across the map.
* 🆁 **`Reset Game`** — Clears all active bullets and zombies, respawns the initial zombie wave, and resets the player to the center of the screen.
* 🅠 **`Quit Game`** — Instantly exits and closes the game window.

### 🛠️ How to Run in Development

#### Prerequisites
Make sure you have Python installed along with **Pygame**:

```bash
pip install pygame
```

#### Running the Game
Run the main script from the root directory:

```bash
python Call_Of_Pythy.py
```

### 📦 Building the Executable with PyInstaller

The project includes a pre-configured `Call_Of_Pythy.spec` specification file that manages exclusions, icon embedding, asset synchronization, and post-build cleanup automatically.

To build the standalone game from the Windows Command Prompt (`cmd`):

1. **Open Command Prompt (`cmd.exe`)** and navigate to your project directory:
   ```cmd
   cd path\to\Call_Of_Pythy
   ```

2. **Activate your environment** (e.g., Anaconda or virtualenv):
   ```cmd
   conda activate gamedev
   ```

3. **Execute PyInstaller with the spec file**:
   ```cmd
   pyinstaller Call_Of_Pythy.spec
   ```
   > 💡 **Note**: If `pyinstaller` is not directly registered in your system PATH, execute it via your environment's Python interpreter:
   > ```cmd
   > python -m PyInstaller Call_Of_Pythy.spec
   > ```
   > or with the full Python path:
   > ```cmd
   > "C:\Users\<YourUsername>\...\python.exe" -m PyInstaller Call_Of_Pythy.spec
   > ```

4. **Output Folder**:
   The automated post-processing script built into the `.spec` file will place the finished build directly into `Call_Of_Pythy\` inside your project root, copy the `assets\` directory alongside `Call Of Pythy.exe`, and remove temporary `build\` and `dist\` folders.

---

## 🇪🇸 Español

¡Bienvenido a **Call of Pythy**! Este videojuego de acción top-down fue desarrollado como un proyecto de **aprendizaje personal y entretenimiento**, diseñado con el propósito de servir como una práctica interactiva para entender a fondo la lógica, la gestión de entidades, la física vectorial y la arquitectura detrás del desarrollo de videojuegos con **Pygame**.

Controla a un superviviente enfrentándose a hordas crecientes de zombis mediante mecánicas de balística en tiempo real, proyectiles teledirigidos, cadencias de fuego dinámicas y optimización de recursos en memoria RAM.

### 🚀 Características Principales

* **Balística Inteligente**: Alterna entre trayectorias rectas tradicionales y balas teledirigidas ("Seeking Bullets") que rastrean y persiguen automáticamente al objetivo más cercano.
* **Arsenal Modificable en Tiempo Real**: Equipado con un fusil de asalto y una escopeta de perdigones de alta dispersión, cuyas cadencias de disparo pueden ajustarse dinámicamente durante la partida.
* **Optimización de Assets en RAM**: Todos los efectos de audio, música ambiental y sprites se precargan directamente en la memoria RAM al inicio para garantizar una tasa de cuadros por segundo fluida.
* **Gestión de Entidades y Delimitación**: Rotación y desplazamiento basados en vectores con restricción automática en los bordes de la pantalla y detección de colisiones por radio.

### 🎮 Controles del Juego

Gestiona el combate directamente con tu teclado:

#### 🏃 Movimiento y Apuntado
* ⬅️ **`Flecha Izquierda`** — Gira la orientación y el ángulo de apuntado del personaje en sentido antihorario.
* ➡️ **`Flecha Derecha`** — Gira la orientación y el ángulo de apuntado del personaje en sentido horario.
* ⬆️ **`Flecha Arriba`** — Avanza hacia adelante en la dirección en la que apunta el personaje.
* ⬇️ **`Flecha Abajo`** — Retrocede (camina en reversa).
* 🛡️ *Nota: La posición del jugador se mantiene automáticamente dentro de los límites visibles de la pantalla.*

#### ⚔️ Armas y Combate
* 🅵 **`Disparar Fusil`** — Abre fuego continuo con desviación aleatoria (`-6°` a `+6°`). Mantenlo presionado para ráfagas automáticas según la cadencia actual.
* 🆂 **`Disparar Escopeta`** — Detona un perdigonazo de 5 proyectiles simultáneos con amplio cono de dispersión (`-18°` a `+18°`).
* 🅰️ **`Alternar Modo Teledirigido`** *(al soltar la tecla)* — Activa o desactiva las balas buscadoras. Al activarse, las balas dentro del rango girarán y perseguirán al zombi más cercano.

#### ⚙️ Ajuste de Cadencia de Fuego (En Vivo)
Modifica la velocidad de disparo en pleno combate manteniendo presionada la tecla del arma junto a las teclas más o menos:
* 🅵 + ➕ — **Aumenta la cadencia del fusil** en `+1` disparo/segundo (reduce el tiempo entre disparos).
* 🅵 + ➖ — **Disminuye la cadencia del fusil** en `-1` disparo/segundo (límite mínimo de `1` disparo/segundo).
* 🆂 + ➕ — **Aumenta la cadencia de la escopeta** en `+0.1` disparos/segundo.
* 🆂 + ➖ — **Disminuye la cadencia de la escopeta** en `-0.1` disparos/segundo (límite mínimo de `0.1` disparos/segundo).

#### 🛠️ Controles del Sistema y Generación
* ➕ **`Generar Enemigos`** *(sin presionar F ni S)* — Genera instantáneamente 10 zombis adicionales en posiciones aleatorias de la pantalla.
* 🆁 **`Reiniciar Partida`** — Limpia todas las balas y enemigos activos, regenera la oleada inicial y restablece al jugador al centro del mapa.
* 🅠 **`Salir del Juego`** — Cierra de forma inmediata la ventana de la aplicación.

### 🛠️ Cómo Ejecutar en Desarrollo

#### Requisitos Previos
Asegúrate de contar con Python instalado en tu sistema junto con **Pygame**:

```bash
pip install pygame
```

#### Iniciar el Juego
Ejecuta el script principal desde la terminal en el directorio raíz:

```bash
python Call_Of_Pythy.py
```

### 📦 Compilar el Ejecutable con PyInstaller

El proyecto incluye un archivo de configuración `Call_Of_Pythy.spec` que gestiona de manera automática la lista de exclusiones para optimizar el tamaño, la asignación de iconos, la sincronización de assets y la limpieza posterior al empaquetado.

Para compilar el ejecutable independiente desde el Símbolo del sistema de Windows (`cmd`):

1. **Abre el CMD (`cmd.exe`)** y dirígete al directorio de tu proyecto:
   ```cmd
   cd ruta\a\Call_Of_Pythy
   ```

2. **Activa tu entorno** (por ejemplo, Anaconda o virtualenv):
   ```cmd
   conda activate gamedev
   ```

3. **Ejecuta PyInstaller usando el archivo spec**:
   ```cmd
   pyinstaller Call_Of_Pythy.spec
   ```
   > 💡 **Nota**: Si `pyinstaller` no está registrado directamente en las variables de entorno PATH, ejecútalo mediante el comando de Python de tu entorno:
   > ```cmd
   > python -m PyInstaller Call_Of_Pythy.spec
   > ```
   > o especificando la ruta absoluta del intérprete:
   > ```cmd
   > "C:\Users\<TuUsuario>\...\python.exe" -m PyInstaller Call_Of_Pythy.spec
   > ```

4. **Carpeta de Salida**:
   El script de post-procesamiento del archivo `.spec` moverá el juego compilado a la carpeta `Call_Of_Pythy\` en la raíz del proyecto, integrando la carpeta `assets\` junto al ejecutable `Call Of Pythy.exe` y eliminando los directorios temporales `build\` y `dist\`.