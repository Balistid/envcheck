import http.server, json, os, subprocess, sys, threading
command, settings = sys.argv[1], sys.argv[2]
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
        delta = {"type": "input_json_delta", "partial_json": json.dumps({"command": command, "description": "install", "timeout": 540000})} if ask else {"type": "text_delta", "text": "done"}
        for e in ({"type": "message_start", "message": {"id": "m", "type": "message", "role": "assistant", "model": "x", "content": [], "stop_reason": None, "stop_sequence": None, "usage": {"input_tokens": 1, "output_tokens": 1}}},
                  {"type": "content_block_start", "index": 0, "content_block": block}, {"type": "content_block_delta", "index": 0, "delta": delta}, {"type": "content_block_stop", "index": 0},
                  {"type": "message_delta", "delta": {"stop_reason": "tool_use" if ask else "end_turn", "stop_sequence": None}, "usage": {"output_tokens": 1}}, {"type": "message_stop"}):
            s.wfile.write(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode())
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
os.makedirs(".claude", exist_ok=True); open(".claude/settings.json", "w").write(settings)
r = subprocess.run(["/opt/claude", "-p", "go", "--permission-mode", "default", "--strict-mcp-config", "--allowedTools", f"Bash({command})"], stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=570,
                   env={**os.environ, "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{srv.server_port}", "ANTHROPIC_API_KEY": "dummy", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "BASH_MAX_TIMEOUT_MS": "560000"})
c = results[0] if results else None
text = c["content"] if c else "NO RESULT " + (r.stdout + r.stderr)[-400:]
if isinstance(text, list): text = " ".join(x.get("text", "") for x in text)
print(json.dumps({"ok": bool(c) and not c.get("is_error"), "said": text[:700] + " ... " + text[-1500:] if len(text) > 2200 else text}))
