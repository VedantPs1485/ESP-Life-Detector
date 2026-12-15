# ESP Life Detector v1

**Sensorless Wi-Fi Movement Detection using ESP8266 and Python**

ESP Life Detector is an experimental project that attempts to detect movement-related changes in the surrounding Wi-Fi environment using an ESP8266 NodeMCU and play sound effects through a Windows PC.

It does not use a camera, PIR sensor, or other physical motion sensor.

## Project Overview

The ESP8266 connects wirelessly to a Wi-Fi router and continuously measures the received Wi-Fi signal strength (RSSI).

The ESP8266 sends these measurements to a Windows PC through USB serial communication.

A Python application running on the PC analyzes the readings and plays an audio file when a sufficiently large signal fluctuation is detected.

**Project tagline:** No Camera. No Motion Sensor. Just Wi-Fi Experiments.

## Hardware Requirements

- NodeMCU ESP8266 (ESP-12E).
- Windows 10 PC.
- USB data cable.
- 2.4 GHz Wi-Fi router.
- PC speakers or headphones.

No additional sensors are required.

## Software Requirements

- Arduino IDE.
- Python 3.
- PySerial.
- Pygame.

## Project Architecture

```text
       Wi-Fi Router
             |
             | Wireless Connection
             |
       ESP8266 NodeMCU
             |
             | USB Serial
             |
       Windows 10 PC
             |
        Python CLI
             |
      RSSI Analysis
             |
       Sound Playback
             |
        PC Speakers
```

## Project Structure

```text
ESP_Life_Detector/
│
├── firmware/
│   └── ESP_Life_Detector.ino
│
├── pc/
│   └── life_detector_cli.py
│
└── sounds/
    └── life_detected.mp3
```

## How It Works

### 1. Wi-Fi Connection

The ESP8266 connects to the configured 2.4 GHz Wi-Fi network.

### 2. RSSI Monitoring

The firmware measures the received Wi-Fi signal strength using:

```cpp
WiFi.RSSI();
```

Measurements are collected approximately every 300 milliseconds.

### 3. Serial Communication

The ESP8266 sends RSSI readings to the PC using USB serial communication at 115200 baud.

Example:

```text
RSSI,1200,-55
RSSI,1500,-54
RSSI,1800,-58
```

### 4. Python Analysis

The Python application:

- Receives RSSI readings.
- Collects initial readings for calibration.
- Calculates a baseline signal strength.
- Monitors fluctuations.
- Checks whether changes exceed the configured threshold.
- Applies a cooldown to reduce repeated alerts.

### 5. Sound Playback

When the detection conditions are met, Python plays the configured audio file.

Example console output:

```text
[!!!] MOVEMENT-LIKE WIFI CHANGE
[!!!] I SENSED LIFE!
```

## Installation

### Step 1: Install Python Dependencies

Open CMD:

```cmd
py -m pip install pyserial pygame
```

### Step 2: Configure Wi-Fi

Open:

```text
firmware/ESP_Life_Detector.ino
```

Replace:

```cpp
const char* WIFI_SSID = "YOUR_WIFI_NAME";
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD";
```

With your Wi-Fi credentials.

### Step 3: Upload Firmware

Configure Arduino IDE:

| Setting | Value |
|---|---|
| Board | NodeMCU 1.0 (ESP-12E Module) |
| Port | COM12 |
| Upload Speed | 115200 |
| Serial Baud | 115200 |

Upload the firmware.

### Step 4: Add Sound Effects

Place your downloaded audio file inside:

```text
sounds/life_detected.mp3
```

### Step 5: Start the Python Application

Open CMD inside the project directory:

```cmd
py pc\life_detector_cli.py --port COM12 --sound "sounds\life_detected.mp3"
```

## Configuration

The Python application supports a configurable detection threshold.

Default threshold:

```text
4.5 dB
```

Example:

```cmd
py pc\life_detector_cli.py --port COM12 --sound "sounds\life_detected.mp3" --threshold 3
```

Lower thresholds make the detector more sensitive to signal fluctuations but can increase false alerts.

Higher thresholds reduce sensitivity.

## Current Features

- ESP8266 Wi-Fi connectivity.
- Continuous RSSI monitoring.
- USB serial communication.
- Automatic initial calibration.
- Basic signal fluctuation analysis.
- Configurable detection threshold.
- Audio playback through PC speakers.
- Detection cooldown.
- Wi-Fi reconnection attempts.

## Limitations

This is an experimental RSSI-based system.

It does not implement Wi-Fi Channel State Information (CSI).

RSSI changes can result from:

- Human movement.
- Wi-Fi interference.
- Router activity.
- Changes in signal propagation.
- Other environmental disturbances.

Consequently, the system cannot reliably identify human presence or distinguish people from other sources of signal variation.

It may also fail to detect movement when RSSI remains stable.

## Future Development

Planned improvements:

- Improved signal analysis.
- Better movement fluctuation detection.
- False-positive reduction.
- Multiple sound effects.
- Customizable audio announcements.
- Adjustable detection sensitivity.
- Python CLI improvements.
- Detection event logging.
- Better Wi-Fi monitoring.

## Project Identity

**Name:** ESP Life Detector

**Version:** v1.0

**Platform:** ESP8266 + Windows 10 + Python

**Detection Technology:** Wi-Fi RSSI fluctuation analysis

**Communication:** USB Serial

**Audio Output:** Windows PC speakers

**Project Status:** Experimental

---

*ESP Life Detector is an independent experimental project exploring the possibility of detecting movement-related changes using ordinary Wi-Fi signal measurements without dedicated motion sensors.*
