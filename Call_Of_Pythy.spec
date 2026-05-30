# -*- mode: python ; coding: utf-8 -*-
import os
import shutil

a = Analysis(
    ['Call_Of_Pythy.py'],
    pathex=[],
    binaries=[],
    datas=[('assets', 'assets')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['matplotlib', 'scipy', 'pandas', 'numpy', 'docutils', 'jinja2', 'sphinx', 'notebook', 'spyder', 'PyQt5', 'PySide6', 'sqlalchemy', 'lxml', 'astropy', 'dask', 'bokeh', 'streamlit'],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='Call Of Pythy',   
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,          
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='assets/zombie_face_male.ico',  
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='Call Of Pythy Temporary', # Nombre temporal para la manipulación de carpetas
)

# =============================================================================
# 🛠️ GUÍA PARA ENVIAR EL RESULTADO A UNA CARPETA ESPECÍFICA (PERSONALIZADA)
# =============================================================================
# Si en el futuro deseas que el resultado se guarde en una ruta externa exacta 
# (por ejemplo, en un disco duro externo o una carpeta del sistema), puedes:
#
# 🔹 OPCIÓN 1 (Desde la Terminal - Recomendada):
# Al ejecutar PyInstaller, añade el parámetro --distpath seguido de tu ruta:
# pyinstaller --distpath="C:/Ruta/De/Mi/Preferencia" Call_Of_Pythy.spec
#
# 🔹 OPCIÓN 2 (Modificación del Script):
# Cambiar la variable 'final_target_dir' de abajo por tu ruta absoluta, por ejemplo:
# final_target_dir = r"D:/MisJuegos/Call_Of_Pythy"
# =============================================================================

# --- 🚀 PIPELINE AUTOMÁTICO DE REESTRUCTURACIÓN Y LIMPIEZA ---

# Definición de rutas relativas basadas en el directorio de ejecución
current_dir        = os.getcwd()
build_dir          = os.path.join(current_dir, 'build')
dist_dir           = os.path.join(current_dir, 'dist')
temp_output_dir    = os.path.join(dist_dir, 'Call Of Pythy Temporary')
source_assets      = os.path.join(current_dir, 'assets')

# 1️⃣ Destino Final Requerido: Carpeta raíz directa llamada "Call_Of_Pythy"
final_target_dir   = os.path.join(current_dir, 'Call_Of_Pythy')
target_assets      = os.path.join(final_target_dir, 'assets')

print("\n>>> ⏳ Iniciando protocolo de post-procesamiento científico... <<<")

# Mover y renombrar los archivos binarios compilados
if os.path.exists(temp_output_dir):
    # Si la carpeta destino final ya existía de una compilación previa, la removemos
    if os.path.exists(final_target_dir):
        shutil.rmtree(final_target_dir)
    
    # Transferimos el contenido directamente a la raíz con el nombre correcto
    shutil.move(temp_output_dir, final_target_dir)
    print(f" -> Éxito: Contenidos movidos directamente a: '{final_target_dir}'")

# Inyectar de forma segura la carpeta de recursos (assets)
if os.path.exists(source_assets):
    if os.path.exists(target_assets):
        shutil.rmtree(target_assets)
    shutil.copytree(source_assets, target_assets)
    print(" -> Éxito: Carpeta 'assets' integrada de forma adyacente al ejecutable.")

# 2️⃣ Eliminación automática de la carpeta de residuos temporales 'build'
if os.path.exists(build_dir):
    shutil.rmtree(build_dir)
    print(" -> Éxito: Carpeta residual 'build' eliminada del sistema.")

# Limpieza de la carpeta vacía intermedia 'dist'
if os.path.exists(dist_dir):
    try:
        os.rmdir(dist_dir)
        print(" -> Éxito: Carpeta intermedia 'dist' eliminada.")
    except OSError:
        # Se ejecuta solo si dist contiene otros elementos ajenos a este proceso
        pass

print(">>> 💯 Compilación optimizada y limpia completada con éxito <<< \n")