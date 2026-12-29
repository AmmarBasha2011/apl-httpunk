Last updated: 2026-12-06

# مكتبة httpunk للغة APL

مكتبة httpunk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `httpunk`.

## التثبيت

```
عمار مكتبة تحميل httpunk
```

أو من داخل مشروعك:

```apl
استورد httpunk
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `httpunk`، فلازم تكون متسطبة:

```
pip install httpunk
```

## الكلمات اللي بتضيفها

**187 عنصراً عربياً** (الدوال: 148، الثوابت: 39).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هتبونك_أنواع_ريسبونس` | `httpunk.types.Response` | دالة |
| `هتبونك_أنواع_ريسبونس_اقرأ` | `httpunk.types.Response.read` | دالة |
| `هتبونك_أنواع_ريسبونس_اكلوس` | `httpunk.types.Response.aclose` | دالة |
| `هتبونك_أنواع_ريسبونس_يتير_بايتات` | `httpunk.types.Response.aiter_bytes` | دالة |
| `هتبونك_أنواع_ريكويست` | `httpunk.types.Request` | دالة |
| `هتبونك_أنواع_فيرسيون` | `httpunk.types.Version` | دالة |
| `هتبونك_اسينسيو_H_1_سيرفير_بروتوكول` | `httpunk.asyncio.H1ServerProtocol` | دالة |
| `هتبونك_اسينسيو_H_1_كلينت_بروتوكول` | `httpunk.asyncio.H1ClientProtocol` | دالة |
| `هتبونك_اسينسيو_H_2_سيرفير_بروتوكول` | `httpunk.asyncio.H2ServerProtocol` | دالة |
| `هتبونك_اسينسيو_H_2_كلينت_بروتوكول` | `httpunk.asyncio.H2ClientProtocol` | دالة |
| `هتبونك_اسينسيو_اوتو_سيرفير_بروتوكول` | `httpunk.asyncio.AutoServerProtocol` | دالة |
| `هتبونك_اسينسيو_اوتو_سيرفير_بروتوكول_جراسيفول_شوتدون` | `httpunk.asyncio.AutoServerProtocol.graceful_shutdown` | دالة |
| `هتبونك_اسينسيو_اوتو_كلينت_بروتوكول` | `httpunk.asyncio.AutoClientProtocol` | دالة |
| `هتبونك_اسينسيو_سيرفير_كونيكتيونس` | `httpunk.asyncio.ServerConnections` | دالة |
| `هتبونك_اسينسيو_سيرفير_كونيكتيونس_تراك` | `httpunk.asyncio.ServerConnections.track` | دالة |
| `هتبونك_اسينسيو_سيرفير_كونيكتيونس_شوتدون` | `httpunk.asyncio.ServerConnections.shutdown` | دالة |
| `هتبونك_اسينسيو_سيرفير_كونيكتيونس_عدد` | `httpunk.asyncio.ServerConnections.count` | دالة |
| `هتبونك_ه_1_سيرفير_H_1_سيرفير` | `httpunk.h1.server.H1Server` | دالة |
| `هتبونك_ه_1_سيرفير_سيرفير_ريكويست` | `httpunk.h1.server.ServerRequest` | دالة |
| `هتبونك_ه_1_سيرفير_سيرفير_ريكويست_اقرأ` | `httpunk.h1.server.ServerRequest.read` | دالة |
| `هتبونك_ه_1_سيرفير_سيرفير_ريكويست_بير_كلوسيد` | `httpunk.h1.server.ServerRequest.peer_closed` | دالة |
| `هتبونك_ه_1_سيرفير_سيرفير_ريكويست_ديتاتش` | `httpunk.h1.server.ServerRequest.detach` | دالة |
| `هتبونك_ه_1_سيرفير_سيرفير_ريكويست_ريسبوند` | `httpunk.h1.server.ServerRequest.respond` | دالة |
| `هتبونك_ه_1_سيرفير_سيرفير_ريكويست_سيند_ريسبونس` | `httpunk.h1.server.ServerRequest.send_response` | دالة |
| `هتبونك_ه_1_سيرفير_سيرفير_ريكويست_يتير_بايتات` | `httpunk.h1.server.ServerRequest.aiter_bytes` | دالة |
| `هتبونك_ه_1_سيرفير_سيرفير_كونيكتيون` | `httpunk.h1.server.ServerConnection` | دالة |
| `هتبونك_ه_1_سيرفير_سيرفير_كونيكتيون_أغلق` | `httpunk.h1.server.ServerConnection.close` | دالة |
| `هتبونك_ه_1_سيرفير_سيرفير_كونيكتيون_ابورت` | `httpunk.h1.server.ServerConnection.abort` | دالة |
| `هتبونك_ه_1_سيرفير_سيرفير_كونيكتيون_اقرأ_بودي_مور` | `httpunk.h1.server.ServerConnection.read_body_more` | دالة |
| `هتبونك_ه_1_سيرفير_سيرفير_كونيكتيون_اكتب` | `httpunk.h1.server.ServerConnection.write` | دالة |
| `هتبونك_ه_1_سيرفير_سيرفير_كونيكتيون_التالي_ريكويست` | `httpunk.h1.server.ServerConnection.next_request` | دالة |
| `هتبونك_ه_1_سيرفير_سيرفير_كونيكتيون_بدء` | `httpunk.h1.server.ServerConnection.start` | دالة |
| `هتبونك_ه_1_سيرفير_سيرفير_كونيكتيون_جراسيفول_شوتدون` | `httpunk.h1.server.ServerConnection.graceful_shutdown` | دالة |
| `هتبونك_ه_1_سيرفير_سيند_تدفق` | `httpunk.h1.server.SendStream` | دالة |
| `هتبونك_ه_1_سيرفير_سيند_تدفق_سيند_بيانات` | `httpunk.h1.server.SendStream.send_data` | دالة |
| `هتبونك_ه_1_سيرفير_سيند_تدفق_سيند_تريليرس` | `httpunk.h1.server.SendStream.send_trailers` | دالة |
| `هتبونك_ه_1_سيرفير_سيند_تدفق_سيند_ريسيت` | `httpunk.h1.server.SendStream.send_reset` | دالة |
| `هتبونك_ه_1_شار_H_1_ريسبونس_بودي` | `httpunk.h1.share.H1ResponseBody` | دالة |
| `هتبونك_ه_1_شار_H_1_ريسبونس_بودي_اكلوس` | `httpunk.h1.share.H1ResponseBody.aclose` | دالة |
| `هتبونك_ه_1_شار_H_1_ريسبونس_بودي_يتير_بايتات` | `httpunk.h1.share.H1ResponseBody.aiter_bytes` | دالة |
| `هتبونك_ه_1_شار_H_1_وبجراديد` | `httpunk.h1.share.H1Upgraded` | دالة |
| `هتبونك_ه_1_شار_H_1_وبجراديد_اكلوس` | `httpunk.h1.share.H1Upgraded.aclose` | دالة |
| `هتبونك_ه_1_شار_H_1_وبجراديد_دونكاست` | `httpunk.h1.share.H1Upgraded.downcast` | دالة |
| `هتبونك_ه_1_شار_H_1_وبجراديد_ريسيف_سوم` | `httpunk.h1.share.H1Upgraded.receive_some` | دالة |
| `هتبونك_ه_1_شار_H_1_وبجراديد_سيند_كل` | `httpunk.h1.share.H1Upgraded.send_all` | دالة |
| `هتبونك_ه_1_كلينت_H_1_كونيكتيون` | `httpunk.h1.client.H1Connection` | دالة |
| `هتبونك_ه_1_كلينت_H_1_كونيكتيون_ريدي` | `httpunk.h1.client.H1Connection.ready` | دالة |
| `هتبونك_ه_1_كلينت_H_1_كونيكتيون_سيند_ريكويست` | `httpunk.h1.client.H1Connection.send_request` | دالة |
| `هتبونك_ه_1_كلينت_كونيكتيون` | `httpunk.h1.client.Connection` | دالة |
| `هتبونك_ه_1_كلينت_كونيكتيون_أغلق` | `httpunk.h1.client.Connection.close` | دالة |
| `هتبونك_ه_1_كلينت_كونيكتيون_ابورت` | `httpunk.h1.client.Connection.abort` | دالة |
| `هتبونك_ه_1_كلينت_كونيكتيون_اقرأ_بودي_مور` | `httpunk.h1.client.Connection.read_body_more` | دالة |
| `هتبونك_ه_1_كلينت_كونيكتيون_اكتب` | `httpunk.h1.client.Connection.write` | دالة |
| `هتبونك_ه_1_كلينت_كونيكتيون_انتظار_يدل` | `httpunk.h1.client.Connection.wait_idle` | دالة |
| `هتبونك_ه_1_كلينت_كونيكتيون_بويسون_ونيكسبيكتيد` | `httpunk.h1.client.Connection.poison_unexpected` | دالة |
| `هتبونك_ه_1_كلينت_كونيكتيون_ريليس_سلوت` | `httpunk.h1.client.Connection.release_slot` | دالة |
| `هتبونك_ه_1_كلينت_كونيكتيون_سيند_ريكويست` | `httpunk.h1.client.Connection.send_request` | دالة |
| `هتبونك_ه_1_كلينت_كونيكتيون_كونيكت` | `httpunk.h1.client.Connection.connect` | دالة |
| `هتبونك_ه_1_كونيكتيون_H_1_فرامينج` | `httpunk.h1.connection.H1Framing` | دالة |
| `هتبونك_ه_2_تدفق_تدفق` | `httpunk.h2.stream.Stream` | دالة |
| `هتبونك_ه_2_سيرفير_H_2_سيرفير` | `httpunk.h2.server.H2Server` | دالة |
| `هتبونك_ه_2_سيرفير_سيرفير_ريكويست` | `httpunk.h2.server.ServerRequest` | دالة |
| `هتبونك_ه_2_سيرفير_سيرفير_ريكويست_اقرأ` | `httpunk.h2.server.ServerRequest.read` | دالة |
| `هتبونك_ه_2_سيرفير_سيرفير_ريكويست_ريسبوند` | `httpunk.h2.server.ServerRequest.respond` | دالة |
| `هتبونك_ه_2_سيرفير_سيرفير_ريكويست_ريسيت` | `httpunk.h2.server.ServerRequest.reset` | دالة |
| `هتبونك_ه_2_سيرفير_سيرفير_ريكويست_ريسيت_ريسيفيد` | `httpunk.h2.server.ServerRequest.reset_received` | دالة |
| `هتبونك_ه_2_سيرفير_سيرفير_ريكويست_سيند_ريسبونس` | `httpunk.h2.server.ServerRequest.send_response` | دالة |
| `هتبونك_ه_2_سيرفير_سيرفير_ريكويست_يتير_بايتات` | `httpunk.h2.server.ServerRequest.aiter_bytes` | دالة |
| `هتبونك_ه_2_سيرفير_سيرفير_كونيكتيون` | `httpunk.h2.server.ServerConnection` | دالة |
| `هتبونك_ه_2_سيرفير_سيرفير_كونيكتيون_التالي_ريكويست` | `httpunk.h2.server.ServerConnection.next_request` | دالة |
| `هتبونك_ه_2_سيرفير_سيرفير_كونيكتيون_بدء` | `httpunk.h2.server.ServerConnection.start` | دالة |
| `هتبونك_ه_2_سيرفير_سيرفير_كونيكتيون_جراسيفول_شوتدون` | `httpunk.h2.server.ServerConnection.graceful_shutdown` | دالة |
| `هتبونك_ه_2_سيرفير_سيند_تدفق` | `httpunk.h2.server.SendStream` | دالة |
| `هتبونك_ه_2_سيرفير_سيند_تدفق_سيند_بيانات` | `httpunk.h2.server.SendStream.send_data` | دالة |
| `هتبونك_ه_2_سيرفير_سيند_تدفق_سيند_تريليرس` | `httpunk.h2.server.SendStream.send_trailers` | دالة |
| `هتبونك_ه_2_سيرفير_سيند_تدفق_سيند_ريسيت` | `httpunk.h2.server.SendStream.send_reset` | دالة |
| `هتبونك_ه_2_شار_H_2_ريسبونس_بودي` | `httpunk.h2.share.H2ResponseBody` | دالة |
| `هتبونك_ه_2_شار_H_2_ريسبونس_بودي_اكلوس` | `httpunk.h2.share.H2ResponseBody.aclose` | دالة |
| `هتبونك_ه_2_شار_H_2_ريسبونس_بودي_يتير_بايتات` | `httpunk.h2.share.H2ResponseBody.aiter_bytes` | دالة |
| `هتبونك_ه_2_كلينت_H_2_كونيكتيون` | `httpunk.h2.client.H2Connection` | دالة |
| `هتبونك_ه_2_كلينت_H_2_كونيكتيون_ريدي` | `httpunk.h2.client.H2Connection.ready` | دالة |
| `هتبونك_ه_2_كلينت_H_2_كونيكتيون_سيند_ريكويست` | `httpunk.h2.client.H2Connection.send_request` | دالة |
| `هتبونك_ه_2_كلينت_كونيكتيون` | `httpunk.h2.client.Connection` | دالة |
| `هتبونك_ه_2_كلينت_كونيكتيون_كونيكت` | `httpunk.h2.client.Connection.connect` | دالة |
| `هتبونك_ه_2_كونيكتيون_H_2_كونيكتيون_أساس` | `httpunk.h2.connection.H2ConnectionBase` | دالة |
| `هتبونك_ه_2_كونيكتيون_H_2_كونيكتيون_أساس_أغلق` | `httpunk.h2.connection.H2ConnectionBase.close` | دالة |
| `هتبونك_ه_2_كونيكتيون_H_2_كونيكتيون_أساس_ابورت` | `httpunk.h2.connection.H2ConnectionBase.abort` | دالة |
| `هتبونك_ه_2_كونيكتيون_H_2_كونيكتيون_أساس_تشيك_سيند_هيديرس` | `httpunk.h2.connection.H2ConnectionBase.check_send_headers` | دالة |
| `هتبونك_وتيل_اوتو_بويلدير` | `httpunk.util.auto.Builder` | دالة |
| `هتبونك_وتيل_اوتو_بويلدير_سيرف_كونيكتيون` | `httpunk.util.auto.Builder.serve_connection` | دالة |
| `هتبونك_وتيل_اوتو_بويلدير_هتب_1` | `httpunk.util.auto.Builder.http1` | دالة |
| `هتبونك_وتيل_اوتو_بويلدير_هتب_1_فقط` | `httpunk.util.auto.Builder.http1_only` | دالة |
| `هتبونك_وتيل_اوتو_بويلدير_هتب_2` | `httpunk.util.auto.Builder.http2` | دالة |
| `هتبونك_وتيل_اوتو_بويلدير_هتب_2_فقط` | `httpunk.util.auto.Builder.http2_only` | دالة |
| `هتبونك_وتيل_اوتو_سنيف_كانسيليد_خطأ` | `httpunk.util.auto.SniffCancelledError` | دالة |
| `هتبونك_وتيل_اوتو_سيرف` | `httpunk.util.auto.serve` | دالة |
| `هتبونك_وتيل_اوتو_هتب_1_بويلدير` | `httpunk.util.auto.Http1Builder` | دالة |
| `هتبونك_وتيل_اوتو_هتب_1_بويلدير_أقصى_بوف_حجم` | `httpunk.util.auto.Http1Builder.max_buf_size` | دالة |
| `هتبونك_وتيل_اوتو_هتب_1_بويلدير_أقصى_هيديرس` | `httpunk.util.auto.Http1Builder.max_headers` | دالة |
| `هتبونك_وتيل_اوتو_هتب_1_بويلدير_اوتو_تاريخ_هيدير` | `httpunk.util.auto.Http1Builder.auto_date_header` | دالة |
| `هتبونك_وتيل_اوتو_هتب_1_بويلدير_تيتل_كاس_هيديرس` | `httpunk.util.auto.Http1Builder.title_case_headers` | دالة |
| `هتبونك_وتيل_اوتو_هتب_1_بويلدير_سيرف_كونيكتيون` | `httpunk.util.auto.Http1Builder.serve_connection` | دالة |
| `هتبونك_وتيل_اوتو_هتب_1_بويلدير_كيب_اليف` | `httpunk.util.auto.Http1Builder.keep_alive` | دالة |
| `هتبونك_وتيل_اوتو_هتب_1_بويلدير_هالف_أغلق` | `httpunk.util.auto.Http1Builder.half_close` | دالة |
| `هتبونك_وتيل_اوتو_هتب_1_بويلدير_هتب_2` | `httpunk.util.auto.Http1Builder.http2` | دالة |
| `هتبونك_وتيل_اوتو_هتب_1_بويلدير_هيدير_اقرأ_مهلة` | `httpunk.util.auto.Http1Builder.header_read_timeout` | دالة |
| `هتبونك_وتيل_اوتو_هتب_1_بويلدير_يجنور_ينفاليد_هيديرس` | `httpunk.util.auto.Http1Builder.ignore_invalid_headers` | دالة |
| `هتبونك_وتيل_اوتو_هتب_2_بويلدير` | `httpunk.util.auto.Http2Builder` | دالة |
| `هتبونك_وتيل_اوتو_هتب_2_بويلدير_أقصى_بيندينج_اكسيبت_ريسيت_ستريمس` | `httpunk.util.auto.Http2Builder.max_pending_accept_reset_streams` | دالة |
| `هتبونك_وتيل_اوتو_هتب_2_بويلدير_أقصى_سيند_بوف_حجم` | `httpunk.util.auto.Http2Builder.max_send_buf_size` | دالة |
| `هتبونك_وتيل_اوتو_هتب_2_بويلدير_أقصى_فرام_حجم` | `httpunk.util.auto.Http2Builder.max_frame_size` | دالة |
| `هتبونك_وتيل_اوتو_هتب_2_بويلدير_أقصى_كونكورينت_ستريمس` | `httpunk.util.auto.Http2Builder.max_concurrent_streams` | دالة |
| `هتبونك_وتيل_اوتو_هتب_2_بويلدير_أقصى_لوكال_خطأ_ريسيت_ستريمس` | `httpunk.util.auto.Http2Builder.max_local_error_reset_streams` | دالة |
| `هتبونك_وتيل_اوتو_هتب_2_بويلدير_أقصى_هيدير_قائمة_حجم` | `httpunk.util.auto.Http2Builder.max_header_list_size` | دالة |
| `هتبونك_وتيل_اوتو_هتب_2_بويلدير_اوتو_تاريخ_هيدير` | `httpunk.util.auto.Http2Builder.auto_date_header` | دالة |
| `هتبونك_وتيل_اوتو_هتب_2_بويلدير_بيانات_فرام_بودجيت` | `httpunk.util.auto.Http2Builder.data_frame_budget` | دالة |
| `هتبونك_وتيل_اوتو_هتب_2_بويلدير_سيرف_كونيكتيون` | `httpunk.util.auto.Http2Builder.serve_connection` | دالة |
| `هتبونك_وتيل_اوتو_هتب_2_بويلدير_كيب_اليف_مهلة` | `httpunk.util.auto.Http2Builder.keep_alive_timeout` | دالة |
| `هتبونك_وتيل_اوتو_هتب_2_بويلدير_كيب_اليف_ينتيرفال` | `httpunk.util.auto.Http2Builder.keep_alive_interval` | دالة |
| `هتبونك_وتيل_اوتو_هتب_2_بويلدير_هتب_1` | `httpunk.util.auto.Http2Builder.http1` | دالة |
| `هتبونك_وتيل_اوتو_هتب_2_بويلدير_ينيتيال_تدفق_نافذة_حجم` | `httpunk.util.auto.Http2Builder.initial_stream_window_size` | دالة |
| `هتبونك_وتيل_اوتو_هتب_2_بويلدير_ينيتيال_كونيكتيون_نافذة_حجم` | `httpunk.util.auto.Http2Builder.initial_connection_window_size` | دالة |
| `هتبونك_وتيل_بول_ذاكرة_مؤقتة` | `httpunk.util.pool.Cache` | دالة |
| `هتبونك_وتيل_بول_ذاكرة_مؤقتة_اكلوس` | `httpunk.util.pool.Cache.aclose` | دالة |
| `هتبونك_وتيل_بول_ذاكرة_مؤقتة_تشيكاوت` | `httpunk.util.pool.Cache.checkout` | دالة |
| `هتبونك_وتيل_بول_ذاكرة_مؤقتة_ريتين` | `httpunk.util.pool.Cache.retain` | دالة |
| `هتبونك_وتيل_بول_ذاكرة_مؤقتة_هل_يمبتي` | `httpunk.util.pool.Cache.is_empty` | دالة |
| `هتبونك_وتيل_بول_سينجليتون` | `httpunk.util.pool.Singleton` | دالة |
| `هتبونك_وتيل_بول_سينجليتون_اكلوس` | `httpunk.util.pool.Singleton.aclose` | دالة |
| `هتبونك_وتيل_بول_سينجليتون_جلب` | `httpunk.util.pool.Singleton.get` | دالة |
| `هتبونك_وتيل_بول_سينجليتون_ريتين` | `httpunk.util.pool.Singleton.retain` | دالة |
| `هتبونك_وتيل_بول_سينجليتون_هل_يمبتي` | `httpunk.util.pool.Singleton.is_empty` | دالة |
| `هتبونك_وتيل_بول_طبّق` | `httpunk.util.pool.Map` | دالة |
| `هتبونك_وتيل_بول_طبّق_اكلوس` | `httpunk.util.pool.Map.aclose` | دالة |
| `هتبونك_وتيل_بول_طبّق_امسح` | `httpunk.util.pool.Map.clear` | دالة |
| `هتبونك_وتيل_بول_طبّق_بول_فور` | `httpunk.util.pool.Map.pool_for` | دالة |
| `هتبونك_وتيل_بول_طبّق_ريتين` | `httpunk.util.pool.Map.retain` | دالة |
| `هتبونك_وتيل_بول_طبّق_هل_يمبتي` | `httpunk.util.pool.Map.is_empty` | دالة |
| `هتبونك_وتيل_بول_كانسيليد` | `httpunk.util.pool.Canceled` | دالة |
| `هتبونك_وتيل_جراسيفول_جراسيفول_شوتدون` | `httpunk.util.graceful.GracefulShutdown` | دالة |
| `هتبونك_وتيل_جراسيفول_جراسيفول_شوتدون_شوتدون` | `httpunk.util.graceful.GracefulShutdown.shutdown` | دالة |
| `هتبونك_وتيل_جراسيفول_جراسيفول_شوتدون_عدد` | `httpunk.util.graceful.GracefulShutdown.count` | دالة |
| `هتبونك_وتيل_جراسيفول_جراسيفول_شوتدون_واتش` | `httpunk.util.graceful.GracefulShutdown.watch` | دالة |
| `هتبونك_وتيل_جراسيفول_جراسيفول_شوتدون_واتشير` | `httpunk.util.graceful.GracefulShutdown.watcher` | دالة |
| `هتبونك_وتيل_كلينت_كونيكت` | `httpunk.util.client.connect` | دالة |
| `هتبونك_يكسيبتيونس_تدفق_ريسيت_خطأ` | `httpunk.exceptions.StreamResetError` | دالة |
| `هتبونك_يكسيبتيونس_جو_اوي_خطأ` | `httpunk.exceptions.GoAwayError` | دالة |
| `هتبونك_يكسيبتيونس_فريش_يكسك` | `httpunk.exceptions.fresh_exc` | دالة |
| `هتبونك_أنواع_TYPE_تشيكينج` | `httpunk.types.TYPE_CHECKING` | ثابت |
| `هتبونك_ه_1_سيرفير_BODY_ASYNC` | `httpunk.h1.server.BODY_ASYNC` | ثابت |
| `هتبونك_ه_1_سيرفير_H1_NEXT_CLOSE` | `httpunk.h1.server.H1_NEXT_CLOSE` | ثابت |
| `هتبونك_ه_1_سيرفير_H1_NEXT_DRAIN` | `httpunk.h1.server.H1_NEXT_DRAIN` | ثابت |
| `هتبونك_ه_1_سيرفير_H1_NEXT_NONE` | `httpunk.h1.server.H1_NEXT_NONE` | ثابت |
| `هتبونك_ه_1_سيرفير_H1_NEXT_RAISE` | `httpunk.h1.server.H1_NEXT_RAISE` | ثابت |
| `هتبونك_ه_1_سيرفير_H1_READ_EOF` | `httpunk.h1.server.H1_READ_EOF` | ثابت |
| `هتبونك_ه_1_سيرفير_H1_READ_PARSE` | `httpunk.h1.server.H1_READ_PARSE` | ثابت |
| `هتبونك_ه_1_سيرفير_H1_READ_شوتدون` | `httpunk.h1.server.H1_READ_SHUTDOWN` | ثابت |
| `هتبونك_ه_1_سيرفير_H1_READ_واتشير` | `httpunk.h1.server.H1_READ_WATCHER` | ثابت |
| `هتبونك_ه_1_سيرفير_H1_REQ_OK` | `httpunk.h1.server.H1_REQ_OK` | ثابت |
| `هتبونك_ه_1_سيرفير_H1_REQ_PEER_كلوسيد` | `httpunk.h1.server.H1_REQ_PEER_CLOSED` | ثابت |
| `هتبونك_ه_1_سيرفير_H1_REQ_باركيد` | `httpunk.h1.server.H1_REQ_PARKED` | ثابت |
| `هتبونك_ه_1_سيرفير_H1_REQ_كونتينوي` | `httpunk.h1.server.H1_REQ_CONTINUE` | ثابت |
| `هتبونك_ه_1_سيرفير_TYPE_تشيكينج` | `httpunk.h1.server.TYPE_CHECKING` | ثابت |
| `هتبونك_ه_1_كلينت_BODY_ASYNC` | `httpunk.h1.client.BODY_ASYNC` | ثابت |
| `هتبونك_ه_1_كلينت_H1_WATCH_IDLE_BYTES` | `httpunk.h1.client.H1_WATCH_IDLE_BYTES` | ثابت |
| `هتبونك_ه_1_كلينت_H1_WATCH_IDLE_EOF` | `httpunk.h1.client.H1_WATCH_IDLE_EOF` | ثابت |
| `هتبونك_ه_1_كلينت_H1_WATCH_IDLE_ERROR` | `httpunk.h1.client.H1_WATCH_IDLE_ERROR` | ثابت |
| `هتبونك_ه_1_كلينت_TYPE_تشيكينج` | `httpunk.h1.client.TYPE_CHECKING` | ثابت |
| `هتبونك_ه_1_كونيكتيون_BODY_ASYNC` | `httpunk.h1.connection.BODY_ASYNC` | ثابت |
| `هتبونك_ه_1_كونيكتيون_BODY_BYTES` | `httpunk.h1.connection.BODY_BYTES` | ثابت |
| `هتبونك_ه_1_كونيكتيون_BODY_NONE` | `httpunk.h1.connection.BODY_NONE` | ثابت |
| `هتبونك_ه_1_كونيكتيون_BODY_SYNC` | `httpunk.h1.connection.BODY_SYNC` | ثابت |
| `هتبونك_ه_2_سيرفير_TYPE_تشيكينج` | `httpunk.h2.server.TYPE_CHECKING` | ثابت |
| `هتبونك_ه_2_كلينت_TYPE_تشيكينج` | `httpunk.h2.client.TYPE_CHECKING` | ثابت |
| `هتبونك_ه_2_كونيكتيون_H2_FLAG_CONN_DONE` | `httpunk.h2.connection.H2_FLAG_CONN_DONE` | ثابت |
| `هتبونك_ه_2_كونيكتيون_H2_FLAG_SLOT_FREED` | `httpunk.h2.connection.H2_FLAG_SLOT_FREED` | ثابت |
| `هتبونك_ه_2_كونيكتيون_H2_FLAG_STOP_اكسيبتينج` | `httpunk.h2.connection.H2_FLAG_STOP_ACCEPTING` | ثابت |
| `هتبونك_ه_2_كونيكتيون_H2_FLAG_WAKE` | `httpunk.h2.connection.H2_FLAG_WAKE` | ثابت |
| `هتبونك_ه_2_كونيكتيون_H2_FLAG_كاباسيتي` | `httpunk.h2.connection.H2_FLAG_CAPACITY` | ثابت |
| `هتبونك_ه_2_كونيكتيون_H2_بريفاك` | `httpunk.h2.connection.H2_PREFACE` | ثابت |
| `هتبونك_ه_2_كونيكتيون_H2_هيديرس_HEAD` | `httpunk.h2.connection.H2_HEADERS_HEAD` | ثابت |
| `هتبونك_ه_2_كونيكتيون_H2_هيديرس_تريليرس` | `httpunk.h2.connection.H2_HEADERS_TRAILERS` | ثابت |
| `هتبونك_ه_2_كونيكتيون_H2_هيديرس_وبينيد` | `httpunk.h2.connection.H2_HEADERS_OPENED` | ثابت |
| `هتبونك_ه_2_كونيكتيون_بريفاك` | `httpunk.h2.connection.PREFACE` | ثابت |
| `هتبونك_وتيل_اوتو_TYPE_تشيكينج` | `httpunk.util.auto.TYPE_CHECKING` | ثابت |
| `هتبونك_وتيل_اوتو_بريفاك` | `httpunk.util.auto.PREFACE` | ثابت |
| `هتبونك_وتيل_كلينت_TYPE_تشيكينج` | `httpunk.util.client.TYPE_CHECKING` | ثابت |
