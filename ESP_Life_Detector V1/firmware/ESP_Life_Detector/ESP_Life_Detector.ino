
#include <ESP8266WiFi.h>

// =====================================
// ESP LIFE DETECTOR
// Sensorless Wi-Fi RSSI experiment
// =====================================

const char* WIFI_SSID = "YOUR_WIFI_NAME";
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD";

const unsigned long SAMPLE_INTERVAL = 300;

unsigned long lastSample = 0;
unsigned long lastReconnectAttempt = 0;

void connectWiFi() {
  Serial.println("STATUS,CONNECTING");

  WiFi.mode(WIFI_STA);
  WiFi.persistent(false);
  WiFi.setAutoReconnect(true);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
}

void setup() {
  Serial.begin(115200);
  delay(500);

  Serial.println();
  Serial.println("ESP LIFE DETECTOR");
  Serial.println("BOOT");

  connectWiFi();
}

void loop() {
  unsigned long now = millis();

  if (WiFi.status() != WL_CONNECTED) {
    if (now - lastReconnectAttempt >= 10000) {
      lastReconnectAttempt = now;
      Serial.println("STATUS,DISCONNECTED");
      WiFi.disconnect();
      WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
    }
    delay(10);
    return;
  }

  if (now - lastSample >= SAMPLE_INTERVAL) {
    lastSample = now;

    int rssi = WiFi.RSSI();

    Serial.print("RSSI,");
    Serial.print(now);
    Serial.print(",");
    Serial.println(rssi);
  }

  delay(5);
}
