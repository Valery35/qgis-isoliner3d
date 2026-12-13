# Публикация выпусков Isoliner3D

Журнал публикаций модуля QGIS Isoliner3D. Заведён 12 ноября 2026 года,
до этого записей о модуле не вели нигде.

## Правила

Общие правила и группы площадок - в разделе «Правила» журнала
`C:\Dev\planetx-lite\doc\PUBLISH.md` и в навыке `publish-release`.
Здесь только то, что касается этого модуля.

- Площадки группы «Всегда»: выпуск GitHub, каталог QGIS, Dropbox,
  Telegram @qgis_isolines. Сайт и соцсети (ВК, Mastodon, X, LinkedIn,
  Facebook) - когда в выпуске есть что показать. Выпуск из одного
  исправления туда не идёт.
- Площадки группы «Иногда» (OSGeo Discourse, форум OSM, linux.org.ru,
  Reddit) - только по слову автора.
- Тег выпуска без буквы `v`, просто номер: `1.4.14`.
- Выпуск GitHub называется `Isoliner3D <номер>`, к нему прикрепляется
  рабочий `isoliner3d.zip`. Внизу заметок строка установки из ZIP.
- В каталог идёт выгрузочный `isoliner3d_upload.zip`, без
  `isoliner3d/tests`. После загрузки каталог проверяет архив сам
  и присылает итог автору письмом.
- Пост в Telegram приходит сам, ботом по выпуску GitHub. Помощник
  только проверяет его на `t.me/s/qgis_isolines`.
- В Dropbox `ИИ\Isoliner3D` лежат три архива последнего выпуска:
  рабочий, выгрузочный и дельта. Прежние переносятся
  в `arhiv\старые_сборки_<номер>`.

## Площадки

| Площадка | Учётная запись | Как публиковать |
|---|---|---|
| GitHub, выпуск | Valery35 | `releases/new?tag=<номер>`, архив во второй `input[type=file]`, проверка через `api.github.com/repos/Valery35/qgis-isoliner3d/releases/tags/<номер>` |
| Каталог QGIS | Valery35 | `plugins.qgis.org/plugins/isoliner3d/version/add/`, архив в «Plugin Package», первые шесть флажков подтверждения, Save. Готовность - страница `/plugins/isoliner3d/version/<номер>/` отвечает 200 |
| Telegram @qgis_isolines | бот | Пост по выпуску GitHub |
| Dropbox | - | `C:\Users\ValH\Dropbox\ИИ\Isoliner3D` |

## Журнал

### 1.5.7 - 13 ноября 2026 года

Выпуск из одного исправления: концы кольца сравниваются точно,
а не с относительным допуском. В метрах проекции 2.26 строил неверное
тело, 2.25 смещал центр полигона. Нашла сессия RustGIS. Сайт
и соцсети не публикуются, выпуск из одного исправления. Сборку
прервала остановка всех сессий в 17:50, после 19:00 выпуск доведён
по слову автора «Выпускай» и его просьбе продолжить.

| Площадка | Запись |
|---|---|
| GitHub | https://github.com/Valery35/qgis-isoliner3d/releases/tag/1.5.7 |
| Каталог QGIS | https://plugins.qgis.org/plugins/isoliner3d/version/1.5.7/ (флажки и Save поставил помощник по слову автора «Ставь дальше сам и сохраняй», идёт проверка) |
| Dropbox | `ИИ\Isoliner3D`, три архива, 1.5.6 в `arhiv\старые_сборки_1.5.6` |
| Telegram, сайт и соцсети | отложены, автор: «Выложишь потом» |

### 1.5.6 - 13 ноября 2026 года

Поправочный выпуск: система координат сцены в окне параметров,
справка 2.17 и 2.18 полнее, страницы инструментов общие с RustGIS,
глава «Isoliner3D в RustGIS» в руководстве. По слову автора без
соцсетей: «Выпускай 1.5.6 без соцсетей».

