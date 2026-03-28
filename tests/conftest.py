from unittest.mock import MagicMock, patch

import pytest


@pytest.fixture
def mock_snap7_client():
    with patch("snap7.client.Client") as mock_client_class:
        mock_client = MagicMock()
        mock_client_class.return_value = mock_client
        mock_client.get_connected.return_value = False
        yield mock_client


@pytest.fixture
def client(mock_snap7_client):
    from mcp_snap7._client import Snap7Client

    return Snap7Client()


@pytest.fixture
def sample_hex_data():
    return "000102030405"
