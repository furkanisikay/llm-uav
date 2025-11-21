# 🦅 ATMACA v3.5 - AI Powered UAV / Yapay Zeka Destekli İHA

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.x](https://img.shields.io/badge/python-3.x-blue.svg)](https://www.python.org/)
[![Ollama](https://img.shields.io/badge/AI-Ollama-orange)](https://ollama.com/)

> 🎥 **Demo Videosu / Watch Demo**: [YouTube Link](https://youtu.be/tUha-ppphDM)

---

# 🇹🇷 TÜRKÇE DÖKÜMANTASYON

## ❓ Atmaca Nedir?
Atmaca, **konuştuğunuz dili anlayan bir drone** projesidir. Normalde bir drone'u uçurmak için karmaşık kumandalar veya yazılımlar gerekir. Atmaca sayesinde drone'a sadece **"Kalk ve kuzeye git"** demeniz yeterlidir.

### Basitçe Nasıl Çalışır?
İnsan vücudunu düşünün:
1.  **Kulak (Python Scripti)**: Sizin komutunuzu duyar.
2.  **Beyin (Yapay Zeka - LLM)**: Komutu düşünür ve ne yapması gerektiğine karar verir (örn: "Motorları çalıştır").
3.  **Vücut (Drone)**: Beyinden gelen emri uygular.

## 🏗️ Mimari
Sistemin teknik çalışma yapısı aşağıdadır. Kullanıcı komutu, yerel çalışan bir yapay zeka modeline iletilir, model bu komutu drone'un anlayacağı teknik bir dile (JSON) çevirir.

```mermaid
graph TD
    User["👤 Kullanıcı (Komut Verir)"] -->|1. Metin: 'Kalkış yap'| Python["🐍 Atmaca Yazılımı (Kulak)"]
    Python -->|2. Düşünme İsteği| AI["🧠 Yapay Zeka (Ollama/Gemma)"]
    AI -->|3. Karar: 'takeoff 10m'| Python
    Python -->|4. Uygulama (Mavlink)| Drone["🚁 Drone (Gövde)"]
    Drone -->|5. Durum Bilgisi| Python
```

## ⚙️ Gereksinimler
Bu projeyi kendi bilgisayarınızda çalıştırmak için şunlara ihtiyacınız var:

*   **Güçlü Bir Bilgisayar**: Yapay zekayı çalıştırmak için (Nvidia RTX ekran kartı önerilir).
*   **Yazılım**:
    *   [Python](https://www.python.org/): Kodun çalışması için.
    *   [Ollama](https://ollama.com/): Yapay zeka modelini çalıştırmak için.
*   **Drone veya Simülasyon**: Gerçek bir drone (ArduPilot destekli) veya bilgisayarda sanal drone (SITL).

## 🚀 Kurulum Rehberi

**1. Gerekli Araçları İndirin**
Terminal veya komut satırını açın ve şu komutu yazın:
```bash
pip install dronekit ollama
```

**2. Yapay Zekayı Hazırlayın**
Ollama programını kurduktan sonra, beyni (modeli) indirin:
```bash
ollama pull gemma3:4b
```

**3. Ayarları Yapın**
`atmaca_v3.5.py` dosyasını açın ve şu kısımları kendinize göre düzenleyin:
```python
WINDOWS_IP = '192.168.1.164'   # Bilgisayarınızın IP adresi
DRONE_CONNECTION = 'tcp:127.0.0.1:5762' # Drone bağlantı adresi
```

## 🎮 Nasıl Kullanılır?
1.  Önce simülasyonu veya drone'u başlatın.
2.  Kodu çalıştırın: `python atmaca_v3.5.py`
3.  Ekrana `👨‍✈️ EMRİNİZ:` yazısı gelince komut verin:
    *   *"10 metre yüksel"*
    *   *"Kuzeye doğru 50 metre git"*
    *   *"Bulunduğun yerde tarama yap"*
    *   *"Eve dön"*

---

# 🇬🇧 ENGLISH DOCUMENTATION

## ❓ What is Atmaca?
Atmaca is a project that allows you to **control a drone with natural language**. Instead of complex controllers, you simply tell the drone **"Take off and go north"**, and it executes the command.

### How it Works (Simply)
Think of it like a human body:
1.  **Ear (Python Script)**: Hears your command.
2.  **Brain (AI - LLM)**: Processes the command and decides what to do.
3.  **Body (Drone)**: Executes the action decided by the brain.

## 🏗️ Architecture
The user command is sent to a local AI model, which translates it into a technical format (JSON) that the drone control software understands.

```mermaid
graph TD
    User["👤 User (Command)"] -->|1. Text: 'Take off'| Python["🐍 Atmaca Script (Ear)"]
    Python -->|2. Request| AI["🧠 AI Model (Ollama/Gemma)"]
    AI -->|3. Decision: 'takeoff 10m'| Python
    Python -->|4. Action (Mavlink)| Drone["🚁 Drone (Body)"]
    Drone -->|5. Telemetry| Python
```

## ⚙️ Requirements
*   **Hardware**: A PC with a decent GPU (Nvidia RTX recommended) to run the AI.
*   **Software**:
    *   [Python](https://www.python.org/)
    *   [Ollama](https://ollama.com/)
*   **Drone**: ArduPilot based drone or SITL simulation.

## 🚀 Installation

**1. Install Libraries**
```bash
pip install dronekit ollama
```

**2. Setup AI**
Install Ollama and pull the model:
```bash
ollama pull gemma3:4b
```

**3. Configure**
Edit `atmaca_v3.5.py`:
```python
WINDOWS_IP = '192.168.1.164'   # Your PC IP
DRONE_CONNECTION = 'tcp:127.0.0.1:5762' # Drone connection string
```

## 🎮 Usage
1.  Start your drone or simulation.
2.  Run the script: `python atmaca_v3.5.py`
3.  Enter commands when prompted:
    *   *"Takeoff to 10 meters"*
    *   *"Go 50 meters North"*
    *   *"Scan the area"*
    *   *"Return to home"*

---
*Developed with ❤️ by Atmaca Dev.*
