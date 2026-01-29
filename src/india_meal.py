"""India-meal — Minimalist Indian Recipe Viewer

- 10 Indian recipes
- Minimalist UI
- Arrow keys (left/right) to switch recipes
- Generates a simple minimalist "picture" for each recipe at runtime (no external assets)

Build EXE (Windows):
  py -m pip install -r requirements.txt
  py -m pip install pyinstaller
  py -m PyInstaller --onefile --windowed --name IndiaMeal src\\india_meal.py
"""

from __future__ import annotations

import os
import sys
from dataclasses import dataclass
from pathlib import Path

import tkinter as tk
from tkinter import ttk

from PIL import Image, ImageDraw, ImageFont, ImageTk

APP_TITLE = "India-meal"


@dataclass
class Recipe:
    title: str
    time: str
    serves: str
    tags: str
    ingredients: list[str]
    steps: list[str]
    accent: tuple[int, int, int]


RECIPES: list[Recipe] = [
    Recipe(
        title="Butter Chicken (Murgh Makhani)",
        time="45–60 min",
        serves="3–4",
        tags="creamy • tomato • mild",
        ingredients=[
            "1 lb (450g) chicken thighs, bite-size",
            "1 tbsp butter + 1 tbsp oil",
            "1 small onion, minced",
            "3 cloves garlic, grated",
            "1 tbsp ginger, grated",
            "1 tsp garam masala",
            "1 tsp paprika or Kashmiri chili",
            "1/2 tsp turmeric",
            "1 cup crushed tomatoes",
            "1/2 cup cream (or coconut cream)",
            "Salt, sugar (pinch), cilantro",
        ],
        steps=[
            "Brown chicken in oil/butter; remove.",
            "Sauté onion, then garlic/ginger; add spices.",
            "Add tomatoes + pinch sugar; simmer 10 min.",
            "Blend (optional) for smooth sauce; return to pan.",
            "Add chicken; simmer 10–15 min. Stir in cream. Salt to taste.",
        ],
        accent=(196, 90, 74),
    ),
    Recipe(
        title="Chana Masala (Chickpea Curry)",
        time="30–40 min",
        serves="3–4",
        tags="vegan • pantry • tangy",
        ingredients=[
            "2 cans chickpeas (or 3 cups cooked)",
            "1 onion, diced",
            "3 cloves garlic + 1 tbsp ginger",
            "1 tbsp chana masala spice blend (or garam masala)",
            "1 tsp cumin",
            "1/2 tsp turmeric",
            "1 cup crushed tomatoes",
            "1–2 tsp lemon juice",
            "Salt, cilantro",
        ],
        steps=[
            "Sauté onion; add garlic/ginger.",
            "Bloom spices 30 seconds.",
            "Add tomatoes + chickpeas; simmer 15 min.",
            "Mash a few chickpeas for thickness.",
            "Finish with lemon + cilantro.",
        ],
        accent=(214, 148, 58),
    ),
    Recipe(
        title="Palak Paneer (Spinach + Cheese)",
        time="35–45 min",
        serves="3–4",
        tags="vegetarian • green • cozy",
        ingredients=[
            "10 oz (280g) spinach",
            "8 oz (225g) paneer, cubed",
            "1 onion",
            "2 cloves garlic + 1 tbsp ginger",
            "1 tsp cumin",
            "1/2 tsp garam masala",
            "1/2 cup yogurt or cream",
            "Salt, butter",
        ],
        steps=[
            "Blanch spinach 60–90s; blend to purée.",
            "Pan-sear paneer cubes; set aside.",
            "Sauté onion + garlic/ginger; add cumin.",
            "Stir in spinach purée; simmer 5–8 min.",
            "Add paneer + yogurt/cream; finish with garam masala.",
        ],
        accent=(74, 156, 96),
    ),
    Recipe(
        title="Aloo Gobi (Potato + Cauliflower)",
        time="35–50 min",
        serves="3–4",
        tags="vegan • dry curry • weeknight",
        ingredients=[
            "1 head cauliflower, florets",
            "2 potatoes, diced",
            "1 onion",
            "2 tsp cumin",
            "1 tsp coriander",
            "1/2 tsp turmeric",
            "1 tsp chili powder (optional)",
            "Salt, lemon, cilantro",
        ],
        steps=[
            "Sauté onion; bloom spices.",
            "Add potatoes + splash water; cover 10 min.",
            "Add cauliflower; cover until tender.",
            "Uncover to dry slightly; adjust salt.",
            "Finish with lemon + cilantro.",
        ],
        accent=(232, 196, 76),
    ),
    Recipe(
        title="Masoor Dal (Red Lentil Dal)",
        time="25–35 min",
        serves="3–4",
        tags="vegan • comforting • protein",
        ingredients=[
            "1 cup red lentils",
            "1 onion, diced",
            "2 cloves garlic",
            "1 tsp cumin",
            "1/2 tsp turmeric",
            "4 cups water/broth",
            "Tadka: 1 tbsp ghee/oil + mustard/cumin seeds + chili",
            "Salt, lemon",
        ],
        steps=[
            "Rinse lentils; simmer with water, turmeric, salt 12–15 min.",
            "Sauté onion/garlic with cumin; stir into dal.",
            "Make tadka: sizzle seeds in ghee; pour on top.",
            "Adjust thickness; finish with lemon.",
        ],
        accent=(210, 120, 68),
    ),
    Recipe(
        title="Chicken Tikka (Oven/Skillet)",
        time="30 min + marinate",
        serves="3–4",
        tags="smoky • high-protein",
        ingredients=[
            "1 lb (450g) chicken thighs",
            "1/2 cup yogurt",
            "1 tbsp lemon juice",
            "2 tsp garam masala",
            "1 tsp paprika",
            "1/2 tsp turmeric",
            "Garlic + ginger",
            "Salt",
        ],
        steps=[
            "Marinate chicken 30 min+ in yogurt, spices, lemon.",
            "Broil high (or hot skillet) until charred edges.",
            "Cook through (165°F/74°C).", 
            "Serve with onions, lemon, and chutney.",
        ],
        accent=(186, 72, 72),
    ),
    Recipe(
        title="Vegetable Biryani (Quick)",
        time="45–60 min",
        serves="4",
        tags="one-pot • fragrant",
        ingredients=[
            "2 cups basmati rice",
            "Mixed veg (peas, carrots, beans)",
            "1 onion, sliced",
            "2 tsp biryani masala (or garam masala + cumin)",
            "Whole spices: bay leaf, cardamom (optional)",
            "Yogurt (optional)",
            "Salt, fried onions, cilantro",
        ],
        steps=[
            "Rinse rice; parboil 6–7 min; drain.",
            "Cook onions + spices; add veg; season.",
            "Layer rice over veg; add splash water; cover low 15 min.",
            "Rest 10 min; fluff; top with herbs.",
        ],
        accent=(104, 104, 168),
    ),
    Recipe(
        title="Pav Bhaji (Spiced Veg Mash)",
        time="40–60 min",
        serves="4",
        tags="street food • buttery",
        ingredients=[
            "3 potatoes, boiled",
            "1 cup mixed veg (peas, cauliflower)",
            "1 onion + 1 bell pepper",
            "2 tomatoes, crushed",
            "2 tbsp pav bhaji masala",
            "Butter",
            "Buns/rolls + lemon + onion",
        ],
        steps=[
            "Sauté onion/pepper in butter; add tomatoes + spice.",
            "Add boiled veg; mash until smooth-ish.",
            "Simmer 10–15 min; add butter.",
            "Toast buns with butter.",
            "Serve with lemon + onions.",
        ],
        accent=(214, 92, 130),
    ),
    Recipe(
        title="Samosa-Style Potato Filling (No-fry)",
        time="25–35 min",
        serves="4",
        tags="snack • cumin • peas",
        ingredients=[
            "3 potatoes, boiled + diced",
            "1/2 cup peas",
            "1 tsp cumin seeds",
            "1 tsp garam masala",
            "1/2 tsp chili flakes",
            "Salt, lemon, cilantro",
        ],
        steps=[
            "Sizzle cumin seeds in oil.",
            "Add potatoes + peas + spices; toss.",
            "Cook 5–8 min; finish lemon + cilantro.",
            "Use in wraps, puff pastry, or as a bowl topping.",
        ],
        accent=(98, 168, 150),
    ),
    Recipe(
        title="Mango Lassi (Simple)",
        time="5 min",
        serves="2",
        tags="drink • sweet • cooling",
        ingredients=[
            "1 cup yogurt",
            "1 cup mango (fresh/frozen)",
            "1/2 cup milk (or water)",
            "1–2 tbsp honey/sugar",
            "Pinch cardamom (optional)",
        ],
        steps=[
            "Blend everything until smooth.",
            "Taste and adjust sweetness.",
            "Serve cold.",
        ],
        accent=(246, 182, 62),
    ),
]


