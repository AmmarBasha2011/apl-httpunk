"""مولّد تلقائياً — مكتبة httpunk لـ APL.

مكتبة httpunk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية httpunk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HTTPUNK_FUNCS = {
    "هتبونك_أنواع_ريسبونس": "httpunk.types.Response",
    "هتبونك_أنواع_ريسبونس_اقرأ": "httpunk.types.Response.read",
    "هتبونك_أنواع_ريسبونس_اكلوس": "httpunk.types.Response.aclose",
    "هتبونك_أنواع_ريسبونس_يتير_بايتات": "httpunk.types.Response.aiter_bytes",
    "هتبونك_أنواع_ريكويست": "httpunk.types.Request",
    "هتبونك_أنواع_فيرسيون": "httpunk.types.Version",
    "هتبونك_اسينسيو_H_1_سيرفير_بروتوكول": "httpunk.asyncio.H1ServerProtocol",
    "هتبونك_اسينسيو_H_1_كلينت_بروتوكول": "httpunk.asyncio.H1ClientProtocol",
    "هتبونك_اسينسيو_H_2_سيرفير_بروتوكول": "httpunk.asyncio.H2ServerProtocol",
    "هتبونك_اسينسيو_H_2_كلينت_بروتوكول": "httpunk.asyncio.H2ClientProtocol",
    "هتبونك_اسينسيو_اوتو_سيرفير_بروتوكول": "httpunk.asyncio.AutoServerProtocol",
    "هتبونك_اسينسيو_اوتو_سيرفير_بروتوكول_جراسيفول_شوتدون": "httpunk.asyncio.AutoServerProtocol.graceful_shutdown",
    "هتبونك_اسينسيو_اوتو_كلينت_بروتوكول": "httpunk.asyncio.AutoClientProtocol",
    "هتبونك_اسينسيو_سيرفير_كونيكتيونس": "httpunk.asyncio.ServerConnections",
    "هتبونك_اسينسيو_سيرفير_كونيكتيونس_تراك": "httpunk.asyncio.ServerConnections.track",
    "هتبونك_اسينسيو_سيرفير_كونيكتيونس_شوتدون": "httpunk.asyncio.ServerConnections.shutdown",
    "هتبونك_اسينسيو_سيرفير_كونيكتيونس_عدد": "httpunk.asyncio.ServerConnections.count",
    "هتبونك_ه_1_سيرفير_H_1_سيرفير": "httpunk.h1.server.H1Server",
    "هتبونك_ه_1_سيرفير_سيرفير_ريكويست": "httpunk.h1.server.ServerRequest",
    "هتبونك_ه_1_سيرفير_سيرفير_ريكويست_اقرأ": "httpunk.h1.server.ServerRequest.read",
    "هتبونك_ه_1_سيرفير_سيرفير_ريكويست_بير_كلوسيد": "httpunk.h1.server.ServerRequest.peer_closed",
    "هتبونك_ه_1_سيرفير_سيرفير_ريكويست_ديتاتش": "httpunk.h1.server.ServerRequest.detach",
    "هتبونك_ه_1_سيرفير_سيرفير_ريكويست_ريسبوند": "httpunk.h1.server.ServerRequest.respond",
    "هتبونك_ه_1_سيرفير_سيرفير_ريكويست_سيند_ريسبونس": "httpunk.h1.server.ServerRequest.send_response",
    "هتبونك_ه_1_سيرفير_سيرفير_ريكويست_يتير_بايتات": "httpunk.h1.server.ServerRequest.aiter_bytes",
    "هتبونك_ه_1_سيرفير_سيرفير_كونيكتيون": "httpunk.h1.server.ServerConnection",
    "هتبونك_ه_1_سيرفير_سيرفير_كونيكتيون_أغلق": "httpunk.h1.server.ServerConnection.close",
    "هتبونك_ه_1_سيرفير_سيرفير_كونيكتيون_ابورت": "httpunk.h1.server.ServerConnection.abort",
    "هتبونك_ه_1_سيرفير_سيرفير_كونيكتيون_اقرأ_بودي_مور": "httpunk.h1.server.ServerConnection.read_body_more",
    "هتبونك_ه_1_سيرفير_سيرفير_كونيكتيون_اكتب": "httpunk.h1.server.ServerConnection.write",
    "هتبونك_ه_1_سيرفير_سيرفير_كونيكتيون_التالي_ريكويست": "httpunk.h1.server.ServerConnection.next_request",
    "هتبونك_ه_1_سيرفير_سيرفير_كونيكتيون_بدء": "httpunk.h1.server.ServerConnection.start",
    "هتبونك_ه_1_سيرفير_سيرفير_كونيكتيون_جراسيفول_شوتدون": "httpunk.h1.server.ServerConnection.graceful_shutdown",
    "هتبونك_ه_1_سيرفير_سيند_تدفق": "httpunk.h1.server.SendStream",
    "هتبونك_ه_1_سيرفير_سيند_تدفق_سيند_بيانات": "httpunk.h1.server.SendStream.send_data",
    "هتبونك_ه_1_سيرفير_سيند_تدفق_سيند_تريليرس": "httpunk.h1.server.SendStream.send_trailers",
    "هتبونك_ه_1_سيرفير_سيند_تدفق_سيند_ريسيت": "httpunk.h1.server.SendStream.send_reset",
    "هتبونك_ه_1_شار_H_1_ريسبونس_بودي": "httpunk.h1.share.H1ResponseBody",
    "هتبونك_ه_1_شار_H_1_ريسبونس_بودي_اكلوس": "httpunk.h1.share.H1ResponseBody.aclose",
    "هتبونك_ه_1_شار_H_1_ريسبونس_بودي_يتير_بايتات": "httpunk.h1.share.H1ResponseBody.aiter_bytes",
    "هتبونك_ه_1_شار_H_1_وبجراديد": "httpunk.h1.share.H1Upgraded",
    "هتبونك_ه_1_شار_H_1_وبجراديد_اكلوس": "httpunk.h1.share.H1Upgraded.aclose",
    "هتبونك_ه_1_شار_H_1_وبجراديد_دونكاست": "httpunk.h1.share.H1Upgraded.downcast",
    "هتبونك_ه_1_شار_H_1_وبجراديد_ريسيف_سوم": "httpunk.h1.share.H1Upgraded.receive_some",
    "هتبونك_ه_1_شار_H_1_وبجراديد_سيند_كل": "httpunk.h1.share.H1Upgraded.send_all",
    "هتبونك_ه_1_كلينت_H_1_كونيكتيون": "httpunk.h1.client.H1Connection",
    "هتبونك_ه_1_كلينت_H_1_كونيكتيون_ريدي": "httpunk.h1.client.H1Connection.ready",
    "هتبونك_ه_1_كلينت_H_1_كونيكتيون_سيند_ريكويست": "httpunk.h1.client.H1Connection.send_request",
    "هتبونك_ه_1_كلينت_كونيكتيون": "httpunk.h1.client.Connection",
    "هتبونك_ه_1_كلينت_كونيكتيون_أغلق": "httpunk.h1.client.Connection.close",
    "هتبونك_ه_1_كلينت_كونيكتيون_ابورت": "httpunk.h1.client.Connection.abort",
    "هتبونك_ه_1_كلينت_كونيكتيون_اقرأ_بودي_مور": "httpunk.h1.client.Connection.read_body_more",
    "هتبونك_ه_1_كلينت_كونيكتيون_اكتب": "httpunk.h1.client.Connection.write",
    "هتبونك_ه_1_كلينت_كونيكتيون_انتظار_يدل": "httpunk.h1.client.Connection.wait_idle",
    "هتبونك_ه_1_كلينت_كونيكتيون_بويسون_ونيكسبيكتيد": "httpunk.h1.client.Connection.poison_unexpected",
    "هتبونك_ه_1_كلينت_كونيكتيون_ريليس_سلوت": "httpunk.h1.client.Connection.release_slot",
    "هتبونك_ه_1_كلينت_كونيكتيون_سيند_ريكويست": "httpunk.h1.client.Connection.send_request",
    "هتبونك_ه_1_كلينت_كونيكتيون_كونيكت": "httpunk.h1.client.Connection.connect",
    "هتبونك_ه_1_كونيكتيون_H_1_فرامينج": "httpunk.h1.connection.H1Framing",
    "هتبونك_ه_2_تدفق_تدفق": "httpunk.h2.stream.Stream",
    "هتبونك_ه_2_سيرفير_H_2_سيرفير": "httpunk.h2.server.H2Server",
    "هتبونك_ه_2_سيرفير_سيرفير_ريكويست": "httpunk.h2.server.ServerRequest",
    "هتبونك_ه_2_سيرفير_سيرفير_ريكويست_اقرأ": "httpunk.h2.server.ServerRequest.read",
    "هتبونك_ه_2_سيرفير_سيرفير_ريكويست_ريسبوند": "httpunk.h2.server.ServerRequest.respond",
    "هتبونك_ه_2_سيرفير_سيرفير_ريكويست_ريسيت": "httpunk.h2.server.ServerRequest.reset",
    "هتبونك_ه_2_سيرفير_سيرفير_ريكويست_ريسيت_ريسيفيد": "httpunk.h2.server.ServerRequest.reset_received",
    "هتبونك_ه_2_سيرفير_سيرفير_ريكويست_سيند_ريسبونس": "httpunk.h2.server.ServerRequest.send_response",
    "هتبونك_ه_2_سيرفير_سيرفير_ريكويست_يتير_بايتات": "httpunk.h2.server.ServerRequest.aiter_bytes",
    "هتبونك_ه_2_سيرفير_سيرفير_كونيكتيون": "httpunk.h2.server.ServerConnection",
    "هتبونك_ه_2_سيرفير_سيرفير_كونيكتيون_التالي_ريكويست": "httpunk.h2.server.ServerConnection.next_request",
    "هتبونك_ه_2_سيرفير_سيرفير_كونيكتيون_بدء": "httpunk.h2.server.ServerConnection.start",
    "هتبونك_ه_2_سيرفير_سيرفير_كونيكتيون_جراسيفول_شوتدون": "httpunk.h2.server.ServerConnection.graceful_shutdown",
    "هتبونك_ه_2_سيرفير_سيند_تدفق": "httpunk.h2.server.SendStream",
    "هتبونك_ه_2_سيرفير_سيند_تدفق_سيند_بيانات": "httpunk.h2.server.SendStream.send_data",
    "هتبونك_ه_2_سيرفير_سيند_تدفق_سيند_تريليرس": "httpunk.h2.server.SendStream.send_trailers",
    "هتبونك_ه_2_سيرفير_سيند_تدفق_سيند_ريسيت": "httpunk.h2.server.SendStream.send_reset",
    "هتبونك_ه_2_شار_H_2_ريسبونس_بودي": "httpunk.h2.share.H2ResponseBody",
    "هتبونك_ه_2_شار_H_2_ريسبونس_بودي_اكلوس": "httpunk.h2.share.H2ResponseBody.aclose",
    "هتبونك_ه_2_شار_H_2_ريسبونس_بودي_يتير_بايتات": "httpunk.h2.share.H2ResponseBody.aiter_bytes",
    "هتبونك_ه_2_كلينت_H_2_كونيكتيون": "httpunk.h2.client.H2Connection",
    "هتبونك_ه_2_كلينت_H_2_كونيكتيون_ريدي": "httpunk.h2.client.H2Connection.ready",
    "هتبونك_ه_2_كلينت_H_2_كونيكتيون_سيند_ريكويست": "httpunk.h2.client.H2Connection.send_request",
    "هتبونك_ه_2_كلينت_كونيكتيون": "httpunk.h2.client.Connection",
    "هتبونك_ه_2_كلينت_كونيكتيون_كونيكت": "httpunk.h2.client.Connection.connect",
    "هتبونك_ه_2_كونيكتيون_H_2_كونيكتيون_أساس": "httpunk.h2.connection.H2ConnectionBase",
    "هتبونك_ه_2_كونيكتيون_H_2_كونيكتيون_أساس_أغلق": "httpunk.h2.connection.H2ConnectionBase.close",
    "هتبونك_ه_2_كونيكتيون_H_2_كونيكتيون_أساس_ابورت": "httpunk.h2.connection.H2ConnectionBase.abort",
    "هتبونك_ه_2_كونيكتيون_H_2_كونيكتيون_أساس_تشيك_سيند_هيديرس": "httpunk.h2.connection.H2ConnectionBase.check_send_headers",
    "هتبونك_وتيل_اوتو_بويلدير": "httpunk.util.auto.Builder",
    "هتبونك_وتيل_اوتو_بويلدير_سيرف_كونيكتيون": "httpunk.util.auto.Builder.serve_connection",
    "هتبونك_وتيل_اوتو_بويلدير_هتب_1": "httpunk.util.auto.Builder.http1",
    "هتبونك_وتيل_اوتو_بويلدير_هتب_1_فقط": "httpunk.util.auto.Builder.http1_only",
    "هتبونك_وتيل_اوتو_بويلدير_هتب_2": "httpunk.util.auto.Builder.http2",
    "هتبونك_وتيل_اوتو_بويلدير_هتب_2_فقط": "httpunk.util.auto.Builder.http2_only",
    "هتبونك_وتيل_اوتو_سنيف_كانسيليد_خطأ": "httpunk.util.auto.SniffCancelledError",
    "هتبونك_وتيل_اوتو_سيرف": "httpunk.util.auto.serve",
    "هتبونك_وتيل_اوتو_هتب_1_بويلدير": "httpunk.util.auto.Http1Builder",
    "هتبونك_وتيل_اوتو_هتب_1_بويلدير_أقصى_بوف_حجم": "httpunk.util.auto.Http1Builder.max_buf_size",
    "هتبونك_وتيل_اوتو_هتب_1_بويلدير_أقصى_هيديرس": "httpunk.util.auto.Http1Builder.max_headers",
    "هتبونك_وتيل_اوتو_هتب_1_بويلدير_اوتو_تاريخ_هيدير": "httpunk.util.auto.Http1Builder.auto_date_header",
    "هتبونك_وتيل_اوتو_هتب_1_بويلدير_تيتل_كاس_هيديرس": "httpunk.util.auto.Http1Builder.title_case_headers",
    "هتبونك_وتيل_اوتو_هتب_1_بويلدير_سيرف_كونيكتيون": "httpunk.util.auto.Http1Builder.serve_connection",
    "هتبونك_وتيل_اوتو_هتب_1_بويلدير_كيب_اليف": "httpunk.util.auto.Http1Builder.keep_alive",
    "هتبونك_وتيل_اوتو_هتب_1_بويلدير_هالف_أغلق": "httpunk.util.auto.Http1Builder.half_close",
    "هتبونك_وتيل_اوتو_هتب_1_بويلدير_هتب_2": "httpunk.util.auto.Http1Builder.http2",
    "هتبونك_وتيل_اوتو_هتب_1_بويلدير_هيدير_اقرأ_مهلة": "httpunk.util.auto.Http1Builder.header_read_timeout",
    "هتبونك_وتيل_اوتو_هتب_1_بويلدير_يجنور_ينفاليد_هيديرس": "httpunk.util.auto.Http1Builder.ignore_invalid_headers",
    "هتبونك_وتيل_اوتو_هتب_2_بويلدير": "httpunk.util.auto.Http2Builder",
    "هتبونك_وتيل_اوتو_هتب_2_بويلدير_أقصى_بيندينج_اكسيبت_ريسيت_ستريمس": "httpunk.util.auto.Http2Builder.max_pending_accept_reset_streams",
    "هتبونك_وتيل_اوتو_هتب_2_بويلدير_أقصى_سيند_بوف_حجم": "httpunk.util.auto.Http2Builder.max_send_buf_size",
    "هتبونك_وتيل_اوتو_هتب_2_بويلدير_أقصى_فرام_حجم": "httpunk.util.auto.Http2Builder.max_frame_size",
    "هتبونك_وتيل_اوتو_هتب_2_بويلدير_أقصى_كونكورينت_ستريمس": "httpunk.util.auto.Http2Builder.max_concurrent_streams",
    "هتبونك_وتيل_اوتو_هتب_2_بويلدير_أقصى_لوكال_خطأ_ريسيت_ستريمس": "httpunk.util.auto.Http2Builder.max_local_error_reset_streams",
    "هتبونك_وتيل_اوتو_هتب_2_بويلدير_أقصى_هيدير_قائمة_حجم": "httpunk.util.auto.Http2Builder.max_header_list_size",
    "هتبونك_وتيل_اوتو_هتب_2_بويلدير_اوتو_تاريخ_هيدير": "httpunk.util.auto.Http2Builder.auto_date_header",
    "هتبونك_وتيل_اوتو_هتب_2_بويلدير_بيانات_فرام_بودجيت": "httpunk.util.auto.Http2Builder.data_frame_budget",
    "هتبونك_وتيل_اوتو_هتب_2_بويلدير_سيرف_كونيكتيون": "httpunk.util.auto.Http2Builder.serve_connection",
    "هتبونك_وتيل_اوتو_هتب_2_بويلدير_كيب_اليف_مهلة": "httpunk.util.auto.Http2Builder.keep_alive_timeout",
    "هتبونك_وتيل_اوتو_هتب_2_بويلدير_كيب_اليف_ينتيرفال": "httpunk.util.auto.Http2Builder.keep_alive_interval",
    "هتبونك_وتيل_اوتو_هتب_2_بويلدير_هتب_1": "httpunk.util.auto.Http2Builder.http1",
    "هتبونك_وتيل_اوتو_هتب_2_بويلدير_ينيتيال_تدفق_نافذة_حجم": "httpunk.util.auto.Http2Builder.initial_stream_window_size",
    "هتبونك_وتيل_اوتو_هتب_2_بويلدير_ينيتيال_كونيكتيون_نافذة_حجم": "httpunk.util.auto.Http2Builder.initial_connection_window_size",
    "هتبونك_وتيل_بول_ذاكرة_مؤقتة": "httpunk.util.pool.Cache",
    "هتبونك_وتيل_بول_ذاكرة_مؤقتة_اكلوس": "httpunk.util.pool.Cache.aclose",
    "هتبونك_وتيل_بول_ذاكرة_مؤقتة_تشيكاوت": "httpunk.util.pool.Cache.checkout",
    "هتبونك_وتيل_بول_ذاكرة_مؤقتة_ريتين": "httpunk.util.pool.Cache.retain",
    "هتبونك_وتيل_بول_ذاكرة_مؤقتة_هل_يمبتي": "httpunk.util.pool.Cache.is_empty",
    "هتبونك_وتيل_بول_سينجليتون": "httpunk.util.pool.Singleton",
    "هتبونك_وتيل_بول_سينجليتون_اكلوس": "httpunk.util.pool.Singleton.aclose",
    "هتبونك_وتيل_بول_سينجليتون_جلب": "httpunk.util.pool.Singleton.get",
    "هتبونك_وتيل_بول_سينجليتون_ريتين": "httpunk.util.pool.Singleton.retain",
    "هتبونك_وتيل_بول_سينجليتون_هل_يمبتي": "httpunk.util.pool.Singleton.is_empty",
    "هتبونك_وتيل_بول_طبّق": "httpunk.util.pool.Map",
    "هتبونك_وتيل_بول_طبّق_اكلوس": "httpunk.util.pool.Map.aclose",
    "هتبونك_وتيل_بول_طبّق_امسح": "httpunk.util.pool.Map.clear",
    "هتبونك_وتيل_بول_طبّق_بول_فور": "httpunk.util.pool.Map.pool_for",
    "هتبونك_وتيل_بول_طبّق_ريتين": "httpunk.util.pool.Map.retain",
    "هتبونك_وتيل_بول_طبّق_هل_يمبتي": "httpunk.util.pool.Map.is_empty",
    "هتبونك_وتيل_بول_كانسيليد": "httpunk.util.pool.Canceled",
    "هتبونك_وتيل_جراسيفول_جراسيفول_شوتدون": "httpunk.util.graceful.GracefulShutdown",
    "هتبونك_وتيل_جراسيفول_جراسيفول_شوتدون_شوتدون": "httpunk.util.graceful.GracefulShutdown.shutdown",
    "هتبونك_وتيل_جراسيفول_جراسيفول_شوتدون_عدد": "httpunk.util.graceful.GracefulShutdown.count",
    "هتبونك_وتيل_جراسيفول_جراسيفول_شوتدون_واتش": "httpunk.util.graceful.GracefulShutdown.watch",
    "هتبونك_وتيل_جراسيفول_جراسيفول_شوتدون_واتشير": "httpunk.util.graceful.GracefulShutdown.watcher",
    "هتبونك_وتيل_كلينت_كونيكت": "httpunk.util.client.connect",
    "هتبونك_يكسيبتيونس_تدفق_ريسيت_خطأ": "httpunk.exceptions.StreamResetError",
    "هتبونك_يكسيبتيونس_جو_اوي_خطأ": "httpunk.exceptions.GoAwayError",
    "هتبونك_يكسيبتيونس_فريش_يكسك": "httpunk.exceptions.fresh_exc",
}

HTTPUNK_CONSTS = {
    "هتبونك_أنواع_TYPE_تشيكينج": "httpunk.types.TYPE_CHECKING",
    "هتبونك_ه_1_سيرفير_BODY_ASYNC": "httpunk.h1.server.BODY_ASYNC",
    "هتبونك_ه_1_سيرفير_H1_NEXT_CLOSE": "httpunk.h1.server.H1_NEXT_CLOSE",
    "هتبونك_ه_1_سيرفير_H1_NEXT_DRAIN": "httpunk.h1.server.H1_NEXT_DRAIN",
    "هتبونك_ه_1_سيرفير_H1_NEXT_NONE": "httpunk.h1.server.H1_NEXT_NONE",
    "هتبونك_ه_1_سيرفير_H1_NEXT_RAISE": "httpunk.h1.server.H1_NEXT_RAISE",
    "هتبونك_ه_1_سيرفير_H1_READ_EOF": "httpunk.h1.server.H1_READ_EOF",
    "هتبونك_ه_1_سيرفير_H1_READ_PARSE": "httpunk.h1.server.H1_READ_PARSE",
    "هتبونك_ه_1_سيرفير_H1_READ_شوتدون": "httpunk.h1.server.H1_READ_SHUTDOWN",
    "هتبونك_ه_1_سيرفير_H1_READ_واتشير": "httpunk.h1.server.H1_READ_WATCHER",
    "هتبونك_ه_1_سيرفير_H1_REQ_OK": "httpunk.h1.server.H1_REQ_OK",
    "هتبونك_ه_1_سيرفير_H1_REQ_PEER_كلوسيد": "httpunk.h1.server.H1_REQ_PEER_CLOSED",
    "هتبونك_ه_1_سيرفير_H1_REQ_باركيد": "httpunk.h1.server.H1_REQ_PARKED",
    "هتبونك_ه_1_سيرفير_H1_REQ_كونتينوي": "httpunk.h1.server.H1_REQ_CONTINUE",
    "هتبونك_ه_1_سيرفير_TYPE_تشيكينج": "httpunk.h1.server.TYPE_CHECKING",
    "هتبونك_ه_1_كلينت_BODY_ASYNC": "httpunk.h1.client.BODY_ASYNC",
    "هتبونك_ه_1_كلينت_H1_WATCH_IDLE_BYTES": "httpunk.h1.client.H1_WATCH_IDLE_BYTES",
    "هتبونك_ه_1_كلينت_H1_WATCH_IDLE_EOF": "httpunk.h1.client.H1_WATCH_IDLE_EOF",
    "هتبونك_ه_1_كلينت_H1_WATCH_IDLE_ERROR": "httpunk.h1.client.H1_WATCH_IDLE_ERROR",
    "هتبونك_ه_1_كلينت_TYPE_تشيكينج": "httpunk.h1.client.TYPE_CHECKING",
    "هتبونك_ه_1_كونيكتيون_BODY_ASYNC": "httpunk.h1.connection.BODY_ASYNC",
    "هتبونك_ه_1_كونيكتيون_BODY_BYTES": "httpunk.h1.connection.BODY_BYTES",
    "هتبونك_ه_1_كونيكتيون_BODY_NONE": "httpunk.h1.connection.BODY_NONE",
    "هتبونك_ه_1_كونيكتيون_BODY_SYNC": "httpunk.h1.connection.BODY_SYNC",
    "هتبونك_ه_2_سيرفير_TYPE_تشيكينج": "httpunk.h2.server.TYPE_CHECKING",
    "هتبونك_ه_2_كلينت_TYPE_تشيكينج": "httpunk.h2.client.TYPE_CHECKING",
    "هتبونك_ه_2_كونيكتيون_H2_FLAG_CONN_DONE": "httpunk.h2.connection.H2_FLAG_CONN_DONE",
    "هتبونك_ه_2_كونيكتيون_H2_FLAG_SLOT_FREED": "httpunk.h2.connection.H2_FLAG_SLOT_FREED",
    "هتبونك_ه_2_كونيكتيون_H2_FLAG_STOP_اكسيبتينج": "httpunk.h2.connection.H2_FLAG_STOP_ACCEPTING",
    "هتبونك_ه_2_كونيكتيون_H2_FLAG_WAKE": "httpunk.h2.connection.H2_FLAG_WAKE",
    "هتبونك_ه_2_كونيكتيون_H2_FLAG_كاباسيتي": "httpunk.h2.connection.H2_FLAG_CAPACITY",
    "هتبونك_ه_2_كونيكتيون_H2_بريفاك": "httpunk.h2.connection.H2_PREFACE",
    "هتبونك_ه_2_كونيكتيون_H2_هيديرس_HEAD": "httpunk.h2.connection.H2_HEADERS_HEAD",
    "هتبونك_ه_2_كونيكتيون_H2_هيديرس_تريليرس": "httpunk.h2.connection.H2_HEADERS_TRAILERS",
    "هتبونك_ه_2_كونيكتيون_H2_هيديرس_وبينيد": "httpunk.h2.connection.H2_HEADERS_OPENED",
    "هتبونك_ه_2_كونيكتيون_بريفاك": "httpunk.h2.connection.PREFACE",
    "هتبونك_وتيل_اوتو_TYPE_تشيكينج": "httpunk.util.auto.TYPE_CHECKING",
    "هتبونك_وتيل_اوتو_بريفاك": "httpunk.util.auto.PREFACE",
    "هتبونك_وتيل_كلينت_TYPE_تشيكينج": "httpunk.util.client.TYPE_CHECKING",
}

IMPORT_MODULES = ['httpunk', 'httpunk.asyncio', 'httpunk.exceptions', 'httpunk.h1.client', 'httpunk.h1.connection', 'httpunk.h1.server', 'httpunk.h1.share', 'httpunk.h2.client', 'httpunk.h2.connection', 'httpunk.h2.server', 'httpunk.h2.share', 'httpunk.h2.stream', 'httpunk.types', 'httpunk.util.auto', 'httpunk.util.client', 'httpunk.util.graceful', 'httpunk.util.pool']
IMPORT_CHECK = r"(?<![\w.])(?:httpunk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HTTPUNK_HELP = [
    "# httpunk - مكتبة httpunk للغة APL",
]

_HTTPUNK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _httpunk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HTTPUNK_CONSTS:
        return HTTPUNK_CONSTS[word]
    if word in HTTPUNK_FUNCS:
        return HTTPUNK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HTTPUNK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HTTPUNK_TOKEN.sub(_httpunk_replace, text)
