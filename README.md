# Automatización QA con Selenium y Python 
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Selenium](https://img.shields.io/badge/Selenium-4.27-green.svg)](https://www.selenium.dev/)
[![Pytest](https://img.shields.io/badge/Pytest-8.3-yellow.svg)](https://docs.pytest.org/)
[![License](https://img.shields.io/badge/License-MIT-red.svg)](LICENSE)

## Descripción del Proyecto

Este proyecto automatiza la navegación a la documentación oficial de Selenium, realizando las siguientes tareas:

1. Navega a Google y busca "Documentación de Selenium"
2. Toma capturas de pantalla en cada paso importante
3. Graba en video toda la sesión de navegación
4. Accede al enlace correcto de la documentación de Selenium
5. Navega por todos los items del menú lateral de la documentación
6. Genera reportes detallados de la ejecución

## Características

- **Anti-detección**: Configuración especial para evitar bloqueos de Google
- **Grabación de video**: Captura toda la sesión en formato AVI
- **Capturas automáticas**: Screenshots en cada paso crítico
- **Manejo de CAPTCHA**: Detecta y pausa para resolución manual
- **Navegación robusta**: Múltiples estrategias para encontrar elementos
- **Logging profesional**: Registro detallado de todas las acciones
- **Reportes HTML**: Genera reportes visuales con pytest-html

## Tecnologías Utilizadas

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| Python | 3.8+ | Lenguaje base |
| Selenium | 4.27.0 | Automatización del navegador |
| Pytest | 8.3.3 | Framework de pruebas |
| OpenCV | 4.10.0 | Procesamiento de video |
| PyAutoGUI | 0.9.54 | Captura de pantalla |
| WebDriver Manager | 4.0.2 | Gestión automática de drivers |

