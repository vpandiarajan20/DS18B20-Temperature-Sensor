from typing import (Any, ClassVar, Dict, Mapping, Optional, Sequence, Tuple)

from typing_extensions import Self
from viam.components.sensor import *
from viam.proto.app.robot import ComponentConfig
from viam.proto.common import Geometry, ResourceName
from viam.resource.base import ResourceBase
from viam.resource.easy_resource import EasyResource
from viam.resource.types import Model, ModelFamily
from viam.utils import SensorReading, ValueTypes

from w1thermsensor import W1ThermSensor, W1ThermSensorError


class Ds18b20(Sensor, EasyResource):
    MODEL: ClassVar[Model] = Model(
        ModelFamily("viam", "DS18B20-Temperature-Sensor"), "DS18B20"
    )

    @classmethod
    def new(
        cls, config: ComponentConfig, dependencies: Mapping[ResourceName, ResourceBase]
    ) -> Self:
        self = super().new(config, dependencies)
        self.reconfigure(config, dependencies)
        return self

    @classmethod
    def validate_config(
        cls, config: ComponentConfig
    ) -> Tuple[Sequence[str], Sequence[str]]:
        attrs = config.attributes.fields
        if "sensor_id" in attrs and not attrs["sensor_id"].string_value:
            raise ValueError("sensor_id must be a non-empty string if provided")
        return [], []

    def reconfigure(
        self, config: ComponentConfig, dependencies: Mapping[ResourceName, ResourceBase]
    ) -> None:
        attrs = config.attributes.fields
        sensor_id = attrs["sensor_id"].string_value if "sensor_id" in attrs else None
        if sensor_id:
            self.sensor = W1ThermSensor(sensor_id=sensor_id)
        else:
            self.sensor = W1ThermSensor()

    async def get_readings(
        self,
        *,
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs
    ) -> Mapping[str, SensorReading]:
        try:
            temp = self.sensor.get_temperature()
        except W1ThermSensorError as e:
            self.logger.error("Failed to read DS18B20 sensor: %s", e)
            raise
        return {"temperature_celsius": temp}

    async def do_command(
        self,
        command: Mapping[str, ValueTypes],
        *,
        timeout: Optional[float] = None,
        **kwargs
    ) -> Mapping[str, ValueTypes]:
        cmd = command.get("command")
        if cmd == "find_sensors":
            result = []
            for s in W1ThermSensor.get_available_sensors():
                try:
                    temp = s.get_temperature()
                except W1ThermSensorError:
                    temp = None
                result.append({"id": s.sensor_id, "temperature_celsius": temp})
            return {"sensors": result}
        raise ValueError(f"unsupported command: {cmd!r}")

    async def get_geometries(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None
    ) -> Sequence[Geometry]:
        return []
