**SAMMIBB - SISTEMA DE ANÁLISE E MONITORAMENTO DE MEMBROS DA IGREJA BATISTA BETEL**

Seja bem-vindo ao SAMMIBB! O projeto pode ser utilizado para criar uma estrutura de dados acerca das células e dos membros das igrejas.
Células são pequenos grupos que se encontram semanalmente para falar da Palavra de Deus e têm o objetivo de cuidar das pessoas mais proximamente. Cada célula possui um líder, que tem o papel de auxiliar os membros participantes na caminhada da Fé.

Se você deseja implementar esse programa para a sua igreja, o projeto é Open Source.
Para rodar o projeto no seu computador, siga os seguintes passos:
1. Tenha o VS CODE instalado;
2. Entre no VS CODE e abra a pasta que você irá utilizar para clonar o projeto;
3. Abra o terminal do VS CODE e digite o comando "git clone https://github.com/pedroarthurgt/Projeto-de-PDS";
5. Depois de verificar que os arquivos estão corretos, continue no terminal e use cd ".\Projeto-de-PDS\" para acessar a pasta do projeto;
6. Escreva o comando "python -m venv ./venv" para criar o seu ambiente virtual;
7. Depois de criar o ambiente virtual, é necessário ativá-lo usando o comando ".\venv\Scripts\activate";
8. Instale as devidas extensões com o comando "pip install -r requirements.txt"
9. Se não houver, então, o Wamp Server instalado, baixe-o no site "wampserver.net".
10. Após o ter instalado, inicie-o.
11. Crie, então, um banco de dados no MySQL com o nome db_sammibb
12. Digite então, no terminal do VS CODE o comando "python manage.py migrate".
13. Por fim, digite o comando "python manage.py runserver" para rodar o SAMMIBB.
   
Pronto! Você está rodando nosso projeto. 
