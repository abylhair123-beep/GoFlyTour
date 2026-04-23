# Restaurant QR Menu (React + Vite)

Готовый мини-сайт QR-меню для ресторана без backend. Можно деплоить на **Vercel** или **Netlify** как статический frontend.

## Стек
- React 18 + Vite + TypeScript
- Чистый CSS (без Tailwind)
- JSON как источник данных меню

## Функционал
- Header с логотипом, названием и номером стола
- Sticky-категории (горизонтальный скролл)
- Список блюд по выбранной категории
- Карточки блюд (фото, название, описание, цена)
- Кнопка **«Позвать официанта»** с alert
- Кнопки-заглушки: WhatsApp и Instagram
- Поддержка query-параметра: `?table=1`, `?table=2` и т.д.

## Структура
```text
frontend/
  src/
    components/
      CategoryTabs.tsx
      FooterActions.tsx
      Header.tsx
      MenuItemCard.tsx
    data/
      menu.json
    utils/
      table.ts
    App.tsx
    main.tsx
    styles.css
    types.ts
  package.json
  tsconfig.json
  vite.config.ts
```

## Запуск локально
```bash
cd frontend
npm install
npm run dev
```

## Сборка
```bash
cd frontend
npm run build
npm run preview
```

## Деплой

### Vercel
- Framework Preset: `Vite`
- Root Directory: `frontend`
- Build Command: `npm run build`
- Output Directory: `dist`

### Netlify
- Base directory: `frontend`
- Build command: `npm run build`
- Publish directory: `frontend/dist`

