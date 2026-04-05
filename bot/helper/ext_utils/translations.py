"""
Translation system for Mirror-Leech-Telegram-Bot
Supports multiple languages with easy extension
"""

from ...core.telegram_manager import TgClient
from . import help_messages as hm_en

# Default language
DEFAULT_LANG = 'en'

# Available languages
AVAILABLE_LANGUAGES = {
    'en': 'English',
    'ar': 'العربية'
}

# Arabic translations
ARABIC_TRANSLATIONS = {
    # Help command strings
    'help_string': """
ملاحظة: جرب كل أمر بدون أي وسيط لرؤية المزيد من التفاصيل.
/{MirrorCommand}: بدء الرفع إلى السحابة.
/{QbMirrorCommand}: بدء الرفع إلى السحابة باستخدام qBittorrent.
/{JdMirrorCommand}: بدء الرفع إلى السحابة باستخدام JDownloader.
/{NzbMirrorCommand}: بدء الرفع إلى السحابة باستخدام Sabnzbd.
/{YtdlCommand}: رفع رابط مدعوم من yt-dlp.
/{LeechCommand}: بدء التحميل إلى Telegram.
/{QbLeechCommand}: بدء التحميل باستخدام qBittorrent.
/{JdLeechCommand}: بدء التحميل باستخدام JDownloader.
/{NzbLeechCommand}: بدء التحميل باستخدام Sabnzbd.
/{YtdlLeechCommand}: تحميل رابط مدعوم من yt-dlp.
/{CloneCommand} [drive_url]: نسخ ملف/مجلد إلى Google Drive.
/{CountCommand} [drive_url]: عد الملفات/المجلدات في Google Drive.
/{DeleteCommand} [drive_url]: حذف ملف/مجلد من Google Drive (للمالك والمساعد فقط).
/{UserSetCommand} [query]: إعدادات المستخدمين.
/{BotSetCommand} [query]: إعدادات البوت.
/{SelectCommand}: تحديد الملفات من التورنت أو nzb بواسطة gid أو بالرد.
/{CancelTaskCommand} [gid]: إلغاء المهمة بواسطة gid أو بالرد.
/{ForceStartCommand} [gid]: فرض بدء المهمة بواسطة gid أو بالرد.
/{CancelAllCommand} [query]: إلغاء جميع المهام [الحالة].
/{ListCommand} [query]: البحث في Google Drive(s).
/{SearchCommand} [query]: البحث عن التورنت باستخدام API.
/{StatusCommand}: عرض حالة جميع التنزيلات.
/{StatsCommand}: عرض إحصائيات الجهاز الذي يستضيف البوت.
/{PingCommand}: التحقق من وقت الاستجابة للبوت (للمالك والمساعد فقط).
/{AuthorizeCommand}: تخويل محادثة أو مستخدم لاستخدام البوت (للمالك والمساعد فقط).
/{UnAuthorizeCommand}: إلغاء تخويل محادثة أو مستخدم لاستخدام البوت (للمالك والمساعد فقط).
/{UsersCommand}: عرض إعدادات المستخدمين (للمالك والمساعد فقط).
/{AddSudoCommand}: إضافة مستخدم مساعد (للمالك فقط).
/{RmSudoCommand}: إزالة المستخدمين المساعدين (للمالك فقط).
/{RestartCommand}: إعادة تشغيل وتحديث البوت (للمالك والمساعد فقط).
/{LogCommand}: الحصول على ملف سجل البوت. مفيد للحصول على تقارير الأعطال (للمالك والمساعد فقط).
/{ShellCommand}: تشغيل أوامر shell (للمالك فقط).
/{AExecCommand}: تنفيذ دوال غير متزامنة async (للمالك فقط).
/{ExecCommand}: تنفيذ دوال متزامنة sync (للمالك فقط).
/{ClearLocalsCommand}: مسح متغيرات {AExecCommand} أو {ExecCommand} المحلية (للمالك فقط).
/{RssCommand}: قائمة RSS.
""",

    # Mirror help messages
    'mirror_main': """<b>أرسل الرابط مع سطر الأمر أو </b>

/الأمر link

<b>بالرد على الرابط/الملف:</b>

/الأمر -n اسم جديد -e -up وجهة الرفع

<b>ملاحظة:</b>
1. الأوامر التي تبدأ بـ <b>qb</b> هي للتورنت فقط.""",

    'yt_main': """<b>أرسل الرابط مع سطر الأمر:</b>

/الأمر link
<b>بالرد على الرابط:</b>
/الأمر -n اسم جديد -z كلمة مرور -opt x:y|x1:y1

تحقق هنا من جميع <a href='https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md'>المواقع المدعومة</a>
تحقق من جميع خيارات yt-dlp api من هذا <a href='https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/YoutubeDL.py#L212'>الملف</a> أو استخدم هذه <a href='https://t.me/mltb_official_channel/177'>السكربت</a> لتحويل وسائط cli إلى خيارات api.""",

    'clone_main': """أرسل رابط Gdrive|Gdot|Filepress|Filebee|Appdrive|Gdflix أو مسار rclone مع الأمر أو بالرد على الرابط/rc_path بالأمر.
استخدم -sync لاستخدام طريقة المزامنة في rclone. مثال: /الأمر rcl/rclone_path -up rcl/rclone_path/rc -sync""",

    'new_name': """<b>اسم جديد</b>: -n

/الأمر link -n اسم جديد
ملاحظة: لا يعمل مع التورنت""",

    'multi_link': """<b>روابط متعددة بالرد على أول رابط/ملف فقط</b>: -i

/الأمر -i 10(عدد الروابط/الملفات)""",

    'same_dir': """<b>نقل الملف(ات)/المجلد(ات) إلى مجلد جديد</b>: -m

يمكنك استخدام هذه الوسيطة أيضًا لنقل محتويات روابط/تورنت متعددة إلى نفس المجلد، لذا سيتم رفع جميع الروابط معًا كمهمة واحدة

/الأمر link -m مجلد جديد (رابط واحد فقط داخل المجلد الجديد)
/الأمر -i 10(عدد الروابط/الملفات) -m اسم المجلد (جميع محتويات الروابط في مجلد واحد)
/الأمر -b -m اسم المجلد (الرد على دفعة من الرسالة/الملف(كل رابط في سطر جديد))

أثناء استخدام الدفعة يمكنك أيضًا استخدام هذه الوسيطة باسم مجلد مختلف مع الروابط في رسالة المجموعة أو ملف المجموعة
مثال:
link1 -m folder1
link2 -m folder1
link3 -m folder2
link4 -m folder2
link5 -m folder3
link6
لذا سيتم رفع محتوى link1 و link2 من نفس المجلد وهو folder1
سيتم رفع محتوى link3 و link4 من نفس المجلد أيضًا وهو folder2
سيتم رفع link5 وحده داخل مجلد جديد باسم folder3
سيتم رفع link6 بشكل طبيعي وحده
""",

    'thumb': """<b>صورة مصغرة للمهمة الحالية</b>: -t

/الأمر link -t رابط رسالة تيليجرام (وثيقة أو صورة) أو none (ملف بدون صورة مصغرة)""",

    'split_size': """<b>حجم التقسيم للمهمة الحالية</b>: -sp

/الأمر link -sp (500mb أو 2gb أو 4000000000)
ملاحظة: يتم دعم mb و gb فقط أو اكتب بالبايت بدون وحدة!""",

    'upload': """<b>وجهة الرفع</b>: -up

/الأمر link -up rcl/gdl (rcl: لتحديد تكوين rclone، remote & path | gdl: لتحديد token.pickle، معرف gdrive) باستخدام الأزرار
يمكنك إضافة مسار الرفع مباشرة: -up remote:dir/subdir أو -up Gdrive_id أو -up id/username (telegram) أو -up id/username|topic_id (telegram)
إذا كان DEFAULT_UPLOAD هو `rc` فيمكنك تمرير up: `gd` للرفع باستخدام أدوات gdrive إلى GDRIVE_ID.
إذا كان DEFAULT_UPLOAD هو `gd` فيمكنك تمرير up: `rc` للرفع إلى RCLONE_PATH.

إذا كنت تريد إضافة مسار أو gdrive يدويًا من config/token الخاص بك (مرفوع من USETTING) أضف mrcc: لـ rclone و mtp: قبل المسار/gdrive_id بدون مسافة.
/الأمر link -up mrcc:main:dump أو -up mtp:gdrive_id <strong>أو يمكنك ببساطة تعديل الرفع باستخدام token/config المالك/المستخدم من usetting دون إضافة mtp: أو mrcc: قبل مسار الرفع/المعرف</strong>

لإضافة وجهة leech:
-up id/@username/pm
-up b:id/@username/pm (b: يعني leech بواسطة البوت) (معرف أو اسم مستخدم المحادثة أو اكتب pm يعني رسالة خاصة سيرسل البوت الملفات في خاصة إليك)
متى يجب استخدام b:(leech بواسطة البوت)؟ عندما تكون الإعدادات الافتراضية هي leech بواسطة المستخدم وتريد leech بواسطة البوت لمهمة محددة.
-up u:id/@username(u: يعني leech بواسطة المستخدم) هذا في حالة إضافة OWNER لـ USER_STRING_SESSION.
-up h:id/@username(hybrid leech) h: لرفع الملفات بواسطة البوت والمستخدم بناءً على حجم الملف.
-up id/@username|topic_id(leech في محادثة وموضوع محددين) أضف | بدون مسافة واكتب معرف الموضوع بعد معرف المحادثة أو اسم المستخدم.

في حالة رغبتك في تحديد ما إذا كنت تستخدم token.pickle أو حسابات الخدمة يمكنك إضافة tp:gdrive_id (باستخدام token.pickle) أو sa:gdrive_id (باستخدام حسابات الخدمة) أو mtp:gdrive_id (باستخدام token.pickle المرفوع من usetting).
DEFAULT_UPLOAD لا يؤثر على أوامر leech.
""",

    'user_download': """<b>تنزيل المستخدم</b>: link

/الأمر tp:link للتنزيل باستخدام token.pickle الخاص بالمالك في حالة تمكين حساب الخدمة.
/الأمر sa:link للتنزيل باستخدام حساب الخدمة في حالة تعطيل حساب الخدمة.
/الأمر tp:gdrive_id للتنزيل باستخدام token.pickle و file_id في حالة تمكين حساب الخدمة.
/الأمر sa:gdrive_id للتنزيل باستخدام حساب الخدمة و file_id في حالة تعطيل حساب الخدمة.
/الأمر mtp:gdrive_id أو mtp:link للتنزيل باستخدام token.pickle الخاص بالمستخدم المرفوع من usetting
/الأمر mrcc:remote:path للتنزيل باستخدام تكوين rclone الخاص بالمستخدم المرفوع من usetting
يمكنك ببساطة تعديل الرفع باستخدام token/config المالك/المستخدم من usetting دون إضافة mtp: أو mrcc: قبل المسار/المعرف""",

    'rcf': """<b>أعلام Rclone</b>: -rcf

/الأمر link|path|rcl -up path|rcl -rcf --buffer-size:8M|--drive-starred-only|key|key:value
هذا سيتجاوز جميع الأعلام الأخرى باستثناء --exclude
تحقق هنا من جميع <a href='https://rclone.org/flags/'>أعلام Rclone</a>.""",

    'bulk': """<b>تنزيل دفعة</b>: -b

يمكن استخدام الدفعة فقط بالرد على رسالة نصية أو ملف نصي يحتوي على روابط مفصولة بسطر جديد.
مثال:
link1 -n اسم جديد -up remote1:path1 -rcf |key:value|key:value
link2 -z -n اسم جديد -up remote2:path2
link3 -e -n اسم جديد -up remote2:path2
ارد على هذا المثال بهذا الأمر -> /الأمر -b(bulk)

ملاحظة: أي وسيط مع الأمر سيتم تعيينه لجميع الروابط
/الأمر -b -up remote: -z -m اسم المجلد (جميع محتويات الروابط في مجلد مضغوط واحد مرفوع إلى وجهة واحدة)
لذا لا يمكنك تعيين وجهات رفع مختلفة مع الرابط في حالة إضافة -m مع الأمر
يمكنك تعيين بداية ونهاية الروابط من الدفعة مثل seed، مع -b start:end أو end فقط بواسطة -b :end أو start فقط بواسطة -b start.
البداية الافتراضية من الصفر(أول رابط) إلى ما لا نهاية.""",

    'rlone_dl': """<b>تنزيل Rclone</b>:

عامل مسارات rclone تمامًا مثل الروابط
/الأمر main:dump/ubuntu.iso أو rcl(لتحديد config، remote و path)
يمكن للمستخدمين إضافة rclone الخاص بهم من إعدادات المستخدم
إذا كنت تريد إضافة مسار يدويًا من config الخاص بك أضف mrcc: قبل المسار بدون مسافة
/الأمر mrcc:main:dump/ubuntu.iso
يمكنك ببساطة التعديل باستخدام config المالك/المستخدم من usetting دون إضافة mrcc: قبل المسار""",

    'extract_zip': """<b>استخراج/ضغط</b>: -e -z

/الأمر link -e كلمة مرور (استخراج محمي بكلمة مرور)
/الأمر link -z كلمة مرور (ضغط محمي بكلمة مرور)
/الأمر link -z كلمة مرور -e (استخراج وضغط محمي بكلمة مرور)
ملاحظة: عند إضافة استخراج وضغط مع الأمر سيتم الاستخراج أولاً ثم الضغط، لذا قم بالاستخراج دائمًا أولاً""",

    'join': """<b>دمج الملفات المقسمة</b>: -j

هذا الخيار سيعمل فقط قبل الاستخراج والضغط، لذا في الغالب سيتم استخدامه مع الوسيطة -m (samedir)
بالرد:
/الأمر -i 3 -j -m اسم المجلد
/الأمر -b -j -m اسم المجلد
إذا كان لديك رابط(مجلد) به ملفات مقسمة:
/الأمر link -j""",

    'tg_links': """<b>روابط TG</b>:

عامل الروابط مثل أي رابط مباشر
بعض الروابط تحتاج وصول مستخدم لذا يجب إضافة USER_SESSION_STRING لها.
ثلاثة أنواع من الروابط:
عام: https://t.me/channel_name/message_id
خاص: tg://openmessage?user_id=xxxxxx&message_id=xxxxx
سوبر: https://t.me/c/channel_id/message_id
نطاق: https://t.me/channel_name/first_message_id-last_message_id
مثال النطاق: tg://openmessage?user_id=xxxxxx&message_id=555-560 أو https://t.me/channel_name/100-150
ملاحظة: رابط النطاق سيعمل فقط بالرد عليه بالأمر""",

    'sample_video': """<b>فيديو عينة</b>: -sv

إنشاء فيديو عينة لفيديو واحد أو مجلد من الفيديوهات.
/الأمر -sv (سيأخذ القيم الافتراضية وهي 60 ثانية مدة العينة و 4 ثوانٍ مدة الجزء).
يمكنك التحكم في هذه القيم. مثال: /الأمر -sv 70:5(مدة_العينة:مدة_الجزء) أو /الأمر -sv :5 أو /الأمر -sv 70.""",

    'screenshot': """<b>لقطات شاشة</b>: -ss

إنشاء لقطات شاشة لفيديو واحد أو مجلد من الفيديوهات.
/الأمر -ss (سيأخذ القيمة الافتراضية وهي 10 صور).
يمكنك التحكم في هذه القيمة. مثال: /الأمر -ss 6.""",

    'seed': """<b>بذر BitTorrent</b>: -d

/الأمر link -d ratio:seed_time أو بالرد على الملف/الرابط
لتحديد ratio و seed_time أضف -d ratio:time.
مثال: -d 0.7:10 (ratio و time) أو -d 0.7 (ratio فقط) أو -d :10 (time فقط) حيث الوقت بالدقائق""",

    'zip_arg': """<b>ضغط</b>: -z كلمة مرور

/الأمر link -z (ضغط)
/الأمر link -z كلمة مرور (ضغط محمي بكلمة مرور)""",

    'qual': """<b>أزرار الجودة</b>: -s

في حالة إضافة الجودة الافتراضية من خيارات yt-dlp باستخدام خيار format وتحتاج إلى تحديد الجودة لرابط معين أو روابط مع ميزة الروابط المتعددة.
/الأمر link -s""",

    'yt_opt': """<b>خيارات</b>: -opt

/الأمر link -opt {"format": "bv*+mergeall[vcodec=none]", "nocheckcertificate": True, "playliststart": 10, "fragment_retries": float("inf"), "matchtitle": "S13", "writesubtitles": True, "live_from_start": True, "postprocessor_args": {"ffmpeg": ["-threads", "4"]}, "wait_for_video": (5, 100), "download_ranges": [{"start_time": 0, "end_time": 10}]}

تحقق من جميع خيارات yt-dlp api من هذا <a href='https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/YoutubeDL.py#L184'>الملف</a> أو استخدم هذه <a href='https://t.me/mltb_official_channel/177'>السكربت</a> لتحويل وسائط cli إلى خيارات api.""",

    'convert_media': """<b>تحويل الوسائط</b>: -ca -cv
/الأمر link -ca mp3 -cv mp4 (تحويل جميع الأصوات إلى mp3 وجميع الفيديوهات إلى mp4)
/الأمر link -ca mp3 (تحويل جميع الأصوات إلى mp3)
/الأمر link -cv mp4 (تحويل جميع الفيديوهات إلى mp4)
/الأمر link -ca mp3 + flac ogg (تحويل أصوات flac و ogg فقط إلى mp3)
/الأمر link -cv mkv - webm flv (تحويل جميع الفيديوهات إلى mp4 باستثناء webm و flv)""",

    'force_start': """<b>بدء قسري</b>: -f -fd -fu
/الأمر link -f (تنزيل ورفع قسري)
/الأمر link -fd (تنزيل قسري فقط)
/الأمر link -fu (رفع مباشر بعد انتهاء التنزيل)""",

    'gdrive': """<b>Gdrive</b>: link
إذا كان DEFAULT_UPLOAD هو `rc` فيمكنك تمرير up: `gd` للرفع باستخدام أدوات gdrive إلى GDRIVE_ID.
/الأمر gdriveLink أو gdl أو gdriveId -up gdl أو gdriveId أو gd
/الأمر tp:gdriveLink أو tp:gdriveId -up tp:gdriveId أو gdl أو gd (لاستخدام token.pickle إذا تم تمكين حساب الخدمة)
/الأمر sa:gdriveLink أو sa:gdriveId -p sa:gdriveId أو gdl أو gd (لاستخدام حساب الخدمة إذا تم تعطيل حساب الخدمة)
/الأمر mtp:gdriveLink أو mtp:gdriveId -up mtp:gdriveId أو gdl أو gd(إذا أضفت معرف gdrive للرفع من usetting) (لاستخدام token.pickle الخاص بالمستخدم المرفوع بواسطة usetting)
يمكنك ببساطة التعديل باستخدام token المالك/المستخدم من usetting دون إضافة mtp: قبل المعرف""",

    'rclone_cl': """<b>Rclone</b>: path
إذا كان DEFAULT_UPLOAD هو `gd` فيمكنك تمرير up: `rc` للرفع إلى RCLONE_PATH.
/الأمر rcl/rclone_path -up rclone_path أو rc أو rcl -rcf flagkey:flagvalue|flagkey|flagkey:flagvalue
/الأمر rcl أو rclone_path -up rclone_path أو rc أو rcl
/الأمر mrcc:rclone_path -up rcl أو rc(إذا أضفت مسار rclone من usetting) (لاستخدام config المستخدم)
يمكنك ببساطة التعديل باستخدام config المالك/المستخدم من usetting دون إضافة mrcc: قبل المسار""",

    'name_sub': r"""<b>استبدال الاسم</b>: -ns
/الأمر link -ns script/code/s | mirror/leech | tea/ /s | clone | cpu/ | \\[mltb\\]/mltb | \\\\text\\\\/text/s
هذا سيؤثر على جميع الملفات. التنسيق: wordToReplace/wordToReplaceWith/sensitiveCase
استبدال الكلمات. يمكنك إضافة نمط بدلاً من النص العادي. مهلة: 60 ثانية
ملاحظة: يجب إضافة \\ قبل أي حرف، تلك هي الأحرف: \\^$.|?*+()[]{}-
1. script سيتم استبداله بـ code مع حالة حساسة
2. mirror سيتم استبداله بـ leech
4. tea سيتم استبداله بمسافة مع حالة حساسة
5. clone سيتم إزالته
6. cpu سيتم استبداله بمسافة
7. [mltb] سيتم استبداله بـ mltb
8. \\text\\ سيتم استبداله بـ text مع حالة حساسة
""",

    'transmission': """<b>نقل Tg</b>: -hl -ut -bt
/الأمر link -hl (leech بواسطة جلسة المستخدم والبوت بالنسبة للحجم) (Hybrid Leech)
/الأمر link -bt (leech بواسطة جلسة البوت)
/الأمر link -ut (leech بواسطة المستخدم)""",

    'thumbnail_layout': """تخطيط الصورة المصغرة: -tl
/الأمر link -tl 3x3 (عرضxارتفاع) 3 صور في صف و 3 صور في عمود""",

    'leech_as': """<b>Leech كـ</b>: -doc -med
/الأمر link -doc (Leech كوثيقة)
/الأمر link -med (Leech كوسائط)""",

    'ffmpeg_cmds': """<b>أوامر FFmpeg</b>: -ff
قائمة قوائم من أوامر ffmpeg. يمكنك تعيين أوامر ffmpeg متعددة لجميع الملفات قبل الرفع. لا تكتب ffmpeg في البداية، ابدأ مباشرة بالوسائط.
ملاحظات:
1. أضف <code>-del</code> إلى القائمة(القوائم) التي تريد من البوت حذف الملفات الأصلية بعد اكتمال تشغيل الأمر!
3. لتنفيذ إحدى القوائم المضافة مسبقًا في البوت مثل: ({"subtitle": ["-i mltb.mkv -c copy -c:s srt mltb.mkv"]})، يجب استخدام -ff subtitle (مفتاح القائمة)
أمثلة: ["-i mltb.mkv -c copy -c:s srt mltb.mkv", "-i mltb.video -c copy -c:s srt mltb", "-i mltb.m4a -c:a libmp3lame -q:a 2 mltb.mp3", "-i mltb.audio -c:a libmp3lame -q:a 2 mltb.mp3", "-i mltb -map 0:a -c copy mltb.mka -map 0:s -c copy mltb.srt", "-i mltb -i tg://openmessage?user_id=5272663208&message_id=322801 -filter_complex 'overlay=W-w-10:H-h-10' -c:a copy mltb"]
هنا سأشرح كيفية استخدام mltb.* وهو مرجع للملفات التي تريد العمل عليها.
1. الأمر الأول: الإدخال هو mltb.mkv لذا سيعمل هذا الأمر فقط على فيديوهات mkv والإخراج هو mltb.mkv أيضًا لذا جميع المخرجات هي mkv. -del سيحذف الوسائط الأصلية بعد اكتمال تشغيل الأمر.
2. الأمر الثاني: الإدخال هو mltb.video لذا سيعمل هذا الأمر على جميع الفيديوهات والإخراج هو mltb فقط لذا الامتداد هو نفسه ملفات الإدخال.
3. الأمر الثالث: الإدخال هو mltb.m4a لذا سيعمل هذا الأمر فقط على أصوات m4a والإخراج هو mltb.mp3 لذا امتداد الإخراج هو mp3.
4. الأمر الرابع: الإدخال هو mltb.audio لذا سيعمل هذا الأمر على جميع الأصوات والإخراج هو mltb.mp3 لذا امتداد الإخراج هو mp3.
5. الأمر الخامس: يمكنك إضافة رابط تيليجرام لإدخال صغير الحجم مثل صورة لتعيين علامة مائية""",

    # User settings text
    'user_settings_LEECH_SPLIT_SIZE': f"أرسل حجم تقسيم Leech بالبايت أو استخدم gb أو mb. مثال: 40000000 أو 2.5gb أو 1000mb. IS_PREMIUM_USER: {TgClient.IS_PREMIUM_USER}. مهلة: 60 ثانية",
    'user_settings_LEECH_DUMP_CHAT': """أرسل وجهة leech ID/USERNAME/PM.
* b:id/@username/pm (b: يعني leech بواسطة البوت) (معرف أو اسم مستخدم المحادثة أو اكتب pm يعني رسالة خاصة سيرسل البوت الملفات في خاصة إليك) متى يجب استخدام b:(leech بواسطة البوت)؟ عندما تكون الإعدادات الافتراضية هي leech بواسطة المستخدم وتريد leech بواسطة البوت لمهمة محددة.
* u:id/@username(u: يعني leech بواسطة المستخدم) هذا في حالة إضافة OWNER لـ USER_STRING_SESSION.
* h:id/@username(hybrid leech) h: لرفع الملفات بواسطة البوت والمستخدم بناءً على حجم الملف.
* id/@username|topic_id(leech في محادثة وموضوع محددين) أضف | بدون مسافة واكتب معرف الموضوع بعد معرف المحادثة أو اسم المستخدم. مهلة: 60 ثانية""",
    'user_settings_LEECH_FILENAME_PREFIX': r"أرسل بادئة اسم ملف Leech. يمكنك إضافة وسوم HTML. مثال: <code>@mychannel</code>. مهلة: 60 ثانية",
    'user_settings_THUMBNAIL_LAYOUT': "أرسل تخطيط الصورة المصغرة (عرضxارتفاع، 2x2، 3x3، 2x4، 4x4، ...). مثال: 3x3. مهلة: 60 ثانية",
    'user_settings_RCLONE_PATH': "أرسل مسار Rclone. إذا كنت تريد استخدام تكوين rclone الخاص بك قم بالتعديل باستخدام config المالك/المستخدم من usetting أو أضف mrcc: قبل مسار rclone. مثال mrcc:remote:folder. مهلة: 60 ثانية",
    'user_settings_RCLONE_FLAGS': "key:value|key|key|key:value . تحقق هنا من جميع <a href='https://rclone.org/flags/'>أعلام Rclone</a>\nمثال: --buffer-size:8M|--drive-starred-only",
    'user_settings_GDRIVE_ID': "أرسل معرف Gdrive. إذا كنت تريد استخدام token.pickle الخاص بك قم بالتعديل باستخدام token المالك/المستخدم من usetting أو أضف mtp: قبل المعرف. مثال: mtp:F435RGGRDXXXXXX . مهلة: 60 ثانية",
    'user_settings_INDEX_URL': "أرسل مؤشر URL. مهلة: 60 ثانية",
    'user_settings_UPLOAD_PATHS': "أرسل قاموس المفاتيح التي لها قيم مسارات. مثال: {'path 1': 'remote:rclonefolder', 'path 2': 'gdrive1 id', 'path 3': 'tg chat id', 'path 4': 'mrcc:remote:', 'path 5': b:@username} . مهلة: 60 ثانية",
    'user_settings_EXCLUDED_EXTENSIONS': "أرسل الامتدادات المستبعدة مفصولة بمسافة بدون نقطة في البداية. مهلة: 60 ثانية",
    'user_settings_INCLUDED_EXTENSIONS': "أرسل الامتدادات المدرجة مفصولة بمسافة بدون نقطة في البداية. مهلة: 60 ثانية",
    'user_settings_NAME_SUBSTITUTE': r"""استبدال الكلمات. يمكنك إضافة نمط بدلاً من النص العادي. مهلة: 60 ثانية
ملاحظة: يجب إضافة \\ قبل أي حرف، تلك هي الأحرف: \\^$.|?*+()[]{}-
مثال: script/code/s | mirror/leech | tea/ /s | clone | cpu/ | \\[mltb\\]/mltb | \\\\text\\\\/text/s
1. script سيتم استبداله بـ code مع حالة حساسة
2. mirror سيتم استبداله بـ leech
4. tea سيتم استبداله بمسافة مع حالة حساسة
5. clone سيتم إزالته
6. cpu سيتم استبداله بمسافة
7. [mltb] سيتم استبداله بـ mltb
8. \\text\\ سيتم استبداله بـ text مع حالة حساسة
""",
    'user_settings_YT_DLP_OPTIONS': """أرسل قاموس خيارات YT-DLP. مهلة: 60 ثانية
التنسيق: {key: value, key: value, key: value}.
مثال: {"format": "bv*+mergeall[vcodec=none]", "nocheckcertificate": True, "playliststart": 10, "fragment_retries": float("inf"), "matchtitle": "S13", "writesubtitles": True, "live_from_start": True, "postprocessor_args": {"ffmpeg": ["-threads", "4"]}, "wait_for_video": (5, 100), "download_ranges": [{"start_time": 0, "end_time": 10}]}
تحقق من جميع خيارات yt-dlp api من هذا <a href='https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/YoutubeDL.py#L184'>الملف</a> أو استخدم هذه <a href='https://t.me/mltb_official_channel/177'>السكربت</a> لتحويل وسائط cli إلى خيارات api.""",
    'user_settings_FFMPEG_CMDS': """قاموس قيم قوائم من أوامر ffmpeg. يمكنك تعيين أوامر ffmpeg متعددة لجميع الملفات قبل الرفع. لا تكتب ffmpeg في البداية، ابدأ مباشرة بالوسائط.
أمثلة: {"subtitle": ["-i mltb.mkv -c copy -c:s srt mltb.mkv", "-i mltb.video -c copy -c:s srt mltb"], "convert": ["-i mltb.m4a -c:a libmp3lame -q:a 2 mltb.mp3", "-i mltb.audio -c:a libmp3lame -q:a 2 mltb.mp3"], "extract": ["-i mltb -map 0:a -c copy mltb.mka -map 0:s -c copy mltb.srt"], "metadata": ["-i mltb.mkv -map 0 -map -0:v:1 -map -0:s -map 0:s:0 -map -0:v:m:attachment -c copy -metadata:s:v:0 title={title} -metadata:s:a:0 title={title} -metadata:s:a:1 title={title2} -metadata:s:a:2 title={title2} -c:s srt -metadata:s:s:0 title={title3} mltb -y -del"], "watermark": ["-i mltb -i tg://openmessage?user_id=5272663208&message_id=322801 -filter_complex 'overlay=W-w-10:H-h-10' -c:a copy mltb"]}
ملاحظات:
- أضف `-del` إلى القائمة التي تريد من البوت حذف الملفات الأصلية بعد اكتمال تشغيل الأمر!
- لتنفيذ إحدى تلك القوائم في البوت على سبيل المثال، يجب استخدام -ff subtitle (مفتاح القائمة) أو -ff convert (مفتاح القائمة)
هنا سأشرح كيفية استخدام mltb.* وهو مرجع للملفات التي تريد العمل عليها.
1. الأمر الأول: الإدخال هو mltb.mkv لذا سيعمل هذا الأمر فقط على فيديوهات mkv والإخراج هو mltb.mkv أيضًا لذا جميع المخرجات هي mkv. -del سيحذف الوسائط الأصلية بعد اكتمال تشغيل الأمر.
2. الأمر الثاني: الإدخال هو mltb.video لذا سيعمل هذا الأمر على جميع الفيديوهات والإخراج هو mltb فقط لذا الامتداد هو نفسه ملفات الإدخال.
3. الأمر الثالث: الإدخال هو mltb.m4a لذا سيعمل هذا الأمر فقط على أصوات m4a والإخراج هو mltb.mp3 لذا امتداد الإخراج هو mp3.
4. الأمر الرابع: الإدخال هو mltb.audio لذا سيعمل هذا الأمر على جميع الأصوات والإخراج هو mltb.mp3 لذا امتداد الإخراج هو mp3.
5. متغيرات FFmpeg في الأمر الأخير وهو metadata ({title}, {title2}، إلخ...)، يمكنك تحريرها في usetting
6. رابط تيليجرام لمدخلات صغيرة الحجم مثل صورة لتعيين علامة مائية.""",
    'user_settings_CLONE_DUMP_CHATS': "أرسل List/Int/Str Chat_id/username|thread_id. مثال: -100xxxx555|5 أو @dumpchat|8 أو @mltb_dump أو pm أو List مثل: [-100xxx885552|6, '@username', 65585541254, 'pm']",

    # RSS Help
    'rss_help': """
استخدم هذا التنسيق لإضافة عنوان url للتغذية:
Title1 link (مطلوب)
Title2 link -c cmd -inf xx -exf xx
Title3 link -c cmd -d ratio:time -z كلمة مرور

-c command -up mrcc:remote:path/subdir -rcf --buffer-size:8M|key|key:value
-inf لتصفية الكلمات المدرجة.
-exf لتصفية الكلمات المستبعدة.
-stv true أو false (تصفية حساسة)

مثال: Title https://www.rss-url.com -inf 1080 or 720 or 144p|mkv or mp4|hevc -exf flv or web|xxx
هذه التصفية ستعمل فقط إذا كانت هناك كلمة أو أكثر من الكلمات المحددة في عنوان الموضوع أو المحتوى.
-or سيتم اعتباره أو.
-and سيتم اعتباره و.

Example: Title https://www.rss-url.com -inf 1080 or 720 or 144p|mkv or mp4|hevc -exf flv or web|xxx
This filter will parse only if it finds one or more than one specified words in the title or content.
-or will be considered as or.
-and will be considered as and.
""",

    # Button labels
    'btn_back': "رجوع",
    'btn_close': "إغلاق",
    'yes': "نعم",
    'no': "لا",
}


