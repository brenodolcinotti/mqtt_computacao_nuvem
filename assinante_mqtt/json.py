import paho.mqtt.client as mqtt
import json

broker = "10.110.18.11"
port = 1883
topic = "sensor/temperatura"

def on_message(client, userdata, msg) :
    mensagem = msg.payload.decode()

    dados = json.loads(mensagem)

    print("----- DADOS RECEBIDOS -----")
    print(f"Sensor: {dados['sensor']}")
    print(f"Temperatura: {dados['temperatura']} {dados['unidade']}")
    print(f"Timestamp: {dados['timestamp']}")
    print("----------------------------\n")

cliente = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

cliente.connect(broker, port, 60)
cliente.subscribe(topic)

cliente.on_message = on_message
cliente.loop_forever()