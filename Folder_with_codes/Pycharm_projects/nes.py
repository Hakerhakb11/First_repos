import webbrowser


def val(func):
    def wrapper(url):
        if "." in url:
            func(url)
        else:
            print('Неверный URL')

    return wrapper


@val
def open_url(url):
    webbrowser.open(url)


open_url('https://yofhnfnhtubecom')
