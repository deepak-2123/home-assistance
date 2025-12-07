# Home Assistant + MQTT Integration (Assignment)

**Student Name:** T. Deepak  
**Register Number:** 42731015  
**Topic Used:** home/tdeepak-2025/sensor  

### 🔥 Published Sensors
- Temperature → 25°C
- Humidity → 60%
- PIR Motion Sensor (motion / no_motion)

### 🧠 Description
Python script publishes sensor data to MQTT broker (Mosquitto).
Home Assistant receives and displays these values in the dashboard.

### 📌 Files Included
- `mqtt_publish.py` → Code to publish sensor values
- `screenshots/` → Home Assistant + MQTT output

### 🛠 Tools Used
- Home Assistant
- Mosquitto MQTT Broker
- Python 3 (paho-mqtt library)

### ▶️ Run Commands

```bash
pip install paho-mqtt
mosquitto
python mqtt_publish.py
