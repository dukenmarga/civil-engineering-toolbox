import os
import src.error_404 as err
from src.paths import get_base_dir


def setup():
    base_dir = get_base_dir()
    return {
        '/static': {
            'tools.staticdir.on': True,
            'tools.staticdir.dir': os.path.join(base_dir, 'static'),
            'tools.staticdir.debug': True,
            'log.screen': True,
        },
        'global': {
            'server.socket_host': '0.0.0.0',
            'server.socket_port': 1234,
            'server.log_to_screen': False,
            'server.show_tracebacks': False,
            'autoreload.on': False,
            'error_page.404': err.error_404,
        },
    }
