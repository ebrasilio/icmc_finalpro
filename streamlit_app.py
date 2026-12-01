import streamlit as st

#título
st.title("ICMC - 3a Escola web para meninas 2026/2027")

# título de sessão, cabeçalho e subcabeçalho
st.header("Cabeçalho", divider=True)
st.subheader("seção 1")
st.text("paragrafo da seçaão 1")# --> semelhante ao paragrafo do html

st.subheader("seção 2")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)

st.markdown(":wizard: :books:")
st.markdown("""---""")
st.markdown("HTML")
html_code = """ 
<h1 style='color: purple;'> Esse é um cabeçalho rosa</h1> 
<p style='color: yellow;'> Esse é um paragrafo amarelo</p>
"""
st.markdown(html_code, unsafe_allow_html=True)
st.markdown("""---""")
st.markdown("Imagens")

# imagens
colunas =st.columns(3)
st.write("nossas redes:")
colunas[0].image("img/4stations.png")
colunas[1].image("img/arvore.png")
colunas[2].image("img/chuva.png")

st.image("img/christmas-tree.gif")

st.markdown("""---""")
with st.form("cadastro"):
    # campos para o formulario aula 5:
    nome = st.text_input("Infomr seu nome:", placeholder="preencha seu nome")
    idade = st.number_input("Idade:", min_value=8, max_value=80, step=1)
    nasc = st.date_input("data nascimento: ", format="DD/MM/YYYY")
    horaAtual = st.time_input("selecione a hora", step=60) # a cada 15 minutos
    # para agendar step = tempo em segundos
    corPerfil = st.color_picker("selecione a cor")
    btnFormCadastro = st.form_submit_button("Cadastrar")
    # segurança na entrada do form
    if btnFormCadastro:
        if not nome:
            st.error("Preencha o campo nome")
        elif len(nome) < 3:
            st.error("Nome deve ter no mínimo 3 caracteres")    
        elif not idade:
            st.error("Preencha o campo idade")
        elif not nasc:
            st.error("Preencha o campo data de nascimento")
        elif not horaAtual:
            st.error("Preencha o campo hora")
        elif not corPerfil:
            st.error("Preencha o campo cor")
        else: 
            st.write("Nome: ",nome)
            st.write("Idade: ", idade)
            st.write("Nasc: ", nasc)
            st.write("Hora ", horaAtual)  
            st.success("Cadastro realizado com sucesso!") 
    
html_code = """
    <h1 style = 'color: {};'>Essa é a sua cor</h1>

""".format(corPerfil)
st.markdown(html_code, unsafe_allow_html=True)

# enviar formulario para banco????
# fazer validação
