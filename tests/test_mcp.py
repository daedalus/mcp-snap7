from unittest.mock import patch


class TestMcpTools:
    @patch("mcp_snap7._mcp._client")
    def test_connect_plc(self, mock_client):
        from mcp_snap7._mcp import connect_plc

        mock_client.connect.return_value = "Connected to 192.168.1.1"
        result = connect_plc("192.168.1.1", 0, 1, 102)
        assert "Connected to 192.168.1.1" in result

    @patch("mcp_snap7._mcp._client")
    def test_disconnect_plc(self, mock_client):
        from mcp_snap7._mcp import disconnect_plc

        mock_client.disconnect.return_value = "Disconnected"
        result = disconnect_plc()
        assert result == "Disconnected"

    @patch("mcp_snap7._mcp._client")
    def test_get_connected(self, mock_client):
        from mcp_snap7._mcp import get_connected

        mock_client.get_connected.return_value = True
        result = get_connected()
        assert result is True

    @patch("mcp_snap7._mcp._client")
    def test_db_read(self, mock_client):
        from mcp_snap7._mcp import db_read

        mock_client.db_read.return_value = "000102"
        result = db_read(1, 0, 3)
        assert result == "000102"

    @patch("mcp_snap7._mcp._client")
    def test_db_write(self, mock_client):
        from mcp_snap7._mcp import db_write

        mock_client.db_write.return_value = "Written 3 bytes"
        result = db_write(1, 0, "000102")
        assert "Written" in result

    @patch("mcp_snap7._mcp._client")
    def test_mb_read(self, mock_client):
        from mcp_snap7._mcp import mb_read

        mock_client.mb_read.return_value = "000102"
        result = mb_read(0, 3)
        assert result == "000102"

    @patch("mcp_snap7._mcp._client")
    def test_mb_write(self, mock_client):
        from mcp_snap7._mcp import mb_write

        mock_client.mb_write.return_value = "Written"
        result = mb_write(0, "000102")
        assert "Written" in result

    @patch("mcp_snap7._mcp._client")
    def test_get_cpu_info(self, mock_client):
        from mcp_snap7._mcp import get_cpu_info

        mock_client.get_cpu_info.return_value = {"module_type": "CPU 315"}
        result = get_cpu_info()
        assert result["module_type"] == "CPU 315"

    @patch("mcp_snap7._mcp._client")
    def test_get_cpu_state(self, mock_client):
        from mcp_snap7._mcp import get_cpu_state

        mock_client.get_cpu_state.return_value = "RUN"
        result = get_cpu_state()
        assert result == "RUN"

    @patch("mcp_snap7._mcp._client")
    def test_plc_cold_start(self, mock_client):
        from mcp_snap7._mcp import plc_cold_start

        mock_client.plc_cold_start.return_value = "Cold start command sent"
        result = plc_cold_start()
        assert result == "Cold start command sent"

    @patch("mcp_snap7._mcp._client")
    def test_plc_hot_start(self, mock_client):
        from mcp_snap7._mcp import plc_hot_start

        mock_client.plc_hot_start.return_value = "Hot start command sent"
        result = plc_hot_start()
        assert result == "Hot start command sent"

    @patch("mcp_snap7._mcp._client")
    def test_plc_stop(self, mock_client):
        from mcp_snap7._mcp import plc_stop

        mock_client.plc_stop.return_value = "Stop command sent"
        result = plc_stop()
        assert result == "Stop command sent"

    @patch("mcp_snap7._mcp._client")
    def test_get_error_text(self, mock_client):
        from mcp_snap7._mcp import get_error_text

        mock_client.get_error_text.return_value = "Unknown error"
        result = get_error_text(0)
        assert result == "Unknown error"

    @patch("mcp_snap7._mcp._client")
    def test_connection_status(self, mock_client):
        from mcp_snap7._mcp import connection_status

        mock_client.get_status.return_value = '{"connected": false}'
        result = connection_status()
        assert '"connected": false' in result
