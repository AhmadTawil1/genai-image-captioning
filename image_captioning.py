import gradio as gr
import numpy as np
from PIL import Image
from transformers import BlipForConditionalGeneration, AutoProcessor

processor = AutoProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")

def caption_image(input_image: np.array):
    # convert numpy array to PIL Image and convert to RGB
    raw_image = Image.fromarray(input_image).convert("RGB")

    # process the image
    inputs = processor(raw_image, return_tensors="pt")

    # generate caption
    outputs = model.generate(**inputs, max_length=50)

    # decode the generated tokens to text
    caption = processor.decode(outputs[0], skip_special_tokens=True)

    return caption

demo = gr.Interface(fn=caption_image, inputs="image", outputs="text")

if __name__ == "__main__":
    demo.launch()