import streamlit as st

# Configuração da página (deve ser o primeiro comando Streamlit)
st.set_page_config(page_title="Primeiro Streamlit",page_icon="💫")

# Título Principal
st.title("Bem vindo ao meu primeiro app do Streamlit 💫")

st.header("Mille Amorim | Fullstack Developer em formação")
st.write("""Este é o início da minha jornada como programador e jogador de RPG""")

st.divider()

## Secção interativa
st.subheader("Quem está acessando hoje?")
nome = st.text_input("Digite seu nome:")

if nome:
    st.success(f"Olá, {nome}! É um prazer ter você aqui explorando o Streamlit.")
    
    # Exemplo de seleção de interesse
    interesse = st.selectbox(
        "O que você quer ver primeiro?",
        ["Meu Cadastro de Alunos", "Minha Agenda de Tarefas", "Campanha de Odoltilia"]
    )
    
    st.info(f"Excelente escolha! Vamos focar em: {interesse}")

# Rodapé simples
st.sidebar.markdown("---")
st.sidebar.write("⚡ Criado por Mille")


