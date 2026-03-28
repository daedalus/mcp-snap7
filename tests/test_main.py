from unittest.mock import patch


class TestMain:
    def test_main_runs_mcp(self):
        with patch("mcp_snap7.__main__.mcp") as mock_mcp:
            from mcp_snap7.__main__ import main

            result = main()
            mock_mcp.run.assert_called_once()
            assert result == 0
