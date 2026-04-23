import type { MenuItem } from '../types';

type MenuItemCardProps = {
  item: MenuItem;
};

export function MenuItemCard({ item }: MenuItemCardProps) {
  return (
    <article className="dish-card">
      <img src={item.image} alt={item.name} loading="lazy" decoding="async" />
      <div className="dish-card__content">
        <h3>{item.name}</h3>
        <p>{item.description}</p>
        <span>{item.price}</span>
      </div>
    </article>
  );
}
