"""Shared kitchen for #ModelPotluck recipes.

One Foundry resource, keyless Entra ID sign-in, and a replay cache so every recipe can run
without Azure once its outputs are saved.

    from potluck import Kitchen
    k = Kitchen.open(here=HERE)                  # reads .env: endpoint, DEMO_MODE, POTLUCK_SUBMITTER
    reply = k.chat("gpt-6.2-sol", "Say hi", name="01-hi")
    answers = k.decide("Decision-1.1", state, questions, name="02-court")
    sub = k.submit("day-09-food-court", files={...}, meta={...}, evaluation={...})
"""

from __future__ import annotations

import base64
import io
import json
import os
import re
import shutil
import subprocess
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

import requests

SCOPE = "https://cognitiveservices.azure.com/.default"
REPO = Path(__file__).resolve().parents[2]


def _env(name: str, default: str | None = None) -> str | None:
    value = os.environ.get(name)
    return value if value not in (None, "") else default


@dataclass
class Kitchen:
    endpoint: str | None
    here: Path
    mode: str = "replay"
    submitter: str = "potluck-hosts"
    credential: object = None
    output: Path = field(init=False)
    usage: list = field(default_factory=list)

    def __post_init__(self):
        self.output = Path(self.here) / "output"
        self.output.mkdir(parents=True, exist_ok=True)
        self.host = urlparse(self.endpoint).hostname if self.endpoint else None

    @classmethod
    def open(cls, here: Path) -> "Kitchen":
        try:
            from dotenv import load_dotenv

            load_dotenv(REPO / ".env")
        except ImportError:
            pass
        mode = _env("DEMO_MODE", "replay")
        credential = None
        if mode == "live":
            from azure.identity import DefaultAzureCredential

            credential = DefaultAzureCredential()
        kitchen = cls(_env("MICROSOFT_FOUNDRY_ENDPOINT"), Path(here), mode, _env("POTLUCK_SUBMITTER", "potluck-hosts"), credential)
        print(f"Kitchen open: mode={mode}, submitter={kitchen.submitter}, host={kitchen.host or '(not set)'}")
        return kitchen

    # -- replay cache ---------------------------------------------------------------------
    def _cached(self, name: str, make):
        path = self.output / f"{name}.json"
        if self.mode == "replay" or (path.exists() and _env("POTLUCK_REUSE", "true") == "true"):
            if not path.exists():
                raise RuntimeError(f"Replay has no saved result named '{name}'. Set DEMO_MODE=live to make it.")
            record = json.loads(path.read_text())
            self.usage.append(record.get("meter", {}))
            return record["result"]
        started = time.perf_counter()
        result, meter = make()
        meter["seconds"] = round(time.perf_counter() - started, 2)
        meter["name"] = name
        path.write_text(json.dumps({"result": result, "meter": meter}, indent=2, ensure_ascii=False))
        self.usage.append(meter)
        return result

    def _headers(self) -> dict:
        if not self.host:
            raise RuntimeError("MICROSOFT_FOUNDRY_ENDPOINT isn't set. Copy .env.example to .env and fill it in.")
        return {"Authorization": f"Bearer {self.credential.get_token(SCOPE).token}", "Content-Type": "application/json"}

    def _post(self, url: str, body: dict, retries: int = 6) -> dict:
        for attempt in range(retries):
            reply = requests.post(url, headers=self._headers(), json=body, timeout=600)
            if reply.status_code == 429 or reply.status_code >= 500:
                pause = float(reply.headers.get("Retry-After", 0)) or 2 * 2 ** min(attempt, 4)
                print(f"   busy ({reply.status_code}); retrying in {pause:.0f} s")
                time.sleep(pause)
                continue
            if not reply.ok:
                raise RuntimeError(f"{reply.status_code} from {url.rsplit('/', 3)[-3:]}: {reply.text[:600]}")
            return reply.json()
        raise RuntimeError("Still busy after several retries.")

    # -- models ---------------------------------------------------------------------------
    def chat(self, model: str, prompt: str | list, name: str, system: str | None = None, as_json: bool = False,
             images: list[Path] | None = None, **options):
        """Chat Completions on a Foundry OpenAI deployment. Returns text, or a dict when as_json=True."""

        def make():
            content = [{"type": "text", "text": prompt}] if isinstance(prompt, str) else prompt
            for image in images or []:
                content.append({"type": "image_url", "image_url": {"url": data_uri(image)}})
            messages = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": content}]
            body = {"model": model, "messages": messages, **options}
            if as_json:
                body["response_format"] = {"type": "json_object"}
            reply = self._post(f"https://{self.host}/openai/v1/chat/completions", body)
            text = reply["choices"][0]["message"]["content"]
            usage = reply.get("usage", {})
            meter = {"model": model, "input_tokens": usage.get("prompt_tokens"), "output_tokens": usage.get("completion_tokens"),
                     "reasoning_tokens": (usage.get("completion_tokens_details") or {}).get("reasoning_tokens")}
            return (json.loads(text) if as_json else text), meter

        return self._cached(name, make)

    def decide(self, model: str, state: str, questions: dict, name: str) -> dict:
        """One Microsoft-Decision request: typed answers (choice / score / noul) with probabilities."""

        def make():
            reply = self._post(f"https://{self.host}/providers/microsoft/v1/systemone",
                               {"model": model, "state": state, "questions": questions})
            usage = reply.get("usage", {})
            return reply["answers"], {"model": model, "input_tokens": usage.get("input_tokens"), "output_tokens": usage.get("output_tokens")}

        return self._cached(name, make)

    def converse(self, model: str, instructions: str, lines: list[str], name: str, voice: str = "marin") -> dict:
        """One Realtime session over a websocket: send each line as a user turn, keep the spoken replies.

        Returns {"turns": [{"user", "reply", "audio"}], "audio": "<name>.wav"} with 24 kHz mono WAVs in ./output."""

        def make():
            import websocket

            ws = websocket.create_connection(f"wss://{self.host}/openai/v1/realtime?model={model}", timeout=120,
                                             header=[f"Authorization: {self._headers()['Authorization']}"])
            json.loads(ws.recv())
            ws.send(json.dumps({"type": "session.update", "session": {
                "type": "realtime", "output_modalities": ["audio"], "instructions": instructions,
                "audio": {"output": {"voice": voice, "format": {"type": "audio/pcm", "rate": 24000}}}}}))
            turns, everything, meter = [], b"", {"model": model, "input_tokens": 0, "output_tokens": 0, "audio_tokens": 0}
            for i, line in enumerate(lines):
                ws.send(json.dumps({"type": "conversation.item.create", "item": {
                    "type": "message", "role": "user", "content": [{"type": "input_text", "text": line}]}}))
                ws.send(json.dumps({"type": "response.create"}))
                pcm, said = b"", ""
                while True:
                    event = json.loads(ws.recv())
                    kind = event["type"]
                    if kind == "response.output_audio.delta":
                        pcm += base64.b64decode(event["delta"])
                    elif kind == "response.output_audio_transcript.delta":
                        said += event["delta"]
                    elif kind == "error":
                        raise RuntimeError(f"Realtime error: {event['error']}")
                    elif kind == "response.done":
                        usage = event["response"].get("usage") or {}
                        meter["input_tokens"] += usage.get("input_tokens", 0)
                        meter["output_tokens"] += usage.get("output_tokens", 0)
                        meter["audio_tokens"] += (usage.get("output_token_details") or {}).get("audio_tokens", 0)
                        break
                audio = f"{name}-{i}.wav"
                write_wav(self.output / audio, pcm)
                turns.append({"user": line, "reply": said.strip(), "audio": audio})
                everything += pcm + b"\0" * 24000  # half a second of silence between turns
            ws.close()
            write_wav(self.output / f"{name}.wav", everything)
            meter["audio_seconds"] = round(len(everything) / 48000, 1)
            return {"turns": turns, "audio": f"{name}.wav"}, meter

        return self._cached(name, make)

    def transcribe(self, model: str, audio: Path, name: str, prompt: str | None = None) -> str:
        """Speech to text on a Foundry deployment. `prompt` = keyword hints (dish names, people's names)."""

        def make():
            url = f"https://{self.host}/openai/deployments/{model}/audio/transcriptions?api-version=2025-04-01-preview"
            headers = {"Authorization": self._headers()["Authorization"]}
            for attempt in range(6):
                with open(audio, "rb") as f:
                    reply = requests.post(url, headers=headers, files={"file": (Path(audio).name, f, "audio/wav")},
                                          data={"response_format": "json", **({"prompt": prompt} if prompt else {})}, timeout=300)
                if reply.status_code != 429:
                    break
                time.sleep(2 * 2 ** attempt)
            if not reply.ok:
                raise RuntimeError(f"{reply.status_code} from transcription: {reply.text[:400]}")
            body = reply.json()
            return body["text"], {"model": model, "audio_seconds": (body.get("usage") or {}).get("seconds")}

        return self._cached(name, make)

    def stream_transcribe(self, model: str, audio: Path, name: str, language: str | None = "en", chunk_ms: int = 100) -> dict:
        """MAI-Transcribe-2-Streaming over the MAI Realtime websocket, paced like a live microphone.

        Returns {"text", "first_text_s" (time to first partial), "final_after_end_s" (lag after the audio ends)}."""

        def make():
            import threading
            import wave

            import websocket

            with wave.open(str(audio)) as w:
                rate, pcm = w.getframerate(), w.readframes(w.getnframes())
            ws = websocket.create_connection(f"wss://{self.host}/mai/v1/realtime?intent=transcription", timeout=120,
                                             header=[f"Authorization: {self._headers()['Authorization']}"])
            json.loads(ws.recv())
            ws.send(json.dumps({"type": "session.update", "session": {"type": "transcription", "audio": {"input": {
                "format": {"type": "audio/pcm", "rate": rate}, "transcription": {"model": model, "language": language},
                "turn_detection": None}}}}))
            while json.loads(ws.recv())["type"] != "session.updated":
                pass
            step = rate * 2 * chunk_ms // 1000
            started, ended = time.perf_counter(), {}

            def send():
                for i in range(0, len(pcm), step):
                    ws.send(json.dumps({"type": "input_audio_buffer.append", "audio": base64.b64encode(pcm[i:i + step]).decode()}))
                    time.sleep(chunk_ms / 1000)
                ended["at"] = time.perf_counter()
                ws.send(json.dumps({"type": "input_audio_buffer.commit"}))

            threading.Thread(target=send, daemon=True).start()
            first = None
            while True:
                event = json.loads(ws.recv())
                kind = event["type"]
                if kind.startswith("conversation.item.input_audio_transcription.") and first is None:
                    first = time.perf_counter() - started
                if kind == "conversation.item.input_audio_transcription.completed":
                    text = event["transcript"]
                    break
                if kind in ("error", "conversation.item.input_audio_transcription.failed"):
                    raise RuntimeError(f"Streaming transcription error: {event}")
            lag = time.perf_counter() - ended.get("at", time.perf_counter())
            ws.close()
            seconds = round(len(pcm) / rate / 2, 1)
            return ({"text": text, "first_text_s": round(first or 0, 2), "final_after_end_s": round(lag, 2)},
                    {"model": model, "audio_seconds": seconds})

        return self._cached(name, make)

    def ocr(self, model: str, image: Path, name: str) -> str:
        """Mistral OCR on Foundry: an image in, page markdown out."""

        def make():
            reply = self._post(f"https://{self.host}/providers/mistral/azure/ocr",
                               {"model": model, "document": {"type": "image_url", "image_url": data_uri(image, 2000)}})
            text = "\n\n".join(page["markdown"] for page in reply["pages"])
            return text, {"model": model, "pages": (reply.get("usage_info") or {}).get("pages_processed", len(reply["pages"]))}

        return self._cached(name, make)

    def embed(self, model: str, texts: list[str], name: str) -> list[list[float]]:
        """Embeddings (Cohere Embed v4 and friends) through the OpenAI-compatible route."""

        def make():
            reply = self._post(f"https://{self.host}/openai/v1/embeddings", {"model": model, "input": texts})
            vectors = [row["embedding"] for row in sorted(reply["data"], key=lambda r: r["index"])]
            return vectors, {"model": model, "input_tokens": (reply.get("usage") or {}).get("prompt_tokens")}

        return self._cached(name, make)

    def rerank(self, model: str, query: str, documents: list[str], name: str, top_n: int = 3) -> list[dict]:
        """Cohere Rerank: [{"index", "relevance_score"}] best first."""

        def make():
            reply = self._post(f"https://{self.host}/providers/cohere/v2/rerank",
                               {"model": model, "query": query, "documents": documents, "top_n": top_n})
            return reply["results"], {"model": model, "search_units": 1,
                                      "input_tokens": ((reply.get("meta") or {}).get("billed_units") or {}).get("input_tokens")}

        return self._cached(name, make)

    # -- submissions ----------------------------------------------------------------------
    def submit(self, challenge_id: str, files: dict[str, Path], meta: dict, evaluation: dict | None = None,
               submitter: str | None = None) -> Path:
        """Save one entry to submissions/<challenge-id>/<UTC timestamp>-<submitter>/ with a meta.json."""
        submitter = slug(submitter or self.submitter)
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        if self.mode == "replay":
            print("Replay mode: not saving a new submission (set DEMO_MODE=live to save one).")
            existing = sorted((REPO / "submissions" / challenge_id).glob(f"*-{submitter}"))
            return existing[-1] if existing else None
        folder = REPO / "submissions" / challenge_id / f"{stamp}-{submitter}"
        folder.mkdir(parents=True, exist_ok=True)
        copied = {}
        for label, path in files.items():
            path = Path(path)
            target = folder / f"{slug(label)}{path.suffix}"
            shutil.copy2(path, target)
            copied[label] = target.name
        record = {
            "submission_id": f"{challenge_id}--{stamp}--{submitter}",
            "challenge_id": challenge_id,
            "submitter": submitter,
            "created_utc": stamp,
            "files": copied,
            **meta,
            "usage": [u for u in self.usage if u],
            "evaluation": evaluation,
        }
        (folder / "meta.json").write_text(json.dumps(record, indent=2, ensure_ascii=False))
        print(f"Saved submission {record['submission_id']}")
        return folder


