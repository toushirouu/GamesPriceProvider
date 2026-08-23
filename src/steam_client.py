from dataclasses import dataclass
from decimal import Decimal

import requests


@dataclass
class GamePrice:
    app_id: int
    name: str
    price: Decimal | None
    currency: str | None
    is_free: bool


class SteamClient:
    BASE_URL = "https://store.steampowered.com/api/appdetails"

    def __init__(
        self,
        country_code: str = "pl",
        language: str = "polish",
    ):
        self.country_code = country_code
        self.language = language

    def get_game(self, app_id: int) -> GamePrice | None:
        response = requests.get(
            self.BASE_URL,
            params={
                "appids": app_id,
                "cc": self.country_code,
                "l": self.language,
            },
            timeout=10,
        )

        response.raise_for_status()

        data = response.json()
        game_data = data.get(str(app_id))

        if not game_data or not game_data.get("success"):
            return None

        game = game_data["data"]

        if game.get("is_free"):
            return GamePrice(
                app_id=app_id,
                name=game["name"],
                price=Decimal("0"),
                currency=None,
                is_free=True,
            )

        price = game.get("price_overview")

        if not price:
            return GamePrice(
                app_id=app_id,
                name=game["name"],
                price=None,
                currency=None,
                is_free=False,
            )

        return GamePrice(
            app_id=app_id,
            name=game["name"],
            price=Decimal(price["final"]) / 100,
            currency=price["currency"],
            is_free=False,
        )