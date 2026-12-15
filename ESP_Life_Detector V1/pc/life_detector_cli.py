
import argparse
import os
import statistics
import sys
import time
from collections import deque

import serial
import pygame


BAUD_RATE = 115200

CALIBRATION_SECONDS = 8
RSSI_THRESHOLD = 4.5
REQUIRED_SAMPLES = 3
COOLDOWN_SECONDS = 8

def main():
    parser = argparse.ArgumentParser(
        description="ESP Life Detector - Wi-Fi movement experiment"
    )

    parser.add_argument("--port", default="COM12")
    parser.add_argument("--sound", required=True)
    parser.add_argument("--threshold", type=float,
                        default=RSSI_THRESHOLD)

    args = parser.parse_args()

    if not os.path.isfile(args.sound):
        print("[ERROR] Sound file not found:", args.sound)
        return

    try:
        pygame.mixer.init()
        pygame.mixer.music.load(args.sound)
    except Exception as error:
        print("[ERROR] Audio initialization failed:", error)
        return

    try:
        device = serial.Serial(
            args.port,
            BAUD_RATE,
            timeout=1
        )
    except serial.SerialException as error:
        print("[ERROR] Cannot open serial port:", error)
        print("Check COM port and close Arduino Serial Monitor.")
        return

    print("=" * 48)
    print("       ESP LIFE DETECTOR")
    print("=" * 48)
    print("Serial port:", args.port)
    print("Sound:", args.sound)
    print("Threshold:", args.threshold, "dB")
    print()
    print("[INFO] Waiting for ESP8266 Wi-Fi connection...")

    calibration = []
    recent = deque(maxlen=3)

    baseline = None
    consecutive = 0
    last_alert = 0
    latched = False

    print("[INFO] Keep the room still during calibration.")

    try:
        while True:
            line = device.readline().decode(
                "utf-8", errors="ignore"
            ).strip()

            if not line:
                continue

            if line.startswith("STATUS,"):
                print("[ESP]", line.split(",", 1)[1])
                continue

            if not line.startswith("RSSI,"):
                continue

            parts = line.split(",")

            if len(parts) != 3:
                continue

            try:
                rssi = int(parts[2])
            except ValueError:
                continue

            print(
                f"\r[WIFI] RSSI: {rssi:4d} dBm",
                end="",
                flush=True
            )

            if baseline is None:
                calibration.append(rssi)

                if len(calibration) >= (
                    CALIBRATION_SECONDS * 3
                ):
                    baseline = statistics.median(calibration)

                    print()
                    print(
                        f"[READY] Baseline: {baseline:.1f} dBm"
                    )
                    print("[READY] Monitoring movement...")
                continue

            recent.append(rssi)

            if len(recent) < 3:
                continue

            current = statistics.median(recent)
            difference = abs(current - baseline)

            if difference >= args.threshold:
                consecutive += 1
            else:
                consecutive = 0

                # Rearm after signal returns near baseline.
                if difference < args.threshold / 2:
                    latched = False

                # Slowly adapt to normal signal drift.
                if not latched:
                    baseline = (
                        baseline * 0.98 + current * 0.02
                    )

            if (
                consecutive >= REQUIRED_SAMPLES
                and not latched
            ):
                now = time.monotonic()

                if now - last_alert >= COOLDOWN_SECONDS:
                    print()
                    print()
                    print("[!!!] MOVEMENT-LIKE WIFI CHANGE")
                    print("[!!!] I SENSED LIFE!")
                    
                    try:
                        if not pygame.mixer.music.get_busy():
                            pygame.mixer.music.play()
                    except pygame.error as error:
                        print("[AUDIO ERROR]", error)

                    last_alert = now
                    latched = True

                consecutive = 0

    except KeyboardInterrupt:
        print("\n[INFO] Detector stopped.")

    finally:
        device.close()
        pygame.mixer.quit()


if __name__ == "__main__":
    main()
