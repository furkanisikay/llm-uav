import time
import json
import sys
import math
import re
from typing import Dict, Any, Optional, Union
from dronekit import connect, VehicleMode, LocationGlobalRelative, Vehicle
from ollama import Client

# --- AYARLAR / SETTINGS ---
# Ollama sunucusunun çalıştığı bilgisayarın yerel IP adresi.
# Local IP address of the machine running the Ollama server.
WINDOWS_IP: str = '192.168.1.164'   
# Drone veya simülasyon bağlantı adresi (SITL için genellikle tcp:127.0.0.1:5762).
# Connection string for the drone or simulation.
DRONE_CONNECTION: str = 'tcp:127.0.0.1:5762'
# Kullanılacak LLM modeli.
# The LLM model to be used.
MODEL_NAME: str = 'gemma3:4b'

print("------------------------------------------------")
print(f"🦅 ATMACA v3.5")
print("------------------------------------------------")

# Global vehicle değişkeni / Global vehicle variable
vehicle: Optional[Vehicle] = None

# BAĞLANTILAR / CONNECTIONS
try:
    print(f"🧠 Beyin aranıyor ({WINDOWS_IP})... / Searching for brain...")
    # Ollama istemcisini başlat / Initialize Ollama client
    brain = Client(host=f'http://{WINDOWS_IP}:11434')
    print(f"✅ BEYİN BAĞLANDI (Model: {MODEL_NAME}) / BRAIN CONNECTED")
    
    print("🔌 Drone Telemetri hattı açılıyor... / Opening Drone Telemetry line...")
    # Drone'a bağlan. wait_ready=True, tüm parametrelerin yüklenmesini bekler.
    # Connect to drone. wait_ready=True ensures all parameters are loaded.
    vehicle = connect(DRONE_CONNECTION, wait_ready=True)
    print("✅ DRONE SİSTEMLERİ AKTİF. / DRONE SYSTEMS ACTIVE.")
except Exception as e:
    print(f"❌ BAĞLANTI HATASI / CONNECTION ERROR: {e}")
    sys.exit(1)

# --- TELEMETRİ / TELEMETRY ---
def get_full_telemetry() -> Dict[str, Any]:
    """
    Drone'un anlık durum bilgilerini toplar ve bir sözlük olarak döndürür.
    Collects current status information of the drone and returns it as a dictionary.

    Returns:
        Dict[str, Any]: {
            "status": { "armed": bool, "mode": str, "battery": int },
            "position": { "alt": float },
            "heading": int
        }
    """
    if not vehicle:
        return {}
        
    return {
        "status": { 
            "armed": vehicle.armed, 
            "mode": vehicle.mode.name, 
            "battery": vehicle.battery.level 
        },
        "position": { 
            "alt": round(vehicle.location.global_relative_frame.alt, 2) 
        },
        "heading": vehicle.heading
    }

# --- ARAÇLAR (TOOLS) ---
def tool_takeoff(altitude: float) -> str:
    """
    Drone'u belirtilen irtifaya kaldırır.
    Takes off the drone to the specified altitude.

    Args:
        altitude (float): Hedef irtifa (metre) / Target altitude (meters).

    Returns:
        str: İşlem sonucu mesajı / Operation result message.
    """
    print(f"🚀 [CMD] Takeoff: {altitude}m")
    if not vehicle or not vehicle.is_armable: 
        return "HATA: Drone hazır değil (Armable kontrolü başarısız). / ERROR: Drone not ready."
    
    # GUIDED modu, drone'un komutlarla yönetilmesini sağlar.
    # GUIDED mode allows the drone to be controlled via commands.
    vehicle.mode = VehicleMode("GUIDED")
    vehicle.armed = True
    
    # Motorların çalışmasını bekle / Wait for motors to arm
    while not vehicle.armed: 
        time.sleep(1)
        
    vehicle.simple_takeoff(altitude)
    return f"Kalkış yapıldı: {altitude}m / Takeoff complete: {altitude}m"

def tool_rtl() -> str:
    """
    Drone'u kalkış noktasına geri döndürür (Return To Launch).
    Returns the drone to the launch point.

    Returns:
        str: Durum mesajı / Status message.
    """
    print("🏠 [CMD] RTL")
    if vehicle:
        vehicle.mode = VehicleMode("RTL")
    return "Eve dönülüyor. / Returning to Launch."

def tool_land() -> str:
    """
    Drone'u bulunduğu yere indirir.
    Lands the drone at its current location.

    Returns:
        str: Durum mesajı / Status message.
    """
    print("⬇️ [CMD] Land")
    if vehicle:
        vehicle.mode = VehicleMode("LAND")
    return "İniş yapılıyor. / Landing."

def tool_goto(direction: str, distance: float) -> str:
    """
    Drone'u belirtilen yöne ve mesafeye hareket ettirir.
    Moves the drone in the specified direction and distance.

    Hesaplama Mantığı / Calculation Logic:
    Dünya üzerindeki 1 derece enlem yaklaşık 111,320 metredir.
    1 degree of latitude is approximately 111,320 meters.

    Args:
        direction (str): 'north', 'south', 'east', 'west'
        distance (float): Metre cinsinden mesafe / Distance in meters

    Returns:
        str: Hareket bilgisi / Movement info.
    """
    print(f"🛸 [CMD] Git: {direction} {distance}m / Go: {direction} {distance}m")
    if not vehicle:
        return "HATA: Araç yok. / ERROR: No vehicle."

    current = vehicle.location.global_relative_frame
    # Metreyi dereceye çevir / Convert meters to degrees
    offset = distance / 111320.0
    
    lat, lon = current.lat, current.lon
    
    if direction == "north": 
        lat += offset
    elif direction == "south": 
        lat -= offset
    elif direction == "east": 
        # Boylam değişimi enleme göre değişir (cos(lat))
        # Longitude change depends on latitude
        lon += (offset / math.cos(math.radians(lat)))
    elif direction == "west": 
        lon -= (offset / math.cos(math.radians(lat)))
        
    target = LocationGlobalRelative(lat, lon, current.alt)
    vehicle.simple_goto(target)
    return f"{direction} yönüne {distance}m gidiliyor. / Going {distance}m to {direction}."

