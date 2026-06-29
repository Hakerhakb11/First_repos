import socket
from views import *

URLS = {
    '/': index,
    '/omsu': omsu
}


def parse_request(request):
    parsed = request.split(' ')
    method = parsed[0]
    url = parsed[1]
    lines = request.split('\r\n')
    for line in lines:
        if "sec-ch-ua:" in line:
            lines = line.split('"')
            browser = lines[9]
            return (method, url, browser)


def generate_headers(method, url):
    if method not in ['GET', 'POST']:
        return ('HTTP/1.1 405 Method not allowed\n\n', 405)
    if url not in URLS:
        return ('HTTP/1.1 404 Not found\n\n', 404)
    return ('HTTP/1.1 200 OK\n\n', 200)


def generate_content(code, url, method, request):
    if code == 404:
        return '<h1>404</h1><p>Not found</p>'
    if code == 405:
        return '<h1>405</h1><p>Method not allowed</p>'
    return URLS[url]()


def generate_response(request):
    method, url, browser = parse_request(request)
    if method == 'POST':
        messages = request.split('\r\n\r\n')
        message = messages[1]
        print('\n\n( ', message, ' )\nFrom:', browser, '\n')
        headers, code = generate_headers(method, url)
        body = generate_content(code, url, method, request)
        return (headers + body).encode()
    else:
        headers, code = generate_headers(method, url)
        body = generate_content(code, url, method, request)
        return (headers + body).encode()


def run():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind(('localhost', 5000))
    server_socket.listen()

    while True:
        client_socket, addr = server_socket.accept()
        print("receive start")

        request = client_socket.recv(4096)
        print("receive end")
        print(" +++++++++++++++++++++++++++++++++\nRequest:\n",
              request, "\n ------------------------------")
        if not request:
            break
        else:
            response = generate_response(request.decode('utf-8'))
            client_socket.sendall(response)
            print('\nSENDED!!\n')
            client_socket.close()


if __name__ == '__main__':
    run()
