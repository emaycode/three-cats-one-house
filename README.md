# Three Cats, One House

A small pixel-art browser game about three rescue cats sharing one home: Gordita, Ash and Coco.
Each cat has its own challenge. It runs in any modern browser and works with a keyboard on a laptop or with on-screen buttons on a tablet.

![Choose your cat](screenshots/choose-cat.png)

## Play

Open `index.html` in a browser. It is a single self-contained file (all art and sound are built in), so it also works on GitHub Pages without any setup.

## The challenges

| Cat | Challenge | Goal |
| --- | --- | --- |
| Gordita | Great Escape | Sneak from her window spot to the front door while it's open. Stay up high to stay out of sight, and smack Ash and Coco out of the way. |
| Ash | Hide and Seek | Stay hidden for 60 seconds. Hiding makes him sneeze, and an ACHOO gives his spot away. |
| Coco | Night Prank | At night, scare the boys with her glowing red eyes when they peek out, without making so much noise that someone comes in. |

Every challenge opens with a "How to play" card.

**Keyboard:** move with Left/Right or A/D, jump with Up/W/Space, and use Down/S for the cat's action (smack, hide, or eyes/hide). P pauses and M goes back to the menu.
**Tablet:** use the on-screen arrows and the JUMP and action buttons. Tap II to pause.

| | |
| --- | --- |
| ![Ash](screenshots/ash.png) | ![Gordita](screenshots/gordita.png) |
| ![Coco](screenshots/coco.png) | ![How to play](screenshots/how-to-play.png) |

There is also a short story intro showing where each cat came from before they found their home.

## How it's made

- Plain HTML5 canvas and JavaScript, with no libraries. Sound effects and the intro music are made with the Web Audio API.
- All pixel art is drawn by small Python scripts using Pillow, so every sprite can be regenerated or tweaked in code.

### Project layout

```
index.html          the built game (play this)
src/template.html   game code; art gets inlined where /*ASSETS*/ is
src/build.py        inlines the PNGs from art/ into the template
art/                sprites and backgrounds used by the game
art-tools/          Python scripts that draw everything in art/
screenshots/        images for this README
```

### Rebuild

```sh
# optional: redraw all art (needs Python 3 and Pillow)
sh art-tools/build_art.sh

# build the playable game
python3 src/build.py art src/template.html index.html
```

## Credits

Made with love for three very real cats.
