# Image Upload Interface

## My contribution

I created the image upload screen for the Image Background Removal System.

My upload screen lets the user select a JPG or PNG image. I check that the selected file can actually be opened as an image, then I display an original-image preview. If the file is invalid, I show a helpful error message.

When the image is valid, my `render_upload()` function returns the Streamlit uploaded file. The rest of the app can read every uploaded byte by calling `getvalue()`.

My contribution covers image selection, validation, and preview only. Background removal and downloading the processed PNG are separate features. My module does not run an AI model or process the background.

## What each file does

- `upload_ui.py` – I define `render_upload()`. It displays the file picker, checks the selected image, shows its preview, and returns the uploaded file or `None`.
- `demo_upload.py` – I use this file to run and demonstrate my upload screen on its own.
- `README.md` – I explain my contribution, setup steps, integration example, tests, and presentation script.

## Run my demo in VS Code on Windows

I open the extracted project folder in VS Code. I select **Terminal → New Terminal** and use PowerShell.

I run these commands one by one:

```powershell
py -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
python -m pip install streamlit pillow
streamlit run demo_upload.py
```

If PowerShell blocks virtual-environment activation, I run this command in the same terminal and then activate the environment again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\\.venv\\Scripts\\Activate.ps1
```

The demo should open in my browser. If it does not open automatically, I use the local URL printed in the terminal, usually `http://localhost:8501`.

## How the main app can use my function

I keep `upload_ui.py` in the same folder as the main Streamlit app, or make sure its folder is on Python's import path.

The main app imports and calls my function with these two lines:

```python
from upload_ui import render_upload
uploaded_file = render_upload()
```

When an image has been selected and validated, the main app can access all its bytes:

```python
if uploaded_file is not None:
    image_bytes = uploaded_file.getvalue()
```

The main app can pass `image_bytes` to the background-removal function using the interface agreed by the project. My upload module does not assume how that separate function is implemented.

## Tests I can demonstrate

### Valid-image test

1. I run the demo.
2. I select a real `.jpg`, `.jpeg`, or `.png` image.
3. I expect to see the original image and the message **“Image ready.”**
4. I can confirm that the returned uploaded file contains bytes by checking `uploaded_file.getvalue()`.

### Invalid-file test

1. I create a text file containing `This is not an image`.
2. I rename a copy to `not-an-image.jpg`.
3. I run the demo and select that file.
4. I expect to see a helpful message saying that the file could not be opened as an image. My function returns `None`.

The file picker filters by extension, and my code also checks the actual file contents. Renaming a text file to use a JPG extension does not make it a valid image.

## My 30-second mentor explanation

“Hello, I created the image upload screen for our Image Background Removal System. My screen lets the user select a JPG or PNG image. I validate that the selected file is a real image and display its original preview. If the file is invalid, I show a helpful error message. Once the image is valid, my `render_upload()` function returns the uploaded file. The main app can access all the image bytes using `getvalue()`. My contribution focuses on uploading, validation, and preview; background removal and processed-image downloading are separate features.”

## Checks performed while creating this package

- I checked Python syntax for `upload_ui.py` and `demo_upload.py`.
- I tested a valid PNG using a test double for the Streamlit interface. The image was accepted, previewed, and returned with its original bytes.
- I tested text content saved with a `.jpg` filename. It was rejected and the function returned `None`.
- I checked that the ZIP contains the three expected files at its root.
- I did not run the Streamlit browser interface in the package-creation environment because Streamlit was not installed there. I can run the live demo locally using the PowerShell commands above.
