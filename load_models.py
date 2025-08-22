from transformers import AutoTokenizer, AutoModelForSequenceClassification

# Model names from Hugging Face
MODELS = {
    "FinBERT": "yiyanghkust/finbert-tone",
    "RoBERTa-base": "cardiffnlp/twitter-roberta-base-sentiment-latest",
    "BERT-base-uncased": "bert-base-uncased",
    "DeBERTa": "microsoft/deberta-base"
}

def load_model_and_tokenizer(model_name):
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSequenceClassification.from_pretrained(model_name)
    return tokenizer, model

def load_all_models():
    loaded = {}
    for name, hf_name in MODELS.items():
        print(f"Loading {name}...")
        tokenizer, model = load_model_and_tokenizer(hf_name)
        loaded[name] = {"tokenizer": tokenizer, "model": model}
    return loaded

if __name__ == "__main__":
    models = load_all_models()
    print("All models Loaded")