| Площадка | Запись |
|---|---|
| GitHub | https://github.com/Valery35/qgis-isoliner3d/releases/tag/1.5.6 |
| Каталог QGIS | https://plugins.qgis.org/plugins/isoliner3d/version/1.5.6/ (загрузила основная сессия 13.11, сначала каталог отвечал 502, идёт проверка) |
| Dropbox | `ИИ\Isoliner3D`, три архива, 1.5.5 в `arhiv\старые_сборки_1.5.5` |
| Telegram, ВК, Mastodon, X, LinkedIn, Facebook | пропущены по слову автора |
| Сайт informpp.ru | лента и лендинг 1.5.6, обновила основная сессия |

### 1.5.5 - 13 ноября 2026 года

Три инструмента по идеям QGIS 3D Studio: 2.25 3D-плотность,
1.09 Отчёт по горизонтам, 2.26 Тела по контуру со сводом.
Руководство PDF дописано. Тексты постов - `site/posts_1.5.5_social.md`.

| Площадка | Запись |
|---|---|
| GitHub | https://github.com/Valery35/qgis-isoliner3d/releases/tag/1.5.5 |
| Каталог QGIS | https://plugins.qgis.org/plugins/isoliner3d/version/1.5.5/ (загрузила основная сессия 13.11 по разрешению автора, идёт проверка) |
| Telegram | бот поста не выложил (как и для 1.5.4), пост выкладывает автор сам |
| Dropbox | `ИИ\Isoliner3D`, три архива, 1.5.4 в `arhiv\старые_сборки_1.5.4` |
| ВК | https://vk.ru/wall-241229428_72 (запись на стене) |
| Mastodon | https://en.osm.town/@Vaery35/117608677075122552 |
| X | https://x.com/Valery35/status/2121189754720924132 |
| LinkedIn | https://www.linkedin.com/feed/update/urn:li:activity:7526956481460645888/ |
| Facebook | https://www.facebook.com/valery35/posts/pfbid0dHhCevsga3GuWHMc39pAFgotTsiVZCn3rVrsZpDh2HBvWBst7PGiZH8dSE9V3dUal |
| Сайт informpp.ru | страницу обновляет основная сессия |

### 1.5.4 - 13 ноября 2026 года

Кнопка (i) и окно **О программе**, общее с Isoliner Scene, значки
плашки под плотность экрана, руководство PDF дописано. По слову
автора выпуск только на три площадки: «GitHub, каталог QGIS, Dropbox.
Только сюда.» Соцсети и Telegram-пост пропущены, тексты лежат
черновиком в `site/posts_1.5.4_social.md`.

| Площадка | Запись |
|---|---|
| GitHub | https://github.com/Valery35/qgis-isoliner3d/releases/tag/1.5.4 |
| Каталог QGIS | https://plugins.qgis.org/plugins/isoliner3d/version/1.5.4/ (загрузила основная сессия 13.11 по слову автора) |
| Dropbox | `ИИ\Isoliner3D`, три архива, 1.5.3 в `arhiv\старые_сборки_1.5.3` |
| Telegram, ВК, Mastodon, X, LinkedIn, Facebook | пропущены по слову автора |
| Сайт informpp.ru | страницу обновляет основная сессия |

### 1.5.3 - 13 ноября 2026 года

Тени и Солнце (вкладка **Освещение**), исправление выгрузки
поверхностей (с 1.5.0 рельеф уезжал от тел), плашка общая
с Isoliner Scene. Тексты постов - `site/posts_1.5.3_social.md`.

