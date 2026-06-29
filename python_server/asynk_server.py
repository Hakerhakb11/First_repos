import socket
import asyncio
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
            browser = lines[1]
            return (method, url, browser)


def generate_headers(method, url):
    if method not in ['GET', 'POST']:
        return ('HTTP/1.1 405 Method not allowed\n\n', 405)
    if url not in URLS:
        return ('HTTP/1.1 404 Not found\n\n', 404)
    return ('HTTP/1.1 200 OK\n\n', 200)


def generate_content(code, url):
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
        body = generate_content(code, url)
        return (headers + body).encode()
    else:
        headers, code = generate_headers(method, url)
        body = generate_content(code, url)
        return (headers + body).encode()


async def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind(('localhost', 5000))
    server_socket.listen()
    server_socket.setblocking(False)
    print('server has been created.')

    loop = asyncio.get_event_loop()
    while True:
        client_socket, addr = await loop.sock_accept(server_socket)
        print(f"\nConnected from: {addr}")
        asyncio.create_task(client(client_socket))


async def client(client_socket):
    loop = asyncio.get_event_loop()
    while True:
        request = await loop.sock_recv(client_socket, 8192)
        # print(request.decode())
        if not request:
            break
        else:
            response = generate_response(request.decode('utf-8'))
            await loop.sock_sendall(client_socket, response)
    print('Client connect has been closed..')
    client_socket.close()

if __name__ == '__main__':
    asyncio.run(main())
