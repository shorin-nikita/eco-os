[Eco OS](../README.md) / Источники и редакции

# Где проверить каждое утверждение

Если вопрос про цену дома, откройте саму карточку. Если про ответ Алисы в августе, сегодняшняя карточка не поможет. В таблице разделены страницы, которые можно проверить сейчас, и свидетельства о том, что происходило раньше.

| Утверждение | Где смотреть | Что можно установить |
|---|---|---|
| В справочнике СПЗ-4 есть ссылки на группы обозначений | [Карта](https://spz4.ru/sitemap.xml), [справочник](https://spz4.ru/analog), [результат 23 декабря](../evidence/results.txt) | Число адресов в выборке и путь до одной карточки |
| Покупатели ищут аналоги по ГОСТ и ISO | [Разбор СПЗ-4](https://eco-os.ru/portfolio/spz4), раздел 03 | Строки отчёта Яндекс Вебмастера за 1 августа — 6 сентября 2026 года. В разделе 05 есть ответ Алисы от 27 августа |
| Сумма за дом зависит от комплектации | [Каталог](https://xn--d1aibgijcmik.xn--p1ai/proekty/), [страница проекта](https://xn--d1aibgijcmik.xn--p1ai/proekty/markus/), [проверка полей](../evidence/projects.py) | Что указано в опубликованном предложении и какие сведения требуют уточнения |
| В отчёте две разные цели, Алиса использовала Карты | [Разбор «Строй Домика»](https://eco-os.ru/portfolio/stroydomik), разделы 02 и 03 | Счётчики за 365 дней до 5 ноября 2026 года и снимок ответа Алисы без подтверждённой даты |
| В одном ответе Perplexity три ссылки на компанию | [Разбор «Люкс Виндоу»](https://eco-os.ru/portfolio/luxwindow) и [прайс](https://pokraska-okon-luxwindow.ru/ceny) | Опубликованный фрагмент ответа от 5 ноября 2026 года и сегодняшняя единица расчёта |

Все три разбора опубликовала Эко ОС. Это фрагменты отчётов студии. В репозитории нет доступа к исходным кабинетам аналитики или полной истории диалогов. По этим наблюдениям нельзя посчитать, сколько заказов принёс сам движок.

## Технические первоисточники

| Что нужно выяснить | Где прочитать |
|---|---|
| Обнаружена ли страница и участвует ли в поиске | Яндекс Вебмастер · [Индексирование](https://yandex.ru/support/webmaster/ru/robot-workings/control), [Sitemap](https://www.yandex.ru/support/webmaster/ru/indexing-options/sitemap) |
| Как Google читает карту, выбирает адрес и обрабатывает запрет индексации | [Sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview) · [canonical](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) · [noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing) |
| Какие поля есть у предложения и как использовать разметку | [Offer в Schema.org](https://schema.org/Offer) · [Правила Google](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) |
| Что рекомендует Google для поиска с ИИ | [Руководство Google Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) |
| Что измеряют LCP, INP и CLS | [Web Vitals](https://web.dev/articles/vitals) |
| Как проверить управление с клавиатуры, подписи и ошибки | [W3C · WCAG 2.2](https://www.w3.org/TR/WCAG22/) |

## Решения Эко ОС

Требования к приёмке, выбор примеров и способ подсчёта видимости — наши. Подробности есть на сайте студии.

- [Разработка](https://eco-os.ru/zavod-sajtov), [техническое задание](https://eco-os.ru/standarty/tz-na-sajt), [договор](https://eco-os.ru/standarty/dogovor-na-razrabotku-sajta) и [передача сайта](https://eco-os.ru/standarty/prava-na-sajt-posle-razrabotki).
- [Стандарт GEO](https://eco-os.ru/standarty/geo) и [как считаем видимость](https://eco-os.ru/standarty/indeks-citiruemosti).

## Что менялось в документации

- **1.1 · 23 декабря 2026.** Три работающих сайта, проверка десяти документов, разбор источников ответов ИИ. Заново изложены все разделы. Номера 61 проверки и 77 вопросов сохранены.
- **[1.0 · 23 декабря 2026](https://github.com/shorin-nikita/eco-os/tree/d2ca96030e4c859e55598a7de9dec742ff61217c).** Первая публикация на GitHub. Двадцать стандартов, учебный шаблон, анализатор и наблюдения на пяти страницах студии.
- **0.3 · 17 декабря 2026.** Первые шесть стандартов о пути покупателя.

Номер редакции относится к этим документам. У каждого клиентского сайта своя история выпусков. Для повторного аудита сохраните ссылку на конкретную редакцию, код проверки, адрес страницы и дату.
