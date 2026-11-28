import requests
import sys

while True:
    try:
        user_id = int(input("Digite o id: "))
        if user_id <= 0 or not user_id:
            print('Apenas números inteiros positivos')
            continue
        break
        
    except ValueError:
        print('Digite apenas números')

url_users = "https://jsonplaceholder.typicode.com/users"
try:
    resposta_users = requests.get(f'{url_users}/{user_id}', timeout=10)
    resposta_users.raise_for_status()
    dados_users = resposta_users.json()
    if not dados_users:
        print('Usuário não encontrado')
        sys.exit()

except requests.exceptions.RequestException as erro:
    print(f'Erro: {erro}')
    sys.exit()

url_posts = "https://jsonplaceholder.typicode.com/posts"
parametros = {
    "userId": user_id
}

try:
    resposta_posts = requests.get(url_posts, params=parametros, timeout=10)
    resposta_posts.raise_for_status()
    dados_posts = resposta_posts.json()
    if not dados_posts:
        print('Esse usuário não tem publicações')
        sys.exit()

except requests.exceptions.RequestException as erro:
    print(f'Erro: {erro}')
    sys.exit()

url_comments = "https://jsonplaceholder.typicode.com/comments"

qtd_comentarios_p_post = []
total_comentarios = 0
titulos = []
#print(f'Nome: {dados_users["name"]}')
#print(f'E-mail: {dados_users["email"]}')
#print(f'Cidade: {dados_users["address"]["city"]}\n\n')

print(f'{len(dados_posts)} Publicações')
for post in dados_posts:
    id_post = post["id"]

    parametros_comments = {
        "postId": id_post
    }

    
    try:
        resposta_comments = requests.get(url_comments, params=parametros_comments, timeout=10)
        resposta_comments.raise_for_status()
        dados_comments = resposta_comments.json()
            
    except requests.exceptions.RequestException as erro:
        print(f'Erro: {erro}')
        sys.exit()



    print(post["title"])
    print(post["body"])

    
    print("COMENTÁRIOS: \n")

    if dados_comments:
        for comentario in dados_comments:
            print(f'Título: {comentario["name"]}')
            print(f'Conteúdo: {comentario["body"]}\n')
        print(f'{len(dados_comments)} Comentários')

    else:
        print('Nenhum comentário encontrado')

    qtd_comentarios_p_post.append(
        {
            "id_post": id_post,
            "qtd_comentarios": len(dados_comments)
        }
    )

    titulos.append(
        {
            #colocar id do post
            "Título": post["title"],
            "qtd_caracteres": len(post["title"])
        }
    )

    total_comentarios += len(dados_comments)

print(f'{qtd_comentarios_p_post} comentários')
mais_comentada = max(qtd_comentarios_p_post, key=lambda x: x["qtd_comentarios"])
print(f'Publicação mais comentada desse usuário: {mais_comentada}')
print(f'{total_comentarios} comentários Totais') 
maior_titulo = max(titulos, key=lambda x: x["qtd_caracteres"])
print(f'Maior título: {maior_titulo}')

    







