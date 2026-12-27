# Verificador de Força de Senhas

Programa em Python que classifica uma senha como **Fraca**, **Média** ou **Forte** e sugere melhorias.

## O que ele verifica
- Tamanho da senha
- Letras minúsculas e maiúsculas, números e símbolos
- Se está em uma pequena lista de senhas comuns

## Como executar
Requer Python 3.6 ou superior, sem bibliotecas externas.

```bash
python verificador.py
```

## Exemplo
```
=== Verificador de Força de Senhas ===
Digite uma senha (ela não aparece na tela):

Força da senha: Média
- Use pelo menos 12 caracteres.
- Adicione símbolos (ex.: ! @ #).
```

## Segurança e limitações
A senha não é salva nem enviada para lugar nenhum. Este é um projeto de estudo: as regras são simples, e uma senha "Forte" aqui não tem garantia de ser segura.