def get_translation(key, lang='en', **kwargs):
    """
    Get translation for a key in the specified language
    
    Args:
        key: Translation key
        lang: Language code ('en' or 'ar')
        **kwargs: Format arguments for string formatting
    
    Returns:
        Translated string
    """
    if lang == 'ar':
        translation = ARABIC_TRANSLATIONS.get(key, '')
        if not translation:
            # Fallback to English if Arabic translation not found
            translation = key
    else:
        # For English, use the original help_messages
        # Map keys to help_messages attributes
        key_map = {
            'help_string': 'help_string',
            'mirror_main': 'mirror',
            'yt_main': 'yt',
            'clone_main': 'clone',
            'new_name': 'new_name',
            'multi_link': 'multi_link',
            'same_dir': 'same_dir',
            'thumb': 'thumb',
            'split_size': 'split_size',
            'upload': 'upload',
            'user_download': 'user_download',
            'rcf': 'rcf',
            'bulk': 'bulk',
            'rlone_dl': 'rlone_dl',
            'extract_zip': 'extract_zip',
            'join': 'join',
            'tg_links': 'tg_links',
            'sample_video': 'sample_video',
            'screenshot': 'screenshot',
            'seed': 'seed',
            'zip_arg': 'zip_arg',
            'qual': 'qual',
            'yt_opt': 'yt_opt',
            'convert_media': 'convert_media',
            'force_start': 'force_start',
            'gdrive': 'gdrive',
            'rclone_cl': 'rclone_cl',
            'name_sub': 'name_sub',
            'transmission': 'transmission',
            'thumbnail_layout': 'thumbnail_layout',
            'leech_as': 'leech_as',
            'ffmpeg_cmds': 'ffmpeg_cmds',
            'rss_help': 'RSS_HELP_MESSAGE',
        }
        
        attr_name = key_map.get(key, key)
        translation = getattr(hm_en, attr_name, key)
    
    # Format the string if kwargs provided
    if kwargs and isinstance(translation, str):
        try:
            translation = translation.format(**kwargs)
        except KeyError:
            pass
    
    return translation


def get_available_languages():
    """Get dictionary of available languages"""
    return AVAILABLE_LANGUAGES.copy()
