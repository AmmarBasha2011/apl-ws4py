Last updated: 2026-12-05

# مكتبة ws4py للغة APL

مكتبة ws4py للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ws4py`.

## التثبيت

```
عمار مكتبة تحميل ws4py
```

أو من داخل مشروعك:

```apl
استورد ws4py
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ws4py`، فلازم تكون متسطبة:

```
pip install ws4py
```

## الكلمات اللي بتضيفها

**125 عنصراً عربياً** (الدوال: 100، الثوابت: 25).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وس_4_بي_ستريمينج_تدفق` | `ws4py.streaming.Stream` | دالة |
| `وس_4_بي_ستريمينج_تدفق_أغلق` | `ws4py.streaming.Stream.close` | دالة |
| `وس_4_بي_ستريمينج_تدفق_بونج` | `ws4py.streaming.Stream.pong` | دالة |
| `وس_4_بي_ستريمينج_تدفق_بيناري_ميساج` | `ws4py.streaming.Stream.binary_message` | دالة |
| `وس_4_بي_ستريمينج_تدفق_بينج` | `ws4py.streaming.Stream.ping` | دالة |
| `وس_4_بي_ستريمينج_تدفق_ريسيفير` | `ws4py.streaming.Stream.receiver` | دالة |
| `وس_4_بي_ستريمينج_تدفق_نص_ميساج` | `ws4py.streaming.Stream.text_message` | دالة |
| `وس_4_بي_سيرفير_وسجيريفسيرفير_WSGI_سيرفير` | `ws4py.server.wsgirefserver.WSGIServer` | دالة |
| `وس_4_بي_سيرفير_وسجيريفسيرفير_WSGI_سيرفير_سيرفير_أغلق` | `ws4py.server.wsgirefserver.WSGIServer.server_close` | دالة |
| `وس_4_بي_سيرفير_وسجيريفسيرفير_WSGI_سيرفير_شوتدون_ريكويست` | `ws4py.server.wsgirefserver.WSGIServer.shutdown_request` | دالة |
| `وس_4_بي_سيرفير_وسجيريفسيرفير_WSGI_سيرفير_لينك_ويبسوكيت_إلى_سيرفير` | `ws4py.server.wsgirefserver.WSGIServer.link_websocket_to_server` | دالة |
| `وس_4_بي_سيرفير_وسجيريفسيرفير_WSGI_سيرفير_ينيتياليز_ويبسوكيتس_ماناجير` | `ws4py.server.wsgirefserver.WSGIServer.initialize_websockets_manager` | دالة |
| `وس_4_بي_سيرفير_وسجيريفسيرفير_ويب_سوكيت_WSGI_ريكويست_هاندلير` | `ws4py.server.wsgirefserver.WebSocketWSGIRequestHandler` | دالة |
| `وس_4_بي_سيرفير_وسجيريفسيرفير_ويب_سوكيت_WSGI_ريكويست_هاندلير_هاندل` | `ws4py.server.wsgirefserver.WebSocketWSGIRequestHandler.handle` | دالة |
| `وس_4_بي_سيرفير_وسجيريفسيرفير_ويب_سوكيت_WSGI_هاندلير` | `ws4py.server.wsgirefserver.WebSocketWSGIHandler` | دالة |
| `وس_4_بي_سيرفير_وسجيريفسيرفير_ويب_سوكيت_WSGI_هاندلير_سيتوب_ينفيرون` | `ws4py.server.wsgirefserver.WebSocketWSGIHandler.setup_environ` | دالة |
| `وس_4_بي_سيرفير_وسجيريفسيرفير_ويب_سوكيت_WSGI_هاندلير_فينيش_ريسبونس` | `ws4py.server.wsgirefserver.WebSocketWSGIHandler.finish_response` | دالة |
| `وس_4_بي_سيرفير_وسجيوتيلس_ويب_سوكيت_WSGI_ابليكاتيون` | `ws4py.server.wsgiutils.WebSocketWSGIApplication` | دالة |
| `وس_4_بي_سيرفير_وسجيوتيلس_ويب_سوكيت_WSGI_ابليكاتيون_ماك_ويبسوكيت` | `ws4py.server.wsgiutils.WebSocketWSGIApplication.make_websocket` | دالة |
| `وس_4_بي_فرامينج_فرام` | `ws4py.framing.Frame` | دالة |
| `وس_4_بي_فرامينج_فرام_بويلد` | `ws4py.framing.Frame.build` | دالة |
| `وس_4_بي_فرامينج_فرام_ماسك` | `ws4py.framing.Frame.mask` | دالة |
| `وس_4_بي_فرامينج_فرام_ونماسك` | `ws4py.framing.Frame.unmask` | دالة |
| `وس_4_بي_فورمات_ادريسيس` | `ws4py.format_addresses` | دالة |
| `وس_4_بي_كلينت_ثريديدكلينت_ويب_سوكيت_كلينت` | `ws4py.client.threadedclient.WebSocketClient` | دالة |
| `وس_4_بي_كلينت_ثريديدكلينت_ويب_سوكيت_كلينت_شغّل_فوريفير` | `ws4py.client.threadedclient.WebSocketClient.run_forever` | دالة |
| `وس_4_بي_كلينت_ثريديدكلينت_ويب_سوكيت_كلينت_هاندشاك_وك` | `ws4py.client.threadedclient.WebSocketClient.handshake_ok` | دالة |
| `وس_4_بي_كلينت_ويب_سوكيت_أساس_كلينت` | `ws4py.client.WebSocketBaseClient` | دالة |
| `وس_4_بي_كلينت_ويب_سوكيت_أساس_كلينت_أغلق` | `ws4py.client.WebSocketBaseClient.close` | دالة |
| `وس_4_بي_كلينت_ويب_سوكيت_أساس_كلينت_بروسيس_ريسبونس_سطر` | `ws4py.client.WebSocketBaseClient.process_response_line` | دالة |
| `وس_4_بي_كلينت_ويب_سوكيت_أساس_كلينت_بروسيس_هاندشاك_هيدير` | `ws4py.client.WebSocketBaseClient.process_handshake_header` | دالة |
| `وس_4_بي_كلينت_ويب_سوكيت_أساس_كلينت_كونيكت` | `ws4py.client.WebSocketBaseClient.connect` | دالة |
| `وس_4_بي_كلينت_ويب_سوكيت_أساس_كلينت_هاندشاك_وك` | `ws4py.client.WebSocketBaseClient.handshake_ok` | دالة |
| `وس_4_بي_كومبات_جلب_كونيكتيون` | `ws4py.compat.get_connection` | دالة |
| `وس_4_بي_كومبات_ديتاتش_كونيكتيون` | `ws4py.compat.detach_connection` | دالة |
| `وس_4_بي_كومبات_ورد` | `ws4py.compat.ord` | دالة |
| `وس_4_بي_كونفيجور_لوجير` | `ws4py.configure_logger` | دالة |
| `وس_4_بي_ماناجير_E_بول_بولير` | `ws4py.manager.EPollPoller` | دالة |
| `وس_4_بي_ماناجير_E_بول_بولير_بول` | `ws4py.manager.EPollPoller.poll` | دالة |
| `وس_4_بي_ماناجير_E_بول_بولير_ريجيستير` | `ws4py.manager.EPollPoller.register` | دالة |
| `وس_4_بي_ماناجير_E_بول_بولير_ريليس` | `ws4py.manager.EPollPoller.release` | دالة |
| `وس_4_بي_ماناجير_E_بول_بولير_ونريجيستير` | `ws4py.manager.EPollPoller.unregister` | دالة |
| `وس_4_بي_ماناجير_K_كويوي_بولير` | `ws4py.manager.KQueuePoller` | دالة |
| `وس_4_بي_ماناجير_K_كويوي_بولير_بول` | `ws4py.manager.KQueuePoller.poll` | دالة |
| `وس_4_بي_ماناجير_K_كويوي_بولير_ريجيستير` | `ws4py.manager.KQueuePoller.register` | دالة |
| `وس_4_بي_ماناجير_K_كويوي_بولير_ريليس` | `ws4py.manager.KQueuePoller.release` | دالة |
| `وس_4_بي_ماناجير_K_كويوي_بولير_ونريجيستير` | `ws4py.manager.KQueuePoller.unregister` | دالة |
| `وس_4_بي_ماناجير_سيليكت_بولير` | `ws4py.manager.SelectPoller` | دالة |
| `وس_4_بي_ماناجير_سيليكت_بولير_بول` | `ws4py.manager.SelectPoller.poll` | دالة |
| `وس_4_بي_ماناجير_سيليكت_بولير_ريجيستير` | `ws4py.manager.SelectPoller.register` | دالة |
| `وس_4_بي_ماناجير_سيليكت_بولير_ريليس` | `ws4py.manager.SelectPoller.release` | دالة |
| `وس_4_بي_ماناجير_سيليكت_بولير_ونريجيستير` | `ws4py.manager.SelectPoller.unregister` | دالة |
| `وس_4_بي_ماناجير_ويب_سوكيت_ماناجير` | `ws4py.manager.WebSocketManager` | دالة |
| `وس_4_بي_ماناجير_ويب_سوكيت_ماناجير_أضف` | `ws4py.manager.WebSocketManager.add` | دالة |
| `وس_4_بي_ماناجير_ويب_سوكيت_ماناجير_أغلق_كل` | `ws4py.manager.WebSocketManager.close_all` | دالة |
| `وس_4_بي_ماناجير_ويب_سوكيت_ماناجير_إيقاف` | `ws4py.manager.WebSocketManager.stop` | دالة |
| `وس_4_بي_ماناجير_ويب_سوكيت_ماناجير_احذف` | `ws4py.manager.WebSocketManager.remove` | دالة |
| `وس_4_بي_ماناجير_ويب_سوكيت_ماناجير_برودكاست` | `ws4py.manager.WebSocketManager.broadcast` | دالة |
| `وس_4_بي_ماناجير_ويب_سوكيت_ماناجير_شغّل` | `ws4py.manager.WebSocketManager.run` | دالة |
| `وس_4_بي_ميساجينج_أغلق_كونترول_ميساج` | `ws4py.messaging.CloseControlMessage` | دالة |
| `وس_4_بي_ميساجينج_بونج_كونترول_ميساج` | `ws4py.messaging.PongControlMessage` | دالة |
| `وس_4_بي_ميساجينج_بيناري_ميساج` | `ws4py.messaging.BinaryMessage` | دالة |
| `وس_4_بي_ميساجينج_بينج_كونترول_ميساج` | `ws4py.messaging.PingControlMessage` | دالة |
| `وس_4_بي_ميساجينج_ميساج` | `ws4py.messaging.Message` | دالة |
| `وس_4_بي_ميساجينج_ميساج_سينجل` | `ws4py.messaging.Message.single` | دالة |
| `وس_4_بي_ميساجينج_ميساج_فراجمينت` | `ws4py.messaging.Message.fragment` | دالة |
| `وس_4_بي_ميساجينج_ميساج_مدّد` | `ws4py.messaging.Message.extend` | دالة |
| `وس_4_بي_ميساجينج_نص_ميساج` | `ws4py.messaging.TextMessage` | دالة |
| `وس_4_بي_وتف_8_فاليداتور_وتف_8_فاليداتور` | `ws4py.utf8validator.Utf8Validator` | دالة |
| `وس_4_بي_وتف_8_فاليداتور_وتف_8_فاليداتور_ديكود` | `ws4py.utf8validator.Utf8Validator.decode` | دالة |
| `وس_4_بي_وتف_8_فاليداتور_وتف_8_فاليداتور_ريسيت` | `ws4py.utf8validator.Utf8Validator.reset` | دالة |
| `وس_4_بي_وتف_8_فاليداتور_وتف_8_فاليداتور_فاليدات` | `ws4py.utf8validator.Utf8Validator.validate` | دالة |
| `وس_4_بي_ويبسوكيت_بي_افتح_SSL_خطأ` | `ws4py.websocket.pyOpenSSLError` | دالة |
| `وس_4_بي_ويبسوكيت_هيرتبيت` | `ws4py.websocket.Heartbeat` | دالة |
| `وس_4_بي_ويبسوكيت_هيرتبيت_إيقاف` | `ws4py.websocket.Heartbeat.stop` | دالة |
| `وس_4_بي_ويبسوكيت_هيرتبيت_شغّل` | `ws4py.websocket.Heartbeat.run` | دالة |
| `وس_4_بي_ويبسوكيت_ويب_سوكيت` | `ws4py.websocket.WebSocket` | دالة |
| `وس_4_بي_ويبسوكيت_ويب_سوكيت_أغلق` | `ws4py.websocket.WebSocket.close` | دالة |
| `وس_4_بي_ويبسوكيت_ويب_سوكيت_أغلق_كونيكتيون` | `ws4py.websocket.WebSocket.close_connection` | دالة |
| `وس_4_بي_ويبسوكيت_ويب_سوكيت_بروسيس` | `ws4py.websocket.WebSocket.process` | دالة |
| `وس_4_بي_ويبسوكيت_ويب_سوكيت_بونجيد` | `ws4py.websocket.WebSocket.ponged` | دالة |
| `وس_4_بي_ويبسوكيت_ويب_سوكيت_بينج` | `ws4py.websocket.WebSocket.ping` | دالة |
| `وس_4_بي_ويبسوكيت_ويب_سوكيت_تيرمينات` | `ws4py.websocket.WebSocket.terminate` | دالة |
| `وس_4_بي_ويبسوكيت_ويب_سوكيت_ريسيفيد_ميساج` | `ws4py.websocket.WebSocket.received_message` | دالة |
| `وس_4_بي_ويبسوكيت_ويب_سوكيت_سيند` | `ws4py.websocket.WebSocket.send` | دالة |
| `وس_4_بي_ويبسوكيت_ويب_سوكيت_شغّل` | `ws4py.websocket.WebSocket.run` | دالة |
| `وس_4_بي_ويبسوكيت_ويب_سوكيت_كلوسيد` | `ws4py.websocket.WebSocket.closed` | دالة |
| `وس_4_بي_ويبسوكيت_ويب_سوكيت_وبينيد` | `ws4py.websocket.WebSocket.opened` | دالة |
| `وس_4_بي_ويبسوكيت_ويب_سوكيت_ونك` | `ws4py.websocket.WebSocket.once` | دالة |
| `وس_4_بي_ويبسوكيت_ويب_سوكيت_ونهاندليد_خطأ` | `ws4py.websocket.WebSocket.unhandled_error` | دالة |
| `وس_4_بي_ويبسوكيت_يتشو_ويب_سوكيت` | `ws4py.websocket.EchoWebSocket` | دالة |
| `وس_4_بي_ويبسوكيت_يتشو_ويب_سوكيت_ريسيفيد_ميساج` | `ws4py.websocket.EchoWebSocket.received_message` | دالة |
| `وس_4_بي_يكسك_بروتوكول_استثناء` | `ws4py.exc.ProtocolException` | دالة |
| `وس_4_بي_يكسك_تدفق_كلوسيد` | `ws4py.exc.StreamClosed` | دالة |
| `وس_4_بي_يكسك_فرام_تو_لارج_استثناء` | `ws4py.exc.FrameTooLargeException` | دالة |
| `وس_4_بي_يكسك_نص_فرام_ينكودينج_استثناء` | `ws4py.exc.TextFrameEncodingException` | دالة |
| `وس_4_بي_يكسك_هاندشاك_خطأ` | `ws4py.exc.HandshakeError` | دالة |
| `وس_4_بي_يكسك_ونسوبورتيد_فرام_نوع_استثناء` | `ws4py.exc.UnsupportedFrameTypeException` | دالة |
| `وس_4_بي_يكسك_ويب_سوكيت_استثناء` | `ws4py.exc.WebSocketException` | دالة |
| `وس_4_بي_يكسك_ينفاليد_بايتات_خطأ` | `ws4py.exc.InvalidBytesError` | دالة |
| `وس_4_بي_WS_KEY` | `ws4py.WS_KEY` | ثابت |
| `وس_4_بي_ستريمينج_وبكود_CLOSE` | `ws4py.streaming.OPCODE_CLOSE` | ثابت |
| `وس_4_بي_ستريمينج_وبكود_PING` | `ws4py.streaming.OPCODE_PING` | ثابت |
| `وس_4_بي_ستريمينج_وبكود_PONG` | `ws4py.streaming.OPCODE_PONG` | ثابت |
| `وس_4_بي_ستريمينج_وبكود_TEXT` | `ws4py.streaming.OPCODE_TEXT` | ثابت |
| `وس_4_بي_ستريمينج_وبكود_بيناري` | `ws4py.streaming.OPCODE_BINARY` | ثابت |
| `وس_4_بي_ستريمينج_وبكود_كونتينواتيون` | `ws4py.streaming.OPCODE_CONTINUATION` | ثابت |
| `وس_4_بي_سيرفير_وسجيوتيلس_WS_KEY` | `ws4py.server.wsgiutils.WS_KEY` | ثابت |
| `وس_4_بي_فرامينج_وبكود_CLOSE` | `ws4py.framing.OPCODE_CLOSE` | ثابت |
| `وس_4_بي_فرامينج_وبكود_PING` | `ws4py.framing.OPCODE_PING` | ثابت |
| `وس_4_بي_فرامينج_وبكود_PONG` | `ws4py.framing.OPCODE_PONG` | ثابت |
| `وس_4_بي_فرامينج_وبكود_TEXT` | `ws4py.framing.OPCODE_TEXT` | ثابت |
| `وس_4_بي_فرامينج_وبكود_بيناري` | `ws4py.framing.OPCODE_BINARY` | ثابت |
| `وس_4_بي_فرامينج_وبكود_كونتينواتيون` | `ws4py.framing.OPCODE_CONTINUATION` | ثابت |
| `وس_4_بي_كلينت_WS_KEY` | `ws4py.client.WS_KEY` | ثابت |
| `وس_4_بي_ميساجينج_وبكود_CLOSE` | `ws4py.messaging.OPCODE_CLOSE` | ثابت |
| `وس_4_بي_ميساجينج_وبكود_PING` | `ws4py.messaging.OPCODE_PING` | ثابت |
| `وس_4_بي_ميساجينج_وبكود_PONG` | `ws4py.messaging.OPCODE_PONG` | ثابت |
| `وس_4_بي_ميساجينج_وبكود_TEXT` | `ws4py.messaging.OPCODE_TEXT` | ثابت |
| `وس_4_بي_ميساجينج_وبكود_بيناري` | `ws4py.messaging.OPCODE_BINARY` | ثابت |
| `وس_4_بي_ميساجينج_وبكود_كونتينواتيون` | `ws4py.messaging.OPCODE_CONTINUATION` | ثابت |
| `وس_4_بي_وتف_8_فاليداتور_وتف_8_فاليداتور_UTF8_اكسيبت` | `ws4py.utf8validator.Utf8Validator.UTF8_ACCEPT` | ثابت |
| `وس_4_بي_وتف_8_فاليداتور_وتف_8_فاليداتور_UTF8_ريجيكت` | `ws4py.utf8validator.Utf8Validator.UTF8_REJECT` | ثابت |
| `وس_4_بي_ويبسوكيت_WS_KEY` | `ws4py.websocket.WS_KEY` | ثابت |
| `وس_4_بي_ويبسوكيت_افتراضي_ريدينج_SIZE` | `ws4py.websocket.DEFAULT_READING_SIZE` | ثابت |
