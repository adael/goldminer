import glob


def assets_path(name: str):
    return f"assets/{name}"


# fonts
font_default = assets_path("proggy/ProggySquare.ttf")

# songs
songs = glob.glob(assets_path("music/*.mp3"))

# waves
wav_pickaxe = assets_path("sound/actions/61307__mv4824__pick-axe.wav")
