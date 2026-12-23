[Eco OS](../README.md) / Источники и редакции

# На чём основана документация

Версия документации обозначает набор опубликованных требований и примеров. Версию конкретного сайта определяют по его собственному выпуску. Вывод о соответствии всегда привязан к адресу, времени и проверенному сценарию.

| Что перед вами | Как это читать |
|---|---|
| [Архитектура](engine.md) | Описание приёмов из проектов Эко ОС. На разных сайтах компоненты и версии отличаются |
| [Стандарты](../standards/README.md) | Внешние требования и критерии проверки. Это методика студии. Дополнительные проектные условия согласуют отдельно |
| [Карта проекта](project.md) | Вопросы к владельцу и подрядчику, включая необязательные услуги. Это не перечень функций базовой поставки |
| [Код примера](../examples/window/README.md) | Публичная демонстрация с вымышленными данными. Полная сборка конкретного сайта сюда не входит |
| [Проверка](../evidence/README.md) | Датированные наблюдения на опубликованных страницах самой студии, включая ограничения и повторяемый сценарий |

## Публикации Эко ОС

- [Как создаём сайты](https://eco-os.ru/zavod-sajtov) и [что включать в техническое задание](https://eco-os.ru/standarty/tz-na-sajt).
- [Стандарт GEO](https://eco-os.ru/standarty/geo) и [метод подсчёта видимости](https://eco-os.ru/standarty/indeks-citiruemosti).
- [Договор](https://eco-os.ru/standarty/dogovor-na-razrabotku-sajta) и [передача прав и доступов](https://eco-os.ru/standarty/prava-na-sajt-posle-razrabotki).

## Внешние источники для независимой проверки

| Что сверить | Первоисточник |
|---|---|
| Как узнать, участвуют ли страницы в поиске | Яндекс Вебмастер · [Индексирование](https://yandex.ru/support/webmaster/ru/robot-workings/control), [Sitemap](https://www.yandex.ru/support/webmaster/ru/indexing-options/sitemap) |
| Что означают карта, основной адрес и запрет индексации | Google Search Central · [Sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview), [canonical](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), [noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing) |
| Как описывать предложение | [Offer в Schema.org](https://schema.org/Offer) и [правила разметки Google](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) |
| Требования для ИИ-функций Google | [Руководство Google Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) |
| Что измеряют LCP, INP и CLS | [Web Vitals](https://web.dev/articles/vitals) |
| Как проверять доступность | W3C · [WCAG 2.2](https://www.w3.org/TR/WCAG22/) |

Эти источники описывают технологии и правила соответствующих систем. Они не подтверждают внедрение на конкретном сайте и не являются рекомендацией Eco OS.

## История

- **23 декабря 2026 · 1.0.** Первая редакция на GitHub. Архитектура, методика SEO и GEO, 20 публичных стандартов, 61 проверка, вопросы о проекте, учебный шаблон, инструмент и наблюдения на пяти страницах.
- **17 декабря 2026 · 0.3.** Первая серия «Путь покупателя» из шести правил и 19 проверок. Номера 01–06 сохранены.

Для воспроизводимого вывода указывайте редакцию, код пункта и ссылку на конкретную версию файла в Git. Изменение критерия не изменяет задним числом результаты уже проведённого аудита.
