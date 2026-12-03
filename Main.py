import multiprocessing
import os
import sys
import threading
import webbrowser
import cherrypy
import src.config as config
import src.router as router


def open_browser(url):
    """Open the application URL in the default browser after startup."""
    if '--no-browser' in sys.argv or os.environ.get('CET_NO_BROWSER') == '1':
        return
    threading.Timer(1.0, lambda: webbrowser.open(url)).start()


def start():
    global_config = config.setup()
    router_config = router.setup()

    # Append all configurations
    cherrypy.config.update(global_config)
    global_config.update(router_config)
    cherrypy.tree.mount(None, config=global_config)

    port = global_config['global']['server.socket_port']
    url = f'http://127.0.0.1:{port}'
    print(f'Civil Engineering Toolbox running at {url}')
    print('Press Ctrl+C to stop.')

    cherrypy.engine.start()
    open_browser(url)
    try:
        cherrypy.engine.block()
    except KeyboardInterrupt:
        cherrypy.engine.exit()


if __name__ == '__main__':
    multiprocessing.freeze_support()
    start()
