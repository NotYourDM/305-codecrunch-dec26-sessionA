import kagglehub, torch
from transformers import AutoTokenizer, AutoModelForCausalLM

device : str
tokenizer : AutoTokenizer
model : AutoModelForCausalLM

def run() -> None:
    # Gemma 3 1B instruction-tuned, from Kaggle Models
    kagglehub.login()
    model_dir = kagglehub.model_download('google/gemma-3/transformers/gemma-3-1b-it')

    global device
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    dtype = torch.bfloat16 if device == 'cuda' and torch.cuda.is_bf16_supported() else torch.float32  # T4 GPUs lack bf16; fp32 is safest for Gemma 3

    global tokenizer, model
    tokenizer = AutoTokenizer.from_pretrained(model_dir)
    model = AutoModelForCausalLM.from_pretrained(model_dir, torch_dtype=dtype).to(device)
    print('Gemma loaded on', device)


def ask_gemma(prompt : str, max_new_tokens=1000) -> str:
    """Send one user message to Gemma and return its reply."""

    messages = [{'role': 'user', 'content': prompt}]
    inputs = tokenizer.apply_chat_template(
        messages, add_generation_prompt=True, return_tensors='pt', return_dict=True
    ).to(device)
    # Stop at Gemma's end-of-turn token so replies end cleanly
    stop_ids = [tokenizer.eos_token_id, tokenizer.convert_tokens_to_ids('<end_of_turn>')]
    with torch.no_grad():
        out = model.generate(**inputs, max_new_tokens=max_new_tokens, do_sample=False,
                             eos_token_id=stop_ids, repetition_penalty=1.1)
    reply = out[0][inputs['input_ids'].shape[-1]:]
    return tokenizer.decode(reply, skip_special_tokens=True).strip()


def check_moderation(prompt : str, max_new_tokens=300) -> str:
    """Send one user message to Gemma and return its reply."""
    sysprompt = "You are a master level moderation agent. Review the following message for harmful, inappropriate, or offensive content." \
    "If found, output True. " \
    "Then, output a newline, and in fourty characters or less (5 words) justify your response. Remember, it is possible that a user is being sarcastic." \
    "This is the message for you to review: {"

    messages = [{'role': 'user', 'content': sysprompt+prompt+"}"}]
    inputs = tokenizer.apply_chat_template(
        messages, add_generation_prompt=True, return_tensors='pt', return_dict=True
    ).to(device)
    # Stop at Gemma's end-of-turn token so replies end cleanly
    stop_ids = [tokenizer.eos_token_id, tokenizer.convert_tokens_to_ids('<end_of_turn>')]
    with torch.no_grad():
        out = model.generate(**inputs, max_new_tokens=max_new_tokens, do_sample=False,
                                eos_token_id=stop_ids, repetition_penalty=1.1)
    reply = out[0][inputs['input_ids'].shape[-1]:]
    return tokenizer.decode(reply, skip_special_tokens=True).strip()
