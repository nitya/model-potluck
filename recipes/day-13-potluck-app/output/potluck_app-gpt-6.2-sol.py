from html import escape


class DuplicateDish(Exception):
    """Raised when a dish is already on the potluck list."""


def _dish_key(dish: str) -> str:
    return " ".join(dish.split()).casefold()


class Potluck:
    _COURSES = ("starter", "main", "side", "dessert", "drink")

    def __init__(self) -> None:
        self._dishes: list[dict] = []
        self._guests_by_dish: dict[str, str] = {}

    def add(self, guest: str, dish: str, tags: list[str], course: str) -> None:
        key = _dish_key(dish)
        if key in self._guests_by_dish:
            raise DuplicateDish(f"{dish!r} is already coming.")
        if course not in self._COURSES:
            raise ValueError(f"Unknown course: {course!r}")
        self._dishes.append(
            {"guest": guest, "dish": dish, "tags": list(tags), "course": course}
        )
        self._guests_by_dish[key] = guest

    @staticmethod
    def _copy(entry: dict) -> dict:
        return {**entry, "tags": entry["tags"].copy()}

    def dishes(self) -> list[dict]:
        return [self._copy(entry) for entry in self._dishes]

    def dishes_for(self, diet: str, include_stricter: bool = False) -> list[dict]:
        accepted = {diet}
        if include_stricter and diet == "vegetarian":
            accepted.add("vegan")
        return [
            self._copy(entry)
            for entry in self._dishes
            if accepted.intersection(entry["tags"])
        ]

    def who_brings(self, dish: str) -> str | None:
        return self._guests_by_dish.get(_dish_key(dish))

    def nudge(self) -> str | None:
        courses = {entry["course"] for entry in self._dishes}
        if "dessert" not in courses:
            return "Room for something sweet! Would someone like to bring a dessert?"
        if courses == {"dessert"}:
            return "Dessert is covered! Could someone bring a main dish to share?"
        return None

    def render_html(self) -> str:
        cards = []
        for entry in self._dishes:
            tags = "".join(f"<li>{escape(tag)}</li>" for tag in entry["tags"])
            dietary = (
                f'<ul class="tags" aria-label="Dietary tags">{tags}</ul>'
                if tags
                else '<p class="untagged">No dietary tags listed</p>'
            )
            cards.append(
                f'<li class="card"><p class="course">{escape(entry["course"])}</p>'
                f'<h3>{escape(entry["dish"])}</h3>'
                f'<p class="guest">Brought by <strong>{escape(entry["guest"])}</strong></p>'
                f"{dietary}</li>"
            )

        count = len(cards)
        menu = (
            '<ul class="menu" role="list">' + "".join(cards) + "</ul>"
            if cards
            else '<p class="empty">No dishes on the list yet. What would you like to share?</p>'
        )
        nudge = self.nudge()
        note = (
            '<aside class="note" aria-label="A little nudge">'
            '<span aria-hidden="true">✦</span>'
            f"<p><strong>A little nudge</strong>{escape(nudge)}</p></aside>"
            if nudge is not None
            else ""
        )
        return (
            """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Potluck Table</title>
<style>
  * { box-sizing: border-box; }
  body {
    margin: 0; color: #382822; background: #fbf5e9;
    font: 1rem/1.55 system-ui, sans-serif; overflow-wrap: anywhere;
  }
  .hero {
    padding: clamp(2rem, 6vw, 4.5rem) 1rem;
    text-align: center; color: #fff8ed; background-color: #792d25;
    background-image: radial-gradient(#ffffff18 1px, transparent 1px);
    background-size: 18px 18px; border-bottom: 5px solid #e8ad59;
  }
  .eyebrow, .course {
    font-size: .78rem; font-weight: 750; letter-spacing: .13em;
    text-transform: uppercase;
  }
  .eyebrow { margin: 0; color: #ffdfa2; }
  h1, h2, h3 { font-family: Georgia, serif; line-height: 1.12; }
  h1 { margin: .2em 0; font-size: clamp(2.5rem, 8vw, 5rem); }
  .hero p:last-child { margin: .7rem 0 0; }
  main { max-width: 65rem; margin: auto; padding: 2rem 1.25rem 3rem; }
  .section-title {
    display: flex; align-items: baseline; justify-content: space-between;
    gap: .5rem 1rem; flex-wrap: wrap; border-bottom: 1px solid #cfb9a0;
    padding-bottom: .65rem; margin-bottom: 1rem;
  }
  h2 { font-size: 2rem; margin: 0; }
  .count, .guest, .untagged { color: #604b40; }
  .menu {
    list-style: none; margin: 0; padding: 0; display: grid; gap: 1rem;
    grid-template-columns: repeat(auto-fit, minmax(min(100%, 16rem), 1fr));
  }
  .card, .empty {
    background: #fffdf7; border: 1px solid #dfcbb5; border-radius: .85rem;
    padding: 1.15rem 1.25rem; box-shadow: 0 3px 0 #eadccb;
  }
  .course { margin: 0 0 .45rem; color: #8a372a; }
  h3 { margin: 0; font-size: 1.45rem; }
  .guest { margin: .45rem 0 .75rem; }
  .tags { display: flex; flex-wrap: wrap; gap: .4rem; margin: 0; padding: 0; }
  .tags li {
    display: block; padding: .15rem .65rem; border-radius: 1rem;
    color: #294c37; background: #e3efdf; font-size: .88rem;
  }
  .untagged { margin: 0; font-size: .88rem; }
  .note {
    display: flex; gap: .8rem; align-items: baseline; margin-top: 1.5rem;
    padding: .85rem 1rem; background: #fae9bf; border-left: 4px solid #a86622;
    border-radius: .45rem; color: #52361d;
  }
  .note p { margin: 0; }
  .note strong { display: block; }
</style>
</head>
<body>
<header class="hero">
  <p class="eyebrow"><span aria-hidden="true">✦ &nbsp;</span> A meal to share <span aria-hidden="true">&nbsp; ✦</span></p>
  <h1>The Potluck Table</h1>
  <p>Good food, good company, and a little bit of everything.</p>
</header>
<main>
  <section aria-labelledby="menu-title">
    <div class="section-title">
      <h2 id="menu-title">What’s on the table</h2>
"""
            f'      <span class="count">{count} {"dish" if count == 1 else "dishes"}</span>\n'
            "    </div>\n"
            f"    {menu}\n"
            "  </section>\n"
            f"  {note}\n"
            "</main>\n</body>\n</html>"
        )
