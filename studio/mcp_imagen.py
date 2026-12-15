"""Herramientas MCP para producir videos: imágenes baratas con OpenAI y rescate de voces ya pagadas."""
from __future__ import annotations

import base64
import os
import re
from typing import Any

import requests

IMG_URL = "https://api.openai.com/v1/images/generations"
IMG_MODEL = "gpt-image-2.5-sunburst"
SIZES = ("1536x1024", "1024x1536", "1024x1024")
USD_POR_TOKEN_SALIDA = 30 / 1_000_000
USD_POR_TOKEN_ENTRADA = 5 / 1_000_000
EL_URL = "https://api.elevenlabs.io/v1/history"

TOOLS = [
    {
        "name": "generar_imagen",
        "title": "Generar imagen",
        "description": (
            "Genera UNA imagen con OpenAI y la devuelve como texto JPEG_BASE64:<datos>, con el costo estimado en USD. "
            "Gasta créditos de OpenAI: ~0.005 en low y ~0.01 en medium (1536x1024). "
            "La calidad high está bloqueada salvo que el servidor tenga FF_IMG_ALLOW_HIGH=1."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "prompt": {"type": "string", "description": "Qué se ve en la imagen."},
                "size": {"type": "string", "enum": list(SIZES), "description": "Por defecto 1536x1024."},
                "quality": {"type": "string", "enum": ["low", "medium", "high"], "description": "Por defecto medium."},
            },
            "required": ["prompt"],
        },
        "annotations": {"readOnlyHint": False, "destructiveHint": False, "openWorldHint": True},
    },
    {
        "name": "recuperar_voz",
        "title": "Recuperar voz",
        "description": (
            "Busca en el historial de ElevenLabs la última voz generada cuyo texto empieza como el indicado y devuelve "
            "el MP3 como texto MP3_BASE64:<datos>. No gasta créditos. Los tiempos por palabra no se recuperan."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {"empieza_con": {"type": "string", "description": "Primeras palabras del texto narrado."}},
            "required": ["empieza_con"],
        },
        "annotations": {"readOnlyHint": True, "openWorldHint": True},
    },
]
NAMES = {t["name"] for t in TOOLS}


def _text(t: str, error: bool = False) -> dict:
    out: dict[str, Any] = {"content": [{"type": "text", "text": t}]}
    if error:
        out["isError"] = True
    return out


def generar_imagen(args: dict) -> dict:
    from studio.mcp_claude import _openai_key

    prompt = str(args.get("prompt") or "").strip()
    if not prompt:
        return _text("Falta el prompt.", True)
    key = _openai_key()
    if len(key) < 20:
        return _text("Falta OPENAI_API_KEY en el servidor.", True)
    size = args.get("size") if args.get("size") in SIZES else SIZES[0]
    quality = args.get("quality") if args.get("quality") in ("low", "medium", "high") else "medium"
    if quality == "high" and os.getenv("FF_IMG_ALLOW_HIGH") != "1":
        return _text("La calidad high está bloqueada para cuidar el gasto. Usá medium.", True)
    body = {"model": os.getenv("FF_IMG_MODEL") or IMG_MODEL, "prompt": prompt[:4000], "size": size,
            "quality": quality, "n": 1, "output_format": "jpeg", "output_compression": 88}
    try:
        r = requests.post(IMG_URL, json=body, timeout=280, headers={"Authorization": f"Bearer {key}"})
    except requests.RequestException as e:
        return _text(f"No se pudo hablar con OpenAI: {type(e).__name__}", True)
    if r.status_code != 200:
        return _text(f"OpenAI respondió {r.status_code}: {r.text[:400]}", True)
    d = r.json()
    b64 = ((d.get("data") or [{}])[0]).get("b64_json")
    if not b64:
        return _text("OpenAI no devolvió la imagen.", True)
    u = d.get("usage") or {}
    usd = (u.get("output_tokens") or 0) * USD_POR_TOKEN_SALIDA + (u.get("input_tokens") or 0) * USD_POR_TOKEN_ENTRADA
    return _text(f"Imagen {size} {quality}, {body['model']}, costo estimado USD {usd:.4f}. JPEG_BASE64:{b64}")


def _norm(s: Any) -> str:
    return re.sub(r"\W+", " ", str(s or "").lower()).strip()


def recuperar_voz(args: dict) -> dict:
    from studio.mcp_voice import _api_key

    ini = _norm(args.get("empieza_con"))
    if len(ini) < 8:
        return _text("Pasá al menos las primeras palabras del texto.", True)
    key = _api_key()
    if len(key) < 20:
        return _text("Falta ELEVENLABS_API_KEY en el servidor.", True)
    h = {"xi-api-key": key}
    try:
        r = requests.get(EL_URL, params={"page_size": 100}, headers=h, timeout=30)
        if not r.ok:
            return _text(f"ElevenLabs respondió {r.status_code}: {r.text[:300]}", True)
        item = next((i for i in r.json().get("history") or [] if _norm(i.get("text")).startswith(ini)), None)
        if not item:
            return _text("No encontré esa voz en el historial.", True)
        a = requests.get(f"{EL_URL}/{item['history_item_id']}/audio", headers=h, timeout=60)
    except requests.RequestException as e:
        return _text(f"No se pudo hablar con ElevenLabs: {type(e).__name__}", True)
    if not a.ok or not a.content:
        return _text(f"No se pudo bajar el audio ({a.status_code}).", True)
    return _text(f"Voz recuperada, {len(a.content)} bytes. MP3_BASE64:{base64.b64encode(a.content).decode('ascii')}")


def call(name: str, args: dict) -> dict:
    return {"generar_imagen": generar_imagen, "recuperar_voz": recuperar_voz}[name](args)
