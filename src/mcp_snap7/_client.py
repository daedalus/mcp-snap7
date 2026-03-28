import json
from typing import Any

import snap7


class Snap7Client:
    def __init__(self) -> None:
        self._client = snap7.client.Client()
        self._connected = False

    def connect(self, address: str, rack: int, slot: int, tcp_port: int) -> str:
        try:
            self._client.connect(address, rack, slot, tcp_port)
            self._connected = True
            return f"Connected to {address} (rack={rack}, slot={slot}, port={tcp_port})"
        except Exception as e:
            return f"Connection failed: {str(e)}"

    def disconnect(self) -> str:
        try:
            if self._connected:
                self._client.disconnect()
                self._connected = False
            return "Disconnected"
        except Exception as e:
            return f"Disconnect failed: {str(e)}"

    def get_connected(self) -> bool:
        try:
            return self._client.get_connected()
        except Exception:
            return False

    def _hex_to_bytearray(self, hex_string: str) -> bytearray:
        if hex_string.startswith("0x"):
            hex_string = hex_string[2:]
        return bytearray(bytes.fromhex(hex_string))

    def _data_to_hex(self, data: bytearray | bytes) -> str:
        return bytes(data).hex()

    def db_read(self, db_number: int, start: int, size: int) -> str:
        try:
            data = self._client.db_read(db_number, start, size)
            return self._data_to_hex(data)
        except Exception as e:
            raise RuntimeError(f"DB read failed: {str(e)}")

    def db_write(self, db_number: int, start: int, data: str) -> str:
        try:
            data_bytes = self._hex_to_bytearray(data)
            self._client.db_write(db_number, start, data_bytes)
            return f"Written {len(data_bytes)} bytes to DB{db_number}"
        except Exception as e:
            raise RuntimeError(f"DB write failed: {str(e)}")

    def mb_read(self, start: int, size: int) -> str:
        try:
            data = self._client.mb_read(start, size)
            return self._data_to_hex(data)
        except Exception as e:
            raise RuntimeError(f"MB read failed: {str(e)}")

    def mb_write(self, start: int, data: str) -> str:
        try:
            data_bytes = self._hex_to_bytearray(data)
            self._client.mb_write(start, len(data_bytes), data_bytes)
            return f"Written {len(data_bytes)} bytes to MB"
        except Exception as e:
            raise RuntimeError(f"MB write failed: {str(e)}")

    def tm_read(self, start: int, size: int) -> str:
        try:
            data = self._client.tm_read(start, size)
            return self._data_to_hex(data)
        except Exception as e:
            raise RuntimeError(f"TM read failed: {str(e)}")

    def tm_write(self, start: int, data: str) -> str:
        try:
            data_bytes = self._hex_to_bytearray(data)
            self._client.tm_write(start, len(data_bytes), data_bytes)
            return f"Written {len(data_bytes)} bytes to TM"
        except Exception as e:
            raise RuntimeError(f"TM write failed: {str(e)}")

    def ct_read(self, start: int, size: int) -> str:
        try:
            data = self._client.ct_read(start, size)
            return self._data_to_hex(data)
        except Exception as e:
            raise RuntimeError(f"CT read failed: {str(e)}")

    def ct_write(self, start: int, data: str) -> str:
        try:
            data_bytes = self._hex_to_bytearray(data)
            self._client.ct_write(start, len(data_bytes), data_bytes)
            return f"Written {len(data_bytes)} bytes to CT"
        except Exception as e:
            raise RuntimeError(f"CT write failed: {str(e)}")

    def eb_read(self, start: int, size: int) -> str:
        try:
            data = self._client.eb_read(start, size)
            return self._data_to_hex(data)
        except Exception as e:
            raise RuntimeError(f"EB read failed: {str(e)}")

    def eb_write(self, start: int, data: str) -> str:
        try:
            data_bytes = self._hex_to_bytearray(data)
            self._client.eb_write(start, len(data_bytes), data_bytes)
            return f"Written {len(data_bytes)} bytes to EB"
        except Exception as e:
            raise RuntimeError(f"EB write failed: {str(e)}")

    def ab_read(self, start: int, size: int) -> str:
        try:
            data = self._client.ab_read(start, size)
            return self._data_to_hex(data)
        except Exception as e:
            raise RuntimeError(f"AB read failed: {str(e)}")

    def ab_write(self, start: int, data: str) -> str:
        try:
            data_bytes = self._hex_to_bytearray(data)
            self._client.ab_write(start, data_bytes)
            return f"Written {len(data_bytes)} bytes to AB"
        except Exception as e:
            raise RuntimeError(f"AB write failed: {str(e)}")

    def get_cpu_info(self) -> dict[str, Any]:
        try:
            info = self._client.get_cpu_info()
            return {
                "module_type": info.ModuleType,
                "serial_number": info.SerialNumber,
                "as_name": info.ASName,
                "module_name": info.ModuleName,
                "copyright": info.Copyright,
            }
        except Exception as e:
            raise RuntimeError(f"Get CPU info failed: {str(e)}")

    def get_cpu_state(self) -> str:
        try:
            return self._client.get_cpu_state()
        except Exception as e:
            raise RuntimeError(f"Get CPU state failed: {str(e)}")

    def get_protection(self) -> dict[str, Any]:
        try:
            protection = self._client.get_protection()
            return {
                "protection_level": protection.szl_protection.SZLProtection,
            }
        except Exception as e:
            raise RuntimeError(f"Get protection failed: {str(e)}")

    def plc_cold_start(self) -> str:
        try:
            self._client.plc_cold_start()
            return "Cold start command sent"
        except Exception as e:
            raise RuntimeError(f"Cold start failed: {str(e)}")

    def plc_hot_start(self) -> str:
        try:
            self._client.plc_hot_start()
            return "Hot start command sent"
        except Exception as e:
            raise RuntimeError(f"Hot start failed: {str(e)}")

    def plc_stop(self) -> str:
        try:
            self._client.plc_stop()
            return "Stop command sent"
        except Exception as e:
            raise RuntimeError(f"Stop failed: {str(e)}")

    def get_error_text(self, error_code: int) -> str:
        return self._client.error_text(error_code)

    def get_status(self) -> str:
        return json.dumps(
            {
                "connected": self.get_connected(),
            }
        )
