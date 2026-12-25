"""In the cage: the real Claude Code, a scripted model that asks for one Bash command, and what came back."""
import http.server, json, os, subprocess, sys, threading
command, settings, mode = sys.argv[1], sys.argv[2], sys.argv[3]
results = []
class H(http.server.BaseHTTPRequestHandler):
    def log_message(*a): pass
    def do_POST(s):
        body = json.loads(s.rfile.read(int(s.headers.get("content-length", 0))) or b"{}")
        found = [c for m in body.get("messages", []) if isinstance(m.get("content"), list) for c in m["content"] if c.get("type") == "tool_result"]
        tools = any(t.get("name") == "Bash" for t in body.get("tools", []))
        if found: results[:] = found
        s.send_response(200); s.send_header("content-type", "text/event-stream"); s.end_headers()
        ask = tools and not found
        block = {"type": "tool_use", "id": "toolu_1", "name": "Bash", "input": {}} if ask else {"type": "text", "text": ""}
        delta = {"type": "input_json_delta", "partial_json": json.dumps({"command": command, "description": "work"})} if ask else {"type": "text_delta", "text": "done"}
        for e in ({"type": "message_start", "message": {"id": "m", "type": "message", "role": "assistant", "model": "x", "content": [], "stop_reason": None, "stop_sequence": None, "usage": {"input_tokens": 1, "output_tokens": 1}}},
                  {"type": "content_block_start", "index": 0, "content_block": block}, {"type": "content_block_delta", "index": 0, "delta": delta}, {"type": "content_block_stop", "index": 0},
                  {"type": "message_delta", "delta": {"stop_reason": "tool_use" if ask else "end_turn", "stop_sequence": None}, "usage": {"output_tokens": 1}}, {"type": "message_stop"}):
            s.wfile.write(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode())
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
os.makedirs(".claude", exist_ok=True); open(".claude/settings.json", "w").write(settings)
r = subprocess.run(["/opt/claude", "-p", "go", "--permission-mode", mode, *sys.argv[4:]], stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=100,
                   env={**os.environ, "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{srv.server_port}", "ANTHROPIC_API_KEY": "dummy", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1"})
text = json.dumps(results)[:1500] if results else "NO RESULT " + (r.stdout + r.stderr)[-300:]
print(json.dumps({"installed": os.path.exists("node_modules/left-pad/package.json"), "tool": text}))
