export type MenuItem = {
  id: string;
  name: string;
  description: string;
  price: string;
  image: string;
};

export type MenuCategory = {
  id: string;
  name: string;
  items: MenuItem[];
};

export type MenuData = {
  restaurant: {
    name: string;
    tagline: string;
    logoText: string;
  };
  categories: MenuCategory[];
};
