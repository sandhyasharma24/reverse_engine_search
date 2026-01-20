import torch
import open_clip
from PIL import Image
import os

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# Load CLIP model
model, _, preprocess = open_clip.create_model_and_transforms(
    "ViT-B-32",
    pretrained="openai"
)
model = model.to(DEVICE)
model.eval()

# Load embeddings
DATA_PATH = os.path.join("data", "jewellery_clip_embeddings.pt")
DATA = torch.load(DATA_PATH, map_location="cpu")

EMBEDDINGS = DATA["embeddings"]
PATHS = DATA["paths"]
CATEGORIES = DATA["categories"]

DATASET_ROOT = os.path.abspath("../dataset")


@torch.no_grad()
def search_image(query_image_path, category, top_k=5):
    # Load query image
    img = Image.open(query_image_path).convert("RGB")
    img_tensor = preprocess(img).unsqueeze(0).to(DEVICE)

    # Encode query
    q_emb = model.encode_image(img_tensor)
    q_emb = q_emb / q_emb.norm(dim=-1, keepdim=True)

    results = []

    for path, emb, cat in zip(PATHS, EMBEDDINGS, CATEGORIES):
        if cat != category:
            continue

        sim = (q_emb.cpu() @ emb.unsqueeze(0).T).item()

        filename = os.path.basename(path)
        local_path = os.path.join(DATASET_ROOT, cat, filename)

        if os.path.exists(local_path):
            results.append((local_path, sim))

    results.sort(key=lambda x: x[1], reverse=True)
    return results[:top_k]
