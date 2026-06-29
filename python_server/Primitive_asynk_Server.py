import socket
import asyncio
from select import select
from views import *

URLS = {'/': index,
        '/omsu': omsu}

tasks = []

to_read = {}
to_write = {}


def server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind(('localhost', 5000))
    server_socket.listen()

    while True:
        yield ('read', server_socket)
        client_socket, addr = server_socket.accept()
        print('connected from:', addr)
        tasks.append(client(client_socket))


def parse_request(request):
    parsed = request.split(' ')
    method = parsed[0]
    url = parsed[1]
    if method == 'POST':
        parsed1 = request.split('\r\n\r\n')
        lines = request.split('\n\r')
        for line in lines:
            if "sec-ch-ua:" in line:
                parsed = line.split('"')

        print(f'\n({parsed1[1]}) from: {parsed[9]}\n')
    return method, url


def generate_headers(method, url):
    if method not in ['GET', 'POST']:
        return 'HTTP/1.1 405 Method not allowed\n\n', 405
    if url not in URLS:
        return 'HTTP/1.1 404 Not found\n\n', 404
    else:
        return 'HTTP/1.1 200 OK\n\n', 200


def generate_body(code, url):
    if code == 404:
        return ('<h1>404</h1> <p>Not found</p>')
    if code == 405:
        return ('<h1>405</h1> <p>Method not allowed</p>')
    else:
        return URLS[url]()


def generate_response(request):
    method, url = parse_request(request)
    headers, code = generate_headers(method, url)
    body = generate_body(code, url)
    return (headers + body).encode()


def client(client_socket):
    while True:

        yield ('read', client_socket)
        request = client_socket.recv(4096)

        if not request:
            break

        print('\n----------------------------------\n', request.decode(),
              '\n----------------------------------')
        yield ('write', client_socket)
        response = generate_response(request.decode())
        client_socket.send(response)
    client_socket.close()


def even_loop():
    while any((tasks, to_read, to_write)):
        while not tasks:
            ready_to_read, ready_to_write, _ = select(to_read, to_write, [])
            for sock in ready_to_read:
                tasks.append(to_read.pop(sock))
            for sock in ready_to_write:
                tasks.append(to_write.pop(sock))

        try:
            task = tasks.pop(0)
            reason, sock = next(task)

            if reason == 'read':
                to_read[sock] = task

            if reason == 'write':
                to_write[sock] = task

        except StopIteration:
            print('Done!')


tasks.append(server())
even_loop()