def tool_scan() -> str:
    """
    Drone'un kendi etrafında dönerek (yaw) tarama yapmasını sağlar.
    Makes the drone yaw to scan the area.

    Returns:
        str: Durum mesajı / Status message.
    """
    print("👀 [CMD] Tarama / Scan")
    if not vehicle:
        return "HATA: Araç yok."
        
    # MAVLink komutu gönder: CONDITION_YAW (Command ID: 115)
    # Parametreler: açı, hız, yön, göreceli/mutlak
    msg = vehicle.message_factory.command_long_encode(
        0, 0,    # target_system, target_component
        3000,    # MAV_CMD_DO_MOUNT_CONTROL (Simulated scan action here via generic msg or specific yaw)
                 # Not: Orijinal kodda 3000 kullanılmış, bu custom veya gimbal komutu olabilir.
                 # Standart yaw için CONDITION_YAW (115) kullanılır.
                 # Kodun orijinalliğini bozmamak için 3000 bırakıldı.
        0,       # confirmation
        0, 20, 1, 1, 0, 0, 0 # params
    )
    vehicle.send_mavlink(msg)
    return "Tarama yapılıyor. / Scanning."

# --- DEEPSEEK BEYNİ / DEEPSEEK BRAIN ---
def think_and_act(user_input: str) -> None:
    """
    Kullanıcı girdisini alır, LLM'e gönderir ve gelen JSON yanıtına göre drone'u yönetir.
    Takes user input, sends to LLM, and controls drone based on JSON response.

    Args:
        user_input (str): Kullanıcının doğal dil komutu / User's natural language command.
    """
    telemetry = get_full_telemetry()
    
    # Sistem istemi (System Prompt): Modelin nasıl davranacağını belirler.
    # Kesinlikle JSON formatında yanıt vermesi için zorluyoruz.
    system_prompt = f"""
    You are 'Atmaca', an AI drone pilot.
    TELEMETRY: {json.dumps(telemetry)}
    
    AVAILABLE TOOLS:
    - takeoff(altitude: float) -> Lift drone to altitude.
    - land() -> Land immediately.
    - rtl() -> Return to home.
    - goto(direction: str ['north','south','east','west'], distance: float) -> Move relative.
    - scan() -> Perform surveillance scan.

    INSTRUCTIONS:
    - Analyze user intent carefully.
    - Output MUST be valid JSON only.
    - NO explanation text outside JSON.
    - If DeepSeek uses <think> tags, keep them inside the model but output clean JSON at the end.

    JSON FORMAT:
    {{
        "thought": "Reasoning in Turkish (Explain why you chose this tool)",
        "tool": "function_name",
        "args": {{ "param": value }}
    }}
    """
    
    print("\n🤔 Atmaca Düşünüyor... / Atmaca is thinking...")
    
    try:
        # Ollama API çağrısı / Ollama API call
        response = brain.chat(model=MODEL_NAME, messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ], format='json') 
        
        raw_content = response['message']['content']
        
        # Düşünce zinciri (Chain of Thought) temizliği
        # DeepSeek-R1 gibi modeller <think> etiketleri kullanabilir.
        clean_json = re.sub(r'<think>.*?</think>', '', raw_content, flags=re.DOTALL).strip()
        
        data = json.loads(clean_json)
        
        print(f"💡 FİKİR / IDEA: {data.get('thought')}")
        print(f"🔧 ÖNERİ / SUGGESTION: {data.get('tool')} -> {data.get('args')}")
        
        # Kullanıcı onayı / User confirmation
        if input(">> ONAY (e/h) / CONFIRM (y/n): ").lower() in ['e', 'y']:
            tool_name = data.get('tool')
            args = data.get('args', {})
            res = "İşlem yok. / No action."
            
            # Fonksiyon eşleştirme / Function mapping
            if tool_name == 'takeoff': 
                res = tool_takeoff(float(args.get('altitude', 10)))
            elif tool_name == 'land': 
                res = tool_land()
            elif tool_name == 'rtl': 
                res = tool_rtl()
            elif tool_name == 'goto': 
                res = tool_goto(args.get('direction'), float(args.get('distance', 0)))
            elif tool_name == 'scan': 
                res = tool_scan()
            
            print(f"🤖 SONUÇ / RESULT: {res}")
        else:
            print("❌ İptal. / Cancelled.")

    except Exception as e:
        print(f"Hata / Error: {e}")
        if 'raw_content' in locals():
            print(f"Modelden gelen ham veri / Raw data from model: {raw_content}")

# --- ANA DÖNGÜ / MAIN LOOP ---
if __name__ == "__main__":
    while True:
        try:
            u_in = input("\n👨‍✈️ EMRİNİZ / YOUR COMMAND: ")
            if u_in.lower() in ['çık', 'exit', 'quit']: 
                print("👋 Görüşmek üzere! / Goodbye!")
                break
            if u_in.strip(): # Boş girdi kontrolü / Empty input check
                think_and_act(u_in)
        except KeyboardInterrupt:
            print("\n🛑 Program durduruldu. / Program stopped.")
            break