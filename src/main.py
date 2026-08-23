from steam_client import SteamClient


def main():
    steam = SteamClient()

    games = [
        730,       # Counter-Strike 2
        570,       # Dota 2
        1245620,   # Elden Ring
    ]

    print("Steam Prices")
    print()
    print("| Game | App ID | Price | Currency |")
    print("|---|---:|---:|---|")

    for app_id in games:
        game = steam.get_game(app_id)

        if game is None:
            print(f"| Unknown | {app_id} | - | - |")
            continue

        print(
            f"| {game.name} "
            f"| {game.app_id} "
            f"| {game.price} "
            f"| {game.currency or '-'} |"
        )


if __name__ == "__main__":
    main()