# -- small helpers --------------------------------------------------------------------------
def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", str(text).lower()).strip("-") or "anon"


def data_uri(path: Path, max_side: int = 1280) -> str:
    from PIL import Image

    with Image.open(path) as im:
        im = im.convert("RGB")
        im.thumbnail((max_side, max_side))
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=88)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def write_wav(path: Path, pcm: bytes, rate: int = 24000) -> Path:
    import wave

    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(pcm)
    return path


def _ffmpeg() -> str:
    try:
        import imageio_ffmpeg

        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        return shutil.which("ffmpeg") or "ffmpeg"


def video_frames(path: Path, count: int = 6) -> list[Path]:
    """Evenly spaced PNG frames from a clip (for judges and contact sheets)."""
    from fal_video import probe

    path = Path(path)
    seconds = probe(path).get("seconds") or 5
    folder = path.with_name(f"{path.stem}-frames")
    folder.mkdir(exist_ok=True)
    frames = []
    for i in range(count):
        at = seconds * (i + 0.5) / count
        out = folder / f"frame-{i}.png"
        if not out.exists():
            subprocess.run([_ffmpeg(), "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{at:.2f}", "-i", str(path),
                            "-frames:v", "1", "-vf", "scale=-2:540", str(out)], check=True)
        frames.append(out)
    return frames


def contact_sheet(images: list[Path], out: Path, height: int = 360, columns: int | None = None) -> Path:
    """Tile images into one picture (rows of `columns`)."""
    from PIL import Image

    tiles = []
    for p in images:
        im = Image.open(p).convert("RGB")
        im = im.resize((int(im.width * height / im.height), height))
        tiles.append(im)
    columns = columns or len(tiles)
    rows = [tiles[i:i + columns] for i in range(0, len(tiles), columns)]
    width = max(sum(t.width for t in row) + 8 * (len(row) - 1) for row in rows)
    sheet = Image.new("RGB", (width, len(rows) * height + 8 * (len(rows) - 1)), "white")
    y = 0
    for row in rows:
        x = 0
        for t in row:
            sheet.paste(t, (x, y))
            x += t.width + 8
        y += height + 8
    sheet.save(out)
    return out


def show_scorecard(evaluation: dict) -> None:
    """Pretty-print an evaluator result in a notebook."""
    print(f"SCORE {evaluation['score']:.1f} / 100   {'PASS' if evaluation.get('passed') else 'NO PASS'}")
    for layer in ("checks", "judge"):
        for key, value in (evaluation.get(layer) or {}).items():
            print(f"  {layer:6} {key:28} {value}")
    if evaluation.get("notes"):
        print("  notes:", evaluation["notes"])
