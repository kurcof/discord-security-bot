# 🛡️ Discord Security & AutoMod Bot

Bot ligero y modular construido en **Python (`discord.py`)** enfocado en la protección preventiva y moderación rápida para comunidades de Discord.

## ✨ Características
- **Anti-Spam en tiempo real:** Detecta ráfagas de mensajes y aplica timeouts automáticos.
- **Modo Lockdown (`!lockdown`):** Bloquea el envío de mensajes para `@everyone` en el canal actual.
- **Limpieza rápida (`!clear`):** Elimina una cantidad definida de mensajes verificando permisos.

## 🚀 Instalación y Uso
1. Clona el repositorio:

   ```bash
   git clone https://github.com/kurcof/discord-security-bot.git
   cd discord-security-bot
   ```
2. Instala las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

3. Ejecuta el bot desde la terminal:
   
   ```bash
   DISCORD_TOKEN=tu_token_de_discord_aqui
   ```

4. Configura la ruta de la base de datos en un archivo `.env` (opcional):

   ```bash
   python bot.py
   ```

