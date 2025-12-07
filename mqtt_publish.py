import time
import paho.mqtt.client as mqtt

student_name = "T. Deepak"
unique_id = "42731015"
topic = "home/tdeepak-2025/sensor"

broker = "localhost"  # or your MQTT broker IP
port = 1883

client = mqtt.Client()
client.connect(broker, port)
client.loop_start()

temperature = 25
humidity = 60
motion = "no_motion"  # PIR extra sensor mock value

while True:
    client.publish(topic + "/temperature", temperature)
    client.publish(topic + "/humidity", humidity)
    client.publish(topic + "/motion", motion)

    print(f"Published -> Temp: {temperature}, Humidity: {humidity}, Motion: {motion}")
    
    # Change motion value every iteration to show updates
    motion = "motion_detected" if motion == "no_motion" else "no_motion"

    time.sleep(3)