| Площадка | Запись |
|---|---|
| GitHub | https://github.com/Valery35/qgis-isoliner3d/releases/tag/1.5.3 |
| Каталог QGIS | архив прикреплён к форме, флажки согласия и Save ставит автор |
| Telegram | https://t.me/qgis_isolines/213 |
| Dropbox | `ИИ\Isoliner3D`, три архива, 1.5.2 в `arhiv\старые_сборки_1.5.2` |
| ВК | https://vk.ru/wall-241229428_71 (запись на стене) |
| Mastodon | https://en.osm.town/@Vaery35/117608204159773971 |
| X | https://x.com/Valery35/status/2121159483560997100 |
| LinkedIn | https://www.linkedin.com/feed/update/urn:li:activity:7526925919341645824/ |
| Facebook | https://www.facebook.com/valery35/posts/pfbid0sTwGMadkReoH27hchB5ZndC6q8G5NN4wazw3GCM4X1hdz57PYTgBYzoCLzcpBHK2l |
| OSGeo, linux.org.ru, форум OSM | не публикуются в этом выпуске |
| Сайт informpp.ru | страницу обновляет основная сессия |

### 1.5.2 - 13 ноября 2026 года

Окно **Параметры сцены** на одну кнопку, общий список полей
с Isoliner Scene. Тексты постов - `site/posts_1.5.2_social.md`.

| Площадка | Запись |
|---|---|
| GitHub | https://github.com/Valery35/qgis-isoliner3d/releases/tag/1.5.2 |
| Каталог QGIS | https://plugins.qgis.org/plugins/isoliner3d/version/1.5.2/ (сохранена автором) |
| Telegram | https://t.me/qgis_isolines/211 |
| Dropbox | `ИИ\Isoliner3D`, три архива, 1.5.1 в `arhiv\старые_сборки_1.5.1` |
| ВК | https://vk.ru/wall-241229428_69 (запись на стене) |
| Mastodon | https://en.osm.town/@Vaery35/117607952099604449 |
| X | https://x.com/Valery35/status/2121143381766139985 |
| LinkedIn | https://www.linkedin.com/feed/update/urn:li:activity:7526909850488995840/ |
| Facebook | https://www.facebook.com/valery35/posts/pfbid02CfSesDYwvDNie96cugNXA7MTesK4qse1QDWQWkwmm7yU4TzTQmBf9eKa7UQmJ47ml |
| OSGeo, linux.org.ru, форум OSM | не публикуются в этом выпуске |
| Сайт informpp.ru | страницу обновляет основная сессия |

### 1.5.1 - 13 ноября 2026 года

Кнопка **Открыть в Isoliner Scene**. Тексты постов -
`site/posts_1.5.1_social.md`. Посты в соцсетях вышли после выпуска
Isoliner Scene 0.2.0: в 0.1.0 нет перечитывания пакета.

| Площадка | Запись |
|---|---|
| GitHub | https://github.com/Valery35/qgis-isoliner3d/releases/tag/1.5.1 |
| Каталог QGIS | https://plugins.qgis.org/plugins/isoliner3d/version/1.5.1/ (сохранена автором) |
| Telegram | https://t.me/qgis_isolines/210 |
| Dropbox | `ИИ\Isoliner3D`, три архива, 1.5.0 в `arhiv\старые_сборки_1.5.0` |
| ВК | https://vk.ru/wall-241229428_68 (запись на стене) |
| Mastodon | https://en.osm.town/@Vaery35/117607754675085301 |
| X | https://x.com/Valery35/status/2121130761717981473 |
| LinkedIn | https://www.linkedin.com/feed/update/urn:li:activity:7526897373273403392/ |
| Facebook | https://www.facebook.com/valery35/posts/pfbid0as2mbtmxpz8szGBnHVTwjvGrqzpvsc4qe4oT4TujML73H3d11jaKA4qbDZ5PshE5l |
| OSGeo, linux.org.ru, форум OSM | не публикуются в этом выпуске |
| Сайт informpp.ru | страницу обновляет основная сессия |

### 1.5.0 - 12 ноября 2026 года

Обрезка с крышками во всех режимах, длинные грани, пакет сцены
.i3dscene с точками и линиями, восемь инструментов объектами.
Тексты постов - `site/posts_1.5.0_social.md`.

