import torch
from pathlib import Path

from streamlit import cache_resource
from transformers import AutoImageProcessor, AutoModelForImageClassification

MODEL_PATH = Path(__file__).resolve().parents[1] / "model"


@cache_resource
def load_model():
	processor = AutoImageProcessor.from_pretrained(
		str(MODEL_PATH),
		local_files_only=True,
	)
	model = AutoModelForImageClassification.from_pretrained(
		str(MODEL_PATH),
		use_safetensors=True,
		local_files_only=True,
	)
	model.eval()
	return processor, model

def get_breed(image):
	processor, model = load_model()
	inputs = processor(images=image, return_tensors="pt")
	
	with torch.inference_mode():
		logits = model(**inputs).logits[0]
		probabilities = torch.softmax(logits, dim=-1)
		score, class_index = probabilities.max(dim=0)
	
		breed = model.config.id2label[class_index.item()].replace("_", " ")

	return breed, score

def format_probabilities(probabilities):
	# niedokoczona funkcja do formatowania prawdopodobieństw
	return 0