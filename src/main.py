import asyncio
from viam.module.module import Module
from models.DS18B20 import Ds18b20


if __name__ == '__main__':
    asyncio.run(Module.run_from_registry())
