# -*- coding: utf-8 -*-
#
# Isoliner3D - 3D-просмотр поверхностей (QGIS).
# © 2026 ООО «Информ++» (www.informpp.ru).
# SPDX-License-Identifier: GPL-2.0-or-later
#
"""Двуязычие интерфейса (RU/EN).

Простой словарный слой: исходные строки в коде - русские, при английской
локали QGIS они подменяются на английские по таблице TRANSLATIONS. Если
перевода нет, возвращается исходная (русская) строка - плагин остаётся
рабочим. Модуль не импортирует QGIS на верхнем уровне, поэтому таблицу
переводов можно проверять обычным Python (см. tests).

Язык определяется по настройкам QGIS один раз, лениво, при первом вызове tr().
Для тестов и принудительного переключения есть set_language().
"""

_LANG = None  # 'ru' | 'en' (None = ещё не определён)


def set_language(lang):
    """Принудительно задать язык ('ru'/'en'/'en_US'/...). None - сбросить."""
    global _LANG
    if lang is None:
        _LANG = None
        return
    code = str(lang).strip().lower().replace("-", "_").split("_")[0]
    _LANG = "ru" if code == "ru" else "en"


def language():
    """Текущий язык ('ru'/'en'); инициализирует по QGIS при необходимости."""
    if _LANG is None:
        init_from_qgis()
    return _LANG or "en"


def init_from_qgis():
    """Определить язык интерфейса по настройкам QGIS. По умолчанию 'en'."""
    loc = ""
    try:
        from qgis.core import QgsApplication
        loc = QgsApplication.instance().locale() or ""
    except Exception:
        loc = ""
    if not loc:
        try:
            from qgis.PyQt.QtCore import QSettings
            s = QSettings()
            override = s.value("locale/overrideFlag", False, type=bool)
            loc = s.value("locale/userLocale", "") if override else ""
        except Exception:
            loc = ""
    set_language(loc or "en")
    return _LANG


def tr(s):
    """Перевести строку s на активный язык. RU - исходник, EN - по таблице."""
    if _LANG is None:
        init_from_qgis()
    if _LANG == "en":
        return TRANSLATIONS.get(s, s)
    return s


def missing_keys(keys):
    """Какие из переданных русских строк не имеют английского перевода.

    Удобно для теста покрытия: keys - множество строк, реально обёрнутых в
    _tr()/tr() в коде (извлекается AST-обходом)."""
    return [k for k in keys if k not in TRANSLATIONS]


# --- Таблица переводов RU -> EN -------------------------------------------
# Ключ - русская строка ровно как в коде (включая %d/%s, переносы, символы).
# Значение - английский перевод. Покрывает статический интерфейс:
# имена инструментов, подписи параметров, варианты списков, панели справки,
# живые подписи виджетов. Логи и HTML-отчёты переводятся отдельным проходом.

# --- Таблица переводов RU -> EN (только 3D-просмотр) --------------------
TRANSLATIONS = {
    # 2.24 тело вдоль выработки (1.4.13)
    '2.24 Тело вдоль выработки': '2.24 Body along a mine working',
    'Высота стенок, м': 'Wall height, m',
    'Высота стенок, м. У прямоугольника - вся высота. У круга не нужна.': 'Wall height, m. For a rectangle it is the whole height. A circle does not need it.',
    'Где лежит ось в сечении. По почве - как снимают выработки по почве. По центру - осевая линия проекта, ось ствола.': 'Where the axis lies in the section. On the floor is how workings are surveyed along the floor. In the centre is a design axis line or a shaft axis.',
    'Граней на круге и своде': 'Faces on a circle and an arch',
    'Излом оси круче 100° у объектов %s: тело там самопересекается, объём завышен. Разбейте линию на излом.': 'An axis bend sharper than 100° at features %s: the body intersects itself there, the volume is overstated. Split the line at the bend.',
    'Круг': 'Circle',
    'Не удалось создать слой тел выработок.': 'Could not create the layer of working bodies.',
    'Незамкнутых тел: %d.': 'Open bodies: %d.',
    'Оси выработок (линии)': 'Working axes (lines)',
    'Оси выработок: линии. С высотой в геометрии берутся свои отметки, без высоты - отметка из поля или постоянная ниже. Маркшейдерская съёмка по почве, осевая линия проекта, трасса канавы.': 'Working axes: lines. With a height in the geometry their own elevations are taken, without it the elevation comes from a field or the constant below. A survey along the floor, a design axis, a trench line.',
    'Ось в сечении': 'Axis in the section',
    'Отметка оси для линий без Z, м': 'Axis elevation for lines without Z, m',
    'Отметка оси для линий без Z, м. У линий с Z не нужна.': 'Axis elevation for lines without Z, m. Lines with Z do not need it.',
    'По почве': 'On the floor',
    'По центру': 'In the centre',
    'Подъём свода над стенками, м. Ноль - полуциркульный свод, подъём в половину ширины. Меньший подъём - пологий свод.': 'Rise of the arch above the walls, m. Zero gives a semicircular arch, the rise is half the width. A smaller rise gives a flat arch.',
    'Подъём свода, м (0 - полуциркульный)': 'Arch rise, m (0 - semicircular)',
    'Поле высоты стенок': 'Wall height field',
    'Поле высоты стенок. Пусто - высота из поля выше.': 'Wall height field. Empty takes the height from the field above.',
    'Поле отметки оси (для линий без Z)': 'Axis elevation field (for lines without Z)',
    'Поле отметки оси для линий без Z. Пусто - постоянная отметка из следующего поля.': 'Axis elevation field for lines without Z. Empty takes the constant elevation from the next field.',
    'Поле ширины': 'Width field',
    'Поле ширины, если сечения разные. Пусто или пустое значение - ширина из поля выше.': 'Width field, when the sections differ. An empty field or value takes the width from the field above.',
    'Пропущено линий без двух разных вершин: %d.': 'Lines without two distinct vertices skipped: %d.',
    'Прямоугольник': 'Rectangle',
    'Прямоугольник со сводом': 'Rectangle with an arch',
    'Сечение': 'Section',
    'Строит замкнутое тело вдоль линии: сечение ставится поперёк оси в каждой её вершине и протягивается по ней, торцы закрываются. Штрек, камера, уклон, ствол, канава.\n\nСечение - прямоугольник со сводом, прямоугольник или круг. Ширина и высота задаются числом или полем линии, так у каждой выработки может быть своё сечение.\n\nПоперечник сечения всегда горизонтален: у наклонной выработки стенки остаются вертикальными, как у настоящего уклона. На изломе оси сечение ставится по биссектрисе и расширяется так, чтобы стенка не сужалась на повороте. Излом круче 100° даёт самопересечение тела, и об этом предупреждение в журнале.\n\nТела замкнуты: объём, пробы внутри, заполнение водой считают 2.11, 2.12, 2.14 и 2.23.': 'Builds a closed body along a line: the section is set across the axis at each of its vertices and swept along it, the ends are closed. A drift, a chamber, a decline, a shaft, a trench.\n\nThe section is a rectangle with an arch, a rectangle or a circle. The width and the height are given by a number or by a field of the line, so each working can have its own section.\n\nThe cross axis of the section is always horizontal: an inclined working keeps vertical walls, as a real decline does. At a bend of the axis the section stands on the bisector and is widened so that the wall does not narrow on the turn. A bend sharper than 100° makes the body intersect itself, and the log warns about it.\n\nThe bodies are closed: the volume, the samples inside and filling with water are counted by 2.11, 2.12, 2.14 and 2.23.',
    'Тел: %d, объём всех %.1f м3.': 'Bodies: %d, total volume %.1f m3.',
    'Тела выработок': 'Working bodies',
    'Тела выработок, по телу на линию, со всеми полями оси и полями длины, площади сечения и объёма. Тела замкнуты, их принимают 2.11, 2.12, 2.14 и 2.23.': 'Working bodies, one per line, with all the fields of the axis and the fields of length, section area and volume. The bodies are closed, they are taken by 2.11, 2.12, 2.14 and 2.23.',
    'Форма сечения. Прямоугольник со сводом - штрек и камера калийного рудника. Прямоугольник - канава, траншея, камера с плоской кровлей. Круг - ствол, тоннель комбайнового проходческого щита.': 'Shape of the section. A rectangle with an arch is a drift and a chamber of a potash mine. A rectangle is a trench, a cut, a chamber with a flat roof. A circle is a shaft or a tunnel of a boring machine.',
    'Число граней на круге и на своде. Больше - глаже, но тяжелее сцена.': 'Number of faces on a circle and an arch. More is smoother but makes the scene heavier.',
    'Ширина (у круга - диаметр), м': 'Width (diameter for a circle), m',
    'Ширина сечения, м, у круга - диаметр. Берётся проектная или средняя по съёмке: объём растёт вместе с ней в той же доле.': 'Section width, m, the diameter for a circle. Take the design width or the surveyed mean: the volume grows in direct proportion to it.',
    'Длина оси, м': 'Axis length, m',
    'Площадь сечения, м²': 'Section area, m²',
    'Доля тела, %': 'Share of the body, %',
    'Объём тела, м³': 'Body volume, m³',
    'Все тела объекта': 'All bodies of the object',
    # 2.23 и объекты с телом в 2.14 (1.4.13)
    '2.23 Заполнение тела до объёма': '2.23 Fill a body up to a volume',
    'В чём задан объём. Проценты удобны, когда сам объём тела заранее неизвестен.': 'What the volume is given in. Per cent are handy when the volume of the body is not known in advance.',
    'Граней вышло слишком много: укрупните шаг колонок.': 'Too many faces: make the column step coarser.',
    'Задано %.1f м3, а в теле только %.1f м3: тело заполняется целиком.': '%.1f m3 is asked, and the body holds only %.1f m3: the body is filled whole.',
    'Замкнутое тело: выработка, камера, ёмкость, чаша карьера. Слой целиком идёт одним телом, как в 2.11. Такие тела дают кнопка оболочек окна просмотра, 2.04, 2.11, 2.13 и 2.15.': 'A closed body: a working, a chamber, a tank, a pit bowl. The whole layer goes as one body, as in 2.11. Such bodies come from the shells button of the viewer, 2.04, 2.11, 2.13 and 2.15.',
    'Заполненная часть': 'Filled part',
    'Заполненная часть (тело)': 'Filled part (body)',
    'Заполненная часть пуста: объём меньше одной ячейки.': 'The filled part is empty: the volume is less than one cell.',
    'Заполненная часть телом из ячеек: крышка ровная на уровне, стенки ступенчатые по шагу. В атрибутах уровень, объём и доля тела. Тело принимают 2.11, 2.12 и 2.14.': 'The filled part as a body of cells: the lid is flat on the level, the walls are stepped by the column step. The attributes hold the level, the volume and the share of the body. The body is taken by 2.11, 2.12 and 2.14.',
    'Колонки не задели тело: шаг крупнее самого тела.': 'The columns missed the body: the step is larger than the body itself.',
    'Колонок %d x %d, шаг %.3g м.': 'Columns %d x %d, step %.3g m.',
    'Находит горизонтальный уровень, ниже которого внутри тела заданный объём, и выдаёт заполненную часть отдельным телом. Режим «сверху» - наоборот: уровень, выше которого внутри тела заданный объём.\n\nВопросы такие. До какой отметки поднимется вода, если в выработку зайдёт столько кубометров? Сколько войдёт в камеру до этой отметки? Где пройдёт подошва, если снять сверху такой объём?\n\nТело режется на вертикальные колонки по плану. В каждой колонке берутся отрезки внутри тела, и объём ниже уровня складывается из их частей ниже него. Пустоты между этажами тела в объём не идут: две камеры одна над другой заполняются по очереди, нижняя первой.\n\nТочность объёма ограничена шагом колонок, отметка уровня по вертикали точная. В журнал идут уровень, объём по колонкам и точный объём оболочки: по их расхождению видно, хватает ли шага.': 'Finds the horizontal level below which the body holds the given volume and gives the filled part as a separate body. The «from the top» mode is the reverse: the level above which the body holds the given volume.\n\nThe questions are such. Up to what elevation does the water rise if so many cubic metres come into a working? How much goes into a chamber up to this elevation? Where does the floor pass if such a volume is taken off the top?\n\nThe body is cut into vertical columns over the plan. In each column the segments inside the body are taken, and the volume below the level adds up from their parts below it. Voids between the floors of a body do not count: two chambers one above the other fill in turn, the lower first.\n\nThe volume accuracy is limited by the column step, the elevation of the level is exact vertically. The log gets the level, the volume by columns and the exact volume of the shell: their difference shows whether the step is fine enough.',
    'Не удалось создать слой объектов с телом.': 'Could not create the layer of objects with a body.',
    'Оболочка не замкнута, рваных рёбер %d. У незамкнутой внутренности нет, и заполнять нечего.': 'The shell is not closed, open edges: %d. An open shell has no inside, and there is nothing to fill.',
    'Объектов в телах: %d из %d.': 'Objects in bodies: %d of %d.',
    'Объекты с телом': 'Objects with a body',
    'Объём задан в': 'Volume given in',
    'Объём тела: по колонкам %.1f м3, точный по оболочке %.1f м3, расхождение %.2f %%.': 'Body volume: %.1f m3 by columns, %.1f m3 exact by the shell, difference %.2f %%.',
    'Откуда заполнять': 'Fill from',
    'Поле тела для объектов (пусто - номер)': 'Body field for the objects (empty - number)',
    'Поле тела, которое пишется объектам: имя или код тела. Пусто - номер объекта тела в слое.': 'The body field written to the objects: the name or code of the body. Empty - the number of the body feature in the layer.',
    'Сами объекты с полем тела, в которое они попали: zone - первое тело, zone_ids - все через точку с запятой, zone_n - сколько тел. Объект вне тел получает пусто и ноль. Без этого слоя видно только итог по телу, но не какие пробы его дали.': 'The objects themselves with the body they fell into: zone is the first body, zone_ids all of them separated by semicolons, zone_n how many bodies. An object outside the bodies gets empty and zero. Without this layer only the total per body is seen, not which samples gave it.',
    'Сверху (срезка)': 'From the top (cut)',
    'Сколько заполнить: кубометры или доля тела в процентах, по полю ниже. Больше всего тела - тело заполняется целиком, и это пишется в журнал.': 'How much to fill: cubic metres or a share of the body in per cent, by the field below. More than the whole body fills the body whole, and the log says so.',
    'Снизу (заполнение)': 'From the bottom (fill)',
    'Снизу - заполнение: вода, закладка, рассол поднимаются от дна. Сверху - срезка: уровень, выше которого внутри заданный объём, например вынимаемая часть тела.': 'From the bottom is filling: water, backfill, brine rise from the floor. From the top is a cut: the level above which the body holds the given volume, for example the part taken out.',
    'Считает по каждому телу, сколько объектов в него попало, и записывает числа в атрибуты тела.\n\nТочки: число внутри и сумма атрибута. Линии: число линий, задевших тело, и длина их частей внутри. Полигоны: число полигонов, у которых хоть одна вершина внутри.\n\nЛиния режется телом: отрезок пересекается с поверхностью, точки сортируются вдоль него, и в длину идёт только часть внутри. Отрезок, прошивший тело насквозь между своими вершинами, не пропадает.\n\nНоль и пусто - разные вещи. Тело, внутри которого ничего нет, получает ноль: это измеренный факт. Незамкнутое тело получает пусто и попадает в предупреждение: у него нет внутренности.\n\nПовторные прогоны по одному слою тел складываются: результат предыдущего подаётся как слой тел следующему, и каждый прогон добавляет свои поля. Столкновение имён - отказ, если не разрешена перезапись.\n\nПо атрибуту считается сумма, среднее, минимум, максимум, стандартное отклонение, медиана и квантили, на выбор. У точек и полигонов каждый объект весит одинаково, у линий вес - длина их части внутри тела: интервал опробования, вошедший в тело наполовину, весит половину. Пустые значения атрибута не участвуют.\n\nСумма по телам сходится: длина линий внутри всех тел плюс длина снаружи равна полной длине, и это печатается в журнал.\n\nВторой результат, необязательный, - сами объекты с телом, в которое они попали: поля zone, zone_ids и zone_n. Так видно, какие пробы дали итог тела.': 'Counts for every body how many features fell into it and writes the numbers into the attributes of the body.\n\nPoints: the number inside and the sum of an attribute. Lines: the number of lines that touched the body and the length of their parts inside. Polygons: the number of polygons with at least one vertex inside.\n\nA line is cut by the body: a segment is intersected with the surface, the points are sorted along it, and only the part inside goes into the length. A segment that goes right through the body between its own vertices is not lost.\n\nZero and empty are different things. A body with nothing inside gets zero: that is a measured fact. A body that is not closed gets empty and goes into a warning: it has no inside.\n\nRepeated runs over one layer of bodies add up: the result of the previous run is given as the layer of bodies to the next, and every run adds its own fields. A clash of names is refused unless overwriting is allowed.\n\nThe attribute gets a sum, a mean, a minimum, a maximum, a standard deviation, a median and quantiles, as chosen. Points and polygons weigh one each, lines weigh the length of their part inside the body: a sample interval half inside the body weighs half. Empty attribute values take no part.\n\nThe sum over the bodies agrees: the length of lines inside all the bodies plus the length outside equals the total length, and that is printed to the log.\n\nThe second, optional result is the objects themselves with the body they fell into: the fields zone, zone_ids and zone_n. It shows which samples gave the total of a body.',
    'Тело (полигоны с Z)': 'Body (polygons with Z)',
    'Уровень %.3f м. Объём %s уровня %.1f м3, %.1f %% тела.': 'Level %.3f m. Volume %s the level %.1f m3, %.1f %% of the body.',
    'Шаг %.3g м дал бы слишком много колонок, взят %.3g м.': 'The step %.3g m would give too many columns, %.3g m is taken.',
    'Шаг колонок в плане, м. Ноль - около 400 тысяч колонок по охвату тела. Точность объёма ограничена этим шагом, а отметка уровня считается точно: по вертикали ступенек нет. Расхождение с точным объёмом оболочки печатается.': 'Column step over the plan, m. Zero gives about 400 thousand columns over the body extent. The volume accuracy is limited by this step, and the elevation of the level is exact: no steps vertically. The difference from the exact shell volume is printed.',
    'Шаг колонок, м (0 - по охвату)': 'Column step, m (0 - by the extent)',
    'Ячеек слишком много: укрупните шаг колонок.': 'Too many cells: make the column step coarser.',
    'выше': 'above',
    'кубометрах': 'cubic metres',
    'ниже': 'below',
    'процентах объёма тела': 'per cent of the body volume',
    # запись видео и виды облёта (1.4.13)
    ' с': ' s',
    'MP4 пишет сама Windows, 25 кадров в секунду, размер окна сцены. Кадры PNG без потери качества склеивают в ролик программой монтажа или ffmpeg.': 'MP4 is written by Windows itself, 25 frames per second, the size of the scene window. Lossless PNG frames are joined into a clip with a video editor or ffmpeg.',
    'Видео MP4': 'MP4 video',
    'Видео записано: %s, %.1f с.': 'Video recorded: %s, %.1f s.',
    'Видов облёта: %d.': 'Flight views: %d.',
    'Видов облёта: %d. Запись - кнопкой видео.': 'Flight views: %d. Record with the video button.',
    'Виды облёта: запомнить текущий вид, убрать, перейти к виду': 'Flight views: remember the current view, remove, go to a view',
    'Длительность оборота': 'Turn duration',
    'Записать видео: оборот вокруг сцены или облёт по видам, файлом MP4 или кадрами PNG': 'Record a video: a turn around the scene or a flight through the views, as an MP4 file or PNG frames',
    'Запись': 'Output',
    'Запись видео': 'Record video',
    'Запись видео...': 'Recording video...',
    'Запись прервана на кадре %d из %d.': 'Recording stopped at frame %d of %d.',
    'Запись прервана: %s. Записано кадров: %d.': 'Recording stopped: %s. Frames written: %d.',
    'Запомнить текущий вид': 'Remember the current view',
    'Кадров записано: %d, 25 в секунду, %.1f с. Склейте их в ролик программой монтажа или ffmpeg.': 'Frames written: %d, 25 per second, %.1f s. Join them into a clip with a video editor or ffmpeg.',
    'Кадры PNG в папку': 'PNG frames to a folder',
    'Облёт по видам (%d)': 'Flight through the views (%d)',
    'Оборот вокруг сцены': 'Turn around the scene',
    'Очистить виды (%d)': 'Clear the views (%d)',
    'Пауза на виде': 'Pause on a view',
    'Перейти к виду %d': 'Go to view %d',
    'Переход между видами': 'Move between views',
    'Прервать': 'Stop',
    'Путь камеры': 'Camera path',
    'Сохранить видео': 'Save video',
    'Убрать последний вид': 'Remove the last view',
    'Угол оборота': 'Turn angle',
    'Угол оборота. Минус - в обратную сторону.': 'Turn angle. Minus turns the other way.',
    'кадр %d не записан': 'frame %d not written',
    'кадр видео не того формата': 'the video frame has a wrong format',
    '2.14 Зональная статистика оболочек':
        '2.14 Zonal statistics of shells',
    'Зональная статистика оболочек': 'Zonal statistics of shells',
    'Атрибут для статистики':
        'Attribute for statistics',
    'Длина линий: всего %.2f м, внутри тел %.2f м, снаружи %.2f м.':
        'Length of the lines: %.2f m in all, %.2f m inside the bodies, %.2f m outside.',
    'Имя полей результата (пусто - от слоя)':
        'Name of the result fields (empty - from the layer)',
    'Не удалось создать слой тел со статистикой.':
        'The layer of bodies with statistics could not be created.',
    'Незамкнутых тел %d: им записано пусто, а не ноль. У незамкнутого тела нет внутренности.':
        'Bodies that are not closed: %d; they get empty, not zero. A body that is not closed has no inside.',
    'Поля %s уже есть у слоя тел. Задайте другое имя или разрешите перезапись.':
        'The fields %s already exist on the layer of bodies. Give another name or allow overwriting.',
    'Попаданий по всем телам: %d.':
        'Hits over all the bodies: %d.',
    'Разрешить перезапись полей':
        'Allow overwriting of fields',
    'Тел: %d, незамкнутых %d.':
        'Bodies: %d, not closed %d.',
    'Тела (полигоны с Z)':
        'Bodies (polygons with Z)',
    'Тела со статистикой':
        'Bodies with statistics',
    'Что считать (объекты с Z)':
        'What to count (features with Z)',
    'Имя для полей результата. Пусто - от имени слоя, приведённого к латинице. К нему добавятся суффиксы: _n число объектов внутри, _len длина линий внутри, _sum, _mean, _std и другие по выбранной статистике. Задавайте своё, когда гоняете инструмент по одному слою тел несколько раз с разными данными.':
        'The name for the result fields. Empty - from the name of the layer, turned into Latin letters. Suffixes are added to it: _n the number of features inside, _len the length of lines inside, _sum, _mean, _std and others by the chosen statistics. Give your own when you run the tool over one layer of bodies several times with different data.',
    'Разрешить перезапись полей с тем же именем. Без этого повторный прогон с тем же именем - отказ: иначе второй результат тихо затёр бы первый.':
        'Allow overwriting fields of the same name. Without it a repeated run with the same name is refused: otherwise the second result would silently wipe out the first.',
    'Слой тел: замкнутые оболочки, по одной на объект. У каждого тела появятся свои поля со счётом. Незамкнутое тело получает пусто, а не ноль: у него нет внутренности, и считать там нечего.':
        'A layer of bodies: closed shells, one per feature. Every body gets its own count fields. A body that is not closed gets empty rather than zero: it has no inside, and there is nothing to count.',
    'Считает по каждому телу, сколько объектов в него попало, и записывает числа в атрибуты тела.\n\nТочки: число внутри и сумма атрибута. Линии: число линий, задевших тело, и длина их частей внутри. Полигоны: число полигонов, у которых хоть одна вершина внутри.\n\nЛиния режется телом: отрезок пересекается с поверхностью, точки сортируются вдоль него, и в длину идёт только часть внутри. Отрезок, прошивший тело насквозь между своими вершинами, не пропадает.\n\nНоль и пусто - разные вещи. Тело, внутри которого ничего нет, получает ноль: это измеренный факт. Незамкнутое тело получает пусто и попадает в предупреждение: у него нет внутренности.\n\nПовторные прогоны по одному слою тел складываются: результат предыдущего подаётся как слой тел следующему, и каждый прогон добавляет свои поля. Столкновение имён - отказ, если не разрешена перезапись.\n\nПо атрибуту считается сумма, среднее, минимум, максимум, стандартное отклонение, медиана и квантили, на выбор. У точек и полигонов каждый объект весит одинаково, у линий вес - длина их части внутри тела: интервал опробования, вошедший в тело наполовину, весит половину. Пустые значения атрибута не участвуют.\n\nСумма по телам сходится: длина линий внутри всех тел плюс длина снаружи равна полной длине, и это печатается в журнал.':
        'Counts for every body how many features fell into it and writes the numbers into the attributes of the body.\n\nPoints: the number inside and the sum of an attribute. Lines: the number of lines that touched the body and the length of their parts inside. Polygons: the number of polygons with at least one vertex inside.\n\nA line is cut by the body: a segment is intersected with the surface, the points are sorted along it, and only the part inside goes into the length. A segment that goes right through the body between its own vertices is not lost.\n\nZero and empty are different things. A body with nothing inside gets zero: that is a measured fact. A body that is not closed gets empty and goes into a warning: it has no inside.\n\nRepeated runs over one layer of bodies add up: the result of the previous run is given as the layer of bodies to the next, and every run adds its own fields. A clash of names is refused unless overwriting is allowed.\n\nThe attribute gets a sum, a mean, a minimum, a maximum, a standard deviation, a median and quantiles, as chosen. Points and polygons weigh one each, lines weigh the length of their part inside the body: a sample interval half inside the body weighs half. Empty attribute values take no part.\n\nThe sum over the bodies agrees: the length of lines inside all the bodies plus the length outside equals the total length, and that is printed to the log.',
    'Тела со всеми прежними полями и новыми полями счёта. Чтобы накопить несколько прогонов, подавайте результат предыдущего как слой тел следующему.':
        'The bodies with all their previous fields and the new count fields. To accumulate several runs, give the result of the previous run as the layer of bodies to the next.',
    'Числовой атрибут для статистики: металл или объём блока, мощность, содержание. Пусто - только счёт.':
        'A numeric attribute for statistics: the metal or the volume of a block, a thickness, a grade. Empty - count only.',
    'Что считать: точки, линии или полигоны с высотой. Блочная модель, скважины, следы выработок, разломы.':
        'What to count: points, lines or polygons with height. A block model, holes, traces of workings, faults.',

    'Зарисовки бортов это вертикальные полигоны. Штатная проверка геометрии считает площадь в плане, а у вертикальной стенки она нулевая, поэтому такие зарисовки она называет некорректными. Это свойство вертикальной геометрии, а не порча слоя: кольца замкнуты, отметки на месте, 2.08 и 2.10 их принимают.':
        'Wall sketches are vertical polygons. The standard geometry check measures the area in plan, and for a vertical wall that area is zero, so it calls such sketches invalid. This is a property of vertical geometry rather than a damaged layer: the rings are closed, the elevations are in place, and 2.08 and 2.10 accept them.',

    'Контур в другой системе координат (%s), пересчитан в систему грида (%s).':
        'The contour is in another coordinate system (%s), it has been converted into the system of the grid (%s).',
    'Грид в географической системе координат (%s): шаг ячейки там в градусах, и площадь с объёмом посчитать нельзя. Перепроецируйте грид в метрическую систему.':
        'The grid is in a geographic coordinate system (%s): the cell step there is in degrees, and no area or volume can be computed. Reproject the grid into a metric system.',

    'Линий: %d, отдельных точек: %d, поверхностей: %d.':
        'Lines: %d, separate points: %d, surfaces: %d.',
    'Отдельные замеры в дополнение к сечениям: отметки скважин, точки вскрытия разлома, реперы. Их берут туда, где сечений нет, и там точка держит поверхность одна - спорить с ней некому. Рядом с сечением спор возможен, и его величина печатается в журнал.':
        'Separate measurements in addition to the sections: hole elevations, points where a fault was met, benchmarks. They are taken where there are no sections, and there a point holds the surface alone - it has nobody to argue with. Next to a section an argument is possible, and its size goes to the log.',
    'Поверхность %s: отклонение от отдельных замеров %.3f м в среднем, наибольшее %.3f м в точке %.2f, %.2f.':
        'Surface %s: the departure from the separate measurements is %.3f m on average, the largest %.3f m at the point %.2f, %.2f.',
    'Поверхность %s: сечений %d, точек %d (из них отдельных замеров %d), отметки %.2f .. %.2f м.':
        'Surface %s: %d sections, %d points (%d of them separate measurements), marks %.2f .. %.2f m.',
    'Поле имени поверхности у точек':
        'Field of the surface name on the points',
    'Поле имени поверхности у точек. Пусто - все точки идут в ту же поверхность, что и линии без имени.':
        'Field of the surface name on the points. Empty - all the points go into the same surface as the lines without a name.',
    'Поле отметки у точек':
        'Field of the elevation on the points',
    'Поле отметки у точек. Нужно, когда у точек нет высоты в самой геометрии: у плоского слоя её взять неоткуда, и молча ставить ноль нельзя.':
        'Field of the elevation on the points. It is needed when the points have no height in the geometry itself: a flat layer has nowhere to take it from, and putting a zero in silence is not allowed.',
    'Точек без отметки: %d, они пропущены. У плоского слоя отметку взять неоткуда: задайте поле отметки.':
        'Points without an elevation: %d, they are skipped. A flat layer has nowhere to take it from: give the field of the elevation.',
    'Точки с отметками (необязательно)':
        'Points with elevations (optional)',

    'Ни один объект не записан: слой отказался принять геометрию %s. Выберите другой тип геометрии или другой формат выходного слоя.':
        'Not a single feature was written: the layer refused the %s geometry. Choose another geometry type or another format for the output layer.',

    'Канал содержания %d вне грида: в нём каналов %d. Грид пласта из кровли и подошвы содержит два канала, содержание появляется третьим только если оно было подано при сборке.':
        'The grade band %d is outside the grid: it holds %d bands. A bed grid of a roof and a floor holds two bands, and a grade appears as the third only if it was given at assembly.',
    'У проекта не задана система координат, поэтому её не будет и у демо-слоя. Инструменты, которым нужна СК, такой слой не возьмут. Задайте СК проекта и постройте пример заново.':
        'The project has no coordinate system set, so the demo layer will have none either. Tools that need one will not take such a layer. Set the project CRS and build the example again.',

    'Канал кровли. Подошвой считается следующий за ним: так устроен грид пласта. У многопластового грида это выбор пласта - раньше молча считался первый.':
        'The roof band. The next one counts as the floor: that is how a bed grid is built. In a multi-bed grid this is the choice of bed - the first one used to be taken in silence.',

    'Канал кровли':
        'Roof band',
    'Каналов %d: грид многопластовый. Считается пласт по каналам %d и %d («%s»).':
        '%d bands: the grid holds several beds. The bed computed is the one on bands %d and %d ("%s").',
    'Канал %d - это «%s», то есть граница пласта, а не содержание. Укажите канал параметра или оставьте поле пустым.':
        'Band %d is "%s", that is a boundary of a bed rather than a grade. Give the band of a parameter or leave the field empty.',

    'Мимо объекта: центр не изменён. Щелчок за пределами площадки вернёт центр на всю сцену.':
        'Missed the object: the centre is unchanged. A click beyond the area puts the centre back on the whole scene.',

    'Облететь текущий центр':
        'Orbit the current centre',
    'Облёт вокруг текущего центра.':
        'Orbiting about the current centre.',

    'Мимо объекта: центр не изменён. Сброс - в списке сцены, по правой кнопке.':
        'Missed the object: the centre is unchanged. The reset is in the scene list, on the right button.',
    'Центр вращения - вся сцена':
        'Centre of rotation - the whole scene',

    'Центр вращения - вся сцена.':
        'The centre of rotation is the whole scene.',
    'Центр вращения: %.1f, %.1f, отметка %.2f м.':
        'Centre of rotation: %.1f, %.1f, elevation %.2f m.',

    'Подлететь':
        'Fly to',
    'Облететь':
        'Orbit around',
    'Сначала соберите сцену.':
        'Build the scene first.',
    'Выберите слой в списке сцены.':
        'Pick a layer in the scene list.',
    'У слоя %s нет охвата.':
        'Layer %s has no extent.',
    'Камера у слоя %s, охват %.0f м.':
        'The camera is at layer %s, extent %.0f m.',

    ' Причина в журнале плагина.':
        ' The reason is in the plugin log.',
    'Отметьте слой в списке сцены.':
        'Mark a layer in the scene list.',
    'Отмечено слоёв: %d, но показывать нечего.':
        'Layers marked: %d, but there is nothing to show.',

    'Слой %s: объектов %d, линий не вышло. Пусто %d, скрыто стилем %d, снято обрезкой по Z %d, снято обрезкой в плане %d.':
        'Layer %s: %d features, no lines came out. Empty %d, hidden by style %d, cut by the Z clip %d, cut by the plan clip %d.',
    'Слой %s: объектов %d, тел не вышло. Пусто %d, скрыто стилем %d, без отметок %d, плоских %d.':
        'Layer %s: %d features, no bodies came out. Empty %d, hidden by style %d, without marks %d, flat %d.',

    'Сбор сцены: отмечено %d (растров %d, векторов %d), тел %d, линий %d, точек %d.':
        'Building the scene: %d marked (%d rasters, %d vectors), %d bodies, %d lines, %d points.',

    '2.13 Оболочка грида пласта':
        '2.13 A shell from a bed grid',
    'Оболочка грида пласта': 'A shell from a bed grid',
    'Открыть в Isoliner Scene: сцена в отдельной программе. Повторное нажатие обновляет её там':
        'Open in Isoliner Scene: the scene in a separate program. Press again to update it there',
    'Открывать нечего: сцена пуста.': 'Nothing to open: the scene is empty.',
    # окно «Параметры сцены», общее с Isoliner Scene (doc/SCENE_PARAMS.md)
    'Параметры сцены': 'Scene settings',
    'Параметры сцены: вид, камера, оформление, короб, обрезка':
        'Scene settings: view, camera, look, box, clipping',
    'Масштаб': 'Scale',
    'Разнос по Z, м': 'Z spacing, m',
    'Прозрачность, %': 'Transparency, %',
    'Камера': 'Camera',
    'Азимут, °': 'Azimuth, °',
    'Наклон, °': 'Elevation, °',
    'Удаление, м': 'Distance, m',
    'Угол обзора, °': 'Field of view, °',
    'Параллельная проекция': 'Orthographic projection',
    'Азимут взгляда камеры в градусах.':
        'Camera view azimuth in degrees.',
    'Наклон камеры над горизонтом в градусах. 90 - взгляд отвесно сверху.':
        'Camera elevation above the horizon in degrees. 90 looks straight down.',
    'Удаление камеры от центра вращения в единицах карты.':
        'Camera distance from the rotation centre in map units.',
    'Угол обзора перспективы в градусах. В параллельной проекции задаёт масштаб кадра вместе с удалением.':
        'Perspective field of view in degrees. In orthographic projection it sets the frame scale together with the distance.',
    'Показывать разметку': 'Show sketch',
    'Нарисованный контур и линия разреза поверх сцены. Обрезка по ним остаётся и при снятой галке.':
        'The drawn polygon and section line over the scene. Clipping by them stays when the box is cleared.',
    'Нагрузка': 'Load',
    'Текстура, пикс.': 'Texture, px',
    'Предел вершин, тыс.': 'Vertex limit, thousands',
    'Короб': 'Box',
    # освещение: одно Солнце на отмывку и тени (shadow.py)
    'Освещение': 'Lighting',
    'Система координат':
        'Coordinate system',
    'Система координат сцены (EPSG)':
        'Scene coordinate system (EPSG)',
    'Система проекта QGIS: в её метрах строится сцена. Меняется в свойствах проекта.':
        'The QGIS project system: the scene is built in its metres. It is changed in the project properties.',
    '2.26 Тела по контуру со сводом':
        '2.26 Crowned bodies from outlines',
    'Тела по контуру со сводом':
        'Crowned bodies from outlines',
    'Тела по контуру':
        'Bodies from outlines',
    'Высота отвесных стенок от пола до начала свода. Ноль - свод начинается сразу от пола, как у линзы.':
        'Height of the vertical walls from the floor to the start of the crown. Zero starts the crown right at the floor, like a lens.',
    'Контуры тел (полигоны)':
        'Body outlines (polygons)',
    'Контуры тел в плане: полигоны с высотой или без неё. Отвесный контур, как на разрезе, пропускается: площади в плане у него нет.':
        'Body outlines in plan: polygons with or without elevation. A vertical outline, as on a section, is skipped: it has no area in plan.',
    'Крутизна свода должна быть больше нуля.':
        'The crown steepness must be above zero.',
    'Крутизна свода, м на метр от контура':
        'Crown steepness, m per metre from the outline',
    'Линейный':
        'Linear',
    'Округлый':
        'Rounded',
    'Линейный - двускатная кровля, подъём растёт ровно. Округлый - дуга от стенки к гребню той же высоты, как свод камеры, объём больше.':
        'Linear is a gable roof whose rise grows evenly. Rounded is an arc from the wall to a crest of the same height, like a chamber vault, with a larger volume.',
    'Незамкнутых тел: %d. Их не примут 2.11 и 2.12.':
        'Open bodies: %d. 2.11 and 2.12 will not take them.',
    'Ни одного тела не построилось: нужны контуры в плане с площадью.':
        'No body was built: outlines in plan with an area are needed.',
    'Нужен слой полигонов: контуры тел в плане.':
        'A polygon layer is needed: body outlines in plan.',
    'Отметка пола для контуров без Z, м':
        'Floor elevation for outlines without Z, m',
    'Отметка пола для контуров без высоты и без поля отметки. У контуров с Z пол идёт по их отметкам.':
        'Floor elevation for outlines without elevation and without an elevation field. Outlines with Z keep the floor on their own elevations.',
    'Отметка пола из поля. Задана - пол горизонтален на этой отметке, даже если у контура есть своя Z.':
        'Floor elevation from a field. When set, the floor is level at this elevation even if the outline has its own Z.',
    'Подъём свода на метр расстояния от контура. 0.45 даёт гребень около 24 градусов, единица - 45 градусов.':
        'Crown rise per metre of distance from the outline. 0.45 gives a crest of about 24 degrees, one gives 45 degrees.',
    'Подъём свода не выше, м (0 - без предела)':
        'Crown rise at most, m (0 - no limit)',
    'Поле отметки пола':
        'Floor elevation field',
    'Предел подъёма свода над стенками. Ноль - без предела: у широкого тела свод тогда поднимается высоко.':
        'The limit of the crown rise above the walls. Zero means no limit, and a wide body then gets a high crown.',
    'Пропущено контуров: %d. Вырожденный контур или отвесный, как на разрезе: свода в плане у него нет.':
        'Outlines skipped: %d. A degenerate or vertical outline, as on a section, has no crown in plan.',
    'Профиль свода':
        'Crown profile',
    'Строит замкнутое тело на каждый контур в плане: плоский пол, стенки и свод над ними. Камера, линза, купол, отвал по контуру основания.\n\nПол - плоскость по отметкам контура наименьшими квадратами, поэтому небольшой наклон и разброс отметок допустимы. У контура без высоты пол берётся из поля или постоянной отметки.\n\nВысота свода в точке растёт с расстоянием до контура. Узкое место тела выходит низким, широкое высоким, гребень идёт по средней линии фигуры, а не по одной оси: у контура буквой Г свод вдоль обеих полок. Линейный свод - двускатная кровля с подъёмом «крутизна на метр от контура», округлый - дуга той же высоты, как свод камеры. Потолок подъёма срезает гребень: у широкого тела над серединой плоская кровля.\n\nТело строится на сетке с шагом ячейки, граница идёт по центрам ячеек внутри контура, поэтому объём немного меньше площади контура на высоту. Мельче ячейка - ближе к контуру.\n\nТела замкнуты: объём, пробы внутри, заполнение водой считают 2.11, 2.12, 2.14 и 2.23.\n\nИдея из модуля QGIS 3D Studio.':
        'Builds a closed body for each outline in plan: a flat floor, walls and a crown over them. A chamber, a lens, a dome, a dump over its base outline.\n\nThe floor is a least-squares plane through the outline elevations, so a small tilt and scatter are allowed. An outline without elevation takes the floor from a field or a constant elevation.\n\nThe crown height at a point grows with the distance to the outline. A narrow part of the body comes out low, a wide part high, and the crest follows the middle line of the shape rather than one axis: an L-shaped outline gets a crown along both arms. A linear crown is a gable roof with the rise "steepness per metre from the outline", a rounded one is an arc of the same height, like a chamber vault. The rise limit cuts the crest: a wide body gets a flat roof over its middle.\n\nThe body is built on a grid with the cell step, and the boundary runs through the centres of the cells inside the outline, so the volume is a little less than the outline area times the height. A finer cell is closer to the outline.\n\nThe bodies are closed: 2.11, 2.12, 2.14 and 2.23 compute the volume, the samples inside and the water filling.\n\nThe idea comes from the QGIS 3D Studio plugin.',
    'Тела, по одному на контур, со всеми полями контура и полями объёма, площади, отметок и подъёма свода. Тела замкнуты, их принимают 2.11, 2.12, 2.14 и 2.23.':
        'Bodies, one per outline, with all outline fields and the fields of volume, area, elevations and crown rise. The bodies are closed, 2.11, 2.12, 2.14 and 2.23 take them.',
    'Шаг сетки тела. Ноль - около ста двадцати ячеек по длинной стороне контура. Мельче - точнее граница, но больше граней.':
        'The body grid step. Zero takes about one hundred twenty cells along the long side of the outline. Finer gives a more exact boundary but more faces.',
    'Ячейка, м (0 - от размера контура)':
        'Cell, m (0 - from outline size)',
    'Площадь в плане, м²':
        'Area in plan, m²',
    'Подъём свода, м':
        'Crown rise, m',
    'Проценты':
        'Percent',
    'Граммы на тонну':
        'Grams per tonne',
    '1.09 Отчёт по горизонтам':
        '1.09 Bench report',
    'Отчёт по горизонтам':
        'Bench report',
    'Базовая отметка уступов, м':
        'Bench base elevation, m',
    'Блоки с содержанием не ниже этого - руда, остальные вскрыша.':
        'Blocks with a grade not below this are ore, the rest is waste.',
    'Блоков без отметки или объёма: %d, они пропущены.':
        'Blocks without elevation or volume: %d, skipped.',
    'Блоков без содержания: %d, они считаются вскрышей.':
        'Blocks without grade: %d, counted as waste.',
    'Блоков с отметкой и объёмом не нашлось.':
        'No blocks with elevation and volume were found.',
    'Блочная модель (точки с Z)':
        'Block model (points with Z)',
    'Бортовое содержание':
        'Cut-off grade',
    'Выемка, за тонну горной массы':
        'Mining, per tonne of rock',
    'Выручка %.0f, затраты %.0f, маржа %.0f.':
        'Revenue %.0f, cost %.0f, margin %.0f.',
    'Высота уступа в метрах. Мельче уступ - подробнее отчёт, но больше строк и дробнее блоки.':
        'Bench height in metres. A smaller bench gives a finer report, but more rows and more split blocks.',
    'Высота уступа должна быть больше нуля.':
        'The bench height must be above zero.',
    'Высота уступа, м':
        'Bench height, m',
    'Доля металла, которая доходит до продукта.':
        'The share of metal that reaches the product.',
    'Единица содержания':
        'Grade unit',
    'Извлечение, %':
        'Recovery, %',
    'Итого':
        'Total',
    'Нет поля объёма блока (vol). Задайте его.':
        'No block volume field (vol). Set it.',
    'Нужно поле содержания.':
        'A grade field is required.',
    'Объём блока, м³. Пусто - поле vol или volume, если оно есть.':
        'Block volume, m³. Empty takes the vol or volume field when present.',
    'Отметка верха блока. Пусто - поле z_from, если оно есть. Без верха и низа высота блока берётся из поля dz вокруг отметки точки.':
        'Block top elevation. Empty takes the z_from field when present. Without top and bottom the block height comes from the dz field around the point elevation.',
    'Отметка низа блока. Пусто - поле z_to, если оно есть.':
        'Block bottom elevation. Empty takes the z_to field when present.',
    'Отметка, от которой отсчитываются уступы: границы уступов лежат на ней и через высоту уступа вверх и вниз.':
        'The elevation benches are counted from: bench boundaries lie on it and every bench height up and down.',
    'Переработка, за тонну руды':
        'Processing, per tonne of ore',
    'Плотность блока, т/м³. Пусто - поле dens или density, если оно есть, иначе постоянная ниже.':
        'Block density, t/m³. Empty takes the dens or density field when present, otherwise the constant below.',
    'Плотность для блоков, у которых нет поля плотности или оно пустое.':
        'Density for blocks that have no density field or an empty one.',
    'Плотность, т/м³, если поля нет':
        'Density, t/m³, if no field',
    'Поле верха блока (пусто - z_from)':
        'Block top field (empty - z_from)',
    'Поле низа блока (пусто - z_to)':
        'Block bottom field (empty - z_to)',
    'Поле объёма блока (пусто - vol)':
        'Block volume field (empty - vol)',
    'Поле плотности (пусто - dens)':
        'Density field (empty - dens)',
    'Поля: содержание %s, объём %s, плотность %s, высота блока %s.':
        'Fields: grade %s, volume %s, density %s, block height %s.',
    'Проценты - металл в тоннах. Г/т - металл в граммах. Цена металла ниже задаётся за эту же единицу.':
        'Percent gives metal in tonnes, g/t gives metal in grams. The metal price below is set per the same unit.',
    'Режет блочную модель горизонтальными уступами и считает по каждому: горную массу, руду и вскрышу, среднее содержание руды, металл, коэффициент вскрыши, выручку, затраты и маржу. Последняя строка - итог.\n\nУступы идут от базовой отметки с шагом высоты уступа, отчёт сверху вниз, как отрабатывают карьер. Блок, который пересекает границу уступа, делится между уступами по доле своей высоты. Высота блока берётся из полей верха и низа (z_from и z_to у 1.03), иначе из поля dz (у 2.03) вокруг отметки точки, иначе блок целиком уходит в уступ своего центра.\n\nРуда - блоки с содержанием не ниже бортового. Блок без содержания считается вскрышей, их число пишется в журнал.\n\nМеталл зависит от единицы содержания: для процентов он в тоннах, для г/т - в граммах. Цена - за ту же единицу металла. Выручка - металл с учётом извлечения по цене, затраты - выемка всей горной массы плюс переработка руды. Нули в экономике - только тоннаж и металл.\n\nПоля объёма и плотности угадываются по именам vol и dens, как их пишут 1.03 и 2.03. Чужую модель Micromine, Datamine или Surpac сначала переведите в куб 2.20, потом в блоки 2.03, или задайте поля сами.\n\nИдея из модуля QGIS 3D Studio.':
        'Cuts the block model into horizontal benches and computes for each: rock mass, ore and waste, mean ore grade, metal, stripping ratio, revenue, cost and margin. The last row is the total.\n\nBenches go from the base elevation with the bench height step, the report runs top down, the way a pit is mined. A block crossing a bench boundary is split between benches by the share of its height. The block height comes from the top and bottom fields (z_from and z_to of 1.03), otherwise from the dz field (of 2.03) around the point elevation, otherwise the whole block goes to the bench of its centre.\n\nOre is blocks with a grade not below the cut-off. A block without grade counts as waste, and their number goes to the log.\n\nMetal depends on the grade unit: for percent it is in tonnes, for g/t in grams. The price is per the same metal unit. Revenue is metal with recovery at the price, cost is mining of all rock plus processing of ore. Zero economics gives only tonnage and metal.\n\nThe volume and density fields are guessed by the names vol and dens, as 1.03 and 2.03 write them. A foreign Micromine, Datamine or Surpac model goes first to a cube with 2.20, then to blocks with 2.03, or set the fields yourself.\n\nThe idea comes from the QGIS 3D Studio plugin.',
    'Содержание полезного компонента в блоке. Единица - в поле ниже, от неё зависит единица металла.':
        'The grade of the useful component in the block. The unit is in the field below, the metal unit depends on it.',
    'Стоимость выемки тонны горной массы: руды и вскрыши.':
        'The cost of mining a tonne of rock: ore and waste.',
    'Стоимость переработки тонны руды. Вскрыша её не несёт, только выемку.':
        'The cost of processing a tonne of ore. Waste does not carry it, only mining.',
    'Таблица без геометрии: строка на уступ сверху вниз и итог.':
        'A table without geometry: a row per bench top down and the total.',
    'У %d блоков нет плотности: задайте поле плотности или постоянную плотность.':
        '%d blocks have no density: set a density field or a constant density.',
    'Уступов: %d. Горная масса %.0f т, руда %.0f т, вскрыша %.0f т, металл %.6g.':
        'Benches: %d. Rock %.0f t, ore %.0f t, waste %.0f t, metal %.6g.',
    'Цена единицы металла':
        'Price per metal unit',
    'Цена тонны металла для процентов или грамма для г/т. Ноль - без выручки.':
        'The price of a tonne of metal for percent or of a gram for g/t. Zero gives no revenue.',
    'Центры блоков точками с высотой: выход 1.03 или 2.03, либо своя модель с полями объёма и содержания.':
        'Block centres as points with elevation: the output of 1.03 or 2.03, or your own model with volume and grade fields.',
    'нет, по центру':
        'none, by the centre',
    'Уступ':
        'Bench',
    'Верх уступа, м':
        'Bench top, m',
    'Низ уступа, м':
        'Bench bottom, m',
    'Блоков':
        'Blocks',
    'Горная масса, т':
        'Rock, t',
    'Вскрыша, т':
        'Waste, t',
    'Металл':
        'Metal',
    'Коэффициент вскрыши, т/т':
        'Stripping ratio, t/t',
    'Выручка':
        'Revenue',
    'Затраты':
        'Cost',
    'Маржа':
        'Margin',
    '2.25 3D-плотность':
        '2.25 3D density',
    '3D-плотность':
        '3D density',
    'Атрибут для суммы и среднего':
        'Attribute for the sum and mean',
    'Длина линий считается только по слою линий.':
        'Line length is counted only for a line layer.',
    'Длина линий, м':
        'Line length, m',
    'Длина линий: всего %.2f м, по ячейкам %.2f м.':
        'Line length: %.2f m in total, %.2f m over the cells.',
    'Для суммы и среднего нужен атрибут.':
        'The sum and the mean need an attribute.',
    'Куб плотности':
        'Density cube',
    'Куб плотности: канал на уровень по высоте, разметка Z0 и DZ в метаданных. Открывается в окне сцены изоповерхностью или вокселями.':
        'The density cube: a band per elevation level, Z0 and DZ in the metadata. It opens in the scene window as an isosurface or voxels.',
    'Непустые ячейки точками в центрах, со всеми счётами сразу: n, sum, mean, len_m и объём ячейки vol.':
        'Non-empty cells as points at their centres, with all counts at once: n, sum, mean, len_m and the cell volume vol.',
    'Непустых ячеек: %d из %d.':
        'Non-empty cells: %d of %d.',
    'Объектов без высоты: %d, они пропущены. Плотности в объёме нужна Z у каждой вершины.':
        'Features without elevation: %d, skipped. Density in a volume needs Z at every vertex.',
    'Объектов: %d, в сетке %d.':
        'Features: %d, inside the grid %d.',
    'Объекты с Z':
        'Features with Z',
    'Размер ячейки по x и y в метрах. Ноль - круглый шаг от охвата данных, около пятидесяти ячеек по длинной стороне.':
        'Cell size along x and y in metres. Zero takes a round step from the data extent, about fifty cells along the long side.',
    'Размер ячейки по высоте в метрах. Ноль - около двадцати слоёв на размах отметок.':
        'Cell size along the height in metres. Zero takes about twenty levels over the elevation range.',
    'Сетка %d x %d x %d, шаг %.6g x %.6g x %.6g м.':
        'Grid %d x %d x %d, step %.6g x %.6g x %.6g m.',
    'Сетка слишком мелкая (%s). Укрупните шаг.':
        'The grid is too fine (%s). Use a coarser step.',
    'Среднее атрибута':
        'Attribute mean',
    'Строит куб, в ячейке которого не оценка, а счёт: сколько объектов в ячейке, сумма или среднее их атрибута, длина линий внутри ячейки.\n\nОбъект считается один раз: точка своим положением, линия серединой по длине, полигон центром кольца. Длина линии делится между ячейками точно, по пересечениям отрезка с гранями сетки, и сумма по ячейкам равна длине линии внутри сетки. Это печатается в журнал.\n\nПустая ячейка - ноль, а не пропуск: ноль находок тоже измеренный факт. Только у среднего ячейка без объектов пустая: среднего по пустому множеству нет.\n\nКуб размечен по высоте (Z0, DZ), как все кубы модуля: в окне сцены по нему строится изоповерхность и воксели, 2.03 переводит его в блочную модель, 2.04 - в тело вокселями. Так скопление находок или густая сеть выработок становится телом по порогу плотности.\n\nШаг сетки ноль - круглый шаг от охвата данных: около пятидесяти ячеек по длинной стороне плана и двадцати по высоте.\n\nИдея из модуля QGIS 3D Studio.':
        'Builds a cube whose cell holds a count, not an estimate: how many features fall into the cell, the sum or mean of their attribute, the length of lines inside the cell.\n\nA feature is counted once: a point at its position, a line at its middle along the length, a polygon at the centre of its ring. Line length is split between cells exactly, at the crossings of each segment with the cell faces, and the sum over the cells equals the line length inside the grid. This is printed to the log.\n\nAn empty cell is zero, not a gap: zero finds is a measured fact too. Only for the mean a cell without features is empty: there is no mean of an empty set.\n\nThe cube carries the elevation marks (Z0, DZ) like every cube of the plugin: the scene window builds an isosurface and voxels from it, 2.03 turns it into a block model, 2.04 into a voxel body. So a cluster of finds or a dense net of workings becomes a body by a density threshold.\n\nA grid step of zero takes a round step from the data extent: about fifty cells along the long side of the plan and twenty along the height.\n\nThe idea comes from the QGIS 3D Studio plugin.',
    'Сумма атрибута':
        'Attribute sum',
    'Точки, линии или полигоны с высотой: находки, пробы, интервалы опробования, выработки. Объекты без Z пропускаются, их число пишется в журнал.':
        'Points, lines or polygons with elevation: finds, samples, sampling intervals, workings. Features without Z are skipped and their count goes to the log.',
    'Число объектов':
        'Feature count',
    'Число объектов - плотность находок или проб. Сумма и среднее - по атрибуту ниже. Длина линий, м - сколько метров выработок или интервалов проходит через ячейку.':
        'Feature count is the density of finds or samples. Sum and mean use the attribute below. Line length, m is how many metres of workings or intervals pass through the cell.',
    'Числовой атрибут: металл, масса, вес находки. Пустые значения не участвуют.':
        'A numeric attribute: metal, mass, weight of a find. Empty values do not take part.',
    'Что считать в ячейке':
        'What to count in a cell',
    'Ячейка в плане, м (0 - от охвата)':
        'Cell in plan, m (0 - from extent)',
    'Ячейка по высоте, м (0 - от охвата)':
        'Cell along height, m (0 - from extent)',
    'Ячейки плотности':
        'Density cells',
    'Ячейки плотности (точки)':
        'Density cells (points)',
    'длина линий, м':
        'line length, m',
    'среднее атрибута':
        'attribute mean',
    'сумма атрибута':
        'attribute sum',
    'число объектов':
        'feature count',
    'Объектов в ячейке':
        'Features in the cell',
    'Длина линий в ячейке, м':
        'Line length in the cell, m',
    'О программе: кто мы и где нас найти': 'About: who we are and where to find us',
    # плашка Isoliner Scene (toolbar.py, только Лайт)
    'Сохранить пакет сцены (.i3dscene)':
        'Save the scene package (.i3dscene)',
    'Солнце': 'Sun',
    'Тени': 'Shadows',
    'тени': 'shadows',
    'Азимут Солнца, °': 'Sun azimuth, °',
    'Высота Солнца, °': 'Sun altitude, °',
    'Сила тени, %': 'Shadow strength, %',
    'Тени от рельефа и объектов: выработки, тела и скважины отбрасывают их друг на друга и на поверхности. Солнце то же, что у отмывки.':
        'Shadows from terrain and objects: workings, bodies and boreholes cast them on each other and on surfaces. The sun is the same as for the hillshade.',
    'Откуда светит Солнце: азимут в градусах от севера по часовой стрелке. Тени ложатся в обратную сторону.':
        'Where the sun shines from: azimuth in degrees clockwise from north. Shadows fall the opposite way.',
    'Высота Солнца над горизонтом в градусах. Чем ниже Солнце, тем длиннее тени и резче рельеф.':
        'Sun altitude above the horizon in degrees. The lower the sun, the longer the shadows and the sharper the relief.',
    'Насколько тень темнее освещённого места. Сто - чёрная.':
        'How much darker the shadow is than a lit spot. One hundred is black.',
    'Тени не построены: %s': 'Shadows were not built: %s',
    'Тени на %d объектах.': 'Shadows on %d objects.',
    'Пакет для Isoliner Scene не записан: %s':
        'The package for Isoliner Scene was not written: %s',
    'Сцена обновлена в Isoliner Scene.': 'The scene is updated in Isoliner Scene.',
    'Isoliner Scene не запустилась: %s': 'Isoliner Scene did not start: %s',
    'Isoliner Scene: %s, пакет %s': 'Isoliner Scene: %s, package %s',
    'Сцена открыта в Isoliner Scene. Повторное нажатие обновит её там.':
        'The scene is open in Isoliner Scene. Press again to update it there.',
    'Isoliner Scene': 'Isoliner Scene',
    'Программа Isoliner Scene не найдена. Её можно скачать со страницы выпусков:\n%s\n\nЕсли она уже стоит, укажите файл программы. Указать?':
        'Isoliner Scene was not found. It can be downloaded from the releases page:\n%s\n\nIf it is already installed, point to the program file. Do it now?',
    'Isoliner Scene не найдена: %s': 'Isoliner Scene was not found: %s',
    'Программа Isoliner Scene': 'The Isoliner Scene program',
    'Программы (*.exe);;Все файлы (*)': 'Programs (*.exe);;All files (*)',
    'Вершин %d, граней %d.':
        'Vertices %d, faces %d.',
    'Или мощность вниз, м':
        'Or a thickness downwards, m',
    'Местами подошва выше кровли: таких ячеек %d. Тела там нет, и они выброшены.':
        'In places the floor is above the roof: %d such cells. There is no body there, and they are dropped.',
    'Мощность нигде не считается: в каналах нет перекрывающихся данных.':
        'The thickness cannot be computed anywhere: the bands hold no overlapping data.',
    'Мощность: %.2f .. %.2f м.':
        'Thickness: %.2f .. %.2f m.',
    'Не удалось создать слой тел.':
        'The layer of bodies could not be created.',
    'Незамкнутых тел: %d. Их не примут 2.11 и 2.12, и объём по ним считать нельзя.':
        'Bodies that are not closed: %d. 2.11 and 2.12 will not take them, and no volume can be computed from them.',
    'Оболочка не построилась: проверьте каналы.':
        'The shell was not built: check the bands.',
    'Подошва (растр, необязательно)':
        'Floor (raster, optional)',
    'Подошва достроена вниз на %.2f м от кровли.':
        'The floor is built %.2f m down from the roof.',
    'Подошва на отметке, м':
        'Floor at the elevation, m',
    'Подошва положена на отметку %.2f м.':
        'The floor is laid at the elevation of %.2f m.',
    'Подошвы нет. Задайте растр подошвы, отметку или мощность вниз.':
        'There is no floor. Give a floor raster, an elevation or a thickness downwards.',
    'После канала %d нет канала подошвы. У грида пласта каналы идут парами: кровля, подошва.':
        'After band %d there is no floor band. In a bed grid the bands go in pairs: roof, floor.',
    'Прореживание сетки':
        'Thinning of the mesh',
    'Тел: %d, объём всего %.1f м3.':
        'Bodies: %d, volume in all %.1f m3.',
    'Тела пласта':
        'Bodies of the bed',
    'Ячеек, где кровля не выше отметки: %d. Тела там нет, и они обнулены.':
        'Cells where the roof is not above the elevation: %d. There is no body there, and they are cleared.',
    'Грид пласта: канал кровли и канал подошвы. Такой даёт 1.01 из двух поверхностей или из одной, достроенной вниз, и 2.08 по зарисовкам на разрезах.':
        'A bed grid: a roof band and a floor band. 1.01 gives one from two surfaces or from a single one built downwards, and 2.08 from the drawings on sections.',
    'Достроить вниз на постоянную мощность от самой поверхности. Годится для слоя равной толщины: вскрыша, почвенный слой, отсыпка.':
        'Build downwards by a constant thickness from the surface itself. It suits a layer of even thickness: overburden, topsoil, fill.',
    'Достроить поверхность вниз до постоянной отметки. Так из ЦМР получается тело, которое можно вычитать и пересекать: отработанные участки карьера, отвалы. Там, где поверхность НЕ ВЫШЕ отметки, тела нет, и такие ячейки обнуляются - иначе объём считался бы с отрицательной мощностью.':
        'Build the surface downwards to a constant elevation. That turns a DEM into a body that can be subtracted and intersected: mined-out parts of a pit, spoil heaps. Where the surface is NOT ABOVE the elevation there is no body, and such cells are cleared - otherwise the volume would be counted with a negative thickness.',
    'Канал кровли. Подошвой считается следующий за ним: так устроен грид пласта. У многопластового грида это выбор пласта.':
        'The roof band. The next one counts as the floor: that is how a bed grid is built. In a multi-bed grid this is the choice of bed.',
    'Прореживание сетки. Единица - как есть, двойка берёт каждую вторую ячейку и даёт вчетверо меньше треугольников. Объём при этом меняется мало, а вот тонкие детали срезаются.':
        'Thinning of the mesh. One means as it is, two takes every second cell and gives four times fewer triangles. The volume changes little, but fine detail is cut away.',
    'Тела пласта: полигоны с Z, объём каждого в атрибутах. Дальше их принимают 2.11 и 2.12.':
        'The bodies of the bed: polygons with Z, the volume of each in the attributes. 2.11 and 2.12 take them next.',
    'Строит замкнутую оболочку тела пласта по гриду: кровля, подошва и бортик между ними.\n\nТо же самое делает кнопка оболочек в окне просмотра, но там это ручной шаг. Инструментом он становится частью модели обработки, и цепочка «поверхность - тело - вычитание отработанного - подсчёт запаса» запускается целиком.\n\nОболочка замкнута, поэтому её принимают 2.11 и 2.12, а объём считается точной формулой по самой оболочке.\n\nОбъём здесь и объём из 1.02 расходятся примерно на процент: оболочка идёт по центрам ячеек, а 1.02 считает ячейки целиком. Это разные границы одной области, а не спор методов.':
        'Builds a closed shell of a bed body from a grid: the roof, the floor and the skirt between them.\n\nThe shells button in the viewer does the same, but there it is a manual step. As a tool it becomes part of a processing model, and the chain "surface - body - subtract what is mined out - count the reserves" runs as a whole.\n\nThe shell is closed, so 2.11 and 2.12 take it, and the volume is computed by an exact formula over the shell itself.\n\nThe volume here and the volume from 1.02 differ by about one per cent: the shell runs through the centres of the cells, while 1.02 counts whole cells. These are different boundaries of one area, not a dispute of methods.',

    '2.12 Выборка оболочкой':
        '2.12 Selection by a shell',
    'Выборка оболочкой': 'Selection by a shell',
    'Не удалось создать слой отобранных объектов.':
        'The layer of selected features could not be created.',
    'Объектов %d, точек опроса %d.':
        'Features: %d, sampling points: %d.',
    'Объектов всего %d, отобрано %d (%.1f процента).':
        'Features in all %d, selected %d (%.1f per cent).',
    'Объектов с высотой не нашлось: у геометрии должна быть Z.':
        'No features with height were found: the geometry must have Z.',
    'Отобранные объекты':
        'Selected features',
    'Отобранные объекты со всеми своими полями. Сводка идёт в журнал.':
        'The selected features with all their own fields. The summary goes to the log.',
    'Пересекает оболочку':
        'Crosses the shell',
    'Снаружи':
        'Outside',
    'Целиком внутри':
        'Entirely inside',
    'Что отбирать (объекты с Z)':
        'What to select (features with Z)',
    'Шаг опроса вдоль линий, м (0 - вершины)':
        'Sampling step along lines, m (0 - vertices)',
    'Замкнутая оболочка, которой идёт отбор: рудное тело, зона отработки, контур подсчёта. Такие даёт кнопка оболочек в окне просмотра, 2.04 и 2.11.':
        'The closed shell the selection is made by: an ore body, a mined-out zone, a block of reserves. The shells button in the viewer, 2.04 and 2.11 give such shells.',
    'Объём оболочки %.1f м3, расхождение с блоками %+.1f процента. Это грубость блочной модели для этого тела: блок либо целиком внутри, либо целиком снаружи.':
        'Volume of the shell %.1f m3, the difference against the blocks %+.1f per cent. That is how coarse the block model is for this body: a block is either wholly inside or wholly outside.',
    'Целиком внутри - все вершины объекта внутри оболочки. Пересекает - хоть одна внутри: так ловятся скважины и выработки, проходящие тело насквозь. Снаружи - остаток, то есть всё, что не пересекает.':
        'Entirely inside - every vertex of the feature is inside the shell. Crosses - at least one is: that is how holes and workings going right through the body are caught. Outside - the remainder, everything that does not cross.',
    'Поле объёма блока, если отбирается блочная модель. С ним считается объём отобранного и сверяется с объёмом самой оболочки: расхождение показывает, насколько модель груба для этого тела.':
        'The field of the block volume, if a block model is being selected. With it the volume of the selection is computed and checked against the volume of the shell itself: the difference shows how coarse the model is for this body.',
    'Поле содержания. Среднее по отобранному считается взвешенным по объёму, а не простым: блоки бывают разного размера, и простое среднее завышает мелкие.':
        'The field of the grade. The mean over the selection is weighted by volume rather than plain: blocks come in different sizes, and a plain mean gives the small ones too much say.',
    'Что отбирать: точки, линии или полигоны с высотой. Блочная модель из 2.03 и 1.03, пробы, следы выработок, оболочки других тел - лишь бы у геометрии была Z.':
        'What to select: points, lines or polygons with height. A block model from 2.03 and 1.03, samples, traces of workings, shells of other bodies - as long as the geometry has Z.',
    'Шаг опроса вдоль линий и по краю полигонов. Без него смотрятся только вершины, и отрезок, прошивший тело насквозь между двумя своими вершинами, найден не будет. Ноль - только вершины.':
        'The sampling step along lines and around the edge of polygons. Without it only the vertices are looked at, and a segment that goes right through the body between two of its own vertices will not be found. Zero - vertices only.',
    'Вычитает, объединяет и пересекает два тела.\n\nТак считают отработку: из оболочки рудного тела вычитают оболочку отработанной камеры и получают остаток запасов. Пересечение даёт то, что попало в зону, объединение - два тела как одно.\n\nРабота идёт не по сеткам, а по ячейкам: обе оболочки переводятся в занятость общего куба, операция выполняется над занятостью, и результат снова превращается в тело. Точная операция над сетками режет треугольники друг о друга и на касаниях регулярно даёт незамкнутый результат, по которому объём уже не взять.\n\nЦена этого решения: тело выходит ступенчатым, а точность ограничена ячейкой. Ошибка идёт по площади поверхности и убывает вместе с ячейкой: на кубе в десять метров ячейка 0.5 м дала ошибку объёма пять процентов, 0.25 м - два с половиной, 0.1 м - попала точно. Память при этом растёт кубом.\n\nОболочки на входе должны быть замкнуты: у незамкнутой внутренности нет, и определить, что внутри, нечем. Незамкнутая на входе - отказ с указанием объекта.':
        'Subtracts, unites and intersects two bodies.\n\nThis is how mining is accounted for: the shell of a mined-out chamber is subtracted from the shell of an ore body and the remaining reserves come out. An intersection gives what fell inside a zone, a union takes two bodies as one.\n\nThe work goes not over meshes but over cells: both shells are turned into the occupancy of a common cube, the operation is done over the occupancy, and the result is turned back into a body. An exact operation over meshes cuts triangles against each other and on touches regularly gives a result that is not closed, and no volume can be taken from it.\n\nThe price of this decision: the body comes out stepped, and the accuracy is limited by the cell. The error follows the surface area and falls with the cell: on a ten-metre cube a cell of 0.5 m gave a volume error of five per cent, 0.25 m two and a half, 0.1 m landed exactly. The memory meanwhile grows as a cube.\n\nThe shells on input must be closed: one that is not has no inside, and there is nothing to tell what is within. A shell that is not closed on input is refused with the object named.',
    'Отбирает объекты, попавшие в замкнутую оболочку, и считает по ним сводку.\n\nТак получают запас: блочная модель, оболочка рудного тела или зоны отработки, и на выходе объём, тоннаж и средневзвешенное содержание отобранного. Отбор снаружи даёт остаток, не строя вычитания тел.\n\nОтбирать можно не только точки. Линии и полигоны с высотой идут тем же путём: скважины, прошившие тело, следы выработок, оболочки других тел.\n\nТочка считается внутри по правилу чётности: из неё вверх пускается луч, и если оболочка пересекается нечётное число раз, точка внутри. Ячейки для этого не нужны, и ответ выходит точный, а не с точностью до ячейки, как у булевых операций.\n\nУ линий и полигонов смотрятся вершины. Отрезок, прошивший тело насквозь между двумя своими вершинами, вершинами не ловится - на этот случай есть шаг опроса вдоль.\n\nОбъём отобранных блоков сверяется с объёмом самой оболочки: расхождение показывает, насколько модель груба для этого тела.\n\nОболочка должна быть замкнута: у незамкнутой внутренности нет.':
        'Selects the features that fell into a closed shell and computes a summary over them.\n\nThat is how reserves are obtained: a block model, the shell of an ore body or of a mined-out zone, and out come the volume, the tonnage and the volume-weighted grade of the selection. Selecting the outside gives the remainder without building a difference of bodies.\n\nNot only points can be selected. Lines and polygons with height go the same way: holes that pierced the body, traces of workings, shells of other bodies.\n\nA point counts as inside by the parity rule: a ray is sent up from it, and if the shell is crossed an odd number of times the point is inside. No cells are needed for that, and the answer comes out exact rather than to within a cell, as with the boolean operations.\n\nFor lines and polygons the vertices are looked at. A segment that goes right through the body between two of its own vertices is not caught by vertices - the sampling step along is there for that.\n\nThe volume of the selected blocks is checked against the volume of the shell itself: the difference shows how coarse the model is for this body.\n\nThe shell must be closed: one that is not has no inside.',
    'Сторона ячейки. Она и задаёт точность: ошибка идёт по площади поверхности и убывает вместе с ячейкой вдвое на каждую половину. На кубе в десять метров ячейка 0.5 м дала ошибку объёма 5 процентов, 0.25 м - два с половиной, 0.1 м - попала точно. Память растёт кубом, поэтому мельче нужного не берите.':
        'The side of the cell. It sets the accuracy: the error follows the surface area and halves with every halving of the cell. On a ten-metre cube a cell of 0.5 m gave a volume error of 5 per cent, 0.25 m two and a half, 0.1 m landed exactly. The memory grows as a cube, so do not take it finer than needed.',

    'Объём по оболочке %.1f м3, по блокам %.1f м3, расхождение %+.1f процента. Оболочка считается точно, блоки - целыми ячейками: краевой блок либо весь внутри, либо весь снаружи. Расхождение больше нескольких процентов значит, что блок крупноват для этой оболочки.':
        'Volume over the shell %.1f m3, over the blocks %.1f m3, a difference of %+.1f per cent. The shell is computed exactly, the blocks as whole cells: a marginal block is either wholly inside or wholly outside. A difference of more than a few per cent means the block is too coarse for this shell.',
    'Тот же запас по объёму оболочки: руды %.0f т, металла %.0f т. Содержание тут от блоков, объём от геометрии, и это ближе к правде, когда блок крупный.':
        'The same reserve over the volume of the shell: %.0f t of ore, %.0f t of metal. The grade here comes from the blocks and the volume from the geometry, and that is closer to the truth when the block is coarse.',

    '2.12 Блоки внутри оболочки':
        '2.12 Blocks inside a shell',
    'Блоков всего %d, отобрано %d (%.1f процента).':
        'Blocks in all %d, selected %d (%.1f per cent).',
    'Блочная модель (точки)':
        'Block model (points)',
    'Не удалось создать слой отобранных блоков.':
        'The layer of selected blocks could not be created.',
    'Оболочка':
        'The shell',
    'Оболочка (полигоны с Z)':
        'The shell (polygons with Z)',
    'Оболочка не замкнута, рваных рёбер %d. У незамкнутой внутренности нет.':
        'The shell is not closed, %d torn edges. A shell that is not closed has no inside.',
    'Оболочка: граней %d, объём %.1f м3.':
        'The shell: %d faces, volume %.1f m3.',
    'Объём отобранного: %.1f м3.':
        'Volume of the selection: %.1f m3.',
    'Оставить то, что снаружи':
        'Keep what is outside',
    'Отобранные блоки':
        'Selected blocks',
    'Отобранные блоки со всеми своими полями. Сводка идёт в журнал.':
        'The selected blocks with all their own fields. The summary goes to the log.',
    'Плотность, т/м3 (0 - без тоннажа)':
        'Density, t/m3 (0 - no tonnage)',
    'Поле объёма блока':
        'Field of the block volume',
    'Поле содержания':
        'Field of the grade',
    'Содержание, взвешенное по объёму: %.3f.':
        'Grade weighted by volume: %.3f.',
    'Тоннаж металла: %.0f т.':
        'Tonnage of metal: %.0f t.',
    'Тоннаж руды: %.0f т.':
        'Tonnage of ore: %.0f t.',
    'Точек с высотой не нашлось. Блочная модель должна быть трёхмерной.':
        'No points with height were found. A block model must be three-dimensional.',
    'Блочная модель: точки-центроиды блоков. Их даёт 2.03 по кубу и 1.03 по гриду пласта. Годится и любой другой слой точек с высотой.':
        'A block model: the centroid points of the blocks. 2.03 gives them from a cube and 1.03 from a bed grid. Any other layer of points with height will do.',
    'Замкнутая оболочка, которой отбираются блоки: рудное тело, зона отработки, контур подсчёта. Такие даёт кнопка оболочек в окне просмотра, 2.04 и 2.11.':
        'A closed shell the blocks are selected by: an ore body, a mined-out zone, a block of reserves. The shells button in the viewer, 2.04 and 2.11 give such shells.',
    'Оставить то, что СНАРУЖИ оболочки. Так получают остаток после отработки, не строя вычитания тел.':
        'Keep what is OUTSIDE the shell. That is how the remainder after mining is obtained without building a difference of bodies.',
    'Плотность руды. С ней объём переводится в тонны, а содержание - в тоннаж металла.':
        'The density of the ore. With it the volume turns into tonnes and the grade into the tonnage of metal.',
    'Поле объёма блока. Без него считается только число блоков: объём по точкам взяться неоткуда.':
        'The field of the block volume. Without it only the number of blocks is counted: there is nowhere for a volume of points to come from.',
    'Поле объёма не задано: объём и тоннаж не считаются. У блочной модели из 2.03 и 1.03 это поле vol.':
        'The field of the volume is not set: the volume and the tonnage are not computed. In a block model from 2.03 and 1.03 that field is vol.',
    'Поле содержания. Среднее по отобранным блокам считается взвешенным по объёму, а не простым: блоки бывают разного размера, и простое среднее завышает мелкие.':
        'The field of the grade. The mean over the selected blocks is weighted by volume rather than plain: blocks come in different sizes, and a plain mean gives the small ones too much say.',
    'Отбирает блоки модели, попавшие внутрь замкнутой оболочки, и считает по ним сводку.\n\nТак получают запас: блочная модель, оболочка рудного тела или зоны отработки, и на выходе объём, тоннаж и средневзвешенное содержание отобранного. Обратный отбор даёт остаток, не строя вычитания тел.\n\nТочка считается внутри по правилу чётности: из неё вверх пускается луч, и если оболочка пересекается нечётное число раз, точка внутри. Ячейки для этого не нужны, и ответ выходит точный, а не с точностью до ячейки, как у булевых операций.\n\nСреднее содержание считается взвешенным по объёму блока. Простое среднее завышает мелкие блоки, а они в модели обычно краевые.\n\nОболочка должна быть замкнута: у незамкнутой внутренности нет.':
        'Selects the blocks of a model that fell inside a closed shell and computes a summary over them.\n\nThat is how reserves are obtained: a block model, the shell of an ore body or of a mined-out zone, and out come the volume, the tonnage and the volume-weighted grade of the selection. The reverse selection gives the remainder without building a difference of bodies.\n\nA point counts as inside by the parity rule: a ray is sent up from it, and if the shell is crossed an odd number of times the point is inside. No cells are needed for that, and the answer comes out exact rather than to within a cell, as with the boolean operations.\n\nThe mean grade is weighted by the volume of the block. A plain mean gives the small blocks too much say, and in a model those are usually the marginal ones.\n\nThe shell must be closed: one that is not has no inside.',

    'Порядок показа.\n1. Слой зарисовок в 3D-просмотр: контуры висят в пространстве наклонно, плановое положение разрезов нигде не задавалось - оно в самой геометрии.\n2. Инструмент 2.08, поле номера пласта bed, в «Дополнительно» включить обрезку каждого пласта по своим разрезам. В журнале 2.08 остановиться на трёх местах: контакт КрII и АБ проведён одной линией и склеивается; контакт АБ и В склеиваться НЕ должен, там пропласток; у пласта АБ контуров больше, чем плоскостей разреза - это линза внутри него, и границу тела она не трогает.\n3. Грид в сцену, режим «Тело пласта». КрII и АБ сходятся без щели, между АБ и В зазор настоящий. Пласт В занимает меньшую площадь: он выклинивается и на дальнюю сбойку не выходит.\n4. Снять обрезку по своим разрезам и построить ещё раз: пласт В расползётся на всю площадь. Это и есть граница доверия к модели, показанная наглядно.\n5. Инструмент 1.02 по гриду: объёмы должны сойтись с истинными выше, до десятых долей процента. Объём оболочки из кнопки сцены выйдет примерно на процент меньше: она идёт по центрам ячеек, а 1.02 считает ячейки целиком.\n6. Содержания: поля kcl и no это замер с шумом, kcl_truth и no_truth - та же модель без шума. Дальше 2.07 по полю kcl и проверка 2.05 с полем скважины hole: исключение по скважине меряет умение попасть между скважинами, а по одной пробе льстит модели в разы.\nЕсли объёмы разошлись сильно - проверьте, что поле «Только этот пласт» в 2.08 пустое: разными прогонами у каждого пласта выйдет свой охват и свой шаг.':
        'The order of the demonstration.\n1. The layer of drawings into the 3D viewer: the outlines hang in space at an angle, and the plan position of the sections was nowhere set - it is in the geometry itself.\n2. The tool 2.08, the field of the bed number bed, and in "Advanced" switch on the clipping of every bed by its own sections. In the log of 2.08 stop at three places: the contact of KrII and AB is drawn as one line and is glued; the contact of AB and V must NOT be glued, there is a parting there; bed AB has more outlines than section planes - that is a lens inside it, and it does not touch the boundary of the body.\n3. The grid into the scene, the "Bed body" mode. KrII and AB meet without a gap, between AB and V the gap is real. Bed V takes a smaller area: it pinches out and does not reach the far crosscut.\n4. Switch the clipping by own sections off and build again: bed V will spread over the whole area. That is the boundary of trust in the model, shown plainly.\n5. The tool 1.02 over the grid: the volumes must agree with the true ones above, to tenths of a per cent. The volume of the shell from the scene button will come out about one per cent smaller: it runs through the centres of the cells, while 1.02 counts whole cells.\n6. The grades: the fields kcl and no are the measurement with noise, kcl_truth and no_truth the same model without it. Then 2.07 over the field kcl and the check 2.05 with the hole field hole: leaving out a hole measures the ability to hit between the holes, while leaving out a single sample flatters the model several times over.\nIf the volumes differ a lot - check that the field "This bed only" in 2.08 is empty: in separate runs every bed gets its own extent and its own step.',

    '%s: граней %d, объём %.1f м3.':
        '%s: %d faces, volume %.1f m3.',
    '2.11 Булевы операции с оболочками':
        '2.11 Boolean operations on shells',
    'Булевы операции с оболочками': 'Boolean operations on shells',
    'Второе тело':
        'The second body',
    'Второе тело (полигоны с Z)':
        'The second body (polygons with Z)',
    'Вычитание (первое минус второе)':
        'Difference (the first minus the second)',
    'Граней вышло слишком много: укрупните ячейку.':
        'Too many faces came out: use a coarser cell.',
    'Действие':
        'Action',
    'Занято ячеек: %d, объём по ним %.1f м3.':
        'Cells occupied: %d, their volume %.1f m3.',
    'Куб %d x %d x %d, ячеек %d.':
        'Cube %d by %d by %d, %d cells.',
    'Не удалось создать слой результата.':
        'The result layer could not be created.',
    'Объединение':
        'Union',
    'Первое тело':
        'The first body',
    'Первое тело (полигоны с Z)':
        'The first body (polygons with Z)',
    'Пересечение':
        'Intersection',
    'Результат (тела)':
        'The result (bodies)',
    'Сторона ячейки, м':
        'Side of the cell, m',
    'Ячеек слишком много: %d. Память растёт кубом, укрупните ячейку.':
        'Too many cells: %d. The memory grows as a cube, use a coarser cell.',
    '%s: оболочка не замкнута, рваных рёбер %d. У незамкнутой внутренности нет, и определить, что внутри, нечем.':
        '%s: the shell is not closed, %d torn edges. A shell that is not closed has no inside, and there is nothing to tell what is within.',
    '%s: треугольников не нашлось. Нужен слой полигонов с высотой, какой даёт кнопка оболочек в окне просмотра.':
        '%s: no triangles were found. A layer of polygons with height is needed, of the kind the shells button in the viewer gives.',
    'Второе тело. Для вычитания это то, что вырезают из первого: отработанная камера, зона обводнения.':
        'The second body. For a difference this is what is cut out of the first: a mined-out chamber, a flooded zone.',
    'Вычитание оставляет от первого тела то, чего нет во втором. Объединение берёт оба, пересечение - только общую часть.':
        'A difference leaves of the first body what the second does not hold. A union takes both, an intersection only the common part.',
    'От результата не осталось ни одной ячейки. Для пересечения это значит, что тела не перекрываются, для вычитания - что второе поглотило первое.':
        'Not one cell is left of the result. For an intersection that means the bodies do not overlap, for a difference that the second swallowed the first.',
    'Первое тело: замкнутая оболочка из слоя полигонов с Z. Такие даёт кнопка оболочек в окне просмотра и инструмент 2.04.':
        'The first body: a closed shell from a layer of polygons with Z. The shells button in the viewer and the tool 2.04 give such layers.',
    'Сторона ячейки. Она и задаёт точность: ошибка идёт по площади поверхности и убывает вместе с ячейкой вдвое на каждую половину. На кубе в десять метров ячейка 0.5 м дала ошибку объёма 4 процента, 0.1 м - один процент. Память растёт кубом, поэтому мельче нужного не берите.':
        'The side of the cell. It sets the accuracy: the error follows the surface area and halves with every halving of the cell. On a ten-metre cube a cell of 0.5 m gave a volume error of 4 per cent, 0.1 m one per cent. The memory grows as a cube, so do not take it finer than needed.',
    'Тел: %d, объём по оболочкам %.1f м3. Точность ограничена ячейкой: ошибка идёт по площади поверхности и убывает вместе с ячейкой.':
        'Bodies: %d, volume over the shells %.1f m3. The accuracy is limited by the cell: the error follows the surface area and falls with the cell.',
    'Тела результата: полигоны с Z, объём каждого в атрибутах. Оболочка замкнута всегда, поэтому объём по ней считается.':
        'The bodies of the result: polygons with Z, the volume of each in the attributes. The shell is always closed, so the volume can be computed from it.',
    'Вычитает, объединяет и пересекает два тела.\n\nТак считают отработку: из оболочки рудного тела вычитают оболочку отработанной камеры и получают остаток запасов. Пересечение даёт то, что попало в зону, объединение - два тела как одно.\n\nРабота идёт не по сеткам, а по ячейкам: обе оболочки переводятся в занятость общего куба, операция выполняется над занятостью, и результат снова превращается в тело. Точная операция над сетками режет треугольники друг о друга и на касаниях регулярно даёт незамкнутый результат, по которому объём уже не взять.\n\nЦена этого решения: тело выходит ступенчатым, а точность ограничена ячейкой. Ошибка идёт по площади поверхности и убывает вместе с ячейкой: на кубе в десять метров ячейка 0.5 м дала ошибку объёма четыре процента, 0.1 м - один процент. Память при этом растёт кубом.\n\nОболочки на входе должны быть замкнуты: у незамкнутой внутренности нет, и определить, что внутри, нечем. Незамкнутая на входе - отказ с указанием объекта.':
        'Subtracts, unites and intersects two bodies.\n\nThis is how mining is accounted for: the shell of a mined-out chamber is subtracted from the shell of an ore body and the remaining reserves come out. An intersection gives what fell inside a zone, a union takes two bodies as one.\n\nThe work goes not over meshes but over cells: both shells are turned into the occupancy of a common cube, the operation is done over the occupancy, and the result is turned back into a body. An exact operation over meshes cuts triangles against each other and on touches regularly gives a result that is not closed, and no volume can be taken from it.\n\nThe price of this decision: the body comes out stepped, and the accuracy is limited by the cell. The error follows the surface area and falls with the cell: on a ten-metre cube a cell of 0.5 m gave a volume error of four per cent, 0.1 m one per cent. The memory meanwhile grows as a cube.\n\nThe shells on input must be closed: one that is not has no inside, and there is nothing to tell what is within. A shell that is not closed on input is refused with the object named.',

    '2.10 Поверхности по сечениям':
        '2.10 Surfaces from cross sections',
    'Грид %d x %d, ячейка %.2f м, уровней %d.':
        'Grid %d by %d, cell %.2f m, %d levels.',
    'Имя поверхности, если нужна одна. Пусто - все.':
        'The name of the surface if only one is wanted. Empty - all of them.',
    'Линии на разрезах (с Z)':
        'Lines on sections (with Z)',
    'Линий с высотой не нашлось.':
        'No lines with height were found.',
    'Линий: %d, поверхностей: %d.':
        'Lines: %d, surfaces: %d.',
    'Обрезать каждую поверхность по своим сечениям':
        'Clip every surface by its own sections',
    'Поверхности (грид)':
        'Surfaces (grid)',
    'Поверхность %s на гриде: %.2f .. %.2f м.':
        'Surface %s on the grid: %.2f .. %.2f m.',
    'Поверхность %s: маска не накрыла ни одной ячейки грида.':
        'Surface %s: the mask covered no cell of the grid.',
    'Поверхность %s: обрезано маской, осталось %.1f процента ячеек.':
        'Surface %s: clipped by the mask, %.1f percent of the cells are left.',
    'Поверхность %s: сечений %d, точек %d, отметки %.2f .. %.2f м.':
        'Surface %s: %d sections, %d points, marks %.2f .. %.2f m.',
    'Поле имени поверхности':
        'Field of the surface name',
    'Поле имени поверхности в маске (пусто - маска общая)':
        'Field of the surface name in the mask (empty - one mask for all)',
    'Поле, по которому полигон маски привязан к поверхности. Полигон с пустым значением обрезает все.':
        'The field that ties a mask polygon to a surface. A polygon with an empty value clips them all.',
    'Только эта поверхность (пусто - все)':
        'This surface only (empty - all)',
    'Шаг грида от данных: %.2f м.':
        'Grid cell from the data: %.2f m.',
    'поверхность':
        'surface',
    'Уровней в мультисеточном приближении. Мало уровней - гладкая поверхность, много - она ближе к отметкам на сечениях.':
        'Levels in the multilevel approximation. Few levels give a smooth surface, many bring it closer to the marks on the sections.',
    'Запас наружу от маски. Поверхность обычно продолжается за крайнее сечение, и обрезка ровно по нему срезала бы то, что в данных есть.':
        'A margin outwards from the mask. A surface usually continues beyond the outermost section, and clipping exactly along it would cut away what the data do hold.',
    'Каналов: %d, по одному на поверхность. Разность двух каналов и есть объём работ: где пересыпали, где недосыпали.':
        'Bands: %d, one per surface. The difference of two bands is the volume of the works: where too much was filled and where too little.',
    'Линий без высоты: %d, они пропущены. Разрез должен быть трёхмерным: у чертёжного разреза настоящих отметок нет.':
        'Lines without height: %d, they are skipped. A section must be three-dimensional: a drawn section has no real marks.',
    'Многоканальный грид: канал на поверхность, в порядке имён. Разность двух каналов и есть объём работ: где пересыпали, где недосыпали.':
        'A multiband grid: a band per surface, in the order of the names. The difference of two bands is the volume of the works: where too much was filled and where too little.',
    'Обрезать каждую поверхность по площади её СОБСТВЕННЫХ сечений: выпуклая оболочка её точек плюс запас. Проектная насыпь за последним профилем не задана, и продолжать её туда - выдумка.':
        'Clip every surface by the area of its OWN sections: the convex hull of its points plus the margin. The designed embankment is not defined beyond the last profile, and continuing it there is invention.',
    'Поверхность %s: сечения сошлись не меньше чем в %d местах, отметки расходятся до %.2f м, наибольшее в точке %.2f, %.2f.':
        'Surface %s: the sections meet in at least %d places, the marks disagree by up to %.2f m, the largest at the point %.2f, %.2f.',
    'Поле имени поверхности. Каждая поверхность даёт свой канал в гриде: так одним прогоном собираются кровля и подошва, проект и факт, несколько горизонтов сразу. Пусто - все линии считаются одной поверхностью.':
        'Field of the surface name. Every surface gives its own band in the grid: that way a roof and a floor, a design and a survey, or several horizons are built in one run. Empty - all the lines count as one surface.',
    'Слой линий на разрезах: линии с настоящими Z. Поперечный профиль насыпи, след разлома, граница пачки - всё, что нарисовано на разрезе одной линией, а не кольцом. Положение разрезов берётся из самой геометрии, по вершинам, и нигде не спрашивается. Плоский чертёжный разрез не годится: у него X и Y это координаты на листе, а отметок нет вовсе.':
        'A layer of lines on sections: lines with real Z. A cross profile of an embankment, the trace of a fault, the boundary of a member - anything drawn on a section as one line rather than a ring. The position of the sections is taken from the geometry itself, from the vertices, and is asked for nowhere. A flat drawn section is no good: its X and Y are coordinates on the sheet, and there are no marks at all.',
    'Слой полигонов, которым обрезается результат. Между сечениями данных нет, и поверхность там идёт туда, куда её провела интерполяция: маской задаётся, докуда этому верить.':
        'A polygon layer the result is clipped by. Between the sections there is no data, and the surface goes where the interpolation drew it: the mask says how far to trust that.',
    'Строит поверхности по линиям, нарисованным на разрезах.\n\nЛиния на разрезе это одна поверхность, а не тело: разбирать её на кровлю и подошву не надо, каждая вершина уже готовая точка в пространстве. Кольцами и телами занимается 2.08.\n\nТак собирают проектную поверхность по поперечным профилям, плоскость разлома по его следам на серии разрезов, горизонт по границе пачки. Разность двух каналов даёт объём работ: где пересыпали, где недосыпали.\n\nПоложение сечений в пространстве берётся из самой геометрии, по вершинам линий. Задавать их отдельно не надо. Плоский чертёжный разрез не годится: у него нет настоящих отметок.\n\nПеред подгонкой снимается плоский тренд: без этого ошибка метода растёт вместе с самой отметкой, а не с её разбросом.\n\nГде сечения пересекаются, отметки на них должны сойтись. Расхождение считается и печатается в журнал вместе с координатами места, где оно наибольшее.':
        'Builds surfaces from the lines drawn on sections.\n\nA line on a section is one surface, not a body: it need not be split into a roof and a floor, every vertex is already a point in space. Rings and bodies are the business of 2.08.\n\nThis is how a designed surface is put together from cross profiles, a fault plane from its traces on a series of sections, a horizon from the boundary of a member. The difference of two bands gives the volume of the works: where too much was filled and where too little.\n\nThe position of the sections is taken from the geometry itself, from the vertices of the lines. They need not be given separately. A flat drawn section is no good: it has no real marks.\n\nBefore the fitting a flat trend is removed: without it the error of the method grows with the mark itself rather than with its spread.\n\nWhere the sections cross, the marks on them must agree. The disagreement is counted and goes to the log together with the coordinates of the place where it is largest.',

    '2.09 Демонстрационная выработка (демо)':
        '2.09 A demonstration drift (demo)',
    'Борозды по мощности':
        'Grooves across the thickness',
    'Борозды по мощности (демо)':
        'Grooves across the thickness (demo)',
    'Борозды по мощности пласта на бортах: интервалы с содержаниями.':
        'Grooves across the thickness of a bed on the walls: intervals with grades.',
    'Выработка положена от начала координат: задайте охват, чтобы поставить её на своё место.':
        'The drift is placed from the origin: set the extent to put it where it belongs.',
    'Длина пробы в скважине и шаг борозды по мощности. Проба длиннее мощности пласта пропустит его между замерами.':
        'The length of a sample in a hole and the step of a groove across the thickness. A sample longer than the bed will miss it between the measurements.',
    'Длина штрека, м':
        'Length of the drift, m',
    'Длина штрека. От неё зависит, сколько площади остаётся между бортами и сбойками - то самое место, где данных нет и работает интерполяция.':
        'The length of the drift. It decides how much area is left between the walls and the crosscuts - the very place where there is no data and the interpolation works.',
    'Доля логнормального шума опробования. Ноль даёт данные без шума: на них видна сама модель, а не разброс.':
        'The share of lognormal sampling noise. Zero gives data without noise: on them the model itself is visible rather than the scatter.',
    'Зарисовки бортов':
        'Wall drawings',
    'Зарисовки бортов (полигоны с Z)':
        'Wall drawings (polygons with Z)',
    'Зарисовки бортов: полигоны с настоящими Z, вход для 2.08.':
        'Wall drawings: polygons with real Z, the input for 2.08.',
    'Зарисовок: %d, бортов %d. Проб в скважинах: %d. Интервалов в бороздах: %d.':
        'Drawings: %d on %d walls. Samples in the holes: %d. Intervals in the grooves: %d.',
    'Истинный объём пласта %s на площади %.0f x %.0f м: %.0f м3.':
        'The true volume of bed %s over an area of %.0f by %.0f m: %.0f m3.',
    'Куда положить выработку. Пусто означает взять охват окна вида: пример ляжет туда, куда вы смотрите.':
        'Where to put the drift. Empty means the extent of the map view: the example lands where you are looking.',
    'Нарисовать внутри пласта АБ линзу тем же номером пласта. Границу тела она трогать не должна, и это как раз проверяется.':
        'Draw a lens inside bed AB under the same bed number. It must not touch the boundary of the body, and that is exactly what is being checked.',
    'Нарисовать линзу внутри пласта АБ':
        'Draw a lens inside bed AB',
    'Не удалось создать слой зарисовок.':
        'The layer of drawings could not be created.',
    'Одно и то же зерно даёт один и тот же набор. С ним сравнивают методы на неизменных данных.':
        'The same seed gives the same set. With it the methods are compared on unchanged data.',
    'Охват (куда положить выработку)':
        'Extent (where to put the drift)',
    'Пласт %s на борт «%s» не выходит: выклинился.':
        'Bed %s does not reach the wall "%s": it has pinched out.',
    'Постройте тело инструментом 2.08 по слою зарисовок и сравните объём из 1.02 с этими числами. Содержания проверяются полями kcl_truth и no_truth: это модель без шума.':
        'Build the body with 2.08 from the layer of drawings and compare the volume from 1.02 with these numbers. The grades are checked against the kcl_truth and no_truth fields: that is the model without noise.',
    'Пробы скважин':
        'Samples of the holes',
    'Пробы скважин веера: точки с содержаниями, вход для 2.06 и 2.07.':
        'Samples of the fan holes: points with grades, the input for 2.06 and 2.07.',
    'Сбоек поперёк':
        'Crosscuts across',
    'Сбоек поперёк штрека. Каждая даёт ещё пару бортов, и на их пересечениях с бортами штрека отметки обязаны сойтись. Без сбоек проверять сходимость не на чем.':
        'Crosscuts across the drift. Each gives another pair of walls, and where they cross the walls of the drift the elevations must agree. Without crosscuts there is nothing to check that on.',
    'Ширина выработки, м':
        'Width of the working, m',
    'Ширина выработки: расстояние между бортами. Два борта дают параллельные разрезы в двух метрах друг от друга.':
        'The width of the working: the distance between the walls. Two walls give parallel sections a couple of metres apart.',
    'линза':
        'lens',
    'пласт':
        'bed',
    'Допуск, в пределах которого подошва верхнего пласта и кровля нижнего считаются одной поверхностью и строятся один раз. Две независимо построенные поверхности между разрезами расходятся, и в модели встаёт щель или нахлёст, которых на разрезе нет. Пять сантиметров по умолчанию не от скромности: пробы двух пластов ложатся вдоль борта в разные места, и на падающем пласте одно это даёт полтора сантиметра расхождения. Это ниже любого пропластка и выше шума опробования. Ноль отключает склейку: тогда каждая поверхность своя.':
        'The tolerance within which the floor of the upper bed and the roof of the lower one count as one surface and are built once. Two surfaces built independently drift apart between the sections, and the model gets a gap or an overlap that the section does not have. Five centimetres by default is not modesty: the samples of two beds land in different places along the wall, and on a dipping bed that alone gives a centimetre and a half of disagreement. That is below any parting and above the sampling noise. Zero switches the gluing off: then every surface is its own.',
    'Создаёт калийную выработку с зарисовками бортов, скважинами веера и бороздами.\n\nПласты и содержания заданы формулами, шум опробования добавляется отдельно, поэтому у набора есть известный ответ. Истинные объёмы пластов печатаются в журнал: постройте тело инструментом 2.08 и сравните.\n\nВыработка - штрек со сбойками поперёк. Два борта штрека дают параллельные разрезы, сбойки дают пересечения, где отметки обязаны сойтись, а между ними остаётся площадь, которую заполняет интерполяция.\n\nПластов три: КрII, АБ и В. В набор нарочно заложены случаи, на которых модель и спотыкается. Подошва КрII и кровля АБ проведены одной линией - склейка контактов должна узнать их и построить одной поверхностью. Между АБ и В лежит пропласток, и контакта там нет. Внутри АБ нарисована линза тем же номером пласта - границу тела она трогать не должна. Пласт В выклинивается и на дальнюю сбойку не выходит вовсе, поэтому без обрезки по своим разрезам его растянет на всю площадь.\n\nСодержаний два, KCl и нерастворимый остаток. Они связаны обратно: где сильвина больше, остатка меньше. На паре каналов видно, как в гриде живут несколько параметров сразу.':
        'Creates a potash working with drawings of the walls, fan holes and grooves.\n\nThe beds and the grades are set by formulas, the sampling noise is added separately, so the set has a known answer. The true volumes of the beds are printed to the log: build the body with 2.08 and compare.\n\nThe working is a drift with crosscuts across it. Two walls of the drift give parallel sections, the crosscuts give intersections where the elevations must agree, and between them an area is left for the interpolation to fill.\n\nThere are three beds: KrII, AB and V. The set deliberately holds the cases the model stumbles on. The floor of KrII and the roof of AB are drawn as one line - the contact gluing must recognise them and build one surface. Between AB and V there is a parting, and no contact there. Inside AB a lens is drawn under the same bed number - it must not touch the boundary of the body. Bed V pinches out and does not reach the far crosscut at all, so without clipping by its own sections it will be stretched over the whole area.\n\nThere are two grades, KCl and the insoluble residue. They are tied in reverse: where there is more sylvite there is less residue. On a pair of bands it is visible how several parameters live in one grid at once.',

    'Система координат местная (%s), пересчёт не делается: '
    'у неё нет привязки к земле. Задайте слою и проекту одну '
    'систему, если они в разных.':
        'The coordinate system is a local one (%s), so no '
        'reprojection is done: it has no tie to the earth. Give the '
        'layer and the project the same system if they differ.',
    'не задана': 'not set',
    'Грид пластов показывается вертикальным разрезом '
    'по выбранной линии: сквозь всю пачку сразу, с кровлей '
    'и подошвой каждого пласта. Это чертёж разреза, '
    'поставленный в сцену, а не поверхность, натянутая на линию. '
    'Линия берётся та же, что и для обрезки.':
        'A grid of beds is shown as a vertical section along the '
        'chosen line: through the whole stack at once, with the '
        'roof and the floor of every bed. It is the section drawing '
        'set into the scene, not a surface stretched over the line. '
        'The line is the same one used for clipping.',
    'Коридор строится по линии, а выбран слой с полигонами. '
    'Поставьте «Что оставить» на внутренность или наружное, '
    'либо выберите линейный слой.':
        'A corridor is built along a line, and a polygon layer was '
        'chosen. Set «What to keep» to the inside or the outside, '
        'or choose a line layer.',
    'Выбран линейный слой: у линии нет внутренности. Поставьте '
    '«Что оставить» на коридор вдоль линии.':
        'A line layer was chosen: a line has no inside. Set «What '
        'to keep» to a corridor along the line.',
    'Забор %s не построен: линия мимо данных.':
        'The fence %s was not built: the line misses the data.',
    'Забор %s: пластов %d, граней %d.':
        'Fence %s: %d beds, %d faces.',
    ' У %d тел объём вышел больше их габарита - это сбой счёта, '
    'и он не записан.':
        ' For %d bodies the volume came out larger than their own '
        'bounding box - that is a failure of the computation, and '
        'it was not written.',
    'Контуром или линией': 'By an outline or a line',
    'Что оставить': 'What to keep',
    'Сверху и снизу (растры)': 'Above and below (rasters)',
    'По маске (растр)': 'By a mask (raster)',
    'Маска и заборы': 'Mask and fences',
    'Показать заборами по линии': 'Show as fences along the line',
    'Маска %s не прочиталась.': 'The mask %s could not be read.',
    'Обрезка по контуру или линии: остаётся то, что внутри. '
    'Годится любой полигональный слой проекта, а также '
    'нарисованное прямо в сцене - его можно сохранить слоем '
    'кнопкой на плашке и выбрать здесь.':
        'Clipping by an outline or a line: what is inside stays. Any '
        'polygon layer of the project will do, as will something '
        'drawn in the scene itself - save it as a layer with the '
        'toolbar button and choose it here.',
    'Что оставить от контура: внутренность, наружное или коридор '
    'вдоль линии заданной полуширины.':
        'What to keep of the outline: the inside, the outside, or a '
        'corridor of the given half-width along the line.',
    'Верхняя поверхность отсечки: всё выше неё не показывается. '
    'Растр, а не отметка: кровля меняется по площади.':
        'The upper clipping surface: everything above it is not '
        'shown. A raster, not an elevation: a roof changes over the '
        'area.',
    'Нижняя поверхность отсечки: всё ниже неё не показывается.':
        'The lower clipping surface: everything below it is not '
        'shown.',
    'Растр-маска: тело остаётся там, где значение не меньше '
    'порога. Полигон задаёт границу линией, а маска - площадью: '
    'так удобнее, когда границу посчитал инструмент, а не рисовал '
    'человек.':
        'A raster mask: the body stays where the value is not less '
        'than the threshold. A polygon gives the boundary as a line, '
        'a mask as an area: that is handier when the boundary was '
        'computed by a tool rather than drawn by hand.',
    'Порог маски: что не меньше - внутри. Пропуск в маске '
    'считается «снаружи».':
        'The threshold of the mask: not less means inside. A gap in '
        'the mask counts as outside.',
    'В режиме тела пласта это ПЕРВЫЙ канал пары: за ним идёт '
    'подошва, дальше следующая пара. Грид пластов показывается '
    'всеми парами сразу, а этот канал говорит, с какого пласта '
    'начать.':
        'In bed-body mode this is the FIRST band of a pair: the floor '
        'follows it, then the next pair. A grid of beds is shown by '
        'all its pairs at once, and this band says which bed to '
        'start from.',
    'Тело пласта %s: пар каналов %d.':
        'Bed body %s: %d pairs of bands.',
    '%s пласта %s':
        '%s of bed %s',
    '2.08 Пласты по разрезам':
        '2.08 Beds from sections',
    'Грид %d x %d, ячейка %.1f м, уровней %d.':
        'Grid %d x %d, cell %.1f m, %d levels.',
    'Грид пластов':
        'Grid of the beds',
    'Каналов: %d, по кровле и подошве на пласт. Сцена показывает такой грид '
    'телом пласта, 1.02 и 1.03 считают по нему мощность, блоки и объёмы.':
        '%d bands, a roof and a floor per bed. The scene shows such a grid as'
        ' a bed body, and 1.02 and 1.03 compute the thickness, the blocks and'
        ' the volumes from it.',
    'Многоканальный грид: на каждый пласт кровля и подошва, в порядке '
    'номеров. Сцена показывает такой грид телом пласта, 1.02 считает по нему '
    'мощность, 1.03 - блоки и объёмы.':
        'A multiband grid: a roof and a floor per bed, in order of the '
        'numbers. The scene shows such a grid as a bed body, 1.02 computes '
        'the thickness from it and 1.03 the blocks and the volumes.',
    'Ни одного пласта не построено.':
        'Not a single bed was built.',
    'Пласт %s: кровлю и подошву не разобрать.':
        'Bed %s: the roof and the floor cannot be told apart.',
    'Пласт %s: местами подошва выше кровли. Там мощность отрицательна, и '
    'объём по ней считать нельзя.':
        'Bed %s: in places the floor is above the roof. The thickness there '
        'is negative and no volume can be computed from it.',
    'Пласт %s: мощность по площади %.2f .. %.2f м.':
        'Bed %s: thickness over the area %.2f .. %.2f m.',
    'Допуск склейки контактов, м':
        'Contact gluing tolerance, m',
    'Допуск, в пределах которого подошва верхнего пласта и кровля нижнего '
    'считаются одной поверхностью и строятся один раз. Две независимо '
    'построенные поверхности между разрезами расходятся, и в модели встаёт '
    'щель или нахлёст, которых на разрезе нет. Ноль отключает склейку: '
    'тогда каждая поверхность своя.':
        'The tolerance within which the floor of the upper bed and the roof '
        'of the lower one count as one surface and are built once. Two '
        'surfaces built independently drift apart between the sections, and '
        'the model gets a gap or an overlap that the section does not have. '
        'Zero switches the gluing off: then every surface is its own.',
    'Порядок пластов сверху вниз: %s.':
        'The beds from the top down: %s.',
    'Контакт пластов %s и %s: общих мест не нашлось, поверхности строятся '
    'порознь. Контуры нарисованы в разных местах плана дальше шага '
    'опробования.':
        'The contact of beds %s and %s: no shared places were found, the '
        'surfaces are built separately. The contours are drawn in different '
        'places of the plan, further apart than the sampling step.',
    'Контакт пластов %s и %s: на разрезах расходится до %.3f м, '
    'наибольшее в точке %.2f, %.2f.':
        'The contact of beds %s and %s: on the sections it differs by up to '
        '%.3f m, the largest at the point %.2f, %.2f.',
    'Контакт пластов %s и %s строится одной поверхностью: расхождение '
    'в пределах допуска %.3f м.':
        'The contact of beds %s and %s is built as one surface: the '
        'difference is within the tolerance of %.3f m.',
    'Контакт пластов %s и %s больше допуска %.3f м, поверхности строятся '
    'порознь. Между разрезами они разойдутся, и в модели встанет щель '
    'или нахлёст.':
        'The contact of beds %s and %s exceeds the tolerance of %.3f m, the '
        'surfaces are built separately. Between the sections they will drift '
        'apart, and the model will get a gap or an overlap.',
    'Поле номера пласта в маске (пусто - маска общая)':
        'Field of the bed number in the mask (empty - one mask for all)',
    'Обрезать каждый пласт по своим разрезам':
        'Clip every bed by its own sections',
    'Поле, по которому полигон маски привязан к пласту. Пригодится, когда '
    'у одного пласта разрезы короче, чем у соседних, и обрезать его надо '
    'иначе. Полигон с пустым значением обрезает все пласты.':
        'The field that ties a mask polygon to a bed. It helps when one bed '
        'has shorter sections than its neighbours and has to be clipped '
        'differently. A polygon with an empty value clips every bed.',
    'Обрезать каждый пласт по площади его СОБСТВЕННЫХ разрезов: выпуклая '
    'оболочка его проб плюс запас. За её пределами пласт не наблюдали, '
    'и рисовать его там - выдумка. Пласт, встреченный на трёх стенках '
    'из четырёх, перестанет растягиваться на всю площадь.':
        'Clip every bed by the area of its OWN sections: the convex hull of '
        'its samples plus the margin. Beyond it the bed was not observed, '
        'and drawing it there is invention. A bed met on three walls out of '
        'four will stop stretching over the whole area.',
    'Пласт %s: обрезано маской, осталось %.1f процента ячеек.':
        'Bed %s: clipped by the mask, %.1f percent of the cells are left.',
    'Пласт %s: маска не накрыла ни одной ячейки грида. Обычно это разные '
    'системы координат у маски и у контуров либо маска в стороне '
    'от участка.':
        'Bed %s: the mask covered no cell of the grid. Usually the mask and '
        'the contours are in different coordinate systems, or the mask lies '
        'away from the area.',
    'Маска области (полигоны, необязательно)':
        'Area mask (polygons, optional)',
    'Запас наружу от маски, м':
        'Margin outwards from the mask, m',
    'Слой полигонов, которым обрезается результат. За его пределами грида '
    'не будет вовсе. Между разрезами данных нет, и поверхность там идёт '
    'туда, куда её провела интерполяция: маской задаётся, докуда этому '
    'верить. Обычно это контур выработки, шурфа или подсчётного блока. '
    'Пусто - грид на весь охват контуров.':
        'A polygon layer the result is clipped by. Outside it there is no '
        'grid at all. Between the sections there are no data, and the '
        'surface goes where the interpolation drew it: the mask says how '
        'far to trust that. Usually it is the outline of a working, a pit '
        'or a block. Empty - the grid covers the whole extent of the '
        'contours.',
    'Запас наружу от маски. Пласт обычно продолжается за контур выработки, '
    'и обрезка ровно по нему срезала бы то, что есть в данных.':
        'A margin outwards from the mask. The bed usually continues beyond '
        'the outline of a working, and clipping exactly along it would cut '
        'away what the data do hold.',
    'Маска не дала ни одного кольца, обрезки не будет.':
        'The mask yielded no ring at all, there will be no clipping.',
    'Маска не накрыла ни одной ячейки грида. Обычно это разные системы '
    'координат у маски и у контуров либо маска в стороне от участка.':
        'The mask covered no cell of the grid. Usually the mask and the '
        'contours are in different coordinate systems, or the mask lies '
        'away from the area.',
    'Обрезано маской: осталось %.1f процента ячеек. За её пределами грида '
    'нет: между разрезами данных нет, и маской задано, докуда поверхности '
    'верить.':
        'Clipped by the mask: %.1f percent of the cells are left. Outside '
        'it there is no grid: between the sections there are no data, and '
        'the mask says how far to trust the surfaces.',
    'Пласт %s: контуров %d на %d плоскостях разреза. Вложенные контуры '
    'разобраны по внешней границе: кровля по самому верхнему, подошва '
    'по самому нижнему.':
        'Bed %s: %d outlines on %d section planes. The nested outlines are '
        'taken by the outer boundary: the roof from the topmost, the floor '
        'from the lowest.',
    'Пласт %s: точек %d, мощность на разрезах %.2f .. %.2f м.':
        'Bed %s: %d points, thickness on the sections %.2f .. %.2f m.',
    'Пласт %s, %s: разрезы сошлись не меньше чем в %d местах, отметки '
    'расходятся до %.2f м, наибольшее в точке %.2f, %.2f.':
        'Bed %s, %s: the sections meet in at least %d places, the marks '
        'disagree by up to %.2f m, the largest at the point %.2f, %.2f.',
    'Пласт %s, %s: расхождение больше наименьшей мощности пласта. '
    'Интерполяция усреднит его молча, и модель выйдет правдоподобной '
    'и неверной.':
        'Bed %s, %s: the disagreement is larger than the smallest thickness '
        'of the bed. The interpolation will average it silently, and the '
        'model will come out plausible and wrong.',
    'Поле номера пласта. Каждый пласт даёт в гриде два канала: кровлю и '
    'подошву.':
        'The field of the bed number. Every bed gives two bands in the grid: '
        'a roof and a floor.',
    'Слой контуров на разрезах: полигоны с настоящими Z. Положение разрезов '
    'берётся из самой геометрии, по вершинам контура, и нигде не '
    'спрашивается. Плоский чертёжный разрез не годится: у него X и Y это '
    'координаты на листе, а отметок нет вовсе. Тип геометрии должен быть '
    'PolygonZ или MultiPolygonZ.':
        'A layer of outlines on sections: polygons with real Z. The position '
        'of the sections is taken from the geometry itself, from the vertices'
        ' of the outline, and is never asked for. A flat drawn section is no '
        'good: its X and Y are coordinates on the sheet and there are no '
        'elevations at all. The geometry type must be PolygonZ or '
        'MultiPolygonZ.',
    'Строит грид пластов по контурам, нарисованным на разрезах.\n\nКаждое '
    'кольцо идёт по кровле вперёд и по подошве назад, поэтому из него берутся'
    ' две поверхности. Они интерполируются по площади мультисеточными '
    'B-сплайнами, и пространство между разрезами заполняется.\n\nПоложение '
    'разрезов в пространстве берётся из самой геометрии, по вершинам '
    'контуров. Задавать линии разрезов отдельно не надо. Плоский чертёжный '
    'разрез не годится: у него нет настоящих отметок.\n\nНа выходе '
    'многоканальный грид: на каждый пласт кровля и подошва. Такой грид сцена '
    'показывает телом пласта, а 1.02 и 1.03 считают по нему мощность, блоки и'
    ' объёмы.\n\nПодошва верхнего пласта и кровля нижнего это одна граница, '
    'если геолог провёл их одной линией. Такая граница строится один раз '
    'по обоим наборам точек: построенные порознь, они между разрезами '
    'расходятся, и в модели встаёт щель или нахлёст, которых на разрезе нет. '
    'Порог склейки задаётся допуском.\n\nМаска области обрезает результат: '
    'между разрезами данных нет, и ею задаётся, докуда поверхностям '
    'верить.\n\nЕсли граница пласта на плане известна вместе с отметками, '
    'её подают контуром на плане. На нём кровля и подошва сходятся, и пласт '
    'к нему выклинивается. Маска так не умеет: у её края тело уходит вниз '
    'отвесной стенкой.\n\nМежду разрезами поверхность идёт так, как её провела '
    'интерполяция: данных там нет. Где разрезы пересекаются, отметки на них '
    'должны сойтись. Расхождения считаются и печатаются в журнал вместе '
    'с координатами места, где они наибольшие: с одним числом искать '
    'съехавшую вершину негде.':
        'Builds a grid of beds from the outlines drawn on sections.\n\nEvery '
        'ring runs along the roof one way and along the floor back, so two '
        'surfaces are taken from it. They are interpolated over the area with'
        ' multilevel B-splines, and the space between the sections is '
        'filled.\n\nThe position of the sections is taken from the geometry '
        'itself, from the vertices of the outlines. The lines of the sections'
        ' need not be given separately. A flat drawn section is no good: it '
        'has no real elevations.\n\nThe output is a multiband grid: a roof '
        'and a floor per bed. The scene shows such a grid as a bed body, and '
        '1.02 and 1.03 compute the thickness, the blocks and the volumes from'
        ' it.\n\nThe floor of the upper bed and the roof of the lower one '
        'are one and the same boundary if the geologist drew them as one '
        'line. Such a boundary is built once from both sets of points: built '
        'separately, they drift apart between the sections, and the model '
        'gets a gap or an overlap that the section does not have. The '
        'threshold of the gluing is set by the tolerance.\n\nThe area mask '
        'clips the result: between the sections there is no data, and the '
        'mask says how far to trust the surfaces.\n\nIf the boundary of '
        'the bed on the plan is known together with its elevations, it is '
        'given as the outline on the plan. The roof and the floor meet on '
        'it, and the bed pinches out towards it. The mask cannot do that: '
        'at its edge the body drops down as a vertical wall.\n\nBetween the sections '
        'the surface goes where the interpolation put it: there is no data '
        'there. Where the sections cross, the elevations on them must agree. '
        'The disagreements are counted and go to the log together with the '
        'coordinates of the place where they are largest: with a number '
        'alone there is nowhere to look for the vertex that slipped.',
    'Уровней в мультисеточном приближении. Мало уровней - гладкая '
    'поверхность, много - она ближе к отметкам на разрезах.':
        'Levels in the multilevel approximation. Few levels give a smooth '
        'surface, many bring it closer to the elevations on the sections.',
    'Шаг грида от данных: %.1f м.':
        'Grid step from the data: %.1f m.',
    'Шаг грида по площади. Ноль берёт двухсотую долю охвата.':
        'The step of the grid over the area. Zero takes a two-hundredth of '
        'the extent.',
    'Шаг грида, м (0 - от данных)':
        'Grid step, m (0 means from the data)',
    '2.08 Куб по разрезам': '2.08 A cube from sections',
    'Куб пласта %s': 'Cube of bed %s',
    'Слой не открылся сам: %s': 'The layer did not open by itself: %s',
    'Папка для кубов по пластам': 'Folder for the per-bed cubes',
    'Задайте папку для кубов.': 'Give a folder for the cubes.',
    'Папка, куда лягут кубы: по файлу на пласт, cube_<номер>.tif. '
    'В каждом ноль это граница пласта, и каждый ставится в сцену '
    'изоповерхностью по нулю. Один файл на все пласты не годится: '
    'сцена читает куб целиком и пласты в нём не различит.':
        'The folder the cubes go into: one file per bed, cube_<number>.tif. '
        'In each of them zero is the boundary of the bed, and each '
        'goes into the scene as an isosurface at zero. One file for '
        'all the beds is no good: the scene reads a cube as a whole '
        'and will not tell the beds apart.',
    'Пласт %s: точек опробования %d, из них внутри контуров %d, '
    'шаг %.1f м.':
        'Bed %s: %d sampling points, %d of them inside the outlines, '
        'step %.1f m.',
    'Пласт %s: внутрь контуров не попала ни одна точка. Дело '
    'не в решётке: опробование не нашло внутренности. Проверьте, '
    'что контуры замкнуты и что у пласта есть мощность.':
        'Bed %s: not a single point fell inside the outlines. The '
        'lattice is not to blame: the sampling found no interior. '
        'Check that the outlines are closed and that the bed has '
        'a thickness.',
    'Папка не создана: %s': 'The folder was not created: %s',
    'Записан куб пласта %s: %s': 'Cube of bed %s written: %s',
    'Кубов записано: %d, по одному на пласт. Каждый ставится '
    'в сцену изоповерхностью по уровню ноль.':
        '%d cubes written, one per bed. Each goes into the scene as '
        'an isosurface at level zero.',
    'уровень %d': 'level %d',
    'Решётка %dx%dx%d, уровней %d: ячейка %.1f x %.1f x %.2f м, '
    'память %.0f МБ.':
        'Lattice %dx%dx%d, %d levels: cell %.1f x %.1f x %.2f m, '
        '%.0f MB.',
    'Решётке нужно больше двух гигабайт. Убавьте число уровней '
    'или увеличьте шаг опробования.':
        'The lattice needs more than two gigabytes. Reduce the '
        'number of levels or increase the sampling step.',
    'Пласт %s: куб %.3f .. %.3f.': 'Bed %s: cube %.3f .. %.3f.',
    'Пласт %s: ноль в кубе не встретился, тела не будет. Обычно '
    'это значит, что решётка крупнее пласта: убавьте шаг '
    'опробования или прибавьте уровней.':
        'Bed %s: zero never occurs in the cube, so there will be no '
        'body. Usually that means the lattice is coarser than the '
        'bed: reduce the sampling step or add levels.',
    'Точек очень много. Счёт займёт минуты: если это лишнее, '
    'увеличьте шаг опробования разреза.':
        'There are a great many points. The computation will take '
        'minutes: if that is more than you need, increase the '
        'sampling step on a section.',
    'Слой контуров на разрезах: полигоны с настоящими Z. Положение разрезов в'
    ' пространстве инструмент берёт из самой геометрии - по вершинам контура,'
    ' - и нигде не спрашивает. Плоский чертёжный разрез не годится: у него X '
    'и Y это координаты на листе, а не на местности, и отметок нет вовсе. В '
    'свойствах слоя тип геометрии должен быть PolygonZ или MultiPolygonZ. '
    'Такой даёт забор разреза из Isoliner либо своя оцифровка по трёхмерному '
    'разрезу.':
        'A layer of outlines on sections: polygons with real Z. The tool '
        'takes the position of the sections in space from the geometry '
        'itself, from the vertices of the outline, and never asks for it. A '
        'flat drawn section is no good: its X and Y are coordinates on the '
        'sheet, not on the ground, and there are no elevations at all. The '
        'geometry type must be PolygonZ or MultiPolygonZ. The section fence '
        'from Isoliner gives such a layer, as does your own digitising over a'
        ' three-dimensional section.',
    'Строит куб значений по контурам пластов, нарисованным на '
    'разрезах.\n\nКаждый контур лежит в своей вертикальной плоскости, и '
    'положение этой плоскости берётся из самой геометрии: по вершинам '
    'контура, у которых есть X, Y и Z. Задавать линии разрезов отдельно не '
    'надо.\n\nПлоскость каждого разреза размечается знаком: точке внутри '
    'контура плюс, снаружи минус. Интерполяция заполняет знаком весь объём '
    'между разрезами, и там, где поле меняет знак, проходит ноль. Этот ноль и'
    ' есть поверхность пласта: на самом разрезе он ложится на контур, а между'
    ' разрезами идёт туда, куда провела интерполяция.\n\nДальше куб читается '
    'сценой как изоповерхность, а тела и объёмы берутся кнопкой выгрузки '
    'оболочек.\n\nТочность решает частота разрезов, и никакой расчёт этого не'
    ' поправит: между двумя разрезами данных нет. На проверочном теле восемь '
    'разрезов дали ошибку объёма в два процента, четыре - двадцать '
    'один.\n\nГде разрезы пересекаются, границы на них должны сойтись. '
    'Расхождения считаются и печатаются в журнал: молча усреднив их, получишь'
    ' модель, которая выглядит правдоподобно и неверна.':
        'Builds a cube of values from the outlines of beds drawn on '
        'sections.\n\nEvery outline lies in its own vertical plane, and the '
        'position of that plane is taken from the geometry itself: from the '
        'vertices of the outline, which have X, Y and Z. The lines of the '
        'sections need not be given separately.\n\nThe plane of every section'
        ' is marked by sign: plus for a point inside the outline, minus '
        'outside. The interpolation fills the whole volume between the '
        'sections with that sign, and where the field changes sign it passes '
        'through zero. That zero is the surface of the bed: on the section '
        'itself it lies on the outline, and between the sections it goes '
        'where the interpolation put it.\n\nThe scene then reads the cube as '
        'an isosurface, and the bodies and volumes come from the shell export'
        ' button.\n\nThe accuracy is decided by how often the sections are '
        'spaced, and no computation can mend that: between two sections there'
        ' is no data. On a test body eight sections gave an error of two per '
        'cent in volume, four sections gave twenty-one.\n\nWhere the sections'
        ' cross, the boundaries on them must agree. The disagreements are '
        'counted and go to the log: averaging them silently gives a model '
        'that looks plausible and is wrong.',
    'Похоже, это слой оболочек, а не контуры на разрезах: %d '
    'полигонов, почти все треугольные. Инструменту нужны '
    'зарисовки пластов на разрезах - по контуру на пласт, а не '
    'грани готового тела.':
        'This looks like a layer of shells rather than outlines on '
        'sections: %d polygons, almost all of them triangles. The '
        'tool needs the beds drawn on sections - one outline per bed, '
        'not the faces of a finished body.',
    'Шаг куба по вертикали от данных: %.2f м.':
        'Cube step down the vertical from the data: %.2f m.',
    '%s уровень %d':
        '%s level %d',
    '2.09 Куб по разрезам':
        '2.09 A cube from sections',
    'Запас наружу от контура, где ставится минус. Без него интерполяция не '
    'знает, где тело кончается, и растянет его до края куба.':
        'The margin outside the outline where the minus is put. Without it '
        'the interpolation does not know where the body ends and stretches it'
        ' to the edge of the cube.',
    'Запас наружу от контура, м (0 - от шага)':
        'Margin outside the outline, m (0 means from the step)',
    'Контуров без высоты: %d, они пропущены. Разрез должен быть трёхмерным: у'
    ' чертёжного разреза настоящих отметок нет.':
        'Outlines without a height: %d, they were skipped. The section must '
        'be three-dimensional: a drawn section has no real elevations.',
    'Контуров с высотой не нашлось.':
        'No outlines with a height were found.',
    'Контуров: %d, пластов: %d.':
        'Outlines: %d, beds: %d.',
    'Контуры на разрезах (полигоны с Z)':
        'Outlines on sections (polygons with Z)',
    'Куб значений: ноль это граница пласта. Дальше он читается сценой как '
    'изоповерхность, а тела и объёмы берутся кнопкой выгрузки оболочек.':
        'A cube of values: zero is the boundary of the bed. The scene then '
        'reads it as an isosurface, and the bodies and volumes come from the '
        'shell export button.',
    'Номер пласта, если нужен один. Пусто - все.':
        'The number of the bed, if only one is wanted. Empty means all.',
    'Опробовать нечего: контуры лежат в одной плоскости.':
        'There is nothing to sample: the outlines lie in one plane.',
    'Пласт %s: разрезы расходятся в %d местах из %d общих. Там граница '
    'проведена по-разному, и она будет усреднена.':
        'Bed %s: the sections disagree in %d places out of %d shared ones. '
        'The boundary is drawn differently there and will be averaged.',
    'Пласт %s: точек %d.':
        'Bed %s: %d points.',
    'Пластов несколько, и каждый лёг своей стопкой каналов. Показывать их '
    'надо по одному: сцена читает куб целиком и пласты в нём не различит.':
        'There is more than one bed, and each went in as its own stack of '
        'bands. Show them one at a time: the scene reads the cube as a whole '
        'and will not tell the beds apart.',
    'Поле номера пласта':
        'The field of the bed number',
    'Поле номера пласта. Каждый номер считается отдельно и даёт свой канал в '
    'кубе: смешав пласты в один, получишь границу между ними там, где её нет.':
        'The field of the bed number. Every number is computed separately and'
        ' gives its own band in the cube: mixing the beds together puts a '
        'boundary where there is none.',
    'Слой контуров на разрезах: полигоны с настоящими Z. Такой даёт забор '
    'разреза из Isoliner либо своя оцифровка по чертежу.':
        'A layer of outlines on sections: polygons with real Z. The section '
        'fence from Isoliner gives one, as does your own digitising.',
    'Строит куб значений по контурам пластов, нарисованным на '
    'разрезах.\n\nПлоскость каждого разреза опробуется знаком: внутри контура'
    ' плюс, снаружи минус. Нулевой уровень куба и есть граница тела. Дальше '
    'куб читается сценой как изоповерхность, а тела и объёмы берутся кнопкой '
    'выгрузки оболочек.\n\nТочность решает частота разрезов, и никакой расчёт'
    ' этого не поправит: между двумя разрезами данных нет. На проверочном '
    'теле восемь разрезов дали ошибку объёма в два процента, четыре - '
    'двадцать один.\n\nГде разрезы пересекаются, границы на них должны '
    'сойтись. Расхождения считаются и печатаются в журнал: молча усреднив их,'
    ' получишь модель, которая выглядит правдоподобно и неверна.':
        'Builds a cube of values from the outlines of beds drawn on '
        'sections.\n\nThe plane of every section is sampled by sign: plus '
        'inside the outline, minus outside. The zero level of the cube is the'
        ' boundary of the body. The scene then reads the cube as an '
        'isosurface, and the bodies and volumes come from the shell export '
        'button.\n\nThe accuracy is decided by how often the sections are '
        'spaced, and no computation can mend that: between two sections there'
        ' is no data. On a test body eight sections gave an error of two per '
        'cent in volume, four sections gave twenty-one.\n\nWhere the sections'
        ' cross, the boundaries on them must agree. The disagreements are '
        'counted and go to the log: averaging them silently gives a model '
        'that looks plausible and is wrong.',
    'Только этот пласт (пусто - все)':
        'This bed only (empty means all)',
    'Уровней в мультисеточном приближении. Чем больше, тем ближе поверхность '
    'к контурам и тем больше памяти.':
        'Levels in the multilevel approximation. The more there are, the '
        'closer the surface follows the outlines and the more memory it '
        'takes.',
    'Шаг куба по вертикали. Ноль берёт от шага опробования.':
        'The cube step down the vertical. Zero takes it from the sampling '
        'step.',
    'Шаг куба по горизонтали. Ноль берёт от шага опробования.':
        'The cube step in plan. Zero takes it from the sampling step.',
    'Шаг опробования от данных: %.1f м.':
        'Sampling step from the data: %.1f m.',
    'Шаг опробования плоскости разреза. Мельче - точнее граница, но и точек '
    'больше. Ноль берёт от размера контуров.':
        'The step of sampling the plane of a section. Finer gives a more '
        'exact boundary but more points. Zero takes it from the size of the '
        'outlines.',
    'Шаг опробования разреза, м (0 - от данных)':
        'Sampling step on a section, m (0 means from the data)',
    'пласт':
        'bed',
    'О плагине…': 'About the plugin…',
    'О плагине': 'About the plugin',
    'Версия, ссылки, история изменений, журнал':
        'Version, links, changelog, log',
    'Версия %s': 'Version %s',
    'Исходный код': 'Source code',
    'Сообщить об ошибке': 'Report a bug',
    'Поддержать разработку': 'Support development',
    'История изменений': 'Changelog',
    'Руководство (PDF)': 'Manual (PDF)',
    'Журнал': 'Log',
    'Руководство не найдено.': 'The manual was not found.',
    'Журнал ещё не заведён.': 'No log has been started yet.',
    'Выгрузить сцену в файл: GLB, STL или OBJ':
        'Export the scene to a file: GLB, STL or OBJ',
    'glTF (*.glb);;STL (*.stl);;OBJ (*.obj)':
        'glTF (*.glb);;STL (*.stl);;OBJ (*.obj)',
    'Вращать сцену (ещё раз - остановить)':
        'Spin the scene (again to stop)',
    'Снять оборот кадрами PNG': 'Capture a turn as PNG frames',
    'Куда складывать кадры': 'Where to put the frames',
    'Снято кадров: %d, по %d градусов. Склейте их в видео любым '
    'средством: ffmpeg, редактор, что привычнее.':
        'Frames captured: %d, %d degrees apart. Join them into a '
        'video with any tool: ffmpeg, an editor, whatever you use.',
    'Оформление': 'Appearance',
    'Отмывка': 'Hillshade',
    'Градиентный фон': 'Gradient background',
    'Сглаживать края': 'Smooth the edges',
    'Отмывка по наклону поверхности. Поверхность, раскрашенная '
    'шкалой, рисуется одним цветом вершин без света вовсе, '
    'и рельеф внутри одного оттенка пропадает. Ноль - как было.':
        'Shading by the slope of the surface. A surface coloured '
        'by a ramp is drawn with vertex colours and no light at all, '
        'so the relief within one shade is lost. Zero means as before.',
    'Сглаживание краёв линий и подписей. Действует со следующего '
    'открытия окна: режим рисования выбирается при его создании.':
        'Smoothing of the edges of lines and labels. It takes effect '
        'from the next opening of the window: the drawing mode is '
        'chosen when the window is created.',
    'Прозрачность этого слоя. Общая настройка сцены правит '
    'только поверхности: тело не должно просвечивать оттого, '
    'что просвечивает поверхность над ним.':
        'The transparency of this layer. The shared scene setting '
        'governs the surfaces only: a body should not show through '
        'just because the surface above it does.',
    'Цвет слоя %s из поля %s: разобрано %d, не разобрано %d.':
        'Colour of layer %s from field %s: %d parsed, %d not parsed.',
    ' Зашито мелких дыр: %d.': ' Small holes stitched: %d.',
    ' Тел с дырами %d, объём у них не посчитан: в поле holes '
    'число рваных рёбер, в поле pinch - касаний тела самого себя, '
    'они объёму не мешают.':
        ' %d bodies with holes, no volume was computed for them: the '
        'holes field holds the number of torn edges, the pinch field '
        'the number of self-touches, which do not affect the volume.',
    'Тел в слой: %d, треугольников %d, объём %.0f м3.%s Слой '
    'временный, сохраните его в файл.':
        'Bodies into the layer: %d, %d triangles, volume %.0f m3.%s '
        'The layer is temporary, save it to a file.',
    'Незамкнутых тел: %d, объём у них не посчитан. Чтобы оболочка была '
    'замкнутой, включите в сцене «Закрывать выход на край куба».':
        'Open bodies: %d, no volume was computed for them. To make the shell '
        'watertight, switch on «Cap where the body meets the cube edge» in '
        'the scene.',
    'Плотность для подсчёта массы. Ноль означает считать только объём.':
        'The density for computing mass. Zero means compute the volume only.',
    'Разбирает слой оболочек на отдельные тела и считает объём '
    'каждого.\n\nРазбиение составной геометрии средствами QGIS даёт отдельные'
    ' треугольники: связность там не считается, и тел не выходит. Здесь '
    'вершины склеиваются, меш разбирается на связные куски, и каждый кусок '
    'становится своим объектом.\n\nОбъём считается точной формулой по '
    'замкнутой оболочке. У незамкнутого тела он не считается вовсе: число '
    'вышло бы, а смысла в нём нет. Чтобы оболочка была замкнутой, включите в '
    'сцене «Закрывать выход на край куба».':
        'Splits a layer of shells into separate bodies and computes the '
        'volume of each.\n\nSplitting a multipart geometry with the means of '
        'QGIS gives separate triangles: connectivity is not computed there '
        'and no bodies come out. Here the vertices are welded, the mesh is '
        'split into connected pieces, and every piece becomes its own '
        'feature.\n\nThe volume is computed by an exact formula over a '
        'watertight shell. For an open body it is not computed at all: a '
        'number would come out but it would mean nothing. To make the shell '
        'watertight, switch on «Cap where the body meets the cube edge» in '
        'the scene.',
    'Слой оболочек: полигоны с Z. Такой пишет кнопка выгрузки оболочек в '
    'сцене и инструмент 2.04.':
        'A shell layer: polygons with Z. Such a layer is written by the shell'
        ' export button in the scene and by tool 2.04.',
    'Тела':
        'Bodies',
    'Тела мельче этого числа граней не выгружаются: обрывки в полсотни граней'
    ' объёма не несут, а список засоряют.':
        'Bodies smaller than this number of faces are not written out: scraps'
        ' of fifty faces carry no volume and only clutter the list.',
    'Тело на объект: объём, число граней, замкнутость. Геометрия та же, '
    'полигоны с Z.':
        'A body per feature: volume, number of faces, watertightness. The '
        'geometry is the same, polygons with Z.',
    'Уровень %d, решётка %s: наибольшая невязка %.4g, средняя '
    'квадратичная %.4g.':
        'Level %d, lattice %s: largest residual %.4g, root mean square '
        '%.4g.',
    'Наименьшее значение (пусто - без края)':
        'Smallest value (empty means no bound)',
    'Наибольшее значение (пусто - без края)':
        'Largest value (empty means no bound)',
    'Наименьшее значение больше наибольшего.':
        'The smallest value is greater than the largest.',
    'Прижато к краям узлов: %d из %d. Много прижатых значит, '
    'что модель уходит за диапазон, и лучше убавить число '
    'уровней.':
        'Clamped to the bounds: %d nodes of %d. Many clamped means '
        'the model leaves the range, and it is better to reduce '
        'the number of levels.',
    'Наименьшее возможное значение: содержание не бывает ниже '
    'нуля, а метод за диапазон выходит. Что вышло, прижимается '
    'к краю, и на месте выброса получается плато - форма там '
    'теряется. Оставьте пустым, если ограничения нет.':
        'The smallest possible value: a grade is never below zero, '
        'while the method does leave the range. What leaves is '
        'pressed to the bound, and a plateau appears where the '
        'overshoot was - the shape is lost there. Leave it empty '
        'if there is no bound.',
    'Наибольшее возможное значение. Число прижатых узлов '
    'печатается в журнал: по нему видно, годится ли модель.':
        'The largest possible value. The number of clamped nodes '
        'goes to the log: it shows whether the model is any good.',
    '2.07 MBA в объёме':
        '2.07 MBA in volume',
    'Куб: %d x %d x %d, узлов %d.':
        'Cube: %d x %d x %d, %d nodes.',
    'Метод приближает, а не оценивает: ошибки оценки и весов он не даёт. Для '
    'оценки берите кригинг в объёме (2.06).':
        'The method approximates rather than estimates: it gives no '
        'estimation error and no weights. For estimation take kriging in '
        'volume (2.06).',
    'Многоканальный грид: канал это горизонтальный уровень куба. Его читают '
    '2.03, 2.04 и сцена.':
        'A multiband grid: a band is a horizontal level of the cube. It is '
        'read by 2.03, 2.04 and the scene.',
    'Начальная решётка по вертикали':
        'Initial lattice down the vertical',
    'Начальная решётка по вертикали. Разведочные данные вытянуты, и решётка '
    'не обязана быть кубической: километры в плане и метры по мощности это '
    'разные вещи. Меньшее число здесь и растягивает влияние вдоль пласта, и '
    'бережёт память.':
        'The initial lattice down the vertical. Exploration data is elongated'
        ' and the lattice need not be cubic: kilometres in plan and metres in'
        ' thickness are different things. A smaller number here both '
        'stretches the influence along the bed and saves memory.',
    'Начальная решётка по плану':
        'Initial lattice in plan',
    'Начальная решётка по плану: с неё метод начинает и дальше удваивает её '
    'на каждом уровне. Мельче начальная - точнее первое приближение, но и '
    'памяти больше.':
        'The initial lattice in plan: the method starts from it and doubles '
        'it at every level. A finer start gives a better first approximation '
        'but takes more memory.',
    'Остановка по невязке (0 - все уровни)':
        'Stop by residual (0 means all levels)',
    'Остановка по невязке: как только наибольшее отклонение от замеров '
    'опустится ниже, уровни дальше не строятся. Ноль означает строить все.':
        'Stopping by residual: once the largest deviation from the measured '
        'values falls below it, no further levels are built. Zero means build'
        ' them all.',
    'Откуда брать отметку пробы: из высоты геометрии, из поля или как глубину'
    ' от поверхности.':
        'Where the elevation of a sample comes from: the geometry height, a '
        'field, or a depth below a surface.',
    'Поверхность, от которой отсчитывается глубина.':
        'The surface the depth is measured from.',
    'Поле отметки либо глубины, если она не в геометрии.':
        'The field of elevation or depth, when it is not in the geometry.',
    'Поле со значением, которое раскладывается по объёму.':
        'The field with the value spread through the volume.',
    'Решётка %dx%dx%d, уровней %d: последняя %dx%dx%d, память решёток около '
    '%.0f МБ.':
        'Lattice %dx%dx%d, %d levels: the last is %dx%dx%d, the lattices take'
        ' about %.0f MB.',
    'Решётке нужно больше двух гигабайт. Убавьте число уровней или начальную '
    'решётку.':
        'The lattice needs more than two gigabytes. Reduce the number of '
        'levels or the initial lattice.',
    'Сколько раз удваивать решётку. Каждый уровень подхватывает то, что не '
    'смог предыдущий: невязка падает быстро, а память последнего уровня '
    'растёт кубом.':
        'How many times to double the lattice. Every level picks up what the '
        'previous one could not: the residual falls fast, while the memory of'
        ' the last level grows as a cube.',
    'Строит куб значений по разбросанным точкам мультисеточными '
    'B-сплайнами.\n\nГрубая решётка приближает данные, остаток приближается '
    'решёткой вдвое мельче, и так уровень за уровнем. Система уравнений не '
    'решается: работа линейна по числу точек, и на сотнях тысяч замеров метод'
    ' считает там, где кригинг встаёт.\n\nМетод приближает, а не оценивает. '
    'Точного попадания в замеры нет, ошибки оценки он не даёт. Рядом с '
    'кригингом он хорош как тренд, который дальше уточняют кригингом '
    'остатков.\n\nЗа пределами облака точек поверхность уходит куда угодно: у'
    ' краевых коэффициентов нет данных. Обрезайте результат контуром или '
    'поверхностями.':
        'Builds a cube of values from scattered points with multilevel '
        'B-splines.\n\nA coarse lattice approximates the data, the residual '
        'is approximated by a lattice twice as fine, and so on level by '
        'level. No system of equations is solved: the work is linear in the '
        'number of points, and on hundreds of thousands of measurements the '
        'method computes where kriging stalls.\n\nThe method approximates '
        'rather than estimates. It does not hit the measured values exactly '
        'and gives no estimation error. Next to kriging it is good as a '
        'trend, which is then refined by kriging the residuals.\n\nBeyond the'
        ' cloud of points the surface goes anywhere: the edge coefficients '
        'have no data. Clip the result by a contour or by surfaces.',
    'Точки замеров: скважинные пробы, интервалы, что угодно с отметкой и '
    'значением.':
        'Measured points: borehole samples, intervals, anything with an '
        'elevation and a value.',
    'Уровней':
        'Levels',
    'Шаг куба по вертикали (0 - от данных)':
        'Cube step down the vertical (0 means from the data)',
    'Шаг куба по вертикали. Ноль берёт от сети.':
        'The cube step down the vertical. Zero takes it from the net.',
    'Шаг куба по горизонтали (0 - от данных)':
        'Cube step in plan (0 means from the data)',
    'Шаг куба по горизонтали. Ноль берёт от сети опробования.':
        'The cube step in plan. Zero takes it from the sampling net.',
    'Выгружать нечего: в сцене нет тел.':
        'Nothing to export: there are no bodies in the scene.',
    'Выгружено тел: %d, из них замкнутых %d, файл %.1f МБ. '
    'Незамкнутое тело CAD покажет, но телом не сделает.':
        'Exported %d bodies, %d of them watertight, %.1f MB. '
        'CAD will show an open body but will not turn it into a solid.',
    'Оболочки выбранного слоя в слой проекта':
        'Shells of the selected layer into a project layer',
    'Выберите в списке слой-куб.': 'Select a cube layer in the '
        'list.',
    'Выберите в списке слой: куб в режиме изоповерхности либо грид пласта '
    'в режиме тела.':
        'Pick a layer in the list: a cube in isosurface mode or a bed grid '
        'in body mode.',
    ' Сетка прорежена в %d раза: полная не влезает в предел вершин сцены. '
    'Объём посчитан по прореженной, предел меняется в свойствах сцены.':
        ' The mesh is thinned %d times over: the full one does not fit the '
        'vertex limit of the scene. The volume is computed on the thinned '
        'one, and the limit is changed in the scene properties.',
    'Слой не в режиме изоповерхности или тела пласта.':
        'The layer is not in isosurface or bed body mode.',
    'Слой не в режиме изоповерхности.':
        'The layer is not in isosurface mode.',
    'Оболочек не построено.': 'No shells were built.',
    'Оболочки: %s': 'Shells: %s',
    'Оболочек в слой: %d, треугольников %d. Слой временный, '
    'сохраните его в файл, если нужен назавтра.':
        'Shells into the layer: %d, %d triangles. The layer is '
        'temporary, save it to a file if you need it tomorrow.',
    'Прозрачность слоя': 'Layer transparency',
    'Прозрачность этого слоя поверх общей. Общая правит всю '
    'сцену разом, а здесь можно приглушить один слой, чтобы видеть '
    'тело под ним. Работает и на текстуру.':
        'The transparency of this layer on top of the shared one. '
        'The shared one governs the whole scene at once, while here '
        'a single layer can be dimmed to see the body beneath it. '
        'It works on a texture as well.',
    'Куб %s: отсечка поверхностями убрала ячеек %d, осталось %d.':
        'Cube %s: surface clipping removed %d cells, %d left.',
    'Непрозрачность, %': 'Opacity, %',
    'Цвет оболочки': 'Shell colour',
    'Удалить строку': 'Remove the row',
    'Строка на оболочку. Пустая ячейка берёт автоматическое: цвет '
    'по номеру оболочки, плотность растёт наружу. Снятая галка '
    'убирает оболочку, не стирая строку. Пустая таблица это отсечка '
    'и одна оболочка. Непрозрачность в процентах: сто это плотная '
    'оболочка. По цвету щёлкните дважды - откроется выбор. Правая '
    'кнопка на строке удаляет её.':
        'A row per shell. An empty cell takes the automatic value: the '
        'colour by the shell number, the opacity growing outwards. '
        'Clearing the box removes the shell without erasing the row. '
        'An empty table means the cutoff and one shell. Opacity is in '
        'percent: a hundred is a solid shell. Double-click the colour '
        'to pick one. The right button on a row removes it.',
    'Оболочки': 'Shells',
    'Уровень': 'Level',
    'Цвет': 'Colour',
    'Закрывать выход на край куба':
        'Cap where the body meets the cube edge',
    'Крышки на краю куба: граней %d.':
        'Caps at the cube edge: %d faces.',
    'Маршевая поверхность обрывается на границе куба: тело '
    'выглядит вскрытым, а объём по нему не посчитать. Крышка '
    'закрывает этот выход плоским куском на самой грани. По умолчанию '
    'выключено: крышка нужна не всегда, а на просмотр она добавляет '
    'граней.':
        'A marching surface breaks off at the cube boundary: the '
        'body looks cut open and no volume can be computed from it. '
        'A cap closes that opening with a flat piece on the face '
        'itself. Off by default: a cap is not always needed and it '
        'adds faces to the view.',
    'Слой %s: по уровням %s ничего не построено. Проверьте, '
    'что они лежат внутри размаха значений куба.':
        'Layer %s: nothing was built at levels %s. Check that they '
        'lie within the range of the cube values.',
    'Свои границы интервалов, через пробел':
        'Own interval bounds, space separated',
    'Свои границы интервалов через пробел: 0 5 10 15. Задают '
    'разбивку вместо равных долей. Запятая внутри числа это знак '
    'дроби: 2,5 3 3,5 читается как два с половиной, три и три '
    'с половиной. Порядок и повторы не важны. Ячейка выше '
    'последней границы остаётся в последнем интервале, терять '
    'её нельзя.':
        'Own interval bounds, space separated: 0 5 10 15. They set '
        'the split instead of equal shares. A comma inside a number '
        'is a decimal mark. Order and repeats do not matter. A cell '
        'above the last bound stays in the last interval, it must not '
        'be lost.',
    'Оболочки %s: уровни %s.': 'Shells %s: levels %s.',
    'есть': 'yes',
    'нету': 'no',
    'Подписи короба': 'Box labels',
    'В выгрузку: подписи, знаков %d.':
        'To the export: labels, %d glyphs.',
    'В выгрузку: короб, линий %d, с подписями.':
        'To the export: the box, %d lines, with labels.',
    'Выгружено: тел %d, короб %s, преувеличение %s, файл %.1f МБ.':
        'Exported: %d bodies, box %s, exaggeration %s, %.1f MB.',
    'Часть %s: вершин %d, граней %d, линий %d':
        'Part %s: %d vertices, %d faces, %d lines',
    'Выгрузка: преувеличение %s.': 'Export: exaggeration %s.',
    'применено': 'applied',
    'не применено': 'not applied',
    'Выгрузка с преувеличением %.2f, середина по отметке %.1f.':
        'Export with exaggeration %.2f, centre at elevation %.1f.',
    'Секторов поиска (0 - от данных)':
        'Search sectors (0 means from the data)',
    'Секторов поиска от данных: %d.':
        'Search sectors from the data: %d.',
    'Ноль берёт от данных: у скважин деление нужно, иначе все '
    'соседи окажутся в одном стволе, а у проб в плане оно только '
    'рвёт поле. Граница сектора идёт лучом от узла, и на ней набор '
    'соседей меняется скачком: отсюда звёзды на почвенных пробах.':
        'Zero takes it from the data: boreholes need the split, or all '
        'the neighbours land in one hole, while for samples in plan it '
        'only tears the field. A sector boundary runs as a ray from the '
        'node, and the set of neighbours changes across it in a jump: '
        'hence the stars on soil samples.',
    'Ноль берёт от данных: у скважин деление нужно, иначе все '
    'соседи окажутся в одном стволе, а у одиночных проб в плане оно '
    'только рвёт поле.':
        'Zero takes it from the data: boreholes need the split, or all '
        'the neighbours land in one hole, while for single samples in '
        'plan it only tears the field.',
    'Вид': 'View',
    'Обрезка': 'Clipping',
    'Координатный короб': 'Coordinate box',
    'По контуру': 'By contour',
    'По отметке': 'By elevation',
    'По поверхностям': 'By surfaces',
    'Сетка': 'Grid',
    'Координатная сетка': 'Coordinate grid',
    'Шаг сетки, м': 'Grid step, m',
    'Только короб': 'Box only',
    'Пол': 'Floor',
    'Пол и стены': 'Floor and walls',
    'Стены': 'Walls',
    '(от размаха)': '(from the span)',
    'Сетка: линий %d.': 'Grid: %d lines.',
    'На каких плоскостях короба рисовать сетку. Пол даёт масштаб '
    'в плане, стены - по отметкам, что для разреза важнее.':
        'On which planes of the box to draw the grid. The floor '
        'gives the scale in plan, the walls give it by elevation, '
        'which matters more for a section.',
    'Шаг сетки в единицах карты. Ноль берёт круглый шаг '
    'от размаха сцены. Слишком мелкий шаг укрупняется сам: сетка '
    'гуще самой сцены читать не помогает, а рисуется долго.':
        'The grid step in map units. Zero takes a round step from '
        'the span of the scene. Too fine a step is coarsened by '
        'itself: a grid denser than the scene does not help reading '
        'and takes long to draw.',
    'С': 'N',
    'Координатный короб: деления и подписи по осям':
        'Coordinate box: ticks and labels along the axes',
    'Подписей осей больше %d, остальные не ставим: они забили бы '
    'сцену.':
        'More than %d axis labels, the rest are not placed: they '
        'would clutter the scene.',
    'Сглаживание, проходов': 'Smoothing, rounds',
    'Отбросить куски мельче, граней':
        'Drop parts smaller than, faces',
    'Отброшено кусков: %d из %d.': 'Parts dropped: %d of %d.',
    'Сколько проходов сглаживания. Маршевая поверхность идёт '
    'ступенями по ячейкам куба, и сглаживание их сажает. Тело '
    'при этом слегка ужимается, поэтому для подсчёта объёма '
    'берите несглаженное.':
        'How many rounds of smoothing. A marching surface goes in '
        'steps of the cube cells, and smoothing settles them. The '
        'body shrinks a little in the process, so for volume '
        'computation take the unsmoothed one.',
    'Отбросить куски мельче этого числа граней. Мелкие обрывки '
    'на поверхности шумят и мешают читать форму. Если порог '
    'убирает всё, поверхность остаётся как была: пустая сцена '
    'это не чистка, а потеря.':
        'Drop parts smaller than this number of faces. Small scraps '
        'on the surface add noise and make the shape harder to '
        'read. If the threshold removes everything, the surface '
        'stays as it was: an empty scene is not cleaning but loss.',
    'Названия интервалов через запятую: низкое, среднее, высокое. Пишутся в '
    'поле name. Недостающие остаются пустыми, лишние отбрасываются.':
        'Interval names, comma separated: low, medium, high. They go into the'
        ' name field. Missing ones stay empty, extra ones are dropped.',
    'Названия интервалов, через запятую':
        'Interval names, comma separated',
    'Ноль строит одно тело. Несколько интервалов дают объект на каждый, и '
    'тело можно раскрасить по содержанию. Не читается, если заданы свои '
    'границы.':
        'Zero builds one body. Several intervals give a feature each, and the'
        ' body can be coloured by grade. Not read when own bounds are given.',
    'Отсечка поверхностями убрала всё. Проверьте, что кровля выше подошвы и '
    'что поверхности накрывают куб.':
        'Surface clipping removed everything. Check that the roof is above '
        'the floor and that the surfaces cover the cube.',
    'Отсечка поверхностями убрала точек: %d, осталось %d.':
        'Surface clipping removed %d points, %d left.',
    'Поверхность отсечки сверху не открылась.':
        'The upper clipping surface did not open.',
    'Поверхность отсечки снизу не открылась.':
        'The lower clipping surface did not open.',
    'Поверхность сверху: остаются точки ниже неё. Так отсекают всё выше '
    'дневного рельефа или выше кровли пласта.':
        'The surface above: the points below it stay. That is how everything '
        'above the ground surface or above the bed roof is cut off.',
    'Поверхность снизу: остаются точки выше неё. Вместе с верхней остаётся '
    'только пласт.':
        'The surface below: the points above it stay. Together with the upper'
        ' one only the bed is left.',
    'Свои границы интервалов через запятую: 0, 5, 10, 15. Задают разбивку '
    'вместо равных долей. Порядок и повторы не важны. Ячейка выше последней '
    'границы остаётся в последнем интервале, терять её нельзя.':
        'Own interval bounds, comma separated: 0, 5, 10, 15. They set the '
        'split instead of equal shares. Order and repeats do not matter. A '
        'cell above the last bound stays in the last interval, it must not be'
        ' lost.',
    'Свои границы интервалов: %s.':
        'Own interval bounds: %s.',
    'Отсечка сверху (поверхность)': 'Clip above (surface)',
    'Отсечка снизу (поверхность)': 'Clip below (surface)',
    'Поверхность сверху: остаётся то, что ниже неё. Так отсекают '
    'всё выше дневного рельефа или выше кровли пласта.':
        'The surface above: what lies below it stays. That is how '
        'everything above the ground surface or above the bed roof '
        'is cut off.',
    'Поверхность снизу: остаётся то, что выше неё. Вместе '
    'с верхней оставляет только пласт.':
        'The surface below: what lies above it stays. Together with '
        'the upper one it leaves the bed alone.',
    'Полуширина коридора, м': 'Corridor half-width, m',
    'Обрезка по отметке': 'Clipping by elevation',
    'Снять': 'Clear',
    'Обрезка по отметке. Контур и коридор режут только в плане, '
    'а разрез по пачке пластов задаётся отметками. Обе строки живут '
    'в свойствах сцены, рядом с остальной обрезкой. Снимаются '
    'кнопкой «Снять» или общей кнопкой очистки на плашке.':
        'Clipping by elevation. A contour and a corridor cut in plan '
        'only, while a section across a pile of beds is set by '
        'elevations. Both rows live in the scene properties, next to '
        'the rest of the clipping. They are cleared by the «Clear» '
        'button or by the general clear button on the toolbar.',
    'Полуширина коридора вдоль линии, в единицах карты. Профиль '
    'разреза и данные по обе стороны от него. Работает при режиме '
    '«Коридор вдоль линии».':
        'The half-width of the corridor along the line, in map units. '
        'The section profile and the data on both sides of it. Works '
        'in the «Corridor along a line» mode.',
    'Тело не замкнуто до резки: тел %d, краевых рёбер %d. '
    'Крышку на срезе такому телу не построить: кольцо не замыкается. '
    'Пересоберите тело в 2.04 этой версией со снятым слиянием '
    'соседних граней.':
        'The body is not watertight before the cut: %d bodies, %d '
        'boundary edges. Such a body cannot be capped: the ring '
        'does not close. Rebuild the body in 2.04 with this version '
        'and the merging of neighbouring faces cleared.',
    'Область обрезки была негодной по геометрии и исправлена.':
        'The clip area was geometrically invalid and was repaired.',
    'Крышка: вызовов %d, из них с гранями %d.':
        'Cap: %d calls, %d of them with faces.',
    'кольца среза не собрались': 'the cut rings did not close',
    'область обрезки не построилась': 'the clip area was not built',
    'после резки граней не осталось': 'no faces left after the cut',
    'у области обрезки нет границы': 'the clip area has no boundary',
    'краевых рёбер нет: срез не состоялся':
        'no boundary edges: the cut did not happen',
    ' Ранний выход: %s.': ' Early exit: %s.',
    'Крышка: краевых рёбер %d, на контуре среза %d, полигонов '
    'собрано %d, не разбилось %d.%s':
        'Cap: %d boundary edges, %d on the cut contour, %d polygons '
        'built, %d not tessellated.%s',
    'Границы отметок перепутаны: z\u2265 %.1f и z\u2264 %.1f '
    'навстречу друг другу. Сцена выйдет пустой.':
        'The elevation bounds are the wrong way round: z\u2265 %.1f '
        'and z\u2264 %.1f face each other. The scene will come out '
        'empty.',
    'Слияние делает слой в разы легче, но рвёт границу тела '
    'Т-образными стыками. Такое тело нельзя ни посчитать по объёму, '
    'ни разрезать в сцене: срез останется открытым, крышку поставить '
    'не на что. Для подсчёта и для разрезов флаг снимайте.':
        'Merging makes the layer many times lighter but tears the '
        'boundary of the body with T-junctions. Such a body can neither '
        'be measured by volume nor cut in the scene: the cut stays '
        'open, there is nothing to cap it with. For volumes and cuts '
        'clear the flag.',
    'Срез остался открытым у тел: %d, краевых рёбер до резки %d. '
    'Оболочка разорвана ещё до резки, и крышку не построить никаким '
    'способом: кольцо среза не замыкается. Соберите тело в 2.04 '
    'со снятым слиянием соседних граней - тогда оболочка замкнута '
    'и срез закрывается.':
        'The cut stayed open on %d bodies, %d boundary edges before '
        'the cut. The shell is torn before any cutting, and no method '
        'can cap it: the ring of the cut does not close. Build the body '
        'in 2.04 with the merging of neighbouring faces cleared - then '
        'the shell is watertight and the cut closes.',
    ' До линии: от %.0f до %.0f м.':
        ' To the line: from %.0f to %.0f m.',
    ' Линия проведена мимо данных: ближайшая грань дальше '
    'полуширины.':
        ' The line runs past the data: the nearest face is beyond '
        'the half-width.',
    'Обрезка: осталось %d граней из %d. Источник: %s, режим: %s, '
    'полуширина %.0f.%s%s':
        'Clip: %d faces left of %d. Source: %s, mode: %s, half-width '
        '%.0f.%s%s',
    ' Отметка: %s .. %s.': ' Elevation: %s .. %s.',
    'без границы': 'no bound',
    'нет': 'none',
    'Анизотропию замерить не удалось, взята единица.':
        'The anisotropy could not be measured, one was taken.',
    'Вариограмма: длина связи в плане %.0f, по вертикали %.1f, анизотропия '
    '%.4f.':
        'Variogram: range in plan %.0f, vertical %.1f, anisotropy %.4f.',
    'Вторая поверхность. С ней отметка становится долей мощности: ноль на '
    'кровле, единица на подошве.':
        'The second surface. With it the elevation becomes a fraction of the '
        'thickness: zero at the roof, one at the floor.',
    'Кровля или подошва пласта. С ней вертикаль отсчитывается от поверхности,'
    ' и расчёт идёт вдоль напластования. Вариограмма меряется уже в '
    'спрямлённых координатах: замерив в абсолютных, а посчитав в спрямлённых,'
    ' получишь модель не от этих данных.':
        'The roof or the floor of the bed. With it the vertical is counted '
        'from the surface and the computation runs along the bedding. The '
        'variogram is measured in the flattened coordinates already: '
        'measuring it in absolute ones and computing in flattened ones would '
        'give a model that does not belong to this data.',
    'Ноль замеряет вариограмму по данным и берёт отношение вертикальной длины'
    ' связи к плановой. Это тот случай, когда гадать не нужно. Своё число '
    'задаёт масштаб вручную: большое сглаживает по вертикали, малое сохраняет'
    ' различие по глубине.':
        'Zero measures the variogram on the data and takes the ratio of the '
        'vertical range to the plan one. This is the case where no guessing '
        'is needed. A value of your own sets the scale by hand: a large one '
        'smooths along the vertical, a small one keeps the difference with '
        'depth.',
    'Вне опорной поверхности пропущено проб: %d.':
        'Samples skipped outside the reference surface: %d.',
    'Вторая поверхность. С ней отметка становится долей мощности: ноль на '
    'кровле, единица на подошве. Так сопоставляются пачки разной мощности, и '
    'раздув не размазывает связь. Анизотропия тогда считается по доле, а не '
    'по метрам.':
        'The second surface. With it the elevation becomes a fraction of the '
        'thickness: zero at the roof, one at the floor. That is how packs of '
        'different thickness are matched, and a swell no longer smears the '
        'connection. Anisotropy is then counted in fractions rather than '
        'metres.',
    'Кровля или подошва пласта. С ней вертикаль отсчитывается от поверхности,'
    ' и интерполяция идёт вдоль напластования, а не поперёк. У пласта со '
    'складкой это меняет не точность на проценты, а осмысленность результата.':
        'The roof or the floor of the bed. With it the vertical is counted '
        'from the surface and the interpolation runs along the bedding rather'
        ' than across it. On a folded bed that changes not the accuracy by a '
        'few per cent but whether the result means anything at all.',
    'Опорная поверхность (спрямление)':
        'Reference surface (flattening)',
    'Опорная поверхность не открылась.':
        'The reference surface did not open.',
    'Опорная поверхность не покрывает пробы.':
        'The reference surface does not cover the samples.',
    'Подошва для доли мощности':
        'Floor for the thickness fraction',
    'Подошва не открылась либо не совпадает с кровлей по сетке.':
        'The floor did not open, or its grid does not match the roof.',
    'Спрямление: размах отметки %.2f, был %.2f м, спрямлено проб %d.':
        'Flattening: elevation span %.2f, was %.2f m, %d samples flattened.',
    'Стиль слоя %s: один символ на слой, %s.':
        'Layer style %s: one symbol for the layer, %s.',
    'пусто': 'empty',
    'Снять обрезку по отметке': 'Clear the elevation clip',
    'Обрезка по отметке снята.': 'The elevation clip is cleared.',
    'Проб: %d.': 'Samples: %d.',
    'Проб очень много. Кригинг держит матрицы размером с число проб, '
    'узлы считаются мелкими порциями, и счёт будет долгим. '
    'Проредите пробы либо укрупните шаг сетки.':
        'There are a great many samples. Kriging holds matrices the '
        'size of the sample count, nodes are computed in small batches, '
        'and the run will be slow. Thin the samples or coarsen the '
        'grid step.',
    'Поле значения, по которому строится куб. Именно его и проверяем. У '
    'демонстрационных данных из 2.01 это grade.':
        'The value field the cube is built from. That is what we check. On '
        'the demonstration data from 2.01 it is grade.',
    'Поля слоя: hole номер скважины, from_m и to_m интервал пробы от устья '
    'вниз, grade содержание с шумом, truth содержание по модели без шума, '
    'zone единица внутри тела.\nДля интерполяции берите grade. Поле truth '
    'нужно, чтобы отделить ошибку метода от шума опробования, а hole - чтобы '
    'исключать скважину целиком в 2.05.':
        'Layer fields: hole the borehole number, from_m and to_m the sample '
        'interval measured down from the collar, grade the assay with noise, '
        'truth the grade from the model without noise, zone one inside the '
        'body.\nFor interpolation take grade. The truth field is there to '
        'separate the error of the method from the sampling noise, and hole '
        'to remove a whole borehole in 2.05.',
    'Числовое поле, значение которого раскладывается по кубу. У '
    'демонстрационных данных из 2.01 это grade.':
        'The numeric field whose value is spread through the cube. On the '
        'demonstration data from 2.01 it is grade.',
    'Числовое поле, значение которого раскладывается по кубу: содержание, '
    'концентрация, влажность. У демонстрационных данных из 2.01 это grade, а '
    'не hole: иначе куб выйдет по номерам скважин.':
        'The numeric field whose value is spread through the cube: grade, '
        'concentration, moisture. On the demonstration data from 2.01 it is '
        'grade rather than hole: otherwise the cube comes out of borehole '
        'numbers.',
    'Объёмная заливка': 'Volume fill',
    'Плотность заливки': 'Fill density',
    'В этой сборке нет объёмной заливки.':
        'This build has no volume fill.',
    'Заливка %s: ячеек %d, плотность %.2f.':
        'Fill %s: %d cells, density %.2f.',
    'Слой %s: заливка не построена. Куб пуст либо крупнее предела.':
        'Layer %s: the fill was not built. The cube is empty or larger '
        'than the limit.',
    'Плотность объёмной заливки. Ниже отсечки заливки нет вовсе, '
    'выше неё непрозрачность растёт со значением. Заливка не заменяет '
    'оболочку, а дополняет её: оболочка отвечает, где граница тела, '
    'заливка - как значение меняется вокруг.':
        'The density of the volume fill. Below the cutoff there is no '
        'fill at all, above it the opacity grows with the value. The '
        'fill does not replace a shell but adds to it: the shell says '
        'where the boundary of the body is, the fill says how the '
        'value changes around it.',
    'Стенка по линии': 'Wall along a line',
    'Шаг стенки, м (0 - шаг грида)':
        'Wall step, m (0 means the grid step)',
    'Стенке нужна линия: нарисуйте её или выберите слой в списке '
    'обрезки.':
        'The wall needs a line: draw one or pick a layer in the clip '
        'list.',
    'Слой %s: стенка вышла пустой, линия за пределами куба.':
        'Layer %s: the wall came out empty, the line is outside the '
        'cube.',
    'Стенка %s: узлов %d, треугольников %d, значения %.3f .. %.3f.':
        'Wall %s: %d nodes, %d triangles, values %.3f .. %.3f.',
    'Шаг узлов стенки вдоль линии, в единицах карты. Ноль берёт шаг '
    'грида: мельче него данных всё равно нет. Линия берётся '
    'из списка обрезки, поэтому нарисуйте её или выберите слой '
    'там же.':
        'The step of the wall nodes along the line, in map units. Zero '
        'takes the grid step: finer than that there is no data anyway. '
        'The line comes from the clip list, so draw one or pick a '
        'layer there.',
    'Значения: %.3f .. %.3f, в пробах %.3f .. %.3f.':
        'Values: %.3f .. %.3f, in the samples %.3f .. %.3f.',
    'Оценка вышла за размах проб. У кригинга веса бывают '
    'отрицательными, и на содержаниях это даёт значения ниже нуля. '
    'Гауссова модель к этому склонна сильнее прочих: попробуйте '
    'сферическую или поднимите самородок.':
        'The estimate went outside the range of the samples. Kriging '
        'weights can be negative, and on grades that gives values '
        'below zero. The gaussian model is more prone to it than the '
        'others: try the spherical one or raise the nugget.',
    '2.06 Кригинг в объёме':
        '2.06 Kriging in three dimensions',
    'Анизотропия (0 - от данных)':
        'Anisotropy (0 means from the data)',
    'Вариограмма в плане: %s, длина связи %.0f м, пар %d.':
        'Variogram in plan: %s, range %.0f m, %d pairs.',
    'Вариограмма замеряется по самим данным: длина связи из планового замера,'
    ' самородок из вертикального. Задавать три числа на глаз бессмысленно, их'
    ' и надо было замерить.':
        'The variogram is measured on the data itself: the range from the '
        'plan measurement, the nugget from the vertical one. Setting three '
        'numbers by eye is pointless, measuring them was the whole idea.',
    'Вариограмма по вертикали: длина связи %.1f м, самородок %.3f, пар %d.':
        'Vertical variogram: range %.1f m, nugget %.3f, %d pairs.',
    'Вид модели. Разница между ними невелика, важнее поведение у нуля: '
    'гауссова даёт слишком гладкое поле там, где данные шумят.':
        'The kind of model. The difference between them is small, what '
        'matters more is the behaviour near zero: the gaussian one gives too '
        'smooth a field where the data is noisy.',
    'Гауссова':
        'Gaussian',
    'Грид, от которого отсчитывается глубина. Нужен пробам, где записана '
    'глубина, а не отметка.':
        'The grid the depth is measured from. Needed by samples that record a'
        ' depth rather than an elevation.',
    'Дисперсия оценки: %.4f .. %.4f, среднее %.4f.':
        'Estimation variance: %.4f .. %.4f, mean %.4f.',
    'Длина связи, м':
        'Range, m',
    'Для отметки из поля это сама отметка, для глубины это глубина вниз от '
    'поверхности.':
        'For elevation from a field this is the elevation itself, for depth '
        'it is the depth measured down from the surface.',
    'Замерить вариограмму по данным':
        'Measure the variogram on the data',
    'Куб дисперсии оценки':
        'Cube of the estimation variance',
    'Куб дисперсии оценки, тех же размеров. В самой пробе ноль, дальше от '
    'данных растёт. Это карта доверия, и она единственное, что кригинг даёт '
    'всегда, независимо от густоты сети.':
        'A cube of the estimation variance, of the same size. Zero at a '
        'sample, growing away from the data. It is a map of trust, and it is '
        'the one thing kriging always gives, whatever the density of the '
        'grid.',
    'Куб значений: канал это горизонтальный уровень.':
        'A cube of values: a band is a horizontal level.',
    'Модель вариограммы':
        'Variogram model',
    'Модель: %s, самородок %.3f, порог %.3f, длина связи %.0f м, анизотропия '
    '%.3f.':
        'Model: %s, nugget %.3f, sill %.3f, range %.0f m, anisotropy %.3f.',
    'Ноль берёт отношение вертикальной длины связи к плановой, замеренное по '
    'данным. Это тот случай, когда гадать не нужно.':
        'Zero takes the ratio of the vertical range to the plan one, measured'
        ' on the data. This is the case where no guessing is needed.',
    'Ноль берёт половину шага опробования. Крупнее значит слить соседние '
    'замеры и потерять различие по глубине.':
        'Zero takes half the sampling step. Coarser means merging '
        'neighbouring samples and losing the difference with depth.',
    'Ноль берёт пятую часть расстояния между точками плана. Мельче делать '
    'незачем: данных в промежутке всё равно нет, а число узлов растёт как '
    'квадрат.':
        'Zero takes a fifth of the distance between places in plan. Finer is '
        'pointless: there is no data in between anyway, and the node count '
        'grows as a square.',
    'Ноль берёт четверть охвата данных. Узел, где точек в радиусе не '
    'набралось, остаётся пропуском.':
        'Zero takes a quarter of the data extent. A node with too few points '
        'within the radius stays a gap.',
    'Общий разброс данных, к которому вариограмма выходит на больших '
    'расстояниях.':
        'The overall scatter of the data the variogram reaches at large '
        'distances.',
    'Окружность вокруг узла делится на равные части, из каждой берётся своя '
    'доля точек. Без этого при анизотропии все соседи оказываются в одной '
    'скважине.':
        'The circle around the node is split into equal parts and each gives '
        'its share of points. Without this, under anisotropy all the '
        'neighbours land in one borehole.',
    'Плоский слой отдаёт нулевую Z у каждой точки. Если брать её из '
    'геометрии, все пробы лягут в одну плоскость и куб выйдет бессмысленным.':
        'A flat layer gives a zero Z at every point. Taking it from the '
        'geometry would put every sample in one plane and the cube would be '
        'meaningless.',
    'Показательная':
        'Exponential',
    'Порог':
        'Sill',
    'Разброс, который не убывает даже у соседних проб: ошибка опробования и '
    'изменчивость мельче сети. Читается, только если снят автоматический '
    'замер.':
        'The scatter that does not fall even between neighbouring samples: '
        'sampling error and variability finer than the grid. Read only when '
        'the automatic measurement is off.',
    'Расстояние, после которого пробы уже ничего не знают друг о друге.':
        'The distance beyond which samples know nothing about each other.',
    'Самородковый эффект':
        'Nugget effect',
    'Соседей на узел':
        'Neighbours per node',
    'Соседей на узел. Кригинг решает систему размером с их число, поэтому '
    'цена растёт как куб: шестнадцать это обычный выбор, тридцать два уже '
    'заметно дороже.':
        'Neighbours per node. Kriging solves a system the size of their '
        'number, so the cost grows as a cube: sixteen is the usual choice, '
        'thirty two is already noticeably dearer.',
    'Сферическая':
        'Spherical',
    'Считает куб значений кригингом и вторым выходом даёт куб дисперсии '
    'оценки.\n\nЧЕМ ОТЛИЧАЕТСЯ ОТ 2.02. Обратные расстояния взвешивают по '
    'одному расстоянию: им всё равно, на каком расстоянии связь пропадает и '
    'сколько разброса приходится на ошибку опробования. Кригинг берёт веса из'
    ' вариограммы, поэтому знает и то, и другое. Ещё он учитывает, что соседи'
    ' знают друг про друга: две пробы рядом несут почти одно и то же, и '
    'двойного голоса им не даётся.\n\nКОГДА ЭТО ОКУПАЕТСЯ. Не всегда. На '
    'демонстрационных данных при густой сети кригинг выигрывает у обратных '
    'расстояний до восьми процентов, при редкой проигрывает до девяти. '
    'Перелом там, где шаг сети около половины длины связи. Причина проста: '
    'когда скважины стоят реже, соседние уже почти ничего не знают друг о '
    'друге, веса выходят почти равными у любого метода, и разница уходит в '
    'шум. Числа сети и длины связи инструмент печатает в журнал, так что '
    'решение видно сразу.\n\nДИСПЕРСИЯ. Второй куб даёт то, чего у обратных '
    'расстояний нет вовсе: в самой пробе она ноль, дальше от данных растёт. '
    'Это карта доверия, и на редкой сети она единственная причина брать '
    'кригинг.\n\nВАРИОГРАММА. Замеряется по самим данным. Длина связи берётся'
    ' из планового замера, самородок из вертикального, анизотропия как '
    'отношение длин. Самородок из планового замера брать нельзя: в плане пар '
    'ближе шага сети нет вовсе, первый интервал начинается там же, и '
    'самородок оттуда это продолжение прямой к нулю через пустоту. По стволу '
    'пары есть с трёх метров.\n\nПРОВЕРКА. Насколько верить получившемуся, '
    'отвечает 2.05. Задавайте там поле скважины: проверка по одной пробе '
    'льстит модели в разы, потому что соседей она берёт из того же ствола.':
        'Computes a cube of values by kriging and gives a cube of the '
        'estimation variance as a second output.\n\nHOW IT DIFFERS FROM 2.02.'
        ' Inverse distances weigh by distance alone: they do not care at what'
        ' distance the connection fades or how much of the scatter is '
        'sampling error. Kriging takes its weights from the variogram and so '
        'knows both. It also accounts for neighbours knowing about each '
        'other: two samples side by side carry almost the same thing and are '
        'not given a double vote.\n\nWHEN IT PAYS OFF. Not always. On the '
        'demonstration data kriging beats inverse distances by up to eight '
        'per cent on a dense grid and loses by up to nine on a sparse one. '
        'The turn is where the grid step is about half the range. The reason '
        'is simple: when holes stand farther apart, neighbouring ones know '
        'almost nothing about each other, the weights come out nearly equal '
        'for any method, and the difference goes into noise. The tool prints '
        'the grid step and the range to the log, so the decision is visible '
        'at once.\n\nTHE VARIANCE. The second cube gives what inverse '
        'distances lack entirely: zero at a sample, growing away from the '
        'data. It is a map of trust, and on a sparse grid it is the only '
        'reason to take kriging.\n\nTHE VARIOGRAM. It is measured on the data'
        ' itself. The range comes from the plan measurement, the nugget from '
        'the vertical one, the anisotropy as the ratio of the ranges. The '
        'nugget must not be taken from the plan measurement: in plan there '
        'are no pairs closer than the grid step at all, the first interval '
        'starts right there, and a nugget from it is a straight line '
        'continued to zero through emptiness. Down the hole there are pairs '
        'from three metres.\n\nTHE CHECK. How far to trust the result is '
        'answered by 2.05. Set the borehole field there: a check by single '
        'samples flatters the model several times over, because it takes '
        'neighbours from the same hole.',
    'Тот же слой проб, что подаётся в 2.02. Отметка задаётся ниже так же, как'
    ' там.':
        'The same layer of samples that goes into 2.02. The elevation is set '
        'below in the same way.',
    'Числовое поле, значение которого раскладывается по кубу.':
        'The numeric field whose value is spread through the cube.',
    'Шаг сети %.0f м больше половины длины связи %.0f м. На такой сети '
    'кригинг обычно не точнее обратных расстояний: соседние скважины почти '
    'ничего не знают друг о друге. Дисперсия оценки при этом остаётся '
    'полезной.':
        'The grid step of %.0f m is above half the range of %.0f m. On such a'
        ' grid kriging is usually no more accurate than inverse distances: '
        'neighbouring holes know almost nothing about each other. The '
        'estimation variance stays useful all the same.',
    'Исключаем по скважине, их %d.':
        'Removing whole boreholes, %d of them.',
    'Номер скважины. С ним из выборки убирается ствол целиком, и проверка '
    'меряет умение попасть между скважинами. Без него убирается одна проба, '
    'соседи берутся из того же ствола, и ошибка выходит в разы меньше '
    'настоящей.':
        'The borehole number. With it the whole hole is removed from the set '
        'and the check measures the ability to hit between holes. Without it '
        'one sample is removed, the neighbours come from the same hole, and '
        'the error comes out several times smaller than the real one.',
    'Поле скважины (0 - по одной пробе)':
        'Borehole field (empty means one sample at a time)',
    'Поле скважины пропущено: часть проб отброшена при разборе отметок, и '
    'номера разошлись.':
        'The borehole field is skipped: some samples were dropped while '
        'resolving elevations and the numbering no longer matches.',
    'Проверено %d проб из %d: у остальных соседей не нашлось. При исключении '
    'по скважине до соседней бывает дальше, чем автоматический радиус: '
    'задайте радиус вручную.':
        'Checked %d samples of %d: the rest found no neighbours. When a whole'
        ' hole is removed the neighbouring one may be farther than the '
        'automatic radius: set the radius by hand.',
    'Убирает пробы из выборки, считает значение в их точках по остальным и '
    'сравнивает с настоящим.\n\nЗАЧЕМ. Это единственный способ узнать, можно '
    'ли верить кубу. Сравнивать построенное не с чем: настоящего '
    'распределения содержаний никто не видел, а на глаз одинаково убедительно'
    ' выглядят и хорошая модель, и вымысел.\n\nЧТО ИСКЛЮЧАТЬ. Без поля '
    'скважины убирается одна проба. На разведочной сети это льстит модели: '
    'соседей она берёт из того же ствола в трёх метрах, и меряется связность '
    'по стволу, а не умение попасть между скважинами. На демонстрационных '
    'данных разница шестикратная: ошибка по пробам 0.17, по скважинам 1.10. '
    'Задав поле скважины, убираем ствол целиком, и проверка отвечает на '
    'нужный вопрос.\n\nЧИСЛА В ЖУРНАЛЕ. Средняя ошибка это обычный промах по '
    'модулю. Среднеквадратичная тяжелее наказывает редкие крупные промахи: '
    'если она заметно больше средней, модель иногда мажет сильно. Смещение '
    'показывает, уводит ли модель в одну сторону: положительное значит '
    'завышает. Разброс и односторонний увод выглядят одинаково, а лечатся по-'
    'разному, поэтому смещение вынесено отдельно. Доля ошибки от размаха '
    'данных ставит её в масштаб: единица это много на содержаниях до двух и '
    'мало на содержаниях до ста.\n\nЧТО ПОДБИРАТЬ. Меняя анизотропию, '
    'степень, число соседей и сектора и смотря на ошибку, эти параметры '
    'выбирают по числам. Правильного значения у них нет вообще, есть только '
    'лучшее на конкретных данных. Осторожно с проверкой по одной пробе: отбор'
    ' ближайших от анизотропии почти не зависит, пока ближайшая точка своя же'
    ' по стволу, и по такой проверке нельзя выбирать ничего, что касается '
    'плана.\n\nРАДИУС. При исключении по скважине до соседней бывает дальше, '
    'чем автоматический радиус, и тогда проверять оказывается нечего. '
    'Инструмент скажет об этом, и радиус придётся задать вручную.\n\nСЛОЙ. '
    'Поля: value настоящее значение, model посчитанное, resid разность, '
    'aresid её модуль. Раскрасив по aresid, видно, в каком углу площадки '
    'модель мажет: числа этого не говорят.':
        'Removes samples from the set, computes the value at their places '
        'from the rest and compares it with the real one.\n\nWHAT FOR. This '
        'is the only way to learn whether the cube can be trusted. There is '
        'nothing to compare the built model with: nobody has seen the real '
        'distribution of grades, and to the eye a good model and an invention'
        ' look equally convincing.\n\nWHAT TO REMOVE. Without a borehole '
        'field one sample is removed. On an exploration grid that flatters '
        'the model: it takes neighbours from the same hole three metres away,'
        ' and what is measured is continuity along the hole rather than the '
        'ability to hit between holes. On the demonstration data the '
        'difference is sixfold: the error by samples is 0.17, by holes 1.10. '
        'Given a borehole field, the whole hole is removed and the check '
        'answers the right question.\n\nTHE NUMBERS IN THE LOG. The mean '
        'error is the plain absolute miss. The root mean square one punishes '
        'rare large misses harder: if it is noticeably above the mean, the '
        'model sometimes misses badly. The bias shows whether the model leans'
        ' one way: positive means it overstates. Scatter and a one-sided lean'
        ' look the same and are cured differently, so the bias is kept apart.'
        ' The share of the error in the spread of the data puts it in scale: '
        'one is a lot on grades up to two and little on grades up to a '
        'hundred.\n\nWHAT TO PICK. By changing the anisotropy, the power, the'
        ' number of neighbours and the sectors and watching the error, these '
        'are chosen by numbers. There is no right value for them at all, only'
        ' the best one on the particular data. Beware the check by single '
        'samples: the choice of nearest points barely depends on the '
        'anisotropy while the nearest point is the layer\'s own down the '
        'hole, and such a check cannot decide anything about the plan.\n\nTHE'
        ' RADIUS. When a whole hole is removed, the neighbouring one is '
        'sometimes farther than the automatic radius, and then there is '
        'nothing to check. The tool says so, and the radius has to be set by '
        'hand.\n\nTHE LAYER. Fields: value the real value, model the computed'
        ' one, resid the difference, aresid its absolute value. Coloured by '
        'aresid, it shows in which corner of the site the model misses: the '
        'numbers do not say that.',
    'Охват площадки': 'Site extent',
    'Площадка по умолчанию: %.0f x %.0f м от начала координат. '
    'Задайте охват, чтобы положить пример на своё место.':
        'Default site: %.0f x %.0f m from the origin. Set an extent '
        'to put the example in its place.',
    'Площадка, на которой ставятся скважины. Пусто означает '
    'километр от начала координат, об этом пишется в журнал.':
        'The site the boreholes are placed on. Empty means a kilometre '
        'from the origin, which is written to the log.',
    '1.08 Карта для текстуры (демо)':
        '1.08 A map for a texture (demo)',
    'Границы карты, когда грид не задан. Пусто означает взять охват окна '
    'вида.':
        'The bounds of the map when no grid is set. Empty means taking the '
        'extent of the view window.',
    'Охват (если грид не задан)':
        'Extent (when no grid is set)',
    'Рисует проверочную карту с координатной сеткой и полями '
    'пластов.\n\nНужна, чтобы посмотреть, как ложится текстура на поверхность'
    ' в окне просмотра: на настоящей карте перекосы и растяжения видно хуже, '
    'чем на клетках.\n\nОхват берётся из готового грида, если он задан, иначе'
    ' из поля охвата: карта тогда ляжет ровно по границам поверхности.':
        'Draws a check map with a coordinate grid and bed fields.\n\nIt is '
        'there to see how a texture lands on a surface in the viewer: on a '
        'real map skews and stretches show up worse than on squares.\n\nThe '
        'extent is taken from a ready grid when one is given, otherwise from '
        'the extent field: the map then lands exactly on the bounds of the '
        'surface.',
    'Что именно создать: тело пласта, свиту складчатых пластов, куб или '
    'тетраэдр. Карта для текстуры вынесена в отдельный инструмент 1.08.':
        'What exactly to create: a bed body, a pile of folded beds, a cube or'
        ' a tetrahedron. The map for a texture has moved to the separate tool'
        ' 1.08.',
    '2.05 Проверка интерполяции':
        '2.05 Check of the interpolation',
    'Грид, от которого отсчитывается глубина. Тот же, что и в 2.02.':
        'The grid the depth is measured from. The same one as in 2.02.',
    'Для отметки из поля это сама отметка, для глубины это глубина вниз от '
    'поверхности.':
        'For elevation from a field this is the elevation itself, for depth '
        'it is the depth measured down from the surface.',
    'Источник отметки должен совпадать с тем, что задан в 2.02: иначе '
    'проверяется не та расстановка точек.':
        'The elevation source must match the one set in 2.02, otherwise a '
        'different arrangement of points is checked.',
    'Меняйте анизотропию, степень и число точек и смотрите на эти числа: '
    'правильного значения у них нет, есть лучшее на ваших данных.':
        'Change the anisotropy, the power and the number of points and watch '
        'these numbers: there is no right value for them, only the best one '
        'on your data.',
    'Метод, который собираетесь применять в 2.02. Проверка и нужна, чтобы '
    'выбрать между ними по числам, а не на глаз.':
        'The method you intend to use in 2.02. The check is there to choose '
        'between them by numbers rather than by eye.',
    'Не удалось создать слой невязок.':
        'Could not create the residual layer.',
    'Невязки проверки':
        'Check residuals',
    'Ноль берёт на одного больше, чем замеров в одной точке плана. Это тот же'
    ' подбор, что и в 2.02.':
        'Zero takes one more than the number of samples at one place in plan.'
        ' This is the same choice as in 2.02.',
    'Ноль берёт четверть охвата данных. Проба, вокруг которой точек не '
    'нашлось, остаётся непроверенной.':
        'Zero takes a quarter of the data extent. A sample with no points '
        'around it stays unchecked.',
    'Окружность вокруг пробы делится на равные части. На скважинной сети без '
    'этого ошибка выходит заметно больше.':
        'The circle around the sample is split into equal parts. On a '
        'borehole grid the error is noticeably larger without this.',
    'Отношение вертикального масштаба к горизонтальному. Подбирается как раз '
    'по ошибке проверки.':
        'The ratio of the vertical scale to the horizontal one. It is picked '
        'exactly by the error of this check.',
    'Ошибка: средняя %.4f, среднеквадратичная %.4f, смещение %+.4f.':
        'Error: mean %.4f, root mean square %.4f, bias %+.4f.',
    'Поле значения, по которому строится куб. Именно его и проверяем.':
        'The value field the cube is built from. That is what we check.',
    'Проба, вокруг которой точек меньше этого числа, остаётся непроверенной и'
    ' в ошибку не идёт.':
        'A sample with fewer points around it than this stays unchecked and '
        'does not enter the error.',
    'Пробы с полями value, model, resid и aresid. По ним видно не только '
    'величину промаха, но и где он случился.':
        'Samples with the fields value, model, resid and aresid. They show '
        'not only how large the miss is but where it happened.',
    'Проверено %d проб из %d: у остальных соседей не нашлось.':
        'Checked %d samples of %d: the rest found no neighbours.',
    'Проверяется проб: %d.':
        'Samples under check: %d.',
    'Размах данных %.4f, средняя ошибка это %.1f процента от него.':
        'Data spread %.4f, the mean error is %.1f per cent of it.',
    'Степень обратных расстояний. Подбирается по ошибке проверки вместе с '
    'анизотропией.':
        'The power of inverse distances. It is picked by the error of this '
        'check together with the anisotropy.',
    'Тот же слой проб, что подаётся в 2.02. Проверка идёт по самим пробам, '
    'куб для неё не нужен.':
        'The same layer of samples that goes into 2.02. The check runs on the'
        ' samples themselves, no cube is needed for it.',
    'Блочная модель на конец периода. Блок, которого в ней нет, считается '
    'отработанным целиком.':
        'The block model at the end of the period. A block absent from it '
        'counts as mined out entirely.',
    'Триангулировать тело. Без этого выходят четырёхугольные грани, которые '
    'не всякий просмотрщик покажет.':
        'Triangulate the body. Without it the faces come out quadrilateral, '
        'and not every viewer shows those.',
    'Отметка подошвы. Свита строится вверх от неё.':
        'The elevation of the floor. The pile is built upwards from it.',
    'Грид пласта из 1.01. Первый канал кровля, второй подошва, по ним и '
    'считается мощность.':
        'The bed grid from 1.01. The first band is the roof, the second the '
        'floor, and the thickness follows from them.',
    'Грид пласта из 1.01. Колонка между кровлей и подошвой делится на блоки.':
        'The bed grid from 1.01. The column between the roof and the floor is'
        ' split into blocks.',
    'Грид пласта, к которому добавится канал домена.':
        'The bed grid a domain band will be added to.',
    'Блочная модель на начало периода. Сравнение идёт по совпадающим блокам, '
    'поэтому обе модели должны быть собраны на одной сетке.':
        'The block model at the start of the period. Comparison goes by '
        'matching blocks, so both models must be built on one grid.',
    'Грид подошвы. Там, где подошва выше кровли, мощность выходит '
    'отрицательной и ячейка уходит в пропуск.':
        'The grid of the floor. Where the floor is above the roof the '
        'thickness comes out negative and the cell becomes a gap.',
    'Канал подошвы в исходном гриде. Нужен, когда подошва лежит внутри '
    'многоканального.':
        'The floor band in the source grid. Needed when the floor sits inside'
        ' a multiband one.',
    'Сколько клеток координатной сетки нарисовать на карте.':
        'How many cells of the coordinate grid to draw on the map.',
    'Канал содержания. Пусто означает считать только объём и мощность, без '
    'запасов.':
        'The grade band. Empty means computing only volume and thickness, '
        'without reserves.',
    'Полигоны, за пределами которых ячейки в подсчёт не идут: подсчётный '
    'блок, лицензионная площадь.':
        'Polygons outside which cells do not enter the computation: a '
        'computation block, a licence area.',
    'Полигоны, за пределами которых блоки не выгружаются: подсчётный блок, '
    'лицензионная площадь.':
        'Polygons outside which blocks are not written out: a computation '
        'block, a licence area.',
    'Плотность руды. На неё умножается объём, чтобы получить массу: без неё в'
    ' отчёте будут кубометры, а не тонны.':
        'The ore density. The volume is multiplied by it to get mass: without'
        ' it the report is in cubic metres rather than tonnes.',
    'Плотность руды, если её нет отдельным каналом. На неё умножается объём '
    'блока.':
        'The ore density, when there is no band for it. The block volume is '
        'multiplied by it.',
    'Канал плотности в гриде. Пусто означает брать одно значение, заданное '
    'выше, на весь пласт.':
        'The density band in the grid. Empty means taking the single value '
        'set above for the whole bed.',
    'Полигоны доменов: сорта руды, участки, зоны. Ячейка получает код того '
    'домена, внутрь которого попала.':
        'Domain polygons: ore types, sites, zones. A cell takes the code of '
        'the domain it falls into.',
    'Что именно создать: тело пласта, свиту, карту для текстуры. От выбора '
    'зависит, какие поля ниже читаются.':
        'What exactly to create: a bed body, a pile, a map for a texture. '
        'Which fields below are read depends on the choice.',
    'Куда положить пример и какого размера. Пусто означает взять охват окна '
    'вида.':
        'Where to put the example and of what size. Empty means taking the '
        'extent of the view window.',
    'Числовое поле с кодом домена. Пусто означает нумеровать полигоны по '
    'порядку.':
        'The numeric field with the domain code. Empty means numbering the '
        'polygons in order.',
    'Поле запаса, разность которого считается: масса, объём, металл.':
        'The reserve field whose difference is computed: mass, volume, metal.',
    'Сколько полей пластов нарисовать на карте.':
        'How many bed fields to draw on the map.',
    'Куда положить файлы. Имя файла берётся от имени грида.':
        'Where to put the files. The file name is taken from the grid name.',
    'Гриды, которые надо отдать мешем. Каждый становится отдельным файлом '
    '2DM.':
        'The grids to be given out as meshes. Each becomes a separate 2DM '
        'file.',
    'Растр, по охвату которого делать карту. Нужен, чтобы текстура легла '
    'ровно на существующий грид.':
        'The raster whose extent the map is made to. Needed so the texture '
        'lands exactly on an existing grid.',
    'На сколько ячеек делится сторона тела. Мельче значит плавнее форма и '
    'больше треугольников.':
        'How many cells the side of the body is split into. Finer means a '
        'smoother shape and more triangles.',
    'На сколько блоков делить колонку по вертикали. Один блок даёт модель без'
    ' вертикальной разбивки, а мощность пласта тогда вся уходит в один слой.':
        'How many blocks to split the column into vertically. One block gives'
        ' a model without vertical division, and the whole thickness then '
        'falls into a single layer.',
    'Сколько пластов в свите. Каждый ложится своим телом со своим '
    'содержанием.':
        'How many beds in the pile. Each lies as its own body with its own '
        'grade.',
    'Многоканальный грид: канал 1 кровля, канал 2 подошва, дальше параметры. '
    'Этот порядок читают все остальные инструменты и окно просмотра.':
        'A multiband grid: band 1 the roof, band 2 the floor, then the '
        'parameters. Every other tool and the viewer read this order.',
    'Тот же грид пласта с добавленными каналами мощности и запасов на ячейку.':
        'The same bed grid with added bands of thickness and reserves per '
        'cell.',
    'Точка-центроид на блок с размером, объёмом и массой. Дальше работает '
    'обычный векторный аппарат QGIS.':
        'A centroid point per block with its size, volume and mass. The usual'
        ' QGIS vector machinery works from there.',
    'Тот же грид с добавленным каналом domain. Дальше по нему фильтруют '
    'подсчёт и красят сцену.':
        'The same grid with an added domain band. Filters for the computation'
        ' and colouring of the scene work from it.',
    'Центроиды с разностью по каждому блоку. Сумма поля по слою и есть '
    'списание за период.':
        'Centroids with the difference per block. The sum of the field over '
        'the layer is the write-off for the period.',
    'Слой с телами: полигоны с Z, годные для сцены и для подсчёта объёма.':
        'A layer with bodies: polygons with Z, fit for the scene and for '
        'volume computation.',
    'Картинка для текстуры: её можно натянуть на поверхность в окне '
    'просмотра.':
        'A picture for a texture: it can be stretched over a surface in the '
        'viewer.',
    'Дополнительные гриды, которые лягут отдельными каналами: содержание, '
    'плотность, домен. Берётся первый канал каждого.':
        'Extra grids that will become separate bands: grade, density, domain.'
        ' The first band of each is taken.',
    'Сторона картинки в пикселях. Крупнее значит чётче текстура и тяжелее '
    'файл.':
        'The side of the picture in pixels. Larger means a sharper texture '
        'and a heavier file.',
    'Сводка по контуру: площадь, объём, масса, среднее содержание. '
    'Открывается в браузере.':
        'A summary over the contour: area, volume, mass, mean grade. Opens in'
        ' a browser.',
    'Грид кровли пласта. Отметки в метрах, шаг и охват должны совпадать с '
    'подошвой: иначе мощность считать не по чему.':
        'The grid of the bed roof. Elevations in metres; the step and extent '
        'must match the floor, or there is nothing to compute the thickness '
        'from.',
    'Канал кровли в исходном гриде. Нужен, когда кровля лежит не первым '
    'каналом, а внутри многоканального.':
        'The roof band in the source grid. Needed when the roof is not the '
        'first band but sits inside a multiband one.',
    'Разнос поверхностей по вертикали. Пласты свиты иначе лежат вплотную и '
    'спорят за глубину.':
        'The spread of surfaces along the vertical. Otherwise the beds of a '
        'pile lie flush and fight for depth.',
    'Прореживание узлов. Каждый второй узел это вчетверо меньше '
    'треугольников, а форма пласта на глаз та же.':
        'Thinning of the nodes. Every second node is four times fewer '
        'triangles, and the shape of the bed looks the same.',
    'Мощность пласта в единицах карты. От неё зависит, видно ли тело при '
    'обычном вертикальном масштабе.':
        'The bed thickness in map units. Whether the body is visible at the '
        'usual vertical scale depends on it.',
    'Канал отметок в гриде. Для грида пласта это кровля или подошва, смотря '
    'что показывать.':
        'The elevation band in the grid. For a bed grid it is the roof or the'
        ' floor, depending on what to show.',
    'Сдвиг всех отметок по вертикали. Нужен, чтобы разнести пласты свиты и '
    'увидеть их по отдельности.':
        'A shift of all elevations along the vertical. Needed to separate the'
        ' beds of a pile and see them apart.',
    'Вертикальное преувеличение. Пласт в метр на площади в километр без него '
    'не разглядеть, но объём по такому мешу считать уже нельзя.':
        'Vertical exaggeration. A bed of one metre over a kilometre cannot be'
        ' seen without it, but volume can no longer be computed on such a '
        'mesh.',
    'Отношение вертикального масштаба к горизонтальному. Большая сглаживает '
    'по вертикали, малая сохраняет различие по глубине.':
        'The ratio of the vertical scale to the horizontal one. A large value'
        ' smooths along the vertical, a small one keeps the difference with '
        'depth.',
    'Фон во вмещающих породах. От него и от содержания в ядре\nсчитается '
    'отсечка, которой отделяется тело.':
        'The background in the host rock. The cutoff that separates the body '
        'is computed from it and from the core grade.',
    'Ноль берёт пятую часть расстояния между точками плана. Мельче делать '
    'незачем: данных в промежутке всё равно нет, а число узлов растёт как '
    'квадрат.':
        'Zero takes a fifth of the distance between places in plan. Finer is '
        'pointless: there is no data in between anyway, and the node count '
        'grows as a square.',
    'Ноль берёт половину шага опробования. Крупнее значит слить соседние '
    'замеры и потерять различие по глубине.':
        'Zero takes half the sampling step. Coarser means merging '
        'neighbouring samples and losing the difference with depth.',
    'На сколько интервалов разложить значение. Номер интервала пишется в поле'
    ' cls и годится для окраски.':
        'How many intervals to split the value into. The interval number goes'
        ' into the cls field and suits colouring.',
    'Ноль строит одно тело. Несколько интервалов дают объект на каждый, и '
    'тело можно раскрасить по содержанию.':
        'Zero builds one body. Several intervals give a feature each, and the'
        ' body can be coloured by grade.',
    'Полигоны, за пределами которых ячейки не выгружаются: подсчётный блок, '
    'лицензионная площадь.':
        'Polygons outside which cells are not written out: a computation '
        'block, a licence area.',
    'Полигоны, за пределами которых ячейки в тело не идут:\nподсчётный блок, '
    'лицензионная площадь.':
        'Polygons outside which cells do not reach the body: a computation '
        'block, a licence area.',
    'Содержание в ядре сверх фона. Граница тела проходит там, где содержание '
    'падает до половины от него.':
        'The core grade above background. The boundary of the body is where '
        'the grade falls to half of it.',
    'Куб значений из 2.02: каналы это уровни, отметка первого уровня и шаг '
    'лежат в метаданных.':
        'A cube of values from 2.02: bands are levels, the elevation of the '
        'first level and the step live in the metadata.',
    'Куб значений из 2.02: каналы это уровни, отметка первого уровня и шаг '
    'лежат в метаданных.':
        'A cube of values from 2.02: bands are levels, the elevation of the '
        'first level and the step live in the metadata.',
    'Значение, ниже которого ячейка в модель не идёт. Работает,\nтолько когда'
    ' отсечка включена галкой выше.':
        'The value below which a cell does not reach the model.',
    'Ячейка не ниже отсечки считается телом. Отсечку для демонстрационных '
    'данных печатает 2.01.':
        'A cell not below the cutoff counts as a body. For the demonstration '
        'data the cutoff is printed by 2.01.',
    'При заданной плотности к каждому блоку добавляется масса в полях dens и '
    'ore_t.':
        'With a density given, mass is added to every block in the dens and '
        'ore_t fields.',
    'Глубина разбуривания вниз от поверхности. Пропорции тела считаются от '
    'неё же.':
        'The drilling depth down from the surface. The proportions of the '
        'body are taken from it as well.',
    'Если охват задан, он и берётся, а координаты угла и размеры ниже не '
    'читаются.':
        'When the extent is set, it wins, and the corner coordinates and '
        'sizes below are not read.',
    'Числовое поле, значение которого раскладывается по кубу: содержание, '
    'концентрация, влажность.':
        'The numeric field whose value is spread through the cube: grade, '
        'concentration, moisture.',
    'Сеть строится со сбивкой, а не правильной сеткой: правильная даёт '
    'интерполяции слишком лёгкую задачу.':
        'The grid is jittered rather than regular: a regular one gives '
        'interpolation too easy a task.',
    'Наклон стволов от вертикали. Ноль даёт вертикальные скважины.':
        'The tilt of the holes from the vertical. Zero gives vertical '
        'boreholes.',
    'Слой проб. Отметка берётся из геометрии, из поля или считается от '
    'поверхности, это задаётся ниже.':
        'The layer of samples. The elevation comes from the geometry, from a '
        'field or from a surface, which is set below.',
    'Пласт со складкой и падением показывает главное: горизонтальные уровни '
    'куба режут залежь поперёк. Линза изотропна и проще всех, жила это '
    'обратный крайний случай.':
        'A folded and dipping bed shows the main point: cube levels cut the '
        'deposit across. A lens is isotropic and the simplest, a vein is the '
        'opposite extreme.',
    'Ноль берёт на одного больше, чем замеров в одной точке плана. Больше '
    'значит смешать все уровни сразу и сгладить аномалию по глубине.':
        'Zero takes one more than the number of samples at one place in plan.'
        ' More means mixing all the levels at once and smoothing an anomaly '
        'with depth away.',
    'Слияние делает слой в разы легче, но ломает замкнутость: для подсчёта '
    'объёма флаг надо снять.':
        'Merging makes the layer many times lighter but breaks '
        'watertightness: for volume computation the flag must be cleared.',
    'Ближний сосед даёт ступени и годится для проверки данных. Обратные '
    'расстояния дают сглаженное поле.':
        'Nearest neighbour gives steps and suits checking the data. Inverse '
        'distances give a smoothed field.',
    'Узел, где точек в радиусе меньше этого числа, остаётся пропуском: '
    'пустота лучше выдуманного значения.':
        'A node with fewer points within the radius than this stays a gap: '
        'emptiness beats an invented value.',
    'Доля логнормального шума опробования. Ноль даёт данные без шума, на них '
    'видно саму модель.':
        'The share of lognormal sampling noise. Zero gives data without '
        'noise, where the model itself is visible.',
    'Пробы с полями hole, from_m, to_m, grade, truth, zone.':
        'Samples with the fields hole, from_m, to_m, grade, truth, zone.',
    'Многоканальный грид: канал это горизонтальный уровень, отметка первого '
    'уровня и шаг пишутся в метаданные.':
        'A multiband grid: a band is a horizontal level, and the elevation of'
        ' the first level and the step go into the metadata.',
    'Точка-центроид на занятую ячейку с размером блока, объёмом и значением.':
        'A centroid point per occupied cell with the block size, volume and '
        'value.',
    'MULTIPOLYGON Z, объект на интервал окраски. Поля cls,\nvmin, vmax, faces'
    ' и shell.':
        'MULTIPOLYGON Z, one feature per colour interval. Fields cls, vmin, '
        'vmax, faces and shell.',
    'Чем больше степень, тем сильнее ближняя точка перевешивает дальние. '
    'Двойка это обычный выбор.':
        'The larger the power, the more a near point outweighs the far ones. '
        'Two is the usual choice.',
    'Ноль берёт четверть охвата данных. Узел, где точек в радиусе не '
    'набралось, остаётся пропуском.':
        'Zero takes a quarter of the data extent. A node with too few points '
        'within the radius stays a gap.',
    'Проба длиннее мощности залежи пропустит её между замерами. На пласте в '
    'двадцать шесть метров десять метров это уже много.':
        'A sample longer than the thickness of the deposit will miss it '
        'between the readings. On a bed of twenty six metres, ten metres is '
        'already a lot.',
    'Окружность вокруг узла делится на равные части, из каждой берётся своя '
    'доля точек. Без этого при анизотропии все соседи оказываются в одной '
    'скважине.':
        'The circle around the node is split into equal parts and each gives '
        'its share of points. Without this, under anisotropy all the '
        'neighbours land in one borehole.',
    'Одно и то же зерно даёт одни и те же данные: с ним можно сравнивать '
    'методы на неизменной выборке.':
        'The same seed gives the same data: with it methods can be compared '
        'on an unchanged sample set.',
    'Доля недобуренных скважин. Нужна, чтобы у куба были места без данных, '
    'как на настоящей разведке.':
        'The share of holes stopped short. It is there so the cube has places'
        ' without data, as on real exploration.',
    'Ширина площадки в метрах. Читается, только когда охват\nне задан.':
        'The site width in metres. Read only when the extent is not set.',
    'Высота площадки. Ноль означает «как ширина».':
        'The site height. Zero means the same as the width.',
    'Средняя отметка дневной поверхности. Устья ставятся по пологому рельефу '
    'вокруг неё.':
        'The mean elevation of the ground surface. Collars are placed on a '
        'gentle relief around it.',
    'Общий наклон содержаний по площадке. Нужен, чтобы данные не сводились к '
    'одному телу.':
        'The overall grade trend across the site. It is there so the data '
        'does not reduce to a single body.',
    'Защип это касание двух ячеек одной диагональю. Дырой он не является, но '
    'ребро в нём принадлежит четырём граням, и проверка замкнутости такое '
    'тело отвергает.':
        'A pinch is two cells touching along a single diagonal. It is not a '
        'hole, but its edge belongs to four faces and a watertightness check '
        'rejects such a body.',
    'Без отсечки выгружаются все ячейки с данными, с отсечкой только те, что '
    'не ниже её.':
        'Without a cutoff every cell with data is written out, with one only '
        'those not below it.',
    'Левый нижний угол площадки по оси X. Читается, только когда\nохват не '
    'задан.':
        'The lower left corner of the site along X. Read only when the extent'
        ' is not set.',
    'Левый нижний угол площадки по оси Y. Читается, только когда\nохват не '
    'задан.':
        'The lower left corner of the site along Y. Read only when the extent'
        ' is not set.',
    'Для отметки из поля это сама отметка, для глубины это глубина вниз от '
    'поверхности.':
        'For elevation from a field this is the elevation itself, for depth '
        'it is the depth measured down from the surface.',
    'Плоский слой отдаёт нулевую Z у каждой точки. Если брать её из '
    'геометрии, все пробы лягут в одну плоскость и куб выйдет бессмысленным.':
        'A flat layer gives a zero Z at every point. Taking it from the '
        'geometry would put every sample in one plane and the cube would be '
        'meaningless.',
    'Грид, от которого отсчитывается глубина. Нужен почвенным и подобным '
    'пробам, где записана глубина, а не отметка.':
        'The grid the depth is measured from. Needed by soil and similar '
        'samples, which record a depth rather than an elevation.',
    'Шаг по горизонтали, м (0 - от данных)':
        'Step in plan, m (0 means from the data)',
    'Шаг по вертикали, м (0 - от данных)':
        'Vertical step, m (0 means from the data)',
    'Наибольшее число точек (0 - от данных)':
        'Largest number of points (0 means from the data)',
    'Шаг по горизонтали от данных: %.1f м.':
        'Step in plan from the data: %.1f m.',
    'Шаг по вертикали от данных: %.2f м.':
        'Vertical step from the data: %.2f m.',
    'Наибольшее число точек от данных: %d.':
        'Largest number of points from the data: %d.',
    'Оболочки %s: уровни %s, треугольников %d.':
        'Shells %s: levels %s, triangles %d.',
    'Сколько оболочек строить. Одна берётся по заданной отсечке, '
    'несколько раскладываются от неё до наибольшего значения куба. '
    'Цвет каждой берётся из шкалы, прозрачность растёт к наружным: '
    'внутренние видно сквозь них.':
        'How many shells to build. One is taken at the given cutoff, '
        'several are spread from it up to the largest value of the '
        'cube. Each takes its colour from the ramp, and the outer ones '
        'are more transparent so the inner ones show through.',
    'Обрезка по отметке. Контур и коридор режут только в плане, '
    'а разрез по пачке пластов задаётся отметками. Наименьшее '
    'значение означает «без границы».':
        'Clipping by elevation. A contour and a corridor cut in plan '
        'only, while a section across a pile of beds is set by elevations. '
        'The lowest value means «no bound».',
    'Нажмите «Обновить сцену».': 'Press «Rebuild the scene».',
    'Сетка: %s.': 'Grid: %s.',
    'Наибольшее число точек %d, а замеров в одной точке плана всего '
    '%d. В среднее попадут все уровни сразу, и различие по глубине '
    'сгладится. Поставьте не больше %d.':
        'The largest number of points is %d, while there are only %d '
        'samples at one place in plan. All the levels will fall into '
        'the average at once and the difference with depth will be '
        'smoothed away. Set it to %d at most.',
    'Сеть: шаг по вертикали %.2f м, шаг в плане %.0f м, замеров '
    'в одной точке плана %d.':
        'Sampling net: vertical step %.2f m, plan step %.0f m, '
        '%d samples at one place in plan.',
    'Анизотропия сжимает вертикаль: большая сглаживает по вертикали, '
    'малая сохраняет различие по глубине. Сейчас %.3f.':
        'Anisotropy squeezes the vertical: a large value smooths '
        'along it, a small one keeps the difference with depth. '
        'Now %.3f.',
    'Считает значение в узлах объёмной сетки по точкам с '
    'высотой.\n\nАнизотропия это отношение вертикального масштаба к '
    'горизонтальному. Без неё ближайшей точкой окажется соседняя скважина, а '
    'не соседний замер в той же точке плана.\n\nУзлы, где точек в радиусе '
    'меньше нужного, остаются пропуском: пустота лучше выдуманного '
    'значения.\n\nСоседи набираются по секторам: окружность вокруг узла '
    'делится на равные части, и из каждой берётся своя доля ближайших точек. '
    'Без этого при анизотропии все соседи оказываются в одной скважине, '
    'потому что проба в стволе в сотни раз ближе соседней скважины, и '
    'обратные расстояния вырождаются в ближайшего соседа. Один сектор '
    'отключает деление.\n\nИсточник отметки задаётся отдельно. Плоский слой '
    'отдаёт нулевую Z у каждой точки, поэтому брать её из геометрии нельзя: '
    'все пробы легли бы в одну плоскость. Поле отметки годится, когда отметка'
    ' посчитана, а глубина от поверхности нужна пробам, где записана глубина,'
    ' а не отметка. Точка, для которой отметку получить не удалось, в расчёт '
    'не идёт, и число таких пишется в журнал.':
        'Computes a value at the nodes of a volume grid from points with '
        'elevation.\n\nAnisotropy is the ratio of the vertical scale to the '
        'horizontal one. Without it the nearest point turns out to be the '
        'neighbouring borehole rather than the neighbouring sample at the '
        'same place in plan.\n\nNodes with fewer points within the radius '
        'than needed stay a gap: emptiness beats an invented '
        'value.\n\nNeighbours are gathered by sectors: the circle around the '
        'node is split into equal parts and each gives its share of the '
        'nearest points. Without this, under anisotropy all the neighbours '
        'land in one borehole, because a sample in the hole is hundreds of '
        'times closer than the neighbouring hole, and inverse distances '
        'degenerate into nearest neighbour. One sector switches the split '
        'off.\n\nThe elevation source is set separately. A flat layer gives a'
        ' zero Z at every point, so taking it from the geometry will not do: '
        'all the samples would land in one plane. An elevation field suits a '
        'computed elevation, and depth below a surface suits samples that '
        'record a depth rather than an elevation. A point whose elevation '
        'could not be obtained is left out, and the number of those is '
        'written to the log.',
    'Источник отметки': 'Elevation source',
    'Высота геометрии (Z)': 'Geometry elevation (Z)',
    'Глубина от поверхности': 'Depth below a surface',
    'Поле отметки или глубины': 'Elevation or depth field',
    'Поверхность для отсчёта глубины':
        'Surface the depth is measured from',
    'Для этого источника отметки нужно поле.':
        'This elevation source needs a field.',
    'Для глубины нужна поверхность отсчёта.':
        'Depth needs a surface to measure from.',
    'Поверхность отсчёта не открылась.':
        'The reference surface did not open.',
    'Без отметки пропущено точек: %d.':
        'Points skipped for want of an elevation: %d.',
    'Все точки на одной отметке: куб не построить. Проверьте '
    'источник отметки.':
        'All the points share one elevation: a cube cannot be built. '
        'Check the elevation source.',
    'Считает значение в узлах объёмной сетки по точкам с '
    'высотой.\n\nАнизотропия это отношение вертикального масштаба к '
    'горизонтальному. Без неё ближайшей точкой окажется соседняя скважина, а '
    'не соседний замер в той же точке плана.\n\nУзлы, где точек в радиусе '
    'меньше наименьшего числа, остаются пропуском: пустота лучше выдуманного '
    'значения.\n\nСоседи набираются по секторам: окружность вокруг узла '
    'делится на равные части, и из каждой берётся своя доля ближайших точек. '
    'Без этого при анизотропии все соседи оказываются в одной скважине, '
    'потому что проба в стволе в сотни раз ближе соседней скважины, и '
    'обратные расстояния вырождаются в ближайшего соседа. Один сектор '
    'отключает деление.':
        'Computes a value at the nodes of a volume grid from points with '
        'elevation.\n\nAnisotropy is the ratio of the vertical scale to the '
        'horizontal one. Without it the nearest point turns out to be the '
        'neighbouring borehole rather than the neighbouring sample at the '
        'same place in plan.\n\nNodes with fewer points within the radius '
        'than the minimum stay a gap: emptiness beats an invented '
        'value.\n\nNeighbours are gathered by sectors: the circle around the '
        'node is split into equal parts and each gives its share of the '
        'nearest points. Without this, under anisotropy all the neighbours '
        'land in one borehole, because a sample in the hole is hundreds of '
        'times closer than the neighbouring hole, and inverse distances '
        'degenerate into nearest neighbour. One sector switches the split '
        'off.',
    'Вид маркера': 'Marker shape',
    'Круг (экранный)': 'Circle (on screen)',
    'Квадрат': 'Square',
    'Ромб': 'Diamond',
    'Треугольник': 'Triangle',
    'Крест': 'Cross',
    'Размер значка, м': 'Marker size, m',
    'Подписей не более': 'Labels at most',
    'Размер плоского значка в метрах, по ширине.':
        'The size of a flat marker in metres, across.',
    'Круг рисуется экранным значком: размер в пикселях, при '
    'приближении не растёт, стоит почти ничего. Остальные виды '
    'лежат в плане на отметке точки: размер в метрах, значок '
    'закрывается поверхностью и уходит под кровлю, но с высоты '
    'сплющивается.':
        'A circle is drawn as an on-screen marker: the size is in '
        'pixels, it does not grow when you zoom in and costs almost '
        'nothing. The other shapes lie in plan at the elevation of '
        'the point: the size is in metres, the marker is hidden by a '
        'surface and goes under a roof, but flattens when seen from '
        'above.',
    'Сколько подписей ставить, не больше. Каждая подпись это '
    'отдельный элемент отрисовки, поэтому число ограничено. Ноль '
    'означает «без подписей».':
        'How many labels to place at most. Every label is a separate '
        'drawing item, so the number is limited. Zero means «no '
        'labels».',
    'Поле подписи точек': 'Point label field',
    'Подписей точек: %d из %d.': 'Point labels: %d of %d.',
    'Поле, из которого берётся подпись точки. Подписи '
    'прореживаются: если рядом уже есть подписанная точка, текст '
    'не ставится, иначе они налезают друг на друга.':
        'The field the point label is taken from. Labels are thinned: '
        'if a labelled point is already near, the text is skipped, '
        'otherwise they overlap each other.',
    'Размер точки, px (0 - из стиля)':
        'Point size, px (0 means from the style)',
    'Размер точки в пикселях. Ноль означает «из стиля слоя»: размер '
    'маркера на карте задан в миллиметрах печати и пересчитывается '
    'от обычных двух миллиметров. Размер экранный, при приближении '
    'точка не растёт.':
        'Point size in pixels. Zero means «from the layer style»: the '
        'marker size on the map is set in print millimetres and is '
        'converted from the usual two. The size is on screen, so the '
        'point does not grow when you zoom in.',
    'Задать свой цвет': 'Set a custom colour',
    'Смещение по вертикали, м': 'Vertical offset, m',
    'Сдвиг слоя по вертикали в метрах, поверх выбранного источника '
    'высоты. Небольшой подъём убирает спор за глубину, когда линия '
    'лежит ровно на поверхности.':
        'A vertical shift of the layer in metres, applied on top of '
        'the chosen elevation source. A small lift removes the depth '
        'fight when a line lies exactly on the surface.',
    'Отметка с поверхности': 'Elevation from a surface',
    'Поверхность отметки': 'Elevation surface',
    'Поверхность, с которой берётся отметка. Значение читается '
    'в каждой вершине, поэтому объект ложится на рельеф, а не '
    'встаёт на общую отметку. Там, где у поверхности нет данных, '
    'объект обрезается.':
        'The surface the elevation is taken from. The value is read '
        'at every vertex, so the feature follows the relief instead '
        'of standing at one common elevation. Where the surface has '
        'no data, the feature is cut away.',
    'У слоя %s не выбрана поверхность отметки или она '
    'не открылась.':
        'Layer %s has no elevation surface chosen, or it did not '
        'open.',
    'Снять обрезку, наброски и точку опроса':
        'Clear the clip, the sketches and the query point',
    'Точка опроса убрана.': 'The query point is cleared.',
    'Перепроецировано слоёв: %d.': 'Layers reprojected: %d.',
    'шкала слоя %s': 'layer %s ramp',
    'Стиль слоя %s: цветов %d, скрыто классами %d, первые %s':
        'Layer %s style: %d colours, %d hidden by classes, first %s',
    'Предел вершин в сцене (тысяч)': 'Vertex limit for the scene (thousands)',
    'В слое %s объектов %d, показаны первые %d: набрано %d вершин '
    'из %d. Предел вершин меняется в свойствах сцены.':
        'Layer %s has %d features, the first %d are shown: %d vertices '
        'of %d were taken. The vertex limit is set in the scene '
        'properties.',
    'Сколько вершин отдаётся на всю сцену. Бюджет делится между '
    'слоями, и объекты, на которые его не хватило, в сцену не попадают: '
    'об этом пишет строка состояния. Поднимайте, если тела показаны '
    'не полностью.':
        'How many vertices the whole scene gets. The budget is split '
        'between layers, and features it did not stretch to are left '
        'out of the scene: the status line says so. Raise it if bodies '
        'are shown incomplete.',
    'Обновить сцену: настройки изменились':
        'Rebuild the scene: settings have changed',
    'Настройки изменились. Нажмите «Обновить сцену».':
        'Settings have changed. Press «Rebuild the scene».',
    'Обычно сцена считается по кнопке «Обновить сцену», а отметки '
    'и ползунки только записывают, что показать. С этой галкой '
    'сцена пересобирается сразу на каждую правку: удобно '
    'на лёгких данных.':
        'Normally the scene is computed by the «Rebuild the scene» '
        'button, and the check marks and sliders only record what '
        'to show. With this box ticked the scene is rebuilt on '
        'every edit at once: handy on light data.',
    'Проб много: интерполяция в объёме считает узел по всем '
    'пробам, и время растёт с их числом. Увеличьте длину пробы '
    'или уменьшите число скважин.':
        'There are many samples: interpolation in three dimensions '
        'weighs every node against all of them, and the time grows '
        'with their number. Raise the sample length or reduce the '
        'number of boreholes.',
    'Слой %s: видимых граней %d, это больше предела %d. Поднимите '
    'отсечку, уменьшите число интервалов окраски или загрубите '
    'куб.':
        'Layer %s: %d visible faces, which is above the limit of '
        '%d. Raise the cutoff, reduce the number of colour '
        'intervals, or coarsen the cube.',
    'Убирать защипы по ребру': 'Remove edge pinches',
    'Защипов по ребру: %d.': 'Edge pinches: %d.',
    'Защипы убраны, добавлено ячеек: %d.':
        'Pinches removed, cells added: %d.',
    'Защипы оставлены: рёбра в них принадлежат четырём граням, '
    'и замкнутой оболочка не будет.':
        'Pinches are kept: their edges belong to four faces, and '
        'the shell will not be watertight.',
    'Строит тело по отсечке коробками ячеек: MULTIPOLYGON Z, объект на '
    'интервал окраски.\n\nСтроятся только видимые грани. Грань между двумя '
    'занятыми соседями не видна никогда, поэтому её отбрасывают: на кубе '
    'двести на двести на сто это сто двадцать шесть тысяч граней вместо '
    'двадцати четырёх миллионов.\n\nФлаг «Сливать соседние грани» делает '
    'сцену лёгкой, но ломает замкнутость: длинный прямоугольник упирается в '
    'два коротких, общего ребра у них нет. Для подсчёта объёма и проверки '
    'замкнутости флаг надо снять, тогда каждое ребро принадлежит ровно двум '
    'граням.\n\nПоля: cls (интервал окраски), vmin и vmax (границы '
    'интервала), faces (граней в объекте), shell (единица у тела).\n\nЗащип '
    'по ребру это касание двух ячеек одной диагональю. Дырой он не является и'
    ' объём не портит, но ребро в нём принадлежит четырём граням, и проверка '
    'замкнутости такое тело отвергает. Флаг «Убирать защипы по ребру» '
    'заполняет угол одной ячейкой, и касание становится по грани.':
        'Builds a body from cells above the cutoff as boxes: MULTIPOLYGON Z, '
        'one feature per colour interval.\n\nOnly visible faces are built. A '
        'face between two occupied neighbours is never seen, so it is '
        'dropped: on a two hundred by two hundred by one hundred cube that is'
        ' one hundred and twenty six thousand faces instead of twenty four '
        'million.\n\nThe «Merge neighbouring faces» flag makes the scene '
        'light but breaks watertightness: a long rectangle meets two short '
        'ones and they share no edge. For volume computation and for a '
        'watertightness check the flag must be cleared, and then every edge '
        'belongs to exactly two faces.\n\nFields: cls (colour interval), vmin'
        ' and vmax (interval bounds), faces (faces in the feature), shell '
        '(one for a body).\n\nAn edge pinch is two cells touching along a '
        'single diagonal. It is not a hole and does not spoil the volume, but'
        ' its edge belongs to four faces and a watertightness check rejects '
        'such a body. The «Remove edge pinches» flag fills the corner with '
        'one cell, and the contact becomes a face contact.',
    '2.03 Куб в блочную модель': '2.03 Cube to a block model',
    '2.04 Тело куба вокселями': '2.04 Cube body as voxels',
    'Куб значений (каналы это уровни)':
        'Cube of values (bands are levels)',
    'Отсечка': 'Cutoff',
    'Применять отсечку': 'Apply the cutoff',
    'Контур подсчёта': 'Computation contour',
    'Интервалов окраски (0 - без классов)':
        'Colour intervals (0 means no classes)',
    'Интервалов окраски (0 - одним телом)':
        'Colour intervals (0 means a single body)',
    'Плотность, т/м3 (0 - без пересчёта)':
        'Density, t/m3 (0 means no conversion)',
    'Сливать соседние грани': 'Merge neighbouring faces',
    'Блочная модель': 'Block model',
    'Тело вокселями': 'Body as voxels',
    'Не задан куб значений.': 'No cube of values is set.',
    'Слою нужен многоканальный грид: каналы это уровни куба.':
        'The layer needs a multiband grid: bands are cube levels.',
    'Не удалось создать слой блочной модели.':
        'Could not create the block model layer.',
    'Не удалось создать слой тела.': 'Could not create the body layer.',
    'Занятых ячеек не осталось: проверьте отсечку и контур.':
        'No occupied cells are left: check the cutoff and the contour.',
    'По отсечке ячеек не осталось.': 'No cells are left at the cutoff.',
    'Модель слишком велика: поднимите отсечку или уменьшите число интервалов.':
        'The model is too large: raise the cutoff or reduce the number of '
        'intervals.',
    'Куб: %d x %d x %d, отметка первого уровня %.3f, шаг %.3f.':
        'Cube: %d x %d x %d, first level at %.3f, step %.3f.',
    'Контур оставил ячеек в плане: %d из %d.':
        'The contour left %d cells of %d in plan.',
    'Блоков: %d из %d ячеек куба, объём блока %.3f м3.':
        'Blocks: %d of %d cube cells, block volume %.3f m3.',
    'Значения: %.3f .. %.3f.': 'Values: %.3f .. %.3f.',
    'Суммарная масса: %.0f т.': 'Total mass: %.0f t.',
    'Ячеек: %d, видимых граней: %d, треугольников: %d.':
        'Cells: %d, visible faces: %d, triangles: %d.',
    'Объектов: %d.': 'Features: %d.',
    'Грани слиты. Замкнутой такая оболочка не будет: для подсчёта объёма '
    'снимите флаг слияния.':
        'Faces are merged. Such a shell will not be watertight: clear the '
        'merge flag to compute volume.',
    'Слияние делает сцену в разы легче, но оболочка перестаёт быть замкнутой:'
    ' длинный прямоугольник упирается в два коротких, общего ребра у них нет.'
    ' Снимите флаг, если по этой модели считается объём.':
        'Merging makes the scene many times lighter, but the shell stops '
        'being watertight: a long rectangle meets two short ones and they '
        'share no edge. Clear the flag if volume is computed on this model.',
    'Переводит куб значений в блочную модель: точку-центроид на каждую '
    'занятую ячейку.\n\nПоля: bid (номер блока), lev (уровень), row и col '
    '(ячейка грида), x, y, z (центр блока), dx, dy, dz (размер блока), vol '
    '(объём), val (значение), cls (номер интервала окраски), при заданной '
    'плотности ещё dens и ore_t.\n\nПропуски и ячейки ниже отсечки не '
    'выгружаются. Модель выходит разреженной, и весит она на порядок меньше '
    'полного параллелепипеда с пустыми краями.\n\nДальше работает векторный '
    'аппарат QGIS: фильтры выражениями, соединение внешних таблиц, '
    'калькулятор полей. Тот же слой показывается коробками в окне просмотра.':
        'Turns a cube of values into a block model: one centroid point per '
        'occupied cell.\n\nFields: bid (block number), lev (level), row and '
        'col (grid cell), x, y, z (block centre), dx, dy, dz (block size), '
        'vol (volume), val (value), cls (colour interval number), and dens '
        'with ore_t when a density is given.\n\nGaps and cells below the '
        'cutoff are not written out. The model comes out sparse and weighs an'
        ' order of magnitude less than a full box with empty edges.\n\nThe '
        'usual QGIS vector machinery works from there: expression filters, '
        'joins of external tables, the field calculator. The same layer is '
        'shown as boxes in the viewer.',
    'X левого нижнего угла': 'X of the lower left corner',
    'Y левого нижнего угла': 'Y of the lower left corner',
    'Ширина площадки, м': 'Site width, m',
    'Высота площадки, м (0 - как ширина)':
        'Site height, m (0 means the same as the width)',
    'Воксели по кубу': 'Voxels from the cube',
    'Отсечка куба': 'Cube cutoff',
    'Интервалов окраски': 'Colour intervals',
    'На сколько интервалов раскладывается содержание при окраске вокселей. '
    'Соседние грани одного интервала сливаются в один прямоугольник, поэтому '
    'чем меньше интервалов, тем легче сцена.':
        'How many intervals the grade is split into when colouring voxels. '
        'Neighbouring faces of one interval merge into a single rectangle, so'
        ' the fewer the intervals, the lighter the scene.',
    'Воксели %s: ячеек %d, видимых граней %d, прямоугольников %d.':
        'Voxels %s: cells %d, visible faces %d, rectangles %d.',
    'Слой %s: по отсечке %.3f ячеек не осталось.':
        'Layer %s: no cells left at the cutoff of %.3f.',
    'Слой %s: воксельная модель слишком велика. Поднимите отсечку или '
    'уменьшите число интервалов окраски.':
        'Layer %s: the voxel model is too large. Raise the cutoff or reduce '
        'the number of colour intervals.',
    '2.01 Демонстрационные скважины в объёме':
        '2.01 Demonstration boreholes in three dimensions',
    'Тип залежи': 'Deposit type',
    'Пласт со складкой и падением': 'Folded and dipping bed',
    'Линза': 'Lens',
    'Крутая жила': 'Steep vein',
    'Длина пробы, м': 'Sample length, m',
    'Отметка поверхности, м': 'Surface elevation, m',
    'Глубина разбуривания, м': 'Drilling depth, m',
    'Шум опробования, доля': 'Sampling noise, a share',
    'Содержание в ядре сверх фона': 'Core grade above background',
    'Фон во вмещающих породах': 'Background in the host rock',
    'Общий наклон содержаний, доля': 'Overall grade trend, a share',
    'Доля недобуренных скважин': 'Share of holes stopped short',
    'Наклон стволов, градусов': 'Hole inclination, degrees',
    'Пробы с содержаниями': 'Samples with grades',
    'Не удалось создать слой проб.':
        'Could not create the sample layer.',
    'Скважин: %d, проб: %d, длина пробы %.2f м.':
        'Boreholes: %d, samples: %d, sample length %.2f m.',
    'Площадка: %.0f x %.0f м от (%.0f, %.0f).':
        'Site: %.0f x %.0f m from (%.0f, %.0f).',
    'Устья: %.1f .. %.1f м, забои: %.1f .. %.1f м.':
        'Collars: %.1f .. %.1f m, hole bottoms: %.1f .. %.1f m.',
    'Содержание: %.3f .. %.3f, отсечка %.3f.':
        'Grade: %.3f .. %.3f, cutoff %.3f.',
    'Проб внутри тела: %d из %d.':
        'Samples inside the body: %d of %d.',
    'Ни одна проба не попала в тело: проверьте глубину разбуривания и охват '
    'площадки.':
        'No sample fell inside the body: check the drilling depth and the '
        'site extent.',
    'Создаёт скважины с опробованием по интервалам: сеть со сбивкой, разная '
    'глубина, часть скважин недобурена, устья по рельефу.\n\nТип залежи '
    'задаёт геометрию тела. Пласт со складкой и падением нужен, чтобы '
    'увидеть, как уровни куба режут залежь поперёк. Линза изотропна и проще '
    'всех. Крутая жила проверяет обратный случай, когда тело почти '
    'вертикально.\n\nПоля: hole (номер скважины), from_m и to_m (интервал '
    'пробы от устья вниз), grade (содержание с шумом), truth (содержание по '
    'модели, без шума), zone (единица внутри тела).\n\nШум логнормальный, '
    'отрицательных содержаний не возникает. Граница тела проходит там, где '
    'содержание падает до половины ядра над фоном - это и есть отсечка, она '
    'печатается в журнал.':
        'Creates boreholes sampled by intervals: a jittered grid, varying '
        'depth, some holes stopped short, collars following the '
        'relief.\n\nThe deposit type sets the shape of the body. A folded and'
        ' dipping bed shows the main point: cube levels cut the deposit '
        'across. A lens is isotropic and the simplest case. A steep vein is '
        'the opposite extreme, where the body is nearly vertical.\n\nFields: '
        'hole (borehole number), from_m and to_m (sample interval measured '
        'down from the collar), grade (assay with noise), truth (grade from '
        'the model, no noise), zone (one inside the body).\n\nNoise is '
        'lognormal, so no negative grades appear. The boundary of the body is'
        ' where the grade falls to half the core value above background - '
        'that is the cutoff, and it is printed to the log.',
    ' Вершин: %d.': ' Vertices: %d.',
    '(нет)': '(none)',
    '1. Пласт и блочная модель': '1. The bed and block model',
    '1.01 Собрать грид пласта': '1.01 Assemble a bed grid',
    '1.02 Калькулятор пласта': '1.02 Bed calculator',
    '1.03 Грид пласта в блочную модель': '1.03 Bed grid to a block model',
    '1.04 Поверхности в 3D (меши)': '1.04 Surfaces to 3D (meshes)',
    '1.05 Домены в канал пласта': '1.05 Domains to a bed band',
    '1.06 Разность запасов (списание)': '1.06 Reserve difference (write-off)',
    '1.07 Создать пример данных (демо)': '1.07 Create sample data (demo)',
    '2. 3D-интерполяция': '2. 3D interpolation',
    '2.02 Интерполяция точек в объёме': '2.02 Interpolating points in 3D',
    '3D-просмотр недоступен в этой установке плагина.':
        'The 3D viewer is not available in this plugin installation.',
    '3D-просмотр поверхностей': '3D surface viewer',
    '3D-просмотр поверхностей Isoliner': 'Isoliner 3D surface viewer',
    '3D-просмотр поверхностей…': '3D surface viewer…',
    'HTML-файлы (*.html)': 'HTML files (*.html)',
    'Isoliner3D': 'Isoliner3D',
    'Isoliner3D - 3D-просмотр поверхностей': 'Isoliner3D - 3D surface viewer',
    'Isoliner3D развивается на задачах реальных предприятий. Если вашему '
    'производству не хватает функции - напишите нам: '
    'https://www.informpp.ru/главная-страница/предприятиям':
        'Isoliner3D grows on the tasks of real mining operations. If your '
        'production is missing a feature - contact us: '
        'https://www.informpp.ru/главная-страница/предприятиям',
    'Авто': 'Auto',
    'Анизотропия (вертикаль к горизонтали)':
        'The anisotropy (vertical to horizontal)',
    'Ближний сосед': 'The nearest neighbour',
    'Блоков выгружено: %d.': 'Blocks exported: %d.',
    'Блочная модель (центроиды)': 'Block model (centroids)',
    'Блочная модель: %s': 'Block model: %s',
    'В выгрузку: %s, вершин %d, граней %d':
        'To the export: %s, %d vertices, %d faces',
    'В выгрузку: %s, вершин %d, элементов %d':
        'To the export: %s, %d vertices, %d elements',
    'В определении разреза нет полей ox и oy: чертёж наложить не по чему. '
    'Постройте разрез текущей версией Isoliner.':
        'The section definition has no ox and oy fields: there is nothing to '
        'drape the drawing by. Build the section with the current version of '
        'Isoliner.',
    'В слое %s объектов %d, показаны первые %d.':
        'The layer %s holds %d features, the first %d are shown.',
    'Вертикальное преувеличение': 'Vertical exaggeration',
    'Верх призмы': 'Prism top',
    'Верх: низ плюс высота из поля': 'Top: the bottom plus a height field',
    'Верх: поле верха': 'Top: the top field',
    'Вид сверху, план': 'Top view, a plan',
    'Вложенные контуры уровней осмысленно смотреть линиями. Заливка нужна '
    'телам пласта и полиэдрам.':
        'Nested level contours make sense as lines. The fill is for bed '
        'bodies and polyhedra.',
    'Все': 'All',
    'Выгружать нечего: сцена пуста.': 'Nothing to export: the scene is empty.',
    'Выгрузить сцену': 'Export the scene',
    'Выгрузка не удалась: %s': 'The export failed: %s',
    'Выдать как TIN (триангулировать)': 'Output as TIN (triangulate)',
    'Глубина скважины, м': 'The depth of a hole, m',
    'Граней: %d.': 'Patches: %d.',
    'Грид не открылся.': 'The grid did not open.',
    'Грид не открылся: %s': 'Grid could not be opened: %s',
    'Грид пласта': 'Bed grid',
    'Грид пласта (канал 1 кровля, канал 2 подошва)':
        'Bed grid (band 1 roof, band 2 bottom)',
    'Грид пласта записан: каналов %d.': 'Bed grid written: %d bands.',
    'Грид пласта с каналом domain': 'Bed grid with a domain band',
    'Грид пласта с мощностью и запасами':
        'Bed grid with thickness and reserves',
    'Грид пропущен (мал или пуст): %s':
        'Grid skipped (too small or empty): %s',
    'Гриды не открылись.': 'The grids could not be opened.',
    'Группа: %s': 'Group: %s',
    'Диапазон Z: %.3f .. %.3f (ед. карты).':
        'Z range: %.3f .. %.3f (map units).',
    'Для контура нужно хотя бы три вершины.':
        'A contour needs at least three vertices.',
    'Для линии нужно хотя бы две вершины.':
        'A line needs at least two vertices.',
    'Для текстуры нет видимых слоёв карты.':
        'There are no visible map layers for the texture.',
    'Домены записаны в канал %d. Ячеек в доменах: %d.':
        'Domains written to band %d. Cells in domains: %d.',
    'Завершить линию и резать по ней': 'Finish the line and cut along it',
    'Загружено алгоритмов: %d': 'Algorithms loaded: %d',
    'Задайте грид или охват: карте нужны границы.':
        'Give a grid or an extent: the map needs its bounds.',
    'Замкнуть контур и обрезать сцену': 'Close the contour and clip the scene',
    'Запасы металла': 'Metal reserves',
    'Запасы руды': 'Ore reserves',
    'Заполнено узлов: %d из %d': 'Nodes filled: %d of %d',
    'Зерно случайности': 'The random seed',
    'Изоповерхность по кубу': 'An isosurface from a cube',
    'Инструмент: %s': 'Tool: %s',
    'Источник высоты': 'Elevation source',
    'Как есть': 'As is',
    'Калькулятор пласта': 'Bed calculator',
    'Канал атрибута': 'Attribute band',
    'Канал высот (Z)': 'Elevation band (Z)',
    'Канал кровли': 'Roof band',
    'Канал плотности (пусто - брать значение выше)':
        'Density band (empty - use the value above)',
    'Канал подошвы': 'Bottom band',
    'Канал содержания (пусто - без содержания)':
        'Content band (empty - no content)',
    'Канал содержания вне грида.': 'The content band is outside the grid.',
    'Карта (демо)': 'Map (demo)',
    'Карта (растр для текстуры)': 'Map (raster for a texture)',
    'Карта для текстуры не отрисовалась.':
        'The map for the texture did not render.',
    'Карта проекта (текстура)': 'Project map (texture)',
    'Карта: %d на %d пикселей.': 'The map: %d by %d pixels.',
    'Карта: клеток координатной сетки': 'Map: graticule cells',
    'Карта: по охвату грида (растр)': 'Map: by the extent of a grid (raster)',
    'Карта: полей пластов': 'Map: bed fields',
    'Карта: сторона картинки, пикселей': 'Map: image side, pixels',
    'Контур (нарисован)': 'Contour (drawn)',
    'Контур ещё не нарисован.': 'No contour has been drawn yet.',
    'Контур замкнут: вершин %d.': 'The contour is closed: %d vertices.',
    'Контур подсчёта (полигоны, необязательно)':
        'Reserve contour (polygons, optional)',
    'Контур сохранён слоем проекта.':
        'The contour is saved as a project layer.',
    'Контуром': 'As outlines',
    'Коридор вдоль линии': 'A corridor along the line',
    'Коридор, полуширина': 'Corridor, half-width',
    'Кровля (растр)': 'Roof (raster)',
    'Куб': 'Cube',
    'Куб (демо)': 'Cube (demo)',
    'Куб значений': 'A cube of values',
    'Кусок': 'The piece',
    'Линий: %d.': 'Lines: %d.',
    'Линия готова: вершин %d, коридор %.0f.':
        'The line is ready: %d vertices, corridor %.0f.',
    'Линия становится вертикальной лентой от zmin до zmax из полей '
    'определения разреза.':
        'The line becomes a vertical ribbon from zmin to zmax taken from the '
        'section definition fields.',
    'Масштаб Z (вертикальное преувеличение)':
        'Z scale (vertical exaggeration)',
    'Метод': 'The method',
    'Меш записан: %s (узлов %d, треугольников %d).':
        'Mesh written: %s (%d nodes, %d triangles).',
    'Модель «было» (центроиды)': 'The "before" model (centroids)',
    'Модель «стало» (центроиды)': 'The "after" model (centroids)',
    'Мощность средняя / мин / макс': 'Thickness mean / min / max',
    'Мощность, ед. карты': 'Thickness, map units',
    'Наименьшее число точек': 'The smallest number of points',
    'Нарисованная линия': 'The drawn line',
    'Нарисованный контур': 'The drawn contour',
    'Настройки сцены взяты из проекта.':
        'The scene settings are taken from the project.',
    'Нативный тип {0} на этой сборке недоступен - вывод как MultiPolygon Z. '
    'Нативный PolyhedralSurface / TIN и QSFCGAL доступны с QGIS 3.40.':
        'The native {0} type is unavailable on this build, output as '
        'MultiPolygon Z. Native PolyhedralSurface / TIN and QSFCGAL are '
        'available from QGIS 3.40.',
    'Не задан выходной слой. Укажите «Тело (демо)» (например, временный '
    'слой).':
        'No output layer is set. Specify "Body (demo)" (for example, a '
        'temporary layer).',
    'Не удалось добавить %s: %s': 'Could not add %s: %s',
    'Не удалось разнести свиту по слоям (%s) - вывод одним слоем.':
        'Could not split the suite into layers (%s) - output as one layer.',
    'Не удалось собрать геометрию из WKT.':
        'Could not build geometry from WKT.',
    'Не удалось сохранить состояние сцены: %s':
        'The scene state could not be saved: %s',
    'Низ призмы берётся с этой поверхности: подошва дома садится на рельеф, '
    'а не на заданную отметку.':
        'The bottom of the prism is taken from this surface: a building sits '
        'on the relief rather than on a fixed elevation.',
    'Низ призмы с поверхности': 'Prism bottom from a surface',
    'Ничего': 'None',
    'Нужен многоканальный грид пласта (каналы 1 и 2).':
        'A multiband bed grid is required (bands 1 and 2).',
    'Нужен хотя бы один грид.': 'At least one grid is required.',
    'Обновить сцену': 'Update the scene',
    'Обновлять автоматически': 'Update automatically',
    'Оболочка НЕ замкнута: открытых рёбер %d.':
        'Shell is NOT closed: open edges %d.',
    'Оболочка замкнута (водонепроницаема).': 'Shell is closed (watertight).',
    'Обратные расстояния': 'Inverse distances',
    'Обрезка по контуру': 'Clip by a contour',
    'Обрезка снята, сцена показана целиком.':
        'The clip is off, the whole scene is shown.',
    'Объектов: %d, граней всего: %d.': 'Objects: %d, faces total: %d.',
    'Объём': 'Volume',
    'Окраска': 'Colouring',
    'Окраска: %s [%.4g … %.4g].': 'Colour: %s [%.4g … %.4g].',
    'Оставить внутри': 'Keep what is inside',
    'Отметка залегания (подошва), ед. карты':
        'Base elevation (floor), map units',
    'Отметка из поля': 'Elevation from a field',
    'Отсечка: внутрь тела попадает всё, что не меньше этого значения. Каналы '
    'грида считаются уровнями куба.':
        'The cutoff: everything not less than this value goes inside the '
        'body. The bands of the grid are taken as the levels of the cube.',
    'Отчёт (HTML)': 'Report (HTML)',
    'Охват (окно вида) - размещение и размер':
        'Extent (map view) - placement and size',
    'Палитра': 'Palette',
    'Папка для мешей (2DM)': 'Folder for meshes (2DM)',
    'Параллельная проекция вместо перспективной':
        'A parallel projection instead of a perspective one',
    'Параметры (растры, берётся канал 1)':
        'Parameters (rasters, band 1 is taken)',
    'Параметры слоя': 'Layer settings',
    'Переводит многоканальный грид пласта в блочную модель: точку-центроид '
    'на каждую валидную ячейку. Атрибуты: строка и столбец ячейки, '
    'координаты, верх (top), низ (bot), мощность (thick), объём (vol), '
    'тоннаж руды (ore_t) через плотность и все каналы параметров под их '
    'именами из описаний.\n\nДальше работает векторный аппарат QGIS: фильтры '
    'выражениями, join внешних таблиц, калькулятор полей - модель '
    'наращивается атрибутами без пересоздания. Контур ограничивает выгрузку '
    'подсчётным блоком или доменом.\n\nПараметр «Слоёв по вертикали» делит '
    'каждую колонку на N блоков между кровлей и подошвой: у каждого свои '
    'z_from, z_to, номер слоя lay и доля объёма. Содержание копируется в '
    'под-блоки (по вертикали оно не разбурено). Это заготовка настоящей '
    '3D-модели.\n\nПлотность берётся из числа выше или, если задан «Канал '
    'плотности», из этого канала грида поячеечно - для переменной по площади '
    'плотности руды.':
        'Turns a multiband bed grid into a block model: a centroid point per '
        'valid cell. Attributes: the cell row and column, the coordinates, '
        'the top, the bottom (bot), the thickness (thick), the volume (vol), '
        'the ore tonnage (ore_t) via the density and all the parameter bands '
        'under their names from the descriptions.\n\nThen the QGIS vector '
        'toolbox works: expression filters, joins of external tables, the '
        'field calculator - the model grows by attributes without a rebuild. '
        'The contour limits the export to a reserve block or a '
        'domain.\n\nThe "Vertical layers" parameter splits every column into '
        'N blocks between the roof and the bottom: each gets its own z_from, '
        'z_to, the layer number lay and a share of the volume. The content '
        'is copied into the sub-blocks (it is not drilled vertically). This '
        'is a groundwork for a true 3D model.\n\nThe density is taken from '
        'the number above or, if a "Density band" is set, from that grid '
        'band per cell - for an areally variable ore density.',
    'Перестройка сцены: всего %.2f с (%s). Треугольников %s, вершин %s, '
    'объектов %d, память около %.0f МБ, прочитано гридов %d, взято из кэша '
    '%d.':
        'Scene rebuild: %.2f s in total (%s). Triangles %s, vertices %s, '
        'items %d, memory about %.0f MB, grids read %d, taken from cache %d.',
    'Пласт (демо)': 'Bed (demo)',
    'Пластов в свите': 'Beds in the suite',
    'Плоско, на нуле': 'Flat, at zero',
    'Плоскостей разреза: %d.': 'Section planes: %d.',
    'Плотность': 'Density',
    'Плотность руды, т/м³': 'Ore density, t/m³',
    'Площадь подсчёта': 'Computed area',
    'Поверхности 3D': '3D surfaces',
    'Поверхности-гриды': 'Surface grids',
    'Поверхность': 'Surface',
    'Подошва (растр)': 'Bottom (raster)',
    'Показывать плоскостью разреза': 'Show as a section plane',
    'Показывать разметку: контур и линию разреза':
        'Show the markup: the contour and the section line',
    'Поле верха или высоты': 'The top or height field',
    'Поле верха призмы либо высоты над низом, смотря что выбрано строкой '
    'выше.':
        'The field of the prism top or of the height above the bottom, '
        'depending on the row above.',
    'Поле запаса': 'Reserve field',
    'Поле значения': 'The value field',
    'Поле кода домена (число, необязательно)':
        'Domain code field (numeric, optional)',
    'Поле отметки': 'Elevation field',
    'Поле подписи скважин': 'Borehole label field',
    'Полигональный слой': 'Polygon layer',
    'Полигональный слой, по которому режется сцена. Годится любой замкнутый '
    'контур: подсчётный блок, лицензионный участок, нарисованный от руки '
    'полигон.':
        'The polygon layer the scene is cut by. Any closed contour will do: '
        'a mining block, a licence area, a polygon drawn by hand.',
    'Полигоны доменов': 'Domain polygons',
    'Положить кадр сцены в буфер обмена (Ctrl+C)':
        'Put a frame of the scene on the clipboard (Ctrl+C)',
    'Полуширина коридора вдоль линии, в единицах карты. Профиль разреза и '
    'данные по обе стороны от него.':
        'The half-width of the corridor along the line, in map units. The '
        'section profile and the data on both sides of it.',
    'Поля отметок': 'Elevation fields',
    'Правка свойств сразу пересобирает сцену. На тяжёлой сцене снимите галку '
    'и пользуйтесь кнопкой.':
        'Editing the properties rebuilds the scene at once. On a heavy scene '
        'untick this and use the button.',
    'Призмой (от поля до поля)': 'As a prism (from field to field)',
    'Применить вертикальное преувеличение %.2f?\nДа - модель как на '
    'экране.\nНет - настоящие высоты, годные для расчёта.':
        'Apply the vertical exaggeration %.2f?\nYes - the model as on '
        'screen.\nNo - true elevations, fit for calculation.',
    'Пример': 'Example',
    'Прозрачность поверхностей (процентов)': 'Surface transparency (percent)',
    'Пропущено: %s': 'Skipped: %s',
    'Прореживание узлов (каждый N-й)': 'Node thinning (every Nth)',
    'Радиус поиска, м (0 - авто)': 'The search radius, m (0 is automatic)',
    'Разбиение тела пласта (ячеек по стороне)':
        'Bed body resolution (cells per side)',
    'Разнос по Z (шаг вниз)': 'Z spacing (step down)',
    'Разнос по Z (шаг на каждый следующий грид)':
        'Z spacing (step per next grid)',
    'Разность (центроиды)': 'Difference (centroids)',
    'Разрез': 'Section',
    'Растеризует полигоны доменов в добавочный канал грида пласта: каждой '
    'ячейке присваивается код домена, в который она попадает (0 - вне '
    'доменов). Код берётся из числового поля слоя или, если поле не задано, '
    'это порядковый номер объекта от 1. Каналы исходного грида сохраняются, '
    'канал «domain» дописывается последним.\n\nДальше домен работает как '
    'обычный параметр: калькулятор пласта считает по контуру домена, блочная '
    'модель фильтруется по коду. Списание запасов - это разность двух '
    'состояний домена: посчитайте запасы по контуру до и после погашения, '
    'вычтите. Контуры доменов должны лежать в той же системе координат, что '
    'и грид.':
        'Rasterises domain polygons into an extra band of the bed grid: each '
        'cell gets the code of the domain it falls into (0 - outside the '
        'domains). The code is taken from a numeric field of the layer or, '
        'if no field is set, it is the feature order number from 1. The '
        'source grid bands are kept, the "domain" band is appended '
        'last.\n\nThen the domain works as an ordinary parameter: the bed '
        'calculator sums over the domain contour, the block model is '
        'filtered by the code. Reserve write-off is the difference of two '
        'domain states: compute the reserves over the contour before and '
        'after the mining, subtract. The domain contours must be in the same '
        'CRS as the grid.',
    'Режим': 'Mode',
    'Рисование отменено.': 'The drawing is cancelled.',
    'Рисовать контур по поверхности: клик ставит вершину.':
        'Draw a contour on the surface: a click adds a vertex.',
    'Рисую контур. Клик ставит вершину, кнопки рядом: снять последнюю, '
    'замкнуть.':
        'Drawing a contour. A click adds a vertex, the buttons alongside '
        'remove the last one and close it.',
    'Руководство Isoliner3D в формате PDF': 'The Isoliner3D manual in PDF',
    'Сборка сцены не удалась: %s': 'The scene could not be built: %s',
    'Свита (стопка складчатых пластов)': 'Suite (stack of folded beds)',
    'Свита x%d (демо)': 'Suite x%d (demo)',
    'Свита загружена отдельными слоями по пласту: %d.':
        'Suite loaded as separate per-bed layers: %d.',
    'Свита: пласт %d': 'Suite: bed %d',
    'Свой цвет': 'Custom colour',
    'Свой цвет слоя': 'Custom layer colour',
    'Свойства': 'Properties',
    'Свойства слоя: %s': 'Layer properties: %s',
    'Свойства сцены': 'Scene properties',
    'Свойства сцены: двойной клик': 'Scene properties: double-click',
    'Свойства…': 'Properties…',
    'Своя высота геометрии (Z)': 'The geometry\'s own elevation (Z)',
    'Сетка: %d x %d x %d, узлов %d': 'The grid: %d x %d x %d, %d nodes',
    'Скважин': 'Holes',
    'Скважин: %d.': 'Boreholes: %d.',
    'Скважины (стволы по отметкам)': 'Boreholes (stems by elevations)',
    'Скопировать не удалось: %s': 'The copy failed: %s',
    'Слева от линии': 'To the left of the line',
    'Слой %s: все %d объектов плоские, отметки от %.1f до %.1f. Объёма в '
    'геометрии нет, для ступеней возьмите показ призмой.':
        'The layer %s: all %d features are flat, elevations from %.1f to '
        '%.1f. There is no volume in the geometry, use the prism display for '
        'steps.',
    'Слой %s: у %d тел объём в поле volume больше их собственного '
    'габарита, то есть неверен. Такие слои выгружены сборкой до 0.74.1, '
    'где счёт объёма терял значащие цифры в настоящих координатах. '
    'Выгрузите оболочки заново.':
        'Layer %s: for %d bodies the volume in the volume field is larger '
        'than their own bounding box, so it is wrong. Such layers were '
        'exported by a build before 0.74.1, where the volume computation '
        'lost significant digits in real coordinates. Export the shells '
        'again.',
    'Слой %s: у %d объектов нет отметок низа или верха.':
        'The layer %s: %d features have no bottom or top elevation.',
    'Слой меша не загрузился: %s': 'Mesh layer failed to load: %s',
    'Слою %s нужен многоканальный грид: каналы это уровни куба.':
        'The layer %s needs a multiband grid: the bands are the levels of '
        'the cube.',
    'Слой %s - это грид пласта: каналы кровля и подошва, а не уровни куба. '
    'Разметки по Z у него нет. Кубовые режимы к нему неприменимы, для него '
    'режим «Тело пласта».':
        'The layer %s is a bed grid: its bands are a roof and a floor, not '
        'the levels of a cube, and it carries no Z marking. The cube modes '
        'do not apply to it, its mode is Bed body.',
    'У слоя %s нет разметки куба по Z (Z0 и DZ). Уровни взяты от нуля '
    'с шагом единица, и куб встанет не на своё место по высоте.':
        'The layer %s carries no Z marking of the cube (Z0 and DZ). The '
        'levels are taken from zero with a step of one, and the cube will '
        'stand at the wrong height.',
    'Слоёв по вертикали (деление колонки)': 'Vertical layers (column split)',
    'Смещение Z': 'Z offset',
    'Снимок скопирован в буфер обмена.': 'The snapshot is on the clipboard.',
    'Снимок сохранён: %s': 'Snapshot saved: %s',
    'Снять последнюю вершину': 'Remove the last vertex',
    'Собирает многоканальный грид пласта по конвенции плагина: канал 1 - '
    'кровля, канал 2 - подошва, каналы 3 и далее - параметры (содержание, '
    'минтип и любые другие). Кровля задаёт сетку результата; подошва и '
    'параметры билинейно приводятся к ней, поэтому исходные гриды могут '
    'иметь разные сетки. Имена каналов записываются в описания: «кровля», '
    '«подошва», далее имена слоёв параметров.\n\nОдин собранный файл кормит '
    '«Состав пласта на разрез» (каналы 1/2/3), 3D-просмотр (тела пластов) и '
    'экспорт в меши - это шаг к блочной модели, где новые параметры '
    'добавляются каналами.':
        'Assembles a multiband bed grid by the plugin convention: band 1 - '
        'the roof, band 2 - the bottom, bands 3 and further - parameters '
        '(content, mineral type and any others). The roof sets the output '
        'grid; the bottom and the parameters are resampled to it bilinearly, '
        'so the input grids may have different grids. The band names are '
        'written into the descriptions: roof, bottom, then the names of the '
        'parameter layers.\n\nOne assembled file feeds Bed composition on a '
        'section (bands 1/2/3), the 3D viewer (bed bodies) and the mesh '
        'export - a step towards a block model where new parameters are '
        'added as bands.',
    'Собираю сцену…': 'Building the scene…',
    'Содержание (взвешенное по мощности)': 'Content (thickness-weighted)',
    'Создано: %s': 'Created: %s',
    'Создаёт демонстрационную полиэдральную поверхность, чтобы посмотреть '
    'сам тип геометрии в 3D и проверить его на своей сборке QGIS. Варианты '
    'примера: тело пласта, свита (стопка складчатых пластов, каждый пласт '
    'грузится отдельным слоем для управления видимостью и красится своим '
    'цветом), куб и тетраэдр. Тело пласта - водонепроницаемая оболочка из '
    'кровли, подошвы и боковой юбки, тот же приём, что и в будущем экспорте '
    'тела пласта. Плановое положение и размер берутся из охвата (окна вида), '
    'по вертикали тело занимает от отметки залегания до отметки плюс '
    'мощность. Тип геометрии плоский, поэтому в 2D-виде Z не виден - '
    'диапазон Z печатается в журнал, а само тело удобно смотреть в окне '
    'Модули - Isoliner3D - 3D-просмотр поверхностей, вкладка Тела. Нативный '
    'PolyhedralSurface Z доступен с QGIS 3.40, там же работает плагин '
    'QSFCGAL (резка и булевы операции над телами). На более старых сборках '
    'вывод деградирует до MultiPolygon Z. Флаг TIN выдаёт триангулированную '
    'поверхность (тип TIN Z).':
        'Creates a demonstration polyhedral surface so you can see the '
        'geometry type in 3D and check it on your QGIS build. Example '
        'options: a bed body, a suite (a stack of folded beds, each bed '
        'loaded as a separate layer for visibility control and coloured on '
        'its own), a cube and a tetrahedron. The bed body is a watertight '
        'shell of roof, floor and side skirt, the same approach as the '
        'upcoming bed-body export. The plan position and size come from the '
        'extent (map view); vertically the body spans from the base '
        'elevation up to that elevation plus the thickness. The geometry '
        'type is flat, so Z is not visible in the 2D view - the Z range is '
        'printed to the log, and the body itself is best viewed in Plugins - '
        'Isoliner - 3D surface viewer, the Bodies tab. A native '
        'PolyhedralSurface Z is available from QGIS 3.40, where the QSFCGAL '
        'plugin also works (cutting and boolean operations on bodies). On '
        'older builds the output degrades to MultiPolygon Z. The TIN flag '
        'outputs a triangulated surface (TIN Z type).',
    'Создаёт демонстрационные данные, чтобы проверить показ на своей сборке '
    'QGIS, не трогая рабочие слои.\n\nТела с высотой Z: тело пласта '
    '(водонепроницаемая оболочка из кровли, подошвы и боковой юбки), свита '
    'складчатых пластов (каждый грузится отдельным слоем и красится своим '
    'цветом), куб и тетраэдр. Плановое положение и размер берутся из охвата, '
    'по вертикали тело занимает от отметки залегания до отметки плюс '
    'мощность. Тип геометрии плоский, поэтому в 2D-виде Z не виден, диапазон '
    'печатается в журнал, а само тело удобно смотреть в окне Модули - '
    'Isoliner3D - 3D-просмотр поверхностей, вкладка Тела. Нативный '
    'PolyhedralSurface Z доступен с QGIS 3.40, на более старых сборках вывод '
    'деградирует до MultiPolygon Z. Флаг TIN выдаёт триангулированную '
    'поверхность.\n\nКарта (растр для текстуры): трёхканальная картинка для '
    'проверки наложения текстуры на поверхность. Сделана нарочно '
    'проверочной: цветные поля пластов с кривой границей, тонкие изолинии, '
    'координатная сетка квадратными клетками и разные по цвету метки в '
    'четырёх углах (по часовой стрелке от левого верхнего: красная, зелёная, '
    'синяя, жёлтая). Наложение ошибается тремя типовыми способами, и каждый '
    'эта карта показывает сразу. Переворот по вертикали виден по меткам в '
    'углах, сдвиг и перекос по сетке, растяжение по одной оси по '
    'неквадратности клеток. Охват для карты лучше задавать полем «Карта: по '
    'охвату грида»: она ляжет ровно по границам поверхности.':
        'Creates demonstration data, so that you can check the display on '
        'your own QGIS build without touching the working layers.\n\nBodies '
        'with a Z elevation: a bed body (a watertight shell of a roof, a '
        'bottom and a side skirt), a suite of folded beds (each loaded as '
        'its own layer with its own colour), a cube and a tetrahedron. The '
        'plan position and the size come from the extent, vertically the '
        'body runs from the base elevation up to the base plus the '
        'thickness. The geometry type is flat, so Z is not visible in the 2D '
        'view, the range is printed to the log, and the body itself is best '
        'looked at in Plugins - Isoliner3D - 3D surface viewer, the Bodies '
        'tab. A native PolyhedralSurface Z is available from QGIS 3.40, on '
        'older builds the output degrades to MultiPolygon Z. The TIN flag '
        'yields a triangulated surface.\n\nMap (raster for a texture): a '
        'three-band image to check the draping of a texture onto a surface. '
        'It is deliberately a test pattern: coloured bed fields with a '
        'curved boundary, thin contour lines, a graticule of square cells '
        'and differently coloured marks in the four corners (clockwise from '
        'the top left: red, green, blue, yellow). Draping fails in three '
        'typical ways, and this map shows each of them at once. A vertical '
        'flip shows up in the corner marks, a shift or a skew in the '
        'graticule, a stretch along one axis in cells that stop being '
        'square. The extent for the map is best set by the «Map: by the '
        'extent of a grid» field: it will land exactly on the surface '
        'bounds.',
    'Сохранить кадр сцены в файл PNG':
        'Save a frame of the scene to a PNG file',
    'Сохранить контур не удалось: %s': 'The contour could not be saved: %s',
    'Сохранить нарисованный контур слоем проекта':
        'Save the drawn contour as a project layer',
    'Сохранить снимок': 'Save the snapshot',
    'Справа от линии': 'To the right of the line',
    'Справка (руководство PDF)…': 'Help (PDF manual)…',
    'Степень обратных расстояний': 'The power of the inverse distances',
    'Сторона текстуры (пикселей)': 'Texture side (pixels)',
    'Сторона текстуры по длинной оси охвата. Больше значение - детальнее '
    'карта на поверхности и больше видеопамяти.':
        'The texture side along the longer axis of the extent. A larger '
        'value means a more detailed map on the surface and more video '
        'memory.',
    'Суммарное списание по полю %s: %.6g.':
        'Total write-off by the %s field: %.6g.',
    'Сцена': 'Scene',
    'Сцена: %s треугольников, объектов %d, %.2f с.':
        'Scene: %s triangles, %d items, %.2f s.',
    'Считает значение в узлах объёмной сетки по точкам с '
    'высотой.\n\nАнизотропия это отношение вертикального масштаба к '
    'горизонтальному. Без неё ближайшей точкой окажется соседняя скважина, а '
    'не соседний замер в той же точке плана.\n\nУзлы, где точек в радиусе '
    'меньше нужного, остаются пропуском: пустота лучше выдуманного '
    'значения.':
        'Computes the value at the nodes of a volumetric grid from points '
        'with an elevation.\n\nThe anisotropy is the ratio of the vertical '
        'scale to the horizontal one. Without it the nearest point turns out '
        'to be a neighbouring hole rather than the neighbouring sample in '
        'the same plan position.\n\nNodes where there are fewer points '
        'within the radius than required stay empty: emptiness is more '
        'honest than an invented value.',
    'Считает по многоканальному гриду пласта (канал 1 - кровля, канал 2 - '
    'подошва): мощность, объём, тоннаж руды через плотность и, если задан '
    'канал содержания, средневзвешенное по мощности содержание и тоннаж '
    'металла. Сводка - по всей площади пласта или внутри контура (полигоны '
    'подсчётного блока, домена).\n\nРезультат - грид пласта с дописанными '
    'каналами «мощность» и «запасы руды, т/ячейку» и HTML-отчёт со сводкой. '
    'Ячейки с мощностью меньше нуля (пересечение поверхностей) обнуляются и '
    'считаются отдельно.':
        'Computes over a multiband bed grid (band 1 - the roof, band 2 - the '
        'bottom): the thickness, the volume, the ore tonnage via the density '
        'and, if a content band is set, the thickness-weighted mean content '
        'and the metal tonnage. The summary covers the whole bed area or the '
        'inside of a contour (polygons of a reserve block or a '
        'domain).\n\nThe result is a bed grid with the appended bands '
        '"thickness" and "ore, t/cell" plus an HTML report. Cells with a '
        'negative thickness (crossing surfaces) are zeroed and counted '
        'separately.',
    'Считает разность двух блочных моделей по ячейкам с одинаковыми row и '
    'col: сколько запаса убыло между состояниями «было» и «стало». Для '
    'каждой ячейки вычитается выбранное поле (по умолчанию ore_t), результат '
    '- точки со значениями delta (было минус стало), before и after.\n\nЭто '
    'прямой путь оперативного списания: модель до погашения камер минус '
    'модель после - и сумма delta по контуру даёт списанный тоннаж. Модели '
    'должны быть построены из одного грида (совпадающая нарезка row и col).':
        'Computes the difference of two block models over the cells with the '
        'same row and col: how much reserve was lost between the "before" '
        'and "after" states. For each cell the chosen field (ore_t by '
        'default) is subtracted, the result is points with delta (before '
        'minus after), before and after values.\n\nThis is the direct path '
        'of operational write-off: the model before mining the chambers '
        'minus the model after - and the sum of delta over the contour gives '
        'the written-off tonnage. The models must be built from the same '
        'grid (a matching row and col split).',
    'Текстур: %d (из кэша %d).': 'Textures: %d (%d from cache).',
    'Текстура не построена: %s': 'The texture was not built: %s',
    'Текстура: %s': 'Texture: %s',
    'Тел пластов: %d.': 'Bed bodies: %d.',
    'Тел: %d.': 'Bodies: %d.',
    'Тело (демо)': 'Body (demo)',
    'Тело пласта': 'Bed body',
    'Телом (заливка)': 'As a body (filled)',
    'Тетраэдр': 'Tetrahedron',
    'Тетраэдр (демо)': 'Tetrahedron (demo)',
    'Тип геометрии: %s Z.': 'Geometry type: %s Z.',
    'Точек с высотой и значением меньше двух.':
        'There are fewer than two points with an elevation and a value.',
    'Точек: %d.': 'Points: %d.',
    'Точечный слой': 'Point layer',
    'Точки с высотой': 'Points with an elevation',
    'Триангуляций из кэша: %d.': 'Triangulations from cache: %d.',
    'У слоя %s не выбрано поле отметки.':
        'No elevation field is chosen for the layer %s.',
    'У слоя %s нет высоты Z, выберите отметку из поля.':
        'The layer %s has no Z elevation, choose an elevation field.',
    'Убрать внутри': 'Remove what is inside',
    'Укажите файл для карты в поле «Карта (демо)».':
        'Give a file for the map in the «Map (demo)» field.',
    'Файл руководства не найден: %s': 'The manual file was not found: %s',
    'Фильтр слоёв…': 'Filter layers…',
    'Цвет': 'Colour',
    'Чертежа для разреза %d в выбранных слоях нет: похоже, чертёж и '
    'определение из разных построений.':
        'There is no drawing for section %d in the chosen layers: the '
        'drawing and the definition appear to come from different builds.',
    'Чертежи: %s.': 'Drawings: %s.',
    'Чертёж разреза': 'Section drawing',
    'Чертёж разреза в координатах «расстояние вдоль линии на отметку». '
    'Ложится текстурой на ленту разреза. Годится группа слоёв целиком.':
        'The section drawing in «distance along the line by elevation» '
        'coordinates. It is draped as a texture onto the section ribbon. A '
        'whole layer group will do.',
    'Чертёж разреза не наложился: %s':
        'The section drawing was not draped: %s',
    'Чертёж разреза не отрисовался.': 'The section drawing did not render.',
    'Экспортирует гриды поверхностей в mesh-слои стандартного формата 2DM '
    '(MDAL). Такие слои понимают профильный инструмент QGIS, '
    'mesh-калькулятор, штатный 3D-вид и сторонние программы, а пачка '
    'горизонтов кровля-подошва уходит в меши без ручных конвертаций.\n\nК '
    'отметкам при записи применяется вертикальное преобразование Z\' = Z * '
    'масштаб + смещение: масштаб даёт вертикальное преувеличение, смещение '
    'разносит горизонты по высоте. Разнос по Z сдвигает каждый следующий '
    'грид на шаг вниз, превращая слипшуюся стопку в читаемую этажерку. '
    'Прореживание уменьшает количество узлов на крупных гридах.\n\nСлои '
    'загружаются в проект и получают 3D-отображение автоматически. Если '
    'сцена уже открыта, включите новые слои в её списке. Ячейки без данных '
    'пропускаются.':
        'Exports surface grids into mesh layers of the standard 2DM format '
        '(MDAL). Such layers are understood by the QGIS profile tool, the '
        'mesh calculator, the built-in 3D view and third-party software, and '
        'a stack of top-bottom horizons goes to meshes without manual '
        'conversions.\n\nA vertical transform Z\' = Z * scale + offset is '
        'applied on write: the scale gives vertical exaggeration, the offset '
        'separates horizons in height. The Z spacing shifts every next grid '
        'one step down, turning a collapsed stack into a readable shelf. '
        'Thinning reduces the node count on large grids.\n\nThe layers are '
        'loaded into the project and get 3D rendering automatically. If a '
        'scene is already open, enable the new layers in its layer list. '
        'Cells without data are skipped.',
    'Ячеек с отрицательной мощностью': 'Cells with a negative thickness',
    'векторы': 'vectors',
    'запасы руды, т/ячейку': 'ore, t/cell',
    'канал %d': 'band %d',
    'кровля': 'roof',
    'линии': 'lines',
    'меши': 'meshes',
    'мимо поверхности': 'missed the surface',
    'мощность': 'thickness',
    'окраска': 'colouring',
    'подошва': 'bottom',
    'полигоны': 'polygons',
    'растр': 'raster',
    'сцена': 'scene',
    'точки': 'points',
    'уровень %d': 'level %d',
    'чтение': 'reading',
    'Подписи полей в файл не записаны: %s':
        'Field captions were not written to the file: %s',
    # подписи полей результатов (fields.py)
    '%s: длина внутри, м':
        '%s: length inside, m',
    '%s: объектов внутри':
        '%s: features inside',
    '%s: сумма атрибута':
        '%s: sum of the attribute',
    'KCl без шума, %':
        'KCl without noise, %',
    'Борозда':
        'Groove',
    'Борт':
        'Wall',
    'Было':
        'Before',
    'В рудном теле':
        'Inside the ore body',
    'Верх блока, м':
        'Block top, m',
    'Граней':
        'Faces',
    'До, м':
        'To, m',
    'Дыр':
        'Holes',
    'Замер':
        'Measured',
    'Замкнуто':
        'Closed',
    'Защипов':
        'Pinches',
    'Значение':
        'Value',
    'Значение до':
        'Value to',
    'Значение от':
        'Value from',
    'Интервал окраски':
        'Colour interval',
    'Кровля пласта, м':
        'Bed roof, m',
    'Мощность, м':
        'Thickness, m',
    'Н.о. без шума, %':
        'Insoluble residue without noise, %',
    'Н.о., %':
        'Insoluble residue, %',
    'Название':
        'Name',
    'Невязка':
        'Residual',
    'Невязка по модулю':
        'Absolute residual',
    'Низ блока, м':
        'Block bottom, m',
    'Номер блока':
        'Block number',
    'Объём, м³':
        'Volume, m³',
    'Операция':
        'Operation',
    'От, м':
        'From, m',
    'Отметка верха, м':
        'Top elevation, m',
    'Отметка низа, м':
        'Bottom elevation, m',
    'Оценка':
        'Estimate',
    'Пласт':
        'Bed',
    'Плотность, т/м³':
        'Density, t/m³',
    'Подошва пласта, м':
        'Bed floor, m',
    'Размер по X, м':
        'Size along X, m',
    'Размер по Y, м':
        'Size along Y, m',
    'Размер по Z, м':
        'Size along Z, m',
    'Разность':
        'Difference',
    'Руда, т':
        'Ore, t',
    'Скважина':
        'Hole',
    'Слой по вертикали':
        'Vertical layer',
    'Содержание':
        'Grade',
    'Содержание без шума':
        'Grade without noise',
    'Стало':
        'After',
    'Столбец сетки':
        'Grid column',
    'Строка сетки':
        'Grid row',
    'Тело':
        'Body',
    'Уровень куба':
        'Cube level',
    # 2.08: контур пласта на плане, выклинивание
    'Граница пласта на плане: линии или полигоны с настоящими Z. На ней '
    'кровля и подошва сходятся, и пласт к ней выклинивается. Маска так не '
    'умеет: она обрезает готовые поверхности, и у её края тело уходит вниз '
    'отвесной стенкой. За контур пласт не выходит, отдельная маска для этого'
    ' не нужна. Контур без отметок работает только маской. Где контур '
    'пересекает разрез, отметки обязаны сойтись, расхождение печатается '
    'в журнал.':
        'The boundary of the bed on the plan: lines or polygons with real Z.'
        ' The roof and the floor meet on it, and the bed pinches out towards'
        ' it. The mask cannot do that: it clips the finished surfaces, and '
        'at its edge the body drops down as a vertical wall. The bed does '
        'not go beyond the outline, no separate mask is needed for that. An '
        'outline without elevations works as a mask only. Where the outline '
        'crosses a section, the elevations must agree, the disagreement goes'
        ' to the log.',
    'Контур пласта на плане (линии или полигоны с Z, необязательно)':
        'Outline of the bed on the plan (lines or polygons with Z, optional)',
    'Контур пласта на плане пуст, выклинивания не будет.':
        'The outline of the bed on the plan is empty, there will be no '
        'pinch-out.',
    'Пласт %s: контур на плане, точек %d, отметки %.2f .. %.2f м. Кровля и '
    'подошва сходятся на нём, пласт к нему выклинивается.':
        'Bed %s: outline on the plan, %d points, elevations %.2f .. %.2f m. '
        'The roof and the floor meet on it, the bed pinches out towards it.',
    'Пласт %s: контуров на плане без отметок %d. Они только обрезают пласт, '
    'выклинивания к ним не будет.':
        'Bed %s: outlines on the plan without elevations: %d. They only clip'
        ' the bed, there will be no pinch-out towards them.',
    'Пласт %s: у контура выклинивания подошва местами вышла выше кровли, '
    'ячеек %d. Там мощность принята нулевой.':
        'Bed %s: near the pinch-out outline the floor rose above the roof in'
        ' places, %d cells. The thickness there is taken as zero.',
    'Поле номера пласта в контуре (пусто - контур общий)':
        'Field of the bed number in the outline (empty - one outline for all)',
    'Поле, по которому контур привязан к пласту. Контур с пустым значением '
    'относится ко всем пластам.':
        'The field that ties an outline to a bed. An outline with an empty '
        'value applies to all beds.',
    # 2.15: тела толщ по контурам
    '2.15 Тела толщ по контурам и скважинам':
        '2.15 Formation bodies from outlines and boreholes',
    'Контуров без высоты: %d, они пропущены. Нужны полигоны с настоящими Z.':
        'Outlines without heights: %d, they are skipped. Polygons with real Z are needed.',
    'Контуров: %d, толщ: %d (%s). Сетка %d x %d x %d, ячейка %.1f м, по вертикали %.2f м.':
        'Outlines: %d, formations: %d (%s). Grid %d x %d x %d, cell %.1f m, vertically %.2f m.',
    'Куб толщ':
        'Formation cube',
    'Куб толщ: в каждом вокселе номер толщи, над рельефом и вне данных пусто. Сцена показывает его как куб, 2.03 переводит в блочную модель.':
        'Formation cube: every voxel holds the number of its formation, above the relief and outside the data it is empty. The scene shows it as a cube, 2.03 turns it into a block model.',
    'Незамкнутых тел: %d. Объём по ним не считается.':
        'Open bodies: %d. Their volume is not computed.',
    'Нет ни одного слоя контуров.':
        'There is no outline layer.',
    'Ни один контур не лёг в плоскость.':
        'No outline lies in a plane.',
    'Номера толщ в кубе: %s.':
        'Formation numbers in the cube: %s.',
    'Плоскостей: %d (%s).':
        'Planes: %d (%s).',
    'Поле кода толщи (пусто - имя слоя)':
        'Formation code field (empty - layer name)',
    'Поле кода толщи. Одинаковый код на разрезе и на карте значит одну толщу. Пусто или поля в слое нет - кодом служит имя слоя: так удобно, когда каждая толща лежит своим слоем.':
        'The formation code field. The same code on a section and on the map means one formation. Empty or no such field in a layer - the layer name serves as the code: handy when every formation lies in its own layer.',
    'Разрезы параллельны, шаг между ними %.0f м. Решётка интерполяции %d x %d x %d: частая в плоскости разрезов, редкая поперёк.':
        'The sections are parallel, %.0f m apart. The interpolation lattice is %d x %d x %d: dense in the plane of the sections, sparse across them.',
    'Сетка %d x %d x %d на %d толщ слишком велика. Увеличьте шаг.':
        'A grid of %d x %d x %d for %d formations is too large. Increase the step.',
    'Слои контуров (полигоны с Z)':
        'Outline layers (polygons with Z)',
    'Слои контуров: полигоны с настоящими Z, в любых плоскостях. Вертикальные разрезы, карта толщ на дневной поверхности с отметками рельефа, наклонные сечения, всё вместе. Каждый контур опробуется в своей плоскости, и плоскость берётся из самих вершин. Плоский чертёжный разрез не годится: у него нет настоящих отметок. Можно не задавать, если есть интервалы скважин.':
        'Outline layers: polygons with real Z, in any planes. Vertical sections, a map of the formations on the ground surface with the relief elevations, inclined cuts, all together. Every outline is sampled in its own plane, and the plane is taken from its vertices. A flat drawn section is no good: it has no real elevations. May be left empty if there are borehole intervals.',
    'Слой %s: поля %s нет, кодом толщи служит имя слоя.':
        'Layer %s: there is no field %s, the layer name serves as the formation code.',
    'Строит тела толщ по контурам в любых плоскостях: вертикальным разрезам, карте на дневной поверхности, наклонным сечениям. Слоёв на входе может быть несколько.\n\nВместо контуров или вместе с ними годятся интервалы скважин: линии с Z, у каждой код толщи или грунта. Это выход 2.18 или своя разбивка журнала. Каждая толща становится своим телом. Толща, которой нет в части скважин, выклинивается между скважинами, линза замыкается.\n\nДля толщ, которые лежат рядом и граничат по крутым контактам. 2.08 строит пласты, лежащие друг над другом, и на таких толщах растягивает каждую на общую площадь.\n\nУ каждой толщи строится поле: расстояние до её контактов со знаком, внутри плюс, снаружи минус. Внешний край контура контактом не считается: низ разреза и обрез карты проведены там, где кончились данные. Поле интерполируется в объёме мультисеточными B-сплайнами, и каждый воксель отходит толще с наибольшим полем. Щелей и нахлёстов между телами нет по построению.\n\nЕсли разрезы параллельны, решётка интерполяции частая в их плоскости и редкая поперёк. Тогда контакт между разрезами идёт от одного к другому, а не расплывается. Карта держит контакт у поверхности, в глубину его ведут разрезы.\n\nПо скважинам решётка частая вдоль ствола и редкая в плане, по расстоянию между скважинами. Тогда пласт в метр держится в скважине, а между скважинами контакт идёт плавно, без бугров вокруг каждой.\n\nСверху тела обрезаются рельефом по отметкам карты, верху разрезов и устьям скважин, снизу по нижней отметке данных, в плане по выпуклой оболочке данных и по контуру участка, если он задан.\n\nВ журнал печатается невязка у контактов по каждой толще. Большая невязка значит, что контуры разных плоскостей спорят между собой.':
        'Builds bodies of formations from outlines in any planes: vertical sections, the map on the ground surface, inclined cuts. There may be several input layers.\n\nInstead of outlines or together with them, borehole intervals will do: lines with Z, each with a formation or soil code. This is the output of 2.18 or your own split of the log. Every formation becomes its own body. A formation missing from some holes pinches out between the holes, a lens closes.\n\nFor formations that lie side by side and meet along steep contacts. 2.08 builds beds lying one above another, and on such formations it stretches each over the common area.\n\nEvery formation gets a field: the signed distance to its contacts, plus inside, minus outside. The outer edge of an outline is not a contact: the bottom of a section and the edge of the map are drawn where the data ended. The field is interpolated in the volume with multilevel B-splines, and every voxel goes to the formation with the largest field. There are no gaps or overlaps between the bodies by construction.\n\nIf the sections are parallel, the interpolation lattice is dense in their plane and sparse across. Then a contact between the sections runs from one to the other instead of blurring. The map holds a contact near the surface, the sections carry it into depth.\n\nWith boreholes the lattice is dense along the hole and sparse in plan, by the spacing between the holes. Then a one-metre bed holds in the hole, and between the holes the contact runs smoothly, without bumps around each hole.\n\nFrom above the bodies are clipped by the relief built from the map elevations, the tops of the sections and the collars, from below by the lowest elevation of the data, in plan by the convex hull of the data and by the site outline, if given.\n\nThe log shows the misfit at the contacts for every formation. A large misfit means that outlines in different planes disagree.',
    'Тела толщ':
        'Formation bodies',
    'Тела толщ: замкнутые оболочки, по одной на связный кусок толщи, с объёмом в атрибутах. Их принимают 2.11, 2.12 и 2.14.':
        'Formation bodies: closed shells, one per connected piece of a formation, with the volume in the attributes. 2.11, 2.12 and 2.14 take them.',
    'Толща %s: невязка у контактов %.2f м.':
        'Formation %s: misfit at the contacts %.2f m.',
    'Толща %s: тел %d, объём %.0f м3.':
        'Formation %s: bodies %d, volume %.0f m3.',
    'Толща одна: контактов нет, тело займёт всю область данных.':
        'Only one formation: there are no contacts, the body will fill the whole data area.',
    'Шаг по вертикали, м (0 - половина шага по площади)':
        'Vertical step, m (0 - half the area step)',
    'Шаг сетки от данных: %.1f м.':
        'Grid step from the data: %.1f m.',
    'Шаг сетки по вертикали. Ноль берёт половину шага по площади: толщи обычно круче по вертикали, чем по простиранию.':
        'The vertical grid step. Zero takes half the area step: formations are usually steeper vertically than along the strike.',
    'Шаг сетки по площади, м (0 - от данных)':
        'Area grid step, m (0 - from the data)',
    'Шаг сетки по площади. Ноль берёт сотую долю охвата. Контакт ложится с точностью до половины ячейки, а время растёт с числом ячеек.':
        'The grid step over the area. Zero takes a hundredth of the extent. A contact lands within half a cell, and the time grows with the number of cells.',
    'наклонное сечение':
        'inclined cut',
    'план':
        'plan',
    'разрез':
        'section',
    # 2.16 и трубы в сцене
    '2.16 Демонстрационная речная сеть (демо)':
        '2.16 A demonstration river network (demo)',
    'Водосбор начала русла, км2':
        'Catchment where a channel starts, km2',
    'Диаметр до, м':
        'Diameter up to, m',
    'Диаметр от, м':
        'Diameter from, m',
    'Диаметр трубы при наибольшем значении поля, метры. Без поля это диаметр всех труб слоя.':
        'The tube diameter at the largest value of the field, metres. Without a field it is the diameter of all tubes of the layer.',
    'Диаметр трубы при наименьшем значении поля, метры.':
        'The tube diameter at the smallest value of the field, metres.',
    'Длина, м':
        'Length, m',
    'Звено':
        'Link',
    'Звеньев: %d, порядков по Стралеру до %d. Расход от %.4f до %.3f м3/с, длина сети %.1f км.':
        'Links: %d, Strahler orders up to %d. Discharge from %.4f to %.3f m3/s, network length %.1f km.',
    'Звенья сети: линии с отметками рельефа, с полями расхода, площади водосбора, порядка по Стралеру и длины. Для показа трубами поле толщины - q.':
        'Links of the network: lines with relief elevations, with fields of discharge, catchment area, Strahler order and length. For showing as tubes the thickness field is q.',
    'Куда положить пример. Пусто означает взять охват окна вида: сеть ляжет туда, куда вы смотрите.':
        'Where to put the example. Empty means the extent of the map view: the network lands where you are looking.',
    'Линейный слой':
        'Line layer',
    'Линией':
        'As a line',
    'Модуль стока, л/с с км2':
        'Runoff modulus, l/s per km2',
    'Модуль стока: литров в секунду с квадратного километра водосбора. Расход звена - площадь его водосбора, умноженная на этот модуль.':
        'The runoff modulus: litres per second from a square kilometre of catchment. The discharge of a link is its catchment area times this modulus.',
    'Не удалось создать слой речной сети.':
        'Could not create the river network layer.',
    'Одно и то же зерно даёт один и тот же рельеф и одну и ту же сеть. Другое зерно - другой рельеф.':
        'The same seed gives the same relief and the same network. Another seed gives another relief.',
    'Охват (куда положить пример)':
        'Extent (where to put the example)',
    'Площадь водосбора, км²':
        'Catchment area, km²',
    'Площадь водосбора, с которой начинается русло. Меньше порог - гуще сеть и больше мелких притоков.':
        'The catchment area where a channel starts. A smaller threshold gives a denser network and more small tributaries.',
    'По диаметру':
        'By diameter',
    'По площади сечения':
        'By cross-section area',
    'По площади сечения значению пропорциональна площадь, а не диаметр: глаз читает толщину трубы площадью, и большие значения не забивают картинку.':
        'By cross-section area the area, not the diameter, is proportional to the value: the eye reads the thickness of a tube by its area, and large values do not swamp the picture.',
    'Поле толщины трубы':
        'Tube thickness field',
    'Порядок по Стралеру':
        'Strahler order',
    'Порядок показа.\n1. Рельеф и речную сеть в 3D-просмотр.\n2. В свойствах слоя сети: линейный слой трубой, поле толщины q, диаметр от 4 до 40 м, шкала по площади сечения.\n3. Стиль слоя на карте: градуированный по полю strahler. Цвет и прозрачность трубы сцена берёт из стиля.':
        'How to show it.\n1. The relief and the river network into the 3D viewer.\n2. In the properties of the network layer: line layer as a tube, thickness field q, diameter from 4 to 40 m, scale by cross-section area.\n3. The layer style on the map: graduated by the field strahler. The scene takes the colour and transparency of a tube from the style.',
    'Пример положен от начала координат: задайте охват, чтобы поставить его на своё место.':
        'The example is placed from the origin: set the extent to put it in its place.',
    'Расход, м³/с':
        'Discharge, m³/s',
    'Рельеф':
        'Relief',
    'Рельеф, по которому течёт сеть, с заполненными понижениями. В сцене это поверхность, над которой лежат русла.':
        'The relief the network runs over, with the depressions filled. In the scene it is the surface the channels lie on.',
    'Речная сеть':
        'River network',
    'Слой %s: у %d линий нет значения поля толщины, они нарисованы наименьшим диаметром.':
        'Layer %s: %d lines have no value of the thickness field, they are drawn with the smallest diameter.',
    'Создаёт рельеф и речную сеть по нему, с расходом на каждом звене.\n\nРельеф задаётся формулой: общий уклон к югу, гряды и холмы. Бессточные понижения заполняются, вода течёт к самому крутому из восьми соседей, площадь водосбора копится вниз по течению. Русло начинается там, где водосбор больше порога, расход звена пропорционален площади его водосбора.\n\nНабор нужен, чтобы показать линии трубами. Расход растёт вниз по течению в десятки раз, и толщина трубы читается сразу. В свойствах слоя в сцене выберите показ трубой и поле толщины q, а покрасить можно по порядку по Стралеру.':
        'Creates a relief and a river network over it, with a discharge on every link.\n\nThe relief is set by a formula: a general slope to the south, ridges and hills. Closed depressions are filled, water flows to the steepest of the eight neighbours, the catchment area accumulates downstream. A channel starts where the catchment exceeds the threshold, the discharge of a link is proportional to its catchment area.\n\nThe set is meant to show lines as tubes. The discharge grows downstream tens of times, and the thickness of a tube reads at once. In the layer properties in the scene choose the tube display and the thickness field q, and colour by the Strahler order.',
    'Трубой':
        'As a tube',
    'Числовое поле для толщины трубы. Пусто - у всех труб наибольший диаметр.':
        'A numeric field for the tube thickness. Empty - all tubes get the largest diameter.',
    'Шаг сетки рельефа, м':
        'Relief grid step, m',
    'Шаг сетки рельефа, метры. Сетка 140 на 110 ячеек, поэтому от шага зависит и размер участка: при 50 м это 7 на 5,5 километра.':
        'The relief grid step, metres. The grid is 140 by 110 cells, so the step also sets the size of the area: at 50 m it is 7 by 5.5 kilometres.',
    'Шкала толщины':
        'Thickness scale',
    'Экранная линия одинакова при любом удалении и ничего не показывает толщиной. Труба имеет диаметр в метрах, и значение поля читается размером.':
        'A screen line looks the same at any distance and shows nothing by its thickness. A tube has a diameter in metres, and the field value reads by size.',
    'рельеф':
        'relief',
    # 2.17-2.19 скважины, плашка сцены
    '2.17 Стволы скважин по инклинометрии':
        '2.17 Borehole traces from downhole surveys',
    'Стволы скважин по инклинометрии':
        'Borehole traces from downhole surveys',
    '2.18 Интервалы по стволу скважины':
        '2.18 Intervals along a borehole',
    'Интервалы по стволу скважины': 'Intervals along a borehole',
    '2.19 Демонстрационное бурение (демо)':
        '2.19 A demonstration drilling (demo)',
    'Z ×':
        'Z ×',
    'Вертикальное преувеличение. Единица - натуральный масштаб.':
        'Vertical exaggeration. One is the true scale.',
    'Мышь в сцене: левая кнопка - вращение, Ctrl + левая или средняя - сдвиг вида, колёсико - масштаб, Ctrl + колёсико - угол обзора, щелчок правой - центр вращения в эту точку. Кнопка с домиком возвращает вид.':
        'Mouse in the scene: left button - rotate, Ctrl + left or middle - pan, wheel - zoom, Ctrl + wheel - field of view, right click - rotate around this point. The house button resets the view.',
    'Длина интервала, м':
        'Interval length, m',
    'Длина равного интервала или композита, метры. Последний интервал до забоя короче, если длина не делится нацело.':
        'The length of an equal interval or a composite, metres. The last interval to the end of hole is shorter when the length does not divide evenly.',
    'Для этого способа нужна таблица интервалов с полями скважины, начала и конца.':
        'This mode needs an interval table with the hole, from and to fields.',
    'Зенитный, от вертикали (0 - отвесно вниз)':
        'Zenith angle, from the vertical (0 - straight down)',
    'Инклинометрия':
        'Downhole survey',
    'Инклинометрия (таблица)':
        'Downhole survey (table)',
    'Инклинометрия без устья: %d скважин, например %s.':
        'Survey without a collar: %d holes, for example %s.',
    'Инклинометрия: таблица без геометрии, глубина, азимут и угол от горизонта с минусом вниз. Вход для 2.17.':
        'Downhole survey: a table without geometry, depth, azimuth and the angle from the horizontal with down negative. Input for 2.17.',
    'Интервалов глубже забоя: %d. Они обрезаны по забою: проверьте глубину скважины в устьях.':
        'Intervals deeper than the end of hole: %d. They are cut at the end of hole: check the hole depth in the collars.',
    'Интервалы':
        'Intervals',
    'Интервалы без ствола: %d скважин, например %s.':
        'Intervals without a trace: %d holes, for example %s.',
    'Интервалы из таблицы':
        'Intervals from the table',
    'Интервалы из таблицы кладут каждую строку опробования на ствол как есть. Равные интервалы режут ствол на пробы заданной длины от устья до забоя. Композиты режут так же и считают в каждом среднее по таблице, взвешенное по длине.':
        'Intervals from the table put every sample row on the trace as it is. Equal intervals cut the trace into samples of the given length from the collar to the end of hole. Composites cut the same way and compute in each a length-weighted mean of the table.',
    'Интервалы: куски ствола с Z от начала до конца интервала, с полями от, до, длина и значениями. В сцене их показывают трубами с толщиной или цветом по содержанию.':
        'Intervals: pieces of the trace with Z from the start to the end of the interval, with the from, to, length and value fields. In the scene they are shown as tubes with the thickness or colour by grade.',
    'Как записан угол':
        'How the angle is recorded',
    'Как записан угол. Перепутанное соглашение уводит ствол вверх или кладёт его горизонтально, поэтому проверьте по одной известной скважине.':
        'How the angle is recorded. A wrong convention sends the trace upwards or lays it flat, so check it on one known hole.',
    'Как резать':
        'How to cut',
    'Композиты по длине из таблицы':
        'Length-weighted composites from the table',
    'Куда положить пример. Пусто означает взять охват окна вида: участок ляжет туда, куда вы смотрите.':
        'Where to put the example. Empty means the extent of the map view: the area lands where you are looking.',
    'Не удалось создать слой интервалов.':
        'Could not create the interval layer.',
    'Не удалось создать слой стволов.':
        'Could not create the trace layer.',
    'Нет слоя устьев.':
        'No collar layer.',
    'Одно и то же зерно даёт одни и те же скважины и пробы. Другое зерно - другие погрешности и содержания.':
        'The same seed gives the same holes and samples. Another seed gives other errors and grades.',
    'Опробование':
        'Assays',
    'Опробование: таблица без геометрии, от, до и золото в граммах на тонну. Вход для 2.18.':
        'Assays: a table without geometry, from, to and gold in grams per tonne. Input for 2.18.',
    'От горизонта, вниз отрицательный (-90 - отвесно вниз)':
        'From the horizontal, down negative (-90 - straight down)',
    'От горизонта, вниз положительный (90 - отвесно вниз)':
        'From the horizontal, down positive (90 - straight down)',
    'Поле X (если нет геометрии)':
        'X field (without geometry)',
    'Поле X, если у слоя устьев нет геометрии. У точечного слоя не нужно.':
        'The X field when the collar layer has no geometry. Not needed for a point layer.',
    'Поле Y (если нет геометрии)':
        'Y field (without geometry)',
    'Поле Y, если у слоя устьев нет геометрии. У точечного слоя не нужно.':
        'The Y field when the collar layer has no geometry. Not needed for a point layer.',
    'Поле азимута':
        'Azimuth field',
    'Поле азимута, градусы от севера сетки по часовой стрелке. Сближение меридианов не учитывается.':
        'The azimuth field, degrees clockwise from grid north. The meridian convergence is not applied.',
    'Поле глубины замера':
        'Survey depth field',
    'Поле глубины замера по стволу, метры от устья, не отметка и не глубина по вертикали.':
        'The field of the survey depth along the hole, metres from the collar, not an elevation and not a vertical depth.',
    'Поле глубины скважины':
        'Hole depth field',
    'Поле конца интервала':
        'Interval to field',
    'Поле конца интервала, метры по стволу. Строка с концом не дальше начала пропускается.':
        'The field of the interval end, metres along the hole. A row whose end is not beyond its start is skipped.',
    'Поле начала интервала':
        'Interval from field',
    'Поле начала интервала, метры по стволу от устья, не отметка.':
        'The field of the interval start, metres along the hole from the collar, not an elevation.',
    'Поле номера скважины':
        'Hole ID field',
    'Поле номера скважины в инклинометрии':
        'Hole ID field in the survey',
    'Поле номера скважины в инклинометрии. Номера сводятся с устьями как текст без пробелов по краям.':
        'The hole ID field in the survey. IDs are matched with the collars as text without leading and trailing spaces.',
    'Поле номера скважины в стволах':
        'Hole ID field in the traces',
    'Поле номера скважины в стволах. По нему ствол сводится со строками таблицы интервалов.':
        'The hole ID field in the traces. It matches a trace with the rows of the interval table.',
    'Поле номера скважины в таблице':
        'Hole ID field in the table',
    'Поле номера скважины в таблице интервалов. Номера сводятся со стволами как текст.':
        'The hole ID field in the interval table. IDs are matched with the traces as text.',
    'Поле отметки устья (пусто - Z геометрии)':
        'Collar elevation field (empty - Z of the geometry)',
    'Поле отметки устья. Пусто - отметка из Z геометрии. Без неё ствол встанет на ноль, о чём будет сказано.':
        'The collar elevation field. Empty - the elevation comes from the Z of the geometry. Without it the trace starts at zero, with a warning.',
    'Поле угла':
        'Angle field',
    'Поле угла наклона, в соглашении, выбранном ниже.':
        'The inclination angle field, in the convention chosen below.',
    'Поля для композитов (пусто - все числовые)':
        'Fields for composites (empty - all numeric)',
    'Порядок показа.\n1. 2.17: устья, инклинометрия, угол от горизонта с минусом вниз.\n2. 2.18: стволы, способ «Интервалы из таблицы», таблица опробования. Или «Композиты по длине» по 2 м.\n3. Стволы и интервалы в 3D-просмотр. Интервалам в свойствах слоя показ трубой, поле толщины au, а стиль на карте градуированный по au.':
        'How to show it.\n1. 2.17: collars, survey, angle from the horizontal with down negative.\n2. 2.18: traces, mode "Intervals from the table", the assay table. Or "Length-weighted composites" of 2 m.\n3. Traces and intervals into the 3D view. For the intervals choose the tube display in the layer properties, thickness field au, and a graduated map style by au.',
    'Пропущено устьев: %d (нет номера, координат или глубины).':
        'Collars skipped: %d (no ID, coordinates or depth).',
    'Равные интервалы заданной длины':
        'Equal intervals of the given length',
    'Режет стволы скважин на интервалы тремя способами.\n\n**Интервалы из таблицы** кладут каждую строку опробования на ствол от своей глубины до своей со всеми полями таблицы. Так в сцене видно опробование как оно есть.\n\n**Равные интервалы** режут ствол на куски заданной длины от устья. Последний кусок до забоя короче, если длина не делится нацело.\n\n**Композиты по длине** режут так же и в каждом интервале считают среднее по таблице, взвешенное по длине пересечения с пробой. Проба 0-1 м по 10 г/т и проба 1-4 м по 2 г/т дают композит 0-4 м по 4 г/т, а простое среднее дало бы 6. Композит без единой пробы получает пустое значение, а не ноль: пропуск опробования не равен пустой породе. Поле cover показывает опробованную долю длины композита.\n\nНа выходе два слоя. Куски ствола с Z показывают в сцене трубами, с толщиной и цветом по содержанию. Середины интервалов точками с теми же полями идут в 2.02, 2.06 и 2.07: так от опробования доходят до куба и оболочек.':
        'Cuts borehole traces into intervals in three ways.\n\n**Intervals from the table** put every sample row on the trace from its depth to its depth with all the fields of the table. The scene then shows the sampling as it is.\n\n**Equal intervals** cut the trace into pieces of the given length from the collar. The last piece to the end of hole is shorter when the length does not divide evenly.\n\n**Length-weighted composites** cut the same way and compute in each interval the mean of the table weighted by the length of overlap with a sample. A sample 0-1 m at 10 g/t and a sample 1-4 m at 2 g/t give a composite 0-4 m at 4 g/t, while a plain mean would give 6. A composite without a single sample gets an empty value, not a zero: a gap in sampling is not barren rock. The cover field shows the sampled share of the composite length.\n\nThere are two outputs. Pieces of the trace with Z are shown in the scene as tubes with the thickness and colour by grade. Interval midpoints as points with the same fields go into 2.02, 2.06 and 2.07: this is the way from the assays to a cube and shells.',
    'Середины интервалов':
        'Interval midpoints',
    'Середины интервалов: точки с Z и теми же полями. Это вход для 2.02, 2.06 и 2.07.':
        'Interval midpoints: points with Z and the same fields. This is the input for 2.02, 2.06 and 2.07.',
    'Скважин без инклинометрии: %d. Они построены отвесными, а без глубины забоя пропущены.':
        'Holes without a survey: %d. They are built vertical, and skipped without an end-of-hole depth.',
    'Скважин: %d, замеров инклинометрии: %d, проб: %d, из них с золотом от 1 г/т: %d.':
        'Holes: %d, survey stations: %d, samples: %d, of them with gold from 1 g/t: %d.',
    'Создаёт данные бурения по золоторудной жиле: устья, инклинометрию и опробование, тремя слоями, как они приходят из базы.\n\nЖила простирается на северо-восток и падает на юго-восток под 60 градусов, мощность меняется по простиранию от 3 до 8 м. Двадцать скважин стоят пятью профилями вкрест простирания и бурятся навстречу падению под -60. По ходу ствол выполаживается и уходит по азимуту, инклинометрия через 25 м с погрешностью прибора. В зоне жилы пробы по метру, вне её по два, местами пропуски опробования.\n\nПорядок показа: 2.17 по устьям и инклинометрии, затем 2.18 с таблицей опробования, затем интервалы в сцену трубами с цветом по полю au.':
        'Creates drilling data over a gold vein: collars, survey and assays, as three layers, the way they come from a database.\n\nThe vein strikes northeast and dips southeast at 60 degrees, its thickness changes along the strike from 3 to 8 m. Twenty holes stand on five lines across the strike and are drilled against the dip at -60. Down the hole the trace flattens and drifts in azimuth, the survey is every 25 m with an instrument error. In the vein zone the samples are one metre, outside it two, with occasional gaps in sampling.\n\nHow to show it: 2.17 on the collars and survey, then 2.18 with the assay table, then the intervals into the scene as tubes coloured by the au field.',
    'Стволов с отметками не нашлось.':
        'No traces with elevations were found.',
    'Стволов: %d, интервалов: %d.':
        'Traces: %d, intervals: %d.',
    'Стволов: %d.':
        'Traces: %d.',
    'Стволы скважин':
        'Borehole traces',
    'Стволы скважин (линии с Z)':
        'Borehole traces (lines with Z)',
    'Стволы скважин: линии с Z от устья к забою, например из 2.17. Глубина по стволу считается длиной линии от её начала.':
        'Borehole traces: lines with Z from the collar to the end of hole, for example from 2.17. The depth along the hole is the line length from its start.',
    'Стволы скважин: линии с настоящими Z от устья до забоя. Длина линии равна глубине по стволу, поэтому 2.18 режет её на интервалы без таблицы глубин.':
        'Borehole traces: lines with true Z from the collar to the end of hole. The line length equals the depth along the hole, so 2.18 cuts it into intervals without a depth table.',
    'Строит стволы скважин по устьям и инклинометрии, как их выгружают из базы: слой устьев и таблица замеров, сведённые по номеру скважины.\n\nМежду замерами ствол идёт дугой окружности, касательные к которой на концах совпадают с замерами. Это метод минимальной кривизны, им считают Micromine, Datamine, Surpac и Leapfrog, и стволы совпадают с их стволами. От устья до первого замера ствол идёт по направлению из паспорта скважины: азимут и угол у устья, если такие поля есть в слое устьев. Наклонная скважина идёт под углом с самого устья, а первый замер прибора бывает глубже. Без паспорта ствол до первого замера идёт по нему. Замер на глубине 0 важнее паспорта. За последним замером ствол идёт по нему же до забоя. Скважина без инклинометрии и без паспорта отвесная, о чём выдаётся предупреждение. Скважина вверх из подземной выработки задаётся углом вверх: при записи от горизонта с минусом вниз это положительный угол.\n\nУгол в базах записывают тремя способами: от горизонта с минусом вниз, когда -90 означает отвесно вниз, от горизонта с плюсом вниз и зенитный угол от вертикали, как в российской инклинометрии. Соглашение выбирается явно. Перепутанное соглашение уводит ствол вверх или кладёт его горизонтально, поэтому первую скважину стоит сверить с известной.\n\nАзимут считается от севера сетки проекции. Сближение меридианов не вводится: если азимуты в базе истинные, поправьте их до расчёта.\n\nНа выходе линии с Z. Длина каждой равна глубине по стволу, поэтому 2.18 режет ствол по глубинам без отдельной таблицы.':
        'Builds borehole traces from collars and downhole surveys the way they are exported from a database: a collar layer and a survey table, matched by the hole ID.\n\nBetween stations the trace follows a circular arc whose end tangents match the surveys. This is the minimum curvature method used by Micromine, Datamine, Surpac and Leapfrog, and the traces agree with theirs. From the collar to the first station the trace follows the direction from the hole passport: the azimuth and angle at the collar, when the collar layer has such fields. An inclined hole is angled from the collar itself, while the first instrument station may be deeper. Without a passport the trace follows the first station up to it. A station at depth 0 takes precedence over the passport. Past the last station the trace goes along it to the end of hole. A hole without a survey and without a passport is vertical, with a warning. An upward hole from an underground working is set by an upward angle: with the angle from the horizontal and down negative it is a positive angle.\n\nDatabases record the angle in three ways: from the horizontal with down negative, where -90 means straight down, from the horizontal with down positive, and a zenith angle from the vertical, as in Russian surveys. The convention is chosen explicitly. A wrong convention sends the trace upwards or lays it flat, so check the first hole against a known one.\n\nThe azimuth is taken from the grid north of the projection. The meridian convergence is not applied: if the azimuths in the database are true, correct them before the run.\n\nThe output is lines with Z. The length of each equals the depth along the hole, so 2.18 cuts a trace by depths without a separate table.',
    'Строк инклинометрии с пустыми или нечисловыми значениями: %d, они пропущены.':
        'Survey rows with empty or non-numeric values: %d, they are skipped.',
    'Строк таблицы без начала и конца или с концом не дальше начала: %d, они пропущены.':
        'Table rows without a start and end or with the end not beyond the start: %d, they are skipped.',
    'Таблица интервалов':
        'Interval table',
    'Таблица интервалов: скважина, от, до и значения. Нужна для интервалов из таблицы и для композитов.':
        'The interval table: hole, from, to and values. Needed for intervals from the table and for composites.',
    'У инклинометрии не выбраны поля: скважина, глубина, азимут и угол.':
        'The survey fields are not chosen: hole, depth, azimuth and angle.',
    'Устьев без отметки: %d. Они поставлены на ноль: выберите поле отметки или дайте устьям Z.':
        'Collars without an elevation: %d. They are placed at zero: choose the elevation field or give the collars Z.',
    'Устья скважин':
        'Collars',
    'Устья скважин: точечный слой или таблица с координатами. У точечного слоя координаты берутся из геометрии, у таблицы - из полей X и Y.':
        'Collars: a point layer or a table with coordinates. A point layer gives the coordinates from the geometry, a table from the X and Y fields.',
    'Устья скважин: точки с Z и полями номера и глубины скважины. Вход для 2.17.':
        'Collars: points with Z and the hole ID and hole depth fields. Input for 2.17.',
    'Числовые поля для композитов. Пусто - все числовые, кроме начала и конца интервала.':
        'Numeric fields for composites. Empty - all numeric ones except the interval start and end.',
    'Шаг узлов ствола вдоль дуги, метры. По узлам ствол рисуется, и по ним же 2.18 находит точки на глубинах.':
        'The step of trace nodes along the arc, metres. The trace is drawn by the nodes, and 2.18 finds points at depths by them too.',
    'Шаг узлов ствола, м':
        'Trace node step, m',
    'Замеров инклинометрии':
        'Survey stations',
    'Глубина по стволу, м':
        'Depth along the hole, m',
    'Азимут, град':
        'Azimuth, deg',
    'Угол, град':
        'Angle, deg',
    'Золото, г/т':
        'Gold, g/t',
    'Доля опробованной длины':
        'Sampled share of the length',
    # 2.20 блочная модель, поля по имени
    '2.20 Блочная модель в куб':
        '2.20 Block model to cube',
    'Блоков крупнее ячейки: %d, каждый лёг на несколько ячеек.':
        'Blocks larger than a cell: %d, each landed on several cells.',
    'Блоков: %d. Куб %d x %d x %d, ячейка %.3f x %.3f x %.3f м, заполнено ячеек %d.':
        'Blocks: %d. Cube %d x %d x %d, cell %.3f x %.3f x %.3f m, cells filled %d.',
    'Блоков без координат центра: %d, они пропущены.':
        'Blocks without centre coordinates: %d, they are skipped.',
    'Блочная модель: точечный слой центров или таблица без геометрии, например выгрузка Micromine, Datamine или Surpac в CSV.':
        'Block model: a point layer of centres or a table without geometry, for example a Micromine, Datamine or Surpac export to CSV.',
    'Доля покрытия ячейки':
        'Cell cover share',
    'Какая доля ячейки должна быть покрыта блоками, чтобы она получила значение. Меньше - край модели толще, но размазан по ячейкам, задетым углом блока.':
        'What share of a cell must be covered by blocks for it to get a value. Less gives a thicker model edge, smeared over cells touched by a block corner.',
    'Кладёт блочную модель на регулярную решётку куба.\n\nБлочная модель приходит из Micromine, Datamine или Surpac таблицей: центр блока, размер, значения. Поля центра и размера можно не выбирать: они узнаются по именам, EAST, NORTH, RL и _EAST, _NORTH, _RL у Micromine, XC, YC, ZC и XINC, YINC, ZINC у Datamine. Без полей размера размер блока равен шагу центров.\n\nБлоки одного размера ложатся каждый в свою ячейку. Подблоки у контактов сводятся в ячейку средним по объёму пересечения, поэтому металл по кубу совпадает с металлом по блокам.\n\nМодель с поворотом осей блоков сначала разверните в систему координат блоков.\n\nКуб дальше идёт в 2.04 (тело вокселями), 2.11-2.14 и в сцену. Обратный ход - 2.03.':
        'Puts a block model on the regular grid of a cube.\n\nA block model comes from Micromine, Datamine or Surpac as a table: block centre, size, values. The centre and size fields need not be chosen: they are recognised by name, EAST, NORTH, RL and _EAST, _NORTH, _RL in Micromine, XC, YC, ZC and XINC, YINC, ZINC in Datamine. Without size fields the block size equals the spacing of the centres.\n\nBlocks of one size each land in their own cell. Sub-blocks at contacts are combined in a cell by the mean weighted by the overlap volume, so the metal of the cube matches the metal of the blocks.\n\nUnrotate a model with rotated block axes into the block coordinate system first.\n\nThe cube then goes to 2.04 (voxel body), 2.11-2.14 and the scene. The reverse is 2.03.',
    'Куб значений: канал на уровень, как у 2.02 и 2.06. Из него 2.04 строит тело вокселями, а 2.11-2.14 работают с оболочками.':
        'Value cube: a band per level, as from 2.02 and 2.06. From it 2.04 builds a voxel body, and 2.11-2.14 work with shells.',
    'Куб не собрался: %s.':
        'The cube could not be built: %s.',
    'Куб: %s':
        'Cube: %s',
    'Не найдено поле номера скважины в стволах: выберите его.':
        'No hole ID field found in the traces: choose it.',
    'Не найдено поле номера скважины в устьях: выберите его.':
        'No hole ID field found in the collars: choose it.',
    'Нет блоков с координатами центра. Выберите поля X, Y и Z или дайте слою точки с Z.':
        'No blocks with centre coordinates. Choose the X, Y and Z fields or give the layer points with Z.',
    'Нет блочной модели.':
        'No block model.',
    'Поле X центра блока. Пусто - X точки, а у таблицы поле узнаётся по имени: EAST, X, XC и подобные.':
        'The X field of the block centre. Empty - the X of the point, and for a table the field is recognised by name: EAST, X, XC and the like.',
    'Поле Y центра блока. Пусто - Y точки, а у таблицы поле узнаётся по имени: NORTH, Y, YC и подобные.':
        'The Y field of the block centre. Empty - the Y of the point, and for a table the field is recognised by name: NORTH, Y, YC and the like.',
    'Поле Z центра блока. Пусто - Z точки, иначе поле узнаётся по имени: RL, Z, ZC и подобные.':
        'The Z field of the block centre. Empty - the Z of the point, otherwise the field is recognised by name: RL, Z, ZC and the like.',
    'Поле глубины скважины (забоя). Пусто - узнаётся по имени (EOH, DEPTH), а без такого поля ствол кончается на последнем замере инклинометрии.':
        'The field of the hole depth (end of hole). Empty - recognised by name (EOH, DEPTH), and without such a field the trace ends at the last survey station.',
    'Поле номера скважины в устьях. По нему устье сводится с инклинометрией. Пусто - узнаётся по имени: HOLE, HOLEID, BHID.':
        'The hole ID field in the collars. It matches a collar with its survey. Empty - recognised by name: HOLE, HOLEID, BHID.',
    'Поле размера блока по X. Пусто - узнаётся по имени (_EAST, DX, XINC), а без поля размер равен шагу центров.':
        'The block size field along X. Empty - recognised by name (_EAST, DX, XINC), and without the field the size equals the spacing of the centres.',
    'Поле размера блока по Y. Пусто - узнаётся по имени (_NORTH, DY, YINC), а без поля размер равен шагу центров.':
        'The block size field along Y. Empty - recognised by name (_NORTH, DY, YINC), and without the field the size equals the spacing of the centres.',
    'Поле размера блока по Z. Пусто - узнаётся по имени (_RL, DZ, ZINC), а без поля размер равен шагу центров.':
        'The block size field along Z. Empty - recognised by name (_RL, DZ, ZINC), and without the field the size equals the spacing of the centres.',
    'Поле X центра (пусто - по имени)':
        'Centre X field (empty - by name)',
    'Поле Y центра (пусто - по имени)':
        'Centre Y field (empty - by name)',
    'Поле Z центра (пусто - по имени)':
        'Centre Z field (empty - by name)',
    'Поле размера по X (пусто - по имени)':
        'Size field along X (empty - by name)',
    'Поле размера по Y (пусто - по имени)':
        'Size field along Y (empty - by name)',
    'Поле размера по Z (пусто - по имени)':
        'Size field along Z (empty - by name)',
    'Поля таблицы: скважина %s, от %s, до %s.':
        'Table fields: hole %s, from %s, to %s.',
    'Поля устьев: скважина %s, глубина %s, X %s, Y %s, Z %s. Инклинометрия: скважина %s, глубина %s, азимут %s, угол %s.':
        'Collar fields: hole %s, depth %s, X %s, Y %s, Z %s. Survey: hole %s, depth %s, azimuth %s, angle %s.',
    'Поля: X %s, Y %s, Z %s, размеры %s, %s, %s.':
        'Fields: X %s, Y %s, Z %s, sizes %s, %s, %s.',
    'Сверка: значение x объём по блокам %.6g, по кубу %.6g.':
        'Check: value x volume over the blocks %.6g, over the cube %.6g.',
    'Таблица инклинометрии: скважина, глубина по стволу, азимут, угол. Поля, которые не выбраны, узнаются по именам Micromine, Datamine и Surpac. Пусто - все скважины отвесные.':
        'The survey table: hole, depth along the hole, azimuth, angle. Fields that are not chosen are recognised by Micromine, Datamine and Surpac names. Empty - all holes are vertical.',
    'Числовое поле, из которого строится куб: содержание, плотность, номер домена. Одно поле на прогон, куб на поле.':
        'The numeric field the cube is built from: grade, density, domain number. One field per run, a cube per field.',
    'Ячейка в плане, м (0 - по блокам)':
        'Plan cell, m (0 - by the blocks)',
    'Ячейка куба в плане, метры. Ноль - наименьший размер блока: подблоки ложатся каждый в свою ячейку. Крупнее - подблоки сводятся в ячейку средним по объёму.':
        'The plan cell of the cube, metres. Zero - the smallest block size: sub-blocks each land in their own cell. Larger - sub-blocks are combined in a cell by the volume-weighted mean.',
    'Ячейка куба по вертикали, метры. Ноль - наименьший размер блока по Z.':
        'The vertical cell of the cube, metres. Zero - the smallest block size along Z.',
    'Ячейка по вертикали, м (0 - по блокам)':
        'Vertical cell, m (0 - by the blocks)',
    'точка':
        'point',
    # 2.21 разрез инверсии
    '2.21 Разрез 2D-инверсии в объём':
        '2.21 2D inversion section into the volume',
    'Не удалось создать слой разреза.':
        'Could not create the section layer.',
    'Нет строк с координатами. Выберите поля X, Y и Z или дайте слою точки с Z.':
        'No rows with coordinates. Choose the X, Y and Z fields or give the layer points with Z.',
    'Нет таблицы разреза.':
        'No section table.',
    'Поле X точки профиля. Пусто - X точки слоя, а у таблицы поле узнаётся по имени: X, EAST, XC и подобные.':
        'The X field of the profile point. Empty - the X of the layer point, and for a table the field is recognised by name: X, EAST, XC and the like.',
    'Поле Y точки профиля. Пусто - Y точки слоя, а у таблицы поле узнаётся по имени: Y, NORTH, YC и подобные.':
        'The Y field of the profile point. Empty - the Y of the layer point, and for a table the field is recognised by name: Y, NORTH, YC and the like.',
    'Поле высоты ячейки, если ячейки по глубине разные. Пусто - узнаётся по имени (DZ), без него высота - шаг отметок.':
        'The cell height field, when cells differ with depth. Empty - recognised by name (DZ), without it the height is the elevation step.',
    'Поле номера профиля, если в таблице несколько профилей. Пусто - узнаётся по имени (LINE, PROFILE), без него вся таблица - один профиль.':
        'The profile number field, when the table holds several profiles. Empty - recognised by name (LINE, PROFILE), without it the whole table is one profile.',
    'Поле отметки центра ячейки. Пусто - Z точки, иначе поле узнаётся по имени: Z, RL, ELEV и подобные.':
        'The elevation field of the cell centre. Empty - the Z of the point, otherwise the field is recognised by name: Z, RL, ELEV and the like.',
    'Поля: X %s, Y %s, Z %s, профиль %s, высота ячейки %s.':
        'Fields: X %s, Y %s, Z %s, profile %s, cell height %s.',
    'Профилей: %d, ячеек: %d.':
        'Profiles: %d, cells: %d.',
    'Разрез 2D-инверсии: таблица x, y, z и значения, где x и y лежат на профиле. Точечный слой с Z тоже годится.':
        'A 2D inversion section: a table of x, y, z and values, where x and y lie on the profile. A point layer with Z works too.',
    'Разрез инверсии':
        'Inversion section',
    'Разрез инверсии (таблица x, y, z)':
        'Inversion section (x, y, z table)',
    'Ставит разрез 2D-инверсии в пространство: каждая строка таблицы становится ячейкой, вертикальной гранью вдоль профиля.\n\nВход - таблица x, y, z и значения, где x и y - точка профиля, z - отметка центра ячейки. Ячейка тянется до середин между соседними точками профиля и на полшага по высоте. Порядок строк не важен: точки профиля упорядочиваются сами. Профиль может быть ломаным, у излома ячейка из двух граней. Разрыв профиля больше трёх обычных шагов не перекрывается.\n\nНесколько профилей в одной таблице разделяются полем номера профиля. Разная высота ячеек по глубине задаётся полем DZ.\n\nНа выходе грани с Z и всеми полями таблицы. В сцене это тело, а цвет берётся из стиля слоя: задайте стиль, градуированный по значению.':
        'Puts a 2D inversion section into space: every row of the table becomes a cell, a vertical face along the profile.\n\nThe input is a table of x, y, z and values, where x and y are a profile point and z is the elevation of the cell centre. A cell extends to the midpoints between neighbouring profile points and half a step up and down. The row order does not matter: the profile points are ordered by themselves. The profile may be bent, at a bend a cell has two faces. A profile gap of more than three usual steps is not bridged.\n\nSeveral profiles in one table are separated by the profile number field. Cell heights varying with depth are set by the DZ field.\n\nThe output is faces with Z and all the fields of the table. In the scene it is a body, and the colour comes from the layer style: set a style graduated by the value.',
    'Строк без координат: %d, они пропущены.':
        'Rows without coordinates: %d, they are skipped.',
    'Строк без ячейки: %d. Это профили из одной точки: проверьте поле номера профиля.':
        'Rows without a cell: %d. These are profiles of one point: check the profile number field.',
    'Ячейки разреза: вертикальные грани с Z и всеми полями таблицы. В сцене показываются телом, цвет из стиля слоя, например градуированного по значению.':
        'Section cells: vertical faces with Z and all the fields of the table. In the scene they are shown as a body, the colour from the layer style, for example graduated by the value.',
    'Поле X (пусто - по имени)':
        'X field (empty - by name)',
    'Поле Y (пусто - по имени)':
        'Y field (empty - by name)',
    'Поле Z (пусто - по имени)':
        'Z field (empty - by name)',
    'Поле номера профиля (пусто - по имени)':
        'Profile number field (empty - by name)',
    'Поле высоты ячейки (пусто - по имени)':
        'Cell height field (empty - by name)',
    'Поле азимута у устья (пусто - по имени)':
        'Collar azimuth field (empty - by name)',
    'Поле угла у устья (пусто - по имени)':
        'Collar angle field (empty - by name)',
    'Направление у устья: азимут %s, угол %s.':
        'Direction at the collar: azimuth %s, angle %s.',
    'Азимут скважины у устья из паспорта. Наклонная скважина идёт под ним с устья до первого замера. Пусто - узнаётся по имени (AZIMUTH, AZI, BRG).':
        'The hole azimuth at the collar from the passport. An inclined hole follows it from the collar to the first station. Empty - recognised by name (AZIMUTH, AZI, BRG).',
    'Угол скважины у устья из паспорта, в том же соглашении, что инклинометрия. Пусто - узнаётся по имени (DIP, ANGLE). Замер на глубине 0 важнее паспорта.':
        'The hole angle at the collar from the passport, in the same convention as the survey. Empty - recognised by name (DIP, ANGLE). A station at depth 0 takes precedence over the passport.',
    'Проект в градусах (%s), сцена собрана в системе слоя %s (%s): в градусах план и высота несоизмеримы.':
        'The project is in degrees (%s), the scene is built in the system of layer %s (%s): in degrees the plan and the height are incommensurable.',
    'Проект и слои в градусах, сцена собрана в %s: в градусах план и высота несоизмеримы.':
        'The project and the layers are in degrees, the scene is built in %s: in degrees the plan and the height are incommensurable.',
    # настройки координатного короба
    'Без рёбер':
        'No edges',
    'Взять охват сцены':
        'Take the scene extent',
    'Все двенадцать':
        'All twelve',
    'Заполнить границы охватом последней собранной сцены.':
        'Fill the bounds with the extent of the last built scene.',
    'Короб по заданным границам, а не по охвату сцены: одинаковый на нескольких снимках или с круглыми краями. Ось, где «до» не больше «от», остаётся по сцене.':
        'The box by the given bounds rather than by the scene extent: the same on several snapshots or with round edges. An axis where "to" is not greater than "from" stays by the scene.',
    'На что умножить число в подписи. 0.001 даёт километры, -1 - глубину положительными числами. Деления стоят там же, меняется только текст.':
        'What to multiply the label number by. 0.001 gives kilometres, -1 gives depth as positive numbers. The ticks stay in place, only the text changes.',
    'Рёбра':
        'Edges',
    'Свой охват короба':
        'Own box extent',
    'Три оси из угла':
        'Three axes from the corner',
    'Три оси из угла начала не загораживают сцену, как оси на чертеже. Без рёбер остаются сетка и деления.':
        'Three axes from the origin corner do not block the scene, like axes on a drawing. Without edges the grid and ticks remain.',
    'Шаг делений и подписей в единицах карты. Ноль берёт круглый шаг от размаха. Слишком частый шаг укрупняется сам.':
        'The tick and label step in map units. Zero takes a round step from the span. Too fine a step coarsens by itself.',
    'до ':
        'to ',
    'от ':
        'from ',
    'Шаг делений: план, Z':
        'Tick step: plan, Z',
    'Множитель подписей: план, Z':
        'Label multiplier: plan, Z',
    'Охват короба':
        'Box extent',
    'Привязка: %s, точка начала %.0f, %.0f.':
        'Georeference: %s, origin %.0f, %.0f.',
    'без системы':
        'no coordinate system',
    'подписи к ближним':
        'labels to the near edges',
    'Деления и подписи переходят на рёбра короба со стороны камеры, когда сцену поворачивают, и не прячутся за моделью. Снятая галка оставляет их у начала координат, как в выгрузке.':
        'Ticks and labels move to the box edges facing the camera when the scene is rotated, and do not hide behind the model. Unticked, they stay at the origin, as in the export.',
    'Подписи короба не переставились: %s':
        'Box labels were not moved: %s',
    '2.22 Демонстрационные толщи по скважинам (демо)':
        '2.22 Demo formations in boreholes (demo)',
    'В интервалах не нашлось поля толщи. Укажите его явно.':
        'No formation field was found in the intervals. Set it explicitly.',
    'В слое контура нет полигона, контур не учтён.':
        'The outline layer has no polygon, the outline is ignored.',
    'Интервалов без высоты: %d, они пропущены. Нужны линии с настоящими Z.':
        'Intervals without heights: %d, they are skipped. Lines with real Z are needed.',
    'Интервалов без кода толщи: %d, они пропущены.':
        'Intervals without a formation code: %d, they are skipped.',
    'Интервалов с высотой и кодом толщи не нашлось.':
        'No intervals with heights and a formation code were found.',
    'Интервалы скважин':
        'Borehole intervals',
    'Интервалы скважин (линии с Z)':
        'Borehole intervals (lines with Z)',
    'Интервалы скважин: вертикальные линии с Z, по линии на толщу в скважине, с полями номера скважины, грунта и глубин. Вход для 2.15.':
        'Borehole intervals: vertical lines with Z, one line per formation in a hole, with fields for the hole number, the soil and the depths. Input for 2.15.',
    'Интервалы скважин: линии с настоящими Z, по линии на интервал журнала. Выход 2.18 или своя разбивка. Стволы могут быть наклонными, пропуски в журнале допустимы.':
        'Borehole intervals: lines with real Z, one line per log interval. The output of 2.18 or your own split. Holes may be inclined, gaps in the log are allowed.',
    'Интервалы: толща по полю %s, скважина по полю %s.':
        'Intervals: formation from field %s, hole from field %s.',
    'Контур участка':
        'Site outline',
    'Контур участка в плане':
        'Site outline in plan',
    'Контур участка в плане, чуть меньше охвата скважин. Вход «Контур участка» для 2.15: тела обрезаются по нему.':
        'Site outline in plan, slightly smaller than the extent of the holes. The "Site outline" input of 2.15: the bodies are clipped by it.',
    'Контур участка или карьера в плане. Тела обрезаются по нему. Контур, который не накрывает данные, не учитывается, и в журнале об этом предупреждение.':
        'Outline of the site or the pit in plan. The bodies are clipped by it. An outline that does not cover the data is ignored, with a warning in the log.',
    'Контур участка накрывает %.0f%% точек данных, тела за контуром обрезаны.':
        'The site outline covers %.0f%% of the data points, the bodies outside it are clipped.',
    'Контур участка не накрывает ни одной точки данных: центр контура в %.1f км от данных. Проверьте систему координат слоя. Контур не учтён.':
        'The site outline covers no data point: its centre is %.1f km from the data. Check the coordinate system of the layer. The outline is ignored.',
    'Ни один объект не записан.':
        'Not a single feature was written.',
    'Нужны слои контуров или интервалы скважин.':
        'Outline layers or borehole intervals are needed.',
    'Область горной массы пуста: рельеф ниже данных или контур мимо данных.':
        'The rock region is empty: the relief is below the data or the outline misses the data.',
    'Одно и то же зерно даёт одну и ту же расстановку скважин. Другое зерно - другие сдвиги скважин от сетки.':
        'The same seed gives the same layout of holes. Another seed gives other offsets of the holes from the grid.',
    'Поле номера скважины (пусто - по имени)':
        'Hole number field (empty - by name)',
    'Поле номера скважины. Пусто - ищется по имени (hole, well_id, скважина), а без такого поля интервалы собираются в скважину по стыкам концов.':
        'Hole number field. Empty - it is looked up by name (hole, well_id, скважина), and without such a field the intervals are joined into holes where their ends meet.',
    'Поле с кодом толщи или грунта. Код тот же, что у контуров, значит та же толща. Пусто - поле ищется по имени: soil_type, lith, unit, слой, толща.':
        'Field with the formation or soil code. The same code as in the outlines means the same formation. Empty - the field is looked up by name: soil_type, lith, unit, слой, толща.',
    'Поле толщи в интервалах (пусто - по имени)':
        'Formation field in the intervals (empty - by name)',
    'Порядок показа.\n1. 2.15: интервалы скважин, поле толщи soil_type, контур участка. Слои контуров не нужны.\n2. Тела толщ и интервалы в 3D-просмотр. Интервалам в свойствах слоя показ трубой, стиль на карте по полю soil_type.':
        'Demo order.\n1. 2.15: borehole intervals, formation field soil_type, site outline. Outline layers are not needed.\n2. Formation bodies and intervals into the 3D viewer. For the intervals set tube display in the layer properties, and the map style by the soil_type field.',
    'Скважин: %d, интервалов: %d.':
        'Holes: %d, intervals: %d.',
    'Скважины стоят через %.0f м. Решётка интерполяции частая вдоль ствола, по горизонтали до %.0f м.':
        'The holes stand %.0f m apart. The interpolation lattice is dense along the hole, horizontally down to %.0f m.',
    'Создаёт интервалы скважин по участку с пластами, как журнал разведки карьера: сверху почвенно-растительный слой, под ним песок мелкий, песок крупный и глина.\n\nПесок мелкий выклинивается на восток, песок крупный лежит линзой в середине участка. Девяносто скважин глубиной 20 м стоят сеткой через 50 м со сдвигами, рельеф пологий. Вторым слоем идёт контур участка.\n\nПорядок показа: 2.15 с этими интервалами и контуром, затем тела толщ и интервалы в сцену. Интервалам показ трубой, стиль по полю soil_type.':
        'Creates borehole intervals over a layered site, like the exploration log of a pit: topsoil on top, below it fine sand, coarse sand and clay.\n\nThe fine sand pinches out to the east, the coarse sand lies as a lens in the middle of the site. Ninety holes 20 m deep stand on a 50 m grid with offsets, the relief is gentle. The second layer is the site outline.\n\nDemo order: 2.15 with these intervals and the outline, then the formation bodies and the intervals into the scene. Show the intervals as tubes, style by the soil_type field.',
    'Участок':
        'Site',
    'нет, по стыкам интервалов':
        'none, by where the intervals meet',
    'Грунт':
        'Soil',
    'Кровля, глубина, м':
        'Top, depth, m',
    'Подошва, глубина, м':
        'Bottom, depth, m',
    'Показать координатный короб: рёбра, деления и подписи. То же, что кнопка короба на панели вида.':
        'Show the coordinate box: edges, ticks and labels. The same as the box button on the view toolbar.',
    'Сбросить вид: угол обзора, ракурс и кадр по сцене':
        'Reset view: field of view, angle and framing to the scene',
    'Статистика по атрибуту':
        'Statistics of the attribute',
    'Что считать по атрибуту. Сумма - запас, когда атрибут уже металл блока. Для содержания нужны среднее, разброс и квантили. У линий среднее и квантили взвешены по длине внутри тела, как при подсчёте по композитам.':
        'What to compute from the attribute. The sum is the reserve when the attribute is already the metal of a block. A grade needs the mean, the spread and quantiles. For lines the mean and quantiles are weighted by the length inside the body, as with composites.',
    'Сумма':
        'Sum',
    'Среднее':
        'Mean',
    'Минимум':
        'Minimum',
    'Максимум':
        'Maximum',
    'Стандартное отклонение':
        'Standard deviation',
    'Медиана':
        'Median',
    'Квартили 25 и 75 %':
        'Quartiles 25 and 75 %',
    'Квантили 10 и 90 %':
        'Quantiles 10 and 90 %',
    '%s: среднее':
        '%s: mean',
    '%s: минимум':
        '%s: minimum',
    '%s: максимум':
        '%s: maximum',
    '%s: стандартное отклонение':
        '%s: standard deviation',
    '%s: медиана':
        '%s: median',
    '%s: квантиль 25 %%':
        '%s: quantile 25 %%',
    '%s: квантиль 75 %%':
        '%s: quantile 75 %%',
    '%s: квантиль 10 %%':
        '%s: quantile 10 %%',
    '%s: квантиль 90 %%':
        '%s: quantile 90 %%',
    'Вид по разрезу смотрит поперёк линии обрезки. Выберите в свойствах сцены в группе «Обрезка» линейный слой или нарисуйте линию, режим «Коридор вдоль линии», и соберите сцену.':
        'The section view looks across the clipping line. In the scene properties, group «Clipping», choose a line layer or draw a line, mode «A corridor along the line», and build the scene.',
    'Вид по разрезу: длина линии %.0f м. Поворот заперт, левая кнопка сдвигает, колёсико приближает. Отжать кнопку или «Сбросить вид» - поворот снова свободен.':
        'Section view: the line is %.0f m long. Rotation is locked, the left button pans, the wheel zooms. Release the button or «Reset view» to rotate again.',
    'Вид по разрезу: камера поперёк линии обрезки, поворот заперт, остаются сдвиг и масштаб':
        'Section view: the camera across the clipping line, rotation locked, pan and zoom remain',
    'В проекте %s нет сцен Isoliner3D.':
        'The project %s has no Isoliner3D scenes.',
    'Дублировать':
        'Duplicate',
    'Импорт сцен':
        'Import scenes',
    'Импорт сцен из проекта':
        'Import scenes from a project',
    'Импорт сцен из проекта...':
        'Import scenes from a project...',
    'Имя сцены':
        'Scene name',
    'Имя сцены:':
        'Scene name:',
    'Камера сцены не восстановлена: %s':
        'The scene camera was not restored: %s',
    'Новая сцена':
        'New scene',
    'Переименовать...':
        'Rename...',
    'Перенесено сцен: %d (%s). Слоёв найдено в проекте: %d, добавлено: %d, не найдено: %d.':
        'Scenes imported: %d (%s). Layers found in the project: %d, added: %d, not found: %d.',
    'Проект не прочитан: %s':
        'The project was not read: %s',
    'Проекты QGIS (*.qgz *.qgs)':
        'QGIS projects (*.qgz *.qgs)',
    'Сцен в проекте: %d. Слоёв, которых здесь нет: %d. Добавить их в проект? «Нет» перенесёт только сцены, без этих слоёв.':
        'Scenes in the project: %d. Layers missing here: %d. Add them to the project? «No» imports only the scenes, without these layers.',
    'Сцена «%s».':
        'Scene «%s».',
    'Сцена проекта: набор слоёв с настройками показа, обрезка, короб и камера. Сцены хранятся в проекте QGIS.':
        'The project scene: a set of layers with display settings, clipping, the box and the camera. Scenes are stored in the QGIS project.',
    'Сцены':
        'Scenes',
    'Удалить':
        'Delete',
    'Удалить сцену':
        'Delete scene',
    'Удалить сцену «%s»? Слои проекта не трогаются.':
        'Delete scene «%s»? The project layers are not touched.',
    'Это единственная сцена проекта, удалять её незачем.':
        'This is the only scene of the project, there is no point deleting it.',
    # Инструменты-объекты (tools/): название без номера и общие
    # сообщения обёртки.
    'Заполнение тела до объёма': 'Fill a body up to a volume',
    'Тело вдоль выработки': 'Body along a mine working',
    '2.27 Тело из поверхности': '2.27 Body from a surface',
    'Тело из поверхности': 'Body from a surface',
    'Замыкает триангулированную поверхность вертикальными стенками и горизонтальным дном. Грани должны стыковаться целыми рёбрами и не перекрываться в плане. Участки и отверстия поверхности сохраняются. X, Y и Z должны быть в метрах.':
        'Closes a triangulated surface with vertical walls and a horizontal base. Faces must meet at full edges without overlapping in plan. Disconnected pieces and holes are preserved. X, Y and Z must be in metres.',
    'Поверхность (TIN или треугольники с Z)': 'Surface (TIN or triangles with Z)',
    'Слой треугольных граней. На каждой точке плана одна высота.':
        'Layer of triangular faces with one elevation at each XY position.',
    'Отметка дна, м': 'Base elevation, m',
    'Постоянная отметка ниже всей поверхности.':
        'Constant elevation below the entire surface.',
    'Замкнутая оболочка с объёмом, площадью в плане и отметками.':
        'Closed shell with volume, plan area and elevations.',
    'В поверхности нет треугольников.': 'The surface has no triangles.',
    'Отметка дна должна быть ниже всех вершин поверхности.':
        'Base elevation must be below every surface vertex.',
    'В одной точке плана несколько отметок поверхности.':
        'Multiple surface elevations at one XY position.',
    'Есть треугольники без площади в плане.':
        'Some triangles have no plan area.',
    'Грани поверхности повторяются или перекрываются по ребру.':
        'Surface faces are duplicated or overlap at an edge.',
    'Рёбра поверхности не образуют замкнутые контуры.':
        'Surface edges do not form closed boundaries.',
    'Объём тела %.3f м3, площадь в плане %.3f м2.':
        'Body volume %.3f m3, plan area %.3f m2.',
    'Нужна система координат в метрах.': 'A coordinate system in metres is required.',
    'Объект %s: нужна треугольная грань с Z.':
        'Feature %s must be a triangular face with Z.',
    'Координаты вершин должны быть конечными числами.':
        'Vertex coordinates must be finite numbers.',
    'Не удалось открыть слой %s.': 'Could not open layer %s.',
    'В слое нет ни одного треугольника.': 'The layer has no triangles.',
    "glTF (*.glb);;STL (*.stl);;OBJ (*.obj);;Пакет сцены Isoliner3D (*.i3dscene)":
        "glTF (*.glb);;STL (*.stl);;OBJ (*.obj);;Isoliner3D scene package (*.i3dscene)",
    'Пакет сцены записан: частей %d, видов облёта %d, файл %.1f МБ.':
        'Scene package written: %d parts, %d fly-through views, file %.1f MB.',
}
