# SPEC.md — mcp-snap7

## Purpose

MCP server that exposes the python-snap7 library API, enabling Model Context Protocol clients to interact with Siemens PLCs via Snap7 protocol. The server provides tools for connecting, reading, and writing data to PLCs.

## Scope

- **In scope:**
  - Client connection management (connect, disconnect, get_connected)
  - Read operations (db_read, mb_read, tm_read, ct_read, eb_read, ab_read)
  - Write operations (db_write, mb_write, tm_write, ct_write, eb_write, ab_write)
  - PLC control (plc_cold_start, plc_hot_start, plc_stop)
  - CPU info retrieval (get_cpu_info, get_cpu_state, get_protection)
  - Error text translation

- **Not in scope:**
  - Server mode (acting as a PLC simulator)
  - Partner mode (S7 communication partner)
  - Logo specific functionality

## Public API / Interface

### Tools (MCP)

| Tool | Description |
|------|-------------|
| `connect_plc` | Connect to a Siemens PLC at given IP address |
| `disconnect_plc` | Disconnect from PLC |
| `get_connected` | Check if PLC is connected |
| `db_read` | Read data block from PLC |
| `db_write` | Write data block to PLC |
| `mb_read` | Read memory bytes from PLC |
| `mb_write` | Write memory bytes to PLC |
| `tm_read` | Read timers from PLC |
| `tm_write` | Write timers to PLC |
| `ct_read` | Read counters from PLC |
| `ct_write` | Write counters to PLC |
| `eb_read` | Read edge inputs from PLC |
| `eb_write` | Write edge inputs to PLC |
| `ab_read` | Read absolute bytes from PLC |
| `ab_write` | Write absolute bytes to PLC |
| `get_cpu_info` | Get CPU information |
| `get_cpu_state` | Get CPU state |
| `get_protection` | Get PLC protection level |
| `plc_cold_start` | Trigger PLC cold start |
| `plc_hot_start` | Trigger PLC hot start |
| `plc_stop` | Stop PLC |
| `get_error_text` | Get error description from error code |

### Resource

| Resource | Description |
|----------|-------------|
| `connection://status` | Returns current connection status |

## Data Formats

- **PLC Address**: string (IP address, e.g., "192.168.1.1")
- **Rack/Slot**: integers (default rack=0, slot=1)
- **DB Number**: integer for data blocks
- **Read/Write Data**: bytes in hexadecimal string format (e.g., "00010002")
- **Start**: integer (byte offset)
- **Size**: integer (number of bytes)

## Edge Cases

1. Connection to unreachable IP address - timeout handling
2. Invalid rack/slot values - validation
3. Read from non-existent DB - error handling
4. Write to protected PLC - error handling
5. Disconnecting when not connected - idempotent operation
6. Invalid hex data format - validation and error message
7. Connection loss during operation - error handling and reconnection

## Performance & Constraints

- Synchronous operations (python-snap7 is blocking)
- Single PLC connection at a time
- Requires libsnap7 shared library installed on host system
