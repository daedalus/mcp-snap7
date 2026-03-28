from unittest.mock import MagicMock

import pytest


class TestSnap7Client:
    def test_connect_success(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        client = Snap7Client()
        result = client.connect("192.168.1.1", 0, 1, 102)
        assert "Connected to 192.168.1.1" in result
        mock_snap7_client.connect.assert_called_once_with("192.168.1.1", 0, 1, 102)

    def test_connect_failure(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.connect.side_effect = Exception("Connection refused")
        client = Snap7Client()
        result = client.connect("192.168.1.1", 0, 1, 102)
        assert "Connection failed" in result

    def test_disconnect_when_connected(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.get_connected.return_value = True
        client = Snap7Client()
        client._connected = True
        result = client.disconnect()
        assert result == "Disconnected"
        mock_snap7_client.disconnect.assert_called_once()

    def test_disconnect_when_not_connected(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        client = Snap7Client()
        result = client.disconnect()
        assert result == "Disconnected"

    def test_get_connected_true(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.get_connected.return_value = True
        client = Snap7Client()
        assert client.get_connected() is True

    def test_get_connected_false(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.get_connected.return_value = False
        client = Snap7Client()
        assert client.get_connected() is False

    def test_db_read(self, mock_snap7_client, sample_hex_data):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.db_read.return_value = bytes.fromhex(sample_hex_data)
        client = Snap7Client()
        result = client.db_read(1, 0, 6)
        assert result == sample_hex_data
        mock_snap7_client.db_read.assert_called_once_with(1, 0, 6)

    def test_db_read_failure(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.db_read.side_effect = Exception("Read error")
        client = Snap7Client()
        with pytest.raises(RuntimeError, match="DB read failed"):
            client.db_read(1, 0, 6)

    def test_db_write(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        client = Snap7Client()
        result = client.db_write(1, 0, "000102")
        assert "Written" in result
        mock_snap7_client.db_write.assert_called_once()

    def test_db_write_failure(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.db_write.side_effect = Exception("Write error")
        client = Snap7Client()
        with pytest.raises(RuntimeError, match="DB write failed"):
            client.db_write(1, 0, "000102")

    def test_mb_read(self, mock_snap7_client, sample_hex_data):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.mb_read.return_value = bytes.fromhex(sample_hex_data)
        client = Snap7Client()
        result = client.mb_read(0, 6)
        assert result == sample_hex_data

    def test_mb_write(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        client = Snap7Client()
        result = client.mb_write(0, "000102")
        assert "Written" in result

    def test_hex_to_bytes_with_prefix(self):
        from mcp_snap7._client import Snap7Client

        client = Snap7Client()
        result = client._hex_to_bytearray("0x000102")
        assert result == bytearray(bytes.fromhex("000102"))

    def test_hex_to_bytes_without_prefix(self):
        from mcp_snap7._client import Snap7Client

        client = Snap7Client()
        result = client._hex_to_bytearray("000102")
        assert result == bytearray(bytes.fromhex("000102"))

    def test_bytes_to_hex(self):
        from mcp_snap7._client import Snap7Client

        client = Snap7Client()
        result = client._data_to_hex(bytearray.fromhex("000102"))
        assert result == "000102"

    def test_get_cpu_info(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_info = MagicMock()
        mock_info.ModuleType = "CPU 315-2 PN/DP"
        mock_info.SerialNumber = "S V-X123456789"
        mock_info.ASName = "PLC_1"
        mock_info.ModuleName = "6ES7 315-2EH14"
        mock_info.Copyright = " Siemens AG"
        mock_snap7_client.get_cpu_info.return_value = mock_info
        client = Snap7Client()
        result = client.get_cpu_info()
        assert result["module_type"] == "CPU 315-2 PN/DP"
        assert result["serial_number"] == "S V-X123456789"

    def test_get_cpu_state(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.get_cpu_state.return_value = "RUN"
        client = Snap7Client()
        result = client.get_cpu_state()
        assert result == "RUN"

    def test_plc_cold_start(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        client = Snap7Client()
        result = client.plc_cold_start()
        assert result == "Cold start command sent"
        mock_snap7_client.plc_cold_start.assert_called_once()

    def test_plc_hot_start(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        client = Snap7Client()
        result = client.plc_hot_start()
        assert result == "Hot start command sent"
        mock_snap7_client.plc_hot_start.assert_called_once()

    def test_plc_stop(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        client = Snap7Client()
        result = client.plc_stop()
        assert result == "Stop command sent"
        mock_snap7_client.plc_stop.assert_called_once()

    def test_get_error_text(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.error_text.return_value = "Unknown error"
        client = Snap7Client()
        result = client.get_error_text(0)
        assert result == "Unknown error"
        mock_snap7_client.error_text.assert_called_once_with(0)

    def test_get_status(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.get_connected.return_value = True
        client = Snap7Client()
        result = client.get_status()
        assert '"connected": true' in result

    def test_ct_read(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.ct_read.return_value = bytes(4)
        client = Snap7Client()
        client.ct_read(0, 4)
        mock_snap7_client.ct_read.assert_called_once()

    def test_ct_write(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        client = Snap7Client()
        client.ct_write(0, "0000")
        mock_snap7_client.ct_write.assert_called_once()

    def test_tm_read(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.tm_read.return_value = bytes(4)
        client = Snap7Client()
        client.tm_read(0, 4)
        mock_snap7_client.tm_read.assert_called_once()

    def test_tm_write(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        client = Snap7Client()
        client.tm_write(0, "0000")
        mock_snap7_client.tm_write.assert_called_once()

    def test_eb_read(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.eb_read.return_value = bytes(4)
        client = Snap7Client()
        client.eb_read(0, 4)
        mock_snap7_client.eb_read.assert_called_once()

    def test_eb_write(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        client = Snap7Client()
        client.eb_write(0, "0000")
        mock_snap7_client.eb_write.assert_called_once()

    def test_ab_read(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.ab_read.return_value = bytes(4)
        client = Snap7Client()
        client.ab_read(0, 4)
        mock_snap7_client.ab_read.assert_called_once()

    def test_ab_write(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        client = Snap7Client()
        client.ab_write(0, "0000")
        mock_snap7_client.ab_write.assert_called_once()

    def test_mb_write_failure(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.mb_write.side_effect = Exception("Write error")
        client = Snap7Client()
        with pytest.raises(RuntimeError, match="MB write failed"):
            client.mb_write(0, "0000")

    def test_tm_write_failure(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.tm_write.side_effect = Exception("Write error")
        client = Snap7Client()
        with pytest.raises(RuntimeError, match="TM write failed"):
            client.tm_write(0, "0000")

    def test_ct_write_failure(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.ct_write.side_effect = Exception("Write error")
        client = Snap7Client()
        with pytest.raises(RuntimeError, match="CT write failed"):
            client.ct_write(0, "0000")

    def test_eb_write_failure(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.eb_write.side_effect = Exception("Write error")
        client = Snap7Client()
        with pytest.raises(RuntimeError, match="EB write failed"):
            client.eb_write(0, "0000")

    def test_ab_write_failure(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.ab_write.side_effect = Exception("Write error")
        client = Snap7Client()
        with pytest.raises(RuntimeError, match="AB write failed"):
            client.ab_write(0, "0000")

    def test_mb_read_failure(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.mb_read.side_effect = Exception("Read error")
        client = Snap7Client()
        with pytest.raises(RuntimeError, match="MB read failed"):
            client.mb_read(0, 4)

    def test_tm_read_failure(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.tm_read.side_effect = Exception("Read error")
        client = Snap7Client()
        with pytest.raises(RuntimeError, match="TM read failed"):
            client.tm_read(0, 4)

    def test_ct_read_failure(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.ct_read.side_effect = Exception("Read error")
        client = Snap7Client()
        with pytest.raises(RuntimeError, match="CT read failed"):
            client.ct_read(0, 4)

    def test_eb_read_failure(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.eb_read.side_effect = Exception("Read error")
        client = Snap7Client()
        with pytest.raises(RuntimeError, match="EB read failed"):
            client.eb_read(0, 4)

    def test_ab_read_failure(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.ab_read.side_effect = Exception("Read error")
        client = Snap7Client()
        with pytest.raises(RuntimeError, match="AB read failed"):
            client.ab_read(0, 4)

    def test_get_protection(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_protection = MagicMock()
        mock_protection.szl_protection.SZLProtection = 1
        mock_snap7_client.get_protection.return_value = mock_protection
        client = Snap7Client()
        result = client.get_protection()
        assert result["protection_level"] == 1

    def test_get_protection_failure(self, mock_snap7_client):
        from mcp_snap7._client import Snap7Client

        mock_snap7_client.get_protection.side_effect = Exception("Error")
        client = Snap7Client()
        with pytest.raises(RuntimeError, match="Get protection failed"):
            client.get_protection()
