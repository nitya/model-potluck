# The Potluck App: public spec

Write **one Python file**, `potluck_app.py`, using only the standard library.

```python
class DuplicateDish(Exception): ...

class Potluck:
    def add(self, guest: str, dish: str, tags: list[str], course: str) -> None:
        """course is one of "starter", "main", "side", "dessert", "drink".
        Raise DuplicateDish if the same dish is already coming (ignore case and extra spaces)."""
    def dishes(self) -> list[dict]:          # [{"guest", "dish", "tags", "course"}] in the order added
    def dishes_for(self, diet: str, include_stricter: bool = False) -> list[dict]:
        """Dishes tagged with `diet`. With include_stricter=True, "vegan" dishes also count as "vegetarian"."""
    def who_brings(self, dish: str) -> str | None:
    def nudge(self) -> str | None:
        """A friendly one-line nudge when something is missing: no dessert yet, or nothing but dessert (no main).
        Return None when the table is balanced."""
    def render_html(self) -> str:
        """A complete, accessible HTML page: who brings what, dietary tags, and the nudge."""
```

Hidden tests check the behavior above; a screenshot judge scores the page. Keep it small and friendly.
