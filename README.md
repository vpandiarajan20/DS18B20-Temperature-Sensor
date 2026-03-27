# Module DS18B20-Temperature-Sensor

A Viam modular sensor component for the DS18B20 1-Wire digital temperature sensor. Uses the `w1thermsensor` library to read temperature data via the Linux 1-Wire kernel interface (`/sys/bus/w1/devices/`).

Typically used with a Raspberry Pi or similar Linux SBC with the 1-Wire interface enabled.

## Models

This module provides the following model(s):

- [`viam:DS18B20-Temperature-Sensor:DS18B20`](viam_DS18B20-Temperature-Sensor_DS18B20.md) - Reads temperature in Celsius from a DS18B20 sensor on the 1-Wire bus
