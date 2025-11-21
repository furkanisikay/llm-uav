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
Bu proje, **Windows (Beyin)** ve **Linux (Beden)** olmak üzere iki ana sistem üzerinde çalışacak şekilde tasarlanmıştır.

*   **BEYİN (Windows - Host)**:
    *   **Donanım**: RTX 2060 (6GB VRAM) veya üzeri.
    *   **Yazılım**: Ollama.
    *   **Model**: `gemma3:4b` (Google'ın yeni, hızlı ve zeki modeli).
    *   **Görevi**: Kullanıcı komutlarını işlemek ve JSON formatına çevirmek.
*   **BEDEN (Linux VM - Guest)**:
    *   **Yazılım**: Python 3.8, DroneKit.
    *   **Görevi**: Simülasyonu yönetmek ve Beyin'den gelen emirleri uygulamak.

```mermaid
graph TD
    User["👤 Kullanıcı (Komut Verir)"] -->|1. Metin: 'Kalkış yap'| Python["🐍 Atmaca Yazılımı (Linux VM)"]
    Python -->|2. Düşünme İsteği - HTTP| AI["🧠 Yapay Zeka (Windows Host)"]
    AI -->|3. Karar: 'takeoff 10m'| Python
    Python -->|4. Uygulama - Mavlink| Drone["🚁 Drone (SITL/Gerçek)"]
    Drone -->|5. Durum Bilgisi| Python
```

## 🚀 Detaylı Kurulum Rehberi

> [!TIP]
> **⚡ Hızlı Başlangıç (Önerilen)**: 
> Tüm bu kurulumlarla uğraşmadan projeyi hemen test etmek ister misiniz?
> Hazır kurulu ortamı (Ubuntu 20.04, DroneKit, ArduPilot, Python) içeren sanal makineyi buradan edinebilirsiniz:
> 👉 [**Softivation - Yapay Zeka ve İHA Simülasyonu İçin Sanal Makine**](https://www.softivation.com/urunler/yapay-zeka-ve-iha-sim%C3%BClasyon-i%C3%A7in-sanal-makine-kopyas%C4%B1)

### 🛠️ Adım 1: Windows Tarafı (Beyin Kurulumu)
Sanal makinenin (VM) Windows'taki Ollama'ya erişebilmesi için Ollama'yı dış ağa açmamız gerekir.

1.  **Ollama'yı Kapatın**: Sağ alttaki simgeye sağ tıklayıp "Quit" deyin.
2.  **Ortam Değişkeni Ekleyin**:
    *   Başlat menüsüne "Sistem ortam değişkenlerini düzenle" yazın ve açın.
    *   "Ortam Değişkenleri" butonuna tıklayın.
    *   "Sistem değişkenleri" veya "Kullanıcı değişkenleri" altında **Yeni** butonuna basın.
    *   **Değişken adı**: `OLLAMA_HOST`
    *   **Değişken değeri**: `0.0.0.0`
    *   Tamam diyerek kaydedin.
3.  **Ollama'yı Başlatın**: Uygulamayı tekrar açın.
4.  **Modeli İndirin**: PowerShell'i açıp şu komutu girin:
    ```powershell
    ollama pull gemma3:4b
    ```

### 🐧 Adım 2: Linux Tarafı (Beden Kurulumu)
Linux terminalinde gerekli kütüphaneleri kurun:

```bash
sudo apt update
pip install dronekit dronekit-sitl ollama
```

### 🔗 Adım 3: Bağlantı Ayarları
`atmaca_v3.5.py` dosyasını açın ve IP adreslerini kendi ağınıza göre düzenleyin:

```python
# Windows bilgisayarınızın yerel IP adresi (örn: 192.168.1.164)
WINDOWS_IP = '192.168.1.164'   

# Drone bağlantı adresi (SITL için genellikle tcp:127.0.0.1:5762)
DRONE_CONNECTION = 'tcp:127.0.0.1:5762' 
```

## 🎮 Nasıl Kullanılır?
1.  Önce simülasyonu veya drone'u başlatın.
2.  Kodu çalıştırın: `python atmaca_v3.5.py`
3.  Ekrana `👨‍✈️ EMRİNİZ:` yazısı gelince komut verin:
    *   *"10 metre yüksel"*
    *   *"Kuzeye doğru 50 metre git"*
    *   *"Eve dön"*

---

## 🎓 İleri Seviye Eğitimler / Advanced Trainings

Bu projenin temellerini ve daha fazlasını öğrenmek için **Softivation Akademi** üzerindeki eğitimlerimi inceleyebilirsiniz:

| Eğitim / Course | Açıklama / Description |
| :--- | :--- |
| 🧠 [**Yapay Zeka ve İHA Simülasyon Eğitimi**](https://www.softivation.com/egitim/yapay-zeka-ve-iha-simulasyon-egitimi?programId=1e0ec9aa-57a0-4f81-a841-dee4a2aceca3) | Bu projenin mimarisini, LLM entegrasyonunu ve simülasyon ortamlarını sıfırdan kurmayı öğrenin. |
| 🐍 [**Python ile Sıfırdan İHA Kontrolü**](https://www.softivation.com/egitim/python-ile-sifirdan-iha-kontrolu-egitimi?programId=fe2d9172-d3d5-474b-972b-b3bcf88f35cb) | DroneKit kütüphanesini kullanarak otonom uçuş algoritmaları geliştirmeyi öğrenin. |
| 🚁 [**Sıfırdan Mission Planner Eğitimi**](https://www.softivation.com/egitim/sifirdan-mission-planner-egitimi?programId=22765afa-9006-422e-a316-fc6818601026) | Yer kontrol istasyonu kullanımını ve görev planlamayı detaylarıyla öğrenin. |

👉 **Tüm Eğitimler İçin**: [softivation.com/egitimler](https://www.softivation.com/egitimler)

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
This project is designed to run on two main systems: **Windows (Brain)** and **Linux (Body)**.

*   **BRAIN (Windows - Host)**:
    *   **Hardware**: RTX 2060 (6GB VRAM) or better.
    *   **Software**: Ollama.
    *   **Model**: `gemma3:4b` (Google's new, fast, and smart model).
    *   **Role**: Processing user commands and converting them to JSON.
*   **BODY (Linux VM - Guest)**:
    *   **Software**: Python 3.8, DroneKit.
    *   **Role**: Managing the simulation and executing commands from the Brain.

```mermaid
graph TD
    User["👤 User (Command)"] -->|1. Text: 'Take off'| Python["🐍 Atmaca Script (Linux VM)"]
    Python -->|2. Request - HTTP| AI["🧠 AI Model (Windows Host)"]
    AI -->|3. Decision: 'takeoff 10m'| Python
    Python -->|4. Action - Mavlink| Drone["🚁 Drone (SITL/Real)"]
    Drone -->|5. Telemetry| Python
```

## 🚀 Detailed Installation Guide

> [!TIP]
> **⚡ Quick Start (Recommended)**: 
> Want to test the project immediately without dealing with all these installations?
> You can get the ready-to-run virtual machine (Ubuntu 20.04, DroneKit, ArduPilot, Python) here:
> 👉 [**Softivation - Virtual Machine for AI and UAV Simulation**](https://www.softivation.com/urunler/yapay-zeka-ve-iha-sim%C3%BClasyon-i%C3%A7in-sanal-makine-kopyas%C4%B1)

### 🛠️ Step 1: Windows Side (Brain Setup)
We need to expose Ollama to the network so the Virtual Machine can access it.

1.  **Quit Ollama**: Right-click the icon in the system tray and select "Quit".
2.  **Add Environment Variable**:
    *   Search for "Edit the system environment variables" in Start menu.
    *   Click "Environment Variables".
    *   Under "System variables" or "User variables", click **New**.
    *   **Variable name**: `OLLAMA_HOST`
    *   **Variable value**: `0.0.0.0`
    *   Save and close.
3.  **Start Ollama**: Open the application again.
4.  **Pull Model**: Open PowerShell and run:
    ```powershell
    ollama pull gemma3:4b
    ```

### 🐧 Step 2: Linux Side (Body Setup)
Install the required libraries in your Linux terminal:

```bash
sudo apt update
pip install dronekit dronekit-sitl ollama
```

### 🔗 Step 3: Connection Settings
Open `atmaca_v3.5.py` and configure the IP addresses:

```python
# Your Windows PC local IP address (e.g., 192.168.1.164)
WINDOWS_IP = '192.168.1.164'   

# Drone connection string
DRONE_CONNECTION = 'tcp:127.0.0.1:5762' 
```

## 🎮 Usage
1.  Start your drone or simulation.
2.  Run the script: `python atmaca_v3.5.py`
3.  Enter commands when prompted:
    *   *"Takeoff to 10 meters"*
    *   *"Go 50 meters North"*
    *   *"Return to home"*

---
---
*Developed by [Furkan Işıkay](https://furkanisikay.com.tr)*
