import paho.mqtt.client as mqtt
import time
import random
import json

broker = "10.110.18.11"
port = 1883
topic = "sensor/temperatura"

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

client.connect(broker, port, 60)

while True:
    dados = {
        "sensor": "sensor01",
        "temperatura": round(random.uniform(20, 30), 2),
        "unidade": "C",
        "timestamp": time.time(),
    }

    mensagem = json.dumps(dados)

    client.publish(topic, mensagem)

    print(f"Enviado: {mensagem}")

    time.sleep(2)