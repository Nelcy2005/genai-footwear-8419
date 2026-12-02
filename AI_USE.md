# AI_USE.md: Declaration of AI tool use

**Student:** Nelcy V | **Course:** MDS510A-5 Applied Generative AI | **Project:** ESE Assessment A

## 1. Tool used
- **Claude (Anthropic)**, used in a chat session on 25 Nov 2026 to 1 DEC 2026.
- No other AI tool was used to write code or text for this project.
  
## 2. What I asked and what I kept
| # | What I asked Claude | What I kept | What I did myself |
|---|---|---|---|
| 1 | To read my assignment spreadsheet and explain the project step by step | The step-by-step plan and my personal parameters (seed 8419, k = 50, lr 3e-5, 64 px, latent 64, beta 1, T = 500 linear, N = 1100, Twist 4) | Read the brief and chose how to organise my time |
| 2 | A Colab notebook covering Parts 1a-1d, 2a-2e, Twist 4 and the Gradio app | The notebook structure and code for each part, which I ran cell by cell | Ran it on Colab, checked the outputs, read the code to prepare for the viva |
| 3 | Help setting up Kaggle, Hugging Face and Colab secrets | Instructions for tokens and secret names | Created my own accounts and tokens and entered them in Colab Secrets |
| 4 | Fixes for errors I met while running the notebook | The fixes listed in section 3 | Pasted the errors and tested each fix |
| 5 | A template for the model card and this file | Both files, with my real numbers filled in | Replaced the placeholders with my own results |

Things I did without AI: wrote the 50 extra sentences in `data/my_sentences.txt`, chose and ran the experiments, wrote the hand-written working, and wrote the report text. (Edit this line to match what you actually did.)

## 3. Places where the AI was wrong or I had to correct it
1. **Wrong notebook cell format.** Claude's instruction put `!mkdir -p data` above `%%writefile` in the same cell. That gave a `SyntaxError`, because `%%writefile` must be the first line of the cell. I split it into two cells.
2. **Kaggle download did not match my token.** The notebook assumed the old Kaggle username-and-key login, but my Kaggle account gave a single new-style token. I downloaded the dataset zip by hand, uploaded it to Google Drive, and replaced the download lines with an unzip command.
3. **CNN training crashed in Keras.** The first CNN cell failed with `ValueError: dtype='string' is not a valid dtype for Keras type promotion`. Converting the labels and data types did not fix it. Claude then gave me a hand-written training loop with `tf.GradientTape`, which worked. I can explain it as: forward pass, loss, gradients, weight update.
4. **CNN accuracy was below the target.** The first CNN reached 0.727 test accuracy, below the required 0.75. I retrained it with random flips, small brightness changes, batch normalisation, and best-validation-weights selection. It then reached 0.755.
5. **Scoring cell used the wrong model.** After the Keras error, an old cell rebuilt an untrained `cnn`, so the scoring output showed a mean confidence of 0.20 and only two predicted classes. I re-ran the improved training cell and then the scoring cell.
