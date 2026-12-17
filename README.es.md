# ARA 1350 · Curador de Danza

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demostración de ARA 1350](assets/demo.gif)

<img src="assets/logo.svg" width="120" alt="Logo de ARA 1350">

**Una barra de ballet rosa zapatilla para tu archivo de danza: las piezas puntuadas cuelgan en orden cronológico como un programa, con vacíos de derechos y preservación a la vista.**

Familia ARA 13xx (Cultura, Memoria y Futuro) · Python 3.12+, solo biblioteca estándar, cero dependencias · local y privado

## Qué hace

Aliméntalo con piezas del archivo —grabaciones, notaciones, conjuntos de fotos— cada una con coreógrafo, año, estilo, región, duración, formato, condición (0–100), derechos (`cleared`/`pending`/`unknown`), rareza (1–5) y temas. El curador:

- puntúa cada pieza de 0 a 100 con la cuenta abierta (condición 30, rareza 30, derechos 20, profundidad histórica 20);
- arma un programa dentro de los minutos objetivo y el límite de piezas, favoreciendo diversidad de estilo/tema y tus preferencias, con opción de solo derechos liberados;
- ordena el programa cronológicamente y añade una nota de contexto de época por pieza;
- informa el archivo por estilo, región y década, resumen de derechos, prioridades de preservación (urgente/pronto/estable) y vacíos explícitos: estilos ausentes, derechos sin liberar en el programa, piezas frágiles, programa demasiado corto.

La página cuelga el programa de una barra de ballet, con cintas, de lo más antiguo a lo más nuevo. La interfaz es trilingüe completa —**inglés (predeterminado), portugués, español**— con selector visible y preferencia guardada en `localStorage`.

## Demostración (sin conexión, determinista, ficticia)

```console
$ ./bin/ara1350 demo
Archivo: 8 piezas · programa de 65,0 de 75,0 minutos objetivo · 6 piezas, cronológico
  1938 · Harbour Reel (folk) — 9 min, nota 56,1/100, derechos unknown, preservación urgente
  1962 · Studio Études (ballet) — 14 min, nota 70,3/100, derechos cleared
  1994 · Pointe & Ribbon (ballet) — 11 min, nota 62,5/100
  2008 · Riverbed Duet (contemporary) — 13 min, nota 68,9/100
  2016 · Carnival Steps (street) — 8 min, nota 62,8/100
  2023 · Tide Line (contemporary) — 10 min, nota 56,2/100
```

![Interfaz de ARA 1350](assets/print.png)

![Gráfico de notas del programa](assets/grafico.svg)

## Cómo ejecutarlo

```console
./bin/ara1350 demo                              # demostración sin conexión
./bin/ara1350 curate exemplo/acervo.json        # cura tu archivo (--json para JSON)
./bin/ara1350 grafico assets/grafico.svg        # gráfico determinista del programa
./bin/ara1350 serve                             # http://127.0.0.1:13500/
make check                                      # pruebas + diff del gráfico + demo + ejemplo
```

JSON de entrada: `{items:[{id,title,choreographer?,year,style,region?,durationMin,format?,condition,rights,rarity,themes?[]}], targetMinutes?, maxItems?, onlyClearedRights?, preferredStyles?, preferredThemes?}` — ver `exemplo/acervo.json`.

## API local

| Ruta | Qué |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1350","porta":13500}` |
| `GET /api/demo` | la curaduría de demostración en JSON |
| `POST /api/curate` | cura un archivo (cuerpo JSON) |

## Pruebas

```console
python3 -m unittest discover -s tests -v   # o: make test
```

Selección dentro del presupuesto y en orden cronológico, filtro de derechos liberados, cuenta de la nota, validación, demo/gráfico deterministas, API HTTP local y cobertura trilingüe: claves idénticas EN/PT/ES, selector + `localStorage` + inglés predeterminado en el HTML servido y los tres README enlazándose.

## Privacidad

Local y privado por diseño: el servidor escucha solo en `127.0.0.1:13500`, sin peticiones externas, sin CDN, sin telemetría y sin dependencias, solo la biblioteca estándar de Python. Los metadatos del archivo no salen de esta máquina.

## Límites honestos

Las notas son una heurística de curaduría sobre los metadatos que escribes. El curador no mira vídeos, no verifica la condición, no libera derechos y no sustituye a archivistas, conservadores ni titulares de derechos. Las notas de época son orientación, no investigación académica; libera los derechos con los titulares reales antes de cualquier exhibición pública.

## Licencia

MIT © 2026 allyxzs — ver [LICENSE](LICENSE).