| Площадка | Запись |
|---|---|
| GitHub | https://github.com/Valery35/qgis-isoliner3d/releases/tag/1.5.0 |
| Каталог QGIS | архив прикреплён к форме, флажки согласия и Save ставит автор |
| Telegram | https://t.me/qgis_isolines/209 |
| Dropbox | `ИИ\Isoliner3D`, три архива, 1.4.14 в `arhiv\старые_сборки_1.4.14` |
| ВК | https://vk.ru/wall-241229428_67 (запись на стене, без статьи) |
| Mastodon | https://en.osm.town/@Vaery35/117605004632525490 |
| X | https://x.com/Valery35/status/2120954749331608026 |
| LinkedIn | https://www.linkedin.com/feed/update/urn:li:activity:7526721033442238465/ |
| Facebook | https://www.facebook.com/valery35/posts/pfbid02gFomceA8Zx4gE1rEqgJYHAsFnuaJEVBLp9kXBdtZ8vqRKnsgUZPpgd2G6WXNtG8Tl |
| linux.org.ru | https://www.linux.org.ru/news/opensource/18420037 (ждёт модератора) |
| OSGeo Discourse | не опубликовано, в Chrome нет входа на discourse.osgeo.org |
| Форум OSM | не публиковалось, в выпуске нет ничего про данные OSM |
| Reddit | текст в файле постов, публикует автор |
| Сайт informpp.ru | не публиковалось, у модуля нет страницы на сайте |

### 1.4.14 - 12 ноября 2026 года

Выпуск из одного исправления: импорт сцен из другого проекта QGIS
без сущностей XML (замечания B405 и B314 сканера каталога).

| Площадка | Запись |
|---|---|
| GitHub | https://github.com/Valery35/qgis-isoliner3d/releases/tag/1.4.14 |
| Каталог QGIS | https://plugins.qgis.org/plugins/isoliner3d/version/1.4.14/ (сохранена, идёт проверка каталога) |
| Telegram | https://t.me/qgis_isolines/207 |
| Dropbox | `ИИ\Isoliner3D`, три архива |
| Сайт и соцсети | не публиковались, выпуск из одного исправления |

### 1.4.13 - 11 ноября 2026 года

Видео из окна сцены, инструменты 2.23 и 2.24. Записи собраны задним
числом 12 ноября по самим площадкам.

| Площадка | Запись |
|---|---|
| GitHub | https://github.com/Valery35/qgis-isoliner3d/releases/tag/1.4.13 |
| Каталог QGIS | https://plugins.qgis.org/plugins/isoliner3d/version/1.4.13/ (Approved) |
| Telegram | пост «Isoliner3D 1.4.13» в @qgis_isolines |
| Dropbox | сборки в `arhiv\старые_сборки_1.4.13` |
| Сайт и соцсети | сведений нет |

### Общий выпуск руководств, 13 декабря 2026 года

[Выпуск на GitHub](https://github.com/Valery35/Valery35/releases/tag/manuals-2026-12-13) · [Комплект PDF и HTML](https://github.com/Valery35/Valery35/releases/download/manuals-2026-12-13/InformPP-GIS-Manuals-2026-12-13.zip)

13 вариантов программ, 13 русских и 12 английских руководств. К существующим выпускам добавлены PDF. Файлы программ и номера версий сохранены.

[VK](https://vk.ru/wall-241229428_92) · [Mastodon](https://en.osm.town/@Vaery35/117776469438005681) · [X](https://x.com/Valery35/status/2131928284867052014) · [Facebook](https://www.facebook.com/valery35/posts/pfbid036N3NWN7a7KupTTgXxPSyTRpkXcHL1h4Q2GKUAxy8srP2hiEe1WcFYWXzcY7sCPsjl) · [Telegram](https://t.me/qgis_isolines/272) · [LinkedIn](https://www.linkedin.com/feed/update/urn:li:activity:7537693988284461057/)

Telegram @rustgis не принял анонс. Бот не входит в канал.

- Isoliner3D 1.7.0 · [PDF RU](https://github.com/Valery35/qgis-isoliner3d/releases/download/1.7.0/Isoliner3D.pdf) · [PDF EN](https://github.com/Valery35/qgis-isoliner3d/releases/download/1.7.0/Isoliner3D_en.pdf)
