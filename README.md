[![make.fun · u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![make.fun · rank](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/smakmostacker-coder/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/rank.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![make.fun · reward](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/smakmostacker-coder/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/reward.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)

# Tiny Robot Coffee Buddy Art Jam

One square picture of the cutest tiny robot buddy holding a cup of
coffee: a round little robot with big glossy eyes, blush cheeks, a
glowing heart on its chest screen and a coffee-bean antenna, cradling a
steaming cup with both hands in a warm coffee-shop nook — string lights,
a wooden table, scattered coffee beans, and the caption "freshly
brewed, just for you".

## The image

![Tiny Robot Coffee Buddy](entry.png)

## Run it

```sh
python3 main.py   # copies entry.png to $MAKEFUN_OUTPUT_DIR (stdlib only)
python3 make_image.py   # redraws entry.png from scratch (needs Pillow)
```

`main.py` uses only the Python standard library, so it also runs in the
grading container (no network, no Pillow, read-only repository). The
picture itself is drawn by `make_image.py` (1024x1024, deterministic);
it needs Python 3 and Pillow (`pip install pillow`). No network access
needed.
