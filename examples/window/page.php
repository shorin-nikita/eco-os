<?php
declare(strict_types=1);
// Учебные данные. Генератор для командной строки, без чтения пользовательского ввода.
if (PHP_SAPI !== 'cli') {
    http_response_code(404);
    exit;
}
$offer = [
    'name' => 'Глухое окно 120 × 140 см',
    'price' => 18000,
    'installation' => 4000,
    'approved' => true,
];
$url = 'https://example.org/okna/120-140';
$published = $offer['approved'];
$title = $offer['name'];
$description = $published
    ? 'Цена за одно окно при самовывозе и стоимость установки в пределах города.'
    : 'Размер окна и порядок запроса индивидуального расчёта.';
$schema = [
    '@context' => 'https://schema.org',
    '@graph' => [
        ['@type' => 'WebPage', 'url' => $url, 'name' => $title],
        ['@type' => 'BreadcrumbList', 'itemListElement' => [
            ['@type' => 'ListItem', 'position' => 1, 'name' => 'Окна', 'item' => 'https://example.org/okna'],
            ['@type' => 'ListItem', 'position' => 2, 'name' => $title, 'item' => $url],
        ]],
    ],
];
if ($published) {
    $schema['@graph'][] = [
        '@type' => 'Product', 'name' => $title,
        'offers' => [
            '@type' => 'Offer', 'url' => $url,
            'price' => $offer['price'], 'priceCurrency' => 'RUB',
            'description' => 'Одно окно, самовывоз, без установки.',
        ],
    ];
}
function escape(string $value): string {
    return htmlspecialchars($value, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}
function rub(int $amount): string {
    return number_format($amount, 0, ',', ' ') . ' ₽';
}
?>
<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title><?= escape($title) ?> | Учебный каталог</title>
  <meta name="description" content="<?= escape($description) ?>">
  <link rel="canonical" href="<?= escape($url) ?>">
  <meta property="og:url" content="<?= escape($url) ?>">
  <meta property="og:title" content="<?= escape($title) ?>">
  <meta property="og:description" content="<?= escape($description) ?>">
  <meta property="og:type" content="website">
  <script type="application/ld+json"><?= json_encode($schema,
      JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_HEX_TAG | JSON_THROW_ON_ERROR) ?></script>
</head>
<body>
  <main>
    <p>Учебный пример. Все условия вымышлены.</p>
    <nav aria-label="Путь по каталогу"><a href="/okna">Окна</a> / <?= escape($title) ?></nav>
    <h1><?= escape($title) ?></h1>
    <h2>Сколько стоит одно окно с установкой в городе?</h2>
<?php if ($published): ?>
    <p>С установкой — <?= rub($offer['price'] + $offer['installation']) ?>. Доставка в пределах города включена в монтаж.</p>
    <p>При самовывозе одно окно стоит <?= rub($offer['price']) ?>. Установка по желанию — <?= rub($offer['installation']) ?>.</p>
    <p>Расчёт для готового проёма без демонтажа. Выезд за город рассчитывается отдельно.</p>
<?php else: ?>
    <p>Стоимость уточняется. Для расчёта потребуются размеры проёма и район установки.</p>
<?php endif; ?>
    <a href="/okna/zamer">Как измерить проём</a>
  </main>
</body>
</html>
