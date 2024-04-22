from random import randrange
from goldminer import assets, settings
from pygame import mixer

mixer.pre_init(44100, -16, 8, 512)
mixer.init()

# music
playing = False
current_song = 0
music_enabled = settings.MUSIC_ENABLED


def songs_available():
    return len(assets.songs) > 0


def prepare_music():
    global current_song, music_enabled

    if not settings.MUSIC_ENABLED:
        return

    if not songs_available():
        print("Musica desactivada porque no hay temas disponibles.")
        music_enabled = False
        return

    current_song = randrange(0, len(assets.songs) - 1)


def play_music():
    global playing

    if not music_enabled:
        return

    mixer.music.load(assets.songs[current_song])
    mixer.music.play()
    playing = True


def stop_music():
    global playing

    if not music_enabled:
        return

    mixer.music.stop()
    playing = False


def next_song():
    global current_song

    if not music_enabled:
        return

    if current_song + 1 < len(assets.songs):
        current_song += 1
    play_music()


# sounds
pick_axe = mixer.Sound(assets.wav_pickaxe)
