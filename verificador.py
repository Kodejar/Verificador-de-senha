"""Verificador de força de senhas."""
import getpass
import string

SENHAS_COMUNS = {
    "123456", "123456789", "12345678", "password", "senha", "senha123",
    "qwerty", "abc123", "111111", "123123", "admin", "brasil",
}


def avaliar_senha(senha):
    """Retorna a classificação da senha e uma lista de sugestões."""
    if senha.lower() in SENHAS_COMUNS:
        return "Fraca", ["Esta senha é muito comum. Escolha outra."]

    criterios = [
        (len(senha) >= 12, "Use pelo menos 12 caracteres."),
        (any(c.islower() for c in senha), "Adicione letras minúsculas."),
        (any(c.isupper() for c in senha), "Adicione letras maiúsculas."),
        (any(c.isdigit() for c in senha), "Adicione números."),
        (any(c in string.punctuation for c in senha), "Adicione símbolos (ex.: ! @ #)."),
    ]
    sugestoes = [dica for atendido, dica in criterios if not atendido]
    pontos = len(criterios) - len(sugestoes)

    if len(senha) < 8 or pontos <= 2:
        forca = "Fraca"
    elif len(senha) < 12 or pontos < 5:
        forca = "Média"
    else:
        forca = "Forte"
    return forca, sugestoes


def main():
    print("=== Verificador de Força de Senhas ===")
    senha = getpass.getpass("Digite uma senha (ela não aparece na tela): ")
    forca, sugestoes = avaliar_senha(senha)
    print(f"\nForça da senha: {forca}")
    for dica in sugestoes:
        print(f"- {dica}")


if __name__ == "__main__":
    main()
