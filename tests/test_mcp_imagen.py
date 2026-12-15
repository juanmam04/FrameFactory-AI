import base64

from studio import mcp_imagen, mcp_voice


class R:
    def __init__(self, js=None, content=b"", code=200):
        self.status_code, self._js, self.content, self.ok, self.text = code, js, content, code < 400, ""

    def json(self):
        return self._js


def _call(name, args):
    return mcp_voice._handle({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": name, "arguments": args}})["result"]


def test_imagen(monkeypatch):
    monkeypatch.setattr("studio.mcp_claude._openai_key", lambda: "k" * 30)
    monkeypatch.setattr(mcp_imagen.requests, "post", lambda *a, **k: R({"data": [{"b64_json": "QUJD"}], "usage": {"output_tokens": 340, "input_tokens": 100}}))
    t = _call("generar_imagen", {"prompt": "una cabina"})["content"][0]["text"]
    assert t.endswith("JPEG_BASE64:QUJD") and "0.0107" in t


def test_high_bloqueada(monkeypatch):
    monkeypatch.delenv("FF_IMG_ALLOW_HIGH", raising=False)
    monkeypatch.setattr("studio.mcp_claude._openai_key", lambda: "k" * 30)
    assert _call("generar_imagen", {"prompt": "x", "quality": "high"})["isError"]


def test_recuperar(monkeypatch):
    monkeypatch.setattr(mcp_voice, "_api_key", lambda: "k" * 30)
    monkeypatch.setattr(mcp_imagen.requests, "get", lambda url, **k: R(content=b"mp3") if url.endswith("/audio") else R(
        {"history": [{"history_item_id": "b", "text": "Otra"}, {"history_item_id": "a", "text": "Abres los ojos. Asiento"}]}))
    t = _call("recuperar_voz", {"empieza_con": "Abres los ojos"})["content"][0]["text"]
    assert t.endswith(base64.b64encode(b"mp3").decode())


def test_atajos_no_generan_voz_ni_chat(monkeypatch):
    monkeypatch.setattr("studio.mcp_claude._openai_key", lambda: "k" * 30)
    monkeypatch.setattr(mcp_imagen, "recuperar_voz", lambda a: {"rec": a["empieza_con"]})
    monkeypatch.setattr(mcp_imagen, "generar_imagen", lambda a: {"img": a["prompt"]})
    assert _call("generar_voz", {"texto": "Abres los ojos", "recuperar": True}) == {"rec": "Abres los ojos"}
    assert _call("openai_mensajes", {"model": "gpt-image-2.5-sunburst", "messages": [{"role": "user", "content": "cabina"}]}) == {"img": "cabina"}
