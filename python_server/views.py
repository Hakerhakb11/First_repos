import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def index():
    with open(BASE_DIR + '/template/index.html') as template:
        return template.read()


def omsu():
    with open(BASE_DIR + '/template/omsu.html') as template:
        return template.read()
