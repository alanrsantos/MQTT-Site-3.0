import time
import paho.mqtt.client as mqtt
import serial

# ==========================================
# 1. CONFIGURAÇÕES INICIAIS
# ==========================================
PORTA_SERIAL = 'COM4'          # Ajustar conforme a porta do Arduino
BAUD_RATE = 9600

BROKER_MQTT = 'broker.hivemq.com'
PORTA_MQTT = 1883

TOPICO = 'alan_rodrigues_led/arduino'

# ==========================================
# 2. CONEXÃO COM O ARDUINO
# ==========================================
try:
    arduino = serial.Serial(PORTA_SERIAL, BAUD_RATE, timeout=1)
    time.sleep(2)

    print("=" * 45)
    print("[HARDWARE] Arduino conectado com sucesso!")
    print(f"[HARDWARE] Porta Serial: {PORTA_SERIAL}")
    print("=" * 45)

except Exception as erro:
    print(f"[ERRO HARDWARE] {erro}")
    exit()

# ==========================================
# 3. DESCRIÇÃO DOS COMANDOS
# ==========================================

COMANDOS = {
    "1": "Ligar LED Verde",
    "2": "Desligar LED Verde",

    "3": "Ligar LED Amarelo",
    "4": "Desligar LED Amarelo",

    "5": "Ligar LED Vermelho",
    "6": "Desligar LED Vermelho"
}

# ==========================================
# 4. CALLBACK DE CONEXÃO
# ==========================================

def ao_conectar(client, userdata, flags, rc, properties=None):

    if rc == 0:

        print("\n" + "=" * 45)
        print(" MQTT CONECTADO COM SUCESSO ")
        print("=" * 45)

        client.subscribe(TOPICO)

        print(f"[MQTT] Tópico inscrito: {TOPICO}")
        print("[STATUS] Aguardando comandos do Site...")

    else:

        print(f"[ERRO MQTT] Código de retorno: {rc}")

# ==========================================
# 5. CALLBACK DE RECEBIMENTO
# ==========================================

def ao_receber_mensagem(client, userdata, msg):

    comando = msg.payload.decode("utf-8").strip()

    if comando == "":
        return

    print("\n------------------------------------------")
    print(f"[MQTT] Comando recebido: {comando}")

    if comando in COMANDOS:

        arduino.write(comando.encode())

        print(f"[HARDWARE] {COMANDOS[comando]}")

    else:

        print(f"[AVISO] Comando inválido: {comando}")

# ==========================================
# 6. CLIENTE MQTT
# ==========================================

cliente = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2
)

cliente.on_connect = ao_conectar
cliente.on_message = ao_receber_mensagem

print(f"\n[STATUS] Conectando ao Broker MQTT...")
print(f"[BROKER] {BROKER_MQTT}:{PORTA_MQTT}")

cliente.connect(
    BROKER_MQTT,
    PORTA_MQTT,
    60
)

# ==========================================
# 7. LOOP PRINCIPAL
# ==========================================

try:

    cliente.loop_forever()

except KeyboardInterrupt:

    print("\n")
    print("=" * 45)
    print("[STATUS] Programa encerrado.")
    print("=" * 45)

finally:

    arduino.close()

    print("[HARDWARE] Porta Serial fechada.")