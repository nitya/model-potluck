import re
from html import escape


class DuplicateDish(Exception):
    pass


class Potluck:
    VALID_COURSES = {"starter", "main", "side", "dessert", "drink"}

    def __init__(self):
        self._dishes = []

    @staticmethod
    def _clean_text(value) -> str:
        return re.sub(r"\s+", " ", str(value or "")).strip()

    @classmethod
    def _key(cls, value) -> str:
        return cls._clean_text(value).lower()

    @classmethod
    def _normalize_tags(cls, tags) -> list[str]:
        seen = set()
        cleaned = []
        items = [] if tags is None else ([tags] if isinstance(tags, str) else list(tags))
        for tag in items:
            normalized = cls._key(tag)
            if normalized and normalized not in seen:
                cleaned.append(normalized)
                seen.add(normalized)
        return cleaned

    def add(self, guest: str, dish: str, tags: list[str], course: str) -> None:
        guest_name = self._clean_text(guest)
        dish_name = self._clean_text(dish)
        if not dish_name:
            raise ValueError("dish cannot be empty")

        course_name = self._key(course)
        if course_name not in self.VALID_COURSES:
            valid = ", ".join(sorted(self.VALID_COURSES))
            raise ValueError(f"course must be one of: {valid}")

        for existing in self._dishes:
            if self._key(existing["dish"]) == self._key(dish_name):
                raise DuplicateDish(f"Dish already coming: {dish_name}")

        self._dishes.append(
            {
                "guest": guest_name,
                "dish": dish_name,
                "tags": self._normalize_tags(tags),
                "course": course_name,
            }
        )

    def dishes(self) -> list[dict]:
        return [
            {
                "guest": dish["guest"],
                "dish": dish["dish"],
                "tags": list(dish["tags"]),
                "course": dish["course"],
            }
            for dish in self._dishes
        ]

    def dishes_for(self, diet: str, include_stricter: bool = False) -> list[dict]:
        wanted = {self._key(diet)}
        if include_stricter and wanted == {"vegetarian"}:
            wanted.add("vegan")

        result = []
        for dish in self._dishes:
            if set(dish["tags"]) & wanted:
                result.append(
                    {
                        "guest": dish["guest"],
                        "dish": dish["dish"],
                        "tags": list(dish["tags"]),
                        "course": dish["course"],
                    }
                )
        return result

    def who_brings(self, dish: str) -> str | None:
        target = self._key(dish)
        if not target:
            return None
        for dish_data in self._dishes:
            if self._key(dish_data["dish"]) == target:
                return dish_data["guest"]
        return None

    def nudge(self) -> str | None:
        desserts = [dish for dish in self._dishes if dish["course"] == "dessert"]
        mains = [dish for dish in self._dishes if dish["course"] == "main"]

        if not desserts:
            return "Need dessert to round out the feast."
        if not mains:
            return "Add a main dish so the table has more than dessert."
        return None

    def render_html(self) -> str:
        items = self.dishes()
        nudge_text = self.nudge()

        cards = []
        for item in items:
            if item["tags"]:
                tag_items = "".join(f"<li>{escape(tag)}</li>" for tag in item["tags"])
            else:
                tag_items = "<li>no dietary tags</li>"

            cards.append(
                f"""
                <li class="card">
                  <p class="course">{escape(item["course"])}</p>
                  <h3>{escape(item["dish"])}</h3>
                  <p class="byline">Bringing: <strong>{escape(item["guest"])}</strong></p>
                  <ul class="tags" aria-label="Dietary tags for {escape(item['dish'])}">
                    {tag_items}
                  </ul>
                </li>
                """
            )

        if cards:
            list_html = "<ul class=\"cards\">" + "".join(cards) + "</ul>"
        else:
            list_html = '<p class="empty">No dishes yet. Share a first plate and let the feast begin.</p>'

        if nudge_text:
            nudge_html = (
                f'<div class="nudge" role="status" aria-live="polite">'
                f"<strong>Friendly nudge:</strong> {escape(nudge_text)}</div>"
            )
        else:
            nudge_html = (
                '<div class="nudge ok" role="status" aria-live="polite">'
                "Everything looks balanced — bring on the feast!</div>"
            )

        return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Potluck Party</title>
  <style>
    :root {{
      color-scheme: light;
      --warm-cream: #fffaf2;
      --warm-gold: #f4c979;
      --gold-deep: #d07a1d;
      --cinnamon: #7a3d1c;
      --berry: #7c2d3b;
      --sage: #eaf6ee;
      --sage-deep: #2e6c46;
      --ink: #3e2e22;
      --card: rgba(255,255,255,0.85);
      --border: #efcf9b;
      --tag-bg: #f3efe8;
      --tag-ink: #524536;
    }}

    * {{ box-sizing: border-box; }}

    body {{
      margin: 0;
      font-family: "Segoe UI", Tahoma, Geneva, Verdana, sans-serif;
      background: linear-gradient(180deg, #fff7ee 0%, #ffe7be 100%);
      color: var(--ink);
    }}

    main {{
      max-width: 960px;
      margin: 0 auto;
      padding: 2.5rem 1rem 3rem;
    }}

    .header {{
      margin-bottom: 1.5rem;
    }}

    .eyebrow {{
      margin: 0 0 0.5rem;
      font-size: 0.74rem;
      font-weight: 700;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--gold-deep);
    }}

    h1 {{
      margin: 0;
      font-size: clamp(2.1rem, 4vw, 3.25rem);
      line-height: 1.1;
    }}

    .nudge {{
      margin-top: 1rem;
      padding: 0.85rem 1rem;
      border-left: 5px solid var(--gold-deep);
      border-radius: 0.8rem;
      background: #fff2cf;
      color: #52331b;
      box-shadow: 0 4px 10px rgba(122, 61, 28, 0.06);
    }}

    .nudge.ok {{
      border-left-color: var(--sage-deep);
      background: var(--sage);
      color: #224d33;
    }}

    section {{
      margin-top: 1.5rem;
    }}

    h2 {{
      margin: 0 0 1rem;
      font-size: 1.5rem;
    }}

    .cards {{
      list-style: none;
      margin: 0;
      padding: 0;
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 1rem;
    }}

    .card {{
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 1rem;
      padding: 1rem;
      box-shadow: 0 8px 22px rgba(122, 61, 28, 0.08);
    }}

    .course {{
      display: inline-block;
      margin: 0 0 0.65rem;
      padding: 0.3rem 0.6rem;
      border-radius: 999px;
      font-size: 0.7rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      background: #f7ddaa;
      color: #724910;
    }}

    h3 {{
      margin: 0 0 0.35rem;
      font-size: 1.4rem;
      line-height: 1.25;
    }}

    .byline {{
      margin: 0 0 0.8rem;
      color: #5f4724;
    }}

    .tags {{
      list-style: none;
      display: flex;
      flex-wrap: wrap;
      gap: 0.45rem;
      margin: 0;
      padding: 0;
    }}

    .tags li {{
      display: inline-block;
      padding: 0.32rem 0.7rem;
      border-radius: 999px;
      background: var(--tag-bg);
      border: 1px solid #ebd5af;
      color: var(--tag-ink);
      font-size: 0.8rem;
      line-height: 1.2;
    }}

    .empty {{
      margin: 0;
      padding: 1rem 1.1rem;
      border-radius: 0.8rem;
      border: 1px dashed #d6b67b;
      background: rgba(255,255,255,0.7);
      color: #5b3a25;
    }}

    @media (max-width: 480px) {{
      main {{
        padding-top: 2rem;
      }}

      .card {{
        padding: 0.85rem;
      }}
    }}
  </style>
</head>
<body>
  <main>
    <header class="header">
      <p class="eyebrow">Potluck party</p>
      <h1>Who is bringing what?</h1>
      {nudge_html}
    </header>

    <section aria-labelledby="table-heading">
      <h2 id="table-heading">On the table</h2>
      {list_html}
    </section>
  </main>
</body>
</html>"""
