# DisasmDeck MCP — a beefed-up MCP server for Hopper Disassembler that adds reverse-engineering tools on top of Hopper's own MCP server

## Makers
One anonymous independent developer, publishing from a personal GitHub account. No company, team or funding. This is a solo open-source side project.

## What it is
DisasmDeck MCP is an MCP (Model Context Protocol) server for Hopper Disassembler on macOS. Hopper 6 ships its own official MCP server (`HopperMCPServer`). DisasmDeck wraps that server: it passes all 31 official tools through unchanged and adds 8 more tools built for reverse engineering, especially of Apple-platform binaries (Swift and Objective-C).

The main selling point: **no Python injection into Hopper and no Hopper plugins**. You only need Hopper running with a binary open. Any MCP client (Claude Desktop, Cursor, etc.) can then use the official Hopper tools plus the new ones through a single server entry.

## Who it is for
- Reverse engineers and security researchers who use Hopper Disassembler (v6+) and want an AI agent or LLM client to drive their analysis.
- People analysing macOS/iOS binaries who need quick views of Swift and Objective-C class structure.
- Users of MCP clients such as Claude Desktop and Cursor who already use, or want to use, Hopper's official MCP server and need higher-level tools than the raw official set.

## Features
1. **All 31 official Hopper MCP tools, passed through unchanged.** Calls go straight to the official server. Grouped by purpose:
   - Names/labels: `address_name` (get/set the name at an address), `set_address_name`, `set_addresses_names` (batch rename).
   - Comments: `comment`, `inline_comment`, `set_comment`, `set_inline_comment`.
   - Cursor state: `current_address`, `current_procedure`, `current_document`.
   - Navigation: `goto_address`, `next_address`, `prev_address`.
   - Listing: `list_segments`, `list_procedures`, `list_strings`, `list_names`, `list_documents`, `list_bookmarks`.
   - Regex search: `search_procedures`, `search_strings`.
   - Decompilation: `procedure_pseudo_code`, `procedure_assembly`.
   - Call relationships: `procedure_callees`, `procedure_callers`.
   - Procedure metadata: `procedure_info`, `procedure_address`.
   - Bookmarks: `set_bookmark`, `unset_bookmark`.
   - Documents: `set_current_document` (switch the active document).
   - Cross-references: `xrefs`.
2. **`binary_overview()`** returns a one-call summary of the loaded binary: segment layout, procedure count, string count and document info.
3. **`swift_classes(pattern)`** rebuilds the Swift class hierarchy from mangled `_TtC` names. An optional pattern filters the results. It works by calling `list_procedures` and parsing the mangled names.
4. **`get_objc_classes(pattern)`** lists Objective-C class names taken from Hopper's labels, filtered by an optional pattern.
5. **`get_objc_protocols()`** lists Objective-C protocol names taken from labels.
6. **`batch_decompile(addresses)`** decompiles several procedures in one call. Maximum 20 procedures per call.
7. **`get_call_graph(address, direction, depth)`** walks the call graph recursively from an address, forward (callees) or backward (callers). Maximum depth 5.
8. **`analyze_swift_types()`** sorts every Swift mangled name in the binary by module, type and method.
9. **`find_xrefs_to_name(name)`** finds cross-references by symbol name, so you don't have to look up the address first.

## How it works
```
MCP Client <-STDIO-> DisasmDeck MCP <-STDIO-> Official HopperMCPServer <-XPC-> Hopper.app
```
- On startup, DisasmDeck launches Hopper's official `HopperMCPServer` binary (which ships with Hopper 6+) as a subprocess.
- It talks to that subprocess over STDIO using NDJSON (newline-delimited JSON). There is no HTTP and no Content-Length framing.
- Pass-through tools send each call directly to the official server and return its response.
- The 8 added tools combine several official calls in Python. For example, `swift_classes` calls `list_procedures` and parses the `_TtC` mangled names.
- The official server connects to the running Hopper app over XPC (macOS inter-process communication).
- Written in Python and built on the `fastmcp` library.
- Everything runs locally between the MCP client, the Python process, the official Hopper server binary and Hopper.app. The material says nothing more about data handling. What the connected AI client does with returned code is up to that client. Not stated in launch material.

## Getting started
Requirements:
- Hopper Disassembler v6 or later. This is a commercial macOS app, and v6 is the version that ships the official MCP server binary.
- Python 3.10+.
- Hopper open, with a binary loaded and analysed.
- An MCP client such as Claude Desktop or Cursor.

Steps:
1. Get the source (a GitHub repo) and install the dependency: `pip install fastmcp`.
2. Add the server to your MCP client configuration:
   ```json
   {
     "mcpServers": {
       "disasmdeck": {
         "command": "python3",
         "args": ["/path/to/disasmdeck/server.py"]
       }
     }
   }
   ```
   Or run it directly from the command line: `python3 server.py`.
3. Optional: check the connection with `python3 hopper_client.py`.
4. Open a binary in Hopper, let analysis finish, then ask your MCP client to use the tools.

No accounts or API keys are needed for the server itself. Time to first result: not stated in launch material, but setup is one pip install plus one config entry.

Developer tests: `pip install pytest pytest-asyncio`, then `python -m pytest tests/ -v`.

## Pricing and licence
Free and open source under the MIT licence. Hopper Disassembler itself is a separate third-party product with its own licence. The material says nothing about Hopper's cost.

## Claims and numbers we will make at launch
- "Enhanced" MCP server for Hopper: 31 official tools passed through plus 8 added reverse-engineering tools, 39 in total.
- No Python injection or Hopper plugins needed. Just Hopper open with a binary.
- `batch_decompile` handles up to 20 procedures per call.
- `get_call_graph` traverses up to depth 5.
- Works with standard MCP clients (Claude Desktop, Cursor, etc.).
- No performance benchmarks are claimed.

## Known limitations
- Requires Hopper 6+, because the official MCP server binary must exist.
- The official server connects to Hopper over XPC, so Hopper must be running with a document open.
- `batch_decompile` is limited to 20 procedures per call.
- `get_call_graph` is limited to depth 5.
- Because it depends on Hopper and XPC, it is effectively macOS-only. The README's requirements imply this but do not state it as a platform list.

## What we have ready for launch
- Public GitHub repository with the README: architecture diagram, full tool tables, requirements, install and usage instructions, MCP config snippet, test instructions.
- Python source (`server.py`), a connection-test script (`hopper_client.py`) and a pytest test suite.
- MIT licence.
- No website, demo video, hosted docs or launch post text in the launch material.
