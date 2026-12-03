# 🎴 Generador de tarjetas de contacto

Aplicación de escritorio en Python para crear tarjetas de contacto con colores personalizados.

## Características

- 🎴 **Tarjetas Dinámicas:** Generación instantánea de tarjetas de contacto dentro de un panel con desplazador (`CTkScrollableFrame`).
- 🎨 **Personalización Total de Color:** Integración con `CTkColorPicker` para seleccionar el color del fondo y del texto individualmente por campo (Nombre, Teléfono, Correo, etc.).
- 🧹 **Limpieza Automática:** Reseteo de campos tras la creación de cada contacto para un flujo de trabajo rápido.

## Instalación

```bash
git clone https://github.com/IamNotReal12/customtkinter-contact-cards.git
cd customtkinter-contact-cards
python -m venv .venv
# Windows: .venv\Scripts\activate    Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

## Ejecución

```bash
python AgendaContactosPOO.py
```

Elige el color de cada campo antes de generar la primera tarjeta. Las tarjetas no se guardan al cerrar.

## Licencia

[MIT](LICENSE)
