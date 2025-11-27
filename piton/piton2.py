# Instale a biblioteca recomendada
# pip install -U google-generativeai

import google.generativeai as genai

# configure sua chave da API
genai.configure(api_key="SUA_API_KEY_AQUI")

# Prompt do sistema (contexto)
prompt_sistema = """
Você é um chatbot especializado em engenharia automotiva de alto desempenho.
Explique de forma didática, segura e educacional o processo de projetar um carro de Fórmula 1.
Não forneça instruções perigosas nem detalhes de fabricação industrial. Explique apenas os conceitos, etapas de engenharia, aerodinâmica, segurança e regulamentações — de forma conceitual e passo a passo, como para um estudante.
"""

# Criando o modelo Gemini 3.0 Pro (preview)
model = genai.GenerativeModel(
    model_name="gemini-3-pro-preview",  # ou a versão atual conforme liberada
    system_instruction=prompt_sistema
)

print("🤖 Chatbot de Engenharia F1 iniciado com Gemini 3.0\n")
while True:
    user_input = input("Você: ")
    if user_input.lower() in ["sair", "exit", "quit"]:
        print("Encerrando chatbot...")
        break

    response = model.generate_content(user_input)
    print("\nChatbot:", response.text, "\n")
