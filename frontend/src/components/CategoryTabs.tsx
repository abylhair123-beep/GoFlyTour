import type { MenuCategory } from '../types';

type CategoryTabsProps = {
  categories: MenuCategory[];
  activeCategoryId: string;
  onSelect: (categoryId: string) => void;
};

export function CategoryTabs({ categories, activeCategoryId, onSelect }: CategoryTabsProps) {
  return (
    <nav className="category-tabs" aria-label="Категории меню">
      {categories.map((category) => (
        <button
          key={category.id}
          type="button"
          className={`category-tabs__button ${activeCategoryId === category.id ? 'is-active' : ''}`}
          onClick={() => onSelect(category.id)}
        >
          {category.name}
        </button>
      ))}
    </nav>
  );
}
