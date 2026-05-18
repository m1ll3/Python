import streamlit as st

# Configuração da página (deve ser o primeiro comando Streamlit)
st.set_page_config(page_title="Streamlit Mille", page_icon="✨")

# Título Principal
cor_do_cabecalho = "#851c2c"

st.markdown(f"""
<style>
    /* Altera a cor de todos os st.header() do aplicativo */
    h2 {{
        color: {cor_do_cabecalho} !important;
        font-weight: bold;
    }}
</style>
""", unsafe_allow_html=True)

# --- SEU CÓDIGO CONTINUA IGUAL ---

# Título Principal
st.title("Bem vindo ao meu app do Streamlit")

# Este cabeçalho automaticamente vai herdar a cor vinho que definimos ali em cima!
st.header("Mille Amorim | Fullstack Developer em formação")
st.write("""Este é o início da minha jornada como programador fullstack""")

st.divider()

## Secção interativa
st.subheader("Quem está acessando hoje?")
nome = st.text_input("Digite seu nome:")

if nome:
    st.success(f"Olá, {nome}! É um prazer ter você aqui explorando o Streamlit.")
    interesse = st.selectbox(
        "O que você quer ver primeiro?",
        ["Github", "Linkedin", "Linguagens", "Backstory"],
        index=None,
        placeholder="Selecione uma opção..."
    )
    if interesse:
        st.info(f"Excelente escolha! Vamos focar em: {interesse}")
        st.divider() # Linha para separar o menu do conteúdo que vai abrir    
    
    # --- AQUI ESTÁ A MÁGICA PARA ABRIR AS SEÇÕES ---
        if interesse == "Github":
            st.markdown("### Meu Github")
            st.write("Aqui você pode encontrar meus Githubs para acessar todo o meu portifólio e linguagens de interesse")
        
        #--- Aqui vou fazer uma caixa separada para dar destaque ao conteúdo e com um botão clicável---#
            with st.container(border=True):
                col_titulo, col_botao = st.columns([3, 1])
                with col_titulo:
                    st.markdown("**🔗 Link Útil: Github**")
                    link_github = "https://github.com/m1ll3"
                    st.caption(link_github)
                with col_botao:
                # Centraliza o botão verticalmente para alinhar com o texto ao lado
                    st.markdown(
                        f'<div style="display: flex; align-items: center; height: 100%; min-height: 50px;">'
                        f'  <a href="{link_github}" target="_blank" style="width: 100%; text-decoration: none;">'
                        f'    <button style="width:100%; border-radius:5px; background-color:#4A0E17; color:white; border:none; padding:8px; font-weight:bold; cursor:pointer;">'
                        f'      Acessar 🚀'
                        f'    </button>'
                        f'  </a>'
                        f'</div>', 
                        unsafe_allow_html=True
                    )

        elif interesse == "Linkedin":
            st.markdown("### Meu Linkedin")
            st.write("Aqui você pode acompanhar minha trajetória profissional até hoje, dos cursos feitos a pretensões para o futuro")
            with st.container(border=True):
                col_titulo, col_botao = st.columns([3, 1])
                with col_titulo:
                    st.markdown("**🔗 Link Útil: LinkedIn**")
                    link_linkedin = "https://www.linkedin.com/in/mille-amorim/"
                    st.caption(link_linkedin)
                with col_botao:
                # Centraliza o botão verticalmente para alinhar com o texto ao lado
                    st.markdown(
                        f'<div style="display: flex; align-items: center; height: 100%; min-height: 50px;">'
                        f'  <a href="{link_linkedin}" target="_blank" style="width: 100%; text-decoration: none;">'
                        f'    <button style="width:100%; border-radius:5px; background-color:#4A0E17; color:white; border:none; padding:8px; font-weight:bold; cursor:pointer;">'
                        f'      Acessar 💼'
                        f'    </button>'
                        f'  </a>'
                        f'</div>', 
                        unsafe_allow_html=True
                    )
        
        elif interesse == "Linguagens":
            st.markdown("### Minhas linguagens")
            st.write("Aqui você pode encontrar as linguagens que já trabalho:")
            with st.container(border=True):
                coluna1, coluna2, coluna3 = st.columns(3)
                with coluna1:
                    st.markdown("* Python")
                    st.markdown("* Java")
                    st.markdown("* Streamlit")
                with coluna2:
                    st.markdown("* CSS")
                    st.markdown("* HTML")
                    st.markdown("* JavaScript")
                with coluna3:
                    st.markdown("* Inglês")
                    st.markdown("* Português")
                    st.markdown("* Espanhol")
        
        elif interesse == "Backstory":
            with st.container(border=True):
                st.markdown("### Prazer, Mille Amorim!")
                st.write("Tenho 33 anos, moro com minha esposa maravilhosa e nossa família gastronômica: "
                "4 gatos e 1 cachorra (todos em casa têm nome de comida). Sou apaixonado por esportes — "
                "pratico basquete, karatê, natação e escalada — e nas horas vagas adoro focar a mente "
                "com jogos de tabuleiro, D&D e sudoku.")
                st.markdown("### Minha Jornada na Tecnologia")
                st.write("Atualmente, trabalho como Analista de Suporte em uma empresa B2B e curso "
                "Ciência da Computação. Estou em transição de carreira há alguns anos e o meu grande "
                "objetivo atual é migrar do suporte para atuar diretamente como Desenvolvedor.")
                st.markdown("### O que me move?")
                st.write("Sou movido por desafios. Gosto de rotinas dinâmicas, aprendo rápido e funciono "
                "muito bem trabalhando sob pressão. Estou pronto para criar soluções reais com código "
                "e evoluir como desenvolvedor fullstack!")

# --- CONFIGURAÇÃO DO RODAPÉ PERSONALIZADO EMBAIXO ---
cor_fundo = "#851c2c"  # Vinho Escuro
cor_texto = "#FFFFFF"  # Branco

custom_footer = f"""
<style>
.custom-footer {{
    position: fixed;
    left: 0;
    bottom: 0;
    width: 100%;
    background-color: {cor_fundo};
    color: {cor_texto};
    text-align: center;
    padding: 12px;
    font-size: 14px;
    font-weight: bold;
    border-top: 2px solid #2B050B;
    z-index: 100;
}}
</style>

<div class="custom-footer">
    <p>⚡ Create by Mille © 2026</p>
</div>
"""

# Injeta o rodapé estilizado na página
st.markdown(custom_footer, unsafe_allow_html=True)