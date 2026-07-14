# ChatGPT API Product Listing Generator Report

## How the API integration works

This project uses the OpenAI API together with the Hugging Face dataset `ashraq/fashion-product-images-small`.

The program loads product images and metadata, converts each image into Base64 format, and sends both the image and product information to the OpenAI API.

The model generates:
- An SEO-friendly product title
- A detailed product description
- Five product features
- SEO keywords

The generated results are automatically saved into `products.json`.

## Challenges Faced

During development I had to:

- Set up a Python virtual environment
- Install the required packages
- Configure the OpenAI API key securely using a `.env` file
- Handle authentication errors
- Load the Hugging Face dataset correctly

After correcting the API key configuration, the program successfully generated listings for all products.

## Quality of the Generated Listings

The generated product listings were detailed, relevant and well structured.

Each listing contained:
- A descriptive SEO title
- A persuasive description
- Five useful product features
- SEO keywords

The outputs matched the supplied product images and metadata.

## Possible Improvements

Future improvements could include:

- Processing larger batches of products
- Exporting results directly to CSV
- Adding automatic retry logic for failed API requests
- Improving prompt engineering for even more detailed listings
- Creating listings in multiple languages