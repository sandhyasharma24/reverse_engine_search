print("SCRIPT STARTED")

import torch
print("TORCH IMPORTED")

DATA_PATH = "app/data/jewellery_clip_embeddings.pt"
print("Path exists:", DATA_PATH)

data = torch.load(DATA_PATH, map_location="cpu")
print("DATA LOADED")

print(type(data))
print(data.keys())
