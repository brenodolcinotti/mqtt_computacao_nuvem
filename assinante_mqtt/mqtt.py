import paho.mqtt.client as mqtt

broker = "10.110.18.11"
port = 1883
topic = "sensor/temperatura"

def on_message (client, userdata, msg) :
    print(f"Mensagem recebida: {msg.topic} -> {msg.payload.decode()}")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

client.connect(broker, port, 60)

client.subscribe(topic)

client.on_message = on_message

client.loop_forever()