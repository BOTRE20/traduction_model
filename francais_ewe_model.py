from transformers import MarianMTModel, MarianTokenizer

def traduire_fr_vers_ewe(texte_fr: str) -> str:
    """
    Traduit un texte du français vers l'éwé
    en utilisant le modèle Helsinki-NLP/opus-mt-fr-ee.
    """
    model_name = "Helsinki-NLP/opus-mt-fr-ee"
    tokenizer = MarianTokenizer.from_pretrained(model_name)
    model = MarianMTModel.from_pretrained(model_name)

    # Préparation du texte
    inputs = tokenizer(texte_fr, return_tensors="pt", padding=True)
    outputs = model.generate(**inputs)
    texte_ewe = tokenizer.decode(outputs[0], skip_special_tokens=True)

    return texte_ewe


# Exemple d'utilisation
if __name__ == "__main__":
    texte_fr = "merci beaucoup"
    traduction = traduire_fr_vers_ewe(texte_fr)
    print("Français :", texte_fr)
    print("Éwé :", traduction)
