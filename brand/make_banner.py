"""Make the README banner with our own models: MAI-Image-2.7-Flash drafts, then a MAI-Image-2.7 final.

    DEMO_MODE=live .venv/bin/python brand/make_banner.py
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "recipes" / "lib"))

from dotenv import load_dotenv
from mai_image import MaiImage

load_dotenv(HERE.parent / ".env")
MODE = os.environ.get("DEMO_MODE", "replay")
credential = None
if MODE == "live":
    from azure.identity import DefaultAzureCredential

    credential = DefaultAzureCredential()
mai = MaiImage(os.environ.get("MICROSOFT_FOUNDRY_ENDPOINT"), here=HERE, mode=MODE, credential=credential)

PALETTE = ("warm cream background (#FFF6E9), chili red (#C8362B), saffron yellow (#FFC145), "
           "cardamom teal (#1F9E8C), ube purple (#6E3FA8), pomegranate pink (#D2245B), black-sesame outlines (#2A1A2E)")

BANNER = (
    "A joyful, wide web banner in a bold flat-vector sticker illustration style with thick dark outlines and soft grain. "
    "Overhead view of one long shared potluck table bursting with dishes from around the world: steaming dumplings in a bamboo "
    "basket, a pot of jollof rice, tamales, a tray of biryani, pierogi, injera with colourful stews, mochi, baklava, a big salad, "
    "a stack of flatbreads, bowls of noodles. Hands of many different skin tones reach in from every side passing plates. "
    "Among the dishes, a few tiny friendly robot-like kitchen gadget characters (a toaster, a blender, a camera, a microphone) "
    "carry their own dishes and wear party hats, as if every model brought a dish. Confetti, sprinkles and little sparkle shapes. "
    "No religious symbols, no holiday trees, no flags. "
    f"Colour palette: {PALETTE}. "
    "Large hand-lettered headline across the centre in a white rounded badge: \"#ModelPotluck\". "
    "Smaller subtitle under it: \"Food · Family · Friends · Models\". Text spelled exactly, crisp and legible."
)

SIZE = (2048, 768)
if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "drafts"
    if which == "drafts":
        for i in range(2):
            mai.generate(BANNER, f"banner-draft-{i + 1}", model="MAI-Image-2.7-Flash", size=SIZE)
    else:
        mai.generate(BANNER, "banner-final", model="MAI-Image-2.7", size=SIZE)
