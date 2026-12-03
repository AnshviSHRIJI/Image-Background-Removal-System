# My contribution

## Part name

Image Processing and Background Removal

## What my code does

1. Checks that the input file exists.
2. Checks that its file type is supported.
3. Opens the image and fixes its orientation if it has camera orientation data.
4. Passes it to the pretrained U²-Net model using `rembg`.
5. Saves the result as a PNG with transparency.

The code does not train U²-Net. It uses the pretrained model for the background-removal step.

## Questions I should be able to answer

**What did you work on?**  
I wrote the Python image-processing function that checks an image, runs the background-removal model, and saves the result as a transparent PNG.

**Why did you use PNG?**  
PNG can keep transparency. JPEG cannot.

**What is U²-Net doing here?**  
It predicts which parts of the image belong to the main subject. The background-removal library uses that prediction to make the background transparent.

**Did you train the model?**  
No. It is a pretrained model. My part is connecting it to our image-processing flow.

**What can go wrong?**  
It may leave some background around the subject or remove a small part of the subject. Hair, blurry edges, transparent objects, or a subject that looks like the background can be difficult.

**How does the main app use my code?**  
The app passes the uploaded file path to `remove_background`. The function returns the path of the PNG it created.

## Before presenting

Run the demo with a few different photos. Be ready to show one good result and explain any imperfect edges. Only say that the main app uses this module after the team has connected it.
