---
name: rocketbot-appium
description: 'Module for mobile automation using Appium: connect Android devices/emulators, interact with elements,
  send keys, extract text, perform gestures, take screenshots and run commands on the device. Use ao automatizar
  com o módulo Appium no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill — Appium

> **Versão:** 2.0.0  
> **Autor:** Rocketbot  
> **Repositório:** https://github.com/rocketbot-cl/Appium  
> **Market:** https://market.rocketbot.com/module/Appium

## Descrição
Module for mobile automation using Appium: connect Android devices/emulators, interact with elements, send keys, extract text, perform gestures, take screenshots and run commands on the device.

## Comandos Disponíveis

### `config_appium`
**Nome:** Configure Appium  
**Descrição:** This command checks if you have installed the necessary dependencies to run Appium  
**Parâmetros:**
- `result`: Assign result to variable [input] [optional]

### `pair_device`
**Nome:** Pair device  
**Descrição:** This command allows you to pair an Android device with the machine you want to connect to via WIFI  
**Parâmetros:**
- `pair_ip`: IP address and port of the device [input] [required]
- `pair_code`: WIFI pairing code [input] [required]
- `result`: Assign result to variable [input] [optional]

### `connect_android`
**Nome:** Connect Android  
**Descrição:** This command allows you to connect an Android device and configure the server using ADB  
**Parâmetros:**
- `device_ip`: IP address and port of the device [input] [optional]
- `connection_type`: Connection type (USB/WIFI) [select] [required]
- `unlock_type`: Unlock type [select] [optional]
- `unlock_key`: Unlock code [input] [optional]
- `allow_shell`: Allow shell [checkbox] [optional]
- `result`: Assign result to variable [input] [optional]

### `list_emulators`
**Nome:** List Emulated Devices  
**Descrição:** This command allows you to list the available emulated devices  
**Parâmetros:**
- `result`: Assign result to variable [input] [optional]

### `connect_emulator`
**Nome:** Connect Emulated Device  
**Descrição:** This command allows you to connect an emulated device and configure the server  
**Parâmetros:**
- `emulator_name`: Emulator name [input] [required]
- `allow_shell`: Allow shell [checkbox] [optional]
- `unlock_type`: Unlock type [select] [optional]
- `unlock_key`: Unlock code [input] [optional]
- `result`: Assign result to variable [input] [optional]

### `lock_device`
**Nome:** Lock device  
**Descrição:** This command allows you to lock an Android device  
**Parâmetros:**
_(no parameters)_

### `unlock_device`
**Nome:** Unlock Device  
**Descrição:** This command allows you to unlock an Android device  
**Parâmetros:**
_(no parameters)_

### `get_current_app_data`
**Nome:** Get Current Application Information  
**Descrição:** This command allows you to get the package name and activity name of the currently running application  
**Parâmetros:**
- `result`: Assign result to variable [input] [optional]

### `start_app`
**Nome:** Start application  
**Descrição:** This command allows you to start an application on the Android device  
**Parâmetros:**
- `package_name`: Package name [input] [required]
- `activity_name`: Activity name [input] [required]
- `result`: Assign result to variable [input] [optional]

### `simple_swipe`
**Nome:** Simple Swipe  
**Descrição:** This command allows you to perform a simple swipe on the Android device screen  
**Parâmetros:**
- `direction`: Swipe direction (Right/Left/Up/Down) [select] [required]

### `simple_tap`
**Nome:** Tap on coordinates  
**Descrição:** This command allows you to tap on a specific coordinate on the screen  
**Parâmetros:**
- `x`: Coordinate X [input] [required]
- `y`: Coordinate Y [input] [required]

### `tap_object`
**Nome:** Tap on element  
**Descrição:** This command allows you to tap on a specific element on the screen  
**Parâmetros:**
- `data_type`: Data type (id/xpath/class) [select] [required]
- `selector`: Selector [input] [required]
- `result`: Assign result to variable [input] [optional]

### `send_keys`
**Nome:** Send keys  
**Descrição:** This command allows you to send keys to a specific selector of the Android device  
**Parâmetros:**
- `data_type`: Data type (id/xpath/class) [select] [required]
- `selector`: Selector [input] [required]
- `text`: Keys [input] [required]

### `get_text`
**Nome:** Get text  
**Descrição:** This command allows you to get the text of a specific selector of the Android device  
**Parâmetros:**
- `data_type`: Data type (id/xpath/class) [select] [required]
- `selector`: Selector [input] [required]
- `result`: Assign result to variable [input] [optional]

### `get_text_coord`
**Nome:** Get text by coordinates  
**Descrição:** This command allows you to get the text of an element located at a specific position  
**Parâmetros:**
- `coordinates`: Coordinates x,y [input] [required]
- `result`: Assign result to variable [input] [optional]

### `coords_zoom`
**Nome:** Zoom in coordinates  
**Descrição:** This command allows you to zoom in or zoom out on the coordinates specified on the Android device  
**Parâmetros:**
- `action`: Type of zoom (Zoom in/Zoom out) [select] [required]
- `coordinates`: Coordinates x,y [input] [required]
- `pixels`: Pixels to move [input] [required]
- `speed`: Zoom speed [select] [optional]

### `object_zoom`
**Nome:** Zoom in object  
**Descrição:** This command allows you to zoom in or zoom out on an object on the Android device  
**Parâmetros:**
- `action`: Type of zoom (Zoom in/Zoom out) [select] [required]
- `data_type`: Data type (id/xpath/class) [select] [required]
- `selector`: Selector [input] [required]
- `pixels`: Pixels to move [input] [required]
- `speed`: Zoom speed [select] [optional]

### `get_screenshot`
**Nome:** Screenshot  
**Descrição:** This command allows you to capture the screen of the Android device and store the image  
**Parâmetros:**
- `path`: Image path [file_new] [required]

### `run_command`
**Nome:** Run command on device  
**Descrição:** This command allows you to run a command on the Android device terminal  
**Parâmetros:**
- `command`: Command [input] [required]
- `result`: Assign result to variable [input] [optional]

### `wait_for_object`
**Nome:** Wait for object  
**Descrição:** This command allows you to wait for an object on the Android device  
**Parâmetros:**
- `data_type`: Data type (id/xpath/class) [select] [required]
- `selector`: Selector [input] [required]
- `timeout`: Maximum waiting time [input] [optional]
- `result`: Assign result to variable [input] [optional]

### `disconnect_android`
**Nome:** Disconnect device  
**Descrição:** This command allows you to disconnect the Android or emulated device that is being automated  
**Parâmetros:**
_(no parameters)_

## 🧠 Aprendizados e Melhorias
> Esta seção é atualizada automaticamente pelo assistente a cada execução.

### Padrões Observados
_(vazio — será preenchido com o uso)_

### Erros Comuns e Soluções
_(vazio — será preenchido com o uso)_

### Melhores Práticas
_(vazio — será preenchido com o uso)_

### Histórico de Versões da Skill
_(vazio — será preenchido com o uso)_
