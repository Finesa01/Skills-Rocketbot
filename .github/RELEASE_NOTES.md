Primera versión del paquete instalable con **229 skills de Rocketbot**, catálogo, documentación de uso, instalador y manifiestos de integridad y procedencia.

**Requisitos:** Codex y Python 3.9 o posterior. El instalador utiliza únicamente la biblioteca estándar de Python.

**Instalación:**

1. Descarga `rocketbot-skills-1.0.0.zip` y extrae su contenido.
2. Abre una terminal en la carpeta `rocketbot-skills`, que contiene `scripts/`.
3. Ejecuta:

```powershell
python scripts/install.py --check
python scripts/install.py --dry-run
python scripts/install.py
```

Si tu entorno usa `python3`, sustituye `python` por `python3`. El destino predeterminado es `$CODEX_HOME/skills` o `~/.codex/skills`. Las skills idénticas se omiten; las diferencias con instalaciones existentes se notifican sin sobrescribirlas.

Inicia una nueva conversación en Codex e invoca una skill, por ejemplo: `Usa $rocketbot-native-web para preparar una consulta web con selectores DOM`.

Las skills proporcionan instrucciones al agente. Rocketbot Studio, su licencia, los módulos, navegadores/controladores y cualquier conexión MCP se instalan y configuran por separado.

Consulta la [guía de instalación y uso](https://github.com/Finesa01/Skills-Rocketbot/blob/main/README.md), el [catálogo](https://github.com/Finesa01/Skills-Rocketbot/blob/main/CATALOG.md) y las [atribuciones y condiciones de distribución](https://github.com/Finesa01/Skills-Rocketbot/blob/main/ATTRIBUTION.md). Se conservan los avisos originales; esta integración no asigna una licencia nueva a la colección.
