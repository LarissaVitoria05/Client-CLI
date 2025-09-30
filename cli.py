import argparse
import json
import http.client

API_HOST = "localhost"
API_PORT = 8000  # ajuste se sua API rodar em outra porta

def request(method, path, body=None):
    conn = http.client.HTTPConnection(API_HOST, API_PORT)
    headers = {"Content-Type": "application/json"}
    conn.request(method, path, body=json.dumps(body) if body else None, headers=headers)
    response = conn.getresponse()
    data = response.read().decode()
    conn.close()
    try:
        return json.loads(data)
    except:
        return data

# Rotas conforme sua API -----------------------------

def list_tasks():
    print(json.dumps(request("GET", "/tasks"), indent=2, ensure_ascii=False))

def create_task(titulo, descricao):
    body = {"titulo": titulo, "descricao": descricao}
    print(json.dumps(request("POST", "/tasks", body), indent=2, ensure_ascii=False))

def get_task(task_id):
    print(json.dumps(request("GET", f"/tasks/{task_id}"), indent=2, ensure_ascii=False))

def update_task(task_id):
    print(json.dumps(request("PATCH", f"/tasks/{task_id}"), indent=2, ensure_ascii=False))

def delete_task(task_id):
    print(json.dumps(request("DELETE", f"/tasks/{task_id}"), indent=2, ensure_ascii=False))

# CLI -------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Cliente CLI para gerenciamento de tarefas")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("list", help="Lista todas as tarefas")

    create_parser = subparsers.add_parser("create", help="Cria uma nova tarefa")
    create_parser.add_argument("titulo", help="Título da tarefa")
    create_parser.add_argument("descricao", help="Descrição da tarefa")

    get_parser = subparsers.add_parser("get", help="Busca uma tarefa pelo ID")
    get_parser.add_argument("id", help="ID da tarefa")

    update_parser = subparsers.add_parser("update", help="Atualiza uma tarefa")
    update_parser.add_argument("id", help="ID da tarefa")
    

    delete_parser = subparsers.add_parser("delete", help="Remove uma tarefa")
    delete_parser.add_argument("id", help="ID da tarefa")

    args = parser.parse_args()


    if args.command == "list":
        list_tasks()
    elif args.command == "create":
        create_task(args.titulo, args.descricao)
    elif args.command == "get":
        get_task(args.id)
    elif args.command == "update":
        update_task(args.id)
    elif args.command == "delete":
        delete_task(args.id)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
