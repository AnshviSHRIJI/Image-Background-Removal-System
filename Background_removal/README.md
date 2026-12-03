# Background removal module

This is my part of the image background-removal project. It takes an image, checks that it can be opened, removes the background, and saves the result as a PNG.

The background-removal step uses the pretrained U²-Net model through the `rembg` Python package. I am not training a model from scratch.

## Run it

Use Python 3.11, 3.12, or 3.13. Open a terminal in this folder and install the packages:

```bash
python -m pip install -r requirements.txt
```

Then run:

```bash
python demo.py photo.jpg result.png
```

The first time, the model may need to download, so it can take longer. The output is a PNG to keep the transparent background.

## Use it in the main app

```python
from background_removal import remove_background

result = remove_background("photo.jpg", "result.png")
```

The function returns the path to the saved image. The app can use that path to show a preview or let the user download it.

## Files

- `background_removal.py` contains the image processing function.
- `demo.py` is a small way to try it without the main app.
- `requirements.txt` lists the Python packages needed.

This folder runs by itself. If our main app uses a different language, we will need to connect it through an API or rewrite the same steps in that language.
