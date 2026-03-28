from typing import Any

import fastmcp

from ._client import Snap7Client

mcp = fastmcp.FastMCP("mcp-snap7")

_client: Snap7Client | None = None


def _get_client() -> Snap7Client:
    global _client
    if _client is None:
        _client = Snap7Client()
    return _client


@mcp.tool()
def connect_plc(address: str, rack: int = 0, slot: int = 1, tcp_port: int = 102) -> str:
    """Connect to a Siemens PLC.

    Args:
        address: PLC IP address (e.g., "192.168.1.1")
        rack: Rack number (default 0)
        slot: Slot number (default 1)
        tcp_port: TCP port (default 102)

    Returns:
        Connection status message
    """
    client = _get_client()
    return client.connect(address, rack, slot, tcp_port)


@mcp.tool()
def disconnect_plc() -> str:
    """Disconnect from the connected PLC.

    Returns:
        Disconnection status message
    """
    client = _get_client()
    return client.disconnect()


@mcp.tool()
def get_connected() -> bool:
    """Check if PLC is connected.

    Returns:
        True if connected, False otherwise
    """
    client = _get_client()
    return client.get_connected()


@mcp.tool()
def db_read(db_number: int, start: int, size: int) -> str:
    """Read data block from PLC.

    Args:
        db_number: Data block number
        start: Start byte offset
        size: Number of bytes to read

    Returns:
        Hex string of read data
    """
    client = _get_client()
    return client.db_read(db_number, start, size)


@mcp.tool()
def db_write(db_number: int, start: int, data: str) -> str:
    """Write data block to PLC.

    Args:
        db_number: Data block number
        start: Start byte offset
        data: Hex string of data to write

    Returns:
        Write status message
    """
    client = _get_client()
    return client.db_write(db_number, start, data)


@mcp.tool()
def mb_read(start: int, size: int) -> str:
    """Read memory bytes from PLC.

    Args:
        start: Start byte offset
        size: Number of bytes to read

    Returns:
        Hex string of read data
    """
    client = _get_client()
    return client.mb_read(start, size)


@mcp.tool()
def mb_write(start: int, data: str) -> str:
    """Write memory bytes to PLC.

    Args:
        start: Start byte offset
        data: Hex string of data to write

    Returns:
        Write status message
    """
    client = _get_client()
    return client.mb_write(start, data)


@mcp.tool()
def tm_read(start: int, size: int) -> str:
    """Read timers from PLC.

    Args:
        start: Start byte offset
        size: Number of bytes to read

    Returns:
        Hex string of read data
    """
    client = _get_client()
    return client.tm_read(start, size)


@mcp.tool()
def tm_write(start: int, data: str) -> str:
    """Write timers to PLC.

    Args:
        start: Start byte offset
        data: Hex string of data to write

    Returns:
        Write status message
    """
    client = _get_client()
    return client.tm_write(start, data)


@mcp.tool()
def ct_read(start: int, size: int) -> str:
    """Read counters from PLC.

    Args:
        start: Start byte offset
        size: Number of bytes to read

    Returns:
        Hex string of read data
    """
    client = _get_client()
    return client.ct_read(start, size)


@mcp.tool()
def ct_write(start: int, data: str) -> str:
    """Write counters to PLC.

    Args:
        start: Start byte offset
        data: Hex string of data to write

    Returns:
        Write status message
    """
    client = _get_client()
    return client.ct_write(start, data)


@mcp.tool()
def eb_read(start: int, size: int) -> str:
    """Read edge inputs from PLC.

    Args:
        start: Start byte offset
        size: Number of bytes to read

    Returns:
        Hex string of read data
    """
    client = _get_client()
    return client.eb_read(start, size)


@mcp.tool()
def eb_write(start: int, data: str) -> str:
    """Write edge inputs to PLC.

    Args:
        start: Start byte offset
        data: Hex string of data to write

    Returns:
        Write status message
    """
    client = _get_client()
    return client.eb_write(start, data)


@mcp.tool()
def ab_read(start: int, size: int) -> str:
    """Read absolute bytes from PLC.

    Args:
        start: Start byte offset
        size: Number of bytes to read

    Returns:
        Hex string of read data
    """
    client = _get_client()
    return client.ab_read(start, size)


@mcp.tool()
def ab_write(start: int, data: str) -> str:
    """Write absolute bytes to PLC.

    Args:
        start: Start byte offset
        data: Hex string of data to write

    Returns:
        Write status message
    """
    client = _get_client()
    return client.ab_write(start, data)


@mcp.tool()
def get_cpu_info() -> dict[str, Any]:
    """Get CPU information from PLC.

    Returns:
        Dictionary containing CPU information
    """
    client = _get_client()
    return client.get_cpu_info()


@mcp.tool()
def get_cpu_state() -> str:
    """Get CPU state from PLC.

    Returns:
        CPU state string
    """
    client = _get_client()
    return client.get_cpu_state()


@mcp.tool()
def get_protection() -> dict[str, Any]:
    """Get PLC protection level.

    Returns:
        Dictionary containing protection level info
    """
    client = _get_client()
    return client.get_protection()


@mcp.tool()
def plc_cold_start() -> str:
    """Trigger PLC cold start.

    Returns:
        Status message
    """
    client = _get_client()
    return client.plc_cold_start()


@mcp.tool()
def plc_hot_start() -> str:
    """Trigger PLC hot start.

    Returns:
        Status message
    """
    client = _get_client()
    return client.plc_hot_start()


@mcp.tool()
def plc_stop() -> str:
    """Stop PLC.

    Returns:
        Status message
    """
    client = _get_client()
    return client.plc_stop()


@mcp.tool()
def get_error_text(error_code: int) -> str:
    """Get error description from error code.

    Args:
        error_code: Numeric error code

    Returns:
        Error description string
    """
    client = _get_client()
    return client.get_error_text(error_code)


@mcp.resource("connection://status")
def connection_status() -> str:
    """Get current connection status.

    Returns:
        Connection status as JSON string
    """
    client = _get_client()
    return client.get_status()