def generate_recipe_image(recipe: Recipe, w=520, h=320) -> Image.Image:
    bg = (245, 246, 248)
    img = Image.new("RGB", (w, h), bg)
    d = ImageDraw.Draw(img)

    ax, ay = 22, 22
    # plate
    cx, cy = int(w * 0.62), int(h * 0.56)
    r1 = int(min(w, h) * 0.32)
    r2 = int(r1 * 0.78)
    d.ellipse((cx - r1, cy - r1, cx + r1, cy + r1), outline=(220, 223, 228), width=6)
    d.ellipse((cx - r2, cy - r2, cx + r2, cy + r2), outline=(230, 232, 236), width=4)

    # food blobs
    accent = recipe.accent
    for i in range(6):
        rr = int(r2 * (0.18 + 0.08 * (i % 3)))
        ox = int(cx + (i - 3) * 18 + (i % 2) * 8)
        oy = int(cy + ((i % 3) - 1) * 22)
        col = (
            int(accent[0] * (0.85 + 0.03 * i)),
            int(accent[1] * (0.85 + 0.03 * i)),
            int(accent[2] * (0.85 + 0.03 * i)),
        )
        d.ellipse((ox - rr, oy - rr, ox + rr, oy + rr), fill=col)

    # garnish
    d.ellipse((cx + r2 // 2 - 10, cy - r2 // 2 - 10, cx + r2 // 2 + 10, cy - r2 // 2 + 10), fill=(74, 156, 96))

    # title block
    d.rounded_rectangle((ax, ay, int(w * 0.50), ay + 74), radius=14, fill=(255, 255, 255), outline=(230, 232, 236))

    # fonts
    try:
        font_title = ImageFont.truetype("arial.ttf", 20)
        font_small = ImageFont.truetype("arial.ttf", 14)
    except Exception:
        font_title = ImageFont.load_default()
        font_small = ImageFont.load_default()

    d.text((ax + 14, ay + 12), recipe.title, fill=(25, 28, 36), font=font_title)
    d.text((ax + 14, ay + 42), f"{recipe.time} • serves {recipe.serves}", fill=(90, 98, 112), font=font_small)

    # accent bar
    d.rounded_rectangle((ax, ay + 86, ax + 180, ay + 102), radius=8, fill=accent)

    return img


class App(ttk.Frame):
    def __init__(self, root: tk.Tk):
        super().__init__(root, padding=14)
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("980x700")
        self.root.minsize(860, 640)

        self.recipes = RECIPES
        self.idx = 0

        # keybindings
        root.bind("<Left>", lambda _e: self.prev())
        root.bind("<Right>", lambda _e: self.next())
        root.bind("<Escape>", lambda _e: root.destroy())

        # layout
        self.pack(fill="both", expand=True)

        header = ttk.Frame(self)
        header.pack(fill="x")

        ttk.Label(header, text="India-meal", font=("Segoe UI", 18, "bold")).pack(side="left")
        self.counter = ttk.Label(header, text="")
        self.counter.pack(side="right")

        nav = ttk.Frame(self)
        nav.pack(fill="x", pady=(10, 10))
        ttk.Button(nav, text="← Previous", command=self.prev).pack(side="left")
        ttk.Button(nav, text="Next →", command=self.next).pack(side="left", padx=(8, 0))

        self.title = ttk.Label(self, text="", font=("Segoe UI", 16, "bold"))
        self.title.pack(anchor="w")
        self.meta = ttk.Label(self, text="", foreground="#555")
        self.meta.pack(anchor="w", pady=(0, 12))

        body = ttk.Frame(self)
        body.pack(fill="both", expand=True)

        left = ttk.Frame(body)
        left.pack(side="left", fill="y")

        right = ttk.Frame(body)
        right.pack(side="left", fill="both", expand=True, padx=(14, 0))

        self.img_label = ttk.Label(left)
        self.img_label.pack()

        self.ingredients = tk.Text(right, height=14, wrap="word")
        self.steps = tk.Text(right, height=14, wrap="word")

        ttk.Label(right, text="Ingredients", font=("Segoe UI", 12, "bold")).pack(anchor="w")
        self.ingredients.pack(fill="both", expand=True)

        ttk.Label(right, text="Steps", font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(10, 0))
        self.steps.pack(fill="both", expand=True)

        for t in (self.ingredients, self.steps):
            t.configure(state="disabled", bg="#fbfbfc")

        footer = ttk.Label(
            self,
            text="Tip: use ← / → arrows to switch recipes. Esc quits.",
            foreground="#666",
        )
        footer.pack(anchor="w", pady=(10, 0))

        self._photo = None
        self.render()

    def render(self):
        r = self.recipes[self.idx]
        self.counter.configure(text=f"{self.idx + 1} / {len(self.recipes)}")
        self.title.configure(text=r.title)
        self.meta.configure(text=f"{r.time} • serves {r.serves} • {r.tags}")

        img = generate_recipe_image(r)
        self._photo = ImageTk.PhotoImage(img)
        self.img_label.configure(image=self._photo)

        self._set_text(self.ingredients, "\n".join([f"• {x}" for x in r.ingredients]))
        self._set_text(self.steps, "\n".join([f"{i+1}. {x}" for i, x in enumerate(r.steps)]))

    def _set_text(self, widget: tk.Text, text: str):
        widget.configure(state="normal")
        widget.delete("1.0", "end")
        widget.insert("1.0", text.strip() + "\n")
        widget.configure(state="disabled")

    def prev(self):
        self.idx = (self.idx - 1) % len(self.recipes)
        self.render()

    def next(self):
        self.idx = (self.idx + 1) % len(self.recipes)
        self.render()


def main():
    root = tk.Tk()
    try:
        style = ttk.Style(root)
        style.theme_use("vista")
    except Exception:
        pass
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
