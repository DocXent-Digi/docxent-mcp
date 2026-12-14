"""Minimal DocXent MCP client (standard library only). Free tools need no key.

    python client.py search_acquisition_notices '{"village": "Dahiwadi", "district": "Satara"}'
    DOCXENT_KEY=dxk_live_... python client.py get_account
"""
import json, os, sys, urllib.request

tool = sys.argv[1] if len(sys.argv) > 1 else "get_coverage"
args = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
headers = {"Content-Type": "application/json"}
if os.environ.get("DOCXENT_KEY"):
    headers["Authorization"] = "Bearer " + os.environ["DOCXENT_KEY"]
body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                   "params": {"name": tool, "arguments": args}}).encode()
with urllib.request.urlopen(urllib.request.Request("https://docxent.com/api/mcp", body, headers)) as r:
    out = json.load(r)
res = out.get("error") or out["result"].get("structuredContent") or out["result"].get("content")
print(json.dumps(res, indent=2, ensure_ascii=False))
