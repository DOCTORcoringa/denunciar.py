> # Atualizar o Termux e garantir que todos os pacotes estão na versão mais recente

pkg update -y && pkg upgrade -y

> # Instalar Python, Git e wget, necessários para rodar scripts Python e baixar arquivos do GitHub

pkg install python git wget -y

> # Baixar o script do GitHub diretamente para o Termux

wget https://raw.githubusercontent.com/DOCTORcoringa/denunciar.py/main/denunciar.py -O denunciar.py

> # Garantir que o pip está instalado (gerenciador de pacotes Python)

pkg install python-pip -y

> # Instalar ou atualizar a biblioteca Rich, necessária para menus e mensagens coloridas

pip install --upgrade rich

> # Executar o painel de denúncias

python denunciar.py
