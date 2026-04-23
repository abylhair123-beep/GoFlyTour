type HeaderProps = {
  name: string;
  tagline: string;
  logoText: string;
  table: string;
};

export function Header({ name, tagline, logoText, table }: HeaderProps) {
  return (
    <header className="header">
      <div className="header__brand">
        <div className="header__logo" aria-hidden>
          {logoText}
        </div>
        <div>
          <h1>{name}</h1>
          <p>{tagline}</p>
        </div>
      </div>
      <div className="header__table">Стол: {table}</div>
    </header>
  );
}
