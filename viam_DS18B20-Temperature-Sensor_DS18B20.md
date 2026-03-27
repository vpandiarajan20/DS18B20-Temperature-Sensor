# Model viam:DS18B20-Temperature-Sensor:DS18B20

A Viam sensor component that reads temperature in Celsius from a DS18B20 digital temperature sensor connected via the 1-Wire bus.

## Requirements

The 1-Wire interface must be enabled on your device (e.g. on Raspberry Pi, add `dtoverlay=w1-gpio` to `/boot/config.txt`). The `w1thermsensor` library requires the `w1-gpio` and `w1-therm` kernel modules to be loaded.

## Configuration

```json
{
  "sensor_id": "<1-wire device id>"
}
```

### Attributes

| Name        | Type   | Inclusion | Description                                                                 |
|-------------|--------|-----------|-----------------------------------------------------------------------------|
| `sensor_id` | string | Optional  | The 1-Wire device ID of the sensor (e.g. `"28-0000012345ab"`). If omitted, the first sensor found on the bus is used. |

### Example Configuration

Auto-detect the first sensor on the bus:
```json
{}
```

Target a specific sensor:
```json
{
  "sensor_id": "28-0000012345ab"
}
```

## Readings

`get_readings` returns:

| Key                   | Type  | Description              |
|-----------------------|-------|--------------------------|
| `temperature_celsius` | float | Temperature in Celsius   |

## DoCommand

### `find_sensors`

Lists all DS18B20 sensors currently detected on the 1-Wire bus. Useful for finding the `sensor_id` to use in configuration.

```json
{ "command": "find_sensors" }
```

**Response:**

```json
{
  "sensors": [
    { "id": "28-0000012345ab", "temperature_celsius": 23.4 },
    { "id": "28-0000012345cd", "temperature_celsius": 24.1 }
  ]
}
```
