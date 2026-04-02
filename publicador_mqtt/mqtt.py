import paho.mqtt.client as mqtt
import time
import random

broker = "10.110.18.11"
port = 1883
topic = "sensor/temperatura"

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

client.connect(broker, port, 60)

while True:
    temperatura = round(random.uniform(20, 30), 2)
    client.publish(topic, str(temperatura))
    print(f"Temperatura enviada: {temperatura} °C")
    time.sleep(2)