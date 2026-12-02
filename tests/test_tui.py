#!/usr/bin/env python3
"""Prueba de navegación en pseudo-terminal, sin modificar data/ del repositorio."""
import json
import os
import pathlib
import shutil
import tempfile
import time
import pexpect

PROJECT = pathlib.Path(__file__).resolve().parents[1]

def press(child, keys, pause=0.16):
    child.send(keys)
    time.sleep(pause)
    # Drenar continuamente la salida: de lo contrario, el pseudo-terminal
    # se llena y el proceso se queda bloqueado mientras pinta la pantalla.
    try:
        while True:
            child.read_nonblocking(size=65536, timeout=0.025)
    except (pexpect.TIMEOUT, pexpect.EOF):
        pass

def main():
    with tempfile.TemporaryDirectory() as temp:
        folder = pathlib.Path(temp)
        (folder / 'data').mkdir()
        shutil.copy2(PROJECT/'terminal-knowledge.sh', folder/'terminal-knowledge.sh')
        shutil.copy2(PROJECT/'data/vim.json', folder/'data/vim.json')
        env = os.environ.copy()
        env['TERM'] = 'xterm-256color'
        env['LC_ALL'] = 'C.UTF-8'
        child = pexpect.spawn(str(folder/'terminal-knowledge.sh'), encoding='utf-8', timeout=4, dimensions=(35, 100), env=env)
        log = open(folder/'raw.log','w')
        child.logfile_read = log
        try:
            time.sleep(.15)
            # Consultar -> vim -> BACK detalle -> BACK listado -> menú.
            press(child, '\r')
            press(child, '\r')
            press(child, 'e')
            press(child, '\x1b[B\x1b[B')
            press(child, '\r')
            press(child, '\x15')
            press(child, 'Vim actualizadox')
            press(child, '\x7f')
            press(child, '\r')
            press(child, '\x1b[B\x1b[B')
            press(child, '\r')
            assert json.loads((folder/'data/vim.json').read_text())['description'] == 'Vim actualizado'
            press(child, '\x7f')
            press(child, '\x7f')
            # Buscar -> escribir 'Vi' -> ENTER abre la ficha -> BACK
            press(child, '\x1b[B')
            press(child, '\r')
            press(child, 'Vix')
            press(child, '\x7f')
            log.flush()
            assert 'Buscar: Vi' in (folder/'raw.log').read_text()
            press(child, '\r')
            press(child, '\x7f')
            press(child, '\x7f')
            # Añadir/editar -> nuevo 'sed' y guardar una ficha con 1 opción.
            press(child, '\x1b[B')
            press(child, '\r')
            press(child, 'sedx')
            press(child, '\x7f')
            press(child, '\r')
            # Editor: paquetes (selected=1), descripción (selected=2)
            press(child, '\x1b[B')
            press(child, '\r')
            press(child, 'sed')
            press(child, '\r')
            press(child, '\x1b[B')
            press(child, '\r')
            press(child, 'Edición de flujos')
            press(child, '\r')
            # Opciones -> añadir opción
            press(child, '\x1b[B')
            press(child, '\r')
            press(child, '\r')
            # editar clave y descripción
            press(child, '\r')
            press(child, '-n')
            press(child, '\r')
            press(child, '\x1b[B')
            press(child, '\r')
            press(child, 'No imprimir por defecto')
            press(child, '\r')
            press(child, '\x1b[B')
            press(child, '\r')  # guardar opción
            press(child, '\x7f') # opciones -> editor
            press(child, '\x1b[B') # Guardar ficha
            press(child, '\r')
            time.sleep(.2)
            press(child, '\x7f')
            press(child, 'q')
            child.expect(pexpect.EOF)
            child.close()
            assert child.exitstatus == 0, f'exitstatus={child.exitstatus}'
            file = folder/'data/sed.json'
            assert file.exists(), f'No se guardó sed.json; salida: {folder}'
            sed = json.loads(file.read_text())
            assert sed['packages'] == ['sed'], sed
            assert sed['description'] == 'Edición de flujos', sed
            assert sed['options'] == [{'option':'-n','description':'No imprimir por defecto'}], sed
            print('Prueba TUI OK: navegación, búsqueda, creación de ficha, opciones y guardado.')
        except Exception:
            print('Captura final:', str(child.before)[-1200:])
            print('LOG FINAL:', (folder/'raw.log').read_text()[-2500:])
            raise
        finally:
            log.close()
            if child.isalive(): child.terminate(force=True)

if __name__ == '__main__':
    main()
