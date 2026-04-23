import { useMemo, useState } from 'react';
import { Header } from './components/Header';
import { CategoryTabs } from './components/CategoryTabs';
import { MenuItemCard } from './components/MenuItemCard';
import { FooterActions } from './components/FooterActions';
import menuData from './data/menu.json';
import { getTableFromQuery } from './utils/table';
import type { MenuData } from './types';

const data = menuData as MenuData;

export default function App() {
  const [table] = useState(() => getTableFromQuery(window.location.search));
  const [activeCategoryId, setActiveCategoryId] = useState(data.categories[0]?.id ?? '');

  const activeCategory = useMemo(
    () => data.categories.find((category) => category.id === activeCategoryId) ?? data.categories[0],
    [activeCategoryId]
  );

  return (
    <div className="page">
      <Header
        name={data.restaurant.name}
        tagline={data.restaurant.tagline}
        logoText={data.restaurant.logoText}
        table={table}
      />

      <CategoryTabs
        categories={data.categories}
        activeCategoryId={activeCategory?.id ?? ''}
        onSelect={setActiveCategoryId}
      />

      <main className="menu-section">
        <h2>{activeCategory?.name}</h2>

        <div className="dish-grid">
          {activeCategory?.items.map((item) => (
            <MenuItemCard key={item.id} item={item} />
          ))}
        </div>
      </main>

      <FooterActions />
    </div>
  );
}
