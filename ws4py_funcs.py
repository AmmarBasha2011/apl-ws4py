"""مولّد تلقائياً — مكتبة ws4py لـ APL.

مكتبة ws4py للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ws4py، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WS4PY_FUNCS = {
    "وس_4_بي_ستريمينج_تدفق": "ws4py.streaming.Stream",
    "وس_4_بي_ستريمينج_تدفق_أغلق": "ws4py.streaming.Stream.close",
    "وس_4_بي_ستريمينج_تدفق_بونج": "ws4py.streaming.Stream.pong",
    "وس_4_بي_ستريمينج_تدفق_بيناري_ميساج": "ws4py.streaming.Stream.binary_message",
    "وس_4_بي_ستريمينج_تدفق_بينج": "ws4py.streaming.Stream.ping",
    "وس_4_بي_ستريمينج_تدفق_ريسيفير": "ws4py.streaming.Stream.receiver",
    "وس_4_بي_ستريمينج_تدفق_نص_ميساج": "ws4py.streaming.Stream.text_message",
    "وس_4_بي_سيرفير_وسجيريفسيرفير_WSGI_سيرفير": "ws4py.server.wsgirefserver.WSGIServer",
    "وس_4_بي_سيرفير_وسجيريفسيرفير_WSGI_سيرفير_سيرفير_أغلق": "ws4py.server.wsgirefserver.WSGIServer.server_close",
    "وس_4_بي_سيرفير_وسجيريفسيرفير_WSGI_سيرفير_شوتدون_ريكويست": "ws4py.server.wsgirefserver.WSGIServer.shutdown_request",
    "وس_4_بي_سيرفير_وسجيريفسيرفير_WSGI_سيرفير_لينك_ويبسوكيت_إلى_سيرفير": "ws4py.server.wsgirefserver.WSGIServer.link_websocket_to_server",
    "وس_4_بي_سيرفير_وسجيريفسيرفير_WSGI_سيرفير_ينيتياليز_ويبسوكيتس_ماناجير": "ws4py.server.wsgirefserver.WSGIServer.initialize_websockets_manager",
    "وس_4_بي_سيرفير_وسجيريفسيرفير_ويب_سوكيت_WSGI_ريكويست_هاندلير": "ws4py.server.wsgirefserver.WebSocketWSGIRequestHandler",
    "وس_4_بي_سيرفير_وسجيريفسيرفير_ويب_سوكيت_WSGI_ريكويست_هاندلير_هاندل": "ws4py.server.wsgirefserver.WebSocketWSGIRequestHandler.handle",
    "وس_4_بي_سيرفير_وسجيريفسيرفير_ويب_سوكيت_WSGI_هاندلير": "ws4py.server.wsgirefserver.WebSocketWSGIHandler",
    "وس_4_بي_سيرفير_وسجيريفسيرفير_ويب_سوكيت_WSGI_هاندلير_سيتوب_ينفيرون": "ws4py.server.wsgirefserver.WebSocketWSGIHandler.setup_environ",
    "وس_4_بي_سيرفير_وسجيريفسيرفير_ويب_سوكيت_WSGI_هاندلير_فينيش_ريسبونس": "ws4py.server.wsgirefserver.WebSocketWSGIHandler.finish_response",
    "وس_4_بي_سيرفير_وسجيوتيلس_ويب_سوكيت_WSGI_ابليكاتيون": "ws4py.server.wsgiutils.WebSocketWSGIApplication",
    "وس_4_بي_سيرفير_وسجيوتيلس_ويب_سوكيت_WSGI_ابليكاتيون_ماك_ويبسوكيت": "ws4py.server.wsgiutils.WebSocketWSGIApplication.make_websocket",
    "وس_4_بي_فرامينج_فرام": "ws4py.framing.Frame",
    "وس_4_بي_فرامينج_فرام_بويلد": "ws4py.framing.Frame.build",
    "وس_4_بي_فرامينج_فرام_ماسك": "ws4py.framing.Frame.mask",
    "وس_4_بي_فرامينج_فرام_ونماسك": "ws4py.framing.Frame.unmask",
    "وس_4_بي_فورمات_ادريسيس": "ws4py.format_addresses",
    "وس_4_بي_كلينت_ثريديدكلينت_ويب_سوكيت_كلينت": "ws4py.client.threadedclient.WebSocketClient",
    "وس_4_بي_كلينت_ثريديدكلينت_ويب_سوكيت_كلينت_شغّل_فوريفير": "ws4py.client.threadedclient.WebSocketClient.run_forever",
    "وس_4_بي_كلينت_ثريديدكلينت_ويب_سوكيت_كلينت_هاندشاك_وك": "ws4py.client.threadedclient.WebSocketClient.handshake_ok",
    "وس_4_بي_كلينت_ويب_سوكيت_أساس_كلينت": "ws4py.client.WebSocketBaseClient",
    "وس_4_بي_كلينت_ويب_سوكيت_أساس_كلينت_أغلق": "ws4py.client.WebSocketBaseClient.close",
    "وس_4_بي_كلينت_ويب_سوكيت_أساس_كلينت_بروسيس_ريسبونس_سطر": "ws4py.client.WebSocketBaseClient.process_response_line",
    "وس_4_بي_كلينت_ويب_سوكيت_أساس_كلينت_بروسيس_هاندشاك_هيدير": "ws4py.client.WebSocketBaseClient.process_handshake_header",
    "وس_4_بي_كلينت_ويب_سوكيت_أساس_كلينت_كونيكت": "ws4py.client.WebSocketBaseClient.connect",
    "وس_4_بي_كلينت_ويب_سوكيت_أساس_كلينت_هاندشاك_وك": "ws4py.client.WebSocketBaseClient.handshake_ok",
    "وس_4_بي_كومبات_جلب_كونيكتيون": "ws4py.compat.get_connection",
    "وس_4_بي_كومبات_ديتاتش_كونيكتيون": "ws4py.compat.detach_connection",
    "وس_4_بي_كومبات_ورد": "ws4py.compat.ord",
    "وس_4_بي_كونفيجور_لوجير": "ws4py.configure_logger",
    "وس_4_بي_ماناجير_E_بول_بولير": "ws4py.manager.EPollPoller",
    "وس_4_بي_ماناجير_E_بول_بولير_بول": "ws4py.manager.EPollPoller.poll",
    "وس_4_بي_ماناجير_E_بول_بولير_ريجيستير": "ws4py.manager.EPollPoller.register",
    "وس_4_بي_ماناجير_E_بول_بولير_ريليس": "ws4py.manager.EPollPoller.release",
    "وس_4_بي_ماناجير_E_بول_بولير_ونريجيستير": "ws4py.manager.EPollPoller.unregister",
    "وس_4_بي_ماناجير_K_كويوي_بولير": "ws4py.manager.KQueuePoller",
    "وس_4_بي_ماناجير_K_كويوي_بولير_بول": "ws4py.manager.KQueuePoller.poll",
    "وس_4_بي_ماناجير_K_كويوي_بولير_ريجيستير": "ws4py.manager.KQueuePoller.register",
    "وس_4_بي_ماناجير_K_كويوي_بولير_ريليس": "ws4py.manager.KQueuePoller.release",
    "وس_4_بي_ماناجير_K_كويوي_بولير_ونريجيستير": "ws4py.manager.KQueuePoller.unregister",
    "وس_4_بي_ماناجير_سيليكت_بولير": "ws4py.manager.SelectPoller",
    "وس_4_بي_ماناجير_سيليكت_بولير_بول": "ws4py.manager.SelectPoller.poll",
    "وس_4_بي_ماناجير_سيليكت_بولير_ريجيستير": "ws4py.manager.SelectPoller.register",
    "وس_4_بي_ماناجير_سيليكت_بولير_ريليس": "ws4py.manager.SelectPoller.release",
    "وس_4_بي_ماناجير_سيليكت_بولير_ونريجيستير": "ws4py.manager.SelectPoller.unregister",
    "وس_4_بي_ماناجير_ويب_سوكيت_ماناجير": "ws4py.manager.WebSocketManager",
    "وس_4_بي_ماناجير_ويب_سوكيت_ماناجير_أضف": "ws4py.manager.WebSocketManager.add",
    "وس_4_بي_ماناجير_ويب_سوكيت_ماناجير_أغلق_كل": "ws4py.manager.WebSocketManager.close_all",
    "وس_4_بي_ماناجير_ويب_سوكيت_ماناجير_إيقاف": "ws4py.manager.WebSocketManager.stop",
    "وس_4_بي_ماناجير_ويب_سوكيت_ماناجير_احذف": "ws4py.manager.WebSocketManager.remove",
    "وس_4_بي_ماناجير_ويب_سوكيت_ماناجير_برودكاست": "ws4py.manager.WebSocketManager.broadcast",
    "وس_4_بي_ماناجير_ويب_سوكيت_ماناجير_شغّل": "ws4py.manager.WebSocketManager.run",
    "وس_4_بي_ميساجينج_أغلق_كونترول_ميساج": "ws4py.messaging.CloseControlMessage",
    "وس_4_بي_ميساجينج_بونج_كونترول_ميساج": "ws4py.messaging.PongControlMessage",
    "وس_4_بي_ميساجينج_بيناري_ميساج": "ws4py.messaging.BinaryMessage",
    "وس_4_بي_ميساجينج_بينج_كونترول_ميساج": "ws4py.messaging.PingControlMessage",
    "وس_4_بي_ميساجينج_ميساج": "ws4py.messaging.Message",
    "وس_4_بي_ميساجينج_ميساج_سينجل": "ws4py.messaging.Message.single",
    "وس_4_بي_ميساجينج_ميساج_فراجمينت": "ws4py.messaging.Message.fragment",
    "وس_4_بي_ميساجينج_ميساج_مدّد": "ws4py.messaging.Message.extend",
    "وس_4_بي_ميساجينج_نص_ميساج": "ws4py.messaging.TextMessage",
    "وس_4_بي_وتف_8_فاليداتور_وتف_8_فاليداتور": "ws4py.utf8validator.Utf8Validator",
    "وس_4_بي_وتف_8_فاليداتور_وتف_8_فاليداتور_ديكود": "ws4py.utf8validator.Utf8Validator.decode",
    "وس_4_بي_وتف_8_فاليداتور_وتف_8_فاليداتور_ريسيت": "ws4py.utf8validator.Utf8Validator.reset",
    "وس_4_بي_وتف_8_فاليداتور_وتف_8_فاليداتور_فاليدات": "ws4py.utf8validator.Utf8Validator.validate",
    "وس_4_بي_ويبسوكيت_بي_افتح_SSL_خطأ": "ws4py.websocket.pyOpenSSLError",
    "وس_4_بي_ويبسوكيت_هيرتبيت": "ws4py.websocket.Heartbeat",
    "وس_4_بي_ويبسوكيت_هيرتبيت_إيقاف": "ws4py.websocket.Heartbeat.stop",
    "وس_4_بي_ويبسوكيت_هيرتبيت_شغّل": "ws4py.websocket.Heartbeat.run",
    "وس_4_بي_ويبسوكيت_ويب_سوكيت": "ws4py.websocket.WebSocket",
    "وس_4_بي_ويبسوكيت_ويب_سوكيت_أغلق": "ws4py.websocket.WebSocket.close",
    "وس_4_بي_ويبسوكيت_ويب_سوكيت_أغلق_كونيكتيون": "ws4py.websocket.WebSocket.close_connection",
    "وس_4_بي_ويبسوكيت_ويب_سوكيت_بروسيس": "ws4py.websocket.WebSocket.process",
    "وس_4_بي_ويبسوكيت_ويب_سوكيت_بونجيد": "ws4py.websocket.WebSocket.ponged",
    "وس_4_بي_ويبسوكيت_ويب_سوكيت_بينج": "ws4py.websocket.WebSocket.ping",
    "وس_4_بي_ويبسوكيت_ويب_سوكيت_تيرمينات": "ws4py.websocket.WebSocket.terminate",
    "وس_4_بي_ويبسوكيت_ويب_سوكيت_ريسيفيد_ميساج": "ws4py.websocket.WebSocket.received_message",
    "وس_4_بي_ويبسوكيت_ويب_سوكيت_سيند": "ws4py.websocket.WebSocket.send",
    "وس_4_بي_ويبسوكيت_ويب_سوكيت_شغّل": "ws4py.websocket.WebSocket.run",
    "وس_4_بي_ويبسوكيت_ويب_سوكيت_كلوسيد": "ws4py.websocket.WebSocket.closed",
    "وس_4_بي_ويبسوكيت_ويب_سوكيت_وبينيد": "ws4py.websocket.WebSocket.opened",
    "وس_4_بي_ويبسوكيت_ويب_سوكيت_ونك": "ws4py.websocket.WebSocket.once",
    "وس_4_بي_ويبسوكيت_ويب_سوكيت_ونهاندليد_خطأ": "ws4py.websocket.WebSocket.unhandled_error",
    "وس_4_بي_ويبسوكيت_يتشو_ويب_سوكيت": "ws4py.websocket.EchoWebSocket",
    "وس_4_بي_ويبسوكيت_يتشو_ويب_سوكيت_ريسيفيد_ميساج": "ws4py.websocket.EchoWebSocket.received_message",
    "وس_4_بي_يكسك_بروتوكول_استثناء": "ws4py.exc.ProtocolException",
    "وس_4_بي_يكسك_تدفق_كلوسيد": "ws4py.exc.StreamClosed",
    "وس_4_بي_يكسك_فرام_تو_لارج_استثناء": "ws4py.exc.FrameTooLargeException",
    "وس_4_بي_يكسك_نص_فرام_ينكودينج_استثناء": "ws4py.exc.TextFrameEncodingException",
    "وس_4_بي_يكسك_هاندشاك_خطأ": "ws4py.exc.HandshakeError",
    "وس_4_بي_يكسك_ونسوبورتيد_فرام_نوع_استثناء": "ws4py.exc.UnsupportedFrameTypeException",
    "وس_4_بي_يكسك_ويب_سوكيت_استثناء": "ws4py.exc.WebSocketException",
    "وس_4_بي_يكسك_ينفاليد_بايتات_خطأ": "ws4py.exc.InvalidBytesError",
}

WS4PY_CONSTS = {
    "وس_4_بي_WS_KEY": "ws4py.WS_KEY",
    "وس_4_بي_ستريمينج_وبكود_CLOSE": "ws4py.streaming.OPCODE_CLOSE",
    "وس_4_بي_ستريمينج_وبكود_PING": "ws4py.streaming.OPCODE_PING",
    "وس_4_بي_ستريمينج_وبكود_PONG": "ws4py.streaming.OPCODE_PONG",
    "وس_4_بي_ستريمينج_وبكود_TEXT": "ws4py.streaming.OPCODE_TEXT",
    "وس_4_بي_ستريمينج_وبكود_بيناري": "ws4py.streaming.OPCODE_BINARY",
    "وس_4_بي_ستريمينج_وبكود_كونتينواتيون": "ws4py.streaming.OPCODE_CONTINUATION",
    "وس_4_بي_سيرفير_وسجيوتيلس_WS_KEY": "ws4py.server.wsgiutils.WS_KEY",
    "وس_4_بي_فرامينج_وبكود_CLOSE": "ws4py.framing.OPCODE_CLOSE",
    "وس_4_بي_فرامينج_وبكود_PING": "ws4py.framing.OPCODE_PING",
    "وس_4_بي_فرامينج_وبكود_PONG": "ws4py.framing.OPCODE_PONG",
    "وس_4_بي_فرامينج_وبكود_TEXT": "ws4py.framing.OPCODE_TEXT",
    "وس_4_بي_فرامينج_وبكود_بيناري": "ws4py.framing.OPCODE_BINARY",
    "وس_4_بي_فرامينج_وبكود_كونتينواتيون": "ws4py.framing.OPCODE_CONTINUATION",
    "وس_4_بي_كلينت_WS_KEY": "ws4py.client.WS_KEY",
    "وس_4_بي_ميساجينج_وبكود_CLOSE": "ws4py.messaging.OPCODE_CLOSE",
    "وس_4_بي_ميساجينج_وبكود_PING": "ws4py.messaging.OPCODE_PING",
    "وس_4_بي_ميساجينج_وبكود_PONG": "ws4py.messaging.OPCODE_PONG",
    "وس_4_بي_ميساجينج_وبكود_TEXT": "ws4py.messaging.OPCODE_TEXT",
    "وس_4_بي_ميساجينج_وبكود_بيناري": "ws4py.messaging.OPCODE_BINARY",
    "وس_4_بي_ميساجينج_وبكود_كونتينواتيون": "ws4py.messaging.OPCODE_CONTINUATION",
    "وس_4_بي_وتف_8_فاليداتور_وتف_8_فاليداتور_UTF8_اكسيبت": "ws4py.utf8validator.Utf8Validator.UTF8_ACCEPT",
    "وس_4_بي_وتف_8_فاليداتور_وتف_8_فاليداتور_UTF8_ريجيكت": "ws4py.utf8validator.Utf8Validator.UTF8_REJECT",
    "وس_4_بي_ويبسوكيت_WS_KEY": "ws4py.websocket.WS_KEY",
    "وس_4_بي_ويبسوكيت_افتراضي_ريدينج_SIZE": "ws4py.websocket.DEFAULT_READING_SIZE",
}

IMPORT_MODULES = ['ws4py', 'ws4py.client', 'ws4py.client.threadedclient', 'ws4py.compat', 'ws4py.exc', 'ws4py.framing', 'ws4py.manager', 'ws4py.messaging', 'ws4py.server.wsgirefserver', 'ws4py.server.wsgiutils', 'ws4py.streaming', 'ws4py.utf8validator', 'ws4py.websocket']
IMPORT_CHECK = r"(?<![\w.])(?:ws4py)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WS4PY_HELP = [
    "# ws4py - مكتبة ws4py للغة APL",
]

_WS4PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ws4py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WS4PY_CONSTS:
        return WS4PY_CONSTS[word]
    if word in WS4PY_FUNCS:
        return WS4PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WS4PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WS4PY_TOKEN.sub(_ws4py_replace, text)
