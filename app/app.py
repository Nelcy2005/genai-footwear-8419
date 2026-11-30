import gradio as gr

def catalog_pipeline(user_prompt):
    # 1. Refine user prompt with fine-tuned GPT-2
    torch.manual_seed(SEED)
    refined = generate_custom(ft_model, user_prompt, max_new_tokens=20, temperature=0.8, top_k=TOP_K)
    sd_prompt = f"Studio product photography of {refined}, clean white background, sharp focus"
    
    # 2. Compute BERT cosine similarity between original and refined prompt
    embs = bert_embed([user_prompt, refined])
    bert_sim = float(cosine_similarity([embs[0]], [embs[1]])[0][0])
    
    # 3. Generate image with Stable Diffusion
    gen = torch.Generator("cuda").manual_seed(SEED)
    img = sd_pipe(sd_prompt, guidance_scale=7.5, num_inference_steps=25, generator=gen).images[0]
    
    # 4. Predict product class using trained CNN classifier
    arr = np.expand_dims(np.array(img.resize((IMG_SIZE, IMG_SIZE)), dtype=np.float32) / 255.0, axis=0)
    probs = cnn_clf.predict(arr, verbose=0)[0]
    pred_class = f"{CLASSES[int(np.argmax(probs))]} ({np.max(probs)*100:.1f}%)"
    
    return refined, img, pred_class, round(bert_sim, 4)

demo = gr.Interface(
    fn=catalog_pipeline,
    inputs=gr.Textbox(label="Enter short product prompt", value="Black leather formal loafers"),
    outputs=[
        gr.Textbox(label="Refined Prompt (Fine-Tuned GPT-2)"),
        gr.Image(label="Generated Product Image (Stable Diffusion)"),
        gr.Textbox(label="CNN Predicted Class & Confidence"),
        gr.Number(label="BERT Prompt Faithfulness (Cosine Similarity)")
    ],
    title="Footwear & Accessories Catalogue Generation Assistant (2548419)"
)
demo.launch(share=True)
