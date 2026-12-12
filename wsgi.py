from werkzeug.middleware.dispatcher import DispatcherMiddleware

from TOPIC_1 import server as text_server
from TOPIC_2 import server as iris_server

application = DispatcherMiddleware(text_server, {"/iris": iris_server})
