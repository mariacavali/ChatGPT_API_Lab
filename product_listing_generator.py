import base64
import json
from io import BytesIO
from pathlib import Path

from datasets import load_dataset
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()
OUTPUT_FILE = Path("products.json")


def encode_pil_image_to_base64(image):
    """Convert a PIL image into a base64 JPEG string."""
    buffer = BytesIO()
    image.convert("RGB").save(buffer, format="JPEG")
    return base64.b64encode(buffer.getvalue()).decode("utf-8")


def create_product_listing_prompt(product):
    """Create the product-listing prompt."""
    return f"""
You are an expert e-commerce copywriter.

Analyze the product image and create a professional product listing.

Product information:
- Name: {product["productDisplayName"]}
- Category: {product["masterCategory"]}
- Subcategory: {product["subCategory"]}
- Product type: {product["articleType"]}
- Colour: {product["baseColour"]}
- Gender: {product["gender"]}
- Usage: {product["usage"]}
- Season: {product["season"]}

Return valid JSON only, using this structure:

{{
  "title": "Catchy SEO-friendly title, maximum 60 characters",
  "description": "Detailed persuasive description of 150-200 words",
  "features": [
    "Feature 1",
    "Feature 2",
    "Feature 3",
    "Feature 4",
    "Feature 5"
  ],
  "keywords": "10-15 comma-separated SEO keywords"
}}

Mention visible colours, materials, design details and distinctive features.
Do not include markdown or code fences.
""".strip()


def generate_listing(product):
    """Send one product image and its metadata to OpenAI."""
    encoded_image = encode_pil_image_to_base64(product["image"])
    prompt = create_product_listing_prompt(product)

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "input_text",
                        "text": prompt,
                    },
                    {
                        "type": "input_image",
                        "image_url": f"data:image/jpeg;base64,{encoded_image}",
                    },
                ],
            }
        ],
    )

    raw_text = response.output_text.strip()
    return json.loads(raw_text)


def main():
    print("Loading three sample products...")

    dataset = load_dataset(
        "ashraq/fashion-product-images-small",
        split="train",
        streaming=True,
    )

    products = list(dataset.take(3))
    results = []

    for number, product in enumerate(products, start=1):
        print(f"\nProcessing product {number}: {product['productDisplayName']}")

        try:
            listing = generate_listing(product)

            results.append(
                {
                    "product_id": product["id"],
                    "original_name": product["productDisplayName"],
                    "metadata": {
                        "category": product["masterCategory"],
                        "subcategory": product["subCategory"],
                        "product_type": product["articleType"],
                        "colour": product["baseColour"],
                        "gender": product["gender"],
                        "usage": product["usage"],
                        "season": product["season"],
                    },
                    "generated_listing": listing,
                    "status": "success",
                }
            )

            print("Successful API call")
            print("Generated title:", listing["title"])

        except Exception as error:
            results.append(
                {
                    "product_id": product.get("id"),
                    "original_name": product.get("productDisplayName"),
                    "status": "error",
                    "error": str(error),
                }
            )

            print("Error handled:", error)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=2, ensure_ascii=False)

    print(f"\nFinished. Results saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()