import requests
from PIL import Image
from transformers import BlipForConditionalGeneration, AutoProcessor

# Load the pretrained processor and model
processor = AutoProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")

# load image
image_path = "image.png"

# convert it into an RGB format
image = Image.open(image_path).convert("RGB")

# text is optional
text = "the image of"
inputs = processor(images=image, text=text, return_tensors="pt")

# generate caption
outputs = model.generate(**inputs, max_length=50)

# decode the generated tokens to text
caption = processor.decode(outputs[0], skip_special_tokens=True)

# print the caption
print(caption)