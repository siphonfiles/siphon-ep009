"""Ep. 006 thumbnail assets (HF credits, approved by the owner 5 Dec 2026, 22:25).
- Thomas: Qwen-Image-Edit-2511 from the canonical portrait (same identity), two expressions, chest up,
  plain dark background (cut out later on CPU with BiRefNet and composited).
- Backgrounds: Z-Image-Turbo, 2048x1152, two crash scenes, no text, no logos.
Usage: python scripts/gen_thumb_assets_ep006.py <out_dir>"""
import json, os, shutil, sys, time
from gradio_client import Client, handle_file

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
PORTRAIT = "presenter/thumb_ep006/portrait_v1_896x1152.png"
TOKEN = os.environ["HF_TOKEN"]
log = []

def first_path(g):
    item = g[0]; img = item.get("image") if isinstance(item, dict) else item
    return img["path"] if isinstance(img, dict) else img

KEEP = ("Keep his face, hair, short stubble and his plain dark charcoal crew-neck sweater exactly as in image 1, same man. "
        "Chest-up portrait, body turned slightly to the left of frame, head turned toward the camera. "
        "Plain seamless near-black background. Photorealistic, 85mm lens, natural skin texture.")
THOMAS = {
    "skeptic": ("The man from image 1, now with a sceptical, knowing expression: one eyebrow clearly raised, eyes narrowed slightly, "
                "a faint wry half-smile, looking straight into the lens as if asking 'really, again?'. "
                "Dramatic lighting: a strong deep red glow from the left side of frame lights one side of his face, "
                "a cool electric-blue rim light outlines his hair and shoulder on the right. " + KEEP),
    "stunned": ("The man from image 1, now looking stunned and serious: eyes wide open, brows slightly raised and drawn together, "
                "lips parted a little, as if he has just seen a price chart collapse, looking straight into the lens. "
                "Dramatic lighting: deep red light from below and from the left, like the glow of a red screen, "
                "a thin cool blue rim light on the right edge of his face and shoulder. " + KEEP),
}
BG = {
    "coin_shatter": ("A giant golden coin with a simple engraved B symbol cracking apart in mid-air and falling into a dark abyss, "
                     "shards of gold breaking off and tumbling, deep crimson red light from below, dark navy smoke, "
                     "cinematic dramatic composition, the coin on the left half of the frame, the right half dark and empty, "
                     "photorealistic, high contrast, no text, no letters, no logos."),
    "red_candle": ("A single enormous red price candlestick plunging straight down through a dark glass trading floor, "
                   "the glass cracking around it, red glow and sparks, thin red chart lines falling down the dark background, "
                   "cinematic, high contrast, deep navy and crimson palette, the candle on the left third of the frame, "
                   "the right side dark and empty, photorealistic, no text, no numbers, no logos."),
}

q = Client("Qwen/Qwen-Image-Edit-2511", token=TOKEN)
for i, (name, prompt) in enumerate(THOMAS.items()):
    t = time.time()
    try:
        g, _ = q.predict(images=[{"image": handle_file(PORTRAIT), "caption": None}], prompt=prompt, seed=21 + i,
                         randomize_seed=False, true_guidance_scale=4.0, num_inference_steps=30, height=1152, width=896,
                         rewrite_prompt=False, api_name="/infer")
        dst = os.path.join(OUT, f"thomas_{name}.png"); shutil.copy(first_path(g), dst)
        log.append(dict(kind="thomas", name=name, seconds=round(time.time() - t, 1), file=dst))
    except Exception as e:
        log.append(dict(kind="thomas", name=name, error=f"{type(e).__name__}: {e}"))
    print(log[-1], flush=True)

z = Client("Tongyi-MAI/Z-Image-Turbo", token=TOKEN)
for i, (name, prompt) in enumerate(BG.items()):
    t = time.time()
    try:
        g, used, _ = z.predict(prompt=prompt, resolution="2048x1152 ( 16:9 )", seed=700 + i, steps=8, shift=3.0,
                               random_seed=False, gallery_images=[], api_name="/generate")
        dst = os.path.join(OUT, f"bg_{name}.png"); shutil.copy(first_path(g), dst)
        log.append(dict(kind="bg", name=name, seconds=round(time.time() - t, 1), file=dst))
    except Exception as e:
        log.append(dict(kind="bg", name=name, error=f"{type(e).__name__}: {e}"))
    print(log[-1], flush=True)
json.dump(log, open(os.path.join(OUT, "log.json"), "w"), indent=2)
