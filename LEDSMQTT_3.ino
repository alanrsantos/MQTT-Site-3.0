// CONTROLE DE 3 LEDs + POTENCIÔMETRO VIA SERIAL
// Projeto IoT - Arduino + Python + HiveMQ

// Definição dos pinos
const int LED_VERDE = 10;
const int LED_AMARELO = 11;
const int LED_VERMELHO = 12;
const int POT = A1;

// Variáveis do potenciômetro
int valorPot = 0;
int ultimoValor = -1;

// Configuração Inicial

void setup()
{
    pinMode(LED_VERDE, OUTPUT);
    pinMode(LED_AMARELO, OUTPUT);
    pinMode(LED_VERMELHO, OUTPUT);

    digitalWrite(LED_VERDE, LOW);
    digitalWrite(LED_AMARELO, LOW);
    digitalWrite(LED_VERMELHO, LOW);

    Serial.begin(9600);
}

// Loop Principal

void loop()
{
    // Recebe comandos dos LEDs

    if (Serial.available() > 0)
    {
        char comando = Serial.read();

        switch (comando)
        {
            case '1':
                digitalWrite(LED_VERDE, HIGH);
                break;

            case '2':
                digitalWrite(LED_VERDE, LOW);
                break;

            case '3':
                digitalWrite(LED_AMARELO, HIGH);
                break;

            case '4':
                digitalWrite(LED_AMARELO, LOW);
                break;

            case '5':
                digitalWrite(LED_VERMELHO, HIGH);
                break;

            case '6':
                digitalWrite(LED_VERMELHO, LOW);
                break;

            default:
                break;
        }
    }

    // Leitura do potenciômetro

    valorPot = analogRead(POT);

    // Envia somente quando houver mudança
    if (abs(valorPot - ultimoValor) > 2)
    {
        Serial.print("P:");
        Serial.println(valorPot);
        ultimoValor = valorPot;
    }

    delay(50);
}