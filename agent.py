import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
MODEL = "gemini-2.0-flash"
API_KEY = os.getenv("GEN_API_KEY") or os.getenv("GOOGLE_API_KEY")
if API_KEY:
    genai.configure(api_key=API_KEY)

def _parse_text(resp):
    if not resp:
        return ""
    if hasattr(resp, "text") and resp.text:
        return resp.text.strip()
    if hasattr(resp, "candidates") and resp.candidates:
        return getattr(resp.candidates[0], "content", "").strip()
    try:
        return str(resp).strip()
    except Exception:
        return ""

def get_move(x, y, foodx, foody, x_change, y_change, block):
    prompt = (
        f"Snake state: x={x},y={y},foodx={foodx},foody={foody},dx={x_change},dy={y_change},block={block}.\n"
        f"Return exactly two integers separated by a single space: dx dy. Each must be one of (-{block},0,{block}). "
        "Do not add any other text."
    )
    try:
        if not API_KEY:
            raise RuntimeError("No API key configured")
        resp = genai.generate_text(model=MODEL, prompt=prompt, max_output_tokens=8)
        text = _parse_text(resp)
        parts = text.replace(",", " ").split()
        if len(parts) >= 2:
            dx = int(parts[0]); dy = int(parts[1])
            if dx in (-block, 0, block) and dy in (-block, 0, block):
                # avoid immediate 180° reversal
                if not (x_change + dx == 0 and y_change + dy == 0 and (x_change != 0 or y_change != 0)):
                    return dx, dy
    except Exception:
        pass

    # fallback greedy behaviour (minimal, deterministic)
    if x < foodx:
        nx, ny = block, 0
    elif x > foodx:
        nx, ny = -block, 0
    elif y < foody:
        nx, ny = 0, block
    elif y > foody:
        nx, ny = 0, -block
    else:
        nx, ny = x_change, y_change

    # avoid immediate reverse
    if (x_change + nx == 0) and (y_change + ny == 0) and (x_change != 0 or y_change != 0):
        if x_change != 0:
            nx, ny = (0, block) if y < foody else (0, -block)
        else:
            nx, ny = (block, 0) if x < foodx else (-block, 0)
    return nx, ny