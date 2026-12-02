# Model Card: Footwear and Accessories Catalogue Generation Assistant

**Author:** Nelcy V (Reg. No. 2548419), M.Sc. Data Science, MDS510A-5 Applied Generative AI
**Version:** 1.0 (ESE Assessment A mini project, December 2026)

## 1. Purpose
A small research prototype that helps draft e-commerce catalogue content for footwear and accessories. A user types a short prompt. A fine-tuned GPT-2 expands it into a catalogue-style prompt, Stable Diffusion generates a product-style image, a CNN predicts the product class, and BERT scores how close the refined prompt is to the original. It is a learning project, not a production system.

## 2. Components
| Component | Model | Trained by me |
|---|---|---|
| Text generator | GPT-2 small, fine-tuned (lr 3e-5, 1-2 epochs) | Fine-tuned on my corpus |
| Text embeddings | bert-base-uncased (mean pooling) | Pretrained, used as is |
| GAN / DCGAN | Convolutional generator and discriminator, latent dim 64 | Yes, from scratch |
| VAE | Convolutional VAE, latent dim 64, beta = 1 | Yes, from scratch |
| Image generator | Stable Diffusion v1.5 | Pretrained, used as is |
| Classifier | Small CNN, 6 classes, 64 x 64 input | Yes, from scratch |

## 3. Data and licences
- **Images and text:** Fashion Product Images (Small), Kaggle (paramaggarwal/fashion-product-images-small). I used 6 article types: Casual Shoes, Sports Shoes, Flip Flops, Sandals, Formal Shoes, Watches. 1100 images were sampled at 64 x 64 with seed 8419 (80/10/10 split). Check the licence on the Kaggle dataset page and cite it in the report.
- **Text corpus:** more than 800 sentences built from `productDisplayName` and metadata, plus 50 sentences I wrote myself (`data/my_sentences.txt`). Split 80/10/10 with seed 8419.
- **Pretrained models:** GPT-2 (MIT licence), BERT (Apache 2.0), Stable Diffusion v1.5 (CreativeML OpenRAIL-M).

## 4. Intended use
- Drafting product descriptions and concept images for catalogue ideas.
- Teaching and comparison of generative models (GAN, VAE, diffusion).

**Not intended for:** publishing generated images as real product photos, making product claims (material, size, brand, quality), or any decision about people.

## 5. Performance (from my notebook)
| Measure | Result |
|---|---|
| CNN test accuracy (real images) | 0.755 (110 test images) |
| GPT-2 validation perplexity, base | 192.7011409071635 |
| GPT-2 validation perplexity, fine-tuned | 3.1299630717889526 |
| On-domain BERT classifier test accuracy | 1.0 |
| CNN accuracy on Stable Diffusion images (5 prompts) | 0.2 |
| CNN class spread on DCGAN / VAE images | [86 15 23 32 30 14], [12 34  9 11 40 94] |
| Copying check: mean / min nearest-training distance | mean 36.8 / min 15.1 |

## 6. Bias
- Only 6 product types, so the system knows nothing about other items.
- Classes are not perfectly balanced, and the CNN may favour the larger ones.
- The data comes from one online retailer, so styles, colours, price levels and the gender labels (Men, Women, Unisex) reflect that shop and region.
- Stable Diffusion and GPT-2 were trained on large web data that I did not inspect, so they can carry cultural and stereotyped associations, for example between gender and colour or product type.

## 7. Misuse risks
- Creating fake product listings or misleading images that look like real photos.
- Imitating a real brand's products or names.
- Generated text may state false details (materials, sizes, claims). A person must check it before use.

## 8. Limitations
- Images are 64 x 64, so DCGAN and VAE outputs are small and blurry.
- Only 1100 training images, short training, and no hyperparameter search.
- DCGAN and VAE are unconditional, so I can only score them with the CNN's predicted class, not against an intended class.
- Stable Diffusion was not trained on my data, so it may produce product types outside my 6 classes.
- The copying check used pixel distance on 50 images. It cannot rule out copying of style or composition.
- The prompt-style experiment (Twist 4) uses only 5 prompts per style, so its conclusions are weak.

## 9. Ethical notes
All tokens are kept in Colab secrets. AI tools used in building this project are declared in `AI_USE.md